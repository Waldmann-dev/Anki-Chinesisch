"""Build the spoken Mandarin edition from immutable update 43. Run from repo root."""
import copy, hashlib, html, json, re, sqlite3, tempfile, time
from pathlib import Path
from zipfile import ZipFile
from collections import defaultdict

src = Path("Anki-Chinesisch-update43.apkg")
dst = Path("Anki-Chinesisch.apkg")
plan = json.loads(Path("scripts/recall44.json").read_text())
drop = set(plan["drop"])
patch = {int(k): v for k,v in plan["patch"].items()}
assert hashlib.sha1(f"blob {src.stat().st_size}\0".encode()+src.read_bytes()).hexdigest()=="90ab3c38a64ff4f046cbe6880d1bcbe33d7457cd"
base = [json.loads(l[5:]) for l in Path("audits/recall44-inventory.txt").read_text().splitlines() if l.startswith("CARD ")]
assert len(base)==len({r[0] for r in base})==1235
assert len(drop)==425 and len(patch)==274 and not drop.intersection(patch)
assert drop.union(patch) <= {r[0] for r in base}
now = int(time.time())
groups = defaultdict(list)
report = ["nid\tcid\tdecision\tdeck\told prompt\tnew prompt\tanswer"]
def plain(s):
    return ' '.join(html.unescape(re.sub('<[^>]*>', ' ', s)).split())
def snapshot(db):
    return {r[0]:r for r in db.execute("select n.id,n.guid,n.mid,c.* from notes n join cards c on n.id=c.nid")}
with tempfile.TemporaryDirectory() as temp, ZipFile(src) as z:
    dbpath=Path(temp)/"collection.anki2"
    dbpath.write_bytes(z.read(dbpath.name))
    db=sqlite3.connect(dbpath)
    before=snapshot(db)
    models=json.loads(db.execute("select models from col").fetchone()[0])
    media=json.loads(z.read("media"))
    names=set(media.values())
    assert len(before)==1235
    for nid,cid,guid,deck,model,fields,missing in base:
        assert before[nid][1]==guid and before[nid][3]==cid and not missing
        old=fields.get("Question",fields.get("Word",""))
        if nid in drop:
            db.execute("delete from cards where nid=?",(nid,))
            db.execute("delete from notes where id=?",(nid,))
            db.execute("delete from revlog where cid=?",(cid,))
            report.append(f"{nid}\t{cid}\texcluded\t{deck}\t{plain(old)}\t\t")
            continue
        m=models[str(before[nid][2])]
        keys=[v["name"] for v in m["flds"]]
        assert db.execute("select flds from notes where id=?",(nid,)).fetchone()[0]=="\x1f".join(fields[k] for k in keys)
        fields.update(patch.get(nid,{}))
        q,ans,ef,eb,ws=[fields[k] for k in ("Question","Answer","ExampleFront","ExampleBack","WordSound")]
        assert q and ans and not re.search(r"\[sound:",ef+q)
        if deck.startswith("Chinese Grammar"):
            assert not re.search("[一-鿿]",q),q
            assert bool(ws)==(q.endswith('do you hear?') or q.startswith('Listen.')),q
            if ws:
                assert "{{WordSound}}" in m["tmpls"][0]["qfmt"] and not ef
        if 'English to Chinese' in deck:
            assert "{{WordSound}}" not in m["tmpls"][0]["qfmt"]
        vals="\x1f".join(fields[k] for k in keys)
        assert set(re.findall(r"\[sound:([^\]]+)\]",vals))<=names
        if nid in patch:
            first=html.unescape(re.sub('<[^>]*>','',fields[keys[0]]))
            sf=html.unescape(re.sub('<[^>]*>','',fields[keys[m["sortf"]]]))
            csum=int(hashlib.sha1(first.encode()).hexdigest()[:8],16)
            db.execute("update notes set flds=?,sfld=?,csum=?,mod=?,usn=-1 where id=?",(vals,sf,csum,now,nid))
        decision="edited" if nid in patch else "kept"
        report.append(f"{nid}\t{cid}\t{decision}\t{deck}\t{plain(old)}\t{plain(q)}\t{plain(ans)}")
        groups[deck].append([plain(q),plain(ans),ws.replace("[sound:","").rstrip("]"),plain(ef),plain(eb) if 'Vocabulary' in deck else eb.replace('\n',' ').replace('\t',' ')])
    db.execute("update col set mod=?",(now*1000,))
    db.commit()
    assert db.execute("pragma integrity_check").fetchone()==("ok",)
    assert db.execute("select count(*) from cards").fetchone()==(810,)
    assert db.execute("select count(*) from notes").fetchone()==(810,)
    assert snapshot(db)=={k:v for k,v in before.items() if k not in drop}
    db.close()
    with ZipFile(dst,"w") as out:
        for member in z.infolist():
            out.writestr(copy.copy(member),dbpath.read_bytes() if member.filename==dbpath.name else z.read(member.filename))
    with ZipFile(dst) as check:
        assert check.testzip() is None
        assert all(check.read(k)==z.read(k) for k in media)
        assert check.read(dbpath.name)==dbpath.read_bytes()
for path in Path(".").glob("Chinese */**/cards.tsv"):
    deck="::".join(path.parent.parts)
    if deck not in groups:
        assert deck in {r[3] for r in base if r[0] in drop}
        path.unlink()
    else:
        lines=["Question\tAnswer\tWordSound\tExampleFront\tExampleBack"]
        for row in groups.pop(deck):
            assert all('\t' not in v and '\n' not in v for v in row)
            lines.append('\t'.join(row))
        path.write_text('\n'.join(lines)+'\n')
assert not groups
site=Path("index.html")
site.write_text(site.read_text().replace('card.deck.includes("Chinese to English")','(card.deck.includes("Chinese to English") || card.deck.startsWith("Chinese Grammar"))'))
Path("audits/recall44-results.tsv").write_text('\n'.join(report)+'\n')
Path("audits/recall44-excluded.txt").write_text("cid:"+",".join(str(r[1]) for r in base if r[0] in drop)+"\n")
info = dict(source=1235,edited=len(patch),excluded=len(drop),unchanged=536,active=810,unchanged_media_files=len(media),identity_and_card_rows_verified=True,sha256=hashlib.sha256(dst.read_bytes()).hexdigest())
Path("audits/recall44-report.json").write_text(json.dumps(info,indent=2)+'\n')
readme=Path("README.md")
intro="""# Mandarin recall edition · Update 44

[Download the 810-card package](Anki-Chinesisch.apkg) · [Review all 1,235 decisions](audits/recall44-results.tsv) · [Verification](audits/recall44-report.json)

274 revised, 536 unchanged. 425 character reading, handwriting, stroke and component tasks omitted from this edition. The full [original update 43](Anki-Chinesisch-update43.apkg) remains available. Pinyin spelling practice stays. No personal learning history was used. Media references and archive bytes were checked. Recordings were not auditioned individually.

For existing users, back up before updating. Importing the deck does not remove previously installed cards. [Card-ID search for omitted tasks](audits/recall44-excluded.txt) lets you review matches and suspend them locally. Check the selection before changing anything. Use the package for updates, as the quiz TSV files do not carry Anki identity.

## Previous versions and historical documentation

"""
if not readme.read_text().startswith("# Mandarin recall edition"):
    readme.write_text(intro+readme.read_text().replace("](Anki-Chinesisch.apkg)","](Anki-Chinesisch-update43.apkg)"))
