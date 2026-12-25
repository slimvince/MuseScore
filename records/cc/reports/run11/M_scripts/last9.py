"""last9.py - what run 9's growths cost (6 processes running), by population, step size and size of the selection. usage: last9.py <study/study>"""
import sys, statistics as st
from pathlib import Path
from common import jl
for pop in ("i","ii","iii"):
    D={}
    for f in (Path(sys.argv[1])/pop).glob("*.jsonl"):
        for x in jl(f):
            if x["type"]!="selection" or "steps" not in x: continue
            D.setdefault((x["step"],min(x["hi"]-x["lo"]+1,4)),[]).append((x["steps"][-1]["k"],x["elapsedMs"]/1000,sum(s["decodeMs"] for s in x["steps"] if not s["reusedReference"])/1000,x["steps"][0]["nEvents"],x["end"]))
    for u,L in sorted(D.items()):
        q=lambda v:(round(st.mean(v),1),round(st.median(v),1),round(max(v),1))
        t=sorted(a[2] for a in L)
        print(pop,"step",u[0],"bars selected",u[1],"n",len(L),"last step mean/median/max",q([a[0] for a in L]),"elapsed s",q([a[1] for a in L]),"decode s",q(t),"dearest 2% hold",round(sum(t[-max(1,len(t)//50):])/sum(t),2),"events at step 0",q([a[3] for a in L]))
