#!/usr/bin/env python3
"""
test_wir_transposed_pc.py — pins the OI-142 transposition correction on the music21
readers of When in Rome files (fix plan run 3, piece D; ruling 2026-12-22 06:29, Q3 (a)).

`dcml_parser.load_wir_regions` moves the 12 transposed Bach-chorale editions' ground truth
by each stem's committed offset (`tools/robust_stop/corpus_transposition_offsets.json`).
Three diagnostic readers parse the same files a second time with music21; they now move
the pitch classes they read through the one helper `dcml_parser.wir_transposed_pc`:
  - `cc_layer3_keymode_baseline.m21_local_index` (the local key's tonic),
  - `cc_layer4_chord_baseline.m21_chordtone_index` (the root and the chord tones),
  - `compare_when_in_rome.parse_analysis` (the root; given a stem by compare_bach_wir.py).

The fixture is a made-up four-label RomanText file written to a temporary folder (no
transposed stem's fixture exists, and the When in Rome clone is not tracked). It is read
under `bwv115.6` (committed offset +4: Eb major in When in Rome, G major in our score) and
under `bwv66.6` (not transposed). Every expectation is hand-derived from the file below.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_wir_transposed_pc -v
"""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

_THIS_DIR = Path(__file__).resolve().parent
_TOOLS_DIR = _THIS_DIR.parent
sys.path.insert(0, str(_TOOLS_DIR))

import dcml_parser as dcml                    # noqa: E402
import compare_rn as C                         # noqa: E402
import cc_layer3_keymode_baseline as L3        # noqa: E402
import cc_layer4_chord_baseline as L4          # noqa: E402
import compare_when_in_rome as CWR             # noqa: E402

TRANSPOSED = "bwv115.6"      # committed offset 4
PLAIN = "bwv66.6"            # not in the offsets file

# Eb major: I (Eb G Bb), V (Bb D F), I, then c minor (vi's key): V (G B D).
_RNTXT = """Composer: test
Title: made-up fixture for test_wir_transposed_pc

Time Signature: 4/4

m1 Eb: I b3 V
m2 I b3 c: V
"""

# (measure, beat) -> (key tonic pc, is_major, root pc, chord-tone pcs), as written (Eb).
_AS_WRITTEN = {
    (1, 1.0): (3, True, 3, frozenset({3, 7, 10})),
    (1, 3.0): (3, True, 10, frozenset({10, 2, 5})),
    (2, 1.0): (3, True, 3, frozenset({3, 7, 10})),
    (2, 3.0): (0, False, 7, frozenset({7, 11, 2})),
}


def _up(pc: int, n: int) -> int:
    return (pc + n) % 12


class WirTransposedPcTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.mkdtemp(prefix="wir_transposed_pc_")
        cls.path = str(Path(cls._tmp) / "analysis.txt")
        Path(cls.path).write_text(_RNTXT, encoding="utf-8")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls._tmp, ignore_errors=True)

    def setUp(self):
        L3._M21_CACHE.clear()
        L4._M21_CT_CACHE.clear()

    # ── the helper itself ──────────────────────────────────────────────────
    def test_committed_offsets(self):
        self.assertEqual(dcml.wir_transposition_offset(TRANSPOSED), 4)
        self.assertEqual(dcml.wir_transposition_offset(PLAIN), 0)

    def test_helper_moves_every_pc_by_the_stem_offset(self):
        for pc in range(12):
            self.assertEqual(dcml.wir_transposed_pc(TRANSPOSED, pc), _up(pc, 4))
            self.assertEqual(dcml.wir_transposed_pc(PLAIN, pc), pc)

    def test_helper_agrees_with_the_shared_loader_on_a_region(self):
        # The same offset load_wir_regions applies (_transpose_region): Eb -> G, root 3 -> 7.
        r = dcml.DcmlRegion(measure_number=1, beat=1.0, global_key="Eb", local_key="Eb",
                            chord_symbol="I", roman_numeral="I", root_pc=3)
        moved = dcml._transpose_region(r, dcml.wir_transposition_offset(TRANSPOSED))
        self.assertEqual(moved.root_pc, dcml.wir_transposed_pc(TRANSPOSED, 3))
        self.assertEqual(C._dcml_key_tonic(moved.local_key)[0],
                         dcml.wir_transposed_pc(TRANSPOSED, 3))

    # ── cc_layer3_keymode_baseline: the local key's tonic ─────────────────
    def test_layer3_key_index(self):
        for stem, n in ((TRANSPOSED, 4), (PLAIN, 0)):
            status, idx = L3.m21_local_index(self.path, stem)
            self.assertEqual(status, "ok", idx)
            self.assertEqual(set(idx), set(_AS_WRITTEN))
            for loc, (tonic, major, _root, _cts) in _AS_WRITTEN.items():
                self.assertEqual(idx[loc], (_up(tonic, n), major), (stem, loc))

    def test_layer3_cache_is_per_stem(self):
        _, a = L3.m21_local_index(self.path, PLAIN)
        _, b = L3.m21_local_index(self.path, TRANSPOSED)
        self.assertEqual(a[(1, 1.0)], (3, True))
        self.assertEqual(b[(1, 1.0)], (7, True))

    def test_layer3_two_parsers_concur_after_the_correction(self):
        # Source 1 (dcml_parser, moved as load_wir_regions moves it) and source 2 (music21,
        # moved by the helper) give the same local key at every label.
        offset = dcml.wir_transposition_offset(TRANSPOSED)
        regions = [dcml._transpose_region(r, offset) for r in dcml.parse_rntxt_file(self.path)]
        _, idx = L3.m21_local_index(self.path, TRANSPOSED)
        self.assertEqual(len(regions), len(_AS_WRITTEN))
        for r in regions:
            self.assertEqual(idx[(r.measure_number, round(float(r.beat), 3))],
                             C._dcml_key_tonic(r.local_key), r)

    # ── cc_layer4_chord_baseline: the root and the chord tones ────────────
    def test_layer4_chordtone_index(self):
        for stem, n in ((TRANSPOSED, 4), (PLAIN, 0)):
            status, idx = L4.m21_chordtone_index(self.path, stem)
            self.assertEqual(status, "ok", idx)
            self.assertEqual(set(idx), set(_AS_WRITTEN))
            for loc, (_t, _m, root, cts) in _AS_WRITTEN.items():
                self.assertEqual(idx[loc], (_up(root, n), frozenset(_up(p, n) for p in cts)),
                                 (stem, loc))

    def test_layer4_cache_is_per_stem(self):
        _, a = L4.m21_chordtone_index(self.path, PLAIN)
        _, b = L4.m21_chordtone_index(self.path, TRANSPOSED)
        self.assertEqual(a[(1, 1.0)][0], 3)
        self.assertEqual(b[(1, 1.0)][0], 7)

    # ── compare_when_in_rome.parse_analysis (compare_bach_wir's reader) ───
    def test_compare_when_in_rome_roots(self):
        cases = ((None, 0), (PLAIN, 0), (TRANSPOSED, 4))
        for stem, n in cases:
            anns = CWR.parse_analysis(self.path, stem)
            got = {(a.measure, a.beat): a.root_pc for a in anns}
            want = {loc: _up(v[2], n) for loc, v in _AS_WRITTEN.items()}
            self.assertEqual(got, want, stem)

    def test_compare_when_in_rome_keeps_the_other_fields(self):
        plain = CWR.parse_analysis(self.path)
        moved = CWR.parse_analysis(self.path, TRANSPOSED)
        self.assertEqual([(a.measure, a.beat, a.tick, a.figure, a.key) for a in plain],
                         [(a.measure, a.beat, a.tick, a.figure, a.key) for a in moved])


if __name__ == "__main__":
    unittest.main()
