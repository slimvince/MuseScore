#!/usr/bin/env python3
"""
test_compare_rn_notation_equivalence.py — run 7 of the fix plan, piece S, patch S-2 (the spelling part
of run 6's K2-5).

classify_pair's exact test compares two labels in the one notation the standards make equivalent
(M-S23 (a)): '/o' = 'ø' and slashes between figures optional (the When in Rome guide, lines 54, 90,
113), '42' = '2' (music21's reading), '°' = 'o', bracketed notes and a ninth not components
(M-S24 (e), M-S41 (c), (d)).  Before, ours 'iiø6/5' against When in Rome 'ii/o6/5' was 'partial'.
The "now exact" pairs fail on the code before the patch; the "still partial" pairs pass both ways
(they guard that a real difference is not made equal).

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_compare_rn_notation_equivalence.py" -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

_THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_THIS_DIR.parent))

import compare_analyses as cmp        # noqa: E402
import compare_rn as crn              # noqa: E402
import dcml_parser as dcml            # noqa: E402


def _R(root_pc, rn):
    return cmp.Region(
        measure_number=1, beat=1.0, start_tick=0, end_tick=480, duration=1.0,
        root_pc=root_pc, quality="Major", chord_symbol="x", roman_numeral=rn,
        key="Cmaj", key_confidence=0.9, diatonic_to_key=True, alternatives=[],
    )


def _D(root_pc, chord):
    return dcml.DcmlRegion(measure_number=1, beat=1.0, global_key="C", local_key="C",
                           chord_symbol=chord, roman_numeral=chord, root_pc=root_pc)


class NowExact(unittest.TestCase):

    def test_equivalent_notation_is_exact(self):
        pairs = [
            (2, "iiø6/5", "ii/o6/5"),     # '/o' = 'ø'
            (2, "iiø6/5", "ii%65"),       # DCML '%' (already 'ø') and joined figure
            (7, "V6/5", "V65"),           # slash between figures optional
            (7, "V4/2", "V2"),            # '42' = '2'
            (7, "V4/2/IV", "V2/IV"),      # with an applied target
            (11, "viio6/4", "viio64"),
            (11, "vii°7", "viio7"),       # '°' = 'o'
            (7, "V7", "V9"),              # a ninth is not a component (M-S41 (d))
            (7, "V7", "V7[b9]"),          # nor a bracketed note (M-S41 (c))
        ]
        for root, ours, gt in pairs:
            with self.subTest(ours=ours, gt=gt):
                self.assertEqual(crn.classify_pair(_R(root, ours), _D(root, gt)).category,
                                 "exact")


class StillPartial(unittest.TestCase):

    def test_real_differences_stay_partial(self):
        pairs = [
            (0, "I", "I6"),               # inversion
            (7, "V7", "V"),               # seventh against triad (M-S41 (a))
            (7, "V6/5", "V4/3"),          # inversion of the seventh chord
            (2, "V/V", "V"),              # applied target against none (M-S24 (d))
            (5, "IV7", "IVmaj7"),         # '7' against 'maj7': not made equivalent (see code)
        ]
        for root, ours, gt in pairs:
            with self.subTest(ours=ours, gt=gt):
                self.assertEqual(crn.classify_pair(_R(root, ours), _D(root, gt)).category,
                                 "partial")


if __name__ == "__main__":
    unittest.main()
