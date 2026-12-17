#!/usr/bin/env python3
"""Refresh the existing bilingual vocabulary layouts without changing identities or schedules."""
import argparse, collections, copy, hashlib, html, json, re, sqlite3, tempfile, time
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
BASE = "72afbc0768b5bc953c6e46b499fbd4a5ff0e7828"
MODELS = {"Chinese to English": "7401800522787", "English to Chinese": "1794593555001"}
FIELDS = ["Question", "Answer", "ExampleFront", "ExampleBack", "WordSound"]
SEP = "\x1f"
REV = "<!-- vocabulary-layout-v40 -->"
LABEL = '<span class="vocab-audio-label">Chinese audio</span> '
CSS = "\n.vocab-audio-label { font-size: 15px; font-weight: 400; vertical-align: middle; margin-right: 6px; }\n"

def blob(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()

def plain(s):
    return html.unescape(re.sub(r"<[^>]*>", "", re.sub(r"\[sound:[^\]]+\]", "", s))).strip()

def sound(s):
    return re.findall(r"\[sound:([^\]]+)\]", s)

def snapshot(db, table):
    return db.execute(f"SELECT * FROM {table} ORDER BY rowid").fetchall()

def assert_examples(zh, en, zhex, enex):
    assert re.fullmatch(r"[\u3400-\u9fff]+<br>.+", zh), zh
    assert not re.search(r"[\u3400-\u9fff]", en) and plain(en), en
    m = re.fullmatch(r'<div class="exzh">(.+?)</div><div class="expy">(.+?)</div>', zhex)
    assert m, zhex
    assert re.search(r"[\u3400-\u9fff]", m[1]) and not re.search(r"[\u3400-\u9fff]", m[2]), zhex
    assert re.search(r"[a-zA-Z]", m[2]), zhex
    assert zh.split("<br>")[0] in m[1], (zh, zhex)
    assert re.fullmatch(r'<div class="exen">(.+?)</div>', enex), enex
    assert not re.search(r"[\u3400-\u9fff]", enex) and plain(enex), enex

def render(template, fields, front=""):
    # The two verified templates use only simple Anki field/conditional tags.
    for key in FIELDS:
        template = re.sub(r"\{\{#" + key + r"\}\}(.*?)\{\{/" + key + r"\}\}",
                          lambda m: m[1] if fields[key] else "", template, flags=re.S)
    return re.sub(r"\{\{([^{}]+)\}\}", lambda m: front if m[1] == "FrontSide" else fields[m[1]], template)

def patch(src, dst, report):
    assert src.resolve() != dst.resolve() and not dst.exists()
    assert blob(src.read_bytes()) == BASE, "Unexpected input package, do not overwrite"
    counts = collections.Counter()
    pair = collections.defaultdict(list)
    changed = {}
    samples = {}
    with tempfile.TemporaryDirectory() as tmp, ZipFile(src) as zin:
        assert zin.testzip() is None and len(zin.namelist()) == len(set(zin.namelist()))
        p = Path(tmp)/"collection.anki2"
        p.write_bytes(zin.read("collection.anki2"))
        media = set(json.loads(zin.read("media")).values())
        db = sqlite3.connect(p)
        db.row_factory = sqlite3.Row
        assert db.execute("PRAGMA integrity_check").fetchone()[0] == "ok"
        col = db.execute("SELECT * FROM col").fetchone()
        models, decks = json.loads(col["models"]), json.loads(col["decks"])
        old_models = copy.deepcopy(models)
        notes = snapshot(db, "notes")
        cards = snapshot(db, "cards")
        unchanged = {t:snapshot(db,t) for t in ("cards","revlog","graves")}
        byid = {n["id"]:n for n in notes}
        assert len(notes) == len(cards) == 1235
        now = int(time.time())
        for direction, mid in MODELS.items():
            model = models[mid]
            assert [f["name"] for f in model["flds"]] == FIELDS and len(model["tmpls"]) == 1
            template = model["tmpls"][0]
            boxf = '{{#ExampleFront}}<div class="exbox">{{ExampleFront}}</div>{{/ExampleFront}}'
            boxb = '{{#ExampleBack}}<div class="exbox">{{ExampleBack}}</div>{{/ExampleBack}}'
            snd = '{{#WordSound}}<div class="sndrow">{{WordSound}}</div>{{/WordSound}}'
            q = '<div class="q">{{Question}}</div>' + boxf
            a = '<hr id="answer"><div class="a">{{Answer}}</div>' + boxb
            expected_front = q + (snd if direction == "Chinese to English" else "")
            expected_back = ("{{FrontSide}}" if direction == "Chinese to English" else q) + a + (snd if direction == "English to Chinese" else "")
            assert template["qfmt"] == expected_front and template["afmt"] == expected_back, "Unexpected existing template"
            # Shared Q&A v2 also serves grammar. Comments and a vocab-only CSS
            # class leave all other renders unchanged; field/template IDs stay intact.
            template["qfmt"] = expected_front + REV
            template["afmt"] = expected_back + REV
            model["css"] += CSS
            model["mod"] = max(now, int(model.get("mod",0))+1)
            model["usn"] = -1
        for c in cards:
            name = decks[str(c["did"])]["name"]
            if not name.startswith("Chinese Vocabulary::"):
                continue
            direction = name.split("::")[-1].split(". ",1)[-1]
            if direction not in MODELS:
                continue
            n = byid[c["nid"]]
            assert str(n["mid"]) == MODELS[direction] and c["ord"] == 0
            assert n["id"] not in changed
            v = dict(zip(FIELDS,n["flds"].split(SEP),strict=True))
            if direction == "Chinese to English":
                zh,en,zhex,enex = v["Question"],v["Answer"],v["ExampleFront"],v["ExampleBack"]
            else:
                zh,en,zhex,enex = v["Answer"],v["Question"],v["ExampleBack"],v["ExampleFront"]
            assert_examples(zh,en,zhex,enex)
            assert sound(v["WordSound"]) and all(f in media for f in sound(v["WordSound"])), n["id"]
            assert not sound(zhex) and not sound(enex), n["id"]
            pair[(name.rsplit("::",1)[0],zh,en)].append((direction,zhex,enex))
            v["WordSound"] = LABEL + v["WordSound"]
            template = models[str(n["mid"])]["tmpls"][0]
            front = render(template["qfmt"],v)
            back = render(template["afmt"],v,front)
            assert "{{" not in front and "{{" not in back
            assert v["Question"] in front and v["ExampleFront"] in front
            assert v["Answer"] not in front or v["Answer"] in v["Question"] or v["Answer"] in v["ExampleFront"]
            assert v["ExampleBack"] not in front
            assert front.index(v["Question"]) < front.index(v["ExampleFront"])
            before, after = back.split('<hr id="answer">')
            assert v["Question"] in before and v["ExampleFront"] in before
            assert v["Answer"] in after and v["ExampleBack"] in after
            assert after.index(v["Answer"]) < after.index(v["ExampleBack"])
            if direction == "Chinese to English":
                assert sound(front) == sound(v["WordSound"]) and not sound(after)
            else:
                assert not sound(front) and sound(after) == sound(v["WordSound"])
            assert LABEL in (front if direction == "Chinese to English" else after)
            new = SEP.join(v[k] for k in FIELDS)
            db.execute("UPDATE notes SET flds=?, mod=?, usn=-1 WHERE id=? AND guid=?",
                       (new,max(now,n["mod"]+1),n["id"],n["guid"]))
            changed[n["id"]] = new
            counts[name] += 1
            if en in ("green tea","eight"):
                samples[f"{en} / {direction}"] = {"note_id":n["id"],"front_html":front,"back_html":back}
        assert len(changed) == 382 and len(pair) == 191
        for k, values in pair.items():
            assert len(values)==2 and {v[0] for v in values}==set(MODELS), k
            assert values[0][1:] == values[1][1:], k
        db.execute("UPDATE col SET models=?, mod=?", (json.dumps(models,ensure_ascii=False),max(int(time.time()*1000),col["mod"]+1)))
        db.commit()
        assert all(snapshot(db,t)==v for t,v in unchanged.items())
        newcol = db.execute("SELECT * FROM col").fetchone()
        assert all(newcol[k]==col[k] for k in col.keys() if k not in ("models","mod"))
        for mid, original in old_models.items():
            updated = models[mid]
            if mid not in MODELS.values():
                assert updated == original
            else:
                assert all(updated[k] == original[k] for k in original if k not in ("tmpls","css","mod","usn"))
                for a,b in zip(updated["tmpls"],original["tmpls"]):
                    assert all(a[k] == b[k] for k in b if k not in ("qfmt","afmt"))
                    assert a["qfmt"].removesuffix(REV)==b["qfmt"] and a["afmt"].removesuffix(REV)==b["afmt"]
        for n in snapshot(db,"notes"):
            old = byid[n["id"]]
            if n["id"] in changed:
                assert n["flds"]==changed[n["id"]]
                assert all(n[k]==old[k] for k in old.keys() if k not in ("flds","mod","usn"))
                assert n["flds"].split(SEP)[:4] == old["flds"].split(SEP)[:4]
            else:
                assert tuple(n)==tuple(old)
        assert db.execute("PRAGMA integrity_check").fetchone()[0]=="ok"
        db.close()
        with ZipFile(dst,"w") as zout:
            for info in zin.infolist():
                zout.writestr(copy.copy(info),p.read_bytes() if info.filename=="collection.anki2" else zin.read(info.filename))
        with ZipFile(dst) as zout:
            assert zout.testzip() is None and zout.namelist()==zin.namelist()
            assert all(zout.read(f)==zin.read(f) for f in zin.namelist() if f!="collection.anki2")
        result = {"input_blob":BASE,"output_blob":blob(dst.read_bytes()),"card_count":len(cards),"note_count":len(notes),
                  "bilingual_cards_checked_and_refreshed":len(changed),"complete_word_pairs":len(pair),
                  "counts":dict(counts),"other_notes_unchanged":len(notes)-len(changed),
                  "all_example_fields_unchanged_and_direction_verified":True,"all_note_and_card_ids_unchanged":True,
                  "all_cards_scheduling_and_media_unchanged":True,"all_bilingual_word_audio_assets_present":True,
                  "actual_audio_contents_not_listened_to":True,"sqlite_integrity":"ok","samples":samples,
                  "updated_note_ids":sorted(changed)}
        report.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        print(json.dumps({k:v for k,v in result.items() if k not in ("updated_note_ids","samples")},ensure_ascii=False,indent=2))
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",type=Path,default=ROOT/"Anki-Chinesisch.apkg")
    p.add_argument("--output",type=Path,default=ROOT/"Anki-Chinesisch-update40.apkg")
    p.add_argument("--report",type=Path,default=ROOT/"audits/2026-12-17-vocabulary-layout-report.json")
    a=p.parse_args()
    patch(a.input,a.output,a.report)
