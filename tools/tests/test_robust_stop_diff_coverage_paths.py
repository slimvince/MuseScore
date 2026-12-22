#!/usr/bin/env python3
"""The WiR coverage reconcile's false-negative paths in tools/robust_stop_diff.py (fix plan run 6,
piece K8; pass-2 hit H-7.14-4, DT-10).

The reconcile compares the covered-piece COUNT only, and is skipped when either side records no
count. So (i) a candidate that loses some covered pieces and gains as many others passed with
nothing said, and (ii) a missing count was printed "OK". Now (i) is named (informational) when both
sides record the per-stem score map, whose keys are the covered stems, and (ii) prints NOT
RECONCILED. The verdict and the exit code do not change on either path.

The diff runs as a subprocess, as the gate runs it, on made-up folders in a temporary directory.
No ignored data is read.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_robust_stop_diff_coverage_paths -v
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
_RUN = "bwv1.6@0  [0,480) dur=   480  our=CMaj(0) -> dcml_root=7  cls=b"


def _write_side(folder: Path, covered, stem_map, reference: bool):
    folder.mkdir(parents=True, exist_ok=True)
    cov = {"wir_parse_fail": 0, "wir_parse_fail_stems": [], "wir_source_sha256": "0" * 64}
    if covered is not None:
        cov["wir_covered"] = covered
    if stem_map is not None:
        cov["wir_score_sha256_by_stem"] = stem_map
    agg = {"scored_dur": 9600, "unscored_dur": 0, "b_cls_b_dur": 480, "b_cls_a_dur": 0,
           "b_key_agree": 4800, "b_key_agree_local": 4800, "b_key_fail": 0}
    summary = {p: {"agg": agg, "coverage": cov} for p in _PRESETS}
    for p in _PRESETS:
        (folder / f"{p}_variant_b_root_fail_runs.txt").write_text(
            f"=== {p} ===\n(count = 1; identity = stem@runStartTick)\n{_RUN}\n", encoding="utf-8")
    (folder / "summary.json").write_text(json.dumps(summary), encoding="utf-8")
    if reference:
        presets = {p: {"scored_dur": 9600, "unscored_dur": 0, "class_b_root_disagree_dur": 480,
                       "class_a_root_disagree_dur": 0, "key_agree_pct": 50.0,
                       "key_agree_pct_local": 50.0, "key_parse_fail_pct": 0.0,
                       "coverage": {k: v for k, v in cov.items()
                                    if k != "wir_score_sha256_by_stem"}} for p in _PRESETS}
        (folder / "manifest.json").write_text(json.dumps({"presets": presets}), encoding="utf-8")


class CoverageFalseNegativePaths(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def _run(self, ref_cov, ref_map, cand_cov, cand_map):
        _write_side(self.root / "ref", ref_cov, ref_map, True)
        _write_side(self.root / "cand", cand_cov, cand_map, False)
        r = subprocess.run([sys.executable, str(_TOOL), "--reference", str(self.root / "ref"),
                            "--candidate", str(self.root / "cand")], capture_output=True)
        return r.returncode, r.stdout.decode("utf-8").replace("\r\n", "\n")

    def test_an_equal_count_swap_is_named_and_does_not_fail(self):
        rc, out = self._run(2, {"bwv1.6": "a" * 64, "bwv2.6": "b" * 64},
                            2, {"bwv1.6": "a" * 64, "bwv3.6": "c" * 64})
        self.assertEqual(rc, 0, out)
        for p in _PRESETS:
            block = out.split(f"=== {p} ===\n", 1)[1].split("\n=== ", 1)[0]
            self.assertIn("  WiR COVERAGE: reference=2 candidate=2  -> OK\n", block)
            self.assertIn("  !! WiR COVERAGE: 1 stem(s) covered by the reference are not covered "
                          "by the candidate", block)
            self.assertIn(": bwv2.6\n", block)
            self.assertIn("  !! WiR COVERAGE: 1 stem(s) covered by the candidate are not covered "
                          "by the reference (informational): bwv3.6\n", block)
        self.assertIn("\nOVERALL: PASS", out)

    def test_equal_stem_sets_say_nothing_more(self):
        rc, out = self._run(2, {"bwv1.6": "a" * 64, "bwv2.6": "b" * 64},
                            2, {"bwv1.6": "a" * 64, "bwv2.6": "b" * 64})
        self.assertEqual(rc, 0, out)
        self.assertNotIn("!! WiR COVERAGE", out)
        self.assertEqual(out.count("  WiR COVERAGE: reference=2 candidate=2  -> OK\n"), 3)

    def test_a_missing_count_is_not_called_ok(self):
        rc, out = self._run(None, None, 2, None)
        self.assertEqual(rc, 0, out)
        self.assertEqual(out.count("  WiR COVERAGE: reference=None candidate=2  -> NOT RECONCILED"),
                         3)
        self.assertNotIn("-> OK", out)
        self.assertIn("\nOVERALL: PASS", out)

    def test_a_count_shrink_still_fails(self):
        rc, out = self._run(2, None, 1, None)
        self.assertEqual(rc, 1, out)
        self.assertIn("WiR COVERAGE: reference=2 candidate=1  -> COVERAGE SHRUNK", out)


if __name__ == "__main__":
    unittest.main()
