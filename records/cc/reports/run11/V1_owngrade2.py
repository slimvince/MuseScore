"""V1's own grading of the baseline answers of (ii) from the DCML tables: root and local key, no run-10 or tools/ code."""
import csv,json,os,re,io,contextlib,runpy
from collections import Counter
from fractions import Fraction as F
S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pops=json.load(open('C:/Users/vince/AppData/Local/Temp/claude/s/821864855154/scratchpad/S/setup/populations.json',encoding='utf-8'))
b=io.StringIO()
with contextlib.redirect_stdout(b): g=runpy.run_path(f'{S}/V1/recompute.py')
base=g['sel']('ii','bar1','A')
PC=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11); MAJ=[0,2,4,5,7,9,11]; MIN=[0,2,3,5,7,8,10]; R=dict(I=0,II=1,III=2,IV=3,V=4,VI=5,VII=6)
def note(s): return (PC[s[0].upper()]+s.count('#')-s[1:].count('b'))%12, s[0].isupper()
def rel(num,t,maj):
    m=re.fullmatch(r'([#b]*)([ivIV]+)',num); d=(MAJ if maj else MIN)[R[m[2].upper()]]
    return (t+d+m[1].count('#')-m[1].count('b'))%12, m[2].isupper()
print(list(csv.reader(open(pops['ii'][0]['tsv'],encoding='utf-8'),delimiter='\t'))[0])
tot=Counter(); noq=0; diffs=[]
for p in pops['ii']:
    rows=list(csv.DictReader(open(p['tsv'],encoding='utf-8'),delimiter='\t'))
    if not rows or 'quarterbeats' not in rows[0]: noq+=1; continue
    L=[]
    for r in rows:
        try: q=F(r.get('quarterbeats_all_endings') or r['quarterbeats'])
        except Exception: continue
        try:
            t,m=note(r['globalkey']); lk=t,m
            for x in reversed(r['localkey'].split('/')): lk=rel(x,*lk)
            root=None if r['root'] in('',None) else (lk[0]+7*int(float(r['root'])))%12
        except Exception: continue
        L.append((int(q*480),root,lk))
    L.sort(key=lambda z:z[0])
    for k,r in base.items():
        if k[0]!=p['id'] or not r.get('g'): continue
        c=g['clicks']['ii'][p['id']][k[1]]; a,e=c['start'],c['end']
        steps=r['x']['steps'][r['ans']]['reading']; cut=sorted({a,e}|{x[0] for x in L if a<x[0]<e}|{t for s in steps for t in (s['start'],s['end']) if a<t<e})
        v=[0,0,0,0]
        for t0,t1 in zip(cut,cut[1:]):
            h=[x for x in L if x[0]<=t0]; o=[s for s in steps if s['start']<=t0<s['end']]
            if not h or not o or h[-1][1] is None: continue
            h=h[-1]; o=o[0]; w=t1-t0
            v[0 if o['rootPc']==h[1] else 1]+=w; v[2 if (o['tonicPc'],o['isMajor'])==h[2] else 3]+=w
        m=(r['g'][0],r['g'][1],r['g'][4],r['g'][5]); tot['clicks']+=1; tot['root same']+=v[:2]==list(m[:2]); tot['key same']+=v[2:]==list(m[2:])
        for n,x,y in zip(('Ra','Rd','Ka','Kd'),v,m): tot['mine '+n]+=x; tot['M '+n]+=y
        if v!=list(m) : diffs.append((p['id'],k[1],v,m,[(x[0],x[1],x[2]) for x in L if x[0]<=a][-1:],[(o['start'],o['rootPc'],o['tonicPc'],o['romanNumeral']) for o in steps][:2],(a,e)))
print('movements without quarterbeats',noq); print(dict(tot))
print('root mine %.2f M %.2f; key mine %.2f M %.2f'%tuple(100*tot[f'{w} {q}a']/(tot[f'{w} {q}a']+tot[f'{w} {q}d']) for q in 'RK' for w in ('mine','M')))

ug=[d for d in diffs if not sum(d[2])]; df=[d for d in diffs if sum(d[2])]
print('ungraded by mine',len(ug),'both graded, differ',len(df),'movements',len({d[0] for d in df}))
print(Counter(d[0] for d in df).most_common(25))
print('by corpus',Counter(d[0].split('__')[0] for d in df))
for d in df[::25]: print(d)
