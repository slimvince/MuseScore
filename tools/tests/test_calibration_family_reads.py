#!/usr/bin/env python3
"""
test_calibration_family_reads.py — how c1_reliability, calibration_fit and conformal_check read
their inputs and stamp their outputs (fix plan run 6, piece K4).

  1. One dump reader (c1_reliability.load_dump): a key-margin or fullspine dump of another preset
     or another analysis path is refused; a confidence field a dump lacks is an error (M-S17: the
     measurement supplies no value the analysis did not give), where the code before filled 0.0
     (F-7.6-1's fill; H-7.7-11).
  2. Load failures are counted, never dropped silently (H-7.7-7); a dev-bed dump whose texture
     lists differ in length is named, not skipped silently (H-7.6-54).
  3. The corpus guard demands the joint arm in both tools (H-7.7-16).
  4. A map is never written with an unknown corpus stamp (H-7.7-5); a fitted map records its
     provenance and its fit and held-out piece counts (H-7.7-15; F-7.7-3's count); the conformal
     result records its provenance (H-7.11-11); the one isotonic evaluator refuses another map
     type (H-7.11-4).

Every input is made up in a temporary folder or stubbed (the When in Rome reader, the analysis
reader, the A-8 cell grid, the collectors); no corpus, dump, map or registry is written, and no
committed map is read.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_calibration_family_reads -v
"""

from __future__ import annotations

import io
import json
import sys
import tempfile
import types
import unittest
from collections import Counter
from contextlib import redirect_stdout
from pathlib import Path
from unittest import mock

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import c1_reliability as c1          # noqa: E402
import calibration_fit as cf         # noqa: E402
import conformal_check as cc         # noqa: E402


def _pg(cells):
    return types.SimpleNamespace(cells=cells)


CELL = {"t0": 0, "w": 480.0, "key_verdict": "agree", "root_agree": True, "rn_agree": True}


class OneDumpReader(unittest.TestCase):

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def _write(self, name, obj):
        p = self.tmp / name
        p.write_text(json.dumps(obj), encoding="utf-8")
        return p

    def test_dump_of_another_preset_is_refused(self):
        p = self._write("a.keymargin.json", {"preset": "Jazz", "analysisPath": "region-keymargin",
                                             "regions": []})
        with self.assertRaises(c1.DumpError):
            c1.load_dump(p, "baroque", c1.KM_ANALYSIS_PATH)

    def test_dump_of_another_analysis_path_is_refused(self):
        p = self._write("a.ours.json", {"preset": "Baroque", "analysisPath": "region-keymargin",
                                        "regions": []})
        with self.assertRaises(c1.DumpError):
            c1.load_dump(p, "baroque", c1.FS_ANALYSIS_PATH)

    def test_absent_composite_is_an_error_not_a_zero(self):
        fs_dir = self.tmp / "fs_baroque"
        fs_dir.mkdir()
        (fs_dir / "probe.ours.json").write_text(json.dumps({
            "preset": "Baroque", "analysisPath": "fullspine",
            "regions": [{"startTick": 0, "l5CombinedBoundary": 0.5, "l5OverrideContradiction": 0.0}],
        }), encoding="utf-8")
        with mock.patch.object(c1, "_load_wir", return_value=[object()]), \
             mock.patch.object(c1.cmp, "load_analysis", return_value=({}, [object()])), \
             mock.patch.object(c1, "cells_with_region_conf", return_value=(_pg([dict(CELL)]), [0])):
            with self.assertRaises(c1.DumpError) as cm:
                c1.measure_l4_l5("baroque", fs_dir)
        self.assertIn("l4Composite", str(cm.exception))


class LoadFailuresAreCounted(unittest.TestCase):

    def test_unreadable_analysis_is_counted(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            corpus = root / "tools" / "corpus" / "baroque"
            corpus.mkdir(parents=True)
            (corpus / "probe.ours.json").write_text("{}", encoding="utf-8")
            counts = Counter()
            with mock.patch.object(c1, "_ROOT", root), \
                 mock.patch.object(c1, "_load_wir", return_value=[object()]), \
                 mock.patch.object(c1.cmp, "load_analysis", side_effect=ValueError("unreadable")):
                got = list(c1.iter_l3_pieces("baroque", root / "km", counts=counts))
            self.assertEqual(got, [])
            self.assertEqual(counts["analysis_unreadable"], 1)

    def test_unequal_texture_lists_are_named(self):
        with tempfile.TemporaryDirectory() as d:
            l6_root = Path(d)
            (l6_root / "bed").mkdir()
            (l6_root / "bed" / "s1.fullspine.json").write_text(json.dumps({
                "cadences": [], "phraseTextureTicks": [0, 960], "phraseTextureStrength": [1.0],
            }), encoding="utf-8")
            marker = types.SimpleNamespace(abs_tick=0, label="}")
            with mock.patch.object(c1.l6, "DEV_BEDS", ["bed"]), \
                 mock.patch.object(c1.l6, "_corpus_pieces", return_value=[("s1", None, "s1.tsv")]), \
                 mock.patch.object(c1.dcml, "parse_cadence_phrase_markers", return_value=([], [marker])):
                db = c1.measure_devbeds(str(l6_root))
            self.assertEqual(db["l15_unequal_lists"], ["bed/s1"])
            self.assertEqual(db["l15"], [])


class CorpusGuardDemandsTheJointArm(unittest.TestCase):

    def test_c1_reliability(self):
        pairs = [(0.5, 1.0, 1.0)]
        dfs = {"combinedBoundary": [], "overrideContradiction": [], "cadentialWeight": []}
        with mock.patch.object(sys, "argv", ["c1_reliability.py"]), \
             mock.patch.object(c1.cbf, "validate_corpus_dir") as val, \
             mock.patch.object(c1, "measure_l3", return_value={"margin": pairs, "sigmoid": pairs,
                                                               "keyfail_w": 0.0, "stems": 1}), \
             mock.patch.object(c1, "measure_l4_l5", return_value={"l4": pairs, "l5": pairs, "stems": 1,
                                                                  "l5_zero_frac": 0.0, "dfs": dfs}), \
             mock.patch.object(c1, "measure_devbeds", return_value={
                 "cadence": pairs, "l15": pairs, "votes": [], "cad_movements": 0,
                 "l15_movements": 0, "l15_unequal_lists": []}), \
             redirect_stdout(io.StringIO()):
            c1.main()
        self.assertEqual(val.call_count, len(c1.PRESETS))
        for call in val.call_args_list:
            self.assertEqual(call.kwargs.get("expect_arm"), c1.rbp.ARM_JOINT)

    def test_calibration_fit(self):
        with tempfile.TemporaryDirectory() as d:
            argv = ["calibration_fit.py", "--out-dir", d, "--km-root", d, "--fs-root", d]
            with mock.patch.object(sys, "argv", argv), \
                 mock.patch.object(cf.cbf, "validate_corpus_dir") as val, \
                 mock.patch.object(cf, "fit_provenance", return_value={}, create=True), \
                 mock.patch.object(cf, "collect_l3", return_value=[]), \
                 mock.patch.object(cf, "collect_l4", return_value=[]):
                cf.main()
        self.assertEqual(val.call_count, len(cf.CARRIERS))
        for call in val.call_args_list:
            self.assertEqual(call.kwargs.get("expect_arm"), cf.rbp.ARM_JOINT)


class Provenance(unittest.TestCase):

    def test_unreadable_corpus_manifest_refuses_the_map(self):
        with tempfile.TemporaryDirectory() as d:
            with mock.patch.object(cf, "_ROOT", Path(d)):
                with self.assertRaises(cf.ProvenanceError):
                    cf._corpus_git_hash("baroque")

    def test_map_records_provenance_and_piece_counts(self):
        cells = []
        for i in range(60):
            cells.append((i / 60.0, float(i % 3 != 0), 1.0, "fitting", f"f{i % 6}"))
        for i in range(25):
            cells.append((i / 25.0, float(i % 2), 1.0, "held_out", f"h{i % 5}"))
        prov = {"head_at_run": "abc", "tree_clean_at_run": True}
        with mock.patch.object(cf, "_corpus_git_hash", return_value="d615152c51"):
            art, _summary = cf.fit_row("L4 chord composite", "L4", "chord-of-slice", "composite",
                                       "baroque", cells, "no squash", provenance=prov)
        sub = art["fit_substrate"]
        self.assertEqual(sub["provenance"], prov)
        self.assertEqual((sub["n_pieces_fit"], sub["n_pieces_held_out"]), (6, 5))
        self.assertEqual((sub["n_cells_fit"], sub["n_cells_held_out"]), (60, 25))

    def test_conformal_result_records_provenance(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            iso = {"map_type": "isotonic", "map": {"x_thresholds": [0.0, 1.0], "y_thresholds": [0.5, 0.9]}}
            for carrier in cf.CARRIERS:
                for name in ("l3_key_margin", "l4_chord_composite"):
                    (tmp / f"stage5_classP_{name}_{carrier}.json").write_text(json.dumps(iso),
                                                                             encoding="utf-8")
            cells = [(0.9, 1.0, 1.0, "fitting", "f1"), (0.9, 1.0, 1.0, "held_out", "h1")]
            out = tmp / "conformal.json"
            argv = ["conformal_check.py", "--km-root", d, "--fs-root", d, "--out", str(out)]
            with mock.patch.object(sys, "argv", argv), \
                 mock.patch.object(cc, "CALIB_DIR", tmp), \
                 mock.patch.object(cf, "_load_splits", return_value={}), \
                 mock.patch.object(cf, "_corpus_git_hash", return_value="d615152c51"), \
                 mock.patch.object(cf, "collect_l3", return_value=cells), \
                 mock.patch.object(cf, "collect_l4", return_value=cells):
                cc.main()
            res = json.loads(out.read_text(encoding="utf-8"))
        prov = res["provenance"]
        for key in ("head_at_run", "tree_clean_at_run", "km_root", "fs_root", "split_registry_sha256"):
            self.assertIn(key, prov)
        for carrier in cf.CARRIERS:
            self.assertEqual(prov["carriers"][carrier]["corpus_git_hash"], "d615152c51")
            self.assertRegex(prov["carriers"][carrier]["l3_map_sha256"], r"^[0-9a-f]{64}$")

    def test_isotonic_evaluator_refuses_another_map_type(self):
        with self.assertRaises(ValueError):
            cf.isotonic_map_fn({"map_type": "platt", "map": {"a": 1.0, "b": 0.0}})

    def test_isotonic_evaluator_interpolates_and_clips(self):
        m = cf.isotonic_map_fn({"map_type": "isotonic",
                                "map": {"x_thresholds": [0.2, 0.6], "y_thresholds": [0.4, 0.8]}})
        self.assertEqual(m(0.0), 0.4)
        self.assertAlmostEqual(m(0.4), 0.6)
        self.assertEqual(m(1.0), 0.8)


if __name__ == "__main__":
    unittest.main()
