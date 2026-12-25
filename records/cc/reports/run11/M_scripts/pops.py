"""pops.py - counts of run 9's population lists. usage: pops.py <populations.json>"""
import json, os, sys
from collections import Counter
P = json.load(open(sys.argv[1], encoding="utf-8"))
print(Counter(p["corpus"] for p in P["ii"]))
print(Counter(p["score"].rsplit(".", 1)[1] for k in P for p in P[k]))
for p in P["iii"]:
    print("  ", p["score"], os.path.getsize(p["score"]))
print("absent:", [p["score"] for k in P for p in P[k] if not os.path.exists(p["score"])][:5])
print("ids unique:", all(len({p["id"] for p in P[k]}) == len(P[k]) for k in P))
