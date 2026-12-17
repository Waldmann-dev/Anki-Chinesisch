#!/usr/bin/env python3
"""Test existing IDs, actual render, and deck movement with Anki core."""
import json,tempfile,re,importlib.metadata
from pathlib import Path
from anki.collection import Collection,ImportAnkiPackageOptions,ImportAnkiPackageRequest
ROOT=Path(__file__).resolve().parents[1]
P=ROOT/"audits/2026-12-17-reading-update43-report.json"
R=json.loads(P.read_text())
IDS=set(R["reading_note_ids"]);MOVES={x["card_id"] for x in R["moved"]}
OLD="Chinese Vocabulary::02. Basic::03. Reading (Characters only)"
NEW=R["new_deck_name"]
def imp(c,path):
    opts=ImportAnkiPackageOptions(with_scheduling=False,with_deck_configs=False)
    return c.import_anki_package(ImportAnkiPackageRequest(package_path=str(ROOT/path),options=opts)).log
def test():
    with tempfile.TemporaryDirectory() as tmp:
        c=Collection(str(Path(tmp)/"collection.anki2"))
        try:
            a=imp(c,"Anki-Chinesisch-update42.apkg")
            assert a.found_notes==1235 and len(a.new)==1235
            noteids=c.db.all("SELECT id,guid,mid FROM notes ORDER BY id")
            for nid in sorted(IDS)[:5]:
                c.db.execute("UPDATE cards SET type=2,queue=2,due=45,ivl=12,factor=2500,reps=9,lapses=1 WHERE nid=?",nid)
            schedule="SELECT id,nid,ord,type,queue,due,ivl,factor,reps,lapses,left,odue,odid,flags,data FROM cards ORDER BY id"
            before=c.db.all(schedule)
            assert len(before)==1235
            obefore={r[0]:r[1] for r in c.db.all("SELECT id,flds FROM notes") if r[0] not in IDS}
            result=imp(c,"Anki-Chinesisch-reading-update43.apkg")
            counts={key:len(getattr(result,key)) for key in ("new","updated","duplicate","conflicting","missing_notetype","missing_deck","empty_first_field")}
            counts["found"]=result.found_notes
            print("Reading import",counts)
            assert counts["found"]==173 and counts["new"]==counts["conflicting"]==counts["missing_notetype"]==counts["missing_deck"]==0
            assert c.db.all("SELECT id,guid,mid FROM notes ORDER BY id")==noteids
            assert c.db.all(schedule)==before
            assert {r[0]:r[1] for r in c.db.all("SELECT id,flds FROM notes") if r[0] not in IDS}==obefore
            for cid,nid in c.db.all("SELECT id,nid FROM cards"):
                if nid not in IDS:continue
                n=c.get_note(nid);card=c.get_card(cid);f,b=card.question(),card.answer()
                assert "reading-layout-v43" in f and "reading-layout-v43" in b
                assert n["ExampleFront"] in f
                assert n["ExampleBack"] not in f and n["ExampleBack"] in b
                assert 'class="rpy"' not in f and 'class="sndrow"' not in f
                assert 'class="rpy"' in b and 'class="sndrow"' in b
                assert n["Pinyin"] in b and n["Meaning"] in b
                css=c.models.get(n.mid)["css"]
                assert ".reading-prompt .expy { display: none !important; }" in css
            # Verify whether the native APKG importer actually moves existing cards.
            matched=set(c.find_cards(R["search_query"]))
            assert matched==MOVES, (matched,MOVES)
            deck=c.decks.by_name(NEW)
            moved_on_import=0 if not deck else sum(c.get_card(cid).did==deck["id"] for cid in MOVES)
            print("Cards moved by native import",moved_on_import)
            # Verify the exact manual move using the official collection method.
            did=c.decks.id(NEW)
            c.set_deck(sorted(MOVES),did)
            assert all(c.get_card(cid).did==did for cid in MOVES)
            assert c.db.all(schedule)==before
            assert len(c.find_cards('deck:"'+NEW+'"'))==12
            assert len(c.find_cards('deck:"'+OLD+'"'))==161
            return {**counts,"original_cards_and_notes_preserved":True,"learning_progress_preserved":True,"all_actual_reading_renders_checked":True,"front_example_pinyin_hidden_by_css":True,"native_import_moved":moved_on_import,"manual_move_search_verified":True,"manual_move_schedule_preserved":True}
        finally:c.close()
R["anki_core_version"]=importlib.metadata.version("anki")
R["import_test"]=test()
P.write_text(json.dumps(R,ensure_ascii=False,indent=2)+"\n")
