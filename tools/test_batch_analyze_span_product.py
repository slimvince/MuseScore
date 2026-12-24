#!/usr/bin/env python3
"""batch_analyze --span-study, mode "product": the product's bounded-span loop against the growth mode.

    python tools/test_batch_analyze_span_product.py --batch-analyze <exe> --repo-root .

Exit 0 on pass. Every case is a real batch_analyze run on tools/corpus/bwv227.7.xml, writing only into a
temporary folder:

1. Refusals: "construction": "subpiece" (the whole score's facts, cut), a setting that is not one of its
   alternatives, no settings, and a selection that is neither measures nor ticks each exit 1 and write nothing.
2. With E1 and the limit 32, each stop test and step gives, step for step, what the growth mode gives on the
   same selections, up to the step at which that stop test first holds, or the whole score. (No note sounds into
   any of these spans; where one does, the product's span holds it and the growth mode's does not. The growth mode
   applies the opening signature's prior to every span, the product only to one that starts in the first measure:
   it changes no reading here.)
3. The answer is the last non-empty step's reading; the cut-off mark is set for the endings "limit" and
   "emptyStep" only.
4. "reuseAnalyses": true gives the same lines as fresh analyses, once every field ending in "Ms" is removed.
5. A selection of ticks that begins and ends inside a bar: step 0 is those ticks, step k the bars they touch and k
   more on each side. Measure 0 is the pickup.
6. The passage guard ("guard": true): before the selections nothing is read but single lookups, and for each
   selection no place reads a measure outside the last step's span and one more on each side.
7. The step of any size: "stepBars": 3 adds three bars on each side a step; "stepSoundingSetChanges": n adds n of the
   whole score's event edges on each side, inside bars too, under the same passage guard.

(The endings under the empty-step rules and the limits: src/composing/tests/joint_boundedspan_tests.cpp; the guard
on the producer's entries: src/composing/tests/joint_passage_guard_tests.cpp.)
"""

from __future__ import annotations

import argparse
import tempfile
from pathlib import Path

from test_batch_analyze_span_study import run, span_study, strip_ms, write_request

# the step fields both modes write
SHARED = ("k", "measureLo", "measureHi", "nEvents", "reachesStart", "reachesEnd", "whole",
          "spanStartTick", "spanEndTick", "nSegments", "empty", "counted", "changed", "reading")
SELECTIONS = [(2, 2), (5, 6)]
BEAT = 480


def setting(stop: str, step: int, empty: str = "E1", limit: int = 32) -> dict:
    return {"stopTest": stop, "stepBars": step, "emptyStep": empty, "limitBars": limit}


def changes(stop: str, step: int, limit: int = 8) -> dict:
    return {"stopTest": stop, "stepSoundingSetChanges": step, "emptyStep": "E1", "limitBars": limit}


def product_request(settings: list, **more) -> dict:
    return {"mode": "product", "settings": settings, "selections": [{"lo": lo, "hi": hi} for lo, hi in SELECTIONS], **more}


def check_header(lines: list) -> None:
    header, end = lines[0], lines[-1]
    if header.get("type") != "header" or header.get("mode") != "product" or header.get("construction") != "reader":
        raise AssertionError(f"product: unexpected first line {header}")
    if header.get("stem") != "bwv227.7" or "sigFifths" not in header or "declaredMode" not in header:
        raise AssertionError(f"product: unexpected header {header}")
    if any(field in header for field in ("nEvents", "nNotes", "measureMax", "keySignatureChanges")):
        raise AssertionError("product: the header states a fact of the whole score")
    if any(ln["type"] == "measures" for ln in lines) or end.get("type") != "end" or end.get("exit") != 0:
        raise AssertionError(f"product: a measure table was written, or no clean end: {end}")


def check_refusals(exe: Path, score: Path, tmp: Path) -> None:
    out = tmp / "refuse.jsonl"
    for label, request in {
        "subpiece": product_request([setting("A", 1)], construction="subpiece"),
        "an empty tick range": {**product_request([setting("A", 1)]),
                                "selections": [{"startTick": 480, "endTick": 480}]},
        "ticks and measures": {**product_request([setting("A", 1)]),
                               "selections": [{"startTick": 0, "endTick": 480, "lo": 1, "hi": 1}]},
        "stop test C": product_request([setting("C", 1)]),
        "step 0": product_request([setting("A", 0)]),
        "step 1.5": product_request([setting("A", 1.5)]),
        "sounding-set step 0": product_request([changes("A", 0)]),
        "both step units": product_request([{**setting("A", 1), "stepSoundingSetChanges": 1}]),
        "no step": product_request([{"stopTest": "A", "emptyStep": "E1", "limitBars": 8}]),
        "limit 64": product_request([setting("A", 1, limit=64)]),
        "no settings": product_request([]),
    }.items():
        completed = run(exe, [score, out, "--span-study", write_request(tmp, "refuse.request.json", request)])
        if completed.returncode != 1 or out.exists():
            raise AssertionError(f"refusal {label}: exit {completed.returncode} != 1, or an output was written")


def check_against_growth(exe: Path, score: Path, tmp: Path) -> None:
    growth = {(ln["lo"], ln["hi"], ln["step"]): ln for ln in span_study(exe, score, tmp, "growth", {
        "mode": "growth", "selections": [{"lo": lo, "hi": hi, "steps": [1, 2]} for lo, hi in SELECTIONS]})
        if ln["type"] == "selection"}
    settings = [setting(stop, step) for stop in "AB" for step in (1, 2)]
    lines = span_study(exe, score, tmp, "product", product_request(settings, construction="reader"))
    check_header(lines)
    runs = [ln for ln in lines if ln["type"] == "selection"]
    if len(runs) != len(SELECTIONS) * len(settings):
        raise AssertionError(f"product: {len(runs)} selection lines, expected {len(SELECTIONS) * len(settings)}")
    for r in runs:
        g = growth[r["lo"], r["hi"], r["step"]]
        label = f"product [{r['lo']}, {r['hi']}] {r['stopTest']} step {r['step']}"
        stop = g["stopA"] if r["stopTest"] == "A" else g["stopB"]
        last = stop if stop is not None else len(g["steps"]) - 1
        if r["lastStep"] != last or len(r["steps"]) != last + 1:
            raise AssertionError(f"{label}: ends at step {r['lastStep']}, the growth mode at {last}")
        for s, t in zip(r["steps"], g["steps"]):
            for field in SHARED:
                if s[field] != t[field]:
                    raise AssertionError(f"{label}: step {s['k']} {field}: {s[field]!r} != {t[field]!r}")
        if r["ending"] != ("whole" if r["steps"][-1]["whole"] else "settled") or r["cutOff"] is not False:
            raise AssertionError(f"{label}: ending {r['ending']!r}, cutOff {r['cutOff']!r}")
        if r["answer"] != r["steps"][r["answerStep"]]["reading"]:
            raise AssertionError(f"{label}: the answer is not its step's reading")


def check_reuse(exe: Path, score: Path, tmp: Path) -> None:
    settings = [setting("B", 1, "E2", 8), setting("A", 2, "E3", 16)]
    fresh, reused = (span_study(exe, score, tmp, name, product_request(settings, reuseAnalyses=reuse))
                     for name, reuse in (("fresh", False), ("reused", True)))
    if strip_ms(fresh[1:]) != strip_ms(reused[1:]):   # the header states which it was
        raise AssertionError("product: reused analyses give other lines than fresh ones")
    for r in fresh:
        if r["type"] == "selection" and r["cutOff"] != (r["ending"] in ("limit", "emptyStep")):
            raise AssertionError(f"product: ending {r['ending']!r} with cutOff {r['cutOff']!r}")


def check_ticks(exe: Path, score: Path, tmp: Path) -> None:
    table = next(ln for ln in span_study(exe, score, tmp, "table", {"mode": "measures"}) if ln["type"] == "measures")
    starts = {row[0]: row[3] for row in table["rows"]}
    start, end = starts[3] + BEAT, starts[4] + 2 * BEAT
    request = {**product_request([setting("B", 1)]),
               "selections": [{"startTick": start, "endTick": end}, {"lo": 0, "hi": 0}]}
    ticks, pickup = (ln for ln in span_study(exe, score, tmp, "ticks", request) if ln["type"] == "selection")
    if "lo" in ticks or (ticks["selStartTick"], ticks["selEndTick"]) != (start, end):
        raise AssertionError(f"ticks: the line does not state its selection: {ticks}")
    for s in ticks["steps"]:
        k = s["k"]
        want = (start, end) if k == 0 else (starts.get(3 - k, 0), starts[4 + k + 1])
        if (s["spanStartTick"], s["spanEndTick"]) != want or (s["measureLo"], s["measureHi"]) != (max(3 - k, 1), 4 + k):
            raise AssertionError(f"ticks: step {k} spans {s['spanStartTick']} to {s['spanEndTick']}, expected {want}")
    if ticks["lastStep"] < 2 or (ticks["recordStartTick"], ticks["recordEndTick"]) != (start, end):
        raise AssertionError(f"ticks: unexpected record: {ticks}")
    if 0 in starts:
        if (pickup["steps"][0]["spanStartTick"], pickup["steps"][0]["spanEndTick"]) != (starts[0], starts[1]):
            raise AssertionError(f"measure 0 is not the pickup: {pickup['steps'][0]}")
    elif "error" not in pickup:
        raise AssertionError(f"a score without a pickup has no measure 0: {pickup}")


def check_guard(exe: Path, score: Path, tmp: Path) -> None:
    problems = []
    for reuse in (False, True):
        request = {**product_request([setting("A", 1)], guard=True, reuseAnalyses=reuse),
                   "selections": [{"lo": 6, "hi": 6}, {"startTick": 6 * 4 * BEAT, "endTick": 6 * 4 * BEAT + BEAT}]}
        lines = [ln for ln in span_study(exe, score, tmp, "guard", request) if ln["type"] == "guard"]
        if [ln["scope"] for ln in lines] != ["tool", "selection", "selection"]:
            raise AssertionError(f"guard: unexpected lines {[ln['scope'] for ln in lines]}")
        for n, ln in enumerate(lines):
            lo, hi = ln["allowed"] or (0, 0)
            for place, read in ln["places"].items():
                outside = [m for m in read["measures"] if not lo <= m < hi]
                if outside and place not in ("point lookup", "tied chain start"):
                    problems.append(f"line {n} ({ln['scope']}), reuse {reuse}: place '{place}' read "
                                    f"{len(outside)} measure(s) outside [{lo}, {hi}): ticks {outside}")
    if problems:
        raise AssertionError("the passage guard:\n" + "\n".join(problems))


def check_step_sizes(exe: Path, score: Path, tmp: Path) -> None:
    whole = next(ln for ln in span_study(exe, score, tmp, "facts", {"mode": "facts", "selections": []}) if ln["type"] == "facts")
    events = [(e[1], e[2]) for e in whole["events"]]   # start and end, of the fields the header names
    edges = sorted({tick for event in events for tick in event})
    start, end = next(event for event in events if event[0] >= 6 * 4 * BEAT)
    request = {**product_request([changes("B", 1), changes("B", 3), setting("B", 3)], guard=True),
               "selections": [{"startTick": start, "endTick": end}]}
    lines = span_study(exe, score, tmp, "sizes", request)
    by_one, by_three, bars = (ln for ln in lines if ln["type"] == "selection")
    for r, count in ((by_one, 1), (by_three, 3)):
        if (r["step"], r.get("stepUnit")) != (count, "soundingSetChanges") or r["lastStep"] < 2:
            raise AssertionError(f"sounding-set step: unexpected line {r}")
        lo, hi = edges.index(start), edges.index(end)
        for s in r["steps"]:
            want = [edges[max(0, lo - s["k"] * count)], edges[min(len(edges) - 1, hi + s["k"] * count)]]
            if [s["fromTick"], s["toTick"]] != want:
                raise AssertionError(f"sounding-set step {count}: step {s['k']} is {s['fromTick']} to {s['toTick']}, not {want}")
    if bars["step"] != 3 or "stepUnit" in bars or "fromTick" in bars["steps"][0]:
        raise AssertionError(f"bars: unexpected line {bars}")
    first = bars["steps"][0]
    for s in bars["steps"][1:]:
        if s["measureHi"] != first["measureHi"] + 3 * s["k"] and not s["reachesEnd"]:
            raise AssertionError(f"3 bars: step {s['k']} reaches measure {s['measureHi']}")
        if s["measureLo"] != max(1, first["measureLo"] - 3 * s["k"]):
            raise AssertionError(f"3 bars: step {s['k']} begins in measure {s['measureLo']}")
    for ln in lines:
        lo, hi = (ln["allowed"] or (0, 0)) if ln["type"] == "guard" else (0, 0)
        for place, read in ln.get("places", {}).items():
            outside = [m for m in read["measures"] if not lo <= m < hi]
            if outside and place not in ("point lookup", "tied chain start"):
                raise AssertionError(f"step sizes: place '{place}' read outside [{lo}, {hi}): ticks {outside}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch-analyze", required=True)
    parser.add_argument("--repo-root", required=True)
    args = parser.parse_args()
    exe = Path(args.batch_analyze).resolve()
    score = Path(args.repo_root).resolve() / "tools" / "corpus" / "bwv227.7.xml"
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp = Path(tmp_dir)
        check_refusals(exe, score, tmp)
        check_against_growth(exe, score, tmp)
        check_reuse(exe, score, tmp)
        check_ticks(exe, score, tmp)
        check_guard(exe, score, tmp)
        check_step_sizes(exe, score, tmp)
    print("batch_analyze --span-study product checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
