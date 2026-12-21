#!/usr/bin/env python3
"""
test_compare_analyses_rn_base.py — pins the degree token that
`tools/compare_analyses.py` reads from a Roman numeral with `_RN_BASE_PATTERN`,
through its two readers `_rn_base` (case collapsed, for the music21 leg's
`_rn_matches` and so `classify`) and `_rn_base_cased` (case kept, for the DCML
legs' `rn_agree`).

Fix plan run 1, piece M2 (finding H-7.9-3): the pattern tried `I{1,3}` first, so
`IV`, `iv`, `#iv` and `It6` were read as `I`, `i`, `#i` and `I`.  The degrees are
now tried longest first (VII, VI, IV, V, III, II, I) and the augmented sixths and
N stay their own tokens.  Every expected value below is written by hand from the
numeral's spelling: the optional accidental, then the degree, with the figures,
quality signs and applied target dropped.

Self-contained (no data files).

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_compare_analyses_rn_base -v
or:
    cd C:\\s\\MS && python tools/tests/test_compare_analyses_rn_base.py
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

_THIS_DIR  = Path(__file__).resolve().parent
_TOOLS_DIR = _THIS_DIR.parent
sys.path.insert(0, str(_TOOLS_DIR))

import compare_analyses as cmp        # noqa: E402


# (numeral, expected _rn_base_cased, expected _rn_base)
_DEGREES = ["I", "II", "III", "IV", "V", "VI", "VII"]

_CASES = [
    # figures
    ("IV6",    "IV",   "IV"),
    ("iv64",   "iv",   "IV"),
    ("IV7",    "IV",   "IV"),
    ("viio7",  "vii",  "VII"),
    ("vii%7",  "vii",  "VII"),
    ("V65",    "V",    "V"),
    ("V7",     "V",    "V"),
    ("I64",    "I",    "I"),
    ("ii65",   "ii",   "II"),
    ("iii6",   "iii",  "III"),
    ("VI6",    "VI",   "VI"),
    ("vi7",    "vi",   "VI"),
    ("VII7",   "VII",  "VII"),
    ("IVM7",   "IV",   "IV"),
    ("Iadd6",  "I",    "I"),
    # accidentals
    ("bVI",    "bVI",  "BVI"),
    ("#iv",    "#iv",  "#IV"),
    ("#iv65",  "#iv",  "#IV"),
    ("bII6",   "bII",  "BII"),
    ("bIII",   "bIII", "BIII"),
    ("bVII",   "bVII", "BVII"),
    ("#viio7", "#vii", "#VII"),
    ("#vi",    "#vi",  "#VI"),
    # applied forms: the primary numeral's degree, the target dropped
    ("V/IV",   "V",    "V"),
    ("V7/IV",  "V",    "V"),
    ("IV/IV",  "IV",   "IV"),
    ("iv/V",   "iv",   "IV"),
    ("viio7/V", "vii", "VII"),
    ("V/vi",   "V",    "V"),
    # augmented sixths and the Neapolitan: their own tokens
    ("It6",    "It",   "IT"),
    ("It",     "It",   "IT"),
    ("Ger65",  "Ger",  "GER"),
    ("Ger6",   "Ger",  "GER"),
    ("Fr43",   "Fr",   "FR"),
    ("Fr6",    "Fr",   "FR"),
    ("N6",     "N",    "N"),
    ("N",      "N",    "N"),
]


class RnBaseDegreeGrid(unittest.TestCase):
    """Each degree, each case, bare and with each accidental."""

    def test_bare_degrees_each_case(self):
        for deg in _DEGREES:
            for numeral in (deg, deg.lower()):
                with self.subTest(numeral=numeral):
                    self.assertEqual(cmp._rn_base_cased(numeral), numeral)
                    self.assertEqual(cmp._rn_base(numeral), deg)

    def test_degrees_with_accidentals_each_case(self):
        for acc in ("#", "b"):
            for deg in _DEGREES:
                for d in (deg, deg.lower()):
                    numeral = acc + d
                    with self.subTest(numeral=numeral):
                        self.assertEqual(cmp._rn_base_cased(numeral), numeral)
                        self.assertEqual(cmp._rn_base(numeral), numeral.upper())

    def test_degrees_with_figures_each_case(self):
        for fig in ("6", "64", "7", "65", "43", "42", "o7", "%7", "+"):
            for deg in _DEGREES:
                for d in (deg, deg.lower()):
                    numeral = d + fig
                    with self.subTest(numeral=numeral):
                        self.assertEqual(cmp._rn_base_cased(numeral), d)
                        self.assertEqual(cmp._rn_base(numeral), deg)

    def test_seven_degrees_are_seven_distinct_tokens(self):
        bases = {cmp._rn_base(d) for d in _DEGREES}
        self.assertEqual(len(bases), 7)
        cased = {cmp._rn_base_cased(d) for d in _DEGREES + [d.lower() for d in _DEGREES]}
        self.assertEqual(len(cased), 14)


class RnBaseNamedCases(unittest.TestCase):
    """The named forms: figures, accidentals, applied forms, It6, Ger65, N6."""

    def test_named_cases(self):
        for numeral, cased, upper in _CASES:
            with self.subTest(numeral=numeral):
                self.assertEqual(cmp._rn_base_cased(numeral), cased)
                self.assertEqual(cmp._rn_base(numeral), upper)

    def test_surrounding_whitespace_is_stripped(self):
        self.assertEqual(cmp._rn_base_cased("  IV6 "), "IV")
        self.assertEqual(cmp._rn_base(" iv "), "IV")

    def test_empty_and_unparseable_unchanged(self):
        # Pinned as before this fix (not M2's subject; finding H-7.9-6 is about it).
        self.assertEqual(cmp._rn_base_cased(""), "")
        self.assertEqual(cmp._rn_base_cased("   "), "")
        self.assertEqual(cmp._rn_base_cased("bbVII"), "bbVII")
        self.assertEqual(cmp._rn_base("bbVII"), "BBVII")
        self.assertEqual(cmp._rn_base_cased("x"), "x")


def _region(root_pc, rn, key="C major"):
    return cmp.Region(
        measure_number=1, beat=1.0, start_tick=0, end_tick=480,
        duration=1.0, root_pc=root_pc, quality="Major", chord_symbol="x",
        roman_numeral=rn, key=key, key_confidence=0.9, diatonic_to_key=True,
        alternatives=[], bass_pc=None, bass_is_root=None,
    )


class ClassifyReadsTheDegree(unittest.TestCase):
    """`classify` (through `_rn_matches`) no longer counts IV against I as agreement."""

    def test_iv_against_i_is_not_full_agree(self):
        # Root C, major, in both: ours "IV" in G major, theirs "I" in C major.
        c = cmp.classify(_region(0, "IV", key="G major"), _region(0, "I", key="C major"))
        self.assertEqual(c.category, "chord_agree_key_differs")

    def test_iv_against_i_same_tonic_is_rn_differs(self):
        c = cmp.classify(_region(0, "IV"), _region(0, "I"))
        self.assertEqual(c.category, "chord_agree_rn_differs")

    def test_it6_against_i_is_not_full_agree(self):
        c = cmp.classify(_region(8, "It6"), _region(8, "I"))
        self.assertEqual(c.category, "chord_agree_rn_differs")

    def test_same_degree_other_figures_is_full_agree(self):
        c = cmp.classify(_region(5, "IV6"), _region(5, "iv64"))
        self.assertEqual(c.category, "full_agree")


if __name__ == "__main__":
    unittest.main()
