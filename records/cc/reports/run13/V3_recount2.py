import sys
sys.argv=["x"]
src=open("C:/Users/vince/AppData/Local/Temp/claude/s/598156513910/scratchpad/V3/recount.py",encoding="utf-8").read().split("seen=Counter()")[0]
exec(src)
import os,pickle
from collections import Counter
sys.path.insert(0,S+"/S/graders"); os.environ["M_GRADER_TOOLS"]="C:/s/MS/tools"
import dcml_joint_grade as dj
from grading import Grader
def label(rs,t,last=True):
    b=None
    for r in rs:
        if r.abs_tick is not None and r.abs_tick<=t and (b is None or r.abs_tick>b.abs_tick or (last and r.abs_tick==b.abs_tick)): b=r
    return b
n=Counter(); ex=[]; empt=Counter()
keyn={0:"C",1:"C#",2:"D",3:"Eb",4:"E",5:"F",6:"F#",7:"G",8:"Ab",9:"A",10:"Bb",11:"B"}
for i,(p,x) in I.items():
    B,A=rd(f"{S}/F/clicks_start/{i}.tsv"),rd(f"{S}/S/clicks_after/{i}.tsv")
    if p!="i":
        for a in A:
            if shown(a[2])[0] is None: empt[(p,a[2])]+=1
        for a in B:
            if shown(a[2])[0] is None: empt[(p,"BEFORE",a[2])]+=1
    if p!="ii": continue
    q=P[p][x]; rs=D.parse_abc_harmonies_file(q["tsv"]); G=Grader(p,q)
    for b,a in zip(B,A):
        cb,rb,kb,qb=shown(b[2]); ca,ra,ka,qa=shown(a[2])
        if not ca: continue
        r=label(rs,b[0]); k=lkey(dj.annotation_local_key(r)) if dj.annotation_local_key(r) else None
        n["key label none"]+=k is None
        tag="both" if cb else "gained"
        n[tag+" n"]+=1; n[tag+" key ok after"]+=qa==k
        if cb: n["key ok before"]+=qb==k; n["r->w"]+=qb==k!=qa; n["w->r"]+=qb!=k==qa
        g=G.regions([dict(startTick=b[0],endTick=b[0]+1,rootPitchClass=ra,quality="Major",romanNumeral="",key=(ka or "").replace(" ",""))],b[0],b[0]+1)
        mine=ra==r.root_pc
        if bool(g[0])!=mine or g[0]+g[1]!=1: ex.append((x,b[0],ra,r.root_pc,r.chord_symbol,g,[(z.abs_tick,z.chord_symbol,z.root_pc) for z in rs if abs((z.abs_tick or 0)-b[0])<1000][:6]))
        if bool(g[4])!=(qa==k): n["key verdict differs from grader"]+=1
print(dict(n)); print("both key before %.2f after %.2f gained %.2f"%(100*n["key ok before"]/n["both n"],100*n["both key ok after"]/n["both n"],100*n["gained key ok after"]/n["gained n"]))
print(len(ex)); [print(e) for e in ex[:20]]
for e,c in empt.most_common(12): print(c,e)
# the ruled rule, re-typed, on run 11's stored growth steps
c=pickle.load(open("C:/Users/vince/AppData/Local/Temp/claude/s/421862627027/scratchpad/M/data/ii.pkl","rb"))[0]
print(c.keys()); run=c["runs"]["bar1"]; print({k:(v if not isinstance(v,(list,tuple)) else len(v)) for k,v in run.items()}); print(run["steps"][0])
