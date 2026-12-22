#!/usr/bin/env python3
"""
test_c1_phrase_end_targets.py — c1_reliability's L1.5 row grades texture ticks against the
annotation's phrase ENDS only (fix plan run 6, piece K4; H-7.6-53).

The DCML phraseend column holds phrase beginnings (`{`) as well as ends (`}`, `}{`, and the
older backslash mark); M-S47 (b) reads `}` and `}{` and the backslash mark as ends, `{` as a
beginning only. The code before took every non-empty cell as a target, so a texture tick near a
phrase beginning was counted correct.

Every input is made up in a temporary folder or stubbed (the dev-bed list, the piece list, the
marker reader); no dev-bed dump or annotation is read.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_c1_phrase_end_targets -v
"""

from __future__ import annotations

import json
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import c1_reliability as c1   # noqa: E402

TICKS = [0, 1920, 3840, 5760]
MARKERS = [types.SimpleNamespace(abs_tick=0, label="{"),
           types.SimpleNamespace(abs_tick=1920, label="}"),
           types.SimpleNamespace(abs_tick=3840, label="}{"),
           types.SimpleNamespace(abs_tick=5760, label="\\\\")]


class PhraseEndTargets(unittest.TestCase):

    def test_a_tick_at_a_phrase_beginning_only_is_not_correct(self):
        with tempfile.TemporaryDirectory() as d:
            l6_root = Path(d)
            (l6_root / "bed").mkdir()
            (l6_root / "bed" / "s1.fullspine.json").write_text(json.dumps({
                "cadences": [], "phraseTextureTicks": TICKS,
                "phraseTextureStrength": [1.0] * len(TICKS),
            }), encoding="utf-8")
            with mock.patch.object(c1.l6, "DEV_BEDS", ["bed"]), \
                 mock.patch.object(c1.l6, "_corpus_pieces", return_value=[("s1", None, "s1.tsv")]), \
                 mock.patch.object(c1.dcml, "parse_cadence_phrase_markers", return_value=([], MARKERS)):
                db = c1.measure_devbeds(str(l6_root))
        self.assertEqual([correct for (_s, correct, _w) in db["l15"]], [0.0, 1.0, 1.0, 1.0])


if __name__ == "__main__":
    unittest.main()
