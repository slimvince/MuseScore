"""settings_tables.py - the four settings graded, from stored step sequences (run 10, piece S; brief items 3 to 5).

usage: settings_tables.py establish --data DIR --grades-i F --grades-ii F --run9 S_tables.json --iii iii_run9.pkl --out FILE
       settings_tables.py tables --data DIR --grades-i F --grades-ii F --iii iii.pkl --out-dir DIR
                                 --g-status none|committed|held --key-established yes|no|pending

No analysis is run and nothing is graded here: the inputs are extract.py's and grade.py's files.

A selection's outcome under a combination is one of settled / whole / cut_limit / cut_E3 / undeterminable; 'no answer' is
counted beside it. See prediction.md, "Definitions fixed now".
"""
import argparse
import json
import pickle
import random
from collections import defaultdict
from pathlib import Path

import numpy as np

DRAWS = 2000
TESTS = {"A": 2, "B": 3}
STEPS = (1, 2)
EMPTY = ("E1", "E2", "E3")
LIMITS = (8, 16, 32, None)
BASE = ("A", 1, "E1", None)


def ident(reading):
    return [c[:5] for c in reading]          # start, end, tonicPc, isMajor, classKey (the flag's readingIdentity)


# ── one selection under one combination ────────────────────────────────────────────────────────────

def evaluate(run, test, rule, limit):
    """-> dict(outcome, k = the last step decoded, ans = the answering step or None). run: extract.py's dict."""
    need, n = TESTS[test], run["step"]
    equal, last = 0, None
    for s in run["steps"]:
        k = s["k"]
        if limit is not None and k * n > limit:
            return {"outcome": "cut_limit", "k": k - 1, "ans": last}
        if s["empty"]:
            if rule == "E3" and last is not None:
                return {"outcome": "cut_E3", "k": k, "ans": last}
            if rule != "E2":
                equal = 0
        else:
            # E1: an empty step set `equal` to 0, so the reading after it starts a new run (the C++ equalRun);
            # E2: the comparison is with the last non-empty reading.
            same = last is not None and equal > 0 and ident(s["reading"]) == ident(run["steps"][last]["reading"])
            equal = equal + 1 if same else 1
            last = k
            if equal >= need:
                return {"outcome": "whole" if s["whole"] else "settled", "k": k, "ans": k, "held": True}
        if s["whole"]:
            return {"outcome": "whole", "k": k, "ans": last}
    # the stored steps ended (a cap) before this combination's end
    if limit is not None and (run["steps"][-1]["k"] + 1) * n > limit:
        return {"outcome": "cut_limit", "k": run["steps"][-1]["k"], "ans": last}
    return {"outcome": "undeterminable", "k": None, "ans": None}


def agreement(r1, r2, a, b):
    """run 9's agreement(): duration in [a, b) with either reading present, and where they agree."""
    bounds = sorted(t for t in {a, b} | {x for c in r1 + r2 for x in c[:2]} if a <= t <= b)
    den = tonic = mode = chord = every = 0

    def at(r, t):
        return next((c for c in r if c[0] <= t < c[1]), None)

    for t0, t1 in zip(bounds, bounds[1:]):
        c1, c2 = at(r1, t0), at(r2, t0)
        if c1 is None and c2 is None:
            continue
        w = t1 - t0
        den += w
        if c1 is None or c2 is None:
            continue
        x, y, z = c1[2] == c2[2], c1[3] == c2[3], c1[5:7] == c2[5:7]
        tonic += w * x
        mode += w * y
        chord += w * z
        every += w * (x and y and z)
    return den, tonic, mode, chord, every


# ── resampling pieces ──────────────────────────────────────────────────────────────────────────────

_IDX = {}


def index_matrix(n, seed):
    """run 9's draws: random.Random(seed), n choices of n pieces, 2,000 times (the same for every figure)."""
    if (n, seed) not in _IDX:
        rng = random.Random(seed)
        keys = range(n)
        _IDX[(n, seed)] = np.array([[rng.choice(keys) for _ in keys] for _ in range(DRAWS)], dtype=np.int32)
    return _IDX[(n, seed)]


def interval(vals):
    vals = np.sort(vals[~np.isnan(vals)])
    if not len(vals):
        return [None, None]
    return [float(vals[int(0.025 * (len(vals) - 1))]), float(vals[int(0.975 * (len(vals) - 1))])]


def _div(n, d):
    n, d = np.asarray(n, float), np.asarray(d, float)
    return np.divide(n, d, out=np.full(n.shape, np.nan), where=d != 0)


class Pieces:
    """The pieces of a table, in run 9's order (sorted ids), and per-piece sums over them."""

    def __init__(self, ids, seed):
        self.ids = sorted(ids)
        self.pos = {p: i for i, p in enumerate(self.ids)}
        self.idx = index_matrix(len(self.ids), seed)

    def sums(self, pairs):
        v = np.zeros(len(self.ids))
        for p, x in pairs:
            v[self.pos[p]] += x
        return v

    def ratio(self, num, den):
        """num, den: per-piece sums -> [point, low, high], the draws."""
        point = _div(num.sum(), den.sum())
        draws = _div(num[self.idx].sum(1), den[self.idx].sum(1))
        return self.pack(point, draws), draws

    def pack(self, point, draws):
        point = float(point)
        return [None if np.isnan(point) else point] + interval(draws)

    def quantile(self, pairs, q):
        """run 9's quantile_of over the pooled values: element int(round(q*(n-1))) of the sorted values, or the largest."""
        vals = sorted({x for _, x in pairs})
        if not vals:
            return [None, None, None], None
        at = {x: i for i, x in enumerate(vals)}
        h = np.zeros((len(self.ids), len(vals)))
        for p, x in pairs:
            h[self.pos[p], at[x]] += 1

        def pick(count):                      # count: (..., values)
            cum = np.cumsum(count, axis=-1)
            tot = cum[..., -1]
            if q == "max":
                want = tot - 1
            else:
                want = np.minimum(tot - 1, np.array([int(round(q * (t - 1))) if t else 0 for t in np.atleast_1d(tot)])
                                  .reshape(np.shape(tot)))
            i = (cum <= np.expand_dims(want, -1)).sum(-1)
            out = np.array(vals, float)[np.minimum(i, len(vals) - 1)]
            return np.where(tot > 0, out, np.nan)

        point = pick(h.sum(0))
        draws = pick(h[self.idx].sum(1))
        return self.pack(point, draws), draws

    def diff(self, a, b):
        """a, b: (num, den) per-piece sums over the same selections -> [difference of pooled ratios, low, high]."""
        point = _div(a[0].sum(), a[1].sum()) - _div(b[0].sum(), b[1].sum())
        draws = (_div(a[0][self.idx].sum(1), a[1][self.idx].sum(1))
                 - _div(b[0][self.idx].sum(1), b[1][self.idx].sum(1)))
        return self.pack(point, draws)


# ── per selection: everything one combination needs ────────────────────────────────────────────────

HUMAN = {"root": (0, 1), "rn": (2, 3), "key_local": (4, 5)}
AGREE = {"tonic": 1, "mode": 2, "chord": 3, "all_three": 4}


def selection_row(run, combo, grades):
    test, step, rule, limit = combo
    e = evaluate(run, test, rule, limit)
    r = {"piece": run["piece"], "key": (run["piece"], run["index"]), "len": run["b"] - run["a"], "outcome": e["outcome"],
         "det": e["outcome"] != "undeterminable", "answered": e["ans"] is not None,
         "extent": None if e["k"] is None else e["k"] * run["step"],
         "wholeEmpty": run["ref"] is not None and not run["ref"], "wholeKnown": run["ref"] is not None}
    r["cost"] = sum(s["ms"] for s in run["steps"][:e["k"] + 1]) if r["det"] else None
    r["refMs"] = run["refMs"]
    r["ag"] = r["human"] = None
    if r["answered"]:
        if run["ref"]:
            r["ag"] = agreement(run["steps"][e["ans"]]["reading"], run["ref"], run["a"], run["b"])
        if grades is not None:
            r["human"] = grades[(run["piece"], run["index"], run["step"], e["ans"])]
    r["humanRef"] = grades.get((run["piece"], run["index"], "ref")) if grades is not None else None
    return r


def figures(P, rows, base_rows, human_fields):
    """Every figure of one combination, with its interval, and the paired differences against base_rows."""
    f, d = {}, {}
    base = {r["key"]: r for r in base_rows} if base_rows is not None else {}
    f["selections"] = len(rows)
    one = P.sums((r["piece"], 1) for r in rows)
    shares = {
        "settled": lambda r: r["outcome"] == "settled",
        "reached the whole score": lambda r: r["outcome"] == "whole",
        "cut off by the limit": lambda r: r["outcome"] == "cut_limit",
        "cut off by E3": lambda r: r["outcome"] == "cut_E3",
        "no answer": lambda r: r["det"] and not r["answered"],
        "undeterminable": lambda r: not r["det"],
    }
    both = [(r, base[r["key"]]) for r in rows if r["key"] in base and r["det"] and base[r["key"]]["det"]]
    f["selections determinable under both"] = len(both)
    for name, pred in shares.items():
        num = P.sums((r["piece"], 1) for r in rows if pred(r))
        f[name], _ = P.ratio(num, one)
        f[name + ", count"] = int(num.sum())
        if name != "undeterminable":
            den = P.sums((r["piece"], 1) for r, _ in both)
            d[name] = P.diff((P.sums((r["piece"], 1) for r, _ in both if pred(r)), den),
                             (P.sums((r["piece"], 1) for r, b in both if pred(b)), den))
    # extents
    for label, keep in (("extent where settled", lambda r: r["outcome"] == "settled"),
                        ("extent of the growth (every determinable selection)", lambda r: r["det"])):
        for qn, q in (("median", 0.5), ("90th percentile", 0.9), ("largest", "max")):
            pairs = [(r["piece"], r["extent"]) for r in rows if keep(r)]
            f[f"{label}, {qn}"], _ = P.quantile(pairs, q)
    for qn, q in (("median", 0.5), ("90th percentile", 0.9)):
        x, xd = P.quantile([(r["piece"], r["extent"]) for r, _ in both], q)
        y, yd = P.quantile([(r["piece"], b["extent"]) for r, b in both], q)
        if xd is not None:
            d[f"extent of the growth (every determinable selection), {qn}"] = [x[0] - y[0]] + interval(xd - yd)
    # against the whole-score reading
    ag = [r for r in rows if r["ag"] is not None]
    agb = [(r, b) for r, b in both if r["ag"] is not None and b["ag"] is not None]
    f["selections compared with the whole-score reading"] = len(ag)
    for name, i in AGREE.items():
        key = f"agreement with the whole-score reading, {name}"
        f[key], _ = P.ratio(P.sums((r["piece"], r["ag"][i]) for r in ag), P.sums((r["piece"], r["ag"][0]) for r in ag))
        d[key] = P.diff(tuple(P.sums((r["piece"], r["ag"][j]) for r, _ in agb) for j in (i, 0)),
                        tuple(P.sums((r["piece"], b["ag"][j]) for r, b in agb) for j in (i, 0)))
    we = [r for r in rows if r["wholeEmpty"]]
    f["selections whose whole-score reading is empty"] = len(we)
    web = [(r, b) for r, b in both if r["wholeEmpty"]]
    f["answered where the whole-score reading is empty"], _ = P.ratio(
        P.sums((r["piece"], 1) for r in we if r["answered"]), P.sums((r["piece"], 1) for r in we))
    d["answered where the whole-score reading is empty"] = P.diff(
        (P.sums((r["piece"], 1) for r, _ in web if r["answered"]), P.sums((r["piece"], 1) for r, _ in web)),
        (P.sums((r["piece"], 1) for r, b in web if b["answered"]), P.sums((r["piece"], 1) for r, _ in web)))
    # against the human analyses
    if human_fields:
        h = [r for r in rows if r["human"] is not None]
        hb = [(r, b) for r, b in both if r["human"] is not None and b["human"] is not None]
        f["human: selections answered (all)"] = len(h)
        f["human: selections in the common set"] = len(hb)
        scored = lambda t: t[0] + t[1]
        f["human: share of the selections' duration graded (all)"], _ = P.ratio(
            P.sums((r["piece"], scored(r["human"])) for r in h), P.sums((r["piece"], r["len"]) for r in h))
        d["human: share of the selections' duration graded (all)"] = P.diff(
            (P.sums((r["piece"], scored(r["human"])) for r, _ in hb), P.sums((r["piece"], r["len"]) for r, _ in hb)),
            (P.sums((r["piece"], scored(b["human"])) for r, b in hb), P.sums((r["piece"], r["len"]) for r, _ in hb)))
        nd = lambda pairs, i, j: (P.sums((p, t[i]) for p, t in pairs), P.sums((p, t[i] + t[j]) for p, t in pairs))
        for name in human_fields:
            i, j = HUMAN[name]
            f[f"human: {name}, all answered"], _ = P.ratio(*nd([(r["piece"], r["human"]) for r in h], i, j))
            x = nd([(r["piece"], r["human"]) for r, _ in hb], i, j)
            y = nd([(r["piece"], b["human"]) for r, b in hb], i, j)
            f[f"human: {name}, common set"], _ = P.ratio(*x)
            f[f"human: {name}, common set, the baseline's figure"], _ = P.ratio(*y)
            d[f"human: {name}, common set"] = P.diff(x, y)
            w = [(r["piece"], r["humanRef"]) for r in rows if r["humanRef"] is not None]
            f[f"human: {name}, the whole-score reading (reference, every selection)"], _ = P.ratio(*nd(w, i, j))
            w = [(r["piece"], r["humanRef"]) for r in h if r["humanRef"] is not None and scored(r["humanRef"])]
            f[f"human: {name}, the whole-score reading (reference, the answered selections)"], _ = P.ratio(*nd(w, i, j))
    # cost
    c = [r for r in rows if r["det"]]
    f["cost under load, mean ms per selection"], _ = P.ratio(P.sums((r["piece"], r["cost"]) for r in c),
                                                             P.sums((r["piece"], 1) for r in c))
    cr = [r for r in c if r["refMs"]]
    f["cost under load, against one whole-score decode per selection"], _ = P.ratio(
        P.sums((r["piece"], r["cost"]) for r in cr), P.sums((r["piece"], r["refMs"]) for r in cr))
    f["cost under load, ratio to the baseline (paired)"], _ = P.ratio(
        P.sums((r["piece"], r["cost"]) for r, _ in both), P.sums((r["piece"], b["cost"]) for r, b in both))
    f["paired differences against the baseline"] = d
    return f


def combo_name(c):
    return f"{c[0]}, step {c[1]}, {c[2]}, " + ("no limit (reference)" if c[3] is None else f"limit {c[3]}")


def answers_differ(rows, base_rows):
    """Selections answered under both whose answering readings differ (the flag's identity)."""
    b = {r["key"]: r for r in base_rows}
    return sum(1 for r in rows if r["key"] in b and r["ansReading"] is not None and b[r["key"]]["ansReading"] is not None
               and r["ansReading"] != b[r["key"]]["ansReading"])


def rows_for(runs, combo, grades):
    out = []
    for run in runs:
        r = selection_row(run, combo, grades)
        e = evaluate(run, combo[0], combo[2], combo[3])
        r["ansReading"] = ident(run["steps"][e["ans"]]["reading"]) if e["ans"] is not None else None
        out.append(r)
    return out


# ── the establishment: run 9's rule-A figures reproduced by this code ──────────────────────────────

def cmd_establish(a):
    want = json.loads(Path(a.run9).read_text(encoding="utf-8"))
    out, ok = [], True
    for pop, path, g in (("i", Path(a.data) / "i.pkl", a.grades_i), ("ii", Path(a.data) / "ii.pkl", a.grades_ii),
                         ("iii", Path(a.iii), None)):
        runs = pickle.load(open(path, "rb"))
        grades = pickle.load(open(g, "rb")) if g else None
        lo = defaultdict(lambda: 99)
        for r in runs:
            lo[r["piece"]] = min(lo[r["piece"]], r["step"])
        first = [r for r in runs if r["step"] == lo[r["piece"]]]
        P = Pieces({r["piece"] for r in first}, 20261223)
        one = P.sums((r["piece"], 1) for r in first)
        ev = {}
        for r in first:                      # run 9's convention: a capped run answers with its last non-empty reading
            e = evaluate(r, "A", "E1", None)
            eb = evaluate(r, "B", "E1", None)
            ne = [s["k"] for s in r["steps"] if not s["empty"]]
            stop, stop_b = (x["k"] if x.get("held") else None for x in (e, eb))
            if (stop, stop_b) != (r["stopA"], r["stopB"]):
                ok = False
                out.append(f"({pop}) {r['piece']} {r['index']}: stops {stop},{stop_b} against the flag's {r['stopA']},{r['stopB']}")
            ev[id(r)] = (stop, stop if stop is not None else (ne[-1] if ne else None), e)
        fig = {}
        cnt = lambda pred: P.sums((r["piece"], 1) for r in first if pred(r))
        conv = cnt(lambda r: ev[id(r)][0] is not None)
        fig["converged under A"] = P.ratio(conv, one)[0]
        fig["converged under A before the whole score"] = P.ratio(cnt(lambda r: ev[id(r)][2]["outcome"] == "settled"), one)[0]
        fig["stopped by B"] = P.ratio(cnt(lambda r: r["end"] == "stopB"), one)[0]
        fig["grew to the whole score"] = P.ratio(cnt(lambda r: any(s["whole"] for s in r["steps"])), one)[0]
        fig["truncated by a cap"] = P.ratio(cnt(lambda r: r["end"] in ("capSelection", "capScore")), one)[0]
        ext = [(r["piece"], ev[id(r)][0] * r["step"]) for r in first if ev[id(r)][0] is not None]
        fig["extent at A, median (measures each side)"] = P.quantile(ext, 0.5)[0]
        fig["extent at A, 90th percentile"] = P.quantile(ext, 0.9)[0]
        fig["extent at A, maximum"] = P.quantile(ext, "max")[0]
        ag = [(r["piece"], agreement(r["steps"][ev[id(r)][1]]["reading"], r["ref"], r["a"], r["b"]))
              for r in first if r["ref"] and ev[id(r)][1] is not None]
        den = P.sums((p, t[0]) for p, t in ag)
        for lab, i in (("tonic", 1), ("mode", 2), ("chord", 3), ("all three", 4)):
            fig[f"converged = whole, {lab} (duration)"] = P.ratio(P.sums((p, t[i]) for p, t in ag), den)[0]
        we = lambda r: r["ref"] is not None and not r["ref"]
        fig["selections whose whole-score reading is empty (left out of the agreement figures)"] = P.ratio(cnt(we), one)[0]
        if pop != "i":
            fig["answer where the whole score has none"] = P.ratio(
                cnt(lambda r: r["refEmpty"] and ev[id(r)][1] is not None), cnt(lambda r: r["refEmpty"]))[0]
        if grades is not None:
            for side in ("conv", "whole"):
                t = [(r["piece"], grades[(r["piece"], r["index"], r["step"], ev[id(r)][1]) if side == "conv"
                                         else (r["piece"], r["index"], "ref")])
                     for r in first if r["ref"] is not None and ev[id(r)][1] is not None]
                for lab, (i, j) in (("root agree", HUMAN["root"]), ("RN agree", HUMAN["rn"]),
                                    ("key agree, local", HUMAN["key_local"])):
                    fig[f"human: {lab} ({side})"] = P.ratio(P.sums((p, x[i]) for p, x in t),
                                                            P.sums((p, x[i] + x[j]) for p, x in t))[0]
        same = {"pieces": (len(P.ids), want[pop]["pieces"]),
                "selections (first step)": (len(first), want[pop]["selections (first step)"])}
        for k, v in fig.items():
            same[k] = (v, want[pop][k])
        for k, (x, y) in same.items():
            eq = x == y or (isinstance(x, list) and all(p == q or (p is not None and q is not None and abs(p - q) < 1e-12)
                                                         for p, q in zip(x, y)))
            ok &= eq
            out.append(f"({pop}) {'equal' if eq else 'DIFFERENT'}: {k}: {x} / run 9 {y}")
    out.append(f"OVERALL: {'PASS' if ok else 'FAIL'}")
    Path(a.out).write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(x for x in out if "equal:" not in x))
    print(sum("equal:" in x for x in out), "figures equal")


# ── the tables ─────────────────────────────────────────────────────────────────────────────────────

SEED = 20261224


def cmd_tables(a):
    res = {"_about": {
        "seed": SEED, "draws": DRAWS, "interval": "95 %, percentile, resampling pieces",
        "baseline": combo_name(BASE), "figure": "[point, low, high]",
        "frames": "all = every analyzed selection, step 1; pairs = the selections with both steps (iii: less the pairs a cap cut)",
        "grader state (ii)": a.g_status, "ii local key established by G": a.key_established}}
    for pop in ("i", "ii", "iii"):
        path = Path(a.iii) if pop == "iii" else Path(a.data) / f"{pop}.pkl"
        if not path.exists():
            continue
        grades = {"i": a.grades_i, "ii": a.grades_ii}.get(pop)
        grades = pickle.load(open(grades, "rb")) if grades else None
        fields = {"i": ["root", "rn", "key_local"], "ii": ["root"], "iii": []}[pop]
        if pop == "ii" and a.g_status != "none":
            fields.append("rn")
            if a.key_established == "yes":
                fields.append("key_local")
        runs = pickle.load(open(path, "rb"))
        by = defaultdict(dict)
        for r in runs:
            by[(r["piece"], r["index"])][r["step"]] = r
        cut = [k for k, v in by.items() if 1 in v and 2 in v and any(v[s]["end"] in ("capSelection", "capScore") for s in (1, 2))]
        pairs = [k for k, v in by.items() if 1 in v and 2 in v and not (pop == "iii" and k in set(cut))]
        frames = {"all": [v[1] for v in by.values() if 1 in v],
                  "pairs1": [by[k][1] for k in pairs], "pairs2": [by[k][2] for k in pairs]}
        out = {"pieces": len({r["piece"] for r in frames["all"]}), "selections": len(frames["all"]),
               "selections with both steps": sum(1 in v and 2 in v for v in by.values()), "pairs a cap cut": len(cut),
               "pairs compared": len(pairs), "all": {}, "pairs": {}}
        for frame, src, steps in (("all", "all", (1,)), ("pairs", None, (1, 2))):
            brs = rows_for(frames["all" if frame == "all" else "pairs1"], BASE, grades)
            P = Pieces({r["piece"] for r in brs}, SEED)
            for step in steps:
                rs = frames["all"] if frame == "all" else frames[f"pairs{step}"]
                for test in TESTS:
                    for rule in EMPTY:
                        for limit in LIMITS:
                            c = (test, step, rule, limit)
                            rows = rows_for(rs, c, grades)
                            fig = figures(P, rows, brs, fields)
                            fig["selections whose answer differs from the baseline's"] = answers_differ(rows, brs)
                            out[frame][combo_name(c)] = fig
        res[pop] = out
        print(pop, {k: v for k, v in out.items() if k not in ("all", "pairs")}, flush=True)
    d = Path(a.out_dir)
    d.mkdir(parents=True, exist_ok=True)
    (d / "S_settings_tables.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print("wrote", d / "S_settings_tables.json")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("establish")
    t = sub.add_parser("tables")
    for x in (e, t):
        x.add_argument("--data", required=True)
        x.add_argument("--grades-i")
        x.add_argument("--grades-ii")
        x.add_argument("--iii", required=True)
    e.add_argument("--run9", required=True)
    e.add_argument("--out", required=True)
    t.add_argument("--out-dir", required=True)
    t.add_argument("--g-status", choices=["none", "committed", "held"], default="none")
    t.add_argument("--key-established", choices=["yes", "no", "pending"], default="pending")
    a = ap.parse_args()
    {"establish": cmd_establish, "tables": cmd_tables}[a.cmd](a)
