"""Counts the schema instance entries per variant folder of data/mozart_sonatas/annotations/ at every commit of a
full clone of https://github.com/DCMLab/schema_annotation_data and compares them with Table 1 of Finkensiep,
Neuwirth and Rohrmeier (ISMIR 2020), the parenthesised counts read as the .min subtypes'. Written 2026-12-14 by the
Cowork session started 12:56 (claude-opus-5-5) for Decision 3 of that day's surface.

Usage: python3 -I schema_annotation_history_census.py <path of a full clone> --all
  --all  every commit reachable from any ref; --fp  first-parent commits of HEAD up to 2021-01-01.
Output, one line per commit: date, hash, total entries, entries in folders Table 1 does not list, the number of the
twenty subtypes whose count differs from Table 1, and (where four or fewer differ) those subtypes as
(count here, Table 1's count). Not established as a measurement tool (#19): a census for a decision surface.
"""
import subprocess, json, sys, collections, posixpath
repo = sys.argv[1]
T = {'doremi.2':5,'fenaroli.2':10,'fenaroli.2.min':3,'fenaroli.2.flipped':43,'fenaroli.2.flipped.min':8,
     'fenaroli.2.melcanon':6,'fenaroli.2.melcanon.min':2,'fenaroli.2.basscanon.min':1,'fonte.2':49,'fonte.2.flipped':2,
     'fonte.2.majmaj':8,'indugio.2':9,'indugio.2.voiceex':5,'lamento.2':2,'lully.2':2,'morte.2':1,'prinner.2':32,
     'quiescenza.2':46,'quiescenza.2.diatonic':6,'solfami.2':4}
def g(*a): return subprocess.run(['git',*a],cwd=repo,capture_output=True,check=True).stdout
commits = g('log','--first-parent' if '--fp' in sys.argv else '--all','--format=%H %ad','--date=iso-strict','--until=2021-01-01T00:00:00+00:00').decode().split('\n')
commits = [c.split() for c in commits if c]
if '--all' in sys.argv: commits = [c.split() for c in g('log','--all','--format=%H %ad','--date=iso-strict').decode().split('\n') if c]
rows=[]
for h,d in commits:
    names=[n for n in g('ls-tree','-r','--name-only',h,'--','data/mozart_sonatas/annotations').decode().split('\n') if n.endswith('.json')]
    out=g('cat-file','--batch',) if False else subprocess.run(['git','cat-file','--batch'],cwd=repo,input=''.join(f'{h}:{n}\n' for n in names).encode(),capture_output=True).stdout
    i=0;c=collections.Counter()
    for n in names:
        nl=out.index(b'\n',i);hdr=out[i:nl].split()
        if hdr[1]==b'missing': i=nl+1; continue
        size=int(hdr[2]);body=out[nl+1:nl+1+size];i=nl+2+size
        try: dj=json.loads(body)
        except Exception: continue
        if isinstance(dj,dict) and 'instances' in dj: c[posixpath.basename(posixpath.dirname(n))]+=len(dj['instances'])
    total=sum(c.values()); outside=sum(v for k,v in c.items() if k not in T)
    diff={k:(c.get(k,0),T[k]) for k in T if c.get(k,0)!=T[k]}
    rows.append((d,h[:10],total,outside,len(diff),diff))
for r in rows: print(r[0][:19],r[1],'total',r[2],'outside',r[3],'subtypes differing',r[4], r[5] if r[4]<=4 else '')
