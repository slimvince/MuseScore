#!/usr/bin/env python3
"""Checks for the batch tool's joint render and its command line (run 7 of the fix plan, piece B3).

Run as the other batch_analyze scripts are run:

    python tools/test_batch_analyze_B3.py --repo-root . --batch-analyze <exe> [--work-dir <dir>]

Exit 0 on pass; every failed check is printed, then the exit code is 1.

1. H-S-7: the joint render's quality map (jointOursQuality in
   src/composing/analysis/joint/jointrender.cpp) is a copy, value for value, of the Python probe's
   _QUAL_STR (tools/joint_estimator/probe_run.py), the convention the joint corpus was graded under.
   Nothing generates one from the other, so this check ties them: it reads both from source (the
   Python one with ast, without importing the probe) and compares them key for key.
2. H-7.6-10: an argument that matches no option fails. `<score> <out> --dump-fanuot` (a mistyped
   option) and `<score> <out> extra.json` (a third positional argument) each exit 1 with one
   `ERROR:` line and write no output; before the fix both exited 0 and wrote the standard JSON.
   A control run (`<score> <out> --preset Baroque`) still exits 0 and writes its output.
3. H-7.6-23: an output that cannot be written fails. `--decode-keymode` and `--validate-slices`
   with an output path in a folder that does not exist each exit 1 with one `ERROR: cannot write
   output file:` line; before the fix they exited 0 (or 2) and wrote nothing.

The batch_analyze runs need --batch-analyze; without it they are reported as skipped (not passed).
They read a one-measure score this script writes into the work folder (a new temporary folder, or
--work-dir), and write only there, never a file of this repository.
"""

from __future__ import annotations

import argparse
import ast
import os
import re
import subprocess
import tempfile
from pathlib import Path

RENDER_CPP = Path("src/composing/analysis/joint/jointrender.cpp")
PROBE_RUN = Path("tools/joint_estimator/probe_run.py")

# The smallest score that analyzes: one part, one 4/4 measure, a C major triad as a whole note.
TRIAD_MUSICXML = """<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 3.1 Partwise//EN" "http://www.musicxml.org/dtds/partwise.dtd">
<score-partwise version="3.1">
  <part-list>
    <score-part id="P1"><part-name>Piano</part-name></score-part>
  </part-list>
  <part id="P1">
    <measure number="1">
      <attributes>
        <divisions>1</divisions>
        <key><fifths>0</fifths><mode>major</mode></key>
        <time><beats>4</beats><beat-type>4</beat-type></time>
        <clef><sign>G</sign><line>2</line></clef>
      </attributes>
      <note><pitch><step>C</step><octave>4</octave></pitch><duration>4</duration><voice>1</voice><type>whole</type></note>
      <note><chord/><pitch><step>E</step><octave>4</octave></pitch><duration>4</duration><voice>1</voice><type>whole</type></note>
      <note><chord/><pitch><step>G</step><octave>4</octave></pitch><duration>4</duration><voice>1</voice><type>whole</type></note>
    </measure>
  </part>
</score-partwise>
"""


def run_batch(batch_analyze: Path, args: list[str], cwd: Path) -> subprocess.CompletedProcess:
    env = dict(os.environ)
    env.setdefault("QT_QPA_PLATFORM", "offscreen")
    return subprocess.run([str(batch_analyze)] + args, cwd=str(cwd), env=env, check=False,
                          capture_output=True, text=True, timeout=300)


def write_triad(work: Path) -> Path:
    score = work / "b3_triad.musicxml"
    if not score.exists():
        score.write_text(TRIAD_MUSICXML, encoding="utf-8")
    return score


def check_unknown_arguments(batch_analyze: Path, work: Path) -> None:
    score = write_triad(work)
    problems = []

    control_out = work / "b3_control.ours.json"
    control_out.unlink(missing_ok=True)
    done = run_batch(batch_analyze, [str(score), str(control_out), "--preset", "Baroque"], work)
    if done.returncode != 0 or not control_out.exists():
        problems.append(f"control run: exit {done.returncode}, output written {control_out.exists()} "
                        f"(expected exit 0 and an output)\nstderr:\n{done.stderr}")

    cases = [
        ("mistyped option", ["--dump-fanuot"], "ERROR: unknown option '--dump-fanuot'"),
        ("third positional argument", [str(work / "b3_extra.json")], "ERROR: unexpected argument"),
    ]
    for name, extra, expected in cases:
        out = work / f"b3_{name.replace(' ', '_')}.ours.json"
        out.unlink(missing_ok=True)
        done = run_batch(batch_analyze, [str(score), str(out)] + extra, work)
        errors = [ln for ln in done.stderr.splitlines() if ln.startswith(expected)]
        if done.returncode != 1:
            problems.append(f"{name}: exit {done.returncode} != 1")
        if len(errors) != 1:
            problems.append(f"{name}: expected one stderr line starting {expected!r}; stderr:\n{done.stderr}")
        if out.exists():
            problems.append(f"{name}: an output was written to {out.name}")
    if problems:
        raise AssertionError("unknown arguments (H-7.6-10):\n  " + "\n  ".join(problems))


def check_unwritable_output(batch_analyze: Path, work: Path) -> None:
    score = write_triad(work)
    missing_dir = work / "b3_no_such_folder"
    if missing_dir.exists():
        raise AssertionError(f"{missing_dir} exists; the check needs a folder that does not")
    problems = []
    # --decode-keymode belongs to the old analysis, so it needs --legacy-analysis.
    for flag, more in (("--decode-keymode", ["--legacy-analysis"]), ("--validate-slices", [])):
        out = missing_dir / f"b3{flag.replace('-', '_')}.json"
        done = run_batch(batch_analyze, [str(score), str(out), flag] + more, work)
        expected = "ERROR: cannot write output file: "
        errors = [ln for ln in done.stderr.splitlines() if ln.startswith(expected)]
        if done.returncode != 1:
            problems.append(f"{flag}: exit {done.returncode} != 1")
        if len(errors) != 1:
            problems.append(f"{flag}: expected one stderr line starting {expected!r}; stderr:\n{done.stderr}")
    if problems:
        raise AssertionError("unwritable output (H-7.6-23):\n  " + "\n  ".join(problems))


def python_qual_str(repo_root: Path) -> dict[str, str]:
    """probe_run._QUAL_STR, read with ast (a literal dict)."""
    tree = ast.parse((repo_root / PROBE_RUN).read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "_QUAL_STR" for t in node.targets):
            value = ast.literal_eval(node.value)
            if not isinstance(value, dict):
                raise AssertionError(f"{PROBE_RUN}: _QUAL_STR is not a dict literal")
            return value
    raise AssertionError(f"{PROBE_RUN}: no top-level _QUAL_STR assignment")


def cpp_quality_map(repo_root: Path) -> tuple[dict[str, str], str]:
    """jointOursQuality's kMap and its fallback string, read from the C++ source."""
    text = (repo_root / RENDER_CPP).read_text(encoding="utf-8")
    fn = re.search(r"std::string jointOursQuality\([^)]*\)\s*\{(.*?)\n\}", text, re.S)
    if not fn:
        raise AssertionError(f"{RENDER_CPP}: jointOursQuality's definition not found")
    body = fn.group(1)
    table = re.search(r"kMap\s*=\s*\{(.*?)\};", body, re.S)
    if not table:
        raise AssertionError(f"{RENDER_CPP}: jointOursQuality's kMap initializer not found")
    pairs = re.findall(r'\{\s*"([^"]*)"\s*,\s*"([^"]*)"\s*\}', table.group(1))
    mapping = dict(pairs)
    if len(mapping) != len(pairs):
        raise AssertionError(f"{RENDER_CPP}: kMap names a key twice")
    fallback = re.search(r'std::string\("([^"]*)"\)', body)
    return mapping, (fallback.group(1) if fallback else "")


def check_quality_map(repo_root: Path) -> None:
    py = python_qual_str(repo_root)
    cpp, fallback = cpp_quality_map(repo_root)
    problems = []
    for key in sorted(set(py) | set(cpp)):
        if key not in cpp:
            problems.append(f"{key!r}: in _QUAL_STR ({py[key]!r}) but not in jointOursQuality")
        elif key not in py:
            problems.append(f"{key!r}: in jointOursQuality ({cpp[key]!r}) but not in _QUAL_STR")
        elif py[key] != cpp[key]:
            problems.append(f"{key!r}: jointOursQuality {cpp[key]!r} != _QUAL_STR {py[key]!r}")
    if fallback != "Unknown":
        problems.append(f"jointOursQuality's fallback is {fallback!r}, not 'Unknown'")
    if problems:
        raise AssertionError("quality map drift (H-S-7):\n  " + "\n  ".join(problems))


def run_checks(repo_root: Path, batch_analyze: Path | None, work: Path) -> int:
    checks = [("H-S-7 quality map", lambda: check_quality_map(repo_root))]
    exe_checks = [("H-7.6-10 unknown arguments", lambda: check_unknown_arguments(batch_analyze, work)),
                  ("H-7.6-23 unwritable output", lambda: check_unwritable_output(batch_analyze, work))]
    if batch_analyze is not None:
        checks += exe_checks
    failed = 0
    for name, check in checks:
        try:
            check()
            print(f"PASS {name}")
        except AssertionError as exc:
            failed += 1
            print(f"FAIL {name}: {exc}")
    if batch_analyze is None:
        for name, _ in exe_checks:
            print(f"SKIP {name} (no --batch-analyze)")
    if failed:
        print(f"{failed} of {len(checks)} checks failed")
        return 1
    print(f"all {len(checks)} checks run passed")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", required=True)
    parser.add_argument("--batch-analyze", help="the batch_analyze executable (for checks 2 on)")
    parser.add_argument("--work-dir", help="an existing folder for the score and outputs "
                                           "(default: a new temporary folder)")
    args = parser.parse_args()
    repo_root = Path(args.repo_root).resolve()
    batch_analyze = Path(args.batch_analyze).resolve() if args.batch_analyze else None

    if args.work_dir:
        work = Path(args.work_dir).resolve()
        work.mkdir(parents=True, exist_ok=True)
        return run_checks(repo_root, batch_analyze, work)
    with tempfile.TemporaryDirectory() as tmp:
        return run_checks(repo_root, batch_analyze, Path(tmp))


if __name__ == "__main__":
    raise SystemExit(main())
