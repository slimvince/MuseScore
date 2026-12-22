#!/usr/bin/env python3
"""
test_measure_joint_probe_summary.py — tools/measure_joint_probe.py (fix plan run 6, piece K7):

  1. the top-alternative benefit block says how many of its regions a nonzero, unique-highest
     keyConf decided, the rest having taken the first flipping alternative in list order
     (pass 2's H-7.12-14);
  2. the report identifies the batch_analyze file it ran by path, size and sha256 (H-7.12-18).

The rows are made up; no executable is run and no corpus is read.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_measure_joint_probe_summary -v
"""
from __future__ import annotations

import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import measure_joint_probe as mjp             # noqa: E402


def _row(alts, dcml_root=7, argmax_root=0):
    return {"stem": "s", "startTick": 0, "dur": 480, "dcmlRoot": dcml_root,
            "argmaxRoot": argmax_root, "keySeqMargin": 2.0, "alts": alts,
            "isPedalPoint": False, "prodRoot": argmax_root, "bassPc": argmax_root,
            "carryRoots": [], "argmaxKeyIdent": None, "gtGlobalKey": None, "gtLocalKey": None,
            "ourKeyStr": None}


class TopAlternativeIsQualified(unittest.TestCase):
    def test_keyconf_decided_count(self):
        rows = [
            # keyConf all zero: max() takes the first flipping alternative (root 7: corr)
            _row([{"root": 7, "keyConf": 0.0}, {"root": 5, "keyConf": 0.0}]),
            # a unique nonzero keyConf decides (root 5: neutral)
            _row([{"root": 7, "keyConf": 0.2}, {"root": 5, "keyConf": 0.6}]),
            # a tie at the top: not decided by keyConf
            _row([{"root": 7, "keyConf": 0.4}, {"root": 5, "keyConf": 0.4}]),
        ]
        block = mjp._summarize(rows)["benefit_top_alt_flip"]
        self.assertEqual(block["n"], 3)
        self.assertEqual(block["n_top_decided_by_keyconf"], 1)
        self.assertEqual(block.get("corr", 0), 2)
        self.assertEqual(block.get("neutral", 0), 1)


class TheExecutableIsIdentified(unittest.TestCase):
    def test_path_size_and_sha256(self):
        with tempfile.TemporaryDirectory() as td:
            exe = Path(td) / "batch_analyze.exe"
            exe.write_bytes(b"made-up executable bytes")
            ident = mjp._instrument(exe)
        self.assertEqual(ident["path"], str(exe.resolve()))
        self.assertEqual(ident["size"], len(b"made-up executable bytes"))
        self.assertEqual(ident["sha256"], hashlib.sha256(b"made-up executable bytes").hexdigest())


if __name__ == "__main__":
    unittest.main()
