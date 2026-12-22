#!/usr/bin/env python3
"""
test_compare_analyses_guards.py — run 6 of the fix plan, piece K2, patch K2-1.

Pins the guards and single sources added to tools/compare_analyses.py:
  * H-7.9-32  align_dcml_regions refuses a mode it does not know (it used to run beat-snap);
  * H-7.9-10  near_agree refuses an alternative the full-agreement path would refuse
              (an unresolved root, an Unknown quality);
  * H-7.9-11  an alternative entry without rootPitchClass / quality raises (the batch tool's
              output-schema floor, BUILD_AND_TEST.md) instead of reading as -99 / "";
  * H-7.9-2   a region with no bass is counted as no_bass, not bass_not_root;
  * H-7.9-24  the last-resort extrapolation branch (EXTRAPOLATION_BEATS_PER_MEASURE) is driven;
  * H-7.9-29  the one largest-overlap search keeps the first span reaching the maximum.

The first four fail on the code before the patch; the last two pin behavior the patch keeps.

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_compare_analyses_guards.py" -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import compare_analyses as cmp        # noqa: E402
import dcml_parser as dcml            # noqa: E402


def _r(root_pc, quality="Major", *, start=0, end=480, alternatives=None,
       bass_pc=None, bass_is_root=None):
    return cmp.Region(
        measure_number=1, beat=1.0, start_tick=start, end_tick=end, duration=1.0,
        root_pc=root_pc, quality=quality, chord_symbol="x", roman_numeral="I",
        key="C major", key_confidence=0.9, diatonic_to_key=True,
        alternatives=alternatives or [], bass_pc=bass_pc, bass_is_root=bass_is_root,
    )


class UnknownMatchModeRaises(unittest.TestCase):
    """H-7.9-32: a misspelled mode used to yield beat-snap numbers silently."""

    def test_unknown_mode_raises(self):
        ours = [_r(0)]
        gt = [dcml.DcmlRegion(measure_number=1, beat=1.0, global_key="C", local_key="C",
                              chord_symbol="I", roman_numeral="I", root_pc=0)]
        with self.assertRaises(ValueError):
            cmp.align_dcml_regions(ours, gt, mode="time_overlap")

    def test_known_modes_still_run(self):
        ours = [_r(0)]
        gt = [dcml.DcmlRegion(measure_number=1, beat=1.0, global_key="C", local_key="C",
                              chord_symbol="I", roman_numeral="I", root_pc=0)]
        for mode in ("time-overlap", "beat-snap"):
            with self.subTest(mode=mode):
                self.assertEqual(len(cmp.align_dcml_regions(ours, gt, mode=mode)), 1)


class NearAgreeUsesTheFullAgreementGuards(unittest.TestCase):
    """H-7.9-10: near_agree no longer credits a pair the full-agreement path refuses."""

    def test_unresolved_alternative_root_is_not_near_agree(self):
        ours = _r(0, alternatives=[{"rootPitchClass": -1, "quality": "Major"}])
        theirs = _r(-1)
        self.assertEqual(cmp.classify(ours, theirs).category, "chord_disagree")

    def test_unknown_alternative_quality_is_not_near_agree(self):
        ours = _r(0, alternatives=[{"rootPitchClass": 7, "quality": "Unknown"}])
        theirs = _r(7, quality="Unknown")
        self.assertEqual(cmp.classify(ours, theirs).category, "chord_disagree")

    def test_resolved_alternative_still_near_agree(self):
        ours = _r(0, alternatives=[{"rootPitchClass": 7, "quality": "Major"}])
        self.assertEqual(cmp.classify(ours, _r(7)).category, "near_agree")


class AlternativeBelowTheSchemaFloorRaises(unittest.TestCase):
    """H-7.9-11: a missing field used to turn every near_agree into chord_disagree silently."""

    def test_missing_root_raises(self):
        ours = _r(0, alternatives=[{"quality": "Major"}])
        with self.assertRaises(ValueError):
            cmp.classify(ours, _r(7))

    def test_missing_quality_raises(self):
        ours = _r(0, alternatives=[{"rootPitchClass": 7}])
        with self.assertRaises(ValueError):
            cmp.classify(ours, _r(7))


class NoBassIsCountedApart(unittest.TestCase):
    """H-7.9-2: bassIsRoot false with no bass is not a bass-not-root case."""

    def _cr(self, bass_pc, bass_is_root):
        cr = cmp.ComparedRegion(ours=_r(0, bass_pc=bass_pc, bass_is_root=bass_is_root),
                                theirs=_r(7), category="chord_disagree")
        cr.three_way_cat = "music21_dcml_agree"
        return cr

    def test_three_counts(self):
        bd = cmp.bass_is_root_breakdown([
            self._cr(0, True),        # bass is the root
            self._cr(4, False),       # bass differs from the root
            self._cr(None, False),    # no bass (field absent)
            self._cr(-1, False),      # no bass (the -1 sentinel)
        ])["music21_dcml_agree"]
        self.assertEqual((bd["bass_is_root"], bd["bass_not_root"], bd["no_bass"]), (1, 1, 2))


class LastResortExtrapolationBranch(unittest.TestCase):
    """H-7.9-24: with one anchored measure no measure length is derivable, so the onset is
    extrapolated on EXTRAPOLATION_BEATS_PER_MEASURE beats of `tpb` ticks (its 4/4 assumption)."""

    def test_single_anchor_uses_the_constant(self):
        tpb = 480.0
        anchors = {1: 0}
        self.assertIsNone(cmp._derive_ticks_per_measure(anchors))
        want = int(round(0 + (3 - 1) * cmp.EXTRAPOLATION_BEATS_PER_MEASURE * tpb + (2.0 - 1) * tpb))
        self.assertEqual(cmp._dcml_tick_for(3, 2.0, anchors, tpb), want)
        self.assertEqual(want, 4320)


class OneLargestOverlapSearch(unittest.TestCase):
    """H-7.9-29: the three searches share one rule — the first span reaching the maximum wins."""

    def test_tie_keeps_first(self):
        idx, ov = cmp._largest_overlap(0, 100, [(0, 50), (50, 100)])
        self.assertEqual((idx, ov), (0, 50))

    def test_empty_and_unresolved_spans_never_chosen(self):
        self.assertEqual(cmp._largest_overlap(0, 100, [(-1, -1), (40, 40)]), (None, 0))

    def test_align_regions_tie_keeps_first(self):
        theirs = [_r(1, start=0, end=50), _r(2, start=50, end=100)]
        self.assertEqual(cmp.align_regions([_r(0, start=0, end=100)], theirs)[0][1].root_pc, 1)


if __name__ == "__main__":
    unittest.main()
