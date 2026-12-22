"""Run 6 of the fix plan, piece K1, patch K1-4: a RomanText applied chord applied through more than
one key (`V/V/III`, `V2/V/III`, `V6/5/V/III`) is rooted through the whole chain (F-7.11-9, the
RomanText half), not in the last key alone with the inner `/V` left inside the primary.

The When in Rome chorales hold three such labels: `V6/5/V/III` (chorale 119 = bwv176.6), `V/V/III`
and `V2/V/III` (chorale 324 = bwv81.7). The independent check is music21's own RomanNumeral (9.9.1),
which resolves a chain the same way; the expected roots below are its values (where music21 is not
importable, that comparison is skipped and the written-out values still hold).
"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import dcml_parser as dcml  # noqa: E402

# (key, label, music21 9.9.1's root pitch class)
_CASES = [
    ("c", "V/V/III", 5), ("c", "V2/V/III", 5), ("c", "V6/5/V/III", 5),
    ("C", "V/V/III", 6), ("e", "V/V/III", 9), ("G", "V/V/V", 4), ("c", "V/ii/IV", 2),
    ("e", "viio7/V/vi", 7), ("Bb", "vii/o7/V/V", 11), ("f#", "V/ii/IV", 8),
]


def _parse(text):
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "analysis.txt"
        p.write_text(text, encoding="utf-8")
        return dcml.parse_rntxt_file(str(p))


class AppliedChains(unittest.TestCase):

    def test_chain_split(self):
        self.assertEqual(dcml._split_rntxt_applied_chain("V6/5/V/III"), ("V6/5", "V/III"))
        self.assertEqual(dcml._split_rntxt_applied_chain("vii/o7/V/V"), ("vii/o7", "V/V"))
        self.assertEqual(dcml._split_rntxt_applied_chain("V6/5/iv"), ("V6/5", "iv"))
        self.assertEqual(dcml._split_rntxt_applied_chain("V6/5"), ("V6/5", ""))
        # the one-level splitter keeps its contract (tools/joint_estimator/normalize.py peels with it)
        self.assertEqual(dcml._split_rntxt_applied("V6/5/V/III"), ("V6/5/V", "III"))

    def test_chained_labels_rooted_through_the_chain(self):
        for key, label, root in _CASES:
            with self.subTest(key=key, label=label):
                regs = _parse(f"m1 {key}: {label}\n")
                self.assertEqual((regs[0].chord_symbol, regs[0].root_pc), (label, root))

    def test_roman_numeral_is_the_base_chord(self):
        regs = _parse("m1 c: i b2 V/V/III b2.5 V2/V/III b3 V6/III b4 III\n")
        self.assertEqual([r.roman_numeral for r in regs], ["i", "V", "V2", "V6", "III"])
        self.assertEqual([r.root_pc for r in regs], [0, 5, 5, 10, 3])

    def test_expected_roots_are_music21s(self):
        try:
            from music21 import roman
        except ImportError:
            self.skipTest("music21 not importable")
        for key, label, root in _CASES:
            with self.subTest(key=key, label=label):
                self.assertEqual(roman.RomanNumeral(label, key).root().pitchClass, root)


if __name__ == "__main__":
    unittest.main()
