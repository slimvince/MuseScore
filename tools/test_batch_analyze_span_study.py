#!/usr/bin/env python3
"""batch_analyze --span-study: the bounded-context span study's instrument (fix plan run 8, piece S).

Run as the other batch_analyze scripts are run:

    python tools/test_batch_analyze_span_study.py --batch-analyze <exe> --repo-root .

Exit 0 on pass. Every case is a real batch_analyze run on tools/corpus/bwv227.7.xml (the chorale the
regression script reads), writing only into a temporary folder:

1. Off by default: a --joint-inference run without the flag writes, after CRLF->LF, exactly the
   committed tools/corpus/baroque/bwv227.7.ours.json.
2. Refusals: --span-study beside another output option, without an output path, or with an unknown
   mode exits 1 and writes nothing.
3. "measures": the documented lines (header, measures, end), the rows covering every event in order.
4. "growth": per selection and step, steps k = 0, 1, ... with the documented fields; the stop tests as
   the output states them (A = the first k whose reading equals the previous non-empty step's; the run
   ends at three equal non-empty readings, the whole score, or a cap); producerParity true; every
   reading inside the selection's ticks; and the reference's regions equal case 1's .ours.json regions.
5. The selection cap (capSelectionS tiny): each run stops after its first step, ending "capSelection".
6. The score cap (capScoreS tiny): exit 4, the output's last line "truncated", no "end" line.
7. "fixed-window": one line per downbeat the whole decode covers, each with the requested width.
8. "facts": the whole Piece's events, then the spans of each step up to the whole score; two runs
   identical once every field ending in "Ms" is removed.

On the code before this patch --span-study is an unknown option (exit 1), so cases 3 to 8 fail there.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from pathlib import Path

EXIT_SCORE_CAP = 4   # tools/batch_analyze.cpp, kExitSpanStudyScoreCap
STEP_FIELDS = {"k", "measureLo", "measureHi", "eventLo", "eventHi", "nEvents", "reachesStart", "reachesEnd",
               "whole", "spanStartTick", "spanEndTick", "sliceMs", "loadMs", "decodeMs", "assemblyMs",
               "reusedReference", "complete", "nSegments", "empty", "counted", "changed", "reading",
               "oursDocument"}
READING_FIELDS = {"start", "end", "tonicPc", "isMajor", "key", "classKey", "rootPc", "quality", "chordSymbol",
                  "romanNumeral"}


def run(exe: Path, args: list) -> subprocess.CompletedProcess:
    return subprocess.run([str(exe)] + [str(a) for a in args], check=False, capture_output=True, text=True)


def read_lines(path: Path) -> list:
    with path.open(encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def write_request(tmp: Path, name: str, request: dict) -> Path:
    path = tmp / name
    path.write_text(json.dumps(request), encoding="utf-8")
    return path


def span_study(exe: Path, score: Path, tmp: Path, name: str, request: dict, expect_rc: int = 0) -> list:
    req = write_request(tmp, f"{name}.request.json", request)
    out = tmp / f"{name}.jsonl"
    completed = run(exe, [score, out, "--span-study", req])
    if completed.returncode != expect_rc:
        raise AssertionError(f"{name}: exit {completed.returncode} != {expect_rc}\nstderr:\n{completed.stderr}")
    return read_lines(out)


def identity(reading: list) -> list:
    """The reading as the stop tests compare it (the header's readingIdentity)."""
    return [(c["start"], c["end"], c["tonicPc"], c["isMajor"], c["classKey"]) for c in reading]


def strip_ms(value):
    if isinstance(value, dict):
        return {k: strip_ms(v) for k, v in value.items() if not k.endswith("Ms")}
    if isinstance(value, list):
        return [strip_ms(v) for v in value]
    return value


def check_off_by_default(exe: Path, repo: Path, score: Path, tmp: Path) -> list:
    out = tmp / "joint.ours.json"
    completed = run(exe, [score, out, "--preset", "Baroque", "--joint-inference", repo / "tools" / "joint_estimator"])
    if completed.returncode != 0:
        raise AssertionError(f"joint run: exit {completed.returncode}\nstderr:\n{completed.stderr}")
    committed = repo / "tools" / "corpus" / "baroque" / "bwv227.7.ours.json"
    got = out.read_bytes().replace(b"\r\n", b"\n")
    want = committed.read_bytes().replace(b"\r\n", b"\n")
    if got != want:
        raise AssertionError(f"without --span-study the joint output differs from {committed}")
    return json.loads(got.decode("utf-8"))["regions"]


def check_refusals(exe: Path, repo: Path, score: Path, tmp: Path) -> None:
    req = write_request(tmp, "refuse.request.json", {"mode": "measures"})
    out = tmp / "refuse.jsonl"
    cases = {
        "beside --joint-inference": [score, out, "--span-study", req, "--joint-inference",
                                     repo / "tools" / "joint_estimator"],
        "beside --dump-fullspine": [score, out, "--span-study", req, "--dump-fullspine", "--legacy-analysis"],
        "without an output path": [score, "--span-study", req],
    }
    for label, args in cases.items():
        completed = run(exe, args)
        if completed.returncode != 1:
            raise AssertionError(f"refusal {label}: exit {completed.returncode} != 1\nstderr:\n{completed.stderr}")
        if out.exists():
            raise AssertionError(f"refusal {label}: an output was written")
    bad = write_request(tmp, "bad.request.json", {"mode": "everything"})
    completed = run(exe, [score, out, "--span-study", bad])
    if completed.returncode != 1 or out.exists():
        raise AssertionError(f"unknown mode: exit {completed.returncode} != 1, or an output was written")


def check_header(lines: list, mode: str) -> dict:
    if not lines or lines[0].get("type") != "header" or lines[0].get("mode") != mode:
        raise AssertionError(f"{mode}: the first line is not the {mode} header: {lines[:1]}")
    if len(lines) < 2 or lines[1].get("type") != "measures":
        raise AssertionError(f"{mode}: the second line is not the measure table")
    if lines[-1].get("type") != "end" or lines[-1].get("exit") != 0:
        raise AssertionError(f"{mode}: the last line is not a clean end: {lines[-1]}")
    header = lines[0]
    for field in ("stem", "nEvents", "nNotes", "sigFifths", "declaredMode", "segCap",
                  "measureMin", "measureMax", "measuresMonotone", "keySignatureChanges", "capSelectionS",
                  "capScoreS", "adapterMs"):
        if field not in header:
            raise AssertionError(f"{mode}: the header lacks {field!r}")
    if header["stem"] != "bwv227.7" or header["nEvents"] <= 0 or header["segCap"] != 4:
        raise AssertionError(f"{mode}: unexpected header {header}")
    return header


def check_measures(exe: Path, score: Path, tmp: Path) -> tuple:
    lines = span_study(exe, score, tmp, "measures", {"mode": "measures"})
    header = check_header(lines, "measures")
    if len(lines) != 3:
        raise AssertionError(f"measures: {len(lines)} lines, expected header, measures, end")
    rows = lines[1]["rows"]
    expect = 0
    for measure, first, last, start, end in rows:
        if first != expect or last <= first or end <= start:
            raise AssertionError(f"measures: row {[measure, first, last, start, end]} breaks the event order")
        expect = last
    if expect != header["nEvents"]:
        raise AssertionError(f"measures: the rows cover {expect} of {header['nEvents']} events")
    return header, rows


def check_growth(exe: Path, score: Path, tmp: Path, rows: list, header: dict, joint_regions: list) -> None:
    real = [r[0] for r in rows if r[0] >= 1]
    first, last = real[0], real[-1]
    selections = [{"lo": first + 1, "hi": first + 1, "steps": [1]},
                  {"lo": last, "hi": last, "steps": [1, 2]}]
    lines = span_study(exe, score, tmp, "growth", {"mode": "growth", "selections": selections})
    check_header(lines, "growth")
    runs = [ln for ln in lines if ln.get("type") == "selection"]
    refs = [ln for ln in lines if ln.get("type") == "reference"]
    if len(runs) != 3 or len(refs) != 1:
        raise AssertionError(f"growth: {len(runs)} selection lines and {len(refs)} reference lines, expected 3 and 1")
    n_events = header["nEvents"]
    for r in runs:
        label = f"growth selection {r['index']} step {r['step']}"
        steps = r["steps"]
        if not steps or steps[0]["k"] != 0 or [s["k"] for s in steps] != list(range(len(steps))):
            raise AssertionError(f"{label}: the steps are not k = 0, 1, ...")
        if (steps[0]["eventLo"], steps[0]["eventHi"]) != (r["selEventLo"], r["selEventHi"]):
            raise AssertionError(f"{label}: step 0 is not the selection alone")
        if r["producerParity"] is not True:
            raise AssertionError(f"{label}: producerParity {r['producerParity']!r}")
        prev = None
        equal_run = 0
        stop_a = None
        for s in steps:
            if set(s) != STEP_FIELDS:
                raise AssertionError(f"{label}: step fields {sorted(set(s) ^ STEP_FIELDS)} differ from the documented")
            if s["whole"] != (s["eventLo"] == 0 and s["eventHi"] == n_events):
                raise AssertionError(f"{label}: 'whole' disagrees with the event range at k={s['k']}")
            if s["empty"] != (s["nSegments"] == 0):
                raise AssertionError(f"{label}: 'empty' disagrees with nSegments at k={s['k']}")
            for cell in s["reading"]:
                if set(cell) != READING_FIELDS or not (r["selStartTick"] <= cell["start"] < cell["end"]
                                                       <= r["selEndTick"]):
                    raise AssertionError(f"{label}: a reading cell outside the selection or malformed: {cell}")
            if s["oursDocument"].get("analysisPath") != "joint":
                raise AssertionError(f"{label}: the step's oursDocument is not the joint writer's")
            counted = s["k"] > 0 and not s["empty"] and prev is not None and not prev["empty"]
            if s["counted"] != counted:
                raise AssertionError(f"{label}: 'counted' wrong at k={s['k']}")
            changed = counted and identity(s["reading"]) != identity(prev["reading"])
            if s["changed"] != (changed if counted else None):
                raise AssertionError(f"{label}: 'changed' wrong at k={s['k']}")
            equal_run = 0 if s["empty"] else (equal_run + 1 if counted and not changed else 1)
            if equal_run >= 2 and stop_a is None:
                stop_a = s["k"]
            prev = s
        if r["stopA"] != stop_a:
            raise AssertionError(f"{label}: stopA {r['stopA']} != {stop_a}")
        end = r["end"]
        if end == "stopB":
            if equal_run < 3 or r["stopB"] != steps[-1]["k"]:
                raise AssertionError(f"{label}: ends stopB without three equal non-empty readings")
        elif end == "whole":
            if not steps[-1]["whole"] or r["stopB"] is not None:
                raise AssertionError(f"{label}: ends 'whole' but the last step is not the whole score")
        else:
            raise AssertionError(f"{label}: end {end!r} (no cap was asked for)")
    ref = refs[0]
    if ref["oursDocument"]["regions"] != joint_regions:
        raise AssertionError("growth: the reference's regions differ from the --joint-inference output's")
    if sorted(s["index"] for s in ref["selections"]) != [0, 1]:
        raise AssertionError("growth: the reference does not read every selection")


def check_selection_cap(exe: Path, score: Path, tmp: Path, rows: list) -> None:
    real = [r[0] for r in rows if r[0] >= 1]
    lines = span_study(exe, score, tmp, "selcap", {"mode": "growth", "capSelectionS": 0.001,
                                                   "selections": [{"lo": real[1], "hi": real[1], "steps": [1]}]})
    runs = [ln for ln in lines if ln.get("type") == "selection"]
    if len(runs) != 1 or runs[0]["end"] != "capSelection" or len(runs[0]["steps"]) != 1:
        raise AssertionError(f"selection cap: expected one run ending capSelection after one step: {runs}")


def check_score_cap(exe: Path, score: Path, tmp: Path, rows: list) -> None:
    real = [r[0] for r in rows if r[0] >= 1]
    selections = [{"lo": m, "hi": m, "steps": [1]} for m in real]
    lines = span_study(exe, score, tmp, "scorecap", {"mode": "growth", "capScoreS": 0.05, "selections": selections},
                       expect_rc=EXIT_SCORE_CAP)
    if lines[-1].get("type") != "truncated" or lines[-1].get("cap") != "score":
        raise AssertionError(f"score cap: the last line is not the truncated line: {lines[-1]}")
    if any(ln.get("type") == "end" for ln in lines):
        raise AssertionError("score cap: an end line was written after the cap")


def check_fixed_window(exe: Path, score: Path, tmp: Path) -> None:
    lines = span_study(exe, score, tmp, "window", {"mode": "fixed-window", "spans": [4]})
    check_header(lines, "fixed-window")
    windows = [ln for ln in lines if ln.get("type") == "window"]
    summary = [ln for ln in lines if ln.get("type") == "windows"]
    if not windows or len(summary) != 1 or summary[0]["queries"] != len(windows):
        raise AssertionError("fixed-window: the window lines and their summary disagree")
    for w in windows:
        if set(w["spans"]) != {"4"} or not {"key", "class", "root"} <= set(w["whole"]):
            raise AssertionError(f"fixed-window: malformed line {w}")
        s = w["spans"]["4"]
        if not ({"eventLo", "eventHi", "clippedToWhole"} <= set(s)) or not ("key" in s or s.get("reading", 0) is None):
            raise AssertionError(f"fixed-window: malformed width entry {s}")


def check_facts(exe: Path, score: Path, tmp: Path, rows: list, header: dict) -> None:
    real = [r[0] for r in rows if r[0] >= 1]
    request = {"mode": "facts", "selections": [{"lo": real[1], "hi": real[2], "steps": [2]}]}
    lines = span_study(exe, score, tmp, "facts", request)
    again = span_study(exe, score, tmp, "facts2", request)
    if strip_ms(lines) != strip_ms(again):
        raise AssertionError("facts: two runs differ once the timing fields are removed")
    facts_header = check_header(lines, "facts")
    facts = [ln for ln in lines if ln.get("type") == "facts"]
    whole = facts[0]
    if whole["scope"] != "whole" or [e[0] for e in whole["events"]] != list(range(header["nEvents"])):
        raise AssertionError("facts: the first facts line is not the whole Piece, event by event")
    spans = facts[1:]
    if not spans or [s["k"] for s in spans] != list(range(len(spans))) or not spans[-1]["whole"]:
        raise AssertionError("facts: the spans are not k = 0, 1, ... up to the whole score")
    for s in spans:
        if [e[0] for e in s["events"]] != list(range(s["eventLo"], s["eventHi"])):
            raise AssertionError(f"facts: span k={s['k']} does not number its events eventLo..eventHi")
        if len(s["events"][0]) != len(facts_header["factFields"]):
            raise AssertionError("facts: an event does not have the documented fields")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch-analyze", required=True)
    parser.add_argument("--repo-root", required=True)
    args = parser.parse_args()

    exe = Path(args.batch_analyze).resolve()
    repo = Path(args.repo_root).resolve()
    score = repo / "tools" / "corpus" / "bwv227.7.xml"

    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp = Path(tmp_dir)
        joint_regions = check_off_by_default(exe, repo, score, tmp)
        check_refusals(exe, repo, score, tmp)
        header, rows = check_measures(exe, score, tmp)
        check_growth(exe, score, tmp, rows, header, joint_regions)
        check_selection_cap(exe, score, tmp, rows)
        check_score_cap(exe, score, tmp, rows)
        check_fixed_window(exe, score, tmp)
        check_facts(exe, score, tmp, rows, header)

    print("batch_analyze --span-study checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
