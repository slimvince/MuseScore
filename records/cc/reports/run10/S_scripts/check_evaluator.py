"""The evaluator's own establishment: (1) hand-made step sequences with the outcome worked out from the brief's words;
(2) a second implementation, written over the list of non-empty steps instead of a running count, on every stored run and
every combination; (3) E1's A and B stops against the flag's stopA/stopB on every run (both step sizes)."""
import pickle,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent)); import settings_tables as T
def run(s,n=1,whole=False):   # letters = readings, '-' = empty
    return {'step':n,'steps':[{'k':i,'empty':c=='-','whole':whole and i==len(s)-1,'reading':[] if c=='-' else [(0,1,ord(c),True,c,0,'')]} for i,c in enumerate(s)]}
C=[ # sequence, n, reaches whole, combo (test, rule, limit), outcome, last step, answer
 ('aa',1,0,('A','E1',None),'settled',1,1),('aba',1,0,('A','E1',None),'undeterminable',None,None),
 ('a-aa',1,0,('A','E1',None),'settled',3,3),('a-a',1,0,('A','E2',None),'settled',2,2),('a-aa',1,0,('A','E3',None),'cut_E3',1,0),
 ('--aa',1,0,('A','E3',None),'settled',3,3),('--aa',1,0,('A','E2',None),'settled',3,3),('a-aa',1,0,('B','E2',None),'settled',3,3),
 ('a-b-b',1,0,('A','E2',None),'settled',4,4),('a-----',1,1,('A','E1',None),'whole',5,0),('------',1,1,('A','E1',None),'whole',5,None),
 ('abcdefghijj',1,0,('A','E1',8),'cut_limit',8,8),('abcdefghh',1,0,('A','E1',8),'settled',8,8),('abcdee',2,0,('A','E1',8),'cut_limit',4,4),
 ('ab-------',1,0,('A','E1',8),'cut_limit',8,1),('ab------',1,0,('A','E1',8),'undeterminable',None,None),('ab',1,1,('A','E1',8),'whole',1,1),
 ('aa',1,1,('A','E1',None),'whole',1,1),('abb',1,0,('B','E1',None),'undeterminable',None,None),('abbb',1,0,('B','E1',None),'settled',3,3)]
bad=0
for s,n,w,(t,e,l),o,k,a in C:
    r=T.evaluate(run(s,n,bool(w)),t,e,l); 
    if (r['outcome'],r['k'],r['ans'])!=(o,k,a): bad+=1; print('CASE DIFFERS',s,t,e,l,r,'expected',o,k,a)
print(len(C),'hand cases,',bad,'differ')
def second(r,t,e,l):
    need=T.TESTS[t]; S=r['steps']; n=r['step']; last=S[-1]['k']
    ne=[s['k'] for s in S if not s['empty']]; I={k:T.ident(S[k]['reading']) for k in ne}
    ends=[]                                   # (step, priority, outcome)
    for j in range(need-1,len(ne)):
        w=ne[j-need+1:j+1]
        if all(I[x]==I[w[0]] for x in w) and (e=='E2' or w[-1]-w[0]==need-1): ends.append((w[-1],1,'whole' if S[w[-1]]['whole'] else 'settled')); break
    if e=='E3' and ne:
        g=[s['k'] for s in S if s['empty'] and s['k']>ne[0]]
        if g: ends.append((g[0],0,'cut_E3'))
    if S[-1]['whole']: ends.append((last,2,'whole'))
    if l is not None and l//n<max([last+1]): 
        if l//n+1<=last+1: ends.append((l//n,3,'cut_limit'))
    if not ends: return ('undeterminable',None,None)
    k,_,o=min(ends); a=[x for x in ne if x<=k]
    return (o,k,a[-1] if a else None)
for f in sys.argv[1:]:
    R=pickle.load(open(f,'rb')); d=m=0
    for r in R:
        a,b=(T.evaluate(r,x,'E1',None) for x in 'AB'); d+=((a['k'] if a.get('held') else None,b['k'] if b.get('held') else None)!=(r['stopA'],r['stopB']))
        for t in T.TESTS:
            for e in T.EMPTY:
                for l in T.LIMITS:
                    x=T.evaluate(r,t,e,l); y=second(r,t,e,l)
                    if (x['outcome'],x['k'],x['ans'])!=y:
                        m+=1
                        if m<6: print(Path(f).name,r['piece'],r['index'],r['step'],t,e,l,x,y,''.join('-' if s['empty'] else 'x' for s in r['steps'])[:40],r['end'])
    print(Path(f).name,len(R),'runs; stops unlike the flag\'s:',d,'; combination results unlike the second implementation:',m,'of',len(R)*24)
