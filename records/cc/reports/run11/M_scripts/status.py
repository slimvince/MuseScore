"""status.py - the queue's state: jobs done per stage and population, whole rounds, times. usage: status.py"""
import json
from collections import Counter, defaultdict
from pathlib import Path
from common import M
G = json.loads((M / "jobs/grow.json").read_text(encoding="utf-8"))
X = json.loads((M / "jobs/ext.json").read_text(encoding="utf-8")) if (M / "jobs/ext.json").exists() else []
R = json.loads((M / "jobs/refs.json").read_text(encoding="utf-8")) if (M / "jobs/refs.json").exists() else []
whole = defaultdict(int)
for name, S in (("round", G), ("extension of round", X), ("references", R)):
    for i, s in enumerate(S):
        n, d = Counter(j["pop"] for j in s), Counter(j["pop"] for j in s if Path(j["out"]).exists())
        print(name, i + 1, {p: f"{d[p]} of {n[p]}" for p in n})
        if name == "round":
            for p in n:
                if d[p] == n[p] and whole[p] == i:
                    whole[p] = i + 1
print("for tables.py: --rounds", ",".join(f"{p}={n}" for p, n in sorted(whole.items())))
if (M / "queue_log.tsv").exists():
    L = [l.split("\t") for l in (M / "queue_log.tsv").read_text(encoding="utf-8").splitlines()]
    T = defaultdict(list)
    for l in L:
        T[(l[0], l[2])].append((float(l[7]), l[3]))
    for k, v in T.items():
        print(k, "jobs", len(v), f"process-hours {sum(x for x, _ in v) / 3600:.2f}, mean {sum(x for x, _ in v) / len(v):.0f} s, longest {max(v)}")
    print("exit codes", Counter(l[4] for l in L), "without an output:", [l[3] for l in L if l[10] != "ok"], "from", L[0][5], "to", L[-1][6])
