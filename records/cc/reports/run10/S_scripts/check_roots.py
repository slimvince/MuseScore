"""Item 0: on one selection of (i) and one of (ii), the graders are the worktree's, the data the main tree's, and the
tallies equal those of the main tree's modules (run in a second process with --main)."""
import sys,json,subprocess
from pathlib import Path
O,S,mode=Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3]
if mode=='main':
    sys.path.insert(0,'C:/s/MS/records/cc/reports/run8/S_tools')
    import importlib.util as u
    def load(p,n):
        s=u.spec_from_file_location(n,p); m=u.module_from_spec(s); s.loader.exec_module(m); return m
    ad=load('C:/s/MS/records/cc/reports/run9/S_dcml_grader_adapter.py','ad'); import span_study_grade as g
else:
    sys.path.insert(0,str(S/'tools')); import dcml_grader_adapter as ad, span_study_grade as g
pops=json.loads((O/'setup/populations.json').read_text(encoding='utf-8')); out={}
for pop in ('i','ii'):
    p=next(p for p in pops[pop] if (O/f"study/study/{pop}/{p['id']}.jsonl").exists())
    L=[json.loads(x) for x in (O/f"study/study/{pop}/{p['id']}.jsonl").read_text(encoding='utf-8').splitlines()]
    s=next(x for x in L if x['type']=='selection' and x['stopA'] is not None); d=s['steps'][s['stopA']]['oursDocument']; a,b=s['selStartTick'],s['selEndTick']
    out[p['id']]=g.grade_document_range(p['stem'],d,g.load_wir(p['stem']),g.load_m21(p['stem']),a,b) if pop=='i' else ad.grade(p,d['regions'],a,b)
if mode=='main': print(json.dumps(out,sort_keys=True)); sys.exit()
mods={m.__name__:m.__file__ for m in (g.a8,g.cmp,g.crn,g.dcml,ad.djg)}
print(json.dumps(mods,indent=1)); print('data roots',g.WIR_DIR,g.CORPUS_ROOT,p['tsv'])
assert all('w10' in f for f in mods.values()); 
r=subprocess.run([sys.executable,__file__,str(O),str(S),'main'],capture_output=True,text=True)
print('worktree',json.dumps(out,sort_keys=True)); print('main    ',r.stdout.strip() or r.stderr[-800:])
print('EQUAL' if json.loads(r.stdout)==json.loads(json.dumps(out)) else 'DIFFERENT')
