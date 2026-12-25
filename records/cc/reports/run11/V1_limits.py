"""Do the limits 8 and 16, E2 and E3 change answers when the other settings are not the baseline's? M's own evaluate.py on M's own data, per click."""
import sys,os,pickle
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,S+'/M/scripts')
from evaluate import evaluate,pick
C=[c for p in('i','ii','iii') for c in pickle.load(open(f'{S}/M/data/{p}.pkl','rb')) if c['round']<=4]
def ans(c,t,u,r,l):
    k,x=pick(c['runs'],u,l)
    if not x or not x['steps']: return 'none'
    e=evaluate(x,t,r,l)
    return 'undet' if e['outcome']=='undeterminable' else None if e['ans'] is None else tuple(s[:5] for s in x['steps'][e['ans']]['reading'])
for t in 'AB':
    for u in('bar1','bar2','snd1'):
        o={}
        for r,l in(('E1',8),('E1',16),('E2',32),('E3',32)):
            d=[(c['pop'],c['piece'],c['click'],a is None or b is None) for c in C for a,b in [(ans(c,t,u,'E1',32),ans(c,t,u,r,l))] if 'undet' not in(a,b) and a!=b]
            o[f'{r}/{l}']=(len(d),'of them, one side has no answer',sum(x[3] for x in d)); 
            if l==8 and d: print('   ',d)
        print(t,u,o)
