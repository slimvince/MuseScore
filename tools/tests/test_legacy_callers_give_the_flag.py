#!/usr/bin/env python3
"""
test_legacy_callers_give_the_flag.py — the scripts that need batch_analyze's old analysis ask for it
(fix plan run 13, piece K; OI-488).

Since fix plan run 12 batch_analyze runs the joint analysis by default and refuses an option only the
old analysis reads without --legacy-analysis. Held here, until the old analysis is deleted:

  1. every script that starts batch_analyze with such an option gives --legacy-analysis with it, on both
     its launch routes (Git Bash and direct). The options are read from isLegacyOnlyOption in
     tools/batch_analyze.cpp, not copied;
  2. the Stage-5 fit driver runs the old analysis for its baseline too, and its measurement demands that
     arm; the two readers that compare a regen or a probe with tools/corpus/<preset> refuse a corpus of
     the joint analysis before any work;
  3. run_dlc_baseline runs one analysis per run: an override without --legacy-analysis is a usage error,
     and a folder whose files are the other analysis's is not scored.

No program is run: the process start is replaced by a stand-in that records the command. That the real
program accepts such a launch is test_check_parity_launcher.py's last class.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_legacy_callers_give_the_flag -v
"""
from __future__ import annotations

import contextlib
import io
import json
import re
import shlex
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))
sys.path.insert(0, str(_TOOLS_DIR / "audit" / "l3"))

import c1_gen_substrate                       # noqa: E402
import check_parity                           # noqa: E402
import classify_key_disagreement              # noqa: E402
import compare_l6_oracle                      # noqa: E402
import compare_progressions_oracle            # noqa: E402
import decode_chord_corpus                    # noqa: E402
import decode_keymode_corpus                  # noqa: E402
import measure_fanout                         # noqa: E402
import measure_joint_probe                    # noqa: E402
import measure_l3_firerate                    # noqa: E402
import run_bach_preset as rbp                 # noqa: E402
import run_dlc_baseline as dlc                # noqa: E402
import stage5_2_2b_dlc_probe                  # noqa: E402
import stage5_2_2b_snapshot_preview           # noqa: E402
import stage5_2_2d_surface                    # noqa: E402
import stage5_2_2e_liveness                   # noqa: E402
import stage5_fit_driver as drv               # noqa: E402
import survey_1pc_dominant_slices             # noqa: E402

FLAG = "--legacy-analysis"
BASH = Path("C:/bash.exe")


def _legacy_only(option: str) -> bool:
    return option in _OPTIONS or option.startswith(_PREFIXES)


def _read_options():
    text = (_TOOLS_DIR / "batch_analyze.cpp").read_text(encoding="utf-8")
    body = re.search(r"static bool isLegacyOnlyOption\(.*?\n\}\n", text, re.S)
    if body is None:
        raise AssertionError("isLegacyOnlyOption not found in batch_analyze.cpp")
    options = re.search(r"kOptions \{(.*?)\};", body.group(0), re.S).group(1)
    return (frozenset(re.findall(r'"(--[a-z0-9-]+)"', options)),
            tuple(re.findall(r'startsWith\("(--[a-z-]+)"\)', body.group(0))))


_OPTIONS, _PREFIXES = _read_options()


def _commands(call) -> list[list[str]]:
    """The commands `call` starts, each as its words; none is run, and each reports failure."""
    seen = []

    def run(cmd, **_k):
        cmd = [str(c) for c in cmd]
        seen.append(shlex.split(cmd[2]) if cmd[1:2] == ["-c"] else cmd)
        return types.SimpleNamespace(returncode=1, stdout=b"", stderr=b"")

    quiet = io.StringIO()
    # platform.system() starts a process of its own the first time it is asked
    with mock.patch("platform.system", lambda: "Windows"), \
            mock.patch("subprocess.run", run), contextlib.redirect_stdout(quiet), \
            contextlib.redirect_stderr(quiet), contextlib.suppress(RuntimeError):
        call()
    return seen


class EveryCallerGivesTheFlag(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.tmp = Path(self._tmp.name)
        self.exe, self.score = self.tmp / "ba.exe", self.tmp / "s.xml"
        self.out = self.tmp / "o.json"

    def _callers(self, bash):
        exe, score, out, tmp = self.exe, self.score, self.out, self.tmp
        item = (exe, score, "Baroque", tmp)
        yield "check_parity", lambda: check_parity._run_batch_analyze(exe, score, out, "Baroque", "batch")
        yield "measure_fanout", lambda: measure_fanout._collect_one(item)
        yield "measure_joint_probe", lambda: measure_joint_probe._collect_one(item)
        yield "classify_key_disagreement", lambda: classify_key_disagreement._run_probe_menus(*item)
        for flag in ("--dump-fullspine", "--dump-l6"):   # c1_gen_devbed runs the first of these too
            yield f"compare_l6_oracle {flag}", \
                lambda flag=flag: compare_l6_oracle._run_fullspine(exe, score, out, bash, 1, flag)
        yield "compare_progressions_oracle", \
            lambda: compare_progressions_oracle._run_dump(exe, score, out, bash)
        yield "decode_chord_corpus", lambda: decode_chord_corpus._run_one(exe, score, "Baroque")
        yield "decode_keymode_corpus", lambda: decode_keymode_corpus._run_one(exe, score, "Baroque")
        for kind in ("fs", "km"):
            yield f"c1_gen_substrate {kind}", lambda kind=kind: c1_gen_substrate._run_one(
                (kind, "Baroque", str(score), str(out), str(exe), str(bash) if bash else ""))
        yield "measure_l3_firerate", lambda: measure_l3_firerate.run_decode(str(score))
        yield "survey_1pc_dominant_slices", \
            lambda: survey_1pc_dominant_slices.run_one("c", score)
        for ov in (None, "ov.txt"):
            yield f"stage5_2_2b_snapshot_preview {ov}", \
                lambda ov=ov: stage5_2_2b_snapshot_preview.run("s.mscx", "o.json", ov)
        yield "stage5_2_2d_surface snapshots", \
            lambda: stage5_2_2d_surface.snapshot_preview(tmp / "ov.txt", tmp)
        yield "run_dlc_baseline", lambda: dlc._run_one(exe, score, out, bash, 1, "ov.txt", True)

    def test_every_caller(self):
        self.assertIn("--dump-regions", _OPTIONS)
        self.assertIn("--key-", _PREFIXES)
        for bash in (BASH, None):
            with mock.patch.object(rbp, "_find_git_bash", lambda: bash), \
                    mock.patch.object(decode_chord_corpus, "_find_git_bash", lambda: bash), \
                    mock.patch.object(decode_keymode_corpus, "_find_git_bash", lambda: bash), \
                    mock.patch.object(survey_1pc_dominant_slices, "OUT_ROOT", self.tmp):
                for name, call in self._callers(bash):
                    with self.subTest(caller=name, bash=bash is not None):
                        commands = _commands(call)
                        self.assertTrue(commands, "no command was started")
                        for words in commands:
                            self.assertTrue(any(_legacy_only(w) for w in words), words)
                            self.assertIn(FLAG, words)


class TheFitDriverIsOneAnalysis(unittest.TestCase):
    def test_baseline_and_override_regens(self):
        for override in (None, "C:/ov.txt"):
            with self.subTest(override=override):
                commands = _commands(lambda: drv.regen("Baroque", override, Path("C:/scratch")))
                self.assertEqual(len(commands), 1)
                self.assertIn(FLAG, commands[0])

    def test_the_measurement_demands_the_old_arm(self):
        commands = _commands(lambda: drv.measure("Baroque", Path("C:/scratch"), Path("C:/a8")))
        self.assertEqual(len(commands), 1)
        self.assertEqual(commands[0][commands[0].index("--expect-arm") + 1], rbp.ARM_LEGACY)

    def test_the_dlc_probes_baselines_too(self):
        with tempfile.TemporaryDirectory() as td, \
                mock.patch.object(stage5_2_2b_dlc_probe, "RESULTS", Path(td) / "none.json"), \
                mock.patch.object(stage5_2_2d_surface, "DLC_RESULTS", Path(td) / "none.json"), \
                mock.patch("builtins.print"):
            for override in (None, "C:/ov.txt"):
                for call in (lambda: stage5_2_2b_dlc_probe.run_cfg("c", override),
                             lambda: stage5_2_2d_surface.dlc_probe(override, "c")):
                    with self.subTest(override=override):
                        seen = []

                        def run(cmd, **_k):
                            seen.append(cmd)
                            return types.SimpleNamespace(returncode=1, stdout="", stderr="")

                        with mock.patch("subprocess.run", run):
                            call()
                        self.assertEqual(len(seen), 1)
                        self.assertIn(FLAG, seen[0])


def _corpus(folder: Path, analysis_path: str) -> None:
    folder.mkdir(parents=True)
    (folder / "s1.ours.json").write_text(json.dumps({"analysisPath": analysis_path, "regions": []}),
                                         encoding="utf-8")
    rbp._write_manifest(folder, "Baroque", {"s1": "OK"}, expected_count=1, git_hash="t", timestamp="t",
                        exe=None)


class ReadersOfTheCorpusRefuseTheOtherAnalysis(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.tmp = Path(self._tmp.name)
        for preset in ("baroque", "jazz", "default"):
            _corpus(self.tmp / "corpus" / preset, "joint")

    def _refused(self, call):
        err = io.StringIO()
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()), \
                self.assertRaises(SystemExit) as cm:
            call()
        self.assertEqual(cm.exception.code, 2)
        self.assertIn("WRONG INFERENCE ARM", err.getvalue())

    def test_liveness_before_it_empties_its_ledger(self):
        ledger = self.tmp / "ledger.jsonl"
        ledger.write_text("kept\n", encoding="utf-8")
        with mock.patch.object(stage5_2_2e_liveness, "CORPUS", self.tmp / "corpus"), \
                mock.patch.object(stage5_2_2e_liveness, "LEDGER", ledger), \
                mock.patch.object(stage5_2_2e_liveness, "SCRATCH", self.tmp / "scratch"), \
                mock.patch.object(drv, "regen", side_effect=AssertionError("a regen was started")):
            self._refused(stage5_2_2e_liveness.main)
        self.assertEqual(ledger.read_text(encoding="utf-8"), "kept\n")

    def test_classify_key_disagreement(self):
        (self.tmp / "s1.xml").write_text("<a/>", encoding="utf-8")
        argv = ["x", "--corpus-dir", str(self.tmp), "--a8-summary", "none", "--out", str(self.tmp / "r"),
                "--presets", "Baroque"]
        ckd = classify_key_disagreement
        with mock.patch.object(sys, "argv", argv), \
                mock.patch.object(rbp, "_find_batch_analyze", lambda _h: Path("ba.exe")), \
                mock.patch.object(ckd, "_load_a8_ref", lambda _p: {}), \
                mock.patch.object(ckd, "_preset_corpus_dir",
                                  lambda p: self.tmp / "corpus" / p.lower()), \
                mock.patch.object(ckd.concurrent.futures, "ProcessPoolExecutor",
                                  side_effect=AssertionError("work was started")):
            self._refused(ckd.main)


class RunDlcBaselineIsOneAnalysis(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.tmp = Path(self._tmp.name)
        (self.tmp / "dcml" / "c" / "MS3").mkdir(parents=True)
        (self.tmp / "dcml" / "c" / "MS3" / "s1.mscx").write_text("", encoding="utf-8")
        self.folder = self.tmp / "out" / "c"
        self.folder.mkdir(parents=True)
        self.launched = []
        self.scored = []

    def _write(self, name, analysis_path):
        (self.folder / f"{name}.ours.json").write_text(json.dumps({"analysisPath": analysis_path}),
                                                       encoding="utf-8")

    def _run(self, *args):
        def one(_exe, mscx, _out, _bash, _timeout, override=None, legacy=False):
            self.launched.append((override, legacy))
            self._write(mscx.stem, "batch" if legacy else "joint")
            return True

        def score(out_dir, _hdir):
            self.scored.append(sorted(p.name for p in out_dir.glob("*.ours.json")))

        err, code = io.StringIO(), 0
        with mock.patch.object(sys, "argv", ["x", "--corpora", "c", *args]), \
                mock.patch.object(dlc, "_DCML", self.tmp / "dcml"), \
                mock.patch.object(dlc, "_OUT_ROOT", self.tmp / "out"), \
                mock.patch.object(dlc, "_find_batch_analyze", lambda: Path("ba.exe")), \
                mock.patch.object(dlc, "_run_one", one), \
                mock.patch.object(dlc.crn, "score_corpus", score), \
                contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            try:
                dlc.main()
            except SystemExit as exc:
                code = exc.code
        results = self.tmp / "out" / "results.json"
        rec = json.loads(results.read_text(encoding="utf-8"))["c"] if results.exists() else None
        return code, rec, err.getvalue()

    def test_an_override_needs_the_flag(self):
        code, rec, err = self._run("--param-override", "ov.txt")
        self.assertEqual((code, rec, self.launched), (2, None, []))
        self.assertIn(FLAG, err)

    def test_the_record_names_the_analysis(self):
        for args, launched, arm in (((), (None, False), rbp.ARM_JOINT),
                                    ((FLAG,), (None, True), rbp.ARM_LEGACY),
                                    ((FLAG, "--param-override", "ov.txt"), ("ov.txt", True), rbp.ARM_LEGACY)):
            with self.subTest(args=args):
                self.launched, self.scored = [], []
                self._write("left_by_another_run", "batch" if arm == rbp.ARM_JOINT else "joint")
                code, rec, err = self._run(*args)
                self.assertEqual((code, self.launched, rec["inference_arm"]), (0, [launched], arm), err)
                self.assertEqual(self.scored, [["s1.ours.json"]], "only what this run wrote is scored")

    def test_files_of_the_other_analysis_are_not_scored(self):
        for left, observed in ((("s1", "batch"),), rbp.ARM_LEGACY), \
                              ((("s1", "joint"), ("s2", "batch")), rbp.ARM_MIXED):
            with self.subTest(observed=observed):
                self.scored = []
                for name, path in left:
                    self._write(name, path)
                code, rec, err = self._run("--skip-cpp")
                self.assertEqual((code, self.scored, rec["inference_arm"]), (1, [], observed), err)
                self.assertNotIn("root_agree_pct", rec)


if __name__ == "__main__":
    unittest.main()
