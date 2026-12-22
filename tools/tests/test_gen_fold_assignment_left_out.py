#!/usr/bin/env python3
"""
test_gen_fold_assignment_left_out.py — `gen_fold_assignment.enumerate_coverage` counts a stem
on the leave-out list (`dcml_parser.wir_left_out_stems()`, tools/wir_placement_exclusions.json,
OI-405) as LEFT OUT — its own named count, the stems listed — and not as a parse failure, and its
coverage stop compares the covered count plus the left-out count with `EXPECTED_COVERAGE` (fix plan
run 5, piece L; run 3's reviewer 2, B6; ruled 2026-12-22, 13:18).

The generator's committed output (tools/joint_estimator/fold_assignment.json) is not regenerated
and is not read here. Every input is made up or stubbed: a temporary corpus folder of one-region
`*.ours.json` files; `find_wir_file`, `wir_left_out_stems`, `load_wir_regions` and
`a8_rebaseline_measure.build_piece_grid` replaced by stand-ins, so no When in Rome file, score or
corpus is read.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_gen_fold_assignment_left_out -v
"""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))
sys.path.insert(0, str(_TOOLS_DIR / "joint_estimator"))

import gen_fold_assignment as GFA             # noqa: E402

COVERED = ("probe_a", "probe_b")
LEFT_OUT = "probe_left"
NO_WIR = "probe_nowir"
EMPTY_WIR = "probe_empty"      # a When in Rome file that yields no region, not on the list


def _write_ours(folder: Path, stem: str) -> None:
    region = {"measureNumber": 1, "beat": 1.0, "startTick": 0, "endTick": 1920,
              "rootPitchClass": 0, "quality": "Major", "key": "Cmaj"}
    (folder / f"{stem}.ours.json").write_text(json.dumps({"regions": [region]}), encoding="utf-8")


class EnumerateCoverageLeftOutTest(unittest.TestCase):
    def setUp(self):
        self._tmp = Path(tempfile.mkdtemp(prefix="gen_fold_left_out_"))
        self.addCleanup(shutil.rmtree, self._tmp, True)
        self.corpus = self._tmp / "default"
        self.corpus.mkdir()
        self.loaded = []

    def _patches(self, stems, expected):
        for stem in stems:
            _write_ours(self.corpus, stem)

        def find_wir(_base, stem):
            return None if stem == NO_WIR else f"/made-up/{stem}/analysis.txt"

        def load_wir(_base, stem, score_root=None):
            self.loaded.append(stem)
            # the real loader returns [] for a listed stem; so does this one
            return [] if stem in (LEFT_OUT, EMPTY_WIR) else ["a made-up region"]

        def grid(stem, ours_regions, wir_regions, m21_regions):
            return types.SimpleNamespace(scored_dur=1920)

        return [
            mock.patch.object(GFA, "DEFAULT_CORPUS_DIR", self.corpus),
            mock.patch.object(GFA, "EXPECTED_COVERAGE", expected),
            mock.patch.object(GFA.dcml, "find_wir_file", side_effect=find_wir),
            mock.patch.object(GFA.dcml, "wir_left_out_stems",
                              return_value={LEFT_OUT: "made-up reason (OI-405)"}),
            mock.patch.object(GFA.dcml, "load_wir_regions", side_effect=load_wir),
            mock.patch.object(GFA.a8, "build_piece_grid", side_effect=grid),
        ]

    def _enumerate(self, stems, expected):
        patches = self._patches(stems, expected)
        for p in patches:
            p.start()
            self.addCleanup(p.stop)
        return GFA.enumerate_coverage()

    def test_a_listed_stem_is_left_out_not_a_parse_failure(self):
        covered, _stem_wir, stem_dur, diag = self._enumerate(
            COVERED + (LEFT_OUT, NO_WIR), expected=3)
        self.assertEqual(covered, sorted(COVERED))
        self.assertEqual(diag["covered"], 2)
        self.assertEqual(diag["wir_left_out"], 1)
        self.assertEqual(diag["wir_left_out_stems"], [LEFT_OUT])
        self.assertEqual(diag["wir_parse_fail"], 0)
        self.assertEqual(diag["no_wir"], 1)
        self.assertEqual(diag["total_ours_files"], 4)
        self.assertNotIn(LEFT_OUT, stem_dur)
        # the listed stem is left out before loading, as a8_rebaseline_measure does
        self.assertNotIn(LEFT_OUT, self.loaded)

    def test_the_coverage_stop_adds_the_left_out_count(self):
        # covered 2 + left out 1 = 3: no stop at 3 (above); a stop at 2, naming both counts.
        with self.assertRaises(SystemExit) as cm:
            self._enumerate(COVERED + (LEFT_OUT,), expected=2)
        msg = str(cm.exception)
        self.assertIn("covered-stem count 2 + left-out count 1 != expected 2", msg)
        self.assertIn("'wir_left_out_stems': ['probe_left']", msg)

    def test_an_unlisted_empty_file_is_still_a_parse_failure(self):
        covered, _w, _d, diag = self._enumerate(COVERED + (EMPTY_WIR,), expected=2)
        self.assertEqual(covered, sorted(COVERED))
        self.assertEqual((diag["wir_parse_fail"], diag["wir_left_out"]), (1, 0))
        self.assertEqual(diag["wir_left_out_stems"], [])


if __name__ == "__main__":
    unittest.main()
