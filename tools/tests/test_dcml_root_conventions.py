#!/usr/bin/env python3
"""
test_dcml_root_conventions.py — the two Roman-numeral rooting conventions of
tools/dcml_parser.py (fix plan run 1, piece M1; the fix lists' row M1,
records/cowork/fix_plan/fix_lists_groups1_2_2026_12_21.md).

* DCML (the TSV corpora): ms3 2.7.1's ``roman_numeral2semitones`` rule, written out
  below as ``ms3_semitones``: the degree's semitones from the major table or, in a
  minor key, the natural-minor table, whatever the numeral's case, plus one per '#'
  and minus one per 'b', any number of them.  Checked over every degree x case x
  accidental (none, #, b, ##, bb) x the 24 keys, for the numeral and for the key
  resolver, and on applied numerals in minor (one level, as the parser resolves them).
* RomanText (When in Rome): pinned to the values of the code before M1 (the counter
  commit dce4ea8f40), ``None`` included, over the same grid.  The values were read
  from that code over all 24 keys and found transposition-invariant, so each is
  written once per mode as semitones above the tonic.  Where music21 imports, the
  RomanText root is also checked equal to music21's for plain numerals with at most
  one accidental and no quality sign.

No data files: the parser-path checks write their TSV / rntxt input to a temporary
folder.

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_dcml_root_conventions.py" -v
"""

from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import dcml_parser as dp  # noqa: E402

DCML = dp.CONVENTION_DCML
RT = dp.CONVENTION_ROMANTEXT

DEGREES = ["I", "II", "III", "IV", "V", "VI", "VII"]
ACCIDENTALS = ["", "#", "b", "##", "bb"]
# The 24 keys: 12 tonics, major (upper case) and minor (lower case).
TONICS = {"C": 0, "C#": 1, "D": 2, "Eb": 3, "E": 4, "F": 5,
          "F#": 6, "G": 7, "Ab": 8, "A": 9, "Bb": 10, "B": 11}
KEYS = [(name, pc, False) for name, pc in TONICS.items()] + \
       [(name.lower(), pc, True) for name, pc in TONICS.items()]


# ── The ms3 rule, written out (ms3 2.7.1 roman_numeral2semitones) ────────────
_MS3_MAJOR = {"I": 0, "II": 2, "III": 4, "IV": 5, "V": 7, "VI": 9, "VII": 11}
_MS3_MINOR = {"I": 0, "II": 2, "III": 3, "IV": 5, "V": 7, "VI": 8, "VII": 10}


def ms3_semitones(accidentals: str, degree: str, minor: bool) -> int:
    table = _MS3_MINOR if minor else _MS3_MAJOR
    return table[degree.upper()] + accidentals.count("#") - accidentals.count("b")


def numeral(acc: str, degree: str, lower: bool) -> str:
    return acc + (degree.lower() if lower else degree)


# ── The RomanText pins (the code at the counter commit dce4ea8f40) ──────────
# Semitones above the tonic, per degree: (upper case, lower case), each a tuple over
# the accidentals ("", "#", "b", "##", "bb").  None = no root (today's reading of
# two accidentals).
_N = None
RT_ROOT_PINS = {
    False: {  # major keys
        "I":   ((0, 1, 11, _N, _N), (0, 1, 11, _N, _N)),
        "II":  ((2, 3, 1, _N, _N), (2, 3, 1, _N, _N)),
        "III": ((4, 5, 3, _N, _N), (4, 5, 3, _N, _N)),
        "IV":  ((5, 6, 4, _N, _N), (5, 6, 4, _N, _N)),
        "V":   ((7, 8, 6, _N, _N), (7, 8, 6, _N, _N)),
        "VI":  ((9, 10, 8, _N, _N), (9, 10, 8, _N, _N)),
        "VII": ((11, 0, 10, _N, _N), (11, 0, 10, _N, _N)),
    },
    True: {  # minor keys: lower-case vi / vii a semitone above upper-case VI / VII
        "I":   ((0, 1, 11, _N, _N), (0, 1, 11, _N, _N)),
        "II":  ((2, 3, 1, _N, _N), (2, 3, 1, _N, _N)),
        "III": ((3, 4, 2, _N, _N), (3, 4, 2, _N, _N)),
        "IV":  ((5, 6, 4, _N, _N), (5, 6, 4, _N, _N)),
        "V":   ((7, 8, 6, _N, _N), (7, 8, 6, _N, _N)),
        "VI":  ((8, 9, 7, _N, _N), (9, 10, 8, _N, _N)),
        "VII": ((10, 11, 9, _N, _N), (11, 0, 10, _N, _N)),
    },
}

# Applied numerals on the RomanText path (target resolved by _resolve_dcml_key, then
# the primary rooted in it), semitones above the tonic, pinned from the same code.
RT_APPLIED_PINS = {
    False: {"V/vi": 4, "V7/vi": 4, "viio7/V": 6, "V/#vi": 5, "V7/VI": 4, "V/vii": 6,
            "V/VII": 6, "viio7/vi": 8, "V65/iv": 0, "V/bVI": 3, "ii/vi": 11, "V/#vii": 7},
    True: {"V/vi": 4, "V7/vi": 4, "viio7/V": 6, "V/#vi": 5, "V7/VI": 3, "V/vii": 6,
           "V/VII": 5, "viio7/vi": 8, "V65/iv": 0, "V/bVI": 2, "ii/vi": 11, "V/#vii": 7},
}

# Applied numerals in a minor key on the DCML path, written out by hand in C minor
# (the target rooted by ms3's rule, its case giving its mode only; then the primary
# rooted in that key by the same rule), as semitones above the tonic:
DCML_APPLIED_MINOR = {
    ("V", "vi"): 3,        # vi = Ab (8), a-flat minor; V of a-flat = Eb
    ("V7", "vi"): 3,
    ("viio7", "V"): 6,     # V = G (7), G major; vii of G = F#
    ("V", "#vi"): 4,       # #vi = A (9), a minor; V of a = E
    ("V7", "VI"): 3,       # VI = Ab major; V = Eb
    ("V", "vii"): 5,       # vii = Bb (10), b-flat minor; V = F
    ("V", "VII"): 5,       # VII = Bb major; V = F
    ("viio7", "vi"): 6,    # a-flat minor; vii (natural minor table) = Gb
    ("#viio7", "vi"): 7,   # a-flat minor; #vii = G
    ("V65", "iv"): 0,      # iv = F, f minor; V = C
    ("V", "bVI"): 2,       # bVI = G (7), G major; V = D
    ("ii", "vi"): 10,      # a-flat minor; ii = Bb
    ("V", "#vii"): 6,      # #vii = B (11), b minor; V = F#
    ("#viio7", "iv"): 4,   # f minor; #vii = E
}


class DcmlConventionGrid(unittest.TestCase):
    """The DCML convention against the ms3 rule, every degree x case x accidental x key."""

    def test_root_grid(self):
        for key, tonic, minor in KEYS:
            for degree in DEGREES:
                for lower in (False, True):
                    for acc in ACCIDENTALS:
                        num = numeral(acc, degree, lower)
                        with self.subTest(key=key, numeral=num):
                            expected = (tonic + ms3_semitones(acc, degree, minor)) % 12
                            self.assertEqual(dp._compute_root_pc(num, key, convention=DCML),
                                             expected)

    def test_key_resolver_grid(self):
        for key, tonic, minor in KEYS:
            for degree in DEGREES:
                for lower in (False, True):
                    for acc in ACCIDENTALS:
                        num = numeral(acc, degree, lower)
                        with self.subTest(key=key, localkey=num):
                            got = dp._resolve_dcml_key(num, key, convention=DCML)
                            expected = (tonic + ms3_semitones(acc, degree, minor)) % 12
                            self.assertEqual(dp._key_to_tonic_pc(got), expected)
                            # the numeral's case gives the local key's mode
                            self.assertEqual(got[0].islower(), lower)

    def test_figures_and_quality_signs_ignored(self):
        # The numeral column of a TSV row carries no figures, but the reading stops at
        # the degree either way: c minor, ms3's rule.
        for num, expected in (("viio7", 10), ("#viio7", 11), ("VI6", 8), ("vi64", 8),
                              ("viio", 10), ("vii%7", 10), ("VII+", 10)):
            with self.subTest(numeral=num):
                self.assertEqual(dp._compute_root_pc(num, "c", convention=DCML), expected)

    def test_applied_numerals_in_minor(self):
        for _, tonic, minor in KEYS:
            if not minor:
                continue
            key = [k for k, pc, m in KEYS if m and pc == tonic][0]
            for (primary, target), offset in DCML_APPLIED_MINOR.items():
                with self.subTest(key=key, applied=f"{primary}/{target}"):
                    eff = dp._resolve_effective_dcml_key("i", key, target, convention=DCML)
                    self.assertEqual(dp._compute_root_pc(primary, eff, convention=DCML),
                                     (tonic + offset) % 12)

    def test_applied_targets_by_the_rule(self):
        # The same applied set, its expectation computed from ms3_semitones, as a
        # check on the hand table above.
        for (primary, target), offset in DCML_APPLIED_MINOR.items():
            t_acc = target[: len(target) - len(target.lstrip("#b"))]
            t_deg = target.lstrip("#b")
            t_root = ms3_semitones(t_acc, t_deg, True) % 12
            p_acc = primary[: len(primary) - len(primary.lstrip("#b"))]
            p_body = primary.lstrip("#b")
            p_deg = next(d for d in sorted(DEGREES, key=len, reverse=True)
                         if p_body.upper().startswith(d))
            with self.subTest(applied=f"{primary}/{target}"):
                self.assertEqual((t_root + ms3_semitones(p_acc, p_deg, t_deg.islower())) % 12,
                                 offset)

    def test_known_moves_from_the_old_reading(self):
        # The fix lists' row M1, C minor: the old reading gave vi 9, vii 11, #viio 0;
        # ms3 gives 8, 10, 11.
        self.assertEqual(dp._compute_root_pc("vi", "c", convention=DCML), 8)
        self.assertEqual(dp._compute_root_pc("vii", "c", convention=DCML), 10)
        self.assertEqual(dp._compute_root_pc("#viio", "c", convention=DCML), 11)
        self.assertEqual(dp._compute_root_pc("vi", "c", convention=RT), 9)
        self.assertEqual(dp._compute_root_pc("vii", "c", convention=RT), 11)
        self.assertEqual(dp._compute_root_pc("#viio", "c", convention=RT), 0)


class RomanTextConventionPinned(unittest.TestCase):
    """The RomanText convention, pinned to the code before M1 over the same grid."""

    def test_root_grid_pinned(self):
        for key, tonic, minor in KEYS:
            for degree in DEGREES:
                for li, lower in enumerate((False, True)):
                    for ai, acc in enumerate(ACCIDENTALS):
                        num = numeral(acc, degree, lower)
                        pin = RT_ROOT_PINS[minor][degree][li][ai]
                        with self.subTest(key=key, numeral=num):
                            expected = None if pin is None else (tonic + pin) % 12
                            self.assertEqual(dp._compute_root_pc(num, key, convention=RT),
                                             expected)

    def test_key_resolver_grid_pinned(self):
        # Before M1 the key resolver read a numeral exactly as _compute_root_pc did (the
        # same offset; the case gives the mode), and where that root is None (two
        # accidentals) it returned the reference key unchanged.
        for key, tonic, minor in KEYS:
            for degree in DEGREES:
                for li, lower in enumerate((False, True)):
                    for ai, acc in enumerate(ACCIDENTALS):
                        num = numeral(acc, degree, lower)
                        pin = RT_ROOT_PINS[minor][degree][li][ai]
                        with self.subTest(key=key, localkey=num):
                            got = dp._resolve_dcml_key(num, key, convention=RT)
                            if pin is None:
                                self.assertEqual(got, key)
                            else:
                                self.assertEqual(dp._key_to_tonic_pc(got), (tonic + pin) % 12)
                                self.assertEqual(got[0].islower(), lower)

    def test_applied_pinned(self):
        for key, tonic, minor in KEYS:
            for applied, pin in RT_APPLIED_PINS[minor].items():
                primary, target = dp._split_rntxt_applied(applied)
                with self.subTest(key=key, applied=applied):
                    eff = dp._resolve_dcml_key(target, key, convention=RT)
                    self.assertEqual(dp._compute_root_pc(primary, eff, convention=RT),
                                     (tonic + pin) % 12)

    def test_equal_to_music21_on_plain_numerals(self):
        # Known differences, not checked here: two accidentals (music21 reads them, we
        # give None); an upper-case VI or VII with a diminished or half-diminished sign
        # in a minor key (music21 roots it by its quality, we by its case).
        try:
            import music21
        except ImportError:
            self.skipTest("music21 not importable")
        for key, tonic, minor in KEYS:
            m21_key = music21.key.Key(key[0] + key[1:].replace("b", "-"))
            for degree in DEGREES:
                for lower in (False, True):
                    for acc in ("", "#", "b"):
                        num = numeral(acc, degree, lower)
                        fig = ("-" + num[1:]) if acc == "b" else num
                        with self.subTest(key=key, numeral=num):
                            theirs = music21.roman.RomanNumeral(fig, m21_key).root().pitchClass
                            self.assertEqual(dp._compute_root_pc(num, key, convention=RT),
                                             theirs)


class ConventionArgument(unittest.TestCase):

    def test_required_and_keyword_only(self):
        with self.assertRaises(TypeError):
            dp._compute_root_pc("V", "C")
        with self.assertRaises(TypeError):
            dp._compute_root_pc("V", "C", DCML)
        with self.assertRaises(TypeError):
            dp._resolve_dcml_key("V", "C")
        with self.assertRaises(TypeError):
            dp._resolve_effective_dcml_key("i", "c", "V")

    def test_unknown_convention_raises(self):
        # Never folded into a None root or a fallback key.
        with self.assertRaises(ValueError):
            dp._compute_root_pc("V", "C", convention="music21")
        with self.assertRaises(ValueError):
            dp._resolve_dcml_key("V", "C", convention="")


class ParserPaths(unittest.TestCase):
    """Each parser passes its own convention (input written to a temporary folder)."""

    _TSV_HEADER = ["mn", "mn_onset", "quarterbeats", "globalkey", "localkey",
                   "chord", "numeral", "relativeroot"]
    # (localkey, numeral, relativeroot, expected root under DCML), global key c minor.
    _TSV_ROWS = [
        ("i", "vi", "", 8),
        ("i", "vii", "", 10),
        ("i", "#vii", "", 11),
        ("i", "VI", "", 8),
        ("i", "VII", "", 10),
        ("i", "V", "vi", 3),
        ("vi", "i", "", 8),      # local key a-flat minor
        ("vii", "V", "", 5),     # local key b-flat minor
        ("#vi", "i", "", 9),     # local key a minor
    ]

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)

    def _write_tsv(self) -> str:
        path = os.path.join(self._tmp.name, "conv.harmonies.tsv")
        lines = ["\t".join(self._TSV_HEADER)]
        for i, (lk, num, rr, _) in enumerate(self._TSV_ROWS):
            chord = num + (f"/{rr}" if rr else "")
            lines.append("\t".join([str(i + 1), "0", str(4 * i), "c", lk, chord, num, rr]))
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write("\n".join(lines) + "\n")
        return path

    def test_tsv_path_uses_dcml(self):
        regions = dp.parse_abc_harmonies_file(self._write_tsv())
        self.assertEqual([r.root_pc for r in regions], [row[3] for row in self._TSV_ROWS])

    def test_rntxt_path_uses_romantext(self):
        path = os.path.join(self._tmp.name, "analysis.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write("Composer: test\nTime Signature: 4/4\n\n"
                    "m1 c: vi b2 vii b3 #viio b4 V/vi\n"
                    "m2 VI b3 VII\n")
        regions = dp.parse_rntxt_file(path)
        # music21's case rule in c minor: vi = A, vii = B, #viio = C, V/vi = E; VI = Ab, VII = Bb.
        self.assertEqual([r.root_pc for r in regions], [9, 11, 0, 4, 8, 10])

    def test_the_local_key_the_grader_reads_uses_dcml(self):
        import dcml_joint_grade as djg
        keys = [djg.annotation_local_key(r) for r in dp.parse_abc_harmonies_file(self._write_tsv())]
        expected_local = {"i": (0, True), "vi": (8, True), "vii": (10, True), "#vi": (9, True)}
        self.assertEqual([(dp._key_to_tonic_pc(k), k[0].islower()) for k in keys],
                         [expected_local[row[0]] for row in self._TSV_ROWS])


if __name__ == "__main__":
    unittest.main()
