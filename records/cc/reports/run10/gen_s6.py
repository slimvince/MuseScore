"""Rule 11: every run that analyzes a whole score (or, 'mixed', holds some that do), from the runs' own logs."""
import collections, glob, os, re
S='C:/Users/vince/AppData/Local/Temp/claude/s/712743335681/scratchpad/'
rd=lambda p: open(S+p,encoding='utf-8',errors='replace').read()
R=[]   # who, what, kind, wall
def add(w,x,k,t): R.append((w,x.replace('\\','/').replace(S,''),k,f'{float(t):.1f}'))
for tag,f in [('act 2','G0/act2_times.md')]+[('proof '+re.split(r'[\\/]',p)[-2],os.path.relpath(p,S)) for p in sorted(glob.glob(S+'act4/*/times.md'))]:
    for l in rd(f).splitlines():
        p=[x.strip() for x in l.split('|')]
        if len(p)>4 and re.fullmatch(r'[\d.]+',p[3]): add(tag,'corpus pass, 352 chorales: '+p[1],'whole score',p[3])
for f in ['G0/suite_start/summary.md']+[os.path.relpath(p,S) for p in sorted(glob.glob(S+'act4/*/suite/summary.md'))]:
    t=rd(f); lab=re.split(r'[\\/]',f)[1]; lab='start' if lab=='suite_start' else lab
    for l in t[t.index('|---'):].splitlines()[1:]:
        p=[x.strip() for x in l.split(' | ')]
        if len(p)>=4 and not p[0].startswith('| unittest'): add('suite '+lab,p[0].lstrip('| '),'mixed',p[-1].rstrip(' |'))
for tag,f in [('act 2 dump '+re.sub(r'.*base(\d).*',r'\1',x),x) for x in sorted(set(glob.glob(S+'F/*dump*.log')))]+[('proof dump '+re.split(r'[\\/]',p)[-2],p) for p in sorted(glob.glob(S+'act4/*/dump.log'))]:
    for l in open(f,encoding='utf-8',errors='replace'):
        m=re.match(r'\s+(\S+)\s+OK\s+([\d.]+) s',l)
        if m: add(tag,'legacy dump '+m.group(1),'whole score',m.group(2))
for f in ['R/run_start1.txt','R/run_start2.txt']+[os.path.relpath(p,S) for p in sorted(glob.glob(S+'act5/run_*.txt'))]:
    for l in rd(f).splitlines():
        m=re.match(r'\s+(\S+)\s+(\S+)\s+exit \d+.*?([\d.]+) s$',l)
        if m: add({'R/run_start1.txt':'R, first run','R/run_start2.txt':'R, second run'}.get(f,'act 5, '+re.split(r'[\\/]',f)[-1][4:-4]),m.group(1)+' '+m.group(2),'whole score',m.group(3))
for l in rd('S/iii/log.tsv').splitlines():
    p=l.split('\t'); add('S (iii) re-run',os.path.basename(p[0]),'growth, with the whole-score reference',p[4])
for l in rd('B2/parity/runs.tsv').splitlines():
    p=l.split('\t'); add('B2 parity',p[0].split('/out/')[-1],'growth' + (', with the whole-score reference' if '/growth/' in p[0] else ''),p[4])
odd=[]
for l in rd('B1b/runs.tsv').splitlines():
    p=l.split('\t')
    if 'whole' in p[0].replace('\\','/').split('/'):
        try: add('B1-2',p[0].split('B1b')[-1],'whole score or growth',[x for x in p[1:] if re.fullmatch(r'\d+\.\d+',x)][0])
        except IndexError: odd.append(l)
for l in rd('B3/runs.tsv').splitlines():
    p=l.split('\t')
    if p[2]!='no': add('B3',p[1]+' '+os.path.basename(p[5])+' '+(p[6][:80] if len(p)>6 else ''),{'yes':'whole score','mixed':'mixed'}[p[2]],p[3])
for l in rd('act7/log.tsv').splitlines():
    p=l.split('\t')
    if '__whole' in p[1]: add('act 7',p[1],'growth, with the whole-score decode',p[3])
import sys; sys.path.insert(0, S+'act9'); import gen_s6_more
gen_s6_more.more(S, rd, add, R)
open(S+'act9/S6_whole_score_runs.tsv','w',encoding='utf-8',newline='\n').write('run\twhat\tkind\twall s\n'+''.join('\t'.join(r)+'\n' for r in R))
o=gen_s6_more.table(R)
open(S+'act9/S6_table.md','w',encoding='utf-8',newline='\n').write('\n'.join(o)+'\n'); print('\n'.join(o)); print('odd',odd[:3],len(R))
