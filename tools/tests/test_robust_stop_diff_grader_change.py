#!/usr/bin/env python3
"""The declared grader-change mode of tools/robust_stop_diff.py (run 2 of the fix plan, G2).

The protocol is the bullet "A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS, NOT BY THE DURATION
RULE" of block (A) of docs/rules/gate_and_preset_policy.md (user-ratified 2026-12-22, 00:22).

The tool runs as a subprocess, as the gate runs it, on made-up reference and candidate folders
built in a temporary directory: the smallest set of files the tool reads (the reference's
manifest.json and summary.json, the candidate's summary.json, and each side's three
*_variant_b_root_fail_runs.txt). No ignored data is read.

What is pinned:
  * without the flag, identical folders give today's output, byte for byte, and exit 0;
  * without the flag, a class-(b) duration rise FAILs (exit 1);
  * with the flag, the same rise is reported and not failed (exit 0), the first line names the
    protocol, and the scored-duration difference and the run-level set-diff are printed;
  * with the flag, a WiR coverage shrink and an inconsistent reference still FAIL.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

_TOOL = Path(__file__).resolve().parent.parent / "robust_stop_diff.py"
_PRESETS = ["baroque", "jazz", "default"]

# Two made-up root-failing runs in the a8 enumeration's format (title line, count line, runs).
_RUN_A = "bwv1.6@0  [0,480) dur=   480  our=CMaj(0) -> dcml_root=7  cls=b"
_RUN_B = "bwv1.6@960  [960,1920) dur=   960  our=DMin(2) -> dcml_root=5  cls=a"
_RUN_C = "bwv1.6@2400  [2400,2880) dur=   480  our=EMin(4) -> dcml_root=0  cls=b"


def _write_runs(folder: Path, preset: str, lines):
    text = (f"=== {preset}: VARIANT B — root-failing RUNS (re-slice-stable identity) ===\n"
            f"(count = {len(lines)}; identity = stem@runStartTick)\n"
            + "".join(ln + "\n" for ln in lines))
    (folder / f"{preset}_variant_b_root_fail_runs.txt").write_text(text, encoding="utf-8")


def _agg(scored, unscored, cls_b, cls_a):
    return {"scored_dur": scored, "unscored_dur": unscored, "b_cls_b_dur": cls_b,
            "b_cls_a_dur": cls_a, "b_key_agree": scored // 2, "b_key_agree_local": scored // 2,
            "b_key_fail": 0}


def _coverage(covered):
    return {"wir_covered": covered, "wir_parse_fail": 0, "wir_parse_fail_stems": [],
            "wir_source_sha256": "0" * 64}


def _write_reference(folder: Path, scored=9600, unscored=480, cls_b=480, cls_a=960,
                     covered=2, summary_cls_b=None):
    folder.mkdir(parents=True, exist_ok=True)
    presets = {}
    summary = {}
    for p in _PRESETS:
        presets[p] = {"scored_dur": scored, "unscored_dur": unscored,
                      "class_b_root_disagree_dur": cls_b, "class_a_root_disagree_dur": cls_a,
                      "key_agree_pct": 50.0, "key_agree_pct_local": 50.0,
                      "key_parse_fail_pct": 0.0, "coverage": _coverage(covered)}
        summary[p] = {"agg": _agg(scored, unscored,
                                  cls_b if summary_cls_b is None else summary_cls_b, cls_a),
                      "coverage": _coverage(covered)}
        _write_runs(folder, p, [_RUN_A, _RUN_B])
    (folder / "manifest.json").write_text(json.dumps({"presets": presets}), encoding="utf-8")
    (folder / "summary.json").write_text(json.dumps(summary), encoding="utf-8")


def _write_candidate(folder: Path, scored=9600, unscored=480, cls_b=480, cls_a=960, covered=2,
                     runs=(_RUN_A, _RUN_B)):
    folder.mkdir(parents=True, exist_ok=True)
    summary = {}
    for p in _PRESETS:
        summary[p] = {"agg": _agg(scored, unscored, cls_b, cls_a), "coverage": _coverage(covered)}
        _write_runs(folder, p, list(runs))
    (folder / "summary.json").write_text(json.dumps(summary), encoding="utf-8")


def _run(ref: Path, cand: Path, *extra):
    r = subprocess.run([sys.executable, str(_TOOL), "--reference", str(ref),
                        "--candidate", str(cand), *extra],
                       capture_output=True)
    return r.returncode, r.stdout.decode("utf-8")


# Today's output (the tool at 9ef945513f, before the flag existed) for identical folders, without
# the flag: the pin that the flag's absence changes nothing.
_PRESET_BLOCK_TODAY = (
    "=== {p} ===\n"
    "  runs: reference=2 candidate=2  (+0 / -0)\n"
    "  WiR COVERAGE: reference=2 candidate=2  -> OK\n"
    "  (a) HARD STOP class-(b) root-disagree dur: ref=480 cand=480 delta=+0  -> PASS\n"
    "  (c) TRACKED  class-(a) root-disagree dur: ref=960 cand=960 delta=+0\n"
    "  (—) KEY-AGREE home:  ref=50.0000% cand=50.0000%    local: ref=50.0000% cand=50.0000%\n"
    "  (—) KEY-ABSTAIN (OI-33; excluded from the key-agree denominator): "
    "ref=0.0000% cand=0.0000%\n"
    "  (b) DIAGNOSTIC ADDED (candidate not in reference): 0 runs (class-b 0 / class-a 0)\n"
    "  (b) DIAGNOSTIC REMOVED (reference not in candidate): 0 runs (class-b 0 / class-a 0)\n")
_IDENTICAL_TODAY = (
    "".join(_PRESET_BLOCK_TODAY.format(p=p) for p in _PRESETS)
    + "\nOVERALL: PASS (hard stop = class-(b) duration non-increase + WiR coverage non-shrink, "
      "all presets)\n")

_PROTOCOL = "A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS, NOT BY THE DURATION RULE"


class GraderChangeModeTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.ref = self.root / "reference"
        self.cand = self.root / "candidate"

    def tearDown(self):
        self._tmp.cleanup()

    def _norm(self, text):
        return text.replace("\r\n", "\n")

    def test_identical_folders_without_flag_unchanged(self):
        _write_reference(self.ref)
        _write_candidate(self.cand)
        rc, out = _run(self.ref, self.cand)
        self.assertEqual(rc, 0)
        self.assertEqual(self._norm(out), _IDENTICAL_TODAY)

    def test_identical_folders_with_flag_pass(self):
        _write_reference(self.ref)
        _write_candidate(self.cand)
        rc, out = _run(self.ref, self.cand, "--grader-change")
        self.assertEqual(rc, 0)
        first = self._norm(out).split("\n", 1)[0]
        self.assertIn("duration rule", first)
        self.assertIn("NOT applied", first)
        self.assertIn(_PROTOCOL, first)

    def test_duration_rise_fails_without_flag(self):
        _write_reference(self.ref)
        # the grader moved labels: more time scored, one more class-(b) failing run
        _write_candidate(self.cand, scored=10560, unscored=0, cls_b=960,
                         runs=(_RUN_A, _RUN_B, _RUN_C))
        rc, out = _run(self.ref, self.cand)
        self.assertEqual(rc, 1)
        out = self._norm(out)
        self.assertIn("(a) HARD STOP class-(b) root-disagree dur: ref=480 cand=960 "
                      "delta=+480  -> FAIL", out)
        self.assertIn("\nOVERALL: FAIL (hard stop", out)
        self.assertNotIn("GRADER-CHANGE", out)
        self.assertNotIn("SCORED DURATION", out)

    def test_duration_rise_reported_not_failed_with_flag(self):
        _write_reference(self.ref)
        _write_candidate(self.cand, scored=10560, unscored=0, cls_b=960,
                         runs=(_RUN_A, _RUN_B, _RUN_C))
        rc, out = _run(self.ref, self.cand, "--grader-change")
        self.assertEqual(rc, 0)
        out = self._norm(out)
        lines = out.split("\n")
        self.assertIn(_PROTOCOL, lines[0])
        self.assertNotIn("HARD STOP", out)
        for p in _PRESETS:
            block = out.split(f"=== {p} ===\n", 1)[1].split("\n=== ", 1)[0]
            self.assertIn("  runs: reference=2 candidate=3  (+1 / -0)", block)
            self.assertIn("  (—) SCORED DURATION: ref=9600 cand=10560 delta=+960"
                          "    unscored: ref=480 cand=0 delta=-480", block)
            self.assertIn("  (a) REPORTED class-(b) root-disagree dur: ref=480 cand=960 "
                          "delta=+480  -> NOT JUDGED (grader change)", block)
            self.assertIn("  (b) DIAGNOSTIC ADDED (candidate not in reference): 1 runs "
                          "(class-b 1 / class-a 0)", block)
            self.assertIn("        bwv1.6@2400  our_root=4 -> dcml_root=0  dur=480 cls=b", block)
        self.assertIn("\nOVERALL: PASS (grader-change mode", out)

    def test_coverage_shrink_still_fails_with_flag(self):
        _write_reference(self.ref)
        _write_candidate(self.cand, covered=1)
        rc, out = _run(self.ref, self.cand, "--grader-change")
        self.assertEqual(rc, 1)
        out = self._norm(out)
        self.assertIn("WiR COVERAGE: reference=2 candidate=1  -> COVERAGE SHRUNK", out)
        self.assertIn("\nOVERALL: FAIL (grader-change mode", out)

    def test_inconsistent_reference_still_fails_with_flag(self):
        _write_reference(self.ref, summary_cls_b=999)
        _write_candidate(self.cand)
        rc, out = _run(self.ref, self.cand, "--grader-change")
        self.assertEqual(rc, 1)
        out = self._norm(out)
        self.assertIn("!! REFERENCE INCONSISTENT", out)
        self.assertIn("\nOVERALL: FAIL (grader-change mode", out)


if __name__ == "__main__":
    unittest.main()
