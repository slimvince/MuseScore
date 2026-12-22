"""Run 6 of the fix plan, piece K1, patch K1-3: the RomanText Neapolitan (`N`, `N6`) is read as a
major triad on the lowered second degree (M-S24 (a) 4), not dropped with the previous chord
stretched over it (H-7.11-43; the N part of F-7.11-5 and F-7.17-7).

The When in Rome chorales write it `N` and `N6` (chorales 058, 194, 197, 262, 332, 360). Its
chord_symbol stays as written; its roman_numeral is the reading, `bII` with the figure. music21's
own reading of `N6` (roman.RomanNumeral) is the independent check where music21 is installed.
"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import dcml_parser as dcml  # noqa: E402


def _parse(text):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "analysis.txt"
        p.write_text(text, encoding="utf-8")
        return dcml.parse_rntxt_file(str(p))


class Neapolitan(unittest.TestCase):

    def test_n6_in_minor_is_read_on_the_lowered_second_degree(self):
        regs = _parse("Time Signature: 4/4\nm1 a: i b2 N6 b3 V b4 i\n")
        self.assertEqual([(r.beat, r.chord_symbol, r.roman_numeral, r.root_pc) for r in regs],
                         [(1.0, "i", "i", 9), (2.0, "N6", "bII6", 10), (3.0, "V", "V", 4),
                          (4.0, "i", "i", 9)])

    def test_n_in_major(self):
        regs = _parse("m1 C: I b2 N b3 V7\n")
        self.assertEqual([(r.chord_symbol, r.roman_numeral, r.root_pc) for r in regs],
                         [("I", "I", 0), ("N", "bII", 1), ("V7", "V7", 7)])

    def test_a_word_beginning_with_n_is_not_a_label(self):
        regs = _parse("m1 C: I b3 No V\n")
        self.assertEqual([r.chord_symbol for r in regs], ["I", "V"])

    def test_root_matches_music21(self):
        try:
            from music21 import roman
        except ImportError:
            self.skipTest("music21 not importable")
        for key, tok in (("a", "N6"), ("C", "N"), ("f#", "N6"), ("Eb", "N6")):
            with self.subTest(key=key, tok=tok):
                regs = _parse(f"m1 {key}: {tok}\n")
                self.assertEqual(regs[0].root_pc, roman.RomanNumeral(tok, key).root().pitchClass)


if __name__ == "__main__":
    unittest.main()
