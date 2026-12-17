#!/usr/bin/env python3
"""Build full and vocabulary-only update 42 with no new notes or cards."""
import copy, hashlib, json, re, sqlite3, tempfile, time
from pathlib import Path
from zipfile import ZipFile
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/"Anki-Chinesisch-update40.apkg"
FULL=ROOT/"Anki-Chinesisch-update42.apkg"
TARGET=ROOT/"Anki-Chinesisch-vocabulary-update42.apkg"
REPORT=ROOT/"audits/2026-12-17-vocabulary-update42-report.json"
SRC_BLOB="db91cfc5dea1acc8b78ab2438fe1c7160af612fc"
LABEL='<span class="vocab-audio-label">Chinese audio</span> '
CSS_OLD="\n.vocab-audio-label { font-size: 15px; font-weight: 400; vertical-align: middle; margin-right: 6px; }\n"
CSS_NEW="\n.vocab-context { line-height: 1.45; }\n"
MARKER="<!-- vocabulary-layout-v42 -->"
SEP="\x1f"
def blob(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()
def rows(db,t):
    return {r["id"]:r for r in db.execute(f"SELECT * FROM {t}")}
def archive(zin,dst,dbpath,media=None):
    assert not dst.exists()
    with ZipFile(dst,"w") as zout:
        for info in zin.infolist():
            if info.filename=="collection.anki2":
                zout.writestr(copy.copy(info),dbpath.read_bytes())
            elif media is not None and info.filename=="media":
                zout.writestr(copy.copy(info),json.dumps(media,ensure_ascii=False).encode())
            elif media is None or info.filename in media:
                zout.writestr(copy.copy(info),zin.read(info.filename))
    with ZipFile(dst) as zout:
        assert zout.testzip() is None
        keep=set(zin.namelist()) if media is None else {"collection.anki2","media",*media}
        assert set(zout.namelist())==keep
        assert all(zout.read(k)==zin.read(k) for k in keep-{"collection.anki2","media"})
        if media is None:
            assert zout.read("media")==zin.read("media")
def build():
    assert blob(SOURCE.read_bytes())==SRC_BLOB
    ids=set(json.loads((ROOT/"audits/2026-12-17-vocabulary-layout-report.json").read_text())["updated_note_ids"])
    assert len(ids)==382
    with tempfile.TemporaryDirectory() as tmp, ZipFile(SOURCE) as zin:
        dbpath=Path(tmp)/"collection.anki2"
        dbpath.write_bytes(zin.read("collection.anki2"))
        db=sqlite3.connect(dbpath)
        db.row_factory=sqlite3.Row
        original=rows(db,"notes")
        original_cards=rows(db,"cards")
        target_cards={k:r for k,r in original_cards.items() if r["nid"] in ids}
        assert len(original)==len(original_cards)==1235
        assert len(ids)==len(target_cards)==382 and ids <= set(original)
        col=db.execute("SELECT * FROM col").fetchone()
        models,decks=json.loads(col["models"]),json.loads(col["decks"])
        mids={str(original[n]["mid"]) for n in ids}
        dids={str(r["did"]) for r in target_cards.values()}
        assert len(mids)==2 and len(dids)==6
        names={decks[did]["name"] for did in dids}
        assert all(n.endswith(("Chinese to English","English to Chinese")) and n.startswith("Chinese Vocabulary::") for n in names)
        oldmodels=copy.deepcopy(models)
        now=int(time.time())
        for mid in mids:
            model=models[mid]
            assert CSS_OLD in model["css"] and len(model["tmpls"])==1
            model["css"]=model["css"].replace(CSS_OLD,CSS_NEW)
            for tpl in model["tmpls"]:
                for k in ("qfmt","afmt"):
                    assert tpl[k].endswith("<!-- vocabulary-layout-v40 -->")
                    tpl[k]=tpl[k].replace("<!-- vocabulary-layout-v40 -->",MARKER)
            model["mod"]=max(now,int(model.get("mod",0))+1)
            model["usn"]=-1
            # The template field and template identities, and non-vocabulary rendering, are unchanged.
            assert all(model[k]==oldmodels[mid][k] for k in model if k not in ("css","mod","usn","tmpls"))
        for nid in sorted(ids):
            row=original[nid]
            f=row["flds"].split(SEP)
            assert len(f)==5 and f[4].startswith(LABEL)
            assert f[2] and f[3] and "[sound:" in f[4]
            for i in (2,3):
                f[i]='<div class="vocab-context">'+f[i]+"</div>"
            f[4]=f[4].removeprefix(LABEL)
            assert "Chinese audio" not in f[4]
            db.execute("UPDATE notes SET flds=?,mod=?,usn=-1 WHERE id=?",(SEP.join(f),max(now,row["mod"]+1),nid))
        db.execute("UPDATE col SET models=?,mod=?",(json.dumps(models,ensure_ascii=False),max(int(time.time()*1000),col["mod"]+1)))
        db.commit()
        ns,cs=rows(db,"notes"),rows(db,"cards")
        assert set(ns)==set(original) and cs==original_cards
        for nid,r in ns.items():
            old=original[nid]
            if nid in ids:
                assert all(r[k]==old[k] for k in r.keys() if k not in ("mod","usn","flds"))
                f,g=r["flds"].split(SEP),old["flds"].split(SEP)
                assert f[:2]==g[:2] and f[4]==g[4].removeprefix(LABEL)
                assert all(f[i]=='<div class="vocab-context">'+g[i]+"</div>" for i in (2,3))
            else:
                assert tuple(r)==tuple(old)
        assert db.execute("PRAGMA integrity_check").fetchone()[0]=="ok"
        archive(zin,FULL,dbpath)
        # Omit unrelated notes from the small distribution package, not the live collection.
        parents={ "::".join(n.split("::")[:i]) for n in names for i in range(1,len(n.split("::"))) }
        keep_decks={k:v for k,v in decks.items() if v["name"] in names|parents or k=="1"}
        db.execute("CREATE TEMP TABLE keep(id INTEGER PRIMARY KEY)")
        db.executemany("INSERT INTO keep VALUES (?)",[(i,) for i in sorted(ids)])
        db.execute("DELETE FROM revlog WHERE cid NOT IN (SELECT id FROM cards WHERE nid IN (SELECT id FROM keep))")
        db.execute("DELETE FROM cards WHERE nid NOT IN (SELECT id FROM keep)")
        db.execute("DELETE FROM notes WHERE id NOT IN (SELECT id FROM keep)")
        db.execute("DELETE FROM graves")
        db.execute("UPDATE col SET models=?,decks=?",(json.dumps({k:models[k] for k in mids},ensure_ascii=False),json.dumps(keep_decks,ensure_ascii=False)))
        db.commit()
        selected_notes,selected_cards=rows(db,"notes"),rows(db,"cards")
        assert selected_notes=={k:ns[k] for k in ids} and selected_cards==target_cards
        assert db.execute("PRAGMA integrity_check").fetchone()[0]=="ok"
        audio={f for r in selected_notes.values() for f in re.findall(r"\[sound:([^\]]+)\]",r["flds"])}
        media={k:v for k,v in json.loads(zin.read("media")).items() if v in audio}
        assert set(media.values())==audio
        db.close()
        archive(zin,TARGET,dbpath,media)
    report={"full_blob":blob(FULL.read_bytes()),"target_blob":blob(TARGET.read_bytes()),"full_notes":1235,"target_notes":382,"target_cards":382,"unrelated_notes_unmodified":853,"no_new_note_or_card_ids":True,"note_guids_and_deck_ids_preserved":True,"all_card_scheduling_preserved_in_full_package":True,"audio_label_removed":True,"media_files_target":len(media),"sqlite_integrity":"ok"}
    REPORT.write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
if __name__=="__main__":
    build()
