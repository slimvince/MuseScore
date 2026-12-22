#!/usr/bin/env python3
"""The re-stamp's write guards and its provenance block (tools/robust_stop_restamp.py; fix plan
run 6, piece K8; pass-2 hits H-7.14-11, H-7.14-12 and H-7.14-13).

H-7.14-12 (DT-24): `--snapshot tools/robust_stop`, the reference folder itself, passed the
snapshot guard. It is now refused. (That the snapshot holds the OUTGOING reference is still not
checked; the guard's comment says so.)
H-7.14-13 (DT-4, #12): without --supersedes-key the outgoing reference's columns were dropped from
the new manifest; a key not beginning "superseded_" was dropped by the next re-stamp; a key already
carried was written over. Each is now refused.
H-7.14-11 (DT-2): the provenance block wrote corpus_complete true unconditionally and took its
counts from the baroque preset alone. corpus_complete is now derived from the summary's
load-failure counts, the counts are taken over all presets, and the declared entries are named.

Fixtures only, in a temporary repository-shaped folder (the re-stamp writes REF_DIR relative to
its working directory). No committed data file and no ignored data is read.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_robust_stop_restamp_guards -v
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

_TOOLS_DIR = Path(__file__).resolve().parent.parent
_SCRIPT = _TOOLS_DIR / "robust_stop_restamp.py"
PRESETS = ("baroque", "jazz", "default")
PER_PRESET_FILES = ("{p}_variant_a_root_fail_runs.txt", "{p}_variant_b_root_fail_runs.txt",
                    "{p}_mapping.json")


def _summary(load_counts=True) -> dict:
    out = {}
    for p in PRESETS:
        cov = {"total_ours_files": 352, "wir_covered": 316, "m21_and_wir": 316, "no_wir": 26,
               "wir_no_annotation": 26, "wir_parse_fail": 0, "wir_source_sha256": "a" * 64}
        if load_counts:
            cov.update({"ours_load_fail": 0, "empty_ours": 0})
        agg = {k: 1 for k in ("b_root_agree", "b_rn_agree", "b_key_agree", "b_key_agree_local",
                              "b_key_fail", "b_root_dis", "b_root_dis_cells", "b_cls_b_dur",
                              "b_cls_b_cells", "b_cls_a_dur", "b_cls_a_cells", "a_root_dis_dur",
                              "a_cls_b_dur", "a_cls_a_dur")}
        agg.update({"scored_dur": 4, "unscored_dur": 0})
        out[p] = {"preset": p, "coverage": cov, "agg": agg, "batch_gate_count": 0,
                  "grid_b_root_fail_cells": 1, "grid_a_root_fail_cells": 1,
                  "grid_b_root_fail_runs": 1, "grid_a_root_fail_runs": 1, "mapping_summary": {}}
    return out


def _old_manifest(with_columns: bool) -> dict:
    presets = {}
    if with_columns:
        presets = {p: {"root_agree_pct": 86.5909, "rn_agree_pct": 72.5282,
                       "key_agree_pct": 56.4364, "key_agree_pct_local": 82.5743,
                       "class_b_root_disagree_dur": 1009320, "variant_b_root_fail_runs": 7}
                   for p in PRESETS}
    return {"schema": 1, "coverage_hardening_note": "n", "abstain_convention_note": "n",
            "unit": "u", "identity": "i",
            "generated_by": {"instrument": "tools/a8_rebaseline_measure.py",
                             "instrument_note": "made-up note"},
            "reproduce_status": {"note": "n", "superseded_earlier": {"note": "kept"}},
            "presets": presets}


class RestampGuards(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix="restamp_k8_"))
        self.ref = self.root / "tools" / "robust_stop"
        self.ref.mkdir(parents=True)
        (self.ref / "corpus_transposition_offsets.json").write_bytes(b"{}\n")
        self.cand = self.root / "cand"
        self.cand.mkdir()
        for p in PRESETS:
            for tpl in PER_PRESET_FILES:
                (self.cand / tpl.format(p=p)).write_bytes(b"")
        self.snap = self.root / "snap"
        self.snap.mkdir()
        (self.snap / "manifest.json").write_bytes(b"{}\n")

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def write_inputs(self, with_columns: bool, summary=None):
        (self.cand / "summary.json").write_text(json.dumps(summary or _summary()),
                                                encoding="utf-8")
        (self.ref / "manifest.json").write_text(json.dumps(_old_manifest(with_columns)),
                                                encoding="utf-8")
        return (self.ref / "manifest.json").read_bytes()

    def run_restamp(self, *extra, snapshot=None):
        cmd = [sys.executable, str(_SCRIPT), "--candidate", str(self.cand),
               "--artifact", "a", "--dispatch", "d", "--date", "2026-12-22", "--head", "h",
               "--corpus-hash", "c", "--snapshot", snapshot or str(self.snap),
               "--ratified", "r", *extra]
        return subprocess.run(cmd, cwd=self.root, capture_output=True, text=True,
                              encoding="utf-8")

    def manifest(self) -> dict:
        return json.loads((self.ref / "manifest.json").read_text(encoding="utf-8"))

    # H-7.14-12
    def test_the_reference_folder_is_no_snapshot(self):
        before = self.write_inputs(with_columns=False)
        res = self.run_restamp(snapshot="tools/robust_stop")
        self.assertEqual(res.returncode, 2, res.stdout + res.stderr)
        self.assertIn("names the reference folder itself", res.stdout)
        self.assertEqual((self.ref / "manifest.json").read_bytes(), before)

    def test_the_reference_folder_with_a_trailing_slash_is_no_snapshot(self):
        before = self.write_inputs(with_columns=False)
        res = self.run_restamp(snapshot="tools/robust_stop/")
        self.assertEqual(res.returncode, 2, res.stdout + res.stderr)
        self.assertEqual((self.ref / "manifest.json").read_bytes(), before)

    # H-7.14-13
    def test_no_supersedes_key_with_outgoing_columns_is_refused(self):
        before = self.write_inputs(with_columns=True)
        res = self.run_restamp()
        self.assertEqual(res.returncode, 2, res.stdout + res.stderr)
        self.assertIn("would be dropped", res.stdout)
        self.assertEqual((self.ref / "manifest.json").read_bytes(), before)

    def test_a_key_the_next_restamp_would_drop_is_refused(self):
        before = self.write_inputs(with_columns=True)
        res = self.run_restamp("--supersedes-key", "old_columns")
        self.assertEqual(res.returncode, 2, res.stdout + res.stderr)
        self.assertIn("does not begin 'superseded_'", res.stdout)
        self.assertEqual((self.ref / "manifest.json").read_bytes(), before)

    def test_a_key_already_carried_is_refused(self):
        before = self.write_inputs(with_columns=True)
        res = self.run_restamp("--supersedes-key", "superseded_earlier")
        self.assertEqual(res.returncode, 2, res.stdout + res.stderr)
        self.assertIn("already a record", res.stdout)
        self.assertEqual((self.ref / "manifest.json").read_bytes(), before)

    def test_a_new_superseded_key_carries_the_outgoing_columns(self):
        self.write_inputs(with_columns=True)
        res = self.run_restamp("--supersedes-key", "superseded_k8_test",
                               "--supersedes-note", "made-up")
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        rs = self.manifest()["reproduce_status"]
        self.assertEqual(rs["superseded_earlier"], {"note": "kept"})
        self.assertEqual(rs["superseded_k8_test"]["root"], {p: 86.5909 for p in PRESETS})
        self.assertEqual(rs["superseded_k8_test"]["class_b_root_disagree_dur"],
                         {p: 1009320 for p in PRESETS})

    def test_no_outgoing_columns_needs_no_key(self):
        self.write_inputs(with_columns=False)
        res = self.run_restamp()
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

    # H-7.14-11
    def test_provenance_complete_and_counts_over_all_presets(self):
        self.write_inputs(with_columns=False)
        res = self.run_restamp()
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        prov = self.manifest()["provenance"]
        self.assertIs(prov["corpus_complete"], True)
        self.assertIn("ours_load_fail", prov["corpus_complete_basis"])
        self.assertEqual(prov["corpus_scores"], 352)
        self.assertEqual(prov["wir_coverage"], 316)
        self.assertEqual(prov["wir_excluded_no_annotation"], 26)
        self.assertIn("corpus_git_hash", prov["declared_note"])

    def test_a_load_failure_makes_the_corpus_incomplete(self):
        s = _summary()
        s["jazz"]["coverage"]["ours_load_fail"] = 1
        self.write_inputs(with_columns=False, summary=s)
        res = self.run_restamp()
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        self.assertIs(self.manifest()["provenance"]["corpus_complete"], False)

    def test_a_summary_without_load_counts_records_null(self):
        self.write_inputs(with_columns=False, summary=_summary(load_counts=False))
        res = self.run_restamp()
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        self.assertIsNone(self.manifest()["provenance"]["corpus_complete"])

    def test_presets_that_disagree_are_each_named(self):
        s = _summary()
        s["default"]["coverage"]["wir_covered"] = 315
        self.write_inputs(with_columns=False, summary=s)
        res = self.run_restamp()
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        self.assertEqual(self.manifest()["provenance"]["wir_coverage"],
                         {"baroque": 316, "jazz": 316, "default": 315})


if __name__ == "__main__":
    unittest.main()
