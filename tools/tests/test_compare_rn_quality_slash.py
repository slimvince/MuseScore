#!/usr/bin/env python3
"""
test_compare_rn_quality_slash.py — pins compare_rn.extract_quality on numerals whose
suffix carries a slash (fix plan run 1, piece M3; the fix lists' row M3).

Before the fix, extract_quality cut the suffix at its first slash, so When in Rome's
slashed figures ('V6/5', 'V4/3', 'V4/2') read as triads and its half-diminished sign
'/o' ('vii/o7', 'ii/o65') was lost.  The fix cuts only at a slash that begins an applied
target (a slash followed by an optional accidental and a Roman numeral), reads the slashed
figures '6/5', '4/3', '4/2' as '65', '43', '42', and reads '/o' as 'ø'.  Forms with no
slash keep their tokens, pinned below by hand from the token rules in extract_quality.

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_compare_rn_quality_slash.py" -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

_THIS_DIR  = Path(__file__).resolve().parent
_TOOLS_DIR = _THIS_DIR.parent
sys.path.insert(0, str(_TOOLS_DIR))

import compare_analyses as cmp        # noqa: E402
import compare_rn as crn              # noqa: E402
import dcml_parser as dcml            # noqa: E402


def _q(rn: str) -> str:
    return crn.extract_quality(crn.normalise_rn(rn))


class TestSlashFigures(unittest.TestCase):
    """The brief's pinned tokens (each would fail on the code before the fix where marked)."""

    def test_brief_tokens(self):
        cases = {
            "V6/5":     "Dom7",      # was Maj  (cut to '6')
            "V4/3":     "Dom7",      # was Maj  (cut to '4')
            "V4/2":     "Dom7",      # was Maj  (cut to '4')
            "vii/o7":   "HalfDim7",  # was Min  (cut to '')
            "ii/o65":   "HalfDim7",  # was Min  (cut to '')
            "V7/V":     "Dom7",      # unchanged: applied target dropped
            "viio7/ii": "Dim7",      # unchanged: applied target dropped
        }
        for rn, want in cases.items():
            with self.subTest(rn=rn):
                self.assertEqual(_q(rn), want)

    def test_when_in_rome_spellings(self):
        # Spellings read in the When in Rome chorale files (tools/dcml/when_in_rome).
        cases = {
            "vi6/5":      "Min7",      # was Min
            "ii6/5":      "Min7",      # was Min
            "IV6/5":      "Dom7",      # was Maj (upper case + seventh figure = Dom7, as for 'IV65')
            "ii/o6/5":    "HalfDim7",  # was Min
            "ii/o4/3":    "HalfDim7",  # was Min
            "ii/o2":      "HalfDim7",  # was Min
            "vii/o6/5":   "HalfDim7",  # was Min
            "vii/o":      "HalfDim",   # was Min
            "I6/4":       "Maj",       # unchanged (triad either way; '6/4' is not joined)
            "i6/4":       "Min",       # unchanged
            "ii7/5/4":    "Min7",      # unchanged: only '6/5', '4/3', '4/2' are joined
            "V6/5[b9]":   "Dom7",      # was Maj
            "V6/5/N":     "Dom7",      # was Maj ('/N' is not a Roman-numeral target; cut after '65')
        }
        for rn, want in cases.items():
            with self.subTest(rn=rn):
                self.assertEqual(_q(rn), want)

    def test_applied_targets_with_slashed_figures(self):
        cases = {
            "V6/5/V":      "Dom7",      # was Maj
            "V4/3/vi":     "Dom7",      # was Maj
            "vii/o7/V":    "HalfDim7",  # was Min
            "viio6/5/V":   "Dim7",      # was Dim  (cut to 'o6')
            "V7/bVI":      "Dom7",      # unchanged: accidental before the target
            "V/#iv":       "Maj",       # unchanged
            "V/V/V":       "Maj",       # unchanged: every target level dropped
            "V7/V/V":      "Dom7",      # unchanged
            "viio7/V":     "Dim7",      # unchanged
        }
        for rn, want in cases.items():
            with self.subTest(rn=rn):
                self.assertEqual(_q(rn), want)

    def test_dcml_half_dim_with_target(self):
        # DCML's '%' is normalised to 'ø' by normalise_rn; its targets never carry figures.
        self.assertEqual(_q("vii%7/V"), "HalfDim7")
        self.assertEqual(_q("ii%65"), "HalfDim7")


class TestNoSlashUnchanged(unittest.TestCase):
    """Forms with no slash keep today's tokens (derived by hand from extract_quality)."""

    def test_no_slash_tokens(self):
        cases = {
            "I": "Maj", "i": "Min", "V": "Maj", "v": "Min",
            "I6": "Maj", "I64": "Maj", "IV6": "Maj", "iv64": "Min",
            "V7": "Dom7", "V65": "Dom7", "V43": "Dom7", "V42": "Dom7", "V2": "Dom7",
            "vi65": "Min7", "ii7": "Min7",
            "IVM7": "Maj7", "ivM7": "MinMaj7",
            "viio6": "Dim", "viio7": "Dim7", "iio65": "Dim7", "vii°7": "Dim7", "vii°": "Dim",
            "viiø7": "HalfDim7", "viø7": "HalfDim7",
            "III+": "Aug", "IV+6": "Aug", "III+7": "Aug7",
            "bII6": "Maj", "#ivo7": "Dim7",
            "Ger65": "?", "N6": "?", "It6": "?", "It": "?", "It6/ii": "?",
        }
        for rn, want in cases.items():
            with self.subTest(rn=rn):
                self.assertEqual(_q(rn), want)


def _R(root_pc, rn):
    return cmp.Region(
        measure_number=1, beat=1.0, start_tick=0, end_tick=480,
        duration=1.0, root_pc=root_pc, quality="Major", chord_symbol="x",
        roman_numeral=rn, key="C major", key_confidence=0.9, diatonic_to_key=True,
        alternatives=[], bass_pc=None, bass_is_root=None,
    )


def _D(root_pc, chord):
    return dcml.DcmlRegion(
        measure_number=1, beat=1.0, global_key="C", local_key="C",
        chord_symbol=chord, roman_numeral=chord, root_pc=root_pc,
    )


class TestClassifyPairSplit(unittest.TestCase):
    """classify_pair (the a8 grid) uses extract_quality only when the roots agree and the
    degree case differs: key_disagree iff the coarse tokens agree."""

    def test_half_dim_slash_moves_to_key_disagree(self):
        # Ours 'IIø7' (HalfDim7) against When in Rome 'ii/o7': before the fix the GT read
        # 'Min' (quality_disagree); now 'HalfDim7' on both sides (key_disagree).
        self.assertEqual(crn.classify_pair(_R(2, "IIø7"), _D(2, "ii/o7")).category,
                         "key_disagree")

    def test_slash_figure_stays_quality_disagree(self):
        # Ours 'v7' (Min7) against 'V6/5' (Dom7 now, Maj before): a quality difference
        # either way.
        self.assertEqual(crn.classify_pair(_R(7, "v7"), _D(7, "V6/5")).category,
                         "quality_disagree")

    def test_half_dim_slashed_figure_moves_to_key_disagree(self):
        # Ours 'VIø65' (HalfDim7) against 'vi/o6/5': before the fix the GT read 'Min'
        # (quality_disagree); now 'HalfDim7' on both sides (key_disagree).
        self.assertEqual(crn.classify_pair(_R(9, "VIø65"), _D(9, "vi/o6/5")).category,
                         "key_disagree")


if __name__ == "__main__":
    unittest.main()
