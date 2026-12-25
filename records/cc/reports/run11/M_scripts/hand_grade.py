"""hand_grade.py - what is needed to grade one click by hand (brief M, item 7): the click, the tool's answer, the human labels around it
as the parser places them, and as they stand in the source file; then the grader's figures, to compare with the hand's.
usage: hand_grade.py <pop i|ii> <piece> <click>   (reads M/data/<pop>.pkl)"""
import sys
from pathlib import Path
from common import M, load, populations
from evaluate import evaluate
from grading import NAMES, Grader

pop, pid, n = sys.argv[1], sys.argv[2], int(sys.argv[3])
p = next(x for x in populations()[pop] if x["id"] == pid)
c = next(x for x in load(M / f"data/{pop}.pkl") if x["piece"] == pid and x["click"] == n)
r = c["runs"]["bar1"]
e = evaluate(r, "A", "E1", 32)
print(f"click {n} of {pid}: ticks [{c['a']}, {c['b']}), measure {c['measure']}; answer: step {e['ans']}, {e['outcome']}")
for s in r["steps"][e["ans"]]["reading"] if e["ans"] is not None else []:
    print("   ours ", s)
G = Grader(pop, p)
H = G.w if pop == "i" else G.g.table(p["tsv"])
near = [(h.abs_tick, h.measure_number, h.beat, h.chord_symbol, h.root_pc, h.local_key, h.global_key) for h in H if h.abs_tick is not None]
i = max([k for k, h in enumerate(near) if h[0] <= c["a"]], default=0)
print("human labels (tick, measure, beat, label, root, local key, global key):")
for h in near[max(0, i - 1):i + 6]:
    print("   ", h)
print("source:", p.get("tsv") or f"When in Rome, {p['stem']}")
if e["ans"] is not None:
    print("grader:", dict(zip(NAMES, c["g"][("bar1", e["ans"])])))
