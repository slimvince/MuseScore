"""Draw the step-7 spot-check sample of reading_pass/research_sorting.md (2026-12-09).
Usage: python3 -I spot_check_sample.py <research_sorting.md> <research_ledger.md> <out.json>
Rule: every row of a table headed "Identifier" or "New item" is a placement row; rows are grouped by
their numbered batch; from each batch one row is drawn (random.seed(20261209)), from the rows classed
"Our current method rules otherwise" or "Alternative path or building block" where the batch has any;
a batch of more than 15 rows gets a second row drawn from the rest."""
import sys,re,json,random,collections
S,LED,OUT=sys.argv[1:4]
L=open(S,encoding='utf-8').read().split('\n')
rows=[];cur=None;batch=None
for i,l in enumerate(L):
    if l.startswith('## '): batch=l[3:60]; cur=None
    if l.startswith('|') and i+1<len(L) and re.match(r'^\|\s*-',L[i+1]):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        cur=c if c[0] in('Identifier','New item') else None; continue
    if cur and l.startswith('|') and not re.match(r'^\|\s*-',l):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        d=dict(zip(cur,c)); d['_line']=i+1; d['_batch']=batch; d['_id']=c[0]; rows.append(d)
    elif cur and not l.startswith('|'): cur=None
src={}
for l in open(LED,encoding='utf-8').read().split('\n')[60:441]:
    if l.startswith('| ') and not l.startswith('| Identifier'):
        c=[x.strip() for x in l.strip('|').split('|')]; src[c[0]]=c[3]
by=collections.OrderedDict()
for r in rows:
    m=re.match(r'Batch (\d+)',r['_batch'] or '')
    if m: by.setdefault(int(m.group(1)),[]).append(r)
random.seed(20261209)
pref=('Our current method rules otherwise','Alternative path or building block')
out=[]
for b,rs in by.items():
    p=[r for r in rs if any(k in r.get('Class','') for k in pref)]
    pick=random.choice(p if p else rs); out.append(pick)
    if len(rs)>15: out.append(random.choice([r for r in rs if r is not pick]))
json.dump([dict(s,_src=src.get(s['_id'])) for s in out],open(OUT,'w'))
print(len(rows),'placement rows;',len(by),'batches;',len(out),'drawn:',' '.join(s['_id'] for s in out))
