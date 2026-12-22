#!/usr/bin/env python3
"""
test_run_bach_preset_score_files.py — the rule that picks a corpus's scores has one home,
run_bach_preset.score_xml_files, which run_bach_preset's main and measure_joint_probe's main call
(fix plan run 7, piece X2; pass 2's H-7.12-4, #6).

The rule: every *.xml directly in the folder except the *_m21.xml files inject_m21_rn.py writes,
sorted. It was typed inline in each tool. No corpus or executable is read: a temporary folder.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_run_bach_preset_score_files -v
"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import run_bach_preset as rbp                 # noqa: E402


class TheScoreRule(unittest.TestCase):
    def test_xml_files_but_the_m21_copies_sorted(self):
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            for name in ("bwv2.6.xml", "bwv1.6.xml", "bwv1.6_m21.xml", "bwv1.6.ours.json",
                         "notes.txt"):
                (d / name).write_text("x", encoding="utf-8")
            (d / "sub").mkdir()
            (d / "sub" / "bwv3.xml").write_text("x", encoding="utf-8")
            got = [p.name for p in rbp.score_xml_files(d)]
            self.assertEqual(got, ["bwv1.6.xml", "bwv2.6.xml"])
            self.assertEqual(rbp.score_xml_files(str(d)), rbp.score_xml_files(d))  # str or Path

    def test_the_tools_call_the_home(self):
        # The two mains read the rule from run_bach_preset rather than typing it (source check:
        # running either main needs an executable and a corpus).
        for name, copies in (("run_bach_preset.py", 1), ("measure_joint_probe.py", 0)):
            src = (_TOOLS_DIR / name).read_text(encoding="utf-8")
            with self.subTest(tool=name):
                self.assertIn("score_xml_files(corpus_dir)", src)
                # the rule's text only in the helper itself
                self.assertEqual(src.count('endswith("_m21")'), copies)


if __name__ == "__main__":
    unittest.main()
