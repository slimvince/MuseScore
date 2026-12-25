import runpy,os,sys,json,io,contextlib,statistics as st,pickle,glob
from collections import Counter,defaultdict
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
b=io.StringIO()
with contextlib.redirect_stdout(b): g=runpy.run_path(f'{S}/V1/recompute.py')
raw,replay,rd,sel,D,clicks=(g[x] for x in ('raw','replay','rd','sel','D','clicks'))
print('--- which step answers, baseline, among answers that needed 2 bars or more')
for p in ('i','ii','iii'):
    c=Counter()
    for r in sel(p,'bar1','A').values():
        if 'need' in r and r['need']>=2:
            c[next(s['k'] for s in r['x']['steps'] if not s['empty'] and rd(s['reading'])==r['read'])]+=1
    print(p,dict(c), 'spans',Counter(round(r['need'],2) for r in sel(p,'bar1','A').values() if 'need' in r and r['need']>=2).most_common(6))
print('--- E2, E3 and the limits inside each step and stop test (own replay for E3; E2 = an empty step keeps the count)')
def rep2(x,test,rule,limit=None,u='bar1'):
    need={'A':2,'B':3}[test];run=0;last=None;n={'bar1':1,'bar2':2}.get(u)
    for s in x['steps']:
        if limit and n and s['k']*n>limit: return 'cut',last
        if s['empty']:
            if rule=='E1':run=0
            if rule=='E3' and last is not None:return 'E3',last
            h=False
        else:
            r=rd(s['reading']);run=run+1 if run and r==rd(x['steps'][last]['reading']) else 1;last=s['k'];h=run>=need
        if s['whole'] or h:return 'end',last
    return 'open',last
for u in ('bar1','bar2','snd1'):
  for t in 'AB':
    o=Counter()
    for k,R in raw.items():
        x=R.get(f'{u}@32',R[u]) 
        if not x['steps']: continue
        ans=lambda z,l:None if l is None else rd(z['steps'][l]['reading'])
        b0=ans(x,rep2(x,t,'E1')[1])
        for r in ('E2','E3'): o[r]+=ans(x,rep2(x,t,r)[1])!=b0
        for L in (8,16):
            y=R[u] if L==8 and u=='snd1' else R.get(f'{u}@{L}',R[u]); o[L]+=ans(y,rep2(y,t,'E1',L,u)[1])!=b0
    print(u,t,'answers that differ from E1/32 (of 7396):',{str(a):b for a,b in o.items()})
print('--- bar 0 clicks'); z=[(k,r) for p in ('i','ii') for k,r in sel(p,'bar1','A').items() if clicks[p][k[0]][k[1]]['measure']==0]
print(len(z),'step 0 empty',sum(r['x']['steps'][0]['empty'] if r['x']['steps'] else 1 for _,r in z))
print('--- step 0 span = the click?',Counter((r['x']['steps'][0]['spanStartTick'],r['x']['steps'][0]['spanEndTick'])==(clicks[p][k[0]][k[1]]['start'],clicks[p][k[0]][k[1]]['end']) for p in ('i','ii','iii') for k,r in sel(p,'bar1','A').items() if r['x']['steps']))
print('--- act 7'); A=defaultdict(list); W=defaultdict(list); wall={l.split('\t')[1]:l.split('\t') for l in open(f'{S}/M/act7/log.tsv')}
for rep in ('r1','r2','r3'):
    for f in glob.glob(f'{S}/M/act7/out/{rep}/*'):
        n=os.path.basename(f); p,kind=n.rsplit('__',1)
        if kind.startswith('whole'): W[p].append(float(wall[f'{rep}/{n}'][3])-float(wall[f'{rep}/{p}__load.jsonl'][3]))
        elif kind[:2] in('A_','B_'):
            for l in open(f,encoding='utf-8'):
                x=json.loads(l)
                if x['type']=='selection': A[(kind[:-6],p,x['index'])].append(x['growthMs'])
print('whole median s',{p:round(st.median(v)/1000,1) for p,v in W.items()}, Counter(len(v) for v in A.values()))
for k in sorted({a[0] for a in A}):
    m={a[1:]:st.median(v) for a,v in A.items() if a[0]==k}
    print(k,len(m),'median',round(st.median(m.values())),'largest',round(max(m.values())),'slower',sum(v>st.median(W[a[0]]) for a,v in m.items() if a[0]!='beethoven_sym9_openscore'),'mass',round(min(v for a,v in m.items() if 'mass' in a[0])),round(max(v for a,v in m.items() if 'mass' in a[0])))
F=pickle.load(open(f'{S}/M/facts/iii.pkl','rb'))
print('--- large scores: bars, notes, events');
for p in ('beethoven_sym9_openscore','bach_mass_bwv232_part1'): print(p,'rows',len(F[p]['measures']['rows']),'notes',len(F[p]['notes']),'events',len(F[p]['events']),'end',max(e[2] for e in F[p]['events']))
print('--- S6 list'); L=[l.rstrip('\n').split('\t') for l in open(f'{S}/act9/S6_whole_score_runs.tsv',encoding='utf-8')][1:]
q={}
for r in L:
    a=q.setdefault((r[0],r[1]),[0,0,0.]);a[0]+=1;a[1]+=int(r[3])
    try:a[2]+=float(r[4])
    except ValueError:pass
for k,v in q.items(): print(k,v[0],v[1],round(v[2]/3600,2))
print('--- U'); u=[l.rstrip().split('\t') for l in open(f'{S}/Ucheck/log.tsv')]; print(len(u),Counter(x[3] for x in u))
print('--- O growths that reached the whole piece'); n=t=0; ps=set()
for f in glob.glob(f'{S}/O/measure/*.out'):
    for l in open(f,encoding='utf-8'):
        x=json.loads(l)
        if x['type']=='selection': t+=1; w=any(s['whole'] for s in x['steps']); n+=w; ps|={f} if w else set()
print(n,'of',t,'growths, both builds')
n=0
for k,R in raw.items(): n+=any(s['whole'] for x in R.values() for s in x['steps'])
print('M clicks with a growth over the whole piece (any step size, run under B):',n,Counter(k[0] for k,R in raw.items() if any(s['whole'] for x in R.values() for s in x['steps'])))
print('--- facts-mode and whole runs outside the list'); 
for d in ('Z/sizes','Z/sizes7','M/facts_try'): print(d,[f for f in os.listdir(f'{S}/{d}') if f.endswith('facts.jsonl') or d.endswith('try')])
print('P/e0',os.listdir(f'{S}/P/e0'),'e1',os.listdir(f'{S}/P/e1'))
for nme in ('h_act5.json','ours_hashes_start.json'): 
    j=json.load(open(f'{S}/G0/{nme}')); print(nme,type(j),len(j),list(j)[:2])
