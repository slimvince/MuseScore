#!/usr/bin/env python3
"""Behavior checks for batch_analyze's fix plan run 7 piece B1 (tools/batch_analyze.cpp).

Each check builds a small MusicXML score in a temporary folder, runs batch_analyze on it
and reads the JSON it writes. Nothing is written outside the temporary folder. Every run passes
--legacy-analysis: the checks are of the old analysis's output and dumps.

1. Staff eligibility (F-7.2-12, F-7.3-1): the tool reads the analysis' own predicate
   (engravingbridge::staffIsEligible), so a part whose name merely contains "chord"
   ("Harpsichord") is analyzed, and a "Chord Track" part is still left out.
2. --diagnose-measures and a repeated measure number (H-7.3-36): every measure bearing
   the number gets its own block, in score order, with "occurrence" / "occurrences"; a
   number one measure bears gives one block without those fields, as before.
3. --dump-key-candidates and a tick no region contains (H-7.3-17): the tick gets a stub
   entry ("tick", "error") instead of being left out silently.

Usage (the same arguments as test_batch_analyze_regressions.py):
    python tools/test_batch_analyze_B1.py --batch-analyze <batch_analyze.exe> --repo-root <repo>
"""

from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from pathlib import Path

HEAD = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 3.1 Partwise//EN"
  "http://www.musicxml.org/dtds/partwise.dtd">
<score-partwise version="3.1">
"""
ATTRIBUTES = """      <attributes>
        <divisions>1</divisions>
        <key><fifths>0</fifths></key>
        <time><beats>4</beats><beat-type>4</beat-type></time>
        <clef><sign>G</sign><line>2</line></clef>
      </attributes>
"""

# Whole-note triads: (step, alter, octave) per tone.
C_MAJOR = [("C", 0, 4), ("E", 0, 4), ("G", 0, 4)]
F_MAJOR = [("F", 0, 4), ("A", 0, 4), ("C", 0, 5)]
G_MAJOR = [("G", 0, 4), ("B", 0, 4), ("D", 0, 5)]
F_SHARP_MAJOR = [("F", 1, 4), ("A", 1, 4), ("C", 1, 5)]


def whole_chord(tones) -> str:
    out = []
    for i, (step, alter, octave) in enumerate(tones):
        chord = "<chord/>" if i else ""
        alter_xml = f"<alter>{alter}</alter>" if alter else ""
        out.append(f"      <note>{chord}<pitch><step>{step}</step>{alter_xml}"
                   f"<octave>{octave}</octave></pitch><duration>4</duration>"
                   f"<type>whole</type></note>\n")
    return "".join(out)


def score_xml(parts) -> str:
    """parts: [(part id, part name, [(measure number attribute, tones), ...]), ...]"""
    text = HEAD + "  <part-list>\n"
    for pid, name, _ in parts:
        text += f'    <score-part id="{pid}"><part-name>{name}</part-name></score-part>\n'
    text += "  </part-list>\n"
    for pid, _, measures in parts:
        text += f'  <part id="{pid}">\n'
        for i, (number, tones) in enumerate(measures):
            text += f'    <measure number="{number}">\n'
            if i == 0:
                text += ATTRIBUTES
            text += whole_chord(tones)
            text += "    </measure>\n"
        text += "  </part>\n"
    return text + "</score-partwise>\n"


def run_batch_analyze(batch_analyze: Path, score: Path, output: Path, *flags: str) -> dict:
    completed = subprocess.run(
        [str(batch_analyze), str(score), str(output), "--preset", "Standard",
         "--legacy-analysis", *flags],
        check=False, capture_output=True, text=True,
    )
    if completed.returncode != 0:
        raise AssertionError(
            f"batch_analyze failed for {score.name} {' '.join(flags)}\n"
            f"stdout:\n{completed.stdout}\nstderr:\n{completed.stderr}"
        )
    with output.open(encoding="utf-8") as handle:
        return json.load(handle)


def check_harpsichord_is_analyzed(batch_analyze: Path, tmp: Path) -> None:
    """F-7.2-12: "Harpsichord" contains "chord" but is not a chord-track staff."""
    score = tmp / "harpsichord.musicxml"
    score.write_text(score_xml([("P1", "Harpsichord", [("1", C_MAJOR), ("2", F_MAJOR)])]),
                     encoding="utf-8")
    data = run_batch_analyze(batch_analyze, score, tmp / "harpsichord.json")
    roots = [r.get("rootPitchClass") for r in data.get("regions", [])]
    if roots != [0, 5]:
        raise AssertionError(
            "a part named 'Harpsichord' must be analyzed (C then F major, roots [0, 5]); "
            f"got roots {roots}"
        )


def check_chord_track_is_excluded(batch_analyze: Path, tmp: Path) -> None:
    """F-7.2-12: a "Chord Track" part stays out of the analysis input."""
    score = tmp / "chordtrack.musicxml"
    score.write_text(score_xml([
        ("P1", "Piano", [("1", C_MAJOR), ("2", F_MAJOR)]),
        ("P2", "Chord Track", [("1", F_SHARP_MAJOR), ("2", F_SHARP_MAJOR)]),
    ]), encoding="utf-8")
    data = run_batch_analyze(batch_analyze, score, tmp / "chordtrack.json")
    regions = data.get("regions", [])
    roots = [r.get("rootPitchClass") for r in regions]
    pc_sets = [r.get("pitchClassSet") for r in regions]
    # C major = pcs {0,4,7} = 145; F major = {0,5,9} = 545. F# (6), A# (10), C# (1) absent.
    if roots != [0, 5] or pc_sets != [145, 545]:
        raise AssertionError(
            "the 'Chord Track' part must be left out (roots [0, 5], pitch-class sets "
            f"[145, 545]); got roots {roots}, sets {pc_sets}"
        )


def write_repeated_number_score(tmp: Path) -> Path:
    """Measures numbered 1, 2, 1 (MusicXML number attributes): C, G, F major. The importer
    gives the third measure a numbering offset, so the tool numbers it 1 again."""
    score = tmp / "repeated_number.musicxml"
    score.write_text(score_xml([
        ("P1", "Piano", [("1", C_MAJOR), ("2", G_MAJOR), ("1", F_MAJOR)]),
    ]), encoding="utf-8")
    return score


def check_repeated_measure_number(batch_analyze: Path, tmp: Path) -> None:
    """H-7.3-36: measure number 1 names two measures; both are diagnosed."""
    score = write_repeated_number_score(tmp)
    data = run_batch_analyze(batch_analyze, score, tmp / "repeated_diag.json",
                             "--diagnose-measures", "1")
    blocks = data.get("diagnose_measures", [])
    got = [(b.get("measure"), b.get("occurrence"), b.get("occurrences"), b.get("output_symbol"))
           for b in blocks]
    want = [(1, 1, 2, "C"), (1, 2, 2, "F")]
    if got != want:
        raise AssertionError(
            "--diagnose-measures 1 on measures numbered 1, 2, 1 must give one block per "
            f"measure (measure, occurrence, occurrences, symbol) {want}; got {got}"
        )


def check_single_measure_number(batch_analyze: Path, tmp: Path) -> None:
    """H-7.3-36: a number only one measure bears gives one block, with no occurrence fields."""
    score = write_repeated_number_score(tmp)
    data = run_batch_analyze(batch_analyze, score, tmp / "single_diag.json",
                             "--diagnose-measures", "2")
    blocks = data.get("diagnose_measures", [])
    if len(blocks) != 1 or blocks[0].get("output_symbol") != "G" \
            or "occurrence" in blocks[0] or "occurrences" in blocks[0]:
        raise AssertionError(
            "--diagnose-measures 2 must give one block (G) without occurrence fields; "
            f"got {[(b.get('measure'), b.get('output_symbol'), b.get('occurrence')) for b in blocks]}"
        )


def check_key_candidates_missing_tick(batch_analyze: Path, tmp: Path) -> None:
    """H-7.3-17: a requested tick beyond the score gets a stub, after the matched entries."""
    score = write_repeated_number_score(tmp)
    data = run_batch_analyze(batch_analyze, score, tmp / "keycand.json",
                             "--dump-key-candidates", "0,99999")
    entries = data.get("key_candidate_dump", [])
    if len(entries) != 2 or entries[0].get("startTick") != 0 \
            or entries[1] != {"tick": 99999, "error": "no region contains this tick"}:
        raise AssertionError(
            "--dump-key-candidates 0,99999 must give the region at tick 0 and a stub "
            "{'tick': 99999, 'error': 'no region contains this tick'}; got "
            f"{[e.get('startTick', e) for e in entries]}"
        )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch-analyze", required=True)
    parser.add_argument("--repo-root", required=True)
    args = parser.parse_args()
    batch_analyze = Path(args.batch_analyze)

    checks = [
        check_harpsichord_is_analyzed,
        check_chord_track_is_excluded,
        check_repeated_measure_number,
        check_single_measure_number,
        check_key_candidates_missing_tick,
    ]
    failures = []
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp = Path(tmp_dir)
        for check in checks:
            try:
                check(batch_analyze, tmp)
                print(f"PASS {check.__name__}")
            except AssertionError as exc:
                failures.append(check.__name__)
                print(f"FAIL {check.__name__}: {exc}")
    if failures:
        print(f"batch_analyze B1 checks: {len(failures)} of {len(checks)} failed")
        return 1
    print(f"batch_analyze B1 checks passed ({len(checks)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
