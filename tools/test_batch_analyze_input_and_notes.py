#!/usr/bin/env python3
"""What batch_analyze's default output (the joint analysis) reads and reports, and the chord kinds' names.

Run as the other batch_analyze scripts are run:

    python tools/test_batch_analyze_input_and_notes.py --batch-analyze <exe> --repo-root .

Exit 0 on pass; every failed check is printed, then the exit code is 1. A known failure (KNOWN_FAILURES) is run too:
it is printed as XFAIL while it fails as recorded, and counts as failed when it fails otherwise or passes. The script
writes only into a temporary folder.

The checks stood in scripts that tested the old analysis (fix plan run 14, piece M); each keeps its expectation:

1. A part named "Harpsichord" is analyzed, although its name contains "chord" (test_batch_analyze_B1.py).
2. A part named "Chord Track" is not (test_batch_analyze_B1.py). A known failure: the default output reads it.
3. BWV 227.7, bar 9: the notes reported there include E, which the alto enters on beat 2
   (test_batch_analyze_regressions.py before run 12).
4. The program and the grader name the chord kinds alike: jointOursQuality's map in
   src/composing/analysis/joint/jointrender.cpp equals _QUAL_STR in tools/joint_estimator/probe_run.py, key for key.
   Neither is made from the other (test_batch_analyze_B3.py).
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import subprocess
import tempfile
from pathlib import Path

RENDER_CPP = Path("src/composing/analysis/joint/jointrender.cpp")
PROBE_RUN = Path("tools/joint_estimator/probe_run.py")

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
F_SHARP_MAJOR = [("F", 1, 4), ("A", 1, 4), ("C", 1, 5)]


def whole_chord(tones) -> str:
    out = []
    for i, (step, alter, octave) in enumerate(tones):
        chord = "<chord/>" if i else ""
        alter_xml = f"<alter>{alter}</alter>" if alter else ""
        out.append(f"      <note>{chord}<pitch><step>{step}</step>{alter_xml}<octave>{octave}</octave></pitch>"
                   "<duration>4</duration><type>whole</type></note>\n")
    return "".join(out)


def score_xml(parts) -> str:
    """parts: [(part name, [tones of each measure, ...]), ...]"""
    text = HEAD + "  <part-list>\n"
    for i, (name, _) in enumerate(parts, 1):
        text += f'    <score-part id="P{i}"><part-name>{name}</part-name></score-part>\n'
    text += "  </part-list>\n"
    for i, (_, measures) in enumerate(parts, 1):
        text += f'  <part id="P{i}">\n'
        for number, tones in enumerate(measures, 1):
            text += f'    <measure number="{number}">\n' + (ATTRIBUTES if number == 1 else "") + whole_chord(tones)
            text += "    </measure>\n"
        text += "  </part>\n"
    return text + "</score-partwise>\n"


def regions_of(exe: Path, score: Path, tmp: Path) -> list:
    output = tmp / (score.stem + ".json")
    done = subprocess.run([str(exe), str(score), str(output), "--preset", "Standard"],
                          check=False, capture_output=True, text=True)
    if done.returncode != 0:
        raise AssertionError(f"batch_analyze failed for {score.name}\nstdout:\n{done.stdout}\nstderr:\n{done.stderr}")
    data = json.loads(output.read_text(encoding="utf-8"))
    if data.get("analysisPath") != "joint":
        raise AssertionError(f"{score.name}: the analysisPath is {data.get('analysisPath')!r}, not 'joint'")
    return data["regions"]


def check_harpsichord_is_analyzed(exe: Path, repo: Path, tmp: Path) -> None:
    score = tmp / "harpsichord.musicxml"
    score.write_text(score_xml([("Harpsichord", [C_MAJOR, F_MAJOR])]), encoding="utf-8")
    roots = [r.get("rootPitchClass") for r in regions_of(exe, score, tmp)]
    if roots != [0, 5]:
        raise AssertionError(f"a part named 'Harpsichord' must be read (C, then F major: roots [0, 5]); got roots {roots}")


def check_chord_track_is_left_out(exe: Path, repo: Path, tmp: Path) -> None:
    score = tmp / "chordtrack.musicxml"
    score.write_text(score_xml([("Piano", [C_MAJOR, F_MAJOR]), ("Chord Track", [F_SHARP_MAJOR, F_SHARP_MAJOR])]),
                     encoding="utf-8")
    regions = regions_of(exe, score, tmp)
    roots = [r.get("rootPitchClass") for r in regions]
    pc_sets = [r.get("pitchClassSet") for r in regions]
    # C major = pitch classes {0, 4, 7} = 145; F major = {0, 5, 9} = 545. F# (6), A# (10) and C# (1) are absent.
    if roots != [0, 5] or pc_sets != [145, 545]:
        raise AssertionError("the 'Chord Track' part must be left out (roots [0, 5], pitch-class sets [145, 545]); "
                             f"got roots {roots}, sets {pc_sets}")


def check_bwv227_bar_9_has_its_e(exe: Path, repo: Path, tmp: Path) -> None:
    # 4/4 at 480 ticks a quarter note. The regions are found by time, not by measure number: a region that began in
    # bar 8 bears that number and may cover most of bar 9.
    start, end = 8 * 4 * 480, 9 * 4 * 480
    regions = [r for r in regions_of(exe, repo / "tools" / "corpus" / "bwv227.7.xml", tmp)
               if r["startTick"] < end and r["endTick"] > start]
    if not regions:
        raise AssertionError("no region overlaps bar 9")
    # The default output reports the notes struck in a region (held notes not among them) as a bit set of pitch classes.
    pcs = {pc for r in regions for pc in range(12) if r["pitchClassSet"] >> pc & 1}
    if 4 not in pcs:
        raise AssertionError(f"bar 9 (ticks {start} to {end}) reports no E; pitch classes {sorted(pcs)}")


def check_chord_kinds_are_named_alike(exe: Path, repo: Path, tmp: Path) -> None:
    grader = None
    for node in ast.parse((repo / PROBE_RUN).read_text(encoding="utf-8")).body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "_QUAL_STR" for t in node.targets):
            grader = ast.literal_eval(node.value)
    if not isinstance(grader, dict) or not grader:
        raise AssertionError(f"{PROBE_RUN}: no top-level _QUAL_STR dictionary")

    text = (repo / RENDER_CPP).read_text(encoding="utf-8")
    fn = re.search(r"std::string jointOursQuality\([^)]*\)\s*\{(.*?)\n\}", text, re.S)
    table = re.search(r"kMap\s*=\s*\{(.*?)\};", fn.group(1), re.S) if fn else None
    if not table:
        raise AssertionError(f"{RENDER_CPP}: jointOursQuality's kMap not found")
    pairs = re.findall(r'\{\s*"([^"]*)"\s*,\s*"([^"]*)"\s*\}', table.group(1))
    program = dict(pairs)
    problems = [] if len(program) == len(pairs) else ["kMap names a key twice"]
    for key in sorted(set(grader) | set(program)):
        if program.get(key) != grader.get(key):
            problems.append(f"{key!r}: the program has {program.get(key)!r}, the grader {grader.get(key)!r}")
    fallback = re.search(r'std::string\("([^"]*)"\)', fn.group(1))
    if not fallback or fallback.group(1) != "Unknown":
        problems.append("the program's name for any other kind is not 'Unknown'")
    if problems:
        raise AssertionError("; ".join(problems))


CHECKS = [check_harpsichord_is_analyzed, check_chord_track_is_left_out, check_bwv227_bar_9_has_its_e,
          check_chord_kinds_are_named_alike]

# Check -> what its failure says today. When one passes, take it out of this list.
# The chord track: batch_analyze gives the joint analysis no staves to leave out (the program itself does), so the
# F# major notes are read beside the piano's, and no reading of the two chords is found.
KNOWN_FAILURES = {check_chord_track_is_left_out: "EMPTY ANALYSIS for chordtrack"}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch-analyze", required=True)
    parser.add_argument("--repo-root", required=True)
    args = parser.parse_args()
    exe, repo = Path(args.batch_analyze).resolve(), Path(args.repo_root).resolve()

    failed = known = 0
    with tempfile.TemporaryDirectory() as tmp:
        for check in CHECKS:
            try:
                check(exe, repo, Path(tmp))
            except AssertionError as exc:
                if check in KNOWN_FAILURES and KNOWN_FAILURES[check] in str(exc):
                    known += 1
                    print(f"XFAIL {check.__name__}: {KNOWN_FAILURES[check]}")
                else:
                    failed += 1
                    print(f"FAIL {check.__name__}: {exc}")
                continue
            if check in KNOWN_FAILURES:
                failed += 1
                print(f"FAIL {check.__name__}: passes now; take it out of KNOWN_FAILURES")
            else:
                print(f"PASS {check.__name__}")
    if failed:
        print(f"batch_analyze input and notes: {failed} of {len(CHECKS)} checks failed")
        return 1
    print(f"batch_analyze input and notes checks passed ({len(CHECKS) - known}; known failures: {known})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
