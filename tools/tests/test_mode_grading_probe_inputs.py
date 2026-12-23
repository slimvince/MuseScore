#!/usr/bin/env python3
"""
test_mode_grading_probe_inputs.py — tools/mode_grading_adjudication_probe.py (fix plan run 6,
piece K7):

  1. each preset's corpus is validated with the inference arm a8 measures, so a corpus of the
     other arm is refused (pass 2's H-7.12-20);
  2. the payload's per-preset stamp records the manifest's sha256, git_hash, arm and batch_analyze
     (H-7.12-34);
  3. the five conflict modes and Rule B are compare_rn's own (H-7.12-21, H-7.12-25).

The corpus is a temporary folder holding only a manifest; no score or When in Rome file is read.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_mode_grading_probe_inputs -v
"""
from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import characterise_bir_false as cbf          # noqa: E402
import compare_rn as crn                      # noqa: E402
import mode_grading_adjudication_probe as mgp  # noqa: E402
import run_bach_preset as rbp                 # noqa: E402  (the manifest's name's one home, OI-409)


def _manifest(arm):
    return {"schema": 2, "corpus": "Bach chorales", "preset": "Baroque", "git_hash": "abc1234",
            "expected_count": 0, "ours_count": 0, "complete": True, "inference_arm": arm,
            "batch_analyze": {"path": "made-up.exe", "size": 1, "mtime": 2}, "scores": {}}


class TheCorpusArmIsDemanded(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.addCleanup(self._td.cleanup)
        self.root = Path(self._td.name)
        (self.root / "baroque").mkdir()

    def _write(self, arm):
        p = self.root / "baroque" / rbp.MANIFEST_NAME
        p.write_text(json.dumps(_manifest(arm)), encoding="utf-8")
        return p

    def test_a_legacy_corpus_is_refused_by_default(self):
        self._write("legacy")
        with mock.patch.object(mgp, "CORPUS_ROOT", self.root):
            with self.assertRaises(cbf.CorpusValidationError) as cm:
                mgp.measure_preset("baroque")
        self.assertIn("WRONG INFERENCE ARM", str(cm.exception))

    def test_the_stated_arm_passes_and_is_stamped(self):
        p = self._write("joint")
        with mock.patch.object(mgp, "CORPUS_ROOT", self.root):
            res = mgp.measure_preset("baroque")
        stamp = res["corpus_stamp"]
        self.assertEqual(stamp["manifest_sha256"], hashlib.sha256(p.read_bytes()).hexdigest())
        self.assertEqual(stamp["manifest_git_hash"], "abc1234")
        self.assertEqual(stamp["inference_arm"], "joint")
        self.assertEqual(stamp["batch_analyze"], {"path": "made-up.exe", "size": 1, "mtime": 2})
        self.assertEqual(res["scored_dur"], 0)


class TheRulesAreCompareRns(unittest.TestCase):
    def test_conflict_table_is_compare_rns(self):
        self.assertIs(mgp.CONFLICT_MODES, crn._KB_PARENT_COLLECTION_MODES)

    def test_rule_b_is_the_committed_reduction(self):
        for k in ("EPhrygDom", "C#PhrygDom", "AMix♭6", "FLyd♭7", "DLyd+", "Balt", "Cmaj", "ADor",
                  "Cweird", "", "alt"):
            with self.subTest(key=k):
                self.assertEqual(mgp.reduce_rule_b(k), crn._our_key_tonic(k))


if __name__ == "__main__":
    unittest.main()
