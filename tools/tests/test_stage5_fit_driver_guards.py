#!/usr/bin/env python3
"""
test_stage5_fit_driver_guards.py — the Stage-5 fit driver's guards (fix plan run 6, piece K4).

  1. The post-scoring rule list equals the loader's table (H-7.15-6): POST_SCORING_RULES is read
     against ruleNameTable() in src/composing/analysis/param/paramoverride.cpp, so a name the loader
     rejects (it throws on a `disable_rule` line naming it) cannot sit in the audit's default list.
  2. OI-391's rule (the user's ruling of 2026-12-21, 23:37): a run refuses, before any work, to
     truncate, overwrite or append to an output that exists and is tracked by git, unless given
     --update-reference; an untracked output is not refused. The tracked files used here are the
     committed ledgers under tools/fit_ledgers, which are read and compared byte for byte, never
     written: the evaluation and Path.unlink are replaced by stand-ins that raise, so the code before
     the fix (which truncated or appended) stops at the stand-in instead of touching the file.
  3. The stamps (H-7.15-3): a fit run's compact ledger lines carry the run's provenance, and the
     scratch ledger's rows carry its time and instruments (no constant 'unstamped'). Every output is
     written into a temporary folder; the evaluation is a stand-in, so nothing is regenerated.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_stage5_fit_driver_guards -v
"""

from __future__ import annotations

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

_TOOLS_DIR = Path(__file__).resolve().parent.parent
_ROOT = _TOOLS_DIR.parent
sys.path.insert(0, str(_TOOLS_DIR))

import stage5_fit_driver as drv   # noqa: E402

PARAMOVERRIDE_CPP = _ROOT / "src" / "composing" / "analysis" / "param" / "paramoverride.cpp"
AUDIT_LEDGER = _ROOT / "tools" / "fit_ledgers" / "stage5_rule_dissolution_audit.jsonl"
FIT_LEDGER = _ROOT / "tools" / "fit_ledgers" / "stage5_fit_kGateIMargin.jsonl"


class _WorkStarted(Exception):
    """Raised by the stand-ins: the run went past the point where it should have refused."""


def _loader_rule_names():
    text = PARAMOVERRIDE_CPP.read_text(encoding="utf-8")
    m = re.search(r"ruleNameTable\(\)\s*\{.*?kNames\s*=\s*\{(.*?)\};", text, re.S)
    if m is None:
        raise AssertionError("ruleNameTable()'s kNames initializer not found in paramoverride.cpp")
    return re.findall(r'"([^"]+)"', m.group(1))


class RuleListMatchesLoader(unittest.TestCase):

    def test_rule_list_equals_loader_table(self):
        self.assertEqual(drv.POST_SCORING_RULES, _loader_rule_names())


class RefusesCommittedOutputs(unittest.TestCase):

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def _run_main(self, argv):
        with mock.patch.object(sys, "argv", ["stage5_fit_driver.py"] + argv), \
             mock.patch.object(drv, "evaluate", side_effect=_WorkStarted("evaluate")), \
             mock.patch.object(drv, "SCRATCH_LEDGER_DIR", self.tmp / "reports"), \
             mock.patch.object(Path, "unlink", side_effect=_WorkStarted("unlink")):
            drv.main()

    def _assert_refused(self, argv, ledger):
        before = ledger.read_bytes()
        with self.assertRaises(SystemExit) as cm:
            self._run_main(argv)
        self.assertIn("REFUSED", str(cm.exception))
        self.assertIn("--update-reference", str(cm.exception))
        self.assertEqual(ledger.read_bytes(), before)

    def test_audit_refuses_to_truncate_the_committed_ledger(self):
        self._assert_refused(["audit", "--scratch", str(self.tmp / "s")], AUDIT_LEDGER)

    def test_resumed_audit_refuses_to_append_to_the_committed_ledger(self):
        self._assert_refused(["audit", "--resume", "--scratch", str(self.tmp / "s")], AUDIT_LEDGER)

    def test_fit_refuses_to_append_to_a_committed_ledger(self):
        self._assert_refused(["fit", "--param", "kGateIMargin", "--scratch", str(self.tmp / "s")],
                             FIT_LEDGER)

    def test_untracked_output_is_not_refused(self):
        scratch_out = self.tmp / "scratch_ledger.jsonl"
        scratch_out.write_text("{}\n", encoding="utf-8")
        drv.refuse_tracked_overwrite([scratch_out], False)   # no SystemExit

    def test_update_reference_lets_a_tracked_output_through(self):
        drv.refuse_tracked_overwrite([AUDIT_LEDGER], True)   # no SystemExit


class StampsEveryRow(unittest.TestCase):

    PROV = {"head_at_run": "abc1234", "tree_clean_at_run": True, "utc_at_run": "2026-12-22T00:00:00Z",
            "batch_analyze_sha256": "b" * 64, "scores_sha256": "c" * 64}

    @staticmethod
    def _fake_evaluate(perturb, preset, scratch_root, a8_out, baseline=None, perturb_frozen=False,
                       scores_file=None, disable_rules=None):
        m = {"root_pct": 66.0, "rn_pct": 50.0, "key_pct": 80.0, "batch_gate": 54,
             "cls_b_dur": 100, "cls_a_dur": 10, "cases": {}}
        row = {"preset": preset, "vector": dict(perturb), "objective_root_pct": 66.0,
               "tracked": {"rn_pct": 50.0, "key_pct": 80.0}, "batch_gate": 54,
               "cls_b_dur": 100, "cls_a_dur": 10}
        if baseline is not None:
            row["constraints"] = {"new_class_b_batch_cases": [], "class_b_dur_delta": 0,
                                  "class_b_nonincrease_ok": True, "no_new_class_b_ok": True}
            row["objective_delta"] = 0.0
        return row, m

    def test_fit_lines_and_scratch_rows_carry_the_run_stamp(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            out = tmp / "fit_<param>.jsonl"
            argv = ["stage5_fit_driver.py", "fit", "--param", "kGateIMargin", "--coarse-steps", "2",
                    "--refine-rounds", "0", "--scratch", str(tmp / "s"), "--out", str(out)]
            with mock.patch.object(sys, "argv", argv), \
                 mock.patch.object(drv, "evaluate", side_effect=self._fake_evaluate), \
                 mock.patch.object(drv, "SCRATCH_LEDGER_DIR", tmp / "reports"), \
                 mock.patch.object(drv, "run_provenance", return_value=dict(self.PROV), create=True):
                drv.main()
            lines = [json.loads(s) for s in
                     (tmp / "fit_kGateIMargin.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertEqual(len(lines), 2)
            for rec in lines:
                self.assertEqual(rec.get("_provenance"), self.PROV)
            rows = [json.loads(s) for s in
                    (tmp / "reports" / "stage5_fit_ledger.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertEqual(len(rows), 2)
            for row in rows:
                self.assertEqual(row["_timestamp"], self.PROV["utc_at_run"])
                self.assertEqual(row["_instruments"]["head_at_run"], self.PROV["head_at_run"])
                self.assertEqual(row["_instruments"]["scores_sha256"], self.PROV["scores_sha256"])

    def test_scores_fingerprint_reads_names_and_contents(self):
        with tempfile.TemporaryDirectory() as d:
            tmp = Path(d)
            self.assertIsNone(drv.scores_fingerprint(tmp))
            (tmp / "a.xml").write_bytes(b"<a/>")
            (tmp / "b.xml").write_bytes(b"<b/>")
            first = drv.scores_fingerprint(tmp)
            self.assertRegex(first, r"^[0-9a-f]{64}$")
            self.assertEqual(drv.scores_fingerprint(tmp), first)
            (tmp / "b.xml").write_bytes(b"<b2/>")
            self.assertNotEqual(drv.scores_fingerprint(tmp), first)


if __name__ == "__main__":
    unittest.main()
