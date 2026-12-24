#!/usr/bin/env python3
"""span_study_tables.py — the span study's tables, the pilot's estimate and the cost lines (run 8, piece S).

Reads flag outputs (JSON Lines, batch_analyze --span-study); runs no analysis process.

  tables   --runs DIR --populations FILE --out DIR [--dcml-grader FILE.py:FUNCTION]
      DIR holds <pop>/<id>.jsonl for pop in i, ii, iii (the growth runs). Writes DIR_OUT/tables.json,
      DIR_OUT/tables.md and DIR_OUT/whole_score_cases.txt (every selection run that grew to the whole score).
      Per population (brief item 5), each figure with a 95 % interval by resampling pieces (2,000 draws,
      seed 20261223, percentile):
        - converged under A (stop test A fired), and A before the whole score; premature A stops (a later
          non-empty step's reading differs from A's — what B would have caught); stopped by B;
        - the extent at A (measures each side, k_A * step: median, 90th percentile, maximum);
        - grew to the whole score; truncated by a cap; empty decodes per growth step k;
        - the converged reading against the whole-score reading by duration within the selection (tonic,
          mode, chord = (root, quality), all three; the duration where neither reading has a segment is
          left out of the denominator);
        - (iii) selections with a non-empty converged reading where the whole score's decode is empty
          (OI-215);
        - agreement with the human analyses: (i) through span_study_grade (S's restriction of a8's grading:
          root, Roman numeral, key against the local key), converged reading and whole-score reading on the
          same selections; (ii) through --dcml-grader when given (D's grader in its range mode: a function
          f(piece, regions, a, b) -> dict of duration tallies, piece = the populations.json entry, regions
          = the .ours.json region dicts, [a, b) in ticks), else not computed;
        - the second-step check (the same selection at step 2n converges to the same reading as at n);
        - the selections whose growth range has more than one key signature, or one other than tick 0's.
      Selections are matched to the human analyses by tick range only.

  estimate --log FILE --populations FILE --k K [--budget-h 4]
      The pilot's estimate of each population's total at K processes: the mean wall time per piece of the
      pilot jobs (the log's output paths name the population) times the population's pieces, over K.

  cost     --runs DIR [DIR ...] --out FILE
      Act 7's cost lines: each DIR one repetition of the cost runs (<id>.jsonl). Per selection: the decode
      time of the converged span (the step where A fired; else the last step), its fixed cost (table load +
      record assembly) apart, and the whole-score decode; the median and the range over the repetitions.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import random
import statistics
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

SEED = 20261223
DRAWS = 2000


def read_jsonl(path: Path) -> list:
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]


def identity(reading: list) -> list:
    return [(c["start"], c["end"], c["tonicPc"], c["isMajor"], c["classKey"]) for c in reading]


def agreement(r1: list, r2: list, a: int, b: int) -> dict:
    """Duration within [a, b) where the two readings agree on tonic, mode, chord, all three; and the
    duration where at least one of them has a segment (the denominator)."""
    bounds = sorted({a, b} | {c["start"] for c in r1 + r2} | {c["end"] for c in r1 + r2})
    bounds = [t for t in bounds if a <= t <= b]
    out = {"den": 0, "tonic": 0, "mode": 0, "chord": 0, "all": 0}

    def at(r, t):
        return next((c for c in r if c["start"] <= t < c["end"]), None)

    for t0, t1 in zip(bounds, bounds[1:]):
        c1, c2 = at(r1, t0), at(r2, t0)
        if c1 is None and c2 is None:
            continue
        w = t1 - t0
        out["den"] += w
        if c1 is None or c2 is None:
            continue
        tonic = c1["tonicPc"] == c2["tonicPc"]
        mode = c1["isMajor"] == c2["isMajor"]
        chord = (c1["rootPc"], c1["quality"]) == (c2["rootPc"], c2["quality"])
        out["tonic"] += w * tonic
        out["mode"] += w * mode
        out["chord"] += w * chord
        out["all"] += w * (tonic and mode and chord)
    return out


def bootstrap(per_piece: dict, stat) -> tuple:
    """stat(list of per-piece values) on the pieces, and its 95 % percentile interval by resampling pieces."""
    keys = sorted(per_piece)
    if not keys:
        return None, None, None
    point = stat([per_piece[k] for k in keys])
    rng = random.Random(SEED)
    vals = []
    for _ in range(DRAWS):
        v = stat([per_piece[rng.choice(keys)] for _ in keys])
        if v is not None:
            vals.append(v)
    if not vals:
        return point, None, None
    vals.sort()
    return point, vals[int(0.025 * (len(vals) - 1))], vals[int(0.975 * (len(vals) - 1))]


def share(pred, base=lambda r: True):
    """A stat: the share of runs (pooled over the resampled pieces) with pred among those with base."""
    def stat(groups):
        num = den = 0
        for runs in groups:
            for r in runs:
                if base(r):
                    den += 1
                    num += bool(pred(r))
        return num / den if den else None
    return stat


def quantile_of(key, q, base=lambda r: True):
    def stat(groups):
        xs = sorted(key(r) for runs in groups for r in runs if base(r))
        if not xs:
            return None
        if q == "max":
            return xs[-1]
        return xs[min(len(xs) - 1, int(round(q * (len(xs) - 1))))]
    return stat


def ratio_of(num_key, den_key, base=lambda r: True):
    def stat(groups):
        num = sum(r[num_key] for runs in groups for r in runs if base(r))
        den = sum(r[den_key] for runs in groups for r in runs if base(r))
        return num / den if den else None
    return stat


def tally_ratio(field, agree, disagree):
    def stat(groups):
        num = den = 0
        for runs in groups:
            for r in runs:
                t = r.get(field)
                if t:
                    num += t.get(agree, 0)
                    den += t.get(agree, 0) + t.get(disagree, 0)
        return num / den if den else None
    return stat


def load_grader(spec):
    if not spec:
        return None
    path, func = spec.rsplit(":", 1)
    mod_spec = importlib.util.spec_from_file_location("dcml_grader_plugin", path)
    mod = importlib.util.module_from_spec(mod_spec)
    mod_spec.loader.exec_module(mod)
    return getattr(mod, func)


def analyse_runs(pop: str, piece: dict, lines: list, s_grader, d_grader) -> list:
    header = next(x for x in lines if x.get("type") == "header")
    ref = next((x for x in lines if x.get("type") == "reference"), None)
    ref_sel = {s["index"]: s for s in ref["selections"]} if ref else {}
    truncated = any(x.get("type") == "truncated" for x in lines)
    out = []
    for s in (x for x in lines if x.get("type") == "selection"):
        if "error" in s:
            continue
        steps = s["steps"]
        a, b = s["selStartTick"], s["selEndTick"]
        r = {"pop": pop, "piece": piece["id"], "corpus": piece.get("corpus"), "index": s["index"],
             "step": s["step"], "end": s["end"], "stopA": s["stopA"], "stopB": s["stopB"],
             "nSteps": len(steps), "emptyByK": {st["k"]: st["empty"] for st in steps},
             "grewWhole": any(st["whole"] for st in steps), "truncated": s["end"] in ("capSelection", "capScore"),
             "selMeasures": s["hi"] - s["lo"] + 1}
        ka = s["stopA"]
        r["convergedA"] = ka is not None
        r["convergedBounded"] = ka is not None and not steps[ka]["whole"]
        r["extentA"] = ka * s["step"] if ka is not None else None
        nonempty = [st for st in steps if not st["empty"]]
        conv = steps[ka] if ka is not None else (nonempty[-1] if nonempty else None)
        r["premature"] = ka is not None and any(not st["empty"] and identity(st["reading"])
                                                != identity(steps[ka]["reading"]) for st in steps[ka + 1:])
        whole = ref_sel.get(s["index"])
        r["wholeEmpty"] = ref is not None and ref["nSegments"] == 0
        r["convNonEmpty"] = conv is not None and bool(conv["reading"])
        r["convReading"] = identity(conv["reading"]) if conv else None
        # run 9, act 6 item 3 (correction 2): a selection whose whole-score reading is empty is left out of
        # the agreement-with-the-whole-score figures and reported in a row of its own.
        r["wholeSelEmpty"] = whole is not None and not whole["reading"]
        if conv is not None and whole is not None and not r["wholeSelEmpty"]:
            ag = agreement(conv["reading"], whole["reading"], a, b)
            for k, v in ag.items():
                r[f"ag_{k}"] = v
        ks = s["keySigInRange"]
        r["keySigChange"] = len(ks) > 1 or (bool(ks) and header.get("sigFifths") is not None
                                             and ks[0] != header["sigFifths"])
        if conv is not None and whole is not None:
            if s_grader is not None:
                r["human_conv"] = s_grader(piece, conv["oursDocument"], a, b)
                r["human_whole"] = s_grader(piece, whole["oursDocument"], a, b)
            elif d_grader is not None:
                r["human_conv"] = d_grader(piece, conv["oursDocument"]["regions"], a, b)
                r["human_whole"] = d_grader(piece, whole["oursDocument"]["regions"], a, b)
        r["scoreTruncated"] = truncated
        out.append(r)
    return out


def make_s_grader():
    import span_study_grade as g
    cache = {}

    def grade(piece, doc, a, b):
        stem = piece["stem"]
        if stem not in cache:
            cache[stem] = (g.load_wir(stem), g.load_m21(stem))
        wir, m21 = cache[stem]
        return g.grade_document_range(stem, doc, wir, m21, a, b)
    return grade


def cmd_tables(args) -> None:
    pops = json.loads(Path(args.populations).read_text(encoding="utf-8"))
    d_grader = load_grader(args.dcml_grader)
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    tables, md, whole_cases = {}, [], []
    for pop in ("i", "ii", "iii"):
        s_grader = make_s_grader() if pop == "i" else None
        per_piece = {}
        for piece in pops[pop]:
            path = Path(args.runs) / pop / f"{piece['id']}.jsonl"
            if not path.exists():
                continue
            runs = analyse_runs(pop, piece, read_jsonl(path), s_grader, d_grader if pop == "ii" else None)
            if runs:
                per_piece[piece["id"]] = runs
        first = {k: [r for r in v if r["step"] == min(x["step"] for x in v)] for k, v in per_piece.items()}
        n_runs = sum(len(v) for v in first.values())
        conv = lambda r: r["convergedA"]
        figs = {
            "pieces": len(first), "selections (first step)": n_runs,
            "converged under A": bootstrap(first, share(conv)),
            "converged under A before the whole score": bootstrap(first, share(lambda r: r["convergedBounded"])),
            "premature A stops (of those converged)": bootstrap(first, share(lambda r: r["premature"], conv)),
            "stopped by B": bootstrap(first, share(lambda r: r["end"] == "stopB")),
            "extent at A, median (measures each side)": bootstrap(first, quantile_of(lambda r: r["extentA"], 0.5, conv)),
            "extent at A, 90th percentile": bootstrap(first, quantile_of(lambda r: r["extentA"], 0.9, conv)),
            "extent at A, maximum": bootstrap(first, quantile_of(lambda r: r["extentA"], "max", conv)),
            "grew to the whole score": bootstrap(first, share(lambda r: r["grewWhole"])),
            "truncated by a cap": bootstrap(first, share(lambda r: r["truncated"])),
            "converged = whole, tonic (duration)": bootstrap(first, ratio_of("ag_tonic", "ag_den", lambda r: "ag_den" in r)),
            "converged = whole, mode (duration)": bootstrap(first, ratio_of("ag_mode", "ag_den", lambda r: "ag_den" in r)),
            "converged = whole, chord (duration)": bootstrap(first, ratio_of("ag_chord", "ag_den", lambda r: "ag_den" in r)),
            "converged = whole, all three (duration)": bootstrap(first, ratio_of("ag_all", "ag_den", lambda r: "ag_den" in r)),
            "key signature change in range": bootstrap(first, share(lambda r: r["keySigChange"])),
        }
        ks = sorted({k for v in first.values() for r in v for k in r["emptyByK"]})
        figs["empty decodes by step k"] = {str(k): bootstrap(first, share(lambda r, k=k: r["emptyByK"].get(k),
                                                                          lambda r, k=k: k in r["emptyByK"]))
                                           for k in ks}
        # run 9, act 6 item 3 (correction 2): the row of its own
        figs["selections whose whole-score reading is empty (left out of the agreement figures)"] = bootstrap(
            first, share(lambda r: r["wholeSelEmpty"]))
        figs["selections whose whole-score reading is empty, count"] = sum(
            1 for v in first.values() for r in v if r["wholeSelEmpty"])
        # run 9, act 6 item 3 (correction 1): computed for population (ii) as well as (iii)
        if pop in ("ii", "iii"):
            figs["answer where the whole score has none"] = bootstrap(
                first, share(lambda r: r["convNonEmpty"], lambda r: r["wholeEmpty"]))
            figs["selections in scores whose whole decode is empty"] = sum(
                1 for v in first.values() for r in v if r["wholeEmpty"])
        if any("human_conv" in r for v in first.values() for r in v):
            for side in ("conv", "whole"):
                f = f"human_{side}"
                figs[f"human: root agree ({side})"] = bootstrap(first, tally_ratio(f, "b_root_agree", "b_root_dis"))
                figs[f"human: RN agree ({side})"] = bootstrap(first, tally_ratio(f, "b_rn_agree", "b_rn_dis"))
                figs[f"human: key agree, local ({side})"] = bootstrap(
                    first, tally_ratio(f, "b_key_agree_local", "b_key_dis_local"))
        else:
            figs["human agreement"] = "not computed (no grader for this population)"
        # the second-step check: the same selection converged at n and at 2n
        pairs = {}
        for k, v in per_piece.items():
            by_sel = defaultdict(dict)
            for r in v:
                by_sel[r["index"]][r["step"]] = r
            pairs[k] = [sel for sel in by_sel.values() if len(sel) == 2]
        def second_stat(groups):
            num = den = 0
            for sels in groups:
                for sel in sels:
                    r1, r2 = (sel[s] for s in sorted(sel))
                    if r1["convergedA"] and r2["convergedA"]:
                        den += 1
                        num += r1["convReading"] == r2["convReading"]
            return num / den if den else None
        figs["second step: same converged reading"] = bootstrap({k: v for k, v in pairs.items() if v}, second_stat)
        figs["second step: pairs"] = sum(len(v) for v in pairs.values())
        tables[pop] = figs
        md.append(f"## population ({pop})\n")
        for name, val in figs.items():
            md.append(f"- {name}: {json.dumps(val)}")
        md.append("")
        for k, v in first.items():
            for r in v:
                if r["grewWhole"]:
                    whole_cases.append(f"({pop}) {k} selection {r['index']} step {r['step']}: end {r['end']}, "
                                       f"stopA {r['stopA']}, steps {r['nSteps']}")
    (out_dir / "tables.json").write_text(json.dumps(tables, indent=1), encoding="utf-8")
    (out_dir / "tables.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (out_dir / "whole_score_cases.txt").write_text("\n".join(whole_cases) + "\n", encoding="utf-8")
    print(f"wrote {out_dir / 'tables.json'}, tables.md, whole_score_cases.txt ({len(whole_cases)} cases)")


def cmd_estimate(args) -> None:
    pops = json.loads(Path(args.populations).read_text(encoding="utf-8"))
    walls = defaultdict(list)
    for line in Path(args.log).read_text(encoding="utf-8").splitlines():
        parts = line.split("\t")
        if len(parts) < 5:
            continue
        pop = Path(parts[0]).parent.name
        walls[pop].append(float(parts[4]))
    for pop in ("i", "ii", "iii"):
        if not walls[pop]:
            print(f"({pop}) no pilot job in the log")
            continue
        mean = statistics.mean(walls[pop])
        total_h = mean * len(pops[pop]) / args.k / 3600.0
        verdict = "within" if total_h <= args.budget_h else "OVER — thin by the stated rule"
        print(f"({pop}) pilot {len(walls[pop])} pieces, mean {mean:.1f} s/piece (range {min(walls[pop]):.1f}-"
              f"{max(walls[pop]):.1f}); {len(pops[pop])} pieces at K={args.k}: {total_h:.2f} h, {verdict} "
              f"the {args.budget_h} h budget")


def cmd_cost(args) -> None:
    reps = [Path(d) for d in args.runs]
    rows = defaultdict(list)
    for rep in reps:
        for path in sorted(rep.glob("*.jsonl")):
            lines = read_jsonl(path)
            ref = next((x for x in lines if x.get("type") == "reference"), None)
            for s in (x for x in lines if x.get("type") == "selection" and "steps" in x):
                st = s["steps"][s["stopA"]] if s["stopA"] is not None else s["steps"][-1]
                rows[(path.stem, s["index"], s["step"])].append({
                    "decodeMs": st["decodeMs"], "fixedMs": st["loadMs"] + st["assemblyMs"],
                    "nEvents": st["nEvents"], "k": st["k"], "converged": s["stopA"] is not None,
                    "wholeDecodeMs": ref["decodeMs"] if ref else None})
    out = []
    for key in sorted(rows):
        v = rows[key]
        def med_range(f):
            xs = [x[f] for x in v if x[f] is not None]
            return (statistics.median(xs), min(xs), max(xs)) if xs else (None, None, None)
        out.append({"piece": key[0], "selection": key[1], "step": key[2], "repetitions": len(v),
                    "k": v[0]["k"], "nEvents": v[0]["nEvents"], "converged": v[0]["converged"],
                    "decodeMs [median, min, max]": med_range("decodeMs"),
                    "fixedMs [median, min, max]": med_range("fixedMs"),
                    "wholeDecodeMs [median, min, max]": med_range("wholeDecodeMs")})
    Path(args.out).write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(f"wrote {args.out} ({len(out)} selections)")


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("tables")
    t.add_argument("--runs", required=True)
    t.add_argument("--populations", required=True)
    t.add_argument("--out", required=True)
    t.add_argument("--dcml-grader")
    e = sub.add_parser("estimate")
    e.add_argument("--log", required=True)
    e.add_argument("--populations", required=True)
    e.add_argument("--k", type=int, required=True)
    e.add_argument("--budget-h", type=float, default=4.0)
    c = sub.add_parser("cost")
    c.add_argument("--runs", nargs="+", required=True)
    c.add_argument("--out", required=True)
    args = ap.parse_args()
    {"tables": cmd_tables, "estimate": cmd_estimate, "cost": cmd_cost}[args.cmd](args)


if __name__ == "__main__":
    main()
