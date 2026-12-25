"""tables.py - every figure of brief M, item 5, from M/data/<pop>.pkl (extract.py).
usage: tables.py [--data DIR] [--out M_click_tables.json] [--rounds i=5,ii=10,iii=5] [--grader TEXT] [--build TEXT]
Only the clicks of the rounds named are used: rounds that every piece of the population has finished. No setting is recommended."""
import argparse, json, time
from collections import Counter
from itertools import product
from pathlib import Path
import numpy as np
from common import HELD, M, SEED, load, write
from evaluate import evaluate, pick
from interface import UNITS
from resample import Pieces, agreement, interval

TESTS, RULES, LIMITS = ("A", "B"), ("E1", "E2", "E3"), (8, 16, 32)
BASE = ("A", "bar1", "E1", 32)
COLS = {"root": (0, 1), "numeral": (2, 3), "local key": (4, 5)}
BANDS = ("less than a bar", "one bar", "more")
AMOUNTS = ("click", 1, 2, 3, 5, 7)
UNIT_NAME = {"bar1": "1 bar", "bar2": "2 bars", "snd1": "1 sounding-set change"}


def name(c):
    return f"{c[0]}, {UNIT_NAME[c[1]]}, {c[2]}, limit {c[3]}"


def bars(c, s):
    return (s["e"] - s["s"]) / c["barLen"] if c["barLen"] else None


def band(x):
    return None if x is None else BANDS[0] if x < 1 else BANDS[1] if x < 2 else BANDS[2]


def verdict(g, col):
    """right (all graded ticks agree), wrong, or None (nothing graded)"""
    if g is None:
        return None
    i, j = COLS[col]
    return None if g[i] + g[j] == 0 else g[j] == 0


def row(c, combo):
    test, unit, rule, limit = combo
    key, run = pick(c["runs"], unit, limit)
    r = dict(piece=c["piece"], key=(c["piece"], c["click"]), len=c["b"] - c["a"], outcome="not run", det=False, ans=None, g=None, ag=None,
             need=None, band=None, cost=None, reading=None, gref=c["gref"])
    if run is None:
        return r
    if not run["steps"]:                       # the click's range holds no event
        r.update(outcome="no events", det=True, cost=0.0)
        return r
    e = evaluate(run, test, rule, limit)
    r.update(outcome=e["outcome"], det=e["outcome"] != "undeterminable", ans=e["ans"])
    if r["det"]:
        r["cost"] = sum(s["ms"] for s in run["steps"][:e["k"] + 1])
    if e["ans"] is not None:
        final = run["steps"][e["ans"]]["reading"]
        r["reading"] = final
        first = next(s for s in run["steps"] if not s["empty"] and [x[:5] for x in s["reading"]] == [x[:5] for x in final])
        r["need"] = bars(c, first)
        r["band"] = band(r["need"])
        r["g"] = c["g"].get((key, e["ans"]))
        if c["ref"]:
            r["ag"] = agreement([coarse(x) for x in final], [coarse(x) for x in c["ref"]], c["a"], c["b"])
    return r


def coarse(s):
    """(start, end, tonic, mode, -, root, quality): the document names the triad only, so the reading's quality is mapped to it"""
    from grading import QUALITY
    return (s[0], s[1], s[2], s[3], None, s[5], QUALITY.get(s[6], s[6]))


class T:
    def __init__(self, clicks):
        self.C = clicks
        self.P = Pieces({c["piece"] for c in clicks}, SEED)

    def share(self, rows, pred, of=None):
        of = of or (lambda r: True)
        n = self.P.sums((r["piece"], 1) for r in rows if of(r) and pred(r))
        return self.P.ratio(n, self.P.sums((r["piece"], 1) for r in rows if of(r)))[0] + [int(n.sum())]

    def human(self, pairs, col):
        """pairs: (piece, grade) -> pooled share of the graded ticks that agree"""
        i, j = COLS[col]
        pairs = [(p, g) for p, g in pairs if g is not None]
        n, d = self.P.sums((p, g[i]) for p, g in pairs), self.P.sums((p, g[i] + g[j]) for p, g in pairs)
        return n, d


def figures(t, rows, base, humans):
    P, f, d = t.P, {}, {}
    f["clicks"] = len(rows)
    for k, pred in (("settled", lambda r: r["outcome"] == "settled"), ("reached both ends", lambda r: r["outcome"] == "whole"),
                    ("cut off by the limit", lambda r: r["outcome"] == "cut_limit"), ("cut off by E3", lambda r: r["outcome"] == "cut_E3"),
                    ("no answer", lambda r: r["det"] and r["ans"] is None), ("undeterminable or not run", lambda r: not r["det"])):
        f[k] = t.share(rows, pred)
    need = [(r["piece"], r["need"]) for r in rows if r["need"] is not None]
    f["music needed, bars: median"] = P.quantile(need, 0.5)[0]
    f["music needed, bars: 90th percentile"] = P.quantile(need, 0.9)[0]
    f["music needed, bars: largest"] = P.quantile(need, "max")[0]
    for b in BANDS:
        f[f"needed {b}"] = t.share(rows, lambda r: r["band"] == b, lambda r: r["band"] is not None)
        for col in humans:
            f[f"{col}, answers that needed {b}"] = P.ratio(*t.human([(r["piece"], r["g"]) for r in rows if r["band"] == b], col))[0]
    B = {r["key"]: r for r in base}
    both = [(r, B[r["key"]]) for r in rows if r["det"] and B[r["key"]]["det"]]
    f["determinable under both"] = len(both)
    two = [(r["reading"], b["reading"]) for r, b in both if r["reading"] is not None and b["reading"] is not None]
    f["another answer than the baseline"] = sum([s[:5] for s in x] != [s[:5] for s in y] for x, y in two)    # bounds, key, class
    f["another answer than the baseline, chord names included"] = sum(x != y for x, y in two)
    ag = [r for r in rows if r["ag"]]
    agb = [(r, b) for r, b in both if r["ag"] and b["ag"]]
    f["clicks compared with the whole-score reading"] = len(ag)
    for lab, i in (("tonic", 1), ("mode", 2), ("chord", 3), ("all three", 4)):
        k = f"agreement with the whole-score reading (not precision), {lab}"
        f[k] = P.ratio(P.sums((r["piece"], r["ag"][i]) for r in ag), P.sums((r["piece"], r["ag"][0]) for r in ag))[0]
        d[k] = P.diff(tuple(P.sums((r["piece"], r["ag"][x]) for r, _ in agb) for x in (i, 0)),
                      tuple(P.sums((r["piece"], b["ag"][x]) for r, b in agb) for x in (i, 0)))
    if humans:
        h = [r for r in rows if r["g"] is not None]
        hb = [(r, b) for r, b in both if r["g"] is not None and b["g"] is not None]
        hw = [r for r in h if r["gref"] is not None and r["gref"][0] + r["gref"][1] and r["g"][0] + r["g"][1]]
        f["clicks answered"], f["clicks in the common set"], f["clicks graded in both this answer and the whole-score reading"] = len(h), len(hb), len(hw)
        f["share of the answered clicks' ticks graded"] = P.ratio(P.sums((r["piece"], r["g"][0] + r["g"][1]) for r in h), P.sums((r["piece"], r["len"]) for r in h))[0]
        for col in humans:
            f[f"{col}, all answered"] = P.ratio(*t.human([(r["piece"], r["g"]) for r in h], col))[0]
            x, y = t.human([(r["piece"], r["g"]) for r, _ in hb], col), t.human([(r["piece"], b["g"]) for r, b in hb], col)
            f[f"{col}, common set"], f[f"{col}, common set, the baseline's"] = P.ratio(*x)[0], P.ratio(*y)[0]
            d[f"{col}, common set"] = P.diff(x, y)
            f[f"{col}, clicks graded both ways: this answer"] = P.ratio(*t.human([(r["piece"], r["g"]) for r in hw], col))[0]
            f[f"{col}, clicks graded both ways: the whole-score reading"] = P.ratio(*t.human([(r["piece"], r["gref"]) for r in hw], col))[0]
    f["relative cost under load"] = P.ratio(P.sums((r["piece"], r["cost"]) for r, _ in both), P.sums((r["piece"], b["cost"]) for r, b in both))[0]
    f["mean seconds per click under load"] = [None if x is None else x / 1000 for x in P.ratio(
        P.sums((r["piece"], r["cost"]) for r in rows if r["det"]), P.sums((r["piece"], 1) for r in rows if r["det"]))[0]]
    f["paired differences against the baseline"] = d
    return f


def flips(t, humans):
    """Right to wrong and wrong to right between consecutive non-empty graded steps, up to where stop test A or B ends the growth."""
    out = {}
    for unit, test, col in product(UNITS, TESTS, humans):
        rw, wr, steps, right, wrong, music, lost, clicks = [], [], [], [], [], [], [], []
        for c in t.C:
            key, run = pick(c["runs"], unit, 32)
            if not run or not run["steps"]:
                continue
            e = evaluate(run, test, "E1", 32)
            last = e["k"] if e["k"] is not None else run["steps"][-1]["k"]
            v = [(s, verdict(c["g"].get((key, s["k"])), col)) for s in run["steps"][:last + 1] if not s["empty"]]
            v = [(s, x) for s, x in v if x is not None]
            if not v:
                continue
            p = c["piece"]
            clicks.append((p, 1))
            lost.append((p, any(x for _, x in v) and not v[-1][1]))
            for (s0, x0), (s1, x1) in zip(v, v[1:]):
                steps.append((p, 1)); right.append((p, x0)); wrong.append((p, not x0))
                rw.append((p, x0 and not x1)); wr.append((p, x1 and not x0))
                music.append((p, bars(c, s1) - bars(c, s0) if c["barLen"] else 0.0))
        S = {k: t.P.sums(x) for k, x in dict(rw=rw, wr=wr, steps=steps, right=right, wrong=wrong, music=music, lost=lost, clicks=clicks).items()}
        R = lambda a, b: t.P.ratio(S[a], S[b])[0]
        out[f"{UNIT_NAME[unit]}, {test}, {col}"] = {
            "clicks": int(S["clicks"].sum()), "steps compared": int(S["steps"].sum()), "right to wrong": int(S["rw"].sum()),
            "wrong to right": int(S["wr"].sum()), "right to wrong, per step": R("rw", "steps"), "wrong to right, per step": R("wr", "steps"),
            "right to wrong, of the right readings": R("rw", "right"), "wrong to right, of the wrong readings": R("wr", "wrong"),
            "right to wrong, per bar of music added": R("rw", "music"), "wrong to right, per bar of music added": R("wr", "music"),
            "right to wrong, per click": R("rw", "clicks"), "wrong to right, per click": R("wr", "clicks"),
            "clicks right at some step and wrong at the end": R("lost", "clicks")}
    return out


def at_music(c, unit, test):
    """The answer shown having read at most m bars, for every amount: the last non-empty step whose span is at most m, up to the stop."""
    key, run = pick(c["runs"], unit, 32)
    out = {}
    if not run or not run["steps"] or not c["barLen"]:
        return out
    e = evaluate(run, test, "E1", 32)
    last = e["k"] if e["k"] is not None else run["steps"][-1]["k"]
    for m in AMOUNTS:
        k = None
        for s in run["steps"][:last + 1]:
            if s["k"] and (m == "click" or bars(c, s) > m + 1e-9):
                break
            if not s["empty"]:
                k = s["k"]
        if k is not None and (e["held"] or e["k"] is not None or m == "click" or bars(c, run["steps"][-1]) >= m):
            out[m] = c["g"].get((key, k))
    return out


def equal_music(t, humans):
    out = {}
    for test in TESTS:
        A = {u: [at_music(c, u, test) for c in t.C] for u in UNITS}
        for col in humans:
            for m in AMOUNTS:
                for u in ("bar1", "bar2"):
                    pairs = [(c["piece"], x.get(m), y.get(m)) for c, x, y in zip(t.C, A[u], A["snd1"])]
                    pairs = [(p, verdict(x, col), verdict(y, col), x, y) for p, x, y in pairs]
                    pairs = [z for z in pairs if z[1] is not None and z[2] is not None]
                    one = t.P.sums((z[0], 1) for z in pairs)
                    x, y = t.P.sums((z[0], z[1]) for z in pairs), t.P.sums((z[0], z[2]) for z in pairs)
                    out[f"{test}, {col}, {'the clicked range alone' if m == 'click' else f'at most {m} bars'}, {UNIT_NAME[u]} beside {UNIT_NAME['snd1']}"] = {
                        "clicks": len(pairs), "right, bars": t.P.ratio(x, one)[0], "right, sounding-set": t.P.ratio(y, one)[0],
                        "difference, sounding-set less bars": t.P.diff((y, one), (x, one)),
                        "right with bars only": sum(z[1] and not z[2] for z in pairs), "right with sounding-set only": sum(z[2] and not z[1] for z in pairs)}
            for u in UNITS:       # from one amount to the next: how often the added music turns a right answer wrong
                for m0, m1 in zip(AMOUNTS, AMOUNTS[1:]):
                    v = [(c["piece"], verdict(x.get(m0), col), verdict(x.get(m1), col)) for c, x in zip(t.C, A[u])]
                    v = [z for z in v if z[1] is not None and z[2] is not None]
                    one = t.P.sums((z[0], 1) for z in v)
                    out[f"{test}, {col}, {UNIT_NAME[u]}: from {'the click' if m0 == 'click' else m0} to {m1} bars"] = {
                        "clicks": len(v), "right to wrong": t.P.ratio(t.P.sums((z[0], z[1] and not z[2]) for z in v), one)[0],
                        "wrong to right": t.P.ratio(t.P.sums((z[0], z[2] and not z[1]) for z in v), one)[0]}
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=str(M / "data"))
    ap.add_argument("--out", default=str(M / "tables/M_click_tables.json"))
    ap.add_argument("--rounds", default="i=5,ii=10,iii=5")
    ap.add_argument("--grader", default="not stated")
    ap.add_argument("--build", default="not stated")
    ap.add_argument("--local-key-ii", choices=["yes", "no"], default="yes")
    a = ap.parse_args()
    rounds = {k: int(v) for k, v in (x.split("=") for x in a.rounds.split(","))}
    res = {"_about": dict(seed=SEED, draws=2000, interval="95 %, percentile, resampling pieces", figure="[point, low, high] or [point, low, high, count]",
                          baseline=name(BASE), rounds=rounds, grader=a.grader, build=a.build, held=HELD, about="figures only; no setting is recommended (rule 14)",
                          numeral="(i): exact or partial (a8's); (ii): the exact label (run 10's adapter)")}
    for pop, n in rounds.items():
        f = Path(a.data) / f"{pop}.pkl"
        if not f.exists():
            continue
        t0 = time.time()
        clicks = [c for c in load(f) if c["round"] <= n]
        t = T(clicks)
        humans = [] if pop == "iii" else ["root", "numeral"] + (["local key"] if pop == "i" or a.local_key_ii == "yes" else [])
        out = dict(pieces=len(t.P.ids), clicks=len(clicks), rounds=n, clicks_per_piece=dict(Counter(Counter(c["piece"] for c in clicks).values())),
                   without_bar_length=sum(c["barLen"] is None for c in clicks), whole_analysis_empty=dict(clicks=sum(bool(c["refEmpty"]) for c in clicks), pieces=sorted({c["piece"] for c in clicks if c["refEmpty"]})),
                   whole_reading_empty=sum(c["ref"] is not None and not c["ref"] and not c["refEmpty"] for c in clicks),
                   whole_reading_missing=sum(c["ref"] is None for c in clicks), local_key="established by run 10 for how DCML's labels resolve to a key; not for how "
                   "our keys are compared with them" if pop == "ii" else None, combinations={})
        base = [row(c, BASE) for c in clicks]
        for combo in product(TESTS, UNITS, RULES, LIMITS):
            out["combinations"][name(combo)] = figures(t, [row(c, combo) for c in clicks], base, humans)
        if humans:
            out["flips"] = flips(t, humans)
            out["equal music"] = equal_music(t, humans)
        res[pop] = out
        print(pop, out["pieces"], "pieces", out["clicks"], "clicks", f"{time.time() - t0:.0f} s", flush=True)
    write(a.out, json.dumps(res, indent=1))
    print("wrote", a.out)
