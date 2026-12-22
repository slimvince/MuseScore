#!/usr/bin/env python3
"""The one share-of-scored derivation of the gate's tools, and a missing abstain figure
(fix plan run 6, piece K8; pass-2 hits H-7.14-2 and H-7.14-5).

H-7.14-2: the key-agreement and key-abstain shares were computed in tools/robust_stop_diff.py and
again by tools/robust_stop_restamp.py's `pct`. Both now call `robust_stop_diff.pct_of_scored`.
H-7.14-5: a candidate summary without `b_key_fail` (or `scored_dur`) was reported as 0.0 % abstain
with no message; it now reads n/a, and the abstain-rise flag is not evaluated on it.

The diff runs as a subprocess, as the gate runs it, on made-up folders in a temporary directory.
No ignored data is read.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_robust_stop_diff_missing_figures -v
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

_TOOLS = Path(__file__).resolve().parent.parent
_TOOL = _TOOLS / "robust_stop_diff.py"
sys.path.insert(0, str(_TOOLS))

import robust_stop_diff as rsd       # noqa: E402
import robust_stop_restamp as R      # noqa: E402

_PRESETS = ["baroque", "jazz", "default"]
_RUN = "bwv1.6@0  [0,480) dur=   480  our=CMaj(0) -> dcml_root=7  cls=b"


def _write_runs(folder: Path, preset: str):
    text = (f"=== {preset}: VARIANT B — root-failing RUNS (re-slice-stable identity) ===\n"
            f"(count = 1; identity = stem@runStartTick)\n{_RUN}\n")
    (folder / f"{preset}_variant_b_root_fail_runs.txt").write_text(text, encoding="utf-8")


def _agg(with_key_fail=True):
    a = {"scored_dur": 9600, "unscored_dur": 480, "b_cls_b_dur": 480, "b_cls_a_dur": 0,
         "b_key_agree": 4800, "b_key_agree_local": 4800}
    if with_key_fail:
        a["b_key_fail"] = 0
    return a


def _coverage():
    return {"wir_covered": 2, "wir_parse_fail": 0, "wir_parse_fail_stems": [],
            "wir_source_sha256": "0" * 64}


def _write_pair(root: Path, cand_key_fail: bool):
    ref, cand = root / "reference", root / "candidate"
    ref.mkdir()
    cand.mkdir()
    presets, ref_summary, cand_summary = {}, {}, {}
    for p in _PRESETS:
        presets[p] = {"scored_dur": 9600, "unscored_dur": 480, "class_b_root_disagree_dur": 480,
                      "class_a_root_disagree_dur": 0, "key_agree_pct": 50.0,
                      "key_agree_pct_local": 50.0, "key_parse_fail_pct": 0.0,
                      "coverage": _coverage()}
        ref_summary[p] = {"agg": _agg(), "coverage": _coverage()}
        cand_summary[p] = {"agg": _agg(cand_key_fail), "coverage": _coverage()}
        _write_runs(ref, p)
        _write_runs(cand, p)
    (ref / "manifest.json").write_text(json.dumps({"presets": presets}), encoding="utf-8")
    (ref / "summary.json").write_text(json.dumps(ref_summary), encoding="utf-8")
    (cand / "summary.json").write_text(json.dumps(cand_summary), encoding="utf-8")
    return ref, cand


def _run(ref: Path, cand: Path):
    r = subprocess.run([sys.executable, str(_TOOL), "--reference", str(ref),
                        "--candidate", str(cand)], capture_output=True)
    return r.returncode, r.stdout.decode("utf-8").replace("\r\n", "\n")


class MissingAbstainFigure(unittest.TestCase):
    def test_missing_b_key_fail_reads_na_not_zero(self):
        with tempfile.TemporaryDirectory() as d:
            ref, cand = _write_pair(Path(d), cand_key_fail=False)
            rc, out = _run(ref, cand)
        self.assertEqual(rc, 0)
        for p in _PRESETS:
            block = out.split(f"=== {p} ===\n", 1)[1].split("\n=== ", 1)[0]
            self.assertIn("  (—) KEY-ABSTAIN (OI-33; excluded from the key-agree denominator): "
                          "ref=0.0000% cand=n/a\n", block)
            self.assertNotIn("KEY-ABSTAIN ROSE", block)

    def test_present_b_key_fail_unchanged(self):
        with tempfile.TemporaryDirectory() as d:
            ref, cand = _write_pair(Path(d), cand_key_fail=True)
            rc, out = _run(ref, cand)
        self.assertEqual(rc, 0)
        self.assertEqual(out.count("ref=0.0000% cand=0.0000%\n"), 3)
        self.assertEqual(out.count("  (—) KEY-AGREE home:  ref=50.0000% cand=50.0000%    "
                                   "local: ref=50.0000% cand=50.0000%\n"), 3)


class OneDerivation(unittest.TestCase):
    def test_pct_of_scored(self):
        self.assertEqual(rsd.pct_of_scored({"scored_dur": 8, "x": 2}, "x"), 25.0)
        self.assertEqual(rsd.pct_of_scored({"scored_dur": 0, "x": 2}, "x"), 0.0)
        self.assertIsNone(rsd.pct_of_scored({"scored_dur": 8}, "x"))
        self.assertIsNone(rsd.pct_of_scored({"x": 2}, "x"))

    def test_restamp_columns_are_the_diffs_derivation_at_4dp(self):
        agg = {"scored_dur": 8078400, "unscored_dur": 0, "b_root_agree": 6995103,
               "b_rn_agree": 5859115, "b_key_agree": 4559123, "b_key_agree_local": 6670611,
               "b_key_fail": 12347, "b_root_dis": 1, "b_root_dis_cells": 1, "b_cls_b_dur": 1,
               "b_cls_b_cells": 1, "b_cls_a_dur": 1, "b_cls_a_cells": 1, "a_root_dis_dur": 1,
               "a_cls_b_dur": 1, "a_cls_a_dur": 1}
        cov = {k: 0 for k in ("total_ours_files", "wir_covered", "m21_and_wir", "no_wir",
                              "wir_no_annotation", "wir_parse_fail", "wir_source_sha256")}
        summary = {"baroque": {"agg": agg, "coverage": cov, "batch_gate_count": 0,
                               "grid_b_root_fail_runs": 0, "grid_b_root_fail_cells": 0,
                               "grid_a_root_fail_runs": 0, "grid_a_root_fail_cells": 0,
                               "mapping_summary": {}}}
        block = R.preset_block(summary, "baroque")
        for column, field in (("root_agree_pct", "b_root_agree"), ("rn_agree_pct", "b_rn_agree"),
                              ("key_agree_pct", "b_key_agree"),
                              ("key_agree_pct_local", "b_key_agree_local"),
                              ("key_parse_fail_pct", "b_key_fail")):
            self.assertEqual(block[column], round(rsd.pct_of_scored(agg, field), 4), column)
            self.assertEqual(block[column], round(100.0 * agg[field] / agg["scored_dur"], 4))

    def test_restamp_refuses_a_missing_column_field(self):
        summary = {"baroque": {"agg": {"scored_dur": 8, "unscored_dur": 0}, "coverage": {}}}
        with self.assertRaises(KeyError):
            R.preset_block(summary, "baroque")


if __name__ == "__main__":
    unittest.main()
