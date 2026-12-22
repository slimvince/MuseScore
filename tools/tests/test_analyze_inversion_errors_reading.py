#!/usr/bin/env python3
"""Run 6, piece K3: what analyze_inversion_errors.py analyzes, and what it says it skipped.

  * F-7.2-8: with no three-way case the two-way set (disagreement with music21 alone; music21 is
    never ground truth, M-S1) is not analyzed as errors.
  * F-7.2-11: `_infer_quality` reads the chord-symbol vocabulary of ChordSymbolFormatter
    (src/composing/analysis/chord/chordsymbolformatter.cpp, csfQualitySuffix and formatSymbol):
    a minor-major seventh, a suspended, augmented or power chord is not read as Major / Major7 /
    Dominant7, a half-diminished ninth is not read as Minor, and a 9/11/13 chord is read as its
    seventh family.
  * H-7.2-13: a region with no chordScoreMargin (the joint writer emits none) is not read as
    margin 0.0.
  * H-7.2-15 / H-7.2-16: a When in Rome load failure, a piece with no .music21.json and a piece
    that fails to load are printed and counted.
  * H-7.2-17: an unknown option is refused, not silently dropped.

Uses the hand-derived fixture tools/tests/fixtures/bir_corpus (README.md there) through the
unvalidated --ours-dir alias, so no corpus manifest is involved: beat 2 is the one three-way
bassIsRoot=true case (ours D, music21 G, When in Rome V in C).

Run:  python -m unittest discover -s tools/tests -p "test_analyze_inversion_errors_reading.py"
"""
from __future__ import annotations

import io
import json
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

_THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_THIS_DIR.parent))

import analyze_inversion_errors as aie  # noqa: E402

_FIX = _THIS_DIR / "fixtures"
_BIR = _FIX / "bir_corpus"


def _score(stem, score_root=None):
    return str(_FIX / "wir_placement" / "probe_one_bar_4_4.xml") if stem == "probe01" else None


def _wir(base, stem):
    return str(_BIR / "probe01.wir.txt") if stem == "probe01" else None


class _Corpus:
    """A scratch copy of the fixture's probe01 .ours.json and .music21.json."""

    def __init__(self, test: unittest.TestCase):
        tmp = tempfile.TemporaryDirectory()
        test.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        for name in ("probe01.ours.json", "probe01.music21.json"):
            shutil.copyfile(_BIR / name, self.dir / name)

    def drop_margins(self):
        p = self.dir / "probe01.ours.json"
        data = json.loads(p.read_text(encoding="utf-8"))
        for r in data["regions"]:
            r.pop("chordScoreMargin", None)
        p.write_text(json.dumps(data), encoding="utf-8")


def _main(args, *, wir=_wir, load=None):
    out, err = io.StringIO(), io.StringIO()
    patches = [mock.patch("dcml_parser.find_wir_file", side_effect=wir),
               mock.patch("dcml_parser.find_score_file", side_effect=_score),
               mock.patch.object(sys, "argv", ["analyze_inversion_errors.py", *args])]
    if load is not None:
        patches.append(mock.patch("dcml_parser.load_wir_regions", side_effect=load))
    with redirect_stdout(out), redirect_stderr(err):
        for p in patches:
            p.start()
        try:
            aie.main()
        finally:
            for p in reversed(patches):
                p.stop()
    return out.getvalue(), err.getvalue()


class TwoWayIsNotAnalyzedAsErrorsTests(unittest.TestCase):

    def test_three_way_case_is_analyzed(self):
        c = _Corpus(self)
        out, _ = _main(["--ours-dir", str(c.dir)])
        self.assertIn("DETAILED ANALYSIS", out)

    def test_no_three_way_case_is_not_analyzed_as_errors(self):
        c = _Corpus(self)
        out, _ = _main(["--ours-dir", str(c.dir)], wir=lambda b, s: None)
        self.assertNotIn("DETAILED ANALYSIS", out)


class MissingMarginTests(unittest.TestCase):

    def test_missing_margin_is_not_read_as_zero(self):
        c = _Corpus(self)
        c.drop_margins()
        out, _ = _main(["--ours-dir", str(c.dir)])
        self.assertIn("DETAILED ANALYSIS", out)
        self.assertIn("chordScoreMargin absent", out)
        self.assertNotIn("BLOCKER ANALYSIS", out)
        self.assertNotRegex(out, r"margin < 0\.25 .*\b1\b")


class SkipsAreReportedTests(unittest.TestCase):

    def test_wir_load_failure_is_reported(self):
        c = _Corpus(self)

        def boom(base, stem):
            raise ValueError("unreadable")

        out, err = _main(["--ours-dir", str(c.dir)], load=boom)
        self.assertRegex(out + err, r"When in Rome load failed\D*1")
        self.assertIn("probe01", err)

    def test_skip_counts_are_printed(self):
        c = _Corpus(self)
        # a piece with no .music21.json, and a piece whose .music21.json does not load
        shutil.copyfile(_BIR / "probe01.ours.json", c.dir / "probe02.ours.json")
        shutil.copyfile(_BIR / "probe01.ours.json", c.dir / "probe03.ours.json")
        (c.dir / "probe03.music21.json").write_text("{not json", encoding="utf-8")
        out, _ = _main(["--ours-dir", str(c.dir)])
        self.assertRegex(out, r"no \.music21\.json\D*1")
        self.assertRegex(out, r"failed to load\D*1")


class ParserTests(unittest.TestCase):

    def test_unknown_option_is_refused(self):
        c = _Corpus(self)
        with self.assertRaises(SystemExit) as ctx:
            _main(["--ours-dir", str(c.dir), "--corpus_dir", "x"])
        self.assertEqual(ctx.exception.code, 2)


class InferQualityTests(unittest.TestCase):

    CASES = {
        # plain triads and sevenths (unchanged readings)
        "C": "Major", "Cm": "Minor", "Cdim": "Diminished", "Cdim7": "Diminished7",
        "Cm7b5": "HalfDiminished", "C7": "Dominant7", "Cm7": "Minor7", "CMaj7": "Major7",
        "Cmaj7": "Major7", "G/B": "Major", "Cø7": "HalfDiminished",
        # added-tone chords keep their triad
        "C6": "Major", "Cm6": "Minor", "Cadd9": "Major", "Cmadd9": "Minor", "C69": "Major",
        "Cm69": "Minor",
        # extended chords read as their seventh family
        "C9": "Dominant7", "C13": "Dominant7", "C7b9": "Dominant7", "Cm9": "Minor7",
        "Cm11": "Minor7", "CMaj9": "Major7", "CMaj13": "Major7", "Cm9b5": "HalfDiminished",
        # the readings the landing got wrong
        "CmMaj7": "MinorMajor7", "CmMaj9": "MinorMajor7", "C+": "Augmented",
        "C7#5": "Augmented7", "C9#5": "Augmented7", "CMaj7#5": "AugmentedMajor7",
        "Csus": "Suspended4", "Csus2": "Suspended2", "C7sus": "Suspended4",
        "CMaj7sus": "Suspended4", "C5": "Power", "C(no 3)": "",
    }

    def test_readings(self):
        for sym, quality in self.CASES.items():
            with self.subTest(sym=sym):
                self.assertEqual(aie._infer_quality(sym), quality)


if __name__ == "__main__":
    unittest.main()
