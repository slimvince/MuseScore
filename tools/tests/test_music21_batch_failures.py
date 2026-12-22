#!/usr/bin/env python3
"""Run 6, piece K3: music21_batch.py's failure paths say what happened.

  * H-7.13-4: a failed analysis leaves no `.music21.json` behind, not even one an earlier
    successful run wrote at the same path.
  * H-7.13-5: a failure of music21's key analysis, or of its Roman numeral for one chord, is
    printed and recorded in the analysis, not swallowed.
  * F-7.13-1: the music21 version pin is enforced where a `.music21.json` is written
    (`process_chorale`, which run_validation.py calls directly), not only in `main`.
  * H-7.13-8: one function holds the chorale filter's tests; `_is_bach_chorale` reads it.

Run:  python -m unittest discover -s tools/tests -p "test_music21_batch_failures.py"
"""
from __future__ import annotations

import io
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import music21_batch as m21b  # noqa: E402
from music21 import chord, stream  # noqa: E402


def _one_chord_score():
    """A one-part score holding one C major triad."""
    s = stream.Score()
    p = stream.Part()
    p.append(chord.Chord(["C4", "E4", "G4"], quarterLength=1.0))
    s.append(p)
    return s


class _NoKeyScore:
    """A score whose key analysis raises and whose chordified form holds no chord."""

    def analyze(self, what):
        raise RuntimeError("no key here")

    def chordify(self):
        class _Flat:
            def getElementsByClass(self, name):
                return []

        class _Chordified:
            def flatten(self):
                return _Flat()

        return _Chordified()


class _Parts:
    def __init__(self, n):
        self.parts = [object()] * n


class ProcessChoraleFailureTests(unittest.TestCase):

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.out = Path(self._tmp.name)
        # The export is skipped when the .xml exists, so no score is written.
        (self.out / "probe.xml").write_text("<x/>", encoding="utf-8")

    def test_failed_analysis_removes_a_stale_music21_json(self):
        stale = self.out / "probe.music21.json"
        stale.write_text('{"regions": [{"stale": true}]}', encoding="utf-8")
        failed = {"source": "probe", "regions": [], "error": "chordify failed"}
        with mock.patch.object(m21b, "analyze_chorale", return_value=failed), \
             redirect_stderr(io.StringIO()):
            result = m21b.process_chorale("bach/probe", self.out, score=object())
        self.assertIsNone(result)
        self.assertTrue((self.out / "probe.music21.FAILED.json").exists())
        self.assertFalse(stale.exists(),
                         "a .music21.json from an earlier run must not survive a failed analysis")

    def test_version_pin_is_enforced_where_the_file_is_written(self):
        good = {"source": "probe", "regions": []}
        with mock.patch.object(m21b.music21, "__version__", "0.0.0"), \
             mock.patch.object(m21b, "analyze_chorale", return_value=good), \
             redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as ctx:
                m21b.process_chorale("bach/probe", self.out, score=object())
        self.assertEqual(ctx.exception.code, 2)
        self.assertFalse((self.out / "probe.music21.json").exists())

    def test_version_mismatch_allowed_when_asked(self):
        good = {"source": "probe", "regions": []}
        with mock.patch.object(m21b.music21, "__version__", "0.0.0"), \
             mock.patch.object(m21b, "analyze_chorale", return_value=good), \
             redirect_stderr(io.StringIO()):
            result = m21b.process_chorale("bach/probe", self.out, score=object(),
                                          allow_version_mismatch=True)
        self.assertIsNotNone(result)
        self.assertTrue((self.out / "probe.music21.json").exists())


class AnalyzeChoraleFailureTests(unittest.TestCase):

    def test_key_analysis_failure_is_printed_and_recorded(self):
        err = io.StringIO()
        with redirect_stderr(err):
            analysis = m21b.analyze_chorale(_NoKeyScore(), "probe")
        self.assertIn("keyError", analysis)
        self.assertIn("no key here", analysis["keyError"])
        self.assertIn("key analysis failed", err.getvalue())

    def test_roman_numeral_failure_is_counted(self):
        err = io.StringIO()
        with mock.patch.object(m21b.roman, "romanNumeralFromChord",
                               side_effect=ValueError("no numeral")), \
             redirect_stderr(err):
            analysis = m21b.analyze_chorale(_one_chord_score(), "probe")
        self.assertEqual(len(analysis["regions"]), 1)
        self.assertEqual(analysis["regions"][0]["romanNumeral"], "?")
        self.assertEqual(analysis.get("romanNumeralErrors"), 1)
        self.assertIn("Roman numeral", err.getvalue())

    def test_success_writes_no_failure_fields(self):
        with redirect_stderr(io.StringIO()):
            analysis = m21b.analyze_chorale(_one_chord_score(), "probe")
        self.assertNotIn("keyError", analysis)
        self.assertNotIn("romanNumeralErrors", analysis)


class ChoraleFilterTests(unittest.TestCase):

    def test_reason_is_none_for_an_accepted_chorale(self):
        self.assertIsNone(m21b._chorale_reject_reason("bach/bwv66.6.mxl", _Parts(4)))
        self.assertTrue(m21b._is_bach_chorale("bach/bwv66.6.mxl", _Parts(4)))

    def test_filter_and_reason_agree(self):
        cases = [
            ("bach/other.mxl", _Parts(4), "no_bwv"),
            ("bach/bwv66.6-sc.mxl", _Parts(4), "variant_suffix"),
            ("bach/bwv846.mxl", _Parts(4), "non_chorale_bwv"),
            ("bach/bwv66.6.mxl", _Parts(3), "wrong_part_count_3"),
            ("bach/bwv66.6.mxl", object(), "part_count_error"),
        ]
        for path, score, reason in cases:
            with self.subTest(path=path, reason=reason):
                self.assertEqual(m21b._chorale_reject_reason(path, score), reason)
                self.assertFalse(m21b._is_bach_chorale(path, score))


if __name__ == "__main__":
    unittest.main()
