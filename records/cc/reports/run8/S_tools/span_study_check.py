#!/usr/bin/env python3
"""span_study_check.py — the span study instrument's validation, brief item 3 (a) to (e) (run 8, piece S).

Each subcommand reads flag outputs (JSON Lines) and existing files, writes a report to --report, prints
its last line, and exits 0 on PASS, 1 on FAIL. It runs no analysis process.

  a  --runs DIR --start DIR --sample FILE
     The growth run with no selection (the reference only) on each chorale: its reference
     "oursDocument" regions equal act 2's F/start/baroque/<stem>.ours.json "regions" (both made by
     writeJointInferenceJson: the same schema, compared value for value after json.load).
  b  --runs DIR --detail FILE --exclusions STEMS...
     fixed-window 4/8/16: every query of tools/joint_estimator/window_study_detail.json, matched by tick,
     has the same (key, class) at each of the three widths. The named exclusions (input parity,
     prediction.md P10) are reported apart; any other difference, or a query the flag did not write, fails.
  c  --runs DIR --sample FILE
     facts: on every span, the facts of every event more than four beats (1,920 ticks) and one event from
     either edge — local index l with 1 <= l <= n-2, start(l) - 1920 >= end(0), end(l) + 1920 <= start(n-1)
     — equal the whole Piece's facts of that event; every edge difference is listed by field.
  d  --runs DIR --a8 DIR --sample FILE
     S's restriction of a8's grading (span_study_grade.grade_range), applied range by range to each
     chorale's whole-score reading (the reference regions of (a)'s runs; each range graded with the
     regions overlapping it, as the study grades a selection) over the partition of the ticks at the
     adapter's measure starts (measure 0 included), summed, equals a8's per-piece figures: the variant-(b)
     and variant-(a) root-failure durations of G0/a8_start's cell files, and grid_score_regions' scored,
     unscored and bucket durations. Chorales a8 leaves out (OI-405) are named and skipped.
  e  --first DIR --second DIR
     Two runs: the same files, each line equal once every field whose name ends in "Ms" is removed.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

BIG = 10 ** 12
EDGE_TICKS = 1920
CELL_RE = re.compile(r"^(\S+)@(\d+)\s+\[(\d+),(\d+)\) w=\s*(\d+)")


def read_jsonl(path: Path) -> list:
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]


def by_type(lines: list, t: str) -> list:
    return [x for x in lines if x.get("type") == t]


def finish(report: Path, lines: list, ok: bool) -> int:
    lines.append(f"OVERALL: {'PASS' if ok else 'FAIL'}")
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(lines[-1])
    return 0 if ok else 1


def sample_stems(path: str) -> list:
    return Path(path).read_text(encoding="utf-8").split()


def check_a(args) -> int:
    out, ok = [], True
    for stem in sample_stems(args.sample):
        lines = read_jsonl(Path(args.runs) / f"{stem}.jsonl")
        refs = by_type(lines, "reference")
        want = json.loads((Path(args.start) / f"{stem}.ours.json").read_text(encoding="utf-8"))["regions"]
        got = refs[0]["oursDocument"]["regions"] if refs else None
        same = got == want
        ok &= same
        out.append(f"{stem}: {'equal' if same else 'DIFFERENT'} ({len(got or [])} vs {len(want)} regions)")
    return finish(Path(args.report), out, ok)


def check_b(args) -> int:
    detail = json.loads(Path(args.detail).read_text(encoding="utf-8"))["pieces"]
    excluded = set(args.exclusions or [])
    out, ok = [], True
    totals = Counter()
    for stem in sorted(detail):
        path = Path(args.runs) / f"{stem}.jsonl"
        windows = {w["tick"]: w for w in by_type(read_jsonl(path), "window")} if path.exists() else None
        diffs = []
        for q in detail[stem]:
            for width in ("4", "8", "16"):
                ref = q["spans"].get(width)
                if not ref or "key" not in ref:
                    continue
                totals["excluded" if stem in excluded else "compared"] += 1
                w = windows.get(q["tick"]) if windows is not None else None
                got = (w or {}).get("spans", {}).get(width)
                if not got or got.get("key") != ref["key"] or got.get("class") != ref["class"]:
                    diffs.append((q["tick"], width, (ref["key"], ref["class"]),
                                  (got.get("key"), got.get("class")) if got else None))
        if stem in excluded:
            totals["excluded_diff"] += len(diffs)
            out.append(f"{stem}: NAMED EXCLUSION, {len(diffs)} difference(s)"
                       + "".join(f"\n    tick {t} width {wd}: window study {r} flag {g}" for t, wd, r, g in diffs))
        elif diffs or windows is None:
            ok = False
            totals["diff"] += len(diffs)
            out.append(f"{stem}: FAIL, {'no output; ' if windows is None else ''}{len(diffs)} difference(s)"
                       + "".join(f"\n    tick {t} width {wd}: window study {r} flag {g}" for t, wd, r, g in diffs))
    out.append(f"queries x widths compared: {totals['compared']} (differences {totals['diff']}); "
               f"in the named exclusions: {totals['excluded']} (differences {totals['excluded_diff']})")
    return finish(Path(args.report), out, ok)


def interior(events: list, l: int) -> bool:
    n = len(events)
    return (1 <= l <= n - 2 and events[l][1] - EDGE_TICKS >= events[0][2]
            and events[l][2] + EDGE_TICKS <= events[n - 1][1])


def check_c(args) -> int:
    out, ok = [], True
    edge = Counter()
    edge_examples = defaultdict(list)
    spans_total = events_interior = events_edge = 0
    for stem in sample_stems(args.sample):
        lines = read_jsonl(Path(args.runs) / f"{stem}.jsonl")
        fields = by_type(lines, "header")[0]["factFields"]
        facts = by_type(lines, "facts")
        whole = {e[0]: e for e in facts[0]["events"]}
        bad = 0
        for f in facts[1:]:
            if "events" not in f:
                continue
            spans_total += 1
            ev = f["events"]
            for l, e in enumerate(ev):
                ref = whole[e[0]]
                diff = [fields[i] for i in range(len(fields)) if e[i] != ref[i]]
                if interior(ev, l):
                    events_interior += 1
                    if diff:
                        bad += 1
                        if bad <= 20:
                            out.append(f"{stem}: INTERIOR difference, span k={f['k']} sel {f['index']} event "
                                       f"{e[0]}: {diff}")
                else:
                    events_edge += 1
                    for name in diff:
                        edge[name] += 1
                        if len(edge_examples[name]) < 5:
                            edge_examples[name].append(f"{stem} sel {f['index']} k={f['k']} event {e[0]} "
                                                       f"(local {l} of {len(ev)})")
        ok &= bad == 0
        out.append(f"{stem}: {len(facts) - 1} spans, interior differences {bad}")
    out.append(f"spans {spans_total}; interior events {events_interior}; edge events {events_edge}")
    out.append("edge differences by field: " + json.dumps(dict(edge)))
    for name, ex in sorted(edge_examples.items()):
        out.append(f"  {name}: " + "; ".join(ex))
    return finish(Path(args.report), out, ok)


def a8_cell_sums(path: Path) -> Counter:
    sums = Counter()
    for line in path.read_text(encoding="utf-8").splitlines():
        m = CELL_RE.match(line)
        if m:
            sums[m.group(1)] += int(m.group(5))
    return sums


def check_d(args) -> int:
    import span_study_grade as g
    a8 = Path(args.a8)
    left_out = set(json.loads((a8 / "summary.json").read_text(encoding="utf-8"))["baroque"]["coverage"]
                   ["wir_left_out_stems"])
    b_sums = a8_cell_sums(a8 / "baroque_variant_b_root_fail_cells.txt")
    a_sums = a8_cell_sums(a8 / "baroque_variant_a_root_fail_cells.txt")
    out, ok = [], True
    for stem in sample_stems(args.sample):
        if stem in left_out:
            out.append(f"{stem}: left out of a8's graded set (OI-405); not checked")
            continue
        lines = read_jsonl(Path(args.runs) / f"{stem}.jsonl")
        ours = g.regions_from_document(by_type(lines, "reference")[0]["oursDocument"])
        rows = by_type(lines, "measures")[0]["rows"]
        wir, m21 = g.load_wir(stem), g.load_m21(stem)
        cuts = [r[3] for r in rows]
        bounds = [-BIG] + cuts[1:] + [BIG]
        summed = Counter()
        for a, b in zip(bounds, bounds[1:]):
            sub = [r for r in ours if r.start_tick < b and r.end_tick > a]
            summed.update(g.tally(g.grade_range(stem, sub, wir, m21, a, b)))
        oracle = g.crn.grid_score_regions(ours, wir)
        checks = {
            "variant (b) root failures == a8": summed.get("b_root_dis", 0) == b_sums.get(stem, 0),
            "variant (a) root failures == a8": summed.get("a_root_dis_dur", 0) == a_sums.get(stem, 0),
            "scored == grid_score_regions": summed.get("scored_dur", 0) == oracle.scored_dur,
            "unscored == grid_score_regions": summed.get("unscored_dur", 0) == oracle.unscored_dur,
            "buckets == grid_score_regions": {k[7:]: v for k, v in summed.items() if k.startswith("bucket:") and v}
            == {k: v for k, v in oracle.bucket_dur.items() if v},
        }
        bad = [k for k, v in checks.items() if not v]
        ok &= not bad
        out.append(f"{stem}: {'PASS' if not bad else 'FAIL ' + str(bad)} ranges={len(bounds) - 1} "
                   f"b_root_dis={summed.get('b_root_dis', 0)}/{b_sums.get(stem, 0)} "
                   f"a_root_dis={summed.get('a_root_dis_dur', 0)}/{a_sums.get(stem, 0)} "
                   f"scored={summed.get('scored_dur', 0)}/{oracle.scored_dur}")
    return finish(Path(args.report), out, ok)


def strip_ms(v):
    if isinstance(v, dict):
        return {k: strip_ms(x) for k, x in v.items() if not k.endswith("Ms")}
    if isinstance(v, list):
        return [strip_ms(x) for x in v]
    return v


def check_e(args) -> int:
    first, second = Path(args.first), Path(args.second)
    names1 = sorted(p.name for p in first.glob("*.jsonl"))
    names2 = sorted(p.name for p in second.glob("*.jsonl"))
    out, ok = [], names1 == names2 and bool(names1)
    if names1 != names2:
        out.append(f"different file sets: {names1} vs {names2}")
    for name in sorted(set(names1) & set(names2)):
        a = [strip_ms(x) for x in read_jsonl(first / name)]
        b = [strip_ms(x) for x in read_jsonl(second / name)]
        same = a == b
        ok &= same
        out.append(f"{name}: {'identical' if same else 'DIFFERENT'} ({len(a)} lines)")
    return finish(Path(args.report), out, ok)


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in "abcde":
        p = sub.add_parser(name)
        p.add_argument("--report", required=True)
        if name in "abcd":
            p.add_argument("--runs", required=True)
        if name in "acd":
            p.add_argument("--sample", required=True)
        if name == "a":
            p.add_argument("--start", required=True)
        if name == "b":
            p.add_argument("--detail", required=True)
            p.add_argument("--exclusions", nargs="*")
        if name == "d":
            p.add_argument("--a8", required=True)
        if name == "e":
            p.add_argument("--first", required=True)
            p.add_argument("--second", required=True)
    args = ap.parse_args()
    sys.exit({"a": check_a, "b": check_b, "c": check_c, "d": check_d, "e": check_e}[args.cmd](args))


if __name__ == "__main__":
    main()
