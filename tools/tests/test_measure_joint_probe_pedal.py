#!/usr/bin/env python3
"""
test_measure_joint_probe_pedal.py — tools/measure_joint_probe.py (fix plan run 7, piece L;
pass 2's H-7.12-15): the pedal owed-P1 check compares the production root with the pedal note,
the probe's pedalBassPc, not with its bassPc.

After a confirmed pedal the analyzer replaces the result with the upper-voice reading, whose bass
comes from the tones with the pedal pitch class removed, and keeps the pedal note in pedalBassPc
(src/composing/analysis/chord/chordpostpasses.cpp); batch_analyze's --dump-joint-probe writes
both (tools/batch_analyze.cpp, "pedalBassPc" and "bassPc"). So bassPc often equals the upper-voice
root, and a check against it drops a pedal region whose carry does hold that root.

The probe output is made up, handed to _collect_one in place of a batch_analyze run; the When in
Rome reading is replaced by stand-ins. No executable is run and no corpus is read.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_measure_joint_probe_pedal -v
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

import measure_joint_probe as mjp             # noqa: E402


def _region(start, prod_root, bass_pc, pedal_bass_pc, carry, is_pedal=True):
    return {"measureNumber": 1, "beat": 1.0, "startTick": start, "endTick": start + 480,
            "duration": 1.0, "rootPitchClass": prod_root, "quality": "Major", "key": "C",
            "keyConfidence": 0.5, "pitchClassSet": 0, "bassPitchClass": bass_pc,
            "bassIsRoot": bass_pc == prod_root,
            "probe": {"keySeqMargin": 2.0, "argmaxKey": {"fifths": 0, "mode": 0, "tonicPc": 0},
                      "argmaxRoot": prod_root, "prodRoot": prod_root,
                      "isPedalPoint": is_pedal, "pedalBassPc": pedal_bass_pc,
                      "bassPc": bass_pc, "argmaxCarryRoots": carry, "alternatives": []}}


_PROBE = {"stem": "made_up", "preset": "Baroque", "analysisPath": "joint-probe", "regions": [
    # A G chord over a C pedal: upper-voice bass G is its own root; the carry holds G.
    _region(0, prod_root=7, bass_pc=7, pedal_bass_pc=0, carry=[7, 2]),
    # An F chord over a C pedal, upper-voice bass A; the carry does not hold F.
    _region(480, prod_root=5, bass_pc=9, pedal_bass_pc=0, carry=[9]),
    # No pedal: not counted.
    _region(960, prod_root=0, bass_pc=0, pedal_bass_pc=-1, carry=[0], is_pedal=False),
]}


def _fake_launch(exe, xml_path, out_path, preset, diag_fh=None, extra_args=""):
    Path(out_path).write_text(json.dumps(_PROBE), encoding="utf-8")
    return True


class ThePedalCheckReadsThePedalNote(unittest.TestCase):
    def test_upper_voice_root_against_the_pedal_note(self):
        with tempfile.TemporaryDirectory() as td, \
                mock.patch.object(mjp.rbp, "_run_batch_analyze", _fake_launch), \
                mock.patch.object(mjp.dcml, "load_wir_regions",
                                  lambda d, s: [types.SimpleNamespace(global_key="C")]), \
                mock.patch.object(mjp, "_dcml_root_by_region", lambda o, w: [None] * len(o)), \
                mock.patch.object(mjp, "_dcml_localkey_by_region",
                                  lambda o, w: [(None, None)] * len(o)):
            stem, rows, status = mjp._collect_one((None, Path(td) / "made_up.xml", "Baroque", td))
        self.assertEqual(status, "OK")
        pedal = mjp._summarize(rows)["pedal_owed_p1"]
        self.assertEqual(pedal["n_production_pedal_regions"], 2)
        # the G-over-C region counts: its root G differs from the pedal C and the carry holds G
        self.assertEqual(pedal["n_carry_already_holds_pedal_root"], 1)
        self.assertEqual(pedal["agreement_frac"], 0.5)


if __name__ == "__main__":
    unittest.main()
