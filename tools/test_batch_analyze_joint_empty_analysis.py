#!/usr/bin/env python3
"""batch_analyze --joint-inference: an empty joint analysis fails loudly (H-7.5-38, OI-388).

Run as the batch_analyze regression script is run:

    python tools/test_batch_analyze_joint_empty_analysis.py --batch-analyze <exe> --repo-root .

Exit 0 on pass. Two cases, each a real batch_analyze --joint-inference run:

1. A score with no notes (one measure of rest, written by this script as MusicXML into a temporary
   folder). The fact adapter extracts it (the adapter fails only on a null score, which batch_analyze
   never passes: an unloadable score exits 1 before the joint path), the piece has no events, so the
   decode is not complete and no region is written. Expected: the output file is still written as
   before (`"analysisPath": "joint"`, `"regions": []`), the exit code is EXIT_EMPTY_ANALYSIS, and
   stderr carries the line `joint-inference: EMPTY ANALYSIS for <stem>: <reason>`.
2. A Bach chorale (tools/corpus/bwv227.7.xml, the chorale the regression script reads): exit 0, at
   least one region, and no EMPTY ANALYSIS line.

It writes only into its temporary folder, never a file of this repository.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from pathlib import Path

# batch_analyze's exit code for an empty joint analysis (tools/batch_analyze.cpp,
# kExitJointEmptyAnalysis). 1 is every other error; 2 is --validate-slices' invariant failure.
EXIT_EMPTY_ANALYSIS = 3
EMPTY_PREFIX = "joint-inference: EMPTY ANALYSIS for "

# The smallest score that loads and has nothing to analyze: one part, one 4/4 measure, a whole rest.
NO_NOTES_MUSICXML = """<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 3.1 Partwise//EN" "http://www.musicxml.org/dtds/partwise.dtd">
<score-partwise version="3.1">
  <part-list>
    <score-part id="P1"><part-name>Voice</part-name></score-part>
  </part-list>
  <part id="P1">
    <measure number="1">
      <attributes>
        <divisions>1</divisions>
        <key><fifths>0</fifths><mode>major</mode></key>
        <time><beats>4</beats><beat-type>4</beat-type></time>
        <clef><sign>G</sign><line>2</line></clef>
      </attributes>
      <note><rest measure="yes"/><duration>4</duration><voice>1</voice></note>
    </measure>
  </part>
</score-partwise>
"""


def run_joint(batch_analyze: Path, joint_dir: Path, input_path: Path, output_path: Path):
    completed = subprocess.run(
        [str(batch_analyze), str(input_path), str(output_path), "--preset", "Baroque",
         "--joint-inference", str(joint_dir)],
        check=False,
        capture_output=True,
        text=True,
    )
    return completed


def load_output(output_path: Path, completed) -> dict:
    if not output_path.exists():
        raise AssertionError(
            f"no output written to {output_path} (exit {completed.returncode})\n"
            f"stderr:\n{completed.stderr}")
    with output_path.open(encoding="utf-8") as handle:
        return json.load(handle)


def check_no_notes(batch_analyze: Path, joint_dir: Path, tmp: Path) -> None:
    stem = "joint_no_notes"
    score = tmp / f"{stem}.musicxml"
    score.write_text(NO_NOTES_MUSICXML, encoding="utf-8")
    out = tmp / f"{stem}.ours.json"
    completed = run_joint(batch_analyze, joint_dir, score, out)

    data = load_output(out, completed)
    if data.get("analysisPath") != "joint":
        raise AssertionError(f"no-notes: analysisPath {data.get('analysisPath')!r} != 'joint'")
    if data.get("regions") != []:
        raise AssertionError(f"no-notes: expected an empty region list, got {data.get('regions')!r}")
    if completed.returncode != EXIT_EMPTY_ANALYSIS:
        raise AssertionError(
            f"no-notes: exit {completed.returncode} != {EXIT_EMPTY_ANALYSIS} (the empty-analysis code)\n"
            f"stderr:\n{completed.stderr}")
    expected = f"{EMPTY_PREFIX}{stem}: "
    lines = [ln for ln in completed.stderr.splitlines() if ln.startswith(EMPTY_PREFIX)]
    if len(lines) != 1 or not lines[0].startswith(expected):
        raise AssertionError(
            f"no-notes: expected exactly one stderr line starting {expected!r}, got {lines!r}\n"
            f"stderr:\n{completed.stderr}")


def check_chorale(batch_analyze: Path, joint_dir: Path, chorale: Path, tmp: Path) -> None:
    out = tmp / f"{chorale.stem}.ours.json"
    completed = run_joint(batch_analyze, joint_dir, chorale, out)
    if completed.returncode != 0:
        raise AssertionError(
            f"chorale {chorale.name}: exit {completed.returncode} != 0\nstderr:\n{completed.stderr}")
    data = load_output(out, completed)
    if data.get("analysisPath") != "joint":
        raise AssertionError(f"chorale: analysisPath {data.get('analysisPath')!r} != 'joint'")
    if not data.get("regions"):
        raise AssertionError(f"chorale {chorale.name}: the region list is empty")
    if EMPTY_PREFIX in completed.stderr:
        raise AssertionError(f"chorale {chorale.name}: unexpected EMPTY ANALYSIS line\n{completed.stderr}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch-analyze", required=True)
    parser.add_argument("--repo-root", required=True)
    args = parser.parse_args()

    batch_analyze = Path(args.batch_analyze).resolve()
    repo_root = Path(args.repo_root).resolve()
    # The <artifact-dir> argument --joint-inference requires; the production tables and weights
    # are the compiled-in embedded artifacts, so it is not read for fitted values.
    joint_dir = repo_root / "tools" / "joint_estimator"
    chorale = repo_root / "tools" / "corpus" / "bwv227.7.xml"

    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp = Path(tmp_dir)
        check_no_notes(batch_analyze, joint_dir, tmp)
        check_chorale(batch_analyze, joint_dir, chorale, tmp)

    print("batch_analyze --joint-inference empty-analysis checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
