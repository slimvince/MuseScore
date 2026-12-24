"""Diagnosis: is step 2's 100.00 % real? For each selection with both step sizes: the readings at the SAME extent (the same
span) from the two runs must be equal; and both runs' readings at each extent against the whole-score reading."""
import pickle,sys
from collections import Counter,defaultdict
sys.path.insert(0,sys.argv[1]); import settings_tables as T
for f in sys.argv[2:]:
    by=defaultdict(dict)
    for r in pickle.load(open(f,'rb')): by[(r['piece'],r['index'])][r['step']]=r
    lo=min(s for v in by.values() for s in v); same=Counter(); ex=[]; acc=defaultdict(Counter); refs=Counter(); vs=Counter()
    for key,v in by.items():
        if len(v)<2: continue
        x,y=v[lo],v[2*lo]; refs['same ref' if x['ref'] is y['ref'] or x['ref']==y['ref'] else 'other ref']+=1
        X={s['k']*lo:s for s in x['steps']}; Y={s['k']*2*lo:s for s in y['steps']}
        for e in sorted(set(X)&set(Y)):
            q=(X[e]['reading']==Y[e]['reading'],X[e]['empty']==Y[e]['empty'],X[e]['whole']==Y[e]['whole']); same[(e,q)]+=1
            if not all(q) and len(ex)<5: ex.append((key,e,q,X[e]['reading'][:3],Y[e]['reading'][:3]))
        for nm,Z in (('step lo run',X),('step 2lo run',Y)):
            for e,s in Z.items():
                if x['ref'] and s['reading']: acc[nm][(e,T.ident(s['reading'])==T.ident(x['ref']))]+=1
        for nm,run,t in (('A lo',x,'A'),('B lo',x,'B'),('A 2lo',y,'A'),('B 2lo',y,'B')):
            e=T.evaluate(run,t,'E1',None)
            if e['ans'] is not None and x['ref']:
                eq=T.ident(run['steps'][e['ans']]['reading'])==T.ident(x['ref']); vs[(nm,'equal to whole' if eq else 'differs')]+=1
    print('##',f); print('refs',dict(refs)); print('same extent, (reading, empty, whole) equal:',dict(same)); print('examples',ex)
    for nm in acc: print(nm,{e:(acc[nm][(e,True)],acc[nm][(e,False)]) for e in sorted({k[0] for k in acc[nm]})[:12]})
    print('answers against the whole-score reading',dict(vs))
