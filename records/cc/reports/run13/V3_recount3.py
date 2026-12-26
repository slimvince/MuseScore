import sys
src=open("C:/Users/vince/AppData/Local/Temp/claude/s/598156513910/scratchpad/V3/recount.py",encoding="utf-8").read().split("seen=Counter()")[0]
exec(src)
import pickle
from collections import Counter
M="C:/Users/vince/AppData/Local/Temp/claude/s/421862627027/scratchpad/M"
C=json.load(open(M+"/M_clicks.json",encoding="utf-8"))["clicks"]
st={}
for p in("i","ii","iii"):
    for c in pickle.load(open(f"{M}/data/{p}.pkl","rb")): st[(p,c["piece"],c["click"])]=c
def ruled(steps,need=2,limit=16):
    prev=None; ans=None; w=0
    for s in steps:
        if s["k"]>limit: break
        w=s["k"]
        if s["empty"]: prev=None
        else:
            cur=[t[:5] for t in s["reading"]]; ans=s
            if prev==cur: return ans,w
            prev=cur
        if s["whole"]: break
    return ans,w
n=Counter(); W=Counter()
for i,(p,x) in I.items():
    A=rd(f"{S}/S/clicks_after/{i}.tsv"); used=set()
    for a in A:
        c=next(c for c in C[p][x] if c["start"]==a[0] and c["midi"]==a[1] and c["index"] not in used); used.add(c["index"])
        if a[2]=="NO NOTE": print("NO NOTE",p,x,a[:2]); n[p,"no note"]+=1; continue
        s=st.get((p,x,c["index"]))
        if not s or "bar1" not in s["runs"]: n[p,"no stored run"]+=1; continue
        r,w=ruled(s["runs"]["bar1"]["steps"]); W[w]+=1
        ch,ro,ka,k=shown(a[2])
        if r is None: n[p,"stored empty, text "+("none" if ch is None else "CHORD")]+=1; continue
        h=next((t for t in r["reading"] if t[0]<=a[0]<t[1]),None)
        if h is None: n[p,"no segment at tick, text "+("none" if ch is None else "CHORD")]+=1; continue
        ok=ch is not None and ro==h[5] and k==(h[2],"maj" if h[3] else "min")
        n[p,"equal" if ok else "DIFFERS"]+=1
        if not ok: print(p,x,a,h)
print(dict(n)); print("steps grown",sorted(W.items()))
