"""What the selections cut by limit 8 (A, step 1, E1) look like: x non-empty, - empty, per stored step; and what E1 grows
through when E3 would stop."""
import pickle,sys
from collections import Counter
sys.path.insert(0,sys.argv[1]); import settings_tables as T
for f in sys.argv[2:]:
    R=[r for r in pickle.load(open(f,'rb')) if r['step']==1]; c=Counter(); after=Counter(); pieces=Counter()
    for r in R:
        s=''.join('-' if t['empty'] else 'x' for t in r['steps'])
        if T.evaluate(r,'A','E1',8)['outcome']=='cut_limit':
            c[(s[:12],r['refEmpty'])]+=1; pieces[r['piece']]+=1
            tail=s[9:]; after['a later non-empty step' if 'x' in tail else 'every later stored step empty']+=1
    n=sum(c.values()); print('##',f,n,'cut at 8, in',len(pieces),'pieces'); print('first 12 steps, whole score empty:',c.most_common(12)); print(dict(after))
    print('steps 0-8 hold no non-empty reading:',sum(v for (s,_),v in c.items() if 'x' not in s[:9]),'; step 8 itself empty:',sum(v for (s,_),v in c.items() if s[8:9]=='-'))
    e3=[r for r in R if T.evaluate(r,'A','E3',None)['outcome']=='cut_E3']; print('cut by E3',len(e3),'of which under E1:',Counter(T.evaluate(r,'A','E1',None)['outcome'] for r in e3))
