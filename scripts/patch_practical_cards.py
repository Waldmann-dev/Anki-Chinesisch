#!/usr/bin/env python3
"""Patch the original published Mandarin APKG, not a live Anki collection.

Match existing notes by deck and original content; never create or delete notes,
cards or decks. Refuse ambiguous matches and verify scheduling and media.
"""
import argparse
import copy
import hashlib
import html
import json
import re
import sqlite3
import tempfile
import time
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
BASE_BLOB = "004a70285121755a007b84b6a7ee98b6f9cc09b4"
MANIFESTS = [
    "grammar", "grammar-2", "phonetics", "vocabulary"
]
SEP = "\x1f"


def git_blob(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def plain(value):
    value = re.sub(r"\[sound:[^\]]+\]", "", value)
    value = re.sub(r"<[^>]*>", "", value)
    return html.unescape(value)


def checksum(value):
    return int(hashlib.sha1(plain(value).encode("utf-8")).hexdigest()[:8], 16)


def snapshot(db, table):
    # Table names below are fixed, not user input.
    return db.execute(f"SELECT * FROM {table} ORDER BY rowid").fetchall()


def patch(input_path, output_path, report_path):
    if input_path.resolve() == output_path.resolve() or output_path.exists():
        raise ValueError("Choose a new output file. The original must remain untouched.")
    if git_blob(input_path.read_bytes()) != BASE_BLOB:
        raise ValueError("Input is not the exact original published package. Stop; do not guess.")
    edits = []
    for name in MANIFESTS:
        path = ROOT / "audits" / f"2026-12-17-practical-edits-{name}.json"
        edits.extend(json.loads(path.read_text(encoding="utf-8"))["edits"])
    report = {"input_blob": BASE_BLOB, "source_edits": len(edits), "applied": [], "skipped": []}
    with tempfile.TemporaryDirectory() as tmp, ZipFile(input_path) as zin:
        if zin.testzip() is not None or len(set(zin.namelist())) != len(zin.namelist()):
            raise ValueError("Original archive is corrupt or has duplicate names.")
        path = Path(tmp) / "collection.anki2"
        path.write_bytes(zin.read("collection.anki2"))
        db = sqlite3.connect(path)
        db.row_factory = sqlite3.Row
        if db.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            raise ValueError("Original SQLite database fails integrity check.")
        col = db.execute("SELECT models, decks FROM col").fetchone()
        models = json.loads(col["models"])
        decks = json.loads(col["decks"])
        notes = db.execute("SELECT * FROM notes").fetchall()
        cards = db.execute("SELECT * FROM cards").fetchall()
        by_note = {}
        for card in cards:
            by_note.setdefault(card["nid"], []).append(card)
        card_snapshot = snapshot(db, "cards")
        other_tables = {t: snapshot(db, t) for t in ("col", "revlog", "graves")}
        identity = {n["id"]: (n["guid"], n["mid"], n["tags"], n["flags"], n["data"]) for n in notes}
        changed = {}
        for e in edits:
            label = {"path": e["path"], "line": e["line"]}
            expected_deck = "::".join(Path(e["path"]).parts[:-1])
            before = dict(zip(e["header"], e["before"]))
            after = dict(zip(e["header"], e["after"]))
            key_names = ("Question", "Answer") if "Question" in before else ("Word", "Pinyin", "Meaning")
            matches = []
            for n in notes:
                nc = by_note.get(n["id"], [])
                if not nc or any(decks.get(str(c["did"]), {}).get("name") != expected_deck for c in nc):
                    continue
                names = [f["name"] for f in models[str(n["mid"])]["flds"]]
                values = n["flds"].split(SEP)
                if len(names) != len(values):
                    raise ValueError(f"Bad original field count for note {n['id']}")
                fields = dict(zip(names, values))
                if all(fields.get(k) == before[k] for k in key_names):
                    matches.append((n, names, fields))
            if len(matches) != 1:
                report["skipped"].append({**label, "reason": f"{len(matches)} exact deck/content matches"})
                continue
            n, names, fields = matches[0]
            nid = n["id"]
            if nid in changed:
                report["skipped"].append({**label, "reason": "note already targeted", "note_id": nid})
                continue
            old_fields = fields.copy()
            reason = None
            for key, old in before.items():
                new = after[key]
                if old == new:
                    continue
                if key == "Example":
                    opts = [k for k in ("ExampleBack", "ExampleFront") if fields.get(k) == old]
                    if len(opts) != 1:
                        reason = "example differs from published note"
                        break
                    key = opts[0]
                if key not in fields:
                    reason = f"field {key} missing"
                    break
                if fields[key] != old:
                    # Preserve existing HTML wrappers if there is exactly one literal match.
                    if old and fields[key].count(old) == 1 and key in ("ExampleFront", "ExampleBack"):
                        fields[key] = fields[key].replace(old, new, 1)
                    else:
                        reason = f"field {key} differs from published note"
                        break
                else:
                    fields[key] = new
            sort_name = names[models[str(n["mid"])].get("sortf", 0)]
            sfld, csum = n["sfld"], n["csum"]
            if not reason and fields[sort_name] != old_fields[sort_name]:
                if str(sfld) != plain(old_fields[sort_name]):
                    reason = "unverified original sort field"
                else:
                    sfld = plain(fields[sort_name])
            if not reason and fields[names[0]] != old_fields[names[0]]:
                if csum != checksum(old_fields[names[0]]):
                    reason = "unverified original first-field checksum"
                else:
                    csum = checksum(fields[names[0]])
            if reason:
                report["skipped"].append({**label, "note_id": nid, "reason": reason})
                continue
            new_flds = SEP.join(fields[k] for k in names)
            if new_flds == n["flds"]:
                report["skipped"].append({**label, "note_id": nid, "reason": "no field change"})
                continue
            db.execute("UPDATE notes SET flds=?, sfld=?, csum=?, mod=?, usn=-1 WHERE id=? AND guid=?",
                       (new_flds, sfld, csum, max(int(time.time()), n["mod"] + 1), nid, n["guid"]))
            changed[nid] = new_flds
            report["applied"].append({**label, "note_id": nid, "guid": n["guid"],
                                       "card_ids": [c["id"] for c in by_note[nid]]})
        if not changed:
            raise ValueError("No exact safe matches; refusing to publish.")
        db.commit()
        new_notes = db.execute("SELECT * FROM notes").fetchall()
        assert identity == {n["id"]: (n["guid"], n["mid"], n["tags"], n["flags"], n["data"]) for n in new_notes}
        assert card_snapshot == snapshot(db, "cards")
        assert all(rows == snapshot(db, t) for t, rows in other_tables.items())
        original = {n["id"]: n for n in notes}
        for n in new_notes:
            old = original[n["id"]]
            if n["id"] in changed:
                assert n["flds"] == changed[n["id"]]
                assert all(n[k] == old[k] for k in n.keys() if k not in ("flds", "sfld", "csum", "mod", "usn"))
            else:
                assert tuple(n) == tuple(old)
        assert db.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        db.close()
        with ZipFile(output_path, "w") as zout:
            for info in zin.infolist():
                zout.writestr(copy.copy(info), path.read_bytes() if info.filename == "collection.anki2" else zin.read(info.filename))
        with ZipFile(output_path) as zout:
            assert zout.testzip() is None
            assert zout.namelist() == zin.namelist()
            assert all(hashlib.sha256(zout.read(n)).digest() == hashlib.sha256(zin.read(n)).digest()
                       for n in zin.namelist() if n != "collection.anki2")
        report.update({"note_count": len(notes), "card_count": len(cards), "changed_notes": len(changed),
                       "identities_unchanged": True, "cards_and_scheduling_unchanged": True,
                       "all_media_unchanged": True, "sqlite_integrity": "ok",
                       "output_blob": git_blob(output_path.read_bytes())})
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in report.items() if k not in ("applied", "skipped")}, indent=2))
    print("Skipped:", len(report["skipped"]))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input", type=Path, default=ROOT / "Anki-Chinesisch.apkg")
    p.add_argument("--output", type=Path, default=ROOT / "Anki-Chinesisch-update39.apkg")
    p.add_argument("--report", type=Path, default=ROOT / "audits" / "2026-12-17-package-patch-report.json")
    args = p.parse_args()
    patch(args.input, args.output, args.report)
