#!/usr/bin/env python3
"""
test_theta_fit_reads.py — theta_fit's per-piece loader and its per-piece counts (fix plan run 6,
piece K4).

  1. One loader for both collectors (H-7.18-13): F-B and F-A are drawn from one piece set, under
     one rule. A piece whose analysis has no region but carries a confirmed modulation, which the
     code before let into F-A and not into F-B, is now in neither; a piece whose alignment fails is
     counted, as is a dump that fails to load.
  2. The dump check (H-7.18-9): a fullspine dump of another preset or another analysis path is
     refused.
  3. Counts per piece beside the pooled counts (H-7.18-28).

Every input is made up in a temporary folder or stubbed (the analysis reader, the When in Rome
finder and reader, the alignment); no corpus, dump, map or registry is read or written.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_theta_fit_reads -v
"""

from __future__ import annotations

import json
import sys
import tempfile
import types
import unittest
from collections import Counter
from pathlib import Path
from unittest import mock

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import c1_reliability as c1     # noqa: E402
import theta_fit as tf          # noqa: E402

MOD = {"isModulation": True, "cadenceConfirmed": True, "cadentialWeight": 5.0, "tonicPc": 7,
       "startTick": 0, "endTick": 960}


def _dump(preset="Baroque", path="fullspine", regions=None, modulations=None):
    return {"preset": preset, "analysisPath": path, "regions": regions or [],
            "modulations": modulations or []}


class _Fixture:
    """A fullspine folder of made-up dumps and stand-ins for every reader the loader calls."""

    def __init__(self, tmp, dumps, ours_by_stem, failing_spans=()):
        self.dir = Path(tmp) / "fs_baroque"
        self.dir.mkdir()
        for stem, d in dumps.items():
            (self.dir / f"{stem}.ours.json").write_text(json.dumps(d), encoding="utf-8")
        self.dumps, self.ours, self.failing = dumps, ours_by_stem, set(failing_spans)

    def load_analysis(self, p):
        stem = Path(p).name.replace(".ours.json", "")
        if stem not in self.ours:
            raise ValueError("unreadable")
        return self.dumps[stem], self.ours[stem]

    def spans(self, ours, wir):
        if ours and getattr(ours[0], "stem", None) in self.failing:
            raise ValueError("no spans")
        return [(0, 960)]

    def patches(self):
        return [mock.patch.object(tf.cmp, "load_analysis", side_effect=self.load_analysis),
                mock.patch.object(tf.dcml, "find_wir_file", return_value="x.txt"),
                mock.patch.object(tf.dcml, "load_wir_regions",
                                  return_value=[types.SimpleNamespace(local_key="G", root_pc=7)]),
                mock.patch.object(tf.cmp, "align_dcml_regions",
                                  side_effect=lambda o, w, mode=None: [None] * len(o)),
                mock.patch.object(tf.cmp, "_dcml_time_spans", side_effect=self.spans)]


def _region(stem):
    return types.SimpleNamespace(stem=stem, start_tick=0, root_pc=7)


class OneLoader(unittest.TestCase):

    def _run(self, fx, splits):
        counts = Counter()
        ps = fx.patches()
        for p in ps:
            p.start()
        try:
            pieces = tf.load_pieces("baroque", fx.dir, splits, counts)
            fa = tf.collect_fa_mods(pieces)
            fb = tf.collect_fb_fires(pieces)
        finally:
            for p in ps:
                p.stop()
        return pieces, fa, fb, counts

    def test_both_collectors_draw_from_one_piece_set(self):
        with tempfile.TemporaryDirectory() as d:
            dumps = {"full": _dump(modulations=[MOD]), "empty": _dump(modulations=[MOD]),
                     "bad": _dump(), "nospan": _dump(modulations=[MOD])}
            ours = {"full": [_region("full")], "empty": [], "nospan": [_region("nospan")]}
            fx = _Fixture(d, dumps, ours, failing_spans={"nospan"})
            splits = {s: "fitting" for s in dumps}
            pieces, fa, _fb, counts = self._run(fx, splits)
        self.assertEqual([p["stem"] for p in pieces], ["full"])
        self.assertEqual({m["stem"] for m in fa}, {"full"})
        self.assertEqual(counts["dump_unreadable"], 1)
        self.assertEqual(counts["alignment_failed"], 1)

    def test_dump_of_another_preset_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            fx = _Fixture(d, {"p": _dump(preset="Jazz")}, {"p": [_region("p")]})
            with self.assertRaises(c1.DumpError):
                self._run(fx, {"p": "fitting"})

    def test_dump_of_another_analysis_path_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            fx = _Fixture(d, {"p": _dump(path="region-keymargin")}, {"p": [_region("p")]})
            with self.assertRaises(c1.DumpError):
                self._run(fx, {"p": "fitting"})


class CountsPerPiece(unittest.TestCase):

    def test_fb_and_fa_counts_carry_a_per_piece_value(self):
        fires = [{"stem": "a", "split": "fitting", "C": 0.5, "S": 9.0, "outcome": "correction"},
                 {"stem": "b", "split": "fitting", "C": 0.5, "S": 9.0, "outcome": "harm"},
                 {"stem": "c", "split": "held_out", "C": 0.5, "S": 9.0, "outcome": "correction"}]
        n = {"fitting": 4, "held_out": 2}
        fb = tf.fit_fb(fires, None, n)
        self.assertEqual(fb["current"]["fit"], (2, 1, 1))
        self.assertEqual(fb["current"]["fit_per_piece"], [0.5, 0.25, 0.25])
        self.assertEqual(fb["current"]["hel_per_piece"], [0.5, 0.5, 0.0])
        self.assertEqual(fb["n_pieces"], n)
        mods = [{"stem": "a", "split": "fitting", "S": 5.0, "correct": True}]
        fa = tf.fit_fa(mods, n)
        self.assertEqual(fa["current"]["fit_per_piece"], [0.25, 0.25, 0.0])
        self.assertEqual(fa["best"]["fit_per_piece"], [0.25, 0.25, 0.0])


if __name__ == "__main__":
    unittest.main()
