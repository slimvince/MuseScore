#!/usr/bin/env python3
"""Checks of batch_analyze's diagnostic flags changed by run 8's piece B (run 7's B2-2, re-made).

Same arguments as test_batch_analyze_regressions.py (--batch-analyze, --repo-root), and an
optional --work-dir (an existing folder for the generated score and the outputs; default: a
new temporary folder).

1. --validate-slices (audit F-7.4-1, H-7.4-3): the per-stem JSON publishes the count
   of violations (`violationCount`) and a `checks` list naming every invariant with its
   own count and the B-statement it answers where one is ruled (B8 for the covering and
   positive-width checks; none for the others), so that M-S22 (b)'s count and full list
   of violating moments are published, not only the first violation of each check. On a
   correct slicer every count is 0 and `ok` is true.
2. --dump-vl (audit H-7.4-15): the voice-leading dump applies the tool's staff exclusion
   (excludeStaves), as the tool's other analysis paths do. Under the committed staff rule
   (engravingbridge::staffIsEligible, read by the tool at tick 0 and by the note model at
   each note's onset) a staff is excluded by the tool while its notes are flagged eligible
   only where its instrument is a drumset at tick 0 and pitched later. The generated score
   has three parts: a pitched "Soprano" (staff 0), a part named "Chord Track" (staff 1,
   excluded by the tool and flagged ineligible by the note model, the committed rule's
   chord-track test), and a part that starts as a drumset and changes to a pitched
   instrument in measure 2 (staff 2, excluded by the tool). The dump must give a reduced
   line on staff 0 only.
3. --dump-manifest (audits H-7.18-9, H-7.7-17): the --dump-vl dump opens with a manifest stamping the
   dump flag, preset, analysisPath, binary and arguments, and the rest of the dump is unchanged; the
   flag is refused on the standard output, where it would be dropped unseen.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from pathlib import Path

# The checks runSliceValidation runs, in its order, and the B-statement each answers
# (FRAMEWORK.md §10.2; the adjudication of audit F-7.4-1: the covering and positive-width
# checks answer B8; determinism and the tie spot check are not B-statements; for the
# others no reading as a B-statement is ruled).
EXPECTED_CHECKS = [
    ("determinism", None),
    ("empty-domain", None),
    ("boundary-set-match", None),
    ("covering-empty", "B8"),
    ("covering-front", "B8"),
    ("covering-back", "B8"),
    ("covering-contiguous", "B8"),
    ("positive-width", "B8"),
    ("constant-sonority", None),
    ("tie-span", None),
]


def _part(staff_id: int, name: str, instrument: str) -> str:
    return f"""    <Part>
      <Staff id="{staff_id}">
        <StaffType group="pitched">
          <name>stdNormal</name>
          </StaffType>
        </Staff>
      <trackName>{name}</trackName>
      <Instrument>
{instrument}
        </Instrument>
      </Part>
"""


def _pitched_instrument(name: str, indent: str = "        ") -> str:
    return (f"{indent}<longName>{name}</longName>\n"
            f"{indent}<trackName>{name}</trackName>\n"
            f"{indent}<Channel>\n{indent}  <program value=\"0\"/>\n{indent}  </Channel>")


def _drum_instrument(indent: str = "        ") -> str:
    return (f"{indent}<longName>Drumset</longName>\n"
            f"{indent}<trackName>Drumset</trackName>\n"
            f"{indent}<useDrumset>1</useDrumset>\n"
            f"{indent}<Channel>\n{indent}  <program value=\"0\"/>\n{indent}  </Channel>")


def _chord(pitch: int, tpc: int) -> str:
    return f"""          <Chord>
            <durationType>quarter</durationType>
            <Note>
              <pitch>{pitch}</pitch>
              <tpc>{tpc}</tpc>
              </Note>
            </Chord>
"""


def _measure(body: str) -> str:
    return f"""      <Measure>
        <voice>
{body}          </voice>
        </Measure>
"""


_CLEF_TIME = """          <Clef>
            <concertClefType>G</concertClefType>
            <transposingClefType>G</transposingClefType>
            </Clef>
          <TimeSig>
            <sigN>4</sigN>
            <sigD>4</sigD>
            </TimeSig>
"""

_FULL_REST = """          <Rest>
            <durationType>measure</durationType>
            <duration>4/4</duration>
            </Rest>
"""

# C D E F / G A B C, and a lower line E D C B / C D E F.
_UPPER = [(72, 14), (74, 16), (76, 18), (77, 13)], [(79, 15), (81, 17), (83, 19), (84, 14)]
_LOWER = [(64, 18), (62, 16), (60, 14), (59, 19)], [(60, 14), (62, 16), (64, 18), (65, 13)]


def three_part_score() -> str:
    """A 3.01 .mscx: Soprano, "Chord Track", and a drumset changed to a pitched instrument in m. 2."""
    staff0 = (_measure(_CLEF_TIME + "".join(_chord(p, t) for p, t in _UPPER[0]))
              + _measure("".join(_chord(p, t) for p, t in _UPPER[1])))
    staff1 = (_measure(_CLEF_TIME + "".join(_chord(p, t) for p, t in _LOWER[0]))
              + _measure("".join(_chord(p, t) for p, t in _LOWER[1])))
    change = ("          <InstrumentChange>\n            <Instrument>\n"
              + _pitched_instrument("Piano", "              ")
              + "\n              </Instrument>\n            <text>To Piano</text>\n"
              "            </InstrumentChange>\n")
    staff2 = (_measure(_CLEF_TIME + _FULL_REST)
              + _measure(change + "".join(_chord(p, t) for p, t in _LOWER[0])))
    return ("""<?xml version="1.0" encoding="UTF-8"?>
<museScore version="3.01">
  <Score>
    <Division>480</Division>
"""
            + _part(1, "Soprano", _pitched_instrument("Soprano"))
            + _part(2, "Chord Track", _pitched_instrument("Chord Track"))
            + _part(3, "Drumset", _drum_instrument())
            + f'    <Staff id="1">\n{staff0}      </Staff>\n'
            + f'    <Staff id="2">\n{staff1}      </Staff>\n'
            + f'    <Staff id="3">\n{staff2}      </Staff>\n'
            + "    </Score>\n  </museScore>\n")


def run_flag(batch_analyze: Path, input_path: Path, output_path: Path, flag: str,
             ok_codes: tuple = (0,)) -> dict:
    completed = subprocess.run(
        [str(batch_analyze), str(input_path), str(output_path), flag],
        check=False,
        capture_output=True,
        text=True,
    )
    if completed.returncode not in ok_codes:
        raise AssertionError(
            f"batch_analyze {flag} failed for {input_path} (exit {completed.returncode})\n"
            f"stdout:\n{completed.stdout}\n"
            f"stderr:\n{completed.stderr}"
        )
    with output_path.open(encoding="utf-8") as handle:
        return json.load(handle)


def assert_validation_counts(data: dict, label: str) -> None:
    if "violationCount" not in data:
        raise AssertionError(f"{label}: --validate-slices publishes no violationCount")
    if "checks" not in data:
        raise AssertionError(f"{label}: --validate-slices publishes no checks list")
    got = [(c.get("invariant"), c.get("statement")) for c in data["checks"]]
    if got != EXPECTED_CHECKS:
        raise AssertionError(f"{label}: checks {got!r} != {EXPECTED_CHECKS!r}")
    listed = len(data.get("violations", []))
    counted = sum(int(c.get("violations", -1)) for c in data["checks"])
    if not (data["violationCount"] == listed == counted):
        raise AssertionError(
            f"{label}: violationCount {data['violationCount']}, listed {listed}, "
            f"sum of the checks' counts {counted} disagree")
    if data["violationCount"] != 0 or data.get("ok") is not True:
        raise AssertionError(
            f"{label}: a correct slicer gives no violation; got {data['violationCount']} "
            f"(ok={data.get('ok')!r}): {data.get('violations')!r}")


def assert_vl_applies_exclusion(data: dict) -> None:
    staves = sorted({line.get("staff") for line in data.get("reducedLines", [])})
    if staves != [0]:
        raise AssertionError(
            "--dump-vl: only the Soprano staff (0) may have a reduced line; the tool excludes "
            "staff 1 (part 'Chord Track') and staff 2 (a drumset at tick 0, pitched from "
            f"measure 2); staves {staves}")


def check_dump_manifest(batch_analyze: Path, score: Path, work: Path) -> None:
    plain = run_flag(batch_analyze, score, work / "manifest_plain.json", "--dump-vl")
    out = work / "manifest_stamped.json"
    out.unlink(missing_ok=True)
    args = [str(score), str(out), "--preset", "Baroque", "--dump-vl", "--dump-manifest"]
    done = subprocess.run([str(batch_analyze), *args], check=False, capture_output=True, text=True)
    if done.returncode != 0:
        raise AssertionError(f"--dump-vl --dump-manifest: exit {done.returncode}\nstderr:\n{done.stderr}")
    stamped = json.loads(out.read_text(encoding="utf-8"))
    if next(iter(stamped)) != "dumpManifest":
        raise AssertionError(f"the dump's first field is {next(iter(stamped))!r}, not dumpManifest")
    manifest = stamped.pop("dumpManifest")
    want = {"dumpFlag": "--dump-vl", "preset": "Baroque", "analysisPath": plain.get("analysisPath"),
            "arguments": args}
    got = {k: manifest.get(k) for k in want}
    if got != want:
        raise AssertionError(f"dumpManifest {got!r} != {want!r}")
    if manifest.get("batchAnalyze", {}).get("size") != batch_analyze.stat().st_size:
        raise AssertionError(f"dumpManifest.batchAnalyze {manifest.get('batchAnalyze')!r}")
    if stamped != plain:
        raise AssertionError("--dump-manifest must add only the dumpManifest object")

    refused = work / "manifest_refused.json"
    refused.unlink(missing_ok=True)
    done = subprocess.run([str(batch_analyze), str(score), str(refused), "--dump-manifest"],
                          check=False, capture_output=True, text=True)
    if done.returncode != 1 or "--dump-manifest" not in done.stderr or refused.exists():
        raise AssertionError(f"--dump-manifest on the standard output: exit {done.returncode}, expected 1 "
                             f"and no output\nstderr:\n{done.stderr}")


def run_checks(repo_root: Path, batch_analyze: Path, work: Path) -> int:
    musicxml_path = repo_root / "src" / "composing" / "tests" / "data" / "mono_smoke_test.musicxml"
    bach_path = repo_root / "tools" / "corpus" / "bwv227.7.xml"

    # 1. --validate-slices publishes the count and the per-check list.
    for label, path in (("mono_smoke_test.musicxml", musicxml_path), ("bwv227.7", bach_path)):
        out = work / f"{path.stem}.validate.json"
        assert_validation_counts(run_flag(batch_analyze, path, out, "--validate-slices"), label)

    # 2. --dump-vl applies the tool's staff exclusion.
    score = work / "three_part_drum_change.mscx"
    score.write_text(three_part_score(), encoding="utf-8")
    assert_vl_applies_exclusion(
        run_flag(batch_analyze, score, work / "three_part_drum_change.vl.json", "--dump-vl"))

    # 3. --dump-manifest stamps the --dump-vl dump.
    check_dump_manifest(batch_analyze, score, work)

    print("batch_analyze B2-2 checks passed")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch-analyze", required=True)
    parser.add_argument("--repo-root", required=True)
    parser.add_argument("--work-dir", help="an existing folder for the score and outputs "
                                           "(default: a new temporary folder)")
    args = parser.parse_args()

    batch_analyze = Path(args.batch_analyze).resolve()
    repo_root = Path(args.repo_root).resolve()

    if args.work_dir:
        work = Path(args.work_dir).resolve()
        work.mkdir(parents=True, exist_ok=True)
        return run_checks(repo_root, batch_analyze, work)
    with tempfile.TemporaryDirectory() as tmp:
        return run_checks(repo_root, batch_analyze, Path(tmp))


if __name__ == "__main__":
    raise SystemExit(main())
