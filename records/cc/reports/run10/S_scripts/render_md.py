"""render_md.py - S_settings_tables.md from S_settings_tables.json (no figure is typed). usage: render_md.py JSON MD"""
import json,sys
from pathlib import Path
R=json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')); A=R['_about']; o=[]
D='paired differences against the baseline'
def pc(v,sign=False):
    if v is None or v[0] is None: return '-'
    f='{:+.2f}' if sign else '{:.2f}'
    iv='' if v[1] is None else f" [{f.format(100*v[1])}, {f.format(100*v[2])}]"
    return f.format(100*v[0])+iv
def num(v,d=2,sign=False):
    if v is None or v[0] is None: return '-'
    f=('{:+.%df}' if sign else '{:.%df}')%d
    return f.format(v[0])+('' if v[1] is None else f" [{f.format(v[1])}, {f.format(v[2])}]")
def table(head,rows):
    o.append('| '+' | '.join(head)+' |'); o.append('|'+'---|'*len(head)); o.extend('| '+' | '.join(str(c) for c in r)+' |' for r in rows); o.append('')
def name(t,s,e,l): return f"{t}, step {s}, {e}, "+('no limit (reference)' if l is None else f'limit {l}')
BASE=name('A',1,'E1',None)
MAIN=[BASE,name('B',1,'E1',None),name('A',1,'E2',None),name('A',1,'E3',None)]+[name('A',1,'E1',l) for l in (8,16,32)]
STEP=[BASE,name('A',2,'E1',None)]
o+=['# The four settings graded (run 10, piece S)','',
 f"Generated from `S_settings_tables.json` by `render_md.py`; no figure is typed. Every figure is followed by its 95 % interval by resampling pieces ({A['draws']} draws, seed {A['seed']}, percentile). The baseline is **{BASE}** (run 9's rule A). Paired differences are in percentage points over the selections determinable (and, for readings, answered) under both. No row is a recommendation (rule 14).",'',
 'A and B are the stop tests (two and three equal consecutive readings); the step is in bars on each side; E1, E2 and E3 are the empty-step rules; the limit is in bars on each side. "No limit" is a reference only. The stop test compares the key cells of the reading (bounds, tonic, mode, class key), not chord roots and qualities.','',
 'An interval of zero width ([100.00, 100.00], [+0.00, +0.00]) means that every resampled value is the same because the data hold no differing case. It is not a statement that the uncertainty is zero.','']
if A['grader state (ii)']=='none': o+=['**(ii) Roman numeral and local key: PENDING piece G.**','']
elif A['grader state (ii)']=='held': o+=["**(ii) Roman numeral: from a held patch** (G-1, applied in S's worktree; held because it moves a8). The root and local-key columns do not depend on it. G's findings: the exact numeral figure is still too low by at most 0.032 points (at most 0.096 in one corpus), where both sides write the same augmented sixth on different roots. **(i) is graded with the landing's grader, without the patch.**",'']
if A['grader state (ii)']!='none' and A['ii local key established by G']=='yes': o+=['**(ii) local key:** G established how the DCML key labels are resolved to a tonic and a mode; how our keys are compared with them is not covered by that check.','']
if A['grader state (ii)']!='none' and A['ii local key established by G']!='yes': o+=['**(ii) local key: NOT ESTABLISHED by G; not given.**','']
def block(T,frame,names,human):
    X=T[frame]; F=lambda n,k: X[n].get(k)
    table(['combination','n','settled %','reached the whole score %','cut off by the limit %','cut off by E3 %','no answer (n)','undeterminable (n)','another answer than the baseline (n)'],
      [[n,X[n]['selections']]+[pc(F(n,k)) for k in ('settled','reached the whole score','cut off by the limit','cut off by E3')]+[F(n,'no answer, count'),F(n,'undeterminable, count'),F(n,"selections whose answer differs from the baseline's")] for n in names])
    table(['combination']+[f'settled extent, {q} (bars)' for q in ('median','90th','largest')]+[f'whole growth, {q}' for q in ('median','90th','largest')]+['cost: mean ms per selection','cost against one whole-score decode','cost ratio to the baseline (paired)'],
      [[n]+[num(F(n,f'{e}, {q}'),0) for e in ('extent where settled','extent of the growth (every determinable selection)') for q in ('median','90th percentile','largest')]+[num(F(n,'cost under load, mean ms per selection'),0),num(F(n,'cost under load, against one whole-score decode per selection'),3),num(F(n,'cost under load, ratio to the baseline (paired)'),3)] for n in names])
    w='agreement with the whole-score reading, '
    table(['combination: agreement with the whole-score reading','n','tonic %','mode %','chord %','all three %','all three: paired difference','whole-score reading empty (n)','of these answered %'],
      [[n,F(n,'selections compared with the whole-score reading')]+[pc(F(n,w+k)) for k in ('tonic','mode','chord','all_three')]+[pc(X[n][D][w+'all_three'],True),F(n,'selections whose whole-score reading is empty'),pc(F(n,'answered where the whole-score reading is empty'))] for n in names])
    for h,lab in (('root','root'),('rn','Roman numeral'),('key_local','local key')):
        if h not in human: continue
        table([f'combination: {lab} against the human analysis','n answered','all answered %','n common','common set %',"baseline on the common set %",'paired difference','whole-score reading, every selection %'],
          [[n,F(n,'human: selections answered (all)'),pc(F(n,f'human: {h}, all answered')),F(n,'human: selections in the common set'),pc(F(n,f'human: {h}, common set')),pc(F(n,f"human: {h}, common set, the baseline's figure")),pc(X[n][D][f'human: {h}, common set'],True),pc(F(n,f'human: {h}, the whole-score reading (reference, every selection)'))] for n in names])
T0={'i':'(i) Bach chorales','ii':'(ii) the DCML corpora','iii':'(iii) the large scores'}
for p in ('i','ii','iii'):
    if p not in R: o+=[f'## {T0[p]}: PENDING','']; continue
    T=R[p]; X=T['all'][BASE]; H=[h for h in ('root','rn','key_local') if f'human: {h}, all answered' in X]
    o+=[f"## {T0[p]}: {T['pieces']} pieces, {T['selections']} selections",'']
    if p=='iii': o+=['(iii) has no human analysis; it is compared only with the whole-score reading.','']
    if H: o+=[f"Share of the answered selections' duration that the human grading covers, baseline: {pc(X[chr(104)+'uman: share of the selections'+chr(39)+' duration graded (all)'])} %.",'']
    o+=['### Stop test, empty step and limit, one at a time (step 1, every selection)','']; block(T,'all',MAIN,H)
    o+=[f"### Step, on the {T['pairs compared']} selections with both steps"+(f" (pairs cut by a time cap and left out: {T['pairs a cap cut']} of {T['selections with both steps']})" if p=='iii' else ''),'']; block(T,'pairs',STEP,H)
    if H:
        k='human: root, common set'; sig=[]
        for fr,sel in (('all',lambda n:True),('pairs',lambda n:'step 2' in n)):
            for n,f in T[fr].items():
                d=f[D][k]
                if sel(n) and d[1] is not None and (d[1]>0 or d[2]<0): sig.append((fr,n,f))
        o+=["### Every combination whose root agreement differs from the baseline's by more than its interval",'','(the paired difference\'s 95 % interval leaves out 0; 24 combinations at step 1 on every selection, 24 at step 2 on the selections with both steps)','']
        if not sig: o+=['None.','']
        else:
            head=['combination','selections','settled %','n common']+[f'{l}: paired difference' for l in [{'root':'root','rn':'Roman numeral','key_local':'local key'}[h] for h in H]]+['all three with the whole-score reading: paired difference','cost ratio (paired)']
            table(head,[[n,'every' if fr=='all' else 'both steps',pc(f['settled']),f['human: selections in the common set']]+[pc(f[D][f'human: {h}, common set'],True) for h in H]+[pc(f[D]['agreement with the whole-score reading, all_three'],True),num(f['cost under load, ratio to the baseline (paired)'],3)] for fr,n,f in sig])
Path(sys.argv[2]).write_text('\n'.join(o)+'\n',encoding='utf-8'); print('wrote',sys.argv[2],len(o),'lines')
