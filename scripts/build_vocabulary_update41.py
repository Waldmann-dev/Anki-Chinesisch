#!/usr/bin/env python3
"""Build a narrow update-only-distribution APKG from the verified update 40.

No live collection is opened. Original note/card IDs, GUIDs, fields, template
schema, deck assignments, and media bytes are retained. The other notes are
omitted from this distribution archive, not deleted from the user's Anki.
"""
import copy, hashlib, json, re, sqlite3, tempfile, time
from pathlib import Path
from zipfile import ZipFile
ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "Anki-Chinesisch-update40.apkg"
OUT = ROOT / "Anki-Chinesisch-vocabulary-update41.apkg"
REPORT = ROOT / "audits/2026-12-17-vocabulary-update41-report.json"
SRC_BLOB = "db91cfc5dea1acc8b78ab2438fe1c7160af612fc"
def blob(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()
def build():
    assert not OUT.exists() and blob(SOURCE.read_bytes())==SRC_BLOB
    verified = json.loads((ROOT/"audits/2026-12-17-vocabulary-layout-report.json").read_text())
    target = set(verified["updated_note_ids"])
    assert len(target)==382
    with tempfile.TemporaryDirectory() as tmp, ZipFile(SOURCE) as zin:
        dbpath=Path(tmp)/"collection.anki2"
        dbpath.write_bytes(zin.read("collection.anki2"))
        db=sqlite3.connect(dbpath)
        db.row_factory=sqlite3.Row
        oldnotes={r["id"]:r for r in db.execute("SELECT * FROM notes")}
        oldcards={r["id"]:r for r in db.execute("SELECT * FROM cards")}
        relevant={k:r for k,r in oldcards.items() if r["nid"] in target}
        assert len(relevant)==len(target)==382 and target <= set(oldnotes)
        col=db.execute("SELECT * FROM col").fetchone()
        models, decks=json.loads(col["models"]),json.loads(col["decks"])
        mids={str(oldnotes[n]["mid"]) for n in target}
        dids={str(r["did"]) for r in relevant.values()}
        assert len(mids)==2 and len(dids)==6
        names={decks[did]["name"] for did in dids}
        assert all(n.endswith(("Chinese to English","English to Chinese")) and n.startswith("Chinese Vocabulary::") for n in names)
        names |= {"::".join(n.split("::")[:i]) for n in list(names) for i in range(1,len(n.split("::")))}
        keep_decks={k:v for k,v in decks.items() if v["name"] in names or k=="1"}
        newmodels={k:copy.deepcopy(models[k]) for k in mids}
        now=int(time.time())
        for model in newmodels.values():
            # Same model and template IDs/schema; refresh the actual modification
            # date rather than inventing a future date.
            model["mod"]=max(now,int(model.get("mod",0))+1)
            model["usn"]=-1
        db.execute("CREATE TEMP TABLE keep(id INTEGER PRIMARY KEY)")
        db.executemany("INSERT INTO keep VALUES (?)",[(i,) for i in sorted(target)])
        db.execute("DELETE FROM revlog WHERE cid NOT IN (SELECT id FROM cards WHERE nid IN (SELECT id FROM keep))")
        db.execute("DELETE FROM cards WHERE nid NOT IN (SELECT id FROM keep)")
        db.execute("DELETE FROM notes WHERE id NOT IN (SELECT id FROM keep)")
        db.execute("DELETE FROM graves")
        db.executemany("UPDATE notes SET mod=?,usn=-1 WHERE id=?",[(max(now,oldnotes[n]["mod"]+1),n) for n in sorted(target)])
        db.execute("UPDATE col SET models=?,decks=?,mod=?",(json.dumps(newmodels,ensure_ascii=False),json.dumps(keep_decks,ensure_ascii=False),max(int(time.time()*1000),col["mod"]+1)))
        db.commit()
        ns={r["id"]:r for r in db.execute("SELECT * FROM notes")}
        cs={r["id"]:r for r in db.execute("SELECT * FROM cards")}
        assert set(ns)==target and set(cs)==set(relevant)
        assert all(tuple(cs[k])==tuple(relevant[k]) for k in cs)
        assert all(all(r[k]==oldnotes[n][k] for k in r.keys() if k not in ("mod","usn")) for n,r in ns.items())
        assert all(all(newmodels[m][k]==models[m][k] for k in models[m] if k not in ("mod","usn")) for m in mids)
        assert db.execute("PRAGMA integrity_check").fetchone()[0]=="ok"
        audio={f for r in ns.values() for f in re.findall(r"\[sound:([^\]]+)\]",r["flds"])}
        refs=json.loads(zin.read("media"))
        selected={k:v for k,v in refs.items() if v in audio}
        assert set(selected.values())==audio
        db.close()
        with ZipFile(OUT,"w") as zout:
            for info in zin.infolist():
                if info.filename=="collection.anki2":
                    zout.writestr(copy.copy(info),dbpath.read_bytes())
                elif info.filename=="media":
                    zout.writestr(copy.copy(info),json.dumps(selected,ensure_ascii=False).encode())
                elif info.filename in selected:
                    zout.writestr(copy.copy(info),zin.read(info.filename))
        with ZipFile(OUT) as zout:
            assert zout.testzip() is None
            assert set(zout.namelist())=={"collection.anki2","media",*selected}
            assert all(zout.read(k)==zin.read(k) for k in selected)
    r={"source_blob":SRC_BLOB,"output_blob":blob(OUT.read_bytes()),"notes":len(ns),"cards":len(cs),"omitted_unrelated_notes":len(oldnotes)-len(ns),"media_files":len(selected),"original_note_guid_card_deck_ids_and_fields_preserved":True,"sqlite_integrity":"ok"}
    REPORT.write_text(json.dumps(r,indent=2)+"\n")
    print(json.dumps(r,indent=2))
if __name__=="__main__":
    build()
