#!/usr/bin/env python3
"""Read-only inventory of every actual card in the published Mandarin APKG."""
import collections,hashlib,json,re,sqlite3,tempfile
from pathlib import Path
from zipfile import ZipFile
ROOT=Path(__file__).resolve().parents[1]
src=ROOT/"Anki-Chinesisch.apkg"
blob=hashlib.sha1(f"blob {src.stat().st_size}\0".encode()+src.read_bytes()).hexdigest()
assert blob=="90ab3c38a64ff4f046cbe6880d1bcbe33d7457cd"
with tempfile.TemporaryDirectory() as tmp,ZipFile(src) as z:
    assert z.testzip() is None
    p=Path(tmp)/"collection.anki2";p.write_bytes(z.read("collection.anki2"))
    db=sqlite3.connect(p);db.row_factory=sqlite3.Row
    models,decks=map(json.loads,db.execute("SELECT models,decks FROM col").fetchone())
    media=set(json.loads(z.read("media")).values())
    rows=db.execute("SELECT n.id,n.guid,n.mid,n.flds,c.id AS cid,c.did,c.ord FROM notes n JOIN cards c ON n.id=c.nid ORDER BY c.did,c.id").fetchall()
    assert len(rows)==1235
    totals=collections.Counter()
    for r in rows:
        model=models[str(r["mid"])]
        name=decks[str(r["did"])]["name"]
        keys=[f["name"] for f in model["flds"]]
        values=r["flds"].split("\x1f")
        assert len(keys)==len(values)
        fields=dict(zip(keys,values))
        sounds=re.findall(r"\[sound:([^\]]+)\]",r["flds"])
        imgs=re.findall(r'<img[^>]+src=["\x27]([^"\x27]+)',r["flds"])
        totals[name]+=1
        print("CARD",json.dumps([r["id"],r["cid"],r["guid"],name,model["name"],fields,[s for s in sounds+imgs if s not in media]],ensure_ascii=False,separators=(",",":")))
    print("TOTALS",json.dumps(dict(totals),ensure_ascii=False))
    for model in models.values():
        print("MODEL",json.dumps([model["name"],[f["name"] for f in model["flds"]],[{"qfmt":t["qfmt"],"afmt":t["afmt"]} for t in model["tmpls"]]],ensure_ascii=False,separators=(",",":")))
