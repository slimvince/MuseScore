"""grade.py - the human tallies of every stored non-empty step's reading, and of the whole-score reading.
usage: grade.py --populations FILE --runs DIR --pop i|ii --out FILE.pkl [--procs 2]
(i) span_study_grade (a8's grading restricted to the selection); (ii) the DCML adapter. Both through S/tools, whose
modules come from C:/w10/S/tools. Key: (piece, index, step, k) or (piece, index, 'ref')."""
import argparse,json,pickle,sys
from multiprocessing import Pool
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'tools'))
def one(job):
    pop,p,f=job; out={}
    L=[json.loads(x) for x in Path(f).read_text(encoding='utf-8').splitlines() if x.strip()]
    if pop=='i':
        import span_study_grade as g
        w,m=g.load_wir(p['stem']),g.load_m21(p['stem']); G=lambda d,a,b: g.grade_document_range(p['stem'],d,w,m,a,b)
    else:
        import dcml_grader_adapter as ad
        G=lambda d,a,b: ad.grade(p,d['regions'],a,b)
    def T(d,a,b):
        t=G(d,a,b); return tuple(t.get(k,0) for k in ('b_root_agree','b_root_dis','b_rn_agree','b_rn_dis','b_key_agree_local','b_key_dis_local'))
    span={}
    for s in L:
        if s['type']!='selection' or 'error' in s: continue
        a,b=s['selStartTick'],s['selEndTick']; span[s['index']]=(a,b)
        for t in s['steps']:
            if not t['empty']: out[(p['id'],s['index'],s['step'],t['k'])]=T(t['oursDocument'],a,b)
    for s in L:
        if s['type']=='reference':
            for x in s['selections']:
                if x['index'] in span: out[(p['id'],x['index'],'ref')]=T(x['oursDocument'],*span[x['index']])
    return out
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    for a in ('--populations','--runs','--pop','--out'): ap.add_argument(a,required=True)
    ap.add_argument('--procs',type=int,default=2); a=ap.parse_args()
    J=[(a.pop,p,str(Path(a.runs)/a.pop/f"{p['id']}.jsonl")) for p in json.loads(Path(a.populations).read_text(encoding='utf-8'))[a.pop]]
    J=[j for j in J if Path(j[2]).exists()]; R={}
    with Pool(a.procs) as P:
        for r in P.imap_unordered(one,J): R.update(r)
    pickle.dump(R,open(a.out,'wb')); print(a.pop,len(J),'pieces',len(R),'graded readings ->',a.out)
