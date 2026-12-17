#!/usr/bin/env python3
"""Exercise the actual Anki core importer on disposable update-39 collections."""
import json, tempfile
from pathlib import Path
from anki.collection import Collection, ImportAnkiPackageOptions, ImportAnkiPackageRequest
ROOT=Path(__file__).resolve().parents[1]
REPORT=ROOT/"audits/2026-12-17-vocabulary-update42-report.json"
TARGET=ROOT/"Anki-Chinesisch-vocabulary-update42.apkg"
BASE=ROOT/"Anki-Chinesisch-update39.apkg"
IDS=set(json.loads((ROOT/"audits/2026-12-17-vocabulary-layout-report.json").read_text())["updated_note_ids"])
def imp(col,path,always=False):
    opt=ImportAnkiPackageOptions(with_scheduling=False,with_deck_configs=False,update_notes=int(always),update_notetypes=int(always))
    return col.import_anki_package(ImportAnkiPackageRequest(package_path=str(path),options=opt)).log
def check(always):
    with tempfile.TemporaryDirectory() as tmp:
        col=Collection(str(Path(tmp)/"collection.anki2"))
        try:
            a=imp(col,BASE)
            print("Baseline",a.found_notes,len(a.new),len(a.conflicting))
            original=col.db.all("SELECT id,guid,mid FROM notes ORDER BY id")
            assert len(original)==1235
            assert IDS <= {r[0] for r in original}
            # Give several test cards non-zero simulated review history.
            for note in sorted(IDS)[:5]:
                col.db.execute("UPDATE cards SET type=2,queue=2,due=45,ivl=12,factor=2500,reps=9,lapses=1 WHERE nid=?",note)
            schedule="SELECT id,nid,did,ord,type,queue,due,ivl,factor,reps,lapses,left,odue,odid,flags,data FROM cards ORDER BY id"
            before=col.db.all(schedule)
            assert len(before)==1235
            other={r[0]:r[1] for r in col.db.all("SELECT id,flds FROM notes") if r[0] not in IDS}
            result=imp(col,TARGET,always)
            counts={key:len(getattr(result,key)) for key in ("new","updated","duplicate","conflicting","missing_notetype","missing_deck","empty_first_field")}
            counts["found"]=result.found_notes
            print("Import", "Always" if always else "If newer", counts)
            assert result.found_notes==382 and not result.new and not result.conflicting and not result.missing_notetype and not result.missing_deck
            assert col.db.all("SELECT id,guid,mid FROM notes ORDER BY id")==original
            assert col.db.all(schedule)==before
            assert {r[0]:r[1] for r in col.db.all("SELECT id,flds FROM notes") if r[0] not in IDS}==other
            updated={r[0] for r in col.db.all("SELECT id,flds FROM notes") if r[0] in IDS and 'vocab-context' in r[1] and 'Chinese audio' not in r[1]}
            assert updated==IDS, f"{len(updated)} notes updated"
            for mid in {r[2] for r in original if r[0] in IDS}:
                model=col.models.get(mid)
                assert all("vocabulary-layout-v42" in model["tmpls"][0][k] for k in ("qfmt","afmt"))
            # Verify actual rendered Anki HTML for all 382 cards, not just stored templates.
            where = col.db.all("SELECT id,nid FROM cards")
            for cid,nid in where:
                if nid not in IDS:
                    continue
                note = col.get_note(nid)
                card = col.get_card(cid)
                front, back = card.question(), card.answer()
                import re
                # Actual renderer may add markup around sounds, so compare only the example fields.
                assert note["ExampleFront"] in front, (cid,front)
                assert note["ExampleBack"] not in front, cid
                assert note["ExampleBack"] in back, cid
                assert 'Chinese audio' not in front and 'Chinese audio' not in back
            return {**counts,"original_ids_and_learning_progress_preserved":True,"unrelated_fields_unchanged":True,"all_382_actual_card_renders_checked":True}
        finally:
            col.close()
if __name__=="__main__":
    import importlib.metadata
    report=json.loads(REPORT.read_text())
    report["anki_core_version"]=importlib.metadata.version("anki")
    report["tested_import_if_newer"]=check(False)
    report["tested_import_always"]=check(True)
    REPORT.write_text(json.dumps(report,indent=2)+"\n")
