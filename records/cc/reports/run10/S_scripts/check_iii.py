"""Item 2's establishment: the re-run's (iii) step-2 runs against run 9's, on the raw output.
Compared per selection: every step (all fields but reusedReference and the ...Ms fields: reading, empty, counted, changed,
spans, oursDocument), stopA, stopB, end; and each score's reference. A run a time cap ended is compared on the steps both
have, and listed. usage: check_iii.py RUN9_DIR NEW_DIR OUT"""
import json,sys
from pathlib import Path
A,B,OUT=map(Path,sys.argv[1:4]); CAP=('capSelection','capScore'); out=[]; ok=True; eq=n=0; cut=[]; steps=0
def strip(v):
    if isinstance(v,dict): return {k:strip(x) for k,x in v.items() if not k.endswith('Ms') and k not in ('reusedReference','decodedForSelection')}
    return [strip(x) for x in v] if isinstance(v,list) else v
def load(p):
    L=[json.loads(x) for x in p.read_text(encoding='utf-8').splitlines() if x.strip()]
    return {(s['index'],s['step']):s for s in L if s['type']=='selection'},next((s for s in L if s['type']=='reference'),None),L[-1]['type']
for f in sorted(A.glob('*.jsonl')):
    g=B/f.name
    if not g.exists(): ok=False; out.append(f'{f.stem}: NOT RUN'); continue
    x,rx,_=load(f); y,ry,last=load(g)
    if last!='end': out.append(f'{f.stem}: the re-run ended "{last}"')
    if ry is None: out.append(f'{f.stem}: no reference in the re-run')
    elif strip(rx)!=strip(ry): ok=False; out.append(f'{f.stem}: REFERENCE DIFFERS')
    for i in sorted({k[0] for k in x}):
        n+=1; a=x[(i,2)]; b=y.get((i,2)); c=y.get((i,1))
        if b is None or c is None: cut.append((f.stem,i,'missing')); out.append(f'{f.stem} {i}: missing from the re-run (step 1 {c is not None}, step 2 {b is not None})'); continue
        if b['end'] in CAP or c['end'] in CAP: cut.append((f.stem,i,f"step 1 {c['end']} after {len(c['steps'])} steps, step 2 {b['end']} after {len(b['steps'])}"))
        sa,sb=strip(a['steps']),strip(b['steps']); m=min(len(sa),len(sb)); same=sa[:m]==sb[:m]; steps+=m
        if a['end'] not in CAP and b['end'] not in CAP: same&=(len(sa),a['stopA'],a['stopB'],a['end'])==(len(sb),b['stopA'],b['stopB'],b['end'])
        else:
            if (a['end'] in CAP)!=(b['end'] in CAP) or len(sa)!=len(sb): out.append(f"{f.stem} {i}: capped; run 9 {a['end']} after {len(sa)} steps, the re-run {b['end']} after {len(sb)}; common steps equal {sa[:m]==sb[:m]}")
            q=lambda s: s if s is not None and s<m else None
            same&=(q(a['stopA']),q(a['stopB']))==(q(b['stopA']),q(b['stopB']))
        eq+=same; ok&=same
        if not same: out.append(f'{f.stem} {i}: DIFFERENT')
out.append(f'{eq} of {n} selections equal to run 9 at step 2 ({steps} steps compared)')
out.append(f'pairs cut by a cap: {len(cut)} of {n} ({100*len(cut)/n:.1f} %; the bar is 10 %)'); out+=[f'  {c}' for c in cut]
out.append('OVERALL: '+('PASS' if ok and len(cut)<=n/10 else 'FAIL')); OUT.write_text('\n'.join(out)+'\n',encoding='utf-8'); print('\n'.join(out))
