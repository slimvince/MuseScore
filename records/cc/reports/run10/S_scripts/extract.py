"""extract.py - the compact step data of growth runs (no grading).
usage: extract.py --populations FILE --runs DIR --pop P --out FILE.pkl
One dict per (piece, selection, step size): every field the settings tables read. Reads only stored outputs."""
import argparse,json,pickle
from pathlib import Path
ap=argparse.ArgumentParser()
for a in ('--populations','--runs','--pop','--out'): ap.add_argument(a,required=True)
a=ap.parse_args()
MS=('sliceMs','loadMs','decodeMs','assemblyMs')
def rd(r): return [(c['start'],c['end'],c['tonicPc'],c['isMajor'],c['classKey'],c['rootPc'],c['quality'],c['romanNumeral']) for c in r]
runs=[];errors=0;pieces=0;trunc=[];reuse_bad=0;reused=0;noref=[]
for p in json.loads(Path(a.populations).read_text(encoding='utf-8'))[a.pop]:
    f=Path(a.runs)/a.pop/f"{p['id']}.jsonl"
    if not f.exists(): continue
    L=[json.loads(x) for x in f.read_text(encoding='utf-8').splitlines() if x.strip()]; pieces+=1
    ref=next((x for x in L if x['type']=='reference'),None)
    if L[-1]['type']!='end': trunc.append((p['id'],L[-1]['type']))
    if ref is None: noref.append(p['id'])
    rs={s['index']:rd(s['reading']) for s in ref['selections']} if ref else {}
    for s in (x for x in L if x['type']=='selection'):
        if 'error' in s: errors+=1; continue
        st=[]
        for t in s['steps']:
            if t['reusedReference']:
                reused+=1
                reuse_bad+= ref is None or any(t[m]!=ref[m] for m in ('loadMs','decodeMs','assemblyMs'))
            st.append(dict(k=t['k'],empty=t['empty'],counted=t['counted'],whole=t['whole'],ms=sum(t[m] for m in MS),
                           decodeMs=t['decodeMs'],reading=rd(t['reading'])))
        assert [t['k'] for t in st]==list(range(len(st)))
        runs.append(dict(piece=p['id'],index=s['index'],step=s['step'],lo=s['lo'],hi=s['hi'],a=s['selStartTick'],b=s['selEndTick'],
            end=s['end'],stopA=s['stopA'],stopB=s['stopB'],steps=st,ref=rs.get(s['index']),refEmpty=ref is not None and ref['nSegments']==0,
            refMs=sum(ref[m] for m in MS[1:]) if ref else None,keySigs=s['keySigInRange'],parity=s['producerParity']))
pickle.dump(runs,open(a.out,'wb'))
print(a.pop,'pieces',pieces,'runs',len(runs),'errors',errors,'truncated',trunc,'no reference',noref,'reused steps',reused,'reused with other times',reuse_bad,
      'parity false',sum(r['parity'] is False for r in runs))
from collections import Counter
print(Counter((r['step'],r['end']) for r in runs))
print('settled A on a blank in-selection reading',sum(r['stopA'] is not None and not r['steps'][r['stopA']]['reading'] for r in runs),
 'steps non-empty with blank reading',sum(not t['empty'] and not t['reading'] for r in runs for t in r['steps']))
