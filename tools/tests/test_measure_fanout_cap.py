#!/usr/bin/env python3
"""
test_measure_fanout_cap.py — measure_fanout's truncation share and its stamp (fix plan run 6,
piece K4).

  1. The cap the tool reports against equals the number of results applyHarmonicFunction() keeps,
     read from src/composing/analysis/function/harmonicfunctionlayer.cpp (H-7.12-3): the copy is
     held equal by this check, not by history.
  2. The truncation share is the share of slices whose above-threshold fan-out exceeds that cap,
     reported as such (H-7.12-2), with the fixed-threshold shares beside it.
  3. The report's stamp names the instrument and the corpus by content (H-7.12-5): the binary's
     sha256 and the scores' sha256, the HEAD at run time named so; no `corpus_git_hash` copied from
     a manifest the tool does not read from.

Every input is made up in a temporary folder; batch_analyze is not run.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_measure_fanout_cap -v
"""

from __future__ import annotations

import re
import sys
import tempfile
import unittest
from pathlib import Path

_TOOLS_DIR = Path(__file__).resolve().parent.parent
_ROOT = _TOOLS_DIR.parent
sys.path.insert(0, str(_TOOLS_DIR))

import measure_fanout as mf   # noqa: E402

HFL_CPP = _ROOT / "src" / "composing" / "analysis" / "function" / "harmonicfunctionlayer.cpp"


class CapMatchesTheLayer(unittest.TestCase):

    def test_cap_equals_the_cpp_literal(self):
        caps = re.findall(r"results\.size\(\)\s*>=\s*(\d+)", HFL_CPP.read_text(encoding="utf-8"))
        self.assertEqual(len(caps), 1, f"expected one results-size cap in {HFL_CPP}, found {caps}")
        self.assertEqual(mf.HARMONIC_FUNCTION_RESULT_CAP, int(caps[0]))


class TruncationShare(unittest.TestCase):

    def test_share_over_the_cap(self):
        # (total, aboveThreshold, distinctRootsTotal, distinctRootsAbove)
        rows = [(5, 1, 1, 1), (5, 3, 2, 2), (6, 4, 2, 2), (9, 6, 3, 3)]
        ti = mf._summarize(rows)["truncation_impact_above_threshold"]
        self.assertEqual(ti["cap"], 3)
        self.assertEqual(ti["frac_gt_cap"], 0.5)      # 4 and 6 exceed the cap of 3
        self.assertEqual(ti["count_gt_cap"], 2)
        self.assertEqual(ti["frac_gt_2"], 0.75)       # the fixed-threshold share stays beside it


class ReportStamp(unittest.TestCase):

    def test_stamp_names_binary_and_scores_by_content(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            exe = tmp / "batch_analyze.exe"
            exe.write_bytes(b"binary")
            xmls = [tmp / "a.xml", tmp / "b.xml"]
            for p in xmls:
                p.write_bytes(p.name.encode())
            st = mf.report_stamp(exe, xmls)
        self.assertNotIn("corpus_git_hash", st)
        self.assertNotIn("git_hash", st)
        for key in ("head_at_run", "tree_clean_at_run", "batch_analyze_path"):
            self.assertIn(key, st)
        self.assertRegex(st["batch_analyze_sha256"], r"^[0-9a-f]{64}$")
        self.assertRegex(st["scores_sha256"], r"^[0-9a-f]{64}$")


if __name__ == "__main__":
    unittest.main()
