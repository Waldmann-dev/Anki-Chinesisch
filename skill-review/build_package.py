"""Build a NEW Anki package from the original APKG and an ID-addressed revision plan.
Never modifies a live Anki collection or the source package. Standard library only.
"""
from __future__ import annotations

import csv
from copy import copy
import hashlib
import html
import json
import re
import sqlite3
import tempfile
import time
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "skill-review"
SOURCE = ROOT / "Anki-Chinesisch.apkg"
OUTPUT = ROOT / "Anki-Chinesisch-update39-skill-review.apkg"
PLAN = AUDIT / "revision-plan.json"
INDEX = AUDIT / "source-note-index.json"
SEP = "\x1f"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def blob_sha(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def plain(value):
    # These are basic Q&A first fields, not rich media prompts.
    value = re.sub(r"<(?:script|style)\b[^>]*>.*?</(?:script|style)>", "", value,
                   flags=re.I | re.S)
    value = re.sub(r"\[sound:[^\]]+\]", "", value)
    value = re.sub(r"<[^>]*>", "", value)
    return html.unescape(value)


def checksum(value):
    return int(hashlib.sha1(plain(value).encode("utf-8")).hexdigest()[:8], 16)


def snapshot(db, table):
    return {row[0]: tuple(row) for row in db.execute(f"SELECT * FROM {table}")}


def fields_of(row):
    return row[6].split(SEP)


def media_refs(fields):
    refs = set()
    for field in fields:
        refs.update(re.findall(r"\[sound:([^\]]+)\]", field))
        refs.update(re.findall(r'<img\b[^>]*\bsrc=["\']([^"\']+)["\']', field, re.I))
    return refs


def build():
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    expected = {n["nid"]: n for group in index["groups"].values() for n in group}
    edits = {n["nid"]: n for n in plan["edits"]}
    additions = plan["additions"]
    audit = {n["nid"]: n for n in plan["audit"]}
    require(len(edits) == len(plan["edits"]), "duplicate edit note ID")
    require(len(audit) == len(plan["audit"]) == len(expected), "incomplete audit")
    require(set(audit) == set(expected), "audit IDs differ")
    require(set(edits) <= set(expected), "edit targets unknown note")
    require(all(audit[n]["decision"] == ("edit-in-place" if n in edits else "retain")
                for n in expected), "audit/plan disagreement")
    original_bytes = SOURCE.read_bytes()
    require(blob_sha(original_bytes) == plan["source_package_blob"], "wrong source package revision")
    require(plan["source_package_blob"] == index["source_package_blob"], "index revision mismatch")
    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp) / "collection.anki2"
        with ZipFile(SOURCE, "r") as original:
            require(original.testzip() is None, "original ZIP integrity failed")
            path.write_bytes(original.read("collection.anki2"))
            old_media = json.loads(original.read("media").decode("utf-8"))
            require(all(k in original.namelist() for k in old_media), "original archive missing numbered media")
            media = dict(old_media)
            media_data = {}
            next_media = max([int(k) for k in media] + [-1]) + 1
            for name, relative in sorted(plan.get("media_additions", {}).items()):
                src = (ROOT / relative).resolve()
                require(src.is_relative_to((ROOT / "audio" / "Elevenlabs").resolve()),
                        f"unapproved source path {relative}")
                require(src.is_file() and src.suffix.lower() == ".mp3", f"missing audio {relative}")
                require(Path(name).name == name and name.startswith("sr_"), "unsafe new media name")
                require(name not in media.values(), f"media name collision: {name}")
                data = src.read_bytes()
                require(len(data) > 100, f"invalid audio size {relative}")
                key = str(next_media)
                next_media += 1
                media[key] = name
                media_data[key] = data
            old_media_names = set(old_media.values())
            all_media_names = set(media.values())
            db = sqlite3.connect(path)
            try:
                require(db.execute("PRAGMA integrity_check").fetchone()[0] == "ok", "source SQLite corruption")
                old_notes, old_cards = snapshot(db, "notes"), snapshot(db, "cards")
                old_review = list(db.execute("SELECT * FROM revlog ORDER BY id"))
                old_graves = list(db.execute("SELECT * FROM graves ORDER BY oid, type"))
                old_col = db.execute("SELECT * FROM col").fetchone()
                models, decks = json.loads(old_col[9]), json.loads(old_col[10])
                require(set(old_notes) == set(expected), "source note IDs differ")
                require(len(old_cards) == len(expected), "expected one original card per note")
                for nid, n in expected.items():
                    row, card = old_notes[nid], old_cards[n["cid"]]
                    require(row[1] == n["guid"] and row[2] == n["mid"], f"note identity mismatch {nid}")
                    require(card[1] == nid and card[2] == n["did"], f"card identity mismatch {nid}")
                    require(fields_of(row) == n["fields"], f"field mismatch {nid}")
                # Verify the checksum convention against original plain-text fronts.
                samples = [r for r in old_notes.values() if "<" not in fields_of(r)[0] and "&" not in fields_of(r)[0]]
                require(samples and sum(checksum(fields_of(r)[0]) == r[8] for r in samples) >= len(samples) * 0.9,
                        "source first-field checksum convention not confirmed")
                old_ids = set(old_notes) | set(old_cards)
                used_ids = set(old_ids)
                guids = {r[1] for r in old_notes.values()}
                for n in additions:
                    require(n["nid"] not in used_ids and n["cid"] not in used_ids and n["nid"] != n["cid"],
                            "new ID collision")
                    used_ids.update((n["nid"], n["cid"]))
                    require(n["guid"] not in guids, "new GUID collision")
                    guids.add(n["guid"])
                now = int(time.time())
                def validate_fields(mid, fields):
                    require(str(mid) in models, f"unknown note type {mid}")
                    require(len(fields) == len(models[str(mid)]["flds"]), "wrong field count")
                    require(all(isinstance(f, str) and SEP not in f for f in fields), "invalid note field")
                    require(bool(fields[0].strip()) and bool(fields[1].strip()), "empty front/back")
                with db:
                    for nid, change in edits.items():
                        row = old_notes[nid]
                        require(change["before"] == fields_of(row), f"stale edit {nid}")
                        require(change["guid"] == row[1] and change["mid"] == row[2], f"edit identity mismatch {nid}")
                        require(change["cid"] == expected[nid]["cid"] and change["did"] == expected[nid]["did"],
                                f"edit would move/change original card {nid}")
                        after = change["after"]
                        validate_fields(row[2], after)
                        new_refs = media_refs(after) - media_refs(fields_of(row))
                        require(new_refs <= all_media_names, f"new missing media {nid}: {new_refs - all_media_names}")
                        # Recompute sorting/checksum only when the first field actually changed.
                        sfld = row[7] if after[0] == fields_of(row)[0] else plain(after[0])
                        csum = row[8] if after[0] == fields_of(row)[0] else checksum(after[0])
                        mod = max(now, int(row[3]) + 1)
                        db.execute("UPDATE notes SET flds=?, sfld=?, csum=?, mod=?, usn=-1 WHERE id=?",
                                   (SEP.join(after), sfld, csum, mod, nid))
                    max_due = db.execute("SELECT COALESCE(MAX(due),0) FROM cards WHERE type=0").fetchone()[0]
                    conf = json.loads(old_col[8])
                    due = max(int(max_due) + 1, int(conf.get("nextPos", 1)))
                    for n in additions:
                        t = expected[n["template_nid"]]
                        require(t["did"] == n["did"] and t["mid"] == n["mid"], "new card changes template/deck")
                        require(str(n["did"]) in decks and decks[str(n["did"])]["name"] == n["deck"], "invalid new deck")
                        fields = n["fields"]
                        validate_fields(n["mid"], fields)
                        require(media_refs(fields) <= all_media_names, f"missing new card media: {media_refs(fields)-all_media_names}")
                        db.execute("INSERT INTO notes VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                                   (n["nid"], n["guid"], n["mid"], now, -1, "", SEP.join(fields),
                                    plain(fields[0]), checksum(fields[0]), 0, ""))
                        db.execute("INSERT INTO cards VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                                   (n["cid"], n["nid"], n["did"], 0, now, -1, 0, 0, due,
                                    0, 0, 0, 0, 0, 0, 0, 0, ""))
                        due += 1
                    conf["nextPos"] = due
                    db.execute("UPDATE col SET conf=?, mod=?", (json.dumps(conf), max(old_col[2] + 1, now * 1000)))
                # Hard invariants: no old note/card deletion, no old card scheduling/position changes.
                new_notes, new_cards = snapshot(db, "notes"), snapshot(db, "cards")
                require(len(new_notes) == len(old_notes) + len(additions), "wrong note count")
                require(len(new_cards) == len(old_cards) + len(additions), "wrong card count")
                require(set(old_notes) <= set(new_notes) and set(old_cards) <= set(new_cards), "deleted original ID")
                require(all(new_cards[cid] == row for cid, row in old_cards.items()),
                        "an original card record or scheduling position changed")
                for nid, before in old_notes.items():
                    after = new_notes[nid]
                    require(after[0:3] == before[0:3], f"note ID/GUID/model changed {nid}")
                    require(after[5] == before[5] and after[9:] == before[9:], "old tags/flags/data changed")
                    if nid not in edits:
                        require(after == before, f"unplanned note modification {nid}")
                    else:
                        require(fields_of(after) == edits[nid]["after"], f"incorrect edit {nid}")
                require(list(db.execute("SELECT * FROM revlog ORDER BY id")) == old_review, "review history changed")
                require(list(db.execute("SELECT * FROM graves ORDER BY oid,type")) == old_graves, "deletion tombstones changed")
                new_col = db.execute("SELECT * FROM col").fetchone()
                require(new_col[9:11] == old_col[9:11], "note types/deck structure changed")
                require(db.execute("PRAGMA integrity_check").fetchone()[0] == "ok", "new SQLite integrity failed")
                all_refs = set().union(*(media_refs(fields_of(r)) for r in new_notes.values()))
                old_refs = set().union(*(media_refs(fields_of(r)) for r in old_notes.values()))
                require((all_refs - all_media_names) <= (old_refs - old_media_names), "new missing media reference")
                # Export full ID-aware fields as a separate review source, not a legacy cards.tsv importer.
                with (AUDIT / "reviewed-notes.tsv").open("w", encoding="utf-8", newline="") as out:
                    writer = csv.writer(out, delimiter="\t")
                    writer.writerow(["NoteID", "CardID", "GUID", "Deck", "NoteType", "FieldsJSON", "Action"])
                    for nid in sorted(new_notes):
                        row = new_notes[nid]
                        c = next(c for c in new_cards.values() if c[1] == nid)
                        writer.writerow([nid, c[0], row[1], decks[str(c[2])]["name"],
                                         models[str(row[2])]["name"],
                                         json.dumps(fields_of(row), ensure_ascii=False),
                                         "new" if nid not in old_notes else "edit" if nid in edits else "retain"])
                report = {
                    "source_notes": len(old_notes), "source_cards": len(old_cards),
                    "edited_notes": len(edits), "retained_unchanged": len(old_notes)-len(edits),
                    "added_notes": len(additions), "added_cards": len(additions),
                    "result_notes": len(new_notes), "result_cards": len(new_cards),
                    "deleted_notes": 0, "deleted_cards": 0, "original_note_ids_preserved": len(old_notes),
                    "original_card_ids_preserved": len(old_cards), "original_guids_preserved": len(old_notes),
                    "original_card_records_identical": True, "deck_structure_unchanged": True,
                    "review_history_unchanged": True, "deletion_tombstones_unchanged": True,
                    "added_media": len(media_data), "old_missing_media_refs": sorted(old_refs-old_media_names),
                    "result_missing_media_refs": sorted(all_refs-all_media_names),
                    "sqlite_integrity": "ok", "plan_summary": plan.get("summary", {}),
                    "limits": plan["limits"], "live_collection_modified": False,
                    "audio_spoken_content_independently_verified": False
                }
            finally:
                db.close()
            # Preserve every original ZIP member, including media bytes; replace only DB and media map.
            tmp_output = Path(temp) / "revised.apkg"
            with ZipFile(tmp_output, "w", compression=ZIP_DEFLATED) as out:
                for info in original.infolist():
                    payload = (path.read_bytes() if info.filename == "collection.anki2" else
                               json.dumps(media, ensure_ascii=False).encode("utf-8") if info.filename == "media"
                               else original.read(info.filename))
                    out.writestr(copy(info), payload)
                for key, data in media_data.items():
                    out.writestr(key, data)
            with ZipFile(tmp_output) as out:
                require(out.testzip() is None, "result ZIP integrity failed")
                for key, name in old_media.items():
                    require(media[key] == name and original.read(key) == out.read(key), "original media changed")
            OUTPUT.write_bytes(tmp_output.read_bytes())
            report["package"] = OUTPUT.name
            report["package_sha256"] = hashlib.sha256(OUTPUT.read_bytes()).hexdigest()
            (AUDIT / "build-report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False)+"\n",
                                                     encoding="utf-8")
            print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    build()
