#!/usr/bin/env python3
"""
test_robust_stop_restamp_hashes.py — pins the re-stamp's derived input fingerprints
(`tools/robust_stop_restamp.py`; fix plan run 5, piece M; run 4's reviewer 2, point 8; the gate
protocol of 2026-12-22, 00:22).

The re-stamp derives `generated_by.offsets_file_sha256` and, when the leave-out list exists,
`generated_by.leave_out_list_sha256`, each over the file's bytes with CRLF replaced by LF, so that
a checkout's line-ending setting does not look like a changed input (#16). It also records the
installed music21's version, derives the self-validation's piece count from the summary, and
copies three coverage fields into each preset block only when the candidate summary has them.

Fixtures only: every file is built in a temporary folder. No committed data file is read (so the
test stays green when a later commit changes the offsets file); git is asked only to normalize
fixture bytes as it would store them at a path (`git hash-object --path … --stdin`, which reads
`.gitattributes`, not the file at that path).

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_robust_stop_restamp_hashes -v
"""

from __future__ import annotations

import hashlib
import importlib.metadata
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

_THIS_DIR = Path(__file__).resolve().parent
_TOOLS_DIR = _THIS_DIR.parent
_REPO_ROOT = _TOOLS_DIR.parent
_SCRIPT = _TOOLS_DIR / "robust_stop_restamp.py"
sys.path.insert(0, str(_TOOLS_DIR))

import robust_stop_restamp as R              # noqa: E402

PRESETS = ("baroque", "jazz", "default")

# Made-up JSON with LF line ends; its CRLF twin differs only in line ends.
_CONTENT_LF = b'{\n "artifact": "made-up fixture",\n "stems": {\n  "bwv0.1": 3\n }\n}\n'
_CONTENT_CRLF = _CONTENT_LF.replace(b"\n", b"\r\n")


def _summary(covered: int, with_repair_fields: bool) -> dict:
    """A minimal a8 summary.json with every field the re-stamp reads."""
    out = {}
    for p in PRESETS:
        cov = {"total_ours_files": 352, "wir_covered": covered, "m21_and_wir": covered,
               "no_wir": 26, "wir_no_annotation": 26, "wir_parse_fail": 0,
               "wir_source_sha256": "a" * 64}
        if with_repair_fields:
            cov.update({"wir_left_out": 326 - covered,
                        "wir_left_out_stems": [f"bwv{i}.9" for i in range(326 - covered)],
                        "wir_score_sha256": "b" * 64,
                        "wir_score_sha256_by_stem": {"bwv0.1": "c" * 64}})
        agg = {k: 1 for k in ("b_root_agree", "b_rn_agree", "b_key_agree", "b_key_agree_local",
                              "b_key_fail", "b_root_dis", "b_root_dis_cells", "b_cls_b_dur",
                              "b_cls_b_cells", "b_cls_a_dur", "b_cls_a_cells", "a_root_dis_dur",
                              "a_cls_b_dur", "a_cls_a_dur")}
        agg.update({"scored_dur": 4, "unscored_dur": 0})
        out[p] = {"preset": p, "coverage": cov, "agg": agg, "batch_gate_count": 0,
                  "grid_b_root_fail_cells": 1, "grid_a_root_fail_cells": 1,
                  "grid_b_root_fail_runs": 1, "grid_a_root_fail_runs": 1,
                  "mapping_summary": {}}
    return out


def _old_manifest(with_stale_leave_out: bool) -> dict:
    gb = {"instrument": "tools/a8_rebaseline_measure.py",
          "instrument_note": "made-up note",
          "offsets_file": "tools/robust_stop/corpus_transposition_offsets.json",
          "offsets_file_sha256": "carried-forward-value",
          "self_validation": "made-up (999x3)"}
    if with_stale_leave_out:
        gb["leave_out_list"] = "tools/wir_placement_exclusions.json"
        gb["leave_out_list_sha256"] = "stale-value"
    return {"schema": 1, "coverage_hardening_note": "n", "abstain_convention_note": "n",
            "unit": "u", "identity": "i", "generated_by": gb,
            "reproduce_status": {"note": "n"}, "presets": {}}


def _tree(root: Path) -> dict:
    """Every file under root: relative path -> bytes."""
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}


class RestampFixture(unittest.TestCase):
    """A temporary repository-shaped folder: tools/robust_stop/ (old manifest, offsets file),
    optionally tools/wir_placement_exclusions.json, a candidate folder and a snapshot folder."""

    def setUp(self):
        self.root = Path(tempfile.mkdtemp(prefix="restamp_m_"))
        self.ref = self.root / "tools" / "robust_stop"
        self.ref.mkdir(parents=True)
        (self.ref / "corpus_transposition_offsets.json").write_bytes(_CONTENT_CRLF)
        self.cand = self.root / "cand"
        self.cand.mkdir()
        for p in PRESETS:
            for tpl in R.PER_PRESET_FILES:
                (self.cand / tpl.format(p=p)).write_bytes(b"")
        self.snap = self.root / "snap"
        self.snap.mkdir()
        (self.snap / "manifest.json").write_bytes(b"{}\n")

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def write_inputs(self, covered, with_repair_fields, leave_out_list, stale_leave_out=False):
        (self.cand / "summary.json").write_text(
            json.dumps(_summary(covered, with_repair_fields)), encoding="utf-8")
        (self.ref / "manifest.json").write_text(
            json.dumps(_old_manifest(stale_leave_out)), encoding="utf-8")
        if leave_out_list:
            (self.root / "tools" / "wir_placement_exclusions.json").write_bytes(_CONTENT_CRLF)

    def run_restamp(self, *extra):
        cmd = [sys.executable, str(_SCRIPT), "--candidate", str(self.cand),
               "--artifact", "a", "--dispatch", "d", "--date", "2026-12-22", "--head", "h",
               "--corpus-hash", "c", "--snapshot", str(self.snap), "--ratified", "r", *extra]
        return subprocess.run(cmd, cwd=self.root, capture_output=True, text=True,
                              encoding="utf-8")


class LineEndingIndependentHash(unittest.TestCase):
    def test_crlf_and_lf_copies_give_the_same_hash(self):
        with tempfile.TemporaryDirectory() as d:
            crlf, lf = Path(d) / "crlf.json", Path(d) / "lf.json"
            crlf.write_bytes(_CONTENT_CRLF)
            lf.write_bytes(_CONTENT_LF)
            self.assertNotEqual(crlf.read_bytes(), lf.read_bytes())
            self.assertEqual(R.sha256_lf(crlf), R.sha256_lf(lf))
            self.assertEqual(R.sha256_lf(crlf), hashlib.sha256(_CONTENT_LF).hexdigest())

    @unittest.skipUnless(shutil.which("git"), "git is not on PATH")
    def test_derived_hash_is_of_the_content_git_stores(self):
        """git, asked to store the CRLF fixture at each recorded path, stores exactly the LF bytes
        the derived hash is taken over."""
        lf_blob_id = hashlib.sha1(b"blob %d\0" % len(_CONTENT_LF) + _CONTENT_LF).hexdigest()
        crlf_blob_id = hashlib.sha1(b"blob %d\0" % len(_CONTENT_CRLF) + _CONTENT_CRLF).hexdigest()
        for rel in (R.OFFSETS_FILE.as_posix(), R.LEAVE_OUT_LIST.as_posix()):
            got = subprocess.run(["git", "-C", str(_REPO_ROOT), "hash-object", "--path", rel,
                                  "--stdin"], input=_CONTENT_CRLF, capture_output=True, check=True)
            stored_id = got.stdout.decode("ascii").strip()
            self.assertEqual(stored_id, lf_blob_id, rel)
            self.assertNotEqual(stored_id, crlf_blob_id, rel)
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "crlf.json"
            f.write_bytes(_CONTENT_CRLF)
            self.assertEqual(R.sha256_lf(f), hashlib.sha256(_CONTENT_LF).hexdigest())


class SelfValidationCount(unittest.TestCase):
    def test_equal_counts(self):
        self.assertEqual(R.self_validation_count(_summary(316, True)), "316x3")

    def test_unequal_counts_are_named(self):
        s = _summary(316, True)
        s["default"]["coverage"]["wir_covered"] = 315
        self.assertEqual(R.self_validation_count(s), "baroque 316, jazz 316, default 315")


class DryRun(RestampFixture):
    def test_dry_run_writes_nothing(self):
        self.write_inputs(316, True, leave_out_list=True)
        before = _tree(self.root)
        res = self.run_restamp("--dry-run")
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertEqual(_tree(self.root), before)
        printed = json.loads(res.stdout)
        self.assertEqual(sorted(printed), sorted(PRESETS))


class DerivedFingerprints(RestampFixture):
    def test_after_the_repair(self):
        """The leave-out list exists and the summary carries the repair's coverage fields."""
        self.write_inputs(316, True, leave_out_list=True)
        res = self.run_restamp()
        self.assertEqual(res.returncode, 0, res.stderr)
        m = json.loads((self.ref / "manifest.json").read_text(encoding="utf-8"))
        gb = m["generated_by"]
        lf_hash = hashlib.sha256(_CONTENT_LF).hexdigest()
        self.assertEqual(gb["offsets_file"], "tools/robust_stop/corpus_transposition_offsets.json")
        self.assertEqual(gb["offsets_file_sha256"], lf_hash)
        self.assertEqual(gb["leave_out_list"], "tools/wir_placement_exclusions.json")
        self.assertEqual(gb["leave_out_list_sha256"], lf_hash)
        self.assertIn("CRLF replaced by LF", gb["hash_note"])
        try:
            expected_m21 = importlib.metadata.version("music21")
        except importlib.metadata.PackageNotFoundError:
            expected_m21 = "not installed"
        self.assertEqual(gb["music21_version"], expected_m21)
        self.assertIn("(316x3)", gb["self_validation"])
        self.assertNotIn("999", gb["self_validation"])
        for p in PRESETS:
            cov = m["presets"][p]["coverage"]
            self.assertEqual(cov["wir_score_sha256"], "b" * 64)
            self.assertEqual(cov["wir_left_out"], 10)
            self.assertEqual(len(cov["wir_left_out_stems"]), 10)
            self.assertNotIn("wir_score_sha256_by_stem", cov)

    def test_before_the_repair(self):
        """No leave-out list and an older summary: no leave-out keys (a stale one is not carried
        forward), and the preset coverage blocks hold only the fields they held before."""
        self.write_inputs(326, False, leave_out_list=False, stale_leave_out=True)
        res = self.run_restamp()
        self.assertEqual(res.returncode, 0, res.stderr)
        m = json.loads((self.ref / "manifest.json").read_text(encoding="utf-8"))
        gb = m["generated_by"]
        self.assertEqual(gb["offsets_file_sha256"], hashlib.sha256(_CONTENT_LF).hexdigest())
        self.assertNotIn("leave_out_list", gb)
        self.assertNotIn("leave_out_list_sha256", gb)
        self.assertIn("(326x3)", gb["self_validation"])
        for p in PRESETS:
            self.assertEqual(sorted(m["presets"][p]["coverage"]),
                             sorted(("total_ours_files", "wir_covered", "m21_and_wir", "no_wir",
                                     "wir_no_annotation", "wir_parse_fail",
                                     "wir_source_sha256")))


if __name__ == "__main__":
    unittest.main()
