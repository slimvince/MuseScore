#!/usr/bin/env python3
"""Checks for the batch tool's command line (run 7 of the fix plan, piece B3).

Run as the other batch_analyze scripts are run:

    python tools/test_batch_analyze_B3.py --repo-root . --batch-analyze <exe> [--work-dir <dir>]

Exit 0 on pass; every failed check is printed, then the exit code is 1.

1. H-7.6-10: an argument that matches no option fails. `<score> <out> --dump-fanuot` (a mistyped
   option) and `<score> <out> extra.json` (a third positional argument) each exit 1 with one
   `ERROR:` line and write no output; before the fix both exited 0 and wrote the standard JSON.
   A control run (`<score> <out> --preset Baroque`) still exits 0 and writes its output.
2. H-7.6-23: an output that cannot be written fails. `--dump-vl` and `--validate-slices`
   with an output path in a folder that does not exist each exit 1 with one `ERROR: cannot write
   output file:` line; before the fix they exited 0 (or 2) and wrote nothing.

The runs read a one-measure score this script writes into the work folder (a new temporary folder, or
--work-dir), and write only there, never a file of this repository.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import tempfile
from pathlib import Path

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
    for flag in ("--dump-vl", "--validate-slices"):
        out = missing_dir / f"b3{flag.replace('-', '_')}.json"
        done = run_batch(batch_analyze, [str(score), str(out), flag], work)
        expected = "ERROR: cannot write output file: "
        errors = [ln for ln in done.stderr.splitlines() if ln.startswith(expected)]
        if done.returncode != 1:
            problems.append(f"{flag}: exit {done.returncode} != 1")
        if len(errors) != 1:
            problems.append(f"{flag}: expected one stderr line starting {expected!r}; stderr:\n{done.stderr}")
    if problems:
        raise AssertionError("unwritable output (H-7.6-23):\n  " + "\n  ".join(problems))


def run_checks(batch_analyze: Path, work: Path) -> int:
    checks = [("H-7.6-10 unknown arguments", check_unknown_arguments),
              ("H-7.6-23 unwritable output", check_unwritable_output)]
    failed = 0
    for name, check in checks:
        try:
            check(batch_analyze, work)
            print(f"PASS {name}")
        except AssertionError as exc:
            failed += 1
            print(f"FAIL {name}: {exc}")
    if failed:
        print(f"{failed} of {len(checks)} checks failed")
        return 1
    print(f"all {len(checks)} checks run passed")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", required=True)
    parser.add_argument("--batch-analyze", required=True)
    parser.add_argument("--work-dir", help="an existing folder for the score and outputs "
                                           "(default: a new temporary folder)")
    args = parser.parse_args()
    batch_analyze = Path(args.batch_analyze).resolve()

    if args.work_dir:
        work = Path(args.work_dir).resolve()
        work.mkdir(parents=True, exist_ok=True)
        return run_checks(batch_analyze, work)
    with tempfile.TemporaryDirectory() as tmp:
        return run_checks(batch_analyze, Path(tmp))


if __name__ == "__main__":
    raise SystemExit(main())
