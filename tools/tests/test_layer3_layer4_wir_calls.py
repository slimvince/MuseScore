#!/usr/bin/env python3
"""
test_layer3_layer4_wir_calls.py — pins the three When in Rome calls of the layer 3 and
layer 4 side reports at the call itself, and the layer 3 report's named skip (fix plan run 5,
piece L; ruling 2026-12-22 13:18; run 4's reviewer 1, B3).

`test_wir_transposed_pc.py` calls the music21 readers directly, so a call site that went back
to reading the When in Rome file without the OI-142 transposition correction would still pass
it. These tests go through the corpus loops that make the calls:
  - `cc_layer3_keymode_baseline.b_score_corpus`: `dcml.load_wir_regions(...)` (the first
    source, transposed) and `m21_local_index(wir_path, stem)` (the second source, moved by the
    same offset);
  - `cc_layer4_chord_baseline.score_corpus`: `m21_chordtone_index(wir_path, stem)`.
A transposed stem is graded against our edition only when every one of these reads the file
through the correction; the two layer 3 sources must also concur, which they do only when both
are moved.

And the layer 3 report's skip (#12): a chorale whose `load_analysis` or `load_wir_regions`
raises is named on stderr (stem, folder, the exception's type and message), and the end of
`increment_b_main`'s run says how many chorales were skipped this way.

The fixture is made up in a temporary folder: a When in Rome tree
(`Corpus/Early_Choral/Bach,_Johann_Sebastian/Chorales/<folder>/{remote.json, analysis.txt}`,
the layout `dcml_parser.find_wir_file` indexes) holding one one-label analysis, "m1 Eb: I", for
`bwv115.6` (committed offset +4: Eb major in When in Rome, G major in our score) and for
`bwv66.6` (not transposed); one `*.ours.json` region per stem covering bar 1. W's loader places
each label from the stem's score: `dcml_parser.find_score_file` is given the committed one-bar
4/4 fixture (`fixtures/wir_placement/probe_one_bar_4_4.xml`), as `test_metric_scripts.py` does,
so the label lands at tick 0 and no corpus score is read.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_layer3_layer4_wir_calls -v
"""

from __future__ import annotations

import argparse
import io
import json
import shutil
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

_THIS_DIR = Path(__file__).resolve().parent
_TOOLS_DIR = _THIS_DIR.parent
sys.path.insert(0, str(_TOOLS_DIR))

import dcml_parser as dcml                    # noqa: E402
import cc_layer3_keymode_baseline as L3        # noqa: E402
import cc_layer4_chord_baseline as L4          # noqa: E402

TRANSPOSED = "bwv115.6"      # committed offset 4
PLAIN = "bwv66.6"            # not in the offsets file

_RNTXT = """Composer: test
Title: made-up fixture for test_layer3_layer4_wir_calls

Time Signature: 4/4

m1 Eb: I
"""

_WRITTEN_TONIC = 3                       # Eb, the key and the root as When in Rome writes them
_WRITTEN_CHORD = (3, 7, 10)              # Eb G Bb
_PCN = ['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B']
_ONE_BAR = _THIS_DIR / "fixtures" / "wir_placement" / "probe_one_bar_4_4.xml"


def _score_of(stem, score_root=None):
    """The one-bar 4/4 score for the two fixture stems (W's loader places from a score)."""
    return str(_ONE_BAR) if stem in (TRANSPOSED, PLAIN) else None


def _edition_pc(stem: str, pc: int) -> int:
    """`pc` as our score holds it: moved by the stem's committed offset."""
    return (pc + dcml.wir_transposition_offset(stem)) % 12


def _write_wir_tree(base: Path) -> None:
    chorales = base / "Corpus" / "Early_Choral" / "Bach,_Johann_Sebastian" / "Chorales"
    for folder, stem in (("901", TRANSPOSED), ("902", PLAIN)):
        d = chorales / folder
        d.mkdir(parents=True)
        (d / "remote.json").write_text(json.dumps({"music21": [f"{stem}.mxl"]}), encoding="utf-8")
        (d / "analysis.txt").write_text(_RNTXT, encoding="utf-8")


def _write_ours(folder: Path, stem: str, suffix: str = ".ours.json") -> Path:
    """One region over bar 1, in our edition: the key, root and sounding pitch classes of the
    When in Rome chord moved by the stem's offset."""
    folder.mkdir(parents=True, exist_ok=True)
    tonic = _edition_pc(stem, _WRITTEN_TONIC)
    region = {"measureNumber": 1, "beat": 1.0, "startTick": 0, "endTick": 1920,
              "rootPitchClass": tonic, "quality": "Major", "key": f"{_PCN[tonic]}maj",
              "keyConfidence": 0.9,
              "soundingPitchClasses": [_edition_pc(stem, p) for p in _WRITTEN_CHORD]}
    p = folder / f"{stem}{suffix}"
    p.write_text(json.dumps({"regions": [region]}), encoding="utf-8")
    return p


class _Fixture(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = Path(tempfile.mkdtemp(prefix="layer3_layer4_wir_calls_"))
        cls.wir = cls._tmp / "wir"
        _write_wir_tree(cls.wir)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls._tmp, ignore_errors=True)

    def setUp(self):
        L3._M21_CACHE.clear()
        L4._M21_CT_CACHE.clear()
        patcher = mock.patch("dcml_parser.find_score_file", side_effect=_score_of)
        patcher.start()
        self.addCleanup(patcher.stop)

    def _folder(self, name: str, *stems: str) -> Path:
        d = self._tmp / name
        for stem in stems:
            _write_ours(d, stem)
        return d


class TheFixtureTest(_Fixture):
    def test_the_fixture_offsets_and_placement(self):
        self.assertEqual(dcml.wir_transposition_offset(TRANSPOSED), 4)
        self.assertEqual(dcml.wir_transposition_offset(PLAIN), 0)
        # W's loader places the one label at the score's bar 1 (tick 0) and moves it.
        regions = dcml.load_wir_regions(str(self.wir), TRANSPOSED)
        self.assertEqual([(r.abs_tick, r.root_pc, r.local_key) for r in regions], [(0, 7, "G")])


class Layer3CallsTest(_Fixture):
    """cc_layer3_keymode_baseline.b_score_corpus: its call to load_wir_regions and its call to
    m21_local_index."""

    def _grade(self, stem: str):
        d = self._folder(f"l3_{stem}", stem)
        splits, meta = L3.b_score_corpus(d, self.wir, 20)
        return splits["all"], meta

    def test_transposed_stem_is_graded_against_our_edition_by_both_sources(self):
        t, meta = self._grade(TRANSPOSED)
        self.assertEqual((meta["covered"], meta["m21_ok"], meta["m21_fail"]), (1, 1, 0), meta)
        # source 1 (load_wir_regions) reads G major, so the region is stable and matches ours;
        # source 2 (music21, moved by the same offset) concurs; so the region is unambiguous.
        self.assertEqual((t.scorable, t.stable, t.concur_known, t.concur), (1, 1, 1, 1))
        self.assertEqual((t.unamb, t.unamb_full, t.amb), (1, 1, 0))

    def test_untransposed_stem_is_unchanged(self):
        t, meta = self._grade(PLAIN)
        self.assertEqual(meta["covered"], 1, meta)
        self.assertEqual((t.scorable, t.concur, t.unamb, t.unamb_full), (1, 1, 1, 1))


class Layer4CallTest(_Fixture):
    """cc_layer4_chord_baseline.score_corpus: its call to m21_chordtone_index."""

    def _grade(self, stem: str):
        d = self._folder(f"l4_{stem}", stem)
        root, memb, meta = L4.score_corpus(d, self.wir, 20, ".ours.json", True)
        return root["all"], memb["all"], meta

    def test_transposed_stem_root_and_chord_tones_are_our_edition(self):
        rt, mt, meta = self._grade(TRANSPOSED)
        self.assertEqual((meta["covered"], meta["m21_ok"]), (1, 1), meta)
        self.assertEqual((rt.gt_present, rt.scorable, rt.root_match), (1, 1, 1))
        # the three sounding notes (G B D) are the moved chord's tones, all three
        self.assertEqual((mt.notes, mt.gt_ct, mt.gt_nct), (3, 3, 0))

    def test_untransposed_stem_is_unchanged(self):
        rt, mt, meta = self._grade(PLAIN)
        self.assertEqual(meta["covered"], 1, meta)
        self.assertEqual((rt.scorable, rt.root_match), (1, 1))
        self.assertEqual((mt.notes, mt.gt_ct), (3, 3))


class Layer3SkipIsNamedTest(_Fixture):
    """Item 1: the skip of a chorale whose loader raises is said aloud."""

    def test_a_raising_wir_loader_names_the_stem(self):
        d = self._folder("l3_skip_wir", PLAIN)
        skipped = []
        err = io.StringIO()
        stop = dcml.WirPlacementStop(PLAIN, "made-up reason for the test")
        with mock.patch("dcml_parser.load_wir_regions", side_effect=stop), redirect_stderr(err):
            _splits, meta = L3.b_score_corpus(d, self.wir, 20, skipped=skipped)
        self.assertEqual(meta["covered"], 0, meta)
        self.assertEqual(skipped, [(d.name, PLAIN)])
        lines = [ln for ln in err.getvalue().splitlines() if ln.strip()]
        self.assertEqual(lines, [f"cc_layer3_keymode_baseline: skipped {PLAIN} ({d.name}): "
                                 f"WirPlacementStop: {PLAIN}: made-up reason for the test"])

    def test_a_raising_ours_loader_names_the_stem(self):
        d = self._folder("l3_skip_ours")
        d.mkdir(parents=True, exist_ok=True)
        (d / f"{PLAIN}.ours.json").write_text("{ not json", encoding="utf-8")
        skipped = []
        err = io.StringIO()
        with redirect_stderr(err):
            _splits, meta = L3.b_score_corpus(d, self.wir, 20, skipped=skipped)
        self.assertEqual(meta["covered"], 0, meta)
        self.assertEqual(skipped, [(d.name, PLAIN)])
        self.assertIn(f"skipped {PLAIN} ({d.name}): JSONDecodeError: ", err.getvalue())

    def _run_main(self, root: Path):
        args = argparse.Namespace(corpus_root=str(root), wir_base=str(self.wir),
                                  presets=["baroque"], test_pct=20, decode_dir=None, json=None)
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            L3.increment_b_main(args)
        return out.getvalue(), [ln for ln in err.getvalue().splitlines() if ln.strip()]

    def test_the_end_of_the_run_counts_the_skipped_chorales(self):
        root = self._tmp / "l3_main_skip"
        _write_ours(root / "baroque", TRANSPOSED)
        (root / "baroque" / f"{PLAIN}.ours.json").write_text("{ not json", encoding="utf-8")
        out, err = self._run_main(root)
        self.assertIn("WiR-covered: 1", out)
        self.assertEqual(len(err), 2, err)
        self.assertTrue(err[0].startswith(f"cc_layer3_keymode_baseline: skipped {PLAIN} (baroque)"),
                        err)
        self.assertEqual(err[1], "cc_layer3_keymode_baseline: chorales skipped because "
                                 "load_analysis or load_wir_regions raised: 1 (1 skip(s) over the "
                                 "folders read; each named above)")

    def test_a_run_with_no_skip_says_zero(self):
        root = self._tmp / "l3_main_clean"
        _write_ours(root / "baroque", TRANSPOSED)
        out, err = self._run_main(root)
        self.assertIn("WiR-covered: 1", out)
        self.assertEqual(err, ["cc_layer3_keymode_baseline: chorales skipped because "
                               "load_analysis or load_wir_regions raised: 0 (0 skip(s) over the "
                               "folders read; each named above)"])


if __name__ == "__main__":
    unittest.main()
