"""check_tables.py - M's tables code on run 9's bar selections, against run 10's published S_settings_tables.json (step 1, every combination).
usage: check_tables.py <run 10 S/data> <S_settings_tables.json> <out.txt>
Outcomes, human agreement (all answered, common set, paired differences), tonic and mode agreement and the cost ratio must be equal,
intervals included. The chord figures are not compared: M reads the whole-score reading from the document, which names the triad only."""
import json, sys
from itertools import product
from pathlib import Path
from common import load, write
import tables as tb

NONE = 10 ** 9
tb.BASE = ("A", "bar1", "E1", NONE)
DATA, WANT = Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_text(encoding="utf-8"))
MAP = [("settled", "settled"), ("reached both ends", "reached the whole score"), ("cut off by the limit", "cut off by the limit"),
       ("cut off by E3", "cut off by E3"), ("no answer", "no answer"), ("undeterminable or not run", "undeterminable"),
       ("agreement with the whole-score reading (not precision), tonic", "agreement with the whole-score reading, tonic"),
       ("agreement with the whole-score reading (not precision), mode", "agreement with the whole-score reading, mode"),
       ("relative cost under load", "cost under load, ratio to the baseline (paired)"), ("clicks answered", "human: selections answered (all)"),
       ("clicks in the common set", "human: selections in the common set"), ("determinable under both", "selections determinable under both"),
       ("another answer than the baseline", "selections whose answer differs from the baseline's")]
for mine, his in (("root", "root"), ("numeral", "rn"), ("local key", "key_local")):
    MAP += [(f"{mine}, all answered", f"human: {his}, all answered"), (f"{mine}, common set", f"human: {his}, common set"),
            (f"{mine}, common set, the baseline's", f"human: {his}, common set, the baseline's figure")]
DIFF = [(a, b) for a, b in MAP if a.startswith("agreement") or a.endswith("common set") and "clicks" not in a]
lines, bad, n = [], 0, 0
for pop, g in (("i", "grades_i_landing.pkl"), ("ii", "grades_ii_heldG1.pkl"), ("iii", None)):
    G = load(DATA / g) if g else {}
    clicks = {}
    for r in load(DATA / f"{pop}.pkl"):
        if r["step"] != 1:
            continue
        rd = lambda x: tuple(c + (None,) for c in x)
        c = clicks[(r["piece"], r["index"])] = dict(piece=r["piece"], click=r["index"], a=r["a"], b=r["b"], barLen=1920, runs={}, g={},
            ref=None if r["ref"] is None else rd(r["ref"]), gref=G.get((r["piece"], r["index"], "ref")))
        st = [dict(k=s["k"], lo=0, hi=0, s=r["a"], e=r["b"], whole=s["whole"], empty=s["empty"], ms=s["ms"], reading=rd(s["reading"])) for s in r["steps"]]
        capped = r["end"] in ("capSelection", "capScore")
        c["runs"]["bar1"] = dict(unit="bar1", limit=(st[-1]["k"] + 1) - 1, ending="cut_limit" if capped else "settled", steps=st)
        for s in r["steps"]:
            if (r["piece"], r["index"], 1, s["k"]) in G:
                c["g"][("bar1", s["k"])] = G[(r["piece"], r["index"], 1, s["k"])]
    clicks = list(clicks.values())
    t = tb.T(clicks)
    base = [tb.row(c, tb.BASE) for c in clicks]
    for test, rule, limit in product(tb.TESTS, tb.RULES, (8, 16, 32, NONE)):
        want = WANT[pop]["all"][f"{test}, step 1, {rule}, " + ("no limit (reference)" if limit == NONE else f"limit {limit}")]
        got = tb.figures(t, [tb.row(c, (test, "bar1", rule, limit)) for c in clicks], base, [] if pop == "iii" else list(tb.COLS))
        for src, tab in ((None, MAP), ("paired differences against the baseline", DIFF)):
            x = got[src] if src else got
            y = want[src] if src else want
            for a, b in tab:
                if a not in x or b not in y:
                    if pop != "iii":
                        lines.append(f"({pop}) absent: {a} / {b}"); bad += 1
                    continue
                u, v = x[a], y[b]
                u = u[:3] if isinstance(u, list) else u
                same = u == v or (isinstance(u, list) and all(p == q or (p is not None and q is not None and abs(p - q) < 1e-9) for p, q in zip(u, v)))
                n += 1
                if not same:
                    bad += 1
                    lines.append(f"({pop}) {test} {rule} {limit} {src or ''} {a}: {u} / run 10 {v}")
lines.append(f"{n} figures compared (each with its interval), {bad} differ\nOVERALL: {'PASS' if not bad else 'FAIL'}")
write(sys.argv[3], "\n".join(lines) + "\n")
print("\n".join(lines[:15] + lines[-1:]))
