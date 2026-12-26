#!/usr/bin/env python3
"""Run 6, piece K3: what characterise_bir_false.py prints, and the arm its main demands.

  * F-7.7-12: in the case listing, music21's label is printed as music21's and the When in Rome
    label as the annotation's (the landing printed music21's label under "DCML =").
  * F-7.7-10 / F-7.S-1 (M-S1): the music21-filtered count is published as a lower bound on
    disagreement with the annotation.
  * H-7.7-38: main refuses a corpus whose recorded inference arm is not the one the measurement
    declares (--expect-arm; default joint, the analysis batch_analyze runs).

Uses the hand-derived fixture tools/tests/fixtures/bir_corpus (README.md there): one counted case,
beat 1, ours G/B, music21 C, When in Rome I in C.

Run:  python -m unittest discover -s tools/tests -p "test_characterise_bir_false_reading.py"
"""
from __future__ import annotations

import io
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

_THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_THIS_DIR.parent))

import characterise_bir_false as cbf  # noqa: E402
import run_bach_preset as rbp  # noqa: E402

_FIX = _THIS_DIR / "fixtures"


def _score(stem, score_root=None):
    return str(_FIX / "wir_placement" / "probe_one_bar_4_4.xml") if stem == "probe01" else None


def _run_fixture() -> str:
    corpus = _FIX / "bir_corpus"
    wir_txt = str(corpus / "probe01.wir.txt")
    buf = io.StringIO()
    with mock.patch("dcml_parser.find_wir_file",
                    side_effect=lambda b, s: wir_txt if s == "probe01" else None), \
         mock.patch("dcml_parser.find_score_file", side_effect=_score), \
         redirect_stdout(buf):
        cbf.run(corpus, corpus)
    return buf.getvalue()


class CaseListingLabelsTests(unittest.TestCase):

    def test_music21_label_is_not_printed_as_the_annotation(self):
        out = _run_fixture()
        self.assertNotIn("DCML = C ", out)
        self.assertRegex(out, r"WiR\s+=\s+I\s")
        self.assertRegex(out, r"music21\s*=\s*C\b")

    def test_count_is_published_as_a_lower_bound(self):
        out = _run_fixture()
        self.assertIn("lower bound", out)
        # The case count itself is unchanged (hand derivation: 1 case, delta +7).
        self.assertRegex(out, r"\+\s*7\s+1\s+")


class MainArmDemandTests(unittest.TestCase):

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.dir = Path(self._tmp.name)
        self._corpus("joint")

    def _corpus(self, analysis_path):
        (self.dir / "s1.ours.json").write_text(
            '{"source":"s1","analysisPath":"%s","regions":[]}' % analysis_path, encoding="utf-8")
        rbp._write_manifest(self.dir, "Baroque", {"s1": "OK"}, expected_count=1,
                            git_hash="t", timestamp="t", exe=None)

    def _main(self, *extra):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            cbf.main(["--corpus-dir", str(self.dir), "--wir-dir", str(self.dir), *extra])
        return out.getvalue(), err.getvalue()

    def test_joint_corpus_measured_by_default(self):
        out, _ = self._main()
        self.assertIn("Corpus OK: preset=Baroque", out)

    def test_old_corpus_refused_by_default(self):
        self._corpus("batch")
        with self.assertRaises(SystemExit) as ctx:
            self._main()
        self.assertEqual(ctx.exception.code, 2)

    def test_old_corpus_measured_when_declared(self):
        self._corpus("batch")
        out, _ = self._main("--expect-arm", "legacy")
        self.assertIn("Corpus OK: preset=Baroque", out)

    def test_any_makes_no_demand(self):
        out, _ = self._main("--expect-arm", "any")
        self.assertIn("Corpus OK: preset=Baroque", out)


if __name__ == "__main__":
    unittest.main()
