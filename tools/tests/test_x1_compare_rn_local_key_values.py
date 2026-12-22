#!/usr/bin/env python3
"""Run 7 of the fix plan, piece X1, patch X1-4: the values M-S27 (b) and (d) put beside the local-key
share have one home in compare_rn (findings H-7.12-33, H-7.8-26).

  * key_tonic_verdict / key_mode_verdict — M-S27 (b): the tonic alone and the mode alone, on the graded
    identity the key columns use (our key through _our_key_ident, the annotation's through
    _dcml_key_tonic; tonics as pitch classes), in a8's four key buckets.
  * constant_local_key_reference — M-S27 (d): the annotation's own local key that covers the most graded
    duration, and the duration it would agree on if held over the piece.

Fails on the code before X1-4 (the functions do not exist); passes after.  Every expected value is
derived by hand in the comment beside it.

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_x1_compare_rn_local_key_values.py" -v
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

_THIS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(_THIS_DIR.parent))

import compare_rn as crn              # noqa: E402


class TonicAndModeAlone(unittest.TestCase):

    def test_same_tonic_other_mode(self):
        # C major against c minor: tonic C = C (agree), major != minor (disagree).
        self.assertEqual(crn.key_tonic_verdict("Cmaj", "c"), "agree")
        self.assertEqual(crn.key_mode_verdict("Cmaj", "c"), "disagree")

    def test_other_tonic_same_mode(self):
        # A minor against c minor: tonic A != C (disagree), minor = minor (agree).
        self.assertEqual(crn.key_tonic_verdict("Amin", "c"), "disagree")
        self.assertEqual(crn.key_mode_verdict("Amin", "c"), "agree")

    def test_enharmonic_tonics_count_as_one(self):
        # F# major against Gb major: pitch class 6 both sides.
        self.assertEqual(crn.key_tonic_verdict("F#maj", "Gb"), "agree")
        self.assertEqual(crn.key_mode_verdict("F#maj", "Gb"), "agree")

    def test_church_mode_reads_its_parent_signature(self):
        # D Dorian is graded (D, minor) by _mode_class: against d minor both agree, against D major
        # the tonic agrees and the mode does not.
        self.assertEqual(crn.key_tonic_verdict("DDor", "d"), "agree")
        self.assertEqual(crn.key_mode_verdict("DDor", "d"), "agree")
        self.assertEqual(crn.key_mode_verdict("DDor", "D"), "disagree")

    def test_dominant_family_mode_reads_its_parent_collection(self):
        # C# Phrygian dominant reduces to F# minor (OI-132): against f# minor both agree.
        self.assertEqual(crn.key_tonic_verdict("C#PhrygDom", "f#"), "agree")
        self.assertEqual(crn.key_mode_verdict("C#PhrygDom", "f#"), "agree")

    def test_our_key_abstains(self):
        # An empty key and a mode outside the producer's vocabulary both abstain (OI-155).
        for ours in ("", None, "CFoo"):
            with self.subTest(ours=ours):
                self.assertEqual(crn.key_tonic_verdict(ours, "C"), "keyfail")
                self.assertEqual(crn.key_mode_verdict(ours, "C"), "keyfail")

    def test_annotation_key_does_not_parse(self):
        for theirs in (None, "", "H"):
            with self.subTest(theirs=theirs):
                self.assertEqual(crn.key_tonic_verdict("Cmaj", theirs), "dcml_keyfail")
                self.assertEqual(crn.key_mode_verdict("Cmaj", theirs), "dcml_keyfail")


class ConstantKeyReferenceValue(unittest.TestCase):

    def test_longest_key_and_its_duration(self):
        # a minor 100, C major 300: C major covers the most; 300 of 400.
        r = crn.constant_local_key_reference([(100, "a"), (300, "C")])
        self.assertEqual((r.key, r.agree_dur, r.graded_dur), ((0, True), 300, 400))

    def test_unparsed_key_stays_in_the_graded_duration(self):
        # C 480 + G 960 + C 480 + unparsed 240: C and G tie at 960; C (0, True) comes first in
        # (tonic_pc, is_major) order; graded 2160.
        r = crn.constant_local_key_reference([(480, "C"), (960, "G"), (480, "C"), (240, None)])
        self.assertEqual((r.key, r.agree_dur, r.graded_dur), ((0, True), 960, 2160))

    def test_enharmonic_spellings_are_one_key(self):
        # F# 100 + Gb 100 = pitch class 6 major, 200; C 150.
        r = crn.constant_local_key_reference([(100, "F#"), (100, "Gb"), (150, "C")])
        self.assertEqual((r.key, r.agree_dur, r.graded_dur), ((6, True), 200, 350))

    def test_major_and_minor_on_one_tonic_are_two_keys(self):
        # C 100, c 150: c minor (0, False) covers more.
        r = crn.constant_local_key_reference([(100, "C"), (150, "c")])
        self.assertEqual((r.key, r.agree_dur, r.graded_dur), ((0, False), 150, 250))

    def test_no_key_parses(self):
        r = crn.constant_local_key_reference([(100, None)])
        self.assertEqual((r.key, r.agree_dur, r.graded_dur), (None, 0, 100))
        r = crn.constant_local_key_reference([])
        self.assertEqual((r.key, r.agree_dur, r.graded_dur), (None, 0, 0))


if __name__ == "__main__":
    unittest.main()
