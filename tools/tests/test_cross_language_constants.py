#!/usr/bin/env python3
"""
test_cross_language_constants.py — the guard on every Python constant that VALUE-COPIES a C++ one.

OI-132(b) / DT-3. One measurement instrument holds a number that is really the production C++
value, restated in Python as a value copy:

  tools/music21_batch.TICKS_PER_QUARTER  copies MuseScore's `Constants::DIVISION`
      (src/engraving/types/constants.h)

A C++ constant cannot be imported, but it can be read: this file reads the value from the C++
source at run time (below), and tools/producer_key_modes.py reads the producer's key-mode
vocabulary from C++ source for every consumer. So the copy COULD be single-sourced the same
way — by its own module (tools/music21_batch.py), not here (fix plan run 6, pass 2's H-7.16-1).
While it remains a copy, this test is what keeps it honest: it PARSES the C++ declaration and
asserts the Python copy equals it — the same producer-parsing pattern the OI-155 mode-vocabulary
test and the OI-135 sync test use. A change to the C++ value turns this red instead of silently
mis-scaling every music21 alignment.

The test asserts AGREEMENT, not a particular number: if the production value legitimately moves,
the fix is to move the Python copy with it in the same commit — which is exactly the sync this
guard exists to force.

Run:
    cd C:\\s\\MS && python -m unittest discover -s tools/tests -p "test_*.py" -v
"""
from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

_THIS_DIR  = Path(__file__).resolve().parent
_TOOLS_DIR = _THIS_DIR.parent
_REPO_ROOT = _TOOLS_DIR.parent
sys.path.insert(0, str(_TOOLS_DIR))

import compare_analyses as cmp           # noqa: E402
import music21_batch as m21b             # noqa: E402

_ENGRAVING_CONSTANTS_H = _REPO_ROOT / "src" / "engraving" / "types" / "constants.h"
_JOINT_RENDER_CPP = _REPO_ROOT / "src" / "composing" / "analysis" / "joint" / "jointrender.cpp"


def _cpp_int_constant(header: Path, name: str) -> int:
    """A C++ integer constant, e.g. `constexpr static int DIVISION = 480;` -> 480."""
    text = header.read_text(encoding="utf-8")
    m = re.search(rf"\b{re.escape(name)}\s*=\s*(\d+)\s*;", text)
    if not m:
        raise AssertionError(f"could not find the constant `{name}` in {header}")
    return int(m.group(1))


def _emitted_quality_strings() -> set:
    """Every string jointOursQuality, which batch_analyze writes its "quality" field with, can put into a
    .ours.json — the OURS-side quality vocabulary the comparator must be able to normalise."""
    text = _JOINT_RENDER_CPP.read_text(encoding="utf-8")
    body = text.split("std::string jointOursQuality(const std::string& quality)\n{", 1)[1].split("\n}\n", 1)[0]
    out = {name for _, name in re.findall(r'\{\s*"([^"]+)",\s*"([^"]+)"\s*\}', body)}
    if not out:
        raise AssertionError(f"could not parse jointOursQuality()'s map in {_JOINT_RENDER_CPP}")
    out |= set(re.findall(r'std::string\("([^"]+)"\)', body))   # the name of every other kind
    return out


class TestCrossLanguageConstantCopies(unittest.TestCase):

    def test_ticks_per_quarter_matches_the_engraving_division(self):
        """music21 reports offsets in quarter notes; this factor puts them on the SAME tick grid
        our regions use. A disagreement with Constants::DIVISION mis-scales every music21-vs-ours
        tick alignment — and would do so silently, since both sides would still be self-consistent."""
        produced = _cpp_int_constant(_ENGRAVING_CONSTANTS_H, "DIVISION")
        self.assertEqual(
            m21b.TICKS_PER_QUARTER, produced,
            f"music21_batch.TICKS_PER_QUARTER = {m21b.TICKS_PER_QUARTER} but MuseScore's "
            f"Constants::DIVISION is {produced}. Sync the copy in the same commit.")


class TestQualityVocabularyIsComplete(unittest.TestCase):
    """OI-127(a): the comparator's quality map passes an unmapped string through unnormalised.
    That is safe only while it can normalise everything the producer emits — so the producer's
    own vocabulary is read here and required to be covered."""

    def test_every_emitted_quality_is_normalisable(self):
        emitted = _emitted_quality_strings()
        # "Unknown" is the name of every other kind — the no-quality marker, settled by _quality_matches
        # before normalisation, deliberately NOT a key in the map.
        self.assertIn("Unknown", emitted)
        for q in sorted(emitted - {"Unknown"}):
            with self.subTest(quality=q):
                self.assertIn(
                    q, cmp._QUALITY_NORMALISE,
                    f"batch_analyze can emit quality '{q}' but compare_analyses._QUALITY_NORMALISE "
                    f"has no entry for it — it would pass through unnormalised and could score a "
                    f"false quality (dis)agreement. Add it to the map.")

    def test_two_unknown_qualities_are_not_an_agreement(self):
        """Both sides saying 'I cannot name this' is two abstains, not a match (OI-127(a))."""
        r = lambda q: cmp.Region(  # noqa: E731
            measure_number=1, beat=1.0, start_tick=0, end_tick=480, duration=1.0,
            root_pc=0, quality=q, chord_symbol="x", roman_numeral="I", key="Cmaj",
            key_confidence=0.9, diatonic_to_key=True, alternatives=[],
            bass_pc=None, bass_is_root=None)
        self.assertFalse(cmp._quality_matches(r("Unknown"), r("Unknown")))
        self.assertTrue(cmp._quality_matches(r("Major"), r("Major")))


class TestUnresolvedRootIsNotAnAgreement(unittest.TestCase):
    """OI-127(b): the JSON schema spells 'no root' as -1, so two rootless regions would compare
    EQUAL and score a chord agreement — a false agreement that flatters the metric."""

    def _region(self, root_pc):
        return cmp.Region(
            measure_number=1, beat=1.0, start_tick=0, end_tick=480, duration=1.0,
            root_pc=root_pc, quality="Major", chord_symbol="x", roman_numeral="I",
            key="Cmaj", key_confidence=0.9, diatonic_to_key=True, alternatives=[],
            bass_pc=None, bass_is_root=None)

    def test_two_rootless_regions_do_not_match(self):
        self.assertFalse(cmp._roots_match(self._region(-1), self._region(-1)))
        self.assertFalse(cmp._chord_matches(self._region(-1), self._region(-1)))

    def test_a_rootless_region_never_matches_a_resolved_one(self):
        self.assertFalse(cmp._roots_match(self._region(-1), self._region(0)))
        self.assertFalse(cmp._roots_match(self._region(0), self._region(-1)))

    def test_resolved_roots_still_compare_normally(self):
        self.assertTrue(cmp._roots_match(self._region(7), self._region(7)))
        self.assertFalse(cmp._roots_match(self._region(7), self._region(9)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
