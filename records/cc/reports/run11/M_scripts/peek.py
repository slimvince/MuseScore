"""peek.py - one stored growth step's reading beside its document's regions. usage: peek.py <run9 jsonl>"""
import json, sys
from common import jl
L = jl(sys.argv[1])
s = next(x for x in L if x["type"] == "selection")
t = s["steps"][-1]
print({k: v for k, v in s.items() if k != "steps"})
print({k: v for k, v in t.items() if k not in ("oursDocument",)})
print(json.dumps(t["oursDocument"])[:2500])
r = next(x for x in L if x["type"] == "reference")
print({k: (v if k not in ("oursDocument", "selections") else type(v).__name__) for k, v in r.items()})
