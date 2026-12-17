#!/usr/bin/env python3
"""Read the published APKG and report note models and vocabulary layout without changing it."""
import json, sqlite3, tempfile, collections
from pathlib import Path
from zipfile import ZipFile
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp, ZipFile(root/'Anki-Chinesisch.apkg') as z:
    p=Path(tmp)/'collection.anki2'
    p.write_bytes(z.read('collection.anki2'))
    db=sqlite3.connect(p)
    db.row_factory=sqlite3.Row
    models,decks=map(json.loads, db.execute('select models,decks from col').fetchone())
    d=collections.defaultdict(list)
    for n in db.execute('select n.*, c.did,c.ord from notes n join cards c on c.nid=n.id order by n.id'):
        d[(str(n['mid']),str(n['did']),n['ord'])].append(n)
    for (mid,did,ord_),rows in d.items():
        name=decks[did]['name']
        if not name.startswith('Chinese Vocabulary'):
            continue
        model=models[mid]
        print('GROUP',json.dumps({'mid':mid,'deck':name,'ord':ord_,'count':len(rows),'fields':[f['name'] for f in model['flds']],'samples':[{'id':r['id'],'fields':r['flds'].split('\x1f')} for r in rows[:2]]},ensure_ascii=False))
    # Detailed direction fields, with visibility into shared models.
    for (mid,did,ord_),rows in d.items():
        name=decks[did]['name']
        if mid in ('7401800522787','1794593555001'):
            print('USAGE',name,mid,len(rows))
        if not (name.endswith('Chinese to English') or name.endswith('English to Chinese')):
            continue
        for r in rows:
            print('CARD',json.dumps([name,r['id'],*r['flds'].split('\x1f')],ensure_ascii=False))
    for mid in sorted({k[0] for k in d if decks[k[1]]['name'].startswith('Chinese Vocabulary')}):
        model=models[mid]
        print('MODEL',json.dumps({'mid':mid,'name':model['name'],'fields':model['flds'],'templates':model['tmpls'],'css':model['css']},ensure_ascii=False))
