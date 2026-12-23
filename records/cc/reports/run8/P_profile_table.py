#!/usr/bin/env python3
"""Fix plan run 8, piece P: the profile's tables, from p_act7_runs.py's runs.csv and the runs' stderr files.

For each part (A: --joint-inference; B: the producer route), score and thread setting, over the profile build's
runs with MUSE_JOINT_PROFILE=1:
  - each stage's time: median and range (min to max) of the runs, in ms;
  - each stage's share of its denominator, per run, then median and range: part A's decode stages over the
    call-site decode time (ji.decode), part A's process stages over the process wall time, part B's producer
    stages over producer.total;
  - derived (residual) stages, computed per run before the median: decode.step1.content_items (step 1 less the
    candidate generation), decode.step3.other (step 3 less its eight timed parts), decode.loop_other (the inner
    total less setup, steps 1-3 and the terminal), decode.teardown (ji.decode less the inner total: the decode's
    locals freed and the worker threads joined), process.other (the wall time less init_modules, load_score,
    ji.total and delete_score: process start, Git Bash start, argument parsing, exit);
  - decode.tie_walks_nested is NESTED (its time is inside the step-3 parts and the terminal) and is never added;
  - the counters (each run's value; "varies" when the runs differ);
  - the profile's own cost: per part, score and thread setting, the profile build's wall times against HEAD's
    (median and range each); "within" when the profile's median lies inside HEAD's range, else the bound
    (profile max - HEAD min) / HEAD min, stated as the largest overhead the ranges allow;
  - the outputs: the number of distinct output hashes per part and score over every run of both builds (1 = all
    identical).
A range is not an interval: two ranges that overlap are not a difference (the instruction's act 7).

Usage: python p_profile_table.py --runs-csv <out-dir>/runs.csv --out-md <file.md> --out-csv <file.csv>
Writes only the two files named.
"""
import argparse
import csv
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

STAGE_RE = re.compile(r"^\[joint-profile\] stage=(\S+) ms=([0-9.]+) n=(\d+)\s*$")
COUNTER_RE = re.compile(r"^\[joint-profile\] counter=(\S+) value=(\d+)\s*$")
CONTEXT_RE = re.compile(r"^\[joint-profile\] context (.*)$")

DECODE_ORDER = [
    ("decode.setup", False), ("decode.step1_candidates_and_items", False),
    ("decode.step1.candidate_generation", True), ("decode.step1.content_items", True),
    ("decode.step2_content_scoring", False), ("decode.step3_transitions", False),
    ("decode.step3.summarize", True), ("decode.step3.key_change_prepass", True),
    ("decode.step3.cadence_entry", True), ("decode.step3.initial_segment", True),
    ("decode.step3.same_key_query", True), ("decode.step3.same_key_compare", True),
    ("decode.step3.key_change_term", True), ("decode.step3.state_update", True),
    ("decode.step3.other", True), ("decode.terminal_backtrack", False), ("decode.loop_other", False),
    ("decode.teardown", False), ("decode.tie_walks_nested", True),
]
STEP3_PARTS = ["decode.step3.summarize", "decode.step3.key_change_prepass", "decode.step3.cadence_entry",
               "decode.step3.initial_segment", "decode.step3.same_key_query", "decode.step3.same_key_compare",
               "decode.step3.key_change_term", "decode.step3.state_update"]
PROCESS_ORDER = ["init_modules", "load_score", "ji.total", "ji.tables_load", "ji.vocabulary", "ji.adapter_load",
                 "ji.facts", "ji.decode", "ji.render", "ji.write_output", "delete_score", "process.other"]
PRODUCER_ORDER = ["producer.total", "producer.facts", "producer.core_total", "producer.tables_load",
                  "producer.vocabulary", "producer.adapter_load", "producer.decode", "assemble_record",
                  "posterior_slice", "probe.total", "load_score", "init_modules"]


def parse_stderr(path):
    stages, counters, context = {}, {}, []
    p = Path(path)
    if not p.exists():
        return stages, counters, context
    for line in p.read_text(encoding="utf-8", errors="replace").splitlines():
        m = STAGE_RE.match(line)
        if m:
            # a stage printed more than once in one run (none expected) is summed, and flagged by n
            name, ms, n = m.group(1), float(m.group(2)), int(m.group(3))
            if name in stages:
                stages[name] = (stages[name][0] + ms, stages[name][1] + n)
            else:
                stages[name] = (ms, n)
            continue
        m = COUNTER_RE.match(line)
        if m:
            counters[m.group(1)] = int(m.group(2))
            continue
        m = CONTEXT_RE.match(line)
        if m:
            context.append(m.group(1))
    return stages, counters, context


def derive(st, wall_ms):
    v = {k: ms for k, (ms, _n) in st.items()}
    if wall_ms is not None:
        v["wall_ms"] = wall_ms
    g = v.get
    if "decode.step1_candidates_and_items" in v and "decode.step1.candidate_generation" in v:
        v["decode.step1.content_items"] = v["decode.step1_candidates_and_items"] - v["decode.step1.candidate_generation"]
    if "decode.step3_transitions" in v and all(k in v for k in STEP3_PARTS):
        v["decode.step3.other"] = v["decode.step3_transitions"] - sum(v[k] for k in STEP3_PARTS)
    top = ["decode.setup", "decode.step1_candidates_and_items", "decode.step2_content_scoring",
           "decode.step3_transitions", "decode.terminal_backtrack"]
    if "decode.inner_total" in v and all(k in v for k in top):
        v["decode.loop_other"] = v["decode.inner_total"] - sum(v[k] for k in top)
    if "ji.decode" in v and "decode.inner_total" in v:
        v["decode.teardown"] = v["ji.decode"] - v["decode.inner_total"]
    if wall_ms is not None and all(k in v for k in ("init_modules", "load_score", "ji.total")):
        v["process.other"] = wall_ms - g("init_modules") - g("load_score") - g("ji.total") - g("delete_score", 0.0)
    return v


def med_range(xs):
    if not xs:
        return None
    return statistics.median(xs), min(xs), max(xs)


def fmt_ms(t):
    return "—" if t is None else f"{t[0]:,.1f} ({t[1]:,.1f}–{t[2]:,.1f})"


def fmt_pct(t):
    return "—" if t is None else f"{t[0]:.1f} % ({t[1]:.1f}–{t[2]:.1f})"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs-csv", required=True)
    ap.add_argument("--out-md", required=True)
    ap.add_argument("--out-csv", required=True)
    args = ap.parse_args()

    rows = list(csv.DictReader(open(args.runs_csv, encoding="utf-8")))
    if not rows:
        print("no runs", file=sys.stderr)
        return 1

    # group the profile build's runs with the profile on
    groups = defaultdict(list)          # (part, score, threads) -> [(run, derived, counters, context)]
    walls = defaultdict(list)           # (part, score, threads, build, env) -> [wall_ms]
    hashes = defaultdict(set)           # (part, score) -> {sha}
    missing = []
    for r in rows:
        wall = float(r["wall_ms"])
        walls[(r["part"], r["score"], r["threads"], r["build"], r["profile_env"])].append(wall)
        hashes[(r["part"], r["score"])].add(r["output_sha256"])
        if r["build"] == "profile" and r["profile_env"] == "1":
            st, ctr, ctx = parse_stderr(r["stderr"])
            if not st:
                missing.append(r["stderr"])
            groups[(r["part"], r["score"], r["threads"])].append((int(r["run"]), derive(st, wall), ctr, ctx, wall))

    out_csv_rows = []
    md = ["# P — the profile's tables (generated by p_profile_table.py; figures quoted from this file only)", "",
          f"Source: `{args.runs_csv}` ({len(rows)} runs).", ""]
    if missing:
        md += ["**Runs with no [joint-profile] line (the profile did not print):** " + ", ".join(missing), ""]

    def table(part, order, denom_of, title, nested_names):
        nonlocal md
        keys = sorted(k for k in groups if k[0] == part)
        if not keys:
            return
        md += [f"## {title}", ""]
        for key in keys:
            _part, score, threads = key
            runs = sorted(groups[key], key=lambda t: t[0])
            md += [f"### {score}, threads = {threads} ({len(runs)} runs)", "",
                   "| stage | ms, median (range) | share, median (range) |", "|---|---|---|"]
            for name, *rest in order:
                xs, shares = [], []
                for (_run, v, _c, _x, wall) in runs:
                    if name in v:
                        xs.append(v[name])
                        d = denom_of(v, wall)
                        if d:
                            shares.append(100.0 * v[name] / d)
                mr, sr = med_range(xs), med_range(shares)
                label = name + (" (nested; never added)" if name in nested_names else "")
                indent = "  ↳ " if (rest and rest[0]) else ""
                md.append(f"| {indent}{label} | {fmt_ms(mr)} | {fmt_pct(sr)} |")
                if mr:
                    out_csv_rows.append({"part": part, "score": score, "threads": threads, "stage": name,
                                         "runs": len(xs), "ms_median": f"{mr[0]:.3f}", "ms_min": f"{mr[1]:.3f}",
                                         "ms_max": f"{mr[2]:.3f}",
                                         "share_median_pct": f"{sr[0]:.3f}" if sr else "",
                                         "share_min_pct": f"{sr[1]:.3f}" if sr else "",
                                         "share_max_pct": f"{sr[2]:.3f}" if sr else ""})
            md.append("")
            # counters
            names = sorted({c for (_r, _v, ctr, _x, _w) in runs for c in ctr})
            if names:
                md += ["| counter | value |", "|---|---|"]
                for c in names:
                    vals = sorted({ctr.get(c) for (_r, _v, ctr, _x, _w) in runs})
                    md.append(f"| {c} | {vals[0]:,} |" if len(vals) == 1 else
                              f"| {c} | varies: {', '.join(f'{x:,}' for x in vals if x is not None)} |")
                md.append("")
            ctxs = sorted({x for (_r, _v, _c, ctx, _w) in runs for x in ctx})
            if ctxs:
                md += ["Context: " + "; ".join(f"`{x}`" for x in ctxs), ""]

    # ji.decode comes from P-2 (tools/batch_analyze.cpp); without it the share falls back to decode.inner_total
    table("A", [(n, ind) for n, ind in DECODE_ORDER],
          lambda v, w: v.get("ji.decode") or v.get("decode.inner_total"),
          "Part A — the decode's stages (share of the call-site decode time, ji.decode; decode.inner_total "
          "where P-2 was not applied)",
          {"decode.tie_walks_nested"})
    table("A", [(n, n.startswith("ji.") and n != "ji.total") for n in PROCESS_ORDER] + [("wall_ms", False)],
          lambda v, w: w, "Part A — the process's stages (share of the process wall time)", set())
    table("B", [(n, False) for n in PRODUCER_ORDER], lambda v, w: v.get("producer.total"),
          "Part B — the producer's stages (share of producer.total; probe.total and the loads are outside it)",
          set())

    # the profile's own cost
    md += ["## The profile's own cost (process wall time, profile build with MUSE_JOINT_PROFILE=1 against HEAD)",
           "", "| part | score | threads | profile ms, median (range) | HEAD ms, median (range) | verdict |",
           "|---|---|---|---|---|---|"]
    for (part, score, threads) in sorted({(k[0], k[1], k[2]) for k in walls}):
        p = med_range(walls.get((part, score, threads, "profile", "1"), []))
        h = med_range(walls.get((part, score, threads, "head", "1"), []))
        if p is None or h is None:
            verdict = "not compared (a build is missing)"
        elif h[1] <= p[0] <= h[2]:
            verdict = "within HEAD's range"
        else:
            bound = 100.0 * (p[2] - h[1]) / h[1]
            verdict = f"outside HEAD's range: overhead bound {bound:+.2f} % ((profile max − HEAD min) / HEAD min)"
        md.append(f"| {part} | {score} | {threads} | {fmt_ms(p)} | {fmt_ms(h)} | {verdict} |")
        out_csv_rows.append({"part": part, "score": score, "threads": threads, "stage": "COST:" + verdict,
                             "runs": "", "ms_median": f"{p[0]:.3f}" if p else "", "ms_min": f"{p[1]:.3f}" if p else "",
                             "ms_max": f"{p[2]:.3f}" if p else "",
                             "share_median_pct": f"{h[0]:.3f}" if h else "", "share_min_pct": f"{h[1]:.3f}" if h else "",
                             "share_max_pct": f"{h[2]:.3f}" if h else ""})
    md += ["", "(In the COST rows of the CSV the share columns hold HEAD's ms median, min and max.)", ""]

    md += ["## The outputs", "", "| part | score | distinct output hashes over every run of both builds |", "|---|---|---|"]
    for (part, score), hs in sorted(hashes.items()):
        md.append(f"| {part} | {score} | {len(hs)}{'' if len(hs) == 1 else ' — DIFFER'} |")
    md.append("")

    Path(args.out_md).write_text("\n".join(md) + "\n", encoding="utf-8")
    with open(args.out_csv, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["part", "score", "threads", "stage", "runs", "ms_median", "ms_min",
                                           "ms_max", "share_median_pct", "share_min_pct", "share_max_pct"])
        w.writeheader()
        w.writerows(out_csv_rows)
    print(f"wrote {args.out_md} and {args.out_csv}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
