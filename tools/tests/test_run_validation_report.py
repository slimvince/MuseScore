#!/usr/bin/env python3
"""
test_run_validation_report.py — tools/run_validation.py (fix plan run 6, piece K7):

  1. it refuses, before any work, to write steps 1 and 2 into the repository's tools/corpus
     without --update-reference (OI-391's rule; pass 2's H-7.14-33), and lets a comparison-only
     run there and any run into another folder through;
  2. the mode table calls the seven church modes (the producer's KeySigMode "Diatonic modes"
     group) diatonic and the harmonic- and melodic-minor modes non-diatonic (F-7.14-11);
  3. the HTML headline names the pooled share and the mean over chorales and states the chorales
     left out by cause (H-7.14-31, H-7.14-32), its pooled figures from compare_analyses' own
     functions (H-7.14-28).

No corpus, score or executable is read: run_full / run_single and compare_analyses are replaced
by stand-ins, and the HTML is built from made-up counts.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_run_validation_report -v
"""
from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import run_validation as rv                   # noqa: E402


def _must_not_run(*_a, **_k):
    raise AssertionError("work started before the overwrite guard")


def _counts(full, near, rn, key, dis, una):
    return {"full_agree": full, "near_agree": near, "chord_agree_rn_differs": rn,
            "chord_agree_key_differs": key, "chord_disagree": dis, "unaligned": una}


def _result(name, counts):
    total = sum(counts.values())
    return {"source": name, "ours_meta": {}, "m21_meta": {}, "compared": [],
            "counts": counts, "total": total,
            "agreement": (counts["full_agree"] + counts["near_agree"]) / total,
            "html_fragment": ""}


class RefusesTheReferenceCorpus(unittest.TestCase):
    def _main(self, argv):
        with mock.patch.object(sys, "argv", ["run_validation.py", *argv]), \
                mock.patch.object(rv, "run_full", _must_not_run), \
                mock.patch.object(rv, "run_single", _must_not_run), \
                mock.patch.object(rv, "_find_batch_analyze", lambda hint: None), \
                contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            rv.main()

    def test_default_steps_into_the_repository_corpus_are_refused(self):
        for argv in (["--output", str(_TOOLS_DIR)],
                     ["--output", str(_TOOLS_DIR), "--skip-music21"],
                     ["--output", str(_TOOLS_DIR), "--skip-cpp"],
                     ["--output", str(_TOOLS_DIR), "--single", "bach/bwv66.6"]):
            with self.subTest(argv=argv):
                with self.assertRaises(SystemExit) as cm:
                    self._main(argv)
                self.assertIn("REFUSED", str(cm.exception))
                self.assertIn("--update-reference", str(cm.exception))

    def test_a_scratch_output_and_a_comparison_only_run_are_not_refused(self):
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(AssertionError):          # reaches run_full: not refused
                self._main(["--output", td])
        with mock.patch.object(rv, "_would_write_corpus", lambda *a, **k: False):
            with self.assertRaises(AssertionError):
                self._main(["--output", str(_TOOLS_DIR), "--skip-music21", "--skip-cpp"])
        with self.assertRaises(AssertionError):
            self._main(["--output", str(_TOOLS_DIR), "--update-reference"])

    def test_a_missing_ours_file_counts_as_a_write_in_full_mode(self):
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            (d / "a.xml").write_text("x", encoding="utf-8")
            (d / "a.ours.json").write_text("{}", encoding="utf-8")
            self.assertFalse(rv._would_write_corpus(d, True, True, single=False))
            (d / "b.xml").write_text("x", encoding="utf-8")
            self.assertTrue(rv._would_write_corpus(d, True, True, single=False))
            self.assertFalse(rv._would_write_corpus(d, True, True, single=True))
            self.assertTrue(rv._would_write_corpus(d, False, True, single=True))


class ModeTableNamesTheChurchModesDiatonic(unittest.TestCase):
    def test_church_modes_are_diatonic_and_minor_family_modes_are_not(self):
        compared = [types.SimpleNamespace(three_way_cat="all_agree")]
        tw = {c: 0 for c in rv.cmp.THREE_WAY_CATEGORIES}
        modes = {"maj": 5, "min": 4, "Dor": 3, "Phryg": 2, "Lyd": 2, "Mixolyd": 2, "Loc": 1,
                 "harm": 1}
        with mock.patch.object(rv.cmp, "three_way_summarize", lambda c: dict(tw)), \
                mock.patch.object(rv.cmp, "mode_breakdown_of_errors", lambda c: dict(modes)):
            html = rv._build_three_way_html([{"compared": compared}])
        for m in ("maj", "min", "Dor", "Phryg", "Lyd", "Mixolyd", "Loc"):
            with self.subTest(mode=m):
                self.assertIn(f"<td>{m}</td><td>{modes[m]}</td><td>diatonic</td>", html)
        self.assertIn("<td>harm</td><td>1</td><td>⚠ non-diatonic</td>", html)


class HeadlineNamesBothFiguresAndTheLeftOut(unittest.TestCase):
    def test_pooled_and_mean_and_left_out(self):
        results = [_result("a", _counts(6, 2, 1, 0, 1, 0)),     # 8/10 = 80 %
                   _result("b", _counts(1, 0, 0, 0, 2, 1))]     # 1/4  = 25 %
        left_out = {"missing .ours.json or .music21.json": ["c"], "comparison raised": ["d"]}
        html = rv._build_html_report("t", results, 4, left_out)
        self.assertIn("agreement pooled over regions: <strong>64.3%</strong>", html)   # 9/14
        self.assertIn("agreement, mean over chorales: <strong>52.5%</strong>", html)    # (80+25)/2
        self.assertIn("2 of 4 chorales compared; 2 left out", html)
        self.assertIn("missing .ours.json or .music21.json: 1 (c)", html)
        self.assertIn("comparison raised: 1 (d)", html)
        # chord identity, compare_analyses.chord_identity_agreement on the pooled counts:
        # (6+1+0 + 1) over aligned 14 - 1 = 13
        self.assertIn("8/13 aligned regions", html)


if __name__ == "__main__":
    unittest.main()
