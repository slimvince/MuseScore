#!/usr/bin/env python3
"""
test_compare_bach_wir_stem.py — pins the call `compare_bach_wir.compare_file` makes to
`compare_when_in_rome.parse_analysis`: it passes the chorale's stem, so a transposed
stem's When in Rome roots are moved by the committed OI-142 offset before they are
compared (fix plan run 4, piece D; ruling 2026-12-22 11:33, Q5 (a); run 3's reviewer 1, C2).

`parse_analysis`'s `stem` argument is optional, so a call that drops it is silent:
`test_wir_transposed_pc.py` calls the reader directly and would still pass. This test
goes through `compare_file`, the call site itself.

The fixture is a made-up When in Rome tree in a temporary folder
(`Corpus/Early_Choral/Bach,_Johann_Sebastian/Chorales/<folder>/{remote.json, analysis.txt}`,
the layout `dcml_parser.find_wir_file` indexes), one folder for `bwv115.6` (committed
offset +4: Eb major in When in Rome, G major in our score) and one for `bwv66.6` (not
transposed). Both hold the same one-label analysis, "m1 Eb: I" (root Eb, pitch class 3).
Our side is a one-region `*.ours.json` per case covering the whole measure.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_compare_bach_wir_stem -v
"""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

_THIS_DIR = Path(__file__).resolve().parent
_TOOLS_DIR = _THIS_DIR.parent
sys.path.insert(0, str(_TOOLS_DIR))

import dcml_parser as dcml                    # noqa: E402
import compare_bach_wir as CBW                 # noqa: E402

TRANSPOSED = "bwv115.6"      # committed offset 4
PLAIN = "bwv66.6"            # not in the offsets file

_RNTXT = """Composer: test
Title: made-up fixture for test_compare_bach_wir_stem

Time Signature: 4/4

m1 Eb: I
"""

_WRITTEN_ROOT = 3            # Eb, as When in Rome writes it


def _write_wir_folder(chorales: Path, folder: str, stem: str) -> None:
    d = chorales / folder
    d.mkdir(parents=True)
    (d / "remote.json").write_text(json.dumps({"music21": [f"{stem}.mxl"]}), encoding="utf-8")
    (d / "analysis.txt").write_text(_RNTXT, encoding="utf-8")


def _write_ours(folder: Path, stem: str, root_pc: int) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    p = folder / f"{stem}.ours.json"
    region = {"measureNumber": 1, "beat": 1.0, "startTick": 0, "endTick": 1920,
              "rootPitchClass": root_pc, "quality": "Major"}
    p.write_text(json.dumps({"regions": [region]}), encoding="utf-8")
    return p


class CompareBachWirPassesTheStemTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = Path(tempfile.mkdtemp(prefix="compare_bach_wir_stem_"))
        cls.wir = cls._tmp / "wir"
        chorales = cls.wir / "Corpus" / "Early_Choral" / "Bach,_Johann_Sebastian" / "Chorales"
        _write_wir_folder(chorales, "901", TRANSPOSED)
        _write_wir_folder(chorales, "902", PLAIN)
        moved = (_WRITTEN_ROOT + dcml.wir_transposition_offset(TRANSPOSED)) % 12
        # Our score's root for the transposed stem is the written root moved by the offset.
        cls.ours_transposed = _write_ours(cls._tmp / "ours_edition", TRANSPOSED, moved)
        # The same stem rooted as When in Rome writes it (the edition our score does not hold).
        cls.ours_transposed_written = _write_ours(cls._tmp / "ours_written", TRANSPOSED,
                                                  _WRITTEN_ROOT)
        cls.ours_plain = _write_ours(cls._tmp / "ours_edition", PLAIN, _WRITTEN_ROOT)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls._tmp, ignore_errors=True)

    def _compare(self, ours: Path) -> dict:
        r = CBW.compare_file(ours, self.wir, 0.5, 480)
        self.assertFalse(r["missing_analysis"], r)
        self.assertFalse(r["parse_error"], r)
        self.assertEqual((r["annotations"], r["matched"], r["no_match"]), (1, 1, 0), r)
        return r

    def test_the_fixture_offset(self):
        self.assertEqual(dcml.wir_transposition_offset(TRANSPOSED), 4)
        self.assertEqual(dcml.wir_transposition_offset(PLAIN), 0)

    def test_transposed_stem_agrees_with_our_edition(self):
        r = self._compare(self.ours_transposed)
        self.assertEqual((r["agree"], r["disagree"]), (1, 0), r)

    def test_transposed_stem_disagrees_with_the_written_root(self):
        r = self._compare(self.ours_transposed_written)
        self.assertEqual((r["agree"], r["disagree"]), (0, 1), r)
        annotation, _region = r["disagreements"][0]
        self.assertEqual(annotation.root_pc, (_WRITTEN_ROOT + 4) % 12)

    def test_untransposed_stem_is_unchanged(self):
        r = self._compare(self.ours_plain)
        self.assertEqual((r["agree"], r["disagree"]), (1, 0), r)


if __name__ == "__main__":
    unittest.main()
