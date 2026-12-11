"""Build a re-check packet for one batch of reading_pass/research_sorting.md (ruling B of 2026-12-09, 22:47).
Usage: python3 -I recheck_packet.py <MS root> <antigravity root> <batch number>[.<part>] <out.md> [extra identifier ...]
A batch number alone takes every '## Batch N' section; N.k takes only the k-th of them (counted from 1), for a batch
sorted in several parts (added 2026-12-09 for Batch 13, whose whole packet is too large for one reader).
Extra identifiers (e.g. one a spot-check found missing) are cut and added to section D like the named ones.
The packet holds: the procedure's path and class definitions (its section 3); the batch's whole text in the sorting
file (every part); the research text each row's ledger line points at (lines -15..+45 of that line, merged per file),
and every research file named in a batch heading in backticks whole when it is at most 40,000 bytes; and the text of
every statement, open question or section the batch names, cut from the specification files (at most 120 lines each,
truncation stated). Identifiers it cannot find are listed, never guessed."""
import sys,re,os,collections
MS,AG,BA,OUT=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]
B=int(BA.split('.')[0]);PART=int(BA.split('.')[1]) if '.' in BA else 0
rd=lambda p: open(p,encoding='utf-8').read().split('\n')
S=rd(os.path.join(MS,'reading_pass/research_sorting.md'))
# batch text: every '## Batch N' section, up to the next '## '
sec=[];on=False;k=0
for l in S:
    if l.startswith('## '):
        on=bool(re.match(r'## Batch %d\b'%B,l))
        if on: k+=1
        if PART and k!=PART: on=False
    if on: sec.append(l)
btxt='\n'.join(sec)
# row identifiers
ids=[]
for l in sec:
    if l.startswith('| ') and not re.match(r'^\|\s*(-|Identifier|New item|Research file)',l):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if c[0] not in ids: ids.append(c[0])
# ledger lookup
led={}
for l in rd(os.path.join(MS,'reading_pass/research_ledger.md')):
    if l.startswith('| ') and '`' in l:
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        m=re.match(r'`([^`]+):(\d+)`',c[3]) if len(c)>3 else None
        if m: led.setdefault(c[0],(m.group(1),int(m.group(2))))
want=collections.defaultdict(set);missing_src=[]
fileids=[]
for i in ids:
    fm=re.fullmatch(r'`([^`]+)`',i)
    if fm:  # a row whose identifier is a research file (the group batches): the file itself, not the ledger's
        fileids.append(fm.group(1)); continue  # pointer back into this sorting file (fixed 2026-12-09)
    if i in led:
        f,n=led[i]; want[f].update(range(max(1,n-15),n+46))
    else: missing_src.append(i)
whole=[]
for l in sec:
    if l.startswith('## '):
        for f in re.findall(r'`([^`]+\.md)`',l):
            p=os.path.join(AG,f)
            if os.path.exists(p) and os.path.getsize(p)<=40000 and f not in whole: whole.append(f)
for f in fileids:
    p=os.path.join(AG,f)
    if os.path.exists(p) and os.path.getsize(p)<=40000:
        if f not in whole: whole.append(f)
    elif os.path.exists(p): want[f].update(range(1,81)); missing_src.append(f+' (larger than 40,000 bytes: first 80 lines only)')
    else: want[f].update([1])
# specification lookup
SPEC={'L2':'cowork_derived_specification_l2_2026_10_10.md','L3':'cowork_derived_specification_l3_2026_11_08.md',
 'L01':'cowork_derived_specification_l0_l1_2026_09_03.md','AX':'cowork_derived_specification_voice_leading_axis_2026_12_02.md',
 'MD':'cowork_derived_specification_measurement_design_2026_12_09.md','FW':'FRAMEWORK.md'}
SL={k:rd(os.path.join(MS,v)) for k,v in SPEC.items()}
pat=re.compile(r'(OQ-L2-\d+|OQ-L3-\d+|OQ-M\d+|OQ-\d+|L2-S\d+|L3-S\d+|M-S\d+|(?<![\w-])S-\d+|SP-\d+|MP-\d+|PW-\d+|VC-\d+|DP-[A-Z]\b|DP\d+|§S\d+|§\d+(?:\.\d+)?)')
refs=[]
for m in pat.finditer(btxt):
    r=m.group(1)
    if r not in refs: refs.append(r)
for r in sys.argv[5:]:
    if r not in refs: refs.append(r)
def home(r):
    if r.startswith(('OQ-L2','L2-S')): return 'L2'
    if r.startswith(('OQ-L3','L3-S')): return 'L3'
    if r.startswith(('OQ-M','M-S')): return 'MD'
    if r.startswith(('SP-','MP-','PW-','VC-')): return 'AX'
    if r.startswith(('DP','§')): return 'FW'
    return 'L01'
BOUND=re.compile(r'^(#{1,6} |\*\*(?:[A-Z]{1,3}\d*-[A-Z]*\d+[a-z]?|DP-?[A-Z0-9]+|\d+\.\d+|C-\d+)[\s.—]|- \*\*(OQ|DP|M-S|C-)|---\s*$)')
def find(r):
    L=SL[home(r)];e=re.escape(r.lstrip('§'))
    if r.startswith('§S'): ps=[r'^## %s\.'%e]
    elif r.startswith('§'): ps=[r'^#{2,4} %s '%e, r'^\*\*%s '%e]
    else: ps=[r'^\*\*%s[.\s—]'%e, r'^- \*\*%s[\s(.★]'%e, r'^#{2,4} .*statement %s\b'%e, r'^#{2,4} %s\b'%e]
    for p in ps:
        for i,l in enumerate(L):
            if re.match(p,l):
                j=i+1
                lvl=len(l)-len(l.lstrip('#')) if l.startswith('#') else 0
                while j<len(L):
                    x=L[j]
                    if lvl and x.startswith('#') and len(x)-len(x.lstrip('#'))<=lvl: break
                    if not lvl and BOUND.match(x): break
                    j+=1
                cut=j-i>120
                return home(r),i+1,L[i:min(j,i+120)],cut
    return None
out=['# Re-check packet, Batch %s'%BA,'','## A. The procedure: paths, classes and destinations (`cowork_research_placement_procedure_2026_12_02.md` §3)','']
P=rd(os.path.join(MS,'cowork_research_placement_procedure_2026_12_02.md'))
a=[i for i,l in enumerate(P) if l.startswith('## 3.')][0]; b=[i for i,l in enumerate(P) if l.startswith('## 4.')][0]
out+=P[a+1:b]
out+=['','## B. The batch as sorted (`reading_pass/research_sorting.md`)','']+sec
out+=['','## C. The research text','']
for f in whole:
    out+=['### %s (whole file)'%f,'```']+rd(os.path.join(AG,f))+['```','']
for f,ln in want.items():
    if f in whole: continue
    p=os.path.join(AG,f)
    if not os.path.exists(p): out+=['### %s — NOT AVAILABLE in the staged copy'%f,'']; continue
    L=rd(p); ls=sorted(x for x in ln if x<=len(L)); runs=[]
    for x in ls:
        if runs and x==runs[-1][1]+1: runs[-1][1]=x
        else: runs.append([x,x])
    for s,e in runs:
        out+=['### %s, lines %d to %d'%(f,s,e),'```']+['%d: %s'%(k,L[k-1]) for k in range(s,e+1)]+['```','']
if missing_src: out+=['Rows with no ledger line, or with research text cut: '+', '.join(missing_src),'']
out+=['## D. Our statements the batch names','']
unres=[]
for r in refs:
    h=find(r)
    if not h: unres.append(r); continue
    k,ln,txt,cut=h
    out+=['### %s — `%s` line %d%s'%(r,SPEC[k],ln,' (cut at 120 lines)' if cut else '')]+txt+['']
out+=['Identifiers named in the batch and not found by the packet tool (look them up only if a verdict needs it; never guess their text): '+(', '.join(unres) or 'none')]
open(OUT,'w',encoding='utf-8').write('\n'.join(out)+'\n')
print('rows',len(ids),'| research files whole',whole,'| excerpted',[f for f in want if f not in whole],'| no source',missing_src)
print('refs',len(refs),'unresolved',unres,'| bytes',os.path.getsize(OUT))
