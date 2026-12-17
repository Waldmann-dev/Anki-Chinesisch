#!/usr/bin/env python3
"""Move 12 existing reading cards, refresh reading template, preserve all IDs."""
import copy,csv,hashlib,html,json,re,sqlite3,tempfile,time
from pathlib import Path
from zipfile import ZipFile
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/"Anki-Chinesisch-update42.apkg"
FULL=ROOT/"Anki-Chinesisch-update43.apkg"
TARGET=ROOT/"Anki-Chinesisch-reading-update43.apkg"
REPORT=ROOT/"audits/2026-12-17-reading-update43-report.json"
BASE_BLOB="a9af9deab23ff930eda5c3dad33e7dba310a39ad"
OLD="Chinese Vocabulary::02. Basic::03. Reading (Characters only)"
NEW="Chinese Vocabulary::01. Lesson 1 - Hello::03. Reading (Characters only)"
MID="1794600000002"
SEP="\x1f"
FIELDS=["Word","Pinyin","Meaning","ExampleFront","ExampleBack","WordSound"]
MARKER="<!-- reading-layout-v43 -->"
CSS="""
.reading-prompt .expy { display: none !important; }
.reading-answer .exzh { display: none !important; }
.reading-answer .expy { display: block; }
.reading-prompt .exzh { font-weight: 500; }
"""
FRONT='<div class="reading-prompt"><div class="rword">{{Word}}</div>{{#ExampleFront}}<div class="exbox">{{ExampleFront}}</div>{{/ExampleFront}}</div>'+MARKER
BACK='{{FrontSide}}<hr id="answer"><div class="rpy">{{Pinyin}}</div>{{#WordSound}}<div class="sndrow">{{WordSound}}</div>{{/WordSound}}<div class="a">{{Meaning}}</div>{{#ExampleFront}}<div class="exbox reading-answer">{{ExampleFront}}{{#ExampleBack}}<div>{{ExampleBack}}</div>{{/ExampleBack}}</div>{{/ExampleFront}}'+MARKER
def blob(b):
    return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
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
        if media is None: assert zout.read("media")==zin.read("media")
def tsv_keys(path):
    with path.open(encoding="utf-8",newline="") as f:
        return {(r["Word"],r["Pinyin"]) for r in csv.DictReader(f,delimiter="\t")}
def verify_render_fields(v):
    assert len(v)==6 and all(v)
    assert re.search(r'<div class="exzh">.+?</div>',v[3]),v
    assert re.search(r'<div class="expy">.+?</div>',v[3]),v
    # A standalone example contains no audio in the stored field. WordSound is on answer side only.
    assert not re.search(r'\[sound:',v[3]+v[4]),v
    assert re.search(r'\[sound:[^\]]+\]',v[5]),v
def build():
    assert blob(SRC.read_bytes())==BASE_BLOB
    moved=tsv_keys(ROOT/Path(NEW.replace("::","/"))/"cards.tsv")
    stay=tsv_keys(ROOT/Path(OLD.replace("::","/"))/"cards.tsv")
    assert len(moved)==12 and not moved&stay # stay may include same spelling with different meanings
    with tempfile.TemporaryDirectory() as tmp,ZipFile(SRC) as zin:
        dbpath=Path(tmp)/"collection.anki2"
        dbpath.write_bytes(zin.read("collection.anki2"))
        db=sqlite3.connect(dbpath);db.row_factory=sqlite3.Row
        before=rows(db,"notes");cards=rows(db,"cards")
        assert len(before)==len(cards)==1235
        col=db.execute("SELECT * FROM col").fetchone()
        models,decks=json.loads(col["models"]),json.loads(col["decks"])
        olddid=next(int(k) for k,v in decks.items() if v["name"]==OLD)
        assert not any(v["name"]==NEW for v in decks.values())
        selected={k:r for k,r in cards.items() if r["did"]==olddid}
        ids={r["nid"] for r in selected.values()}
        assert len(ids)==len(selected)==173
        assert {n for n,r in before.items() if str(r["mid"])==MID}==ids
        actual={}
        for cid,c in selected.items():
            n=before[c["nid"]]
            v=n["flds"].split(SEP)
            verify_render_fields(v)
            actual.setdefault((v[0],v[1]),[]).append(cid)
        assert moved <= set(actual) and all(len(actual[x])==1 for x in moved)
        move_ids={actual[x][0] for x in moved}
        assert len(move_ids)==12
        model=models[MID]
        assert [f["name"] for f in model["flds"]]==FIELDS and len(model["tmpls"])==1
        now=int(time.time())
        newdid=max(int(time.time()*1000),max(map(int,decks))+1)
        newdeck=copy.deepcopy(decks[str(olddid)])
        newdeck.update(id=newdid,name=NEW,mod=now,usn=-1)
        for k in ("newToday","revToday","lrnToday","timeToday"):
            if k in newdeck: newdeck[k]=[0,0]
        decks[str(newdid)]=newdeck
        model["tmpls"][0]["qfmt"]=FRONT;model["tmpls"][0]["afmt"]=BACK
        model["css"]+=CSS
        model["mod"]=max(now,int(model.get("mod",0))+1);model["usn"]=-1
        for nid in ids:
            n=before[nid];v=n["flds"].split(SEP)
            v[3]='<div class="reading-context">'+v[3]+"</div>"
            db.execute("UPDATE notes SET flds=?,mod=?,usn=-1 WHERE id=?",(SEP.join(v),max(now,n["mod"]+1),nid))
        for cid in move_ids:
            c=cards[cid]
            assert c["odid"]==0 and c["odue"]==0,"Filtered card: refuse move"
            db.execute("UPDATE cards SET did=?,mod=?,usn=-1 WHERE id=?",(newdid,max(now,c["mod"]+1),cid))
        db.execute("UPDATE col SET models=?,decks=?,mod=?",(json.dumps(models,ensure_ascii=False),json.dumps(decks,ensure_ascii=False),max(int(time.time()*1000),col["mod"]+1)))
        db.commit()
        ns,cs=rows(db,"notes"),rows(db,"cards")
        assert set(ns)==set(before) and set(cs)==set(cards)
        for nid,r in ns.items():
            o=before[nid]
            assert all(r[k]==o[k] for k in r.keys() if k not in ("flds","mod","usn"))
            if nid not in ids: assert tuple(r)==tuple(o)
            else:
                f,g=r["flds"].split(SEP),o["flds"].split(SEP)
                assert f[:3]==g[:3] and f[4:]==g[4:] and f[3]=='<div class="reading-context">'+g[3]+"</div>"
        for cid,r in cs.items():
            o=cards[cid]
            if cid not in move_ids: assert tuple(r)==tuple(o)
            else:
                assert r["did"]==newdid and all(r[k]==o[k] for k in r.keys() if k not in ("did","mod","usn"))
        assert db.execute("PRAGMA integrity_check").fetchone()[0]=="ok"
        archive(zin,FULL,dbpath)
        # Distribute reading notes only, avoiding the 1,062 unrelated notes.
        db.execute("CREATE TEMP TABLE keep(id INTEGER PRIMARY KEY)")
        db.executemany("INSERT INTO keep VALUES (?)",[(i,) for i in sorted(ids)])
        db.execute("DELETE FROM revlog WHERE cid NOT IN (SELECT id FROM cards WHERE nid IN (SELECT id FROM keep))")
        db.execute("DELETE FROM cards WHERE nid NOT IN (SELECT id FROM keep)")
        db.execute("DELETE FROM notes WHERE id NOT IN (SELECT id FROM keep)")
        db.execute("DELETE FROM graves")
        names={OLD,NEW}
        parents={"::".join(n.split("::")[:i]) for n in names for i in range(1,len(n.split("::")))}
        keep_decks={k:v for k,v in decks.items() if v["name"] in names|parents or k=="1"}
        db.execute("UPDATE col SET models=?,decks=?",(json.dumps({MID:model},ensure_ascii=False),json.dumps(keep_decks,ensure_ascii=False)))
        db.commit()
        assert rows(db,"notes")=={k:ns[k] for k in ids}
        assert rows(db,"cards")=={k:cs[k] for k in selected}
        assert db.execute("PRAGMA integrity_check").fetchone()[0]=="ok"
        audio={f for nid in ids for f in re.findall(r"\[sound:([^\]]+)\]",ns[nid]["flds"])}
        media={k:v for k,v in json.loads(zin.read("media")).items() if v in audio}
        assert set(media.values())==audio
        db.close()
        archive(zin,TARGET,dbpath,media)
    report={"full_cards":1235,"reading_cards":173,"moved_existing_cards":12,"lesson_1_reading":12,"basic_reading":161,"new_note_ids":0,"new_card_ids":0,"other_notes_unmodified":1062,"original_note_guids_and_scheduling_preserved":True,"new_deck_name":NEW,"new_deck_id":newdid,"moved":[{"word":w,"pinyin":p,"card_id":actual[(w,p)][0],"note_id":cards[actual[(w,p)][0]]["nid"]} for w,p in sorted(moved)],"reading_note_ids":sorted(ids),"search_query":"cid:"+",".join(map(str,sorted(move_ids))),"full_blob":blob(FULL.read_bytes()),"target_blob":blob(TARGET.read_bytes()),"sqlite_integrity":"ok"}
    REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({k:v for k,v in report.items() if k!="reading_note_ids"},ensure_ascii=False,indent=2))
if __name__=="__main__":build()
