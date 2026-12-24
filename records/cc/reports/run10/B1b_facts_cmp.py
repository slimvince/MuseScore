"""facts_cmp.py DIR_OLD DIR_NEW LABEL : whole-score facts (no decode) of two builds; per population the scores and events that
differ, and whether the values differ or only the order of an event's notes."""
import json,sys
from collections import Counter
from pathlib import Path
A,B=Path(sys.argv[1]),Path(sys.argv[2]); T={}; ex=[]
def facts(f):
    L=[json.loads(x) for x in f.read_text(encoding='utf-8').splitlines() if x.strip()]
    assert L[-1]['type']=='end' and L[-1]['exit']==0,f
    return {k:v for k,v in L[0].items() if not k.endswith('Ms')},[x for x in L if x['type']=='facts'][0]['events']
for fa in sorted(A.rglob('*.jsonl')):
    r=fa.relative_to(A); fb=B/r; t=T.setdefault(r.parts[0],Counter())
    if not fb.exists(): t['missing']+=1; continue
    (ha,ea),(hb,eb)=facts(fa),facts(fb); t['scores']+=1; t['events']+=len(ea)
    if ha!=hb or len(ea)!=len(eb): t['header or length differs']+=1
    d=[(x,y) for x,y in zip(ea,eb) if x!=y]
    v=[1 for x,y in d if x[:13]!=y[:13] or sorted(x[13])!=sorted(y[13])]
    t['scores that differ']+=bool(d); t['events that differ']+=len(d); t['scores with a differing value']+=bool(v); t['events with a differing value']+=len(v); t['events differing outside the notes']+=sum(x[:13]!=y[:13] for x,y in d)
    if d: ex.append((str(r),len(d),len(v)))
print(sys.argv[3]); [print(k,dict(v)) for k,v in T.items()]; print('scores that differ (events, events with a value):',ex)
