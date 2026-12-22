"""The leave-out list, the missing-score stop and the changed-score warning (the user's rulings of
2026-12-22, 06:29: Q1 (b) and Q2 (b), the leave-out list, OI-405; Q6 (b), a missing score stops
the gate and a changed score warns; and of 2026-12-22, 11:33: Q1 (a) and Q2 (d), bwv245.40, bwv279
and bwv190.7 added to the list).

  * tools/wir_placement_exclusions.json lists exactly the ten ruled stems, each with its two
    fields, its reason and OI-405; load_wir_regions returns no regions for a listed stem, and dcml_parser prints one
    stderr line at the process's exit naming the listed stems it was asked for;
  * a stem whose score is not where find_score_file looks stops load_wir_regions with
    WirScoreMissing naming the stem, and is named on stderr at exit even when the reader catches
    the stop;
  * robust_stop_diff.py names each stem whose score hash differs from the reference's, and says
    once that a reference without per-stem score hashes cannot be compared. No ignored data is
    read: the WiR tree, the scores and the gate folders are made up in temporary folders.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

_TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_TOOLS))

import dcml_parser as dcml  # noqa: E402

FIX = Path(__file__).resolve().parent / "fixtures" / "wir_placement"
# ruled 2026-12-22, 06:29 (Q1 (b), Q2 (b)): the first seven; ruled 2026-12-22, 11:33: bwv245.40 and
# bwv279 (Q1 (a)), bwv190.7 (Q2 (d))
RULED = {"bwv244.40", "bwv348", "bwv140.7", "bwv324", "bwv48.3", "bwv374", "bwv62.6",
         "bwv245.40", "bwv279", "bwv190.7"}
_PRESETS = ["baroque", "jazz", "default"]


class TestLeaveOutList(unittest.TestCase):

    def test_the_committed_list_is_the_ruled_ten(self):
        data = json.loads(Path(dcml.WIR_EXCLUSIONS_PATH).read_text(encoding="utf-8"))
        self.assertEqual(len(RULED), 10)
        self.assertEqual(set(data["stems"]), RULED)
        for stem, entry in data["stems"].items():
            with self.subTest(stem=stem):
                self.assertEqual(set(entry), {"reason", "open_item"})
                self.assertEqual(entry["open_item"], "OI-405")
                self.assertTrue(entry["reason"].strip())
        self.assertEqual(set(dcml.wir_left_out_stems()), RULED)

    def test_a_listed_stem_gives_no_regions_and_is_named_once_at_exit(self):
        code = textwrap.dedent(f"""
            import sys
            sys.path.insert(0, {str(_TOOLS)!r})
            import dcml_parser as dcml
            for stem in ("bwv62.6", "bwv348", "bwv62.6"):
                assert dcml.load_wir_regions("no-such-wir-folder", stem) == [], stem
            st = dcml.wir_placement_status("no-such-wir-folder", "bwv62.6")
            assert st["left_out"] and not st["placed"], st
            assert dcml.load_wir_regions("no-such-wir-folder", "probe_not_listed") == []
            print("done")
        """)
        r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(r.stdout.strip(), "done")
        lines = [ln for ln in r.stderr.splitlines() if ln.strip()]
        self.assertEqual(len(lines), 1, r.stderr)
        self.assertIn("left out of the graded set", lines[0])
        self.assertIn("OI-405", lines[0])
        self.assertTrue(lines[0].endswith("bwv348, bwv62.6"), lines[0])
        self.assertNotIn("probe_not_listed", lines[0])


class TestMissingScoreStops(unittest.TestCase):

    def test_missing_score(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, True)
        d = tmp / "wir" / "Corpus" / "Early_Choral" / "Bach,_Johann_Sebastian" / "Chorales" / "000"
        d.mkdir(parents=True)
        shutil.copyfile(FIX / "bwv10.7.analysis.txt", d / "analysis.txt")
        (d / "remote.json").write_text(json.dumps({"music21": ["probe_w_noscore.mxl"]}),
                                       encoding="utf-8")
        (tmp / "scores").mkdir()
        with self.assertRaises(dcml.WirScoreMissing) as cm:
            dcml.load_wir_regions(str(tmp / "wir"), "probe_w_noscore",
                                  score_root=str(tmp / "scores"))
        self.assertEqual(cm.exception.stem, "probe_w_noscore")
        self.assertIn("probe_w_noscore", str(cm.exception))
        self.assertIn("no score found", cm.exception.reason)
        st = dcml.wir_placement_status(str(tmp / "wir"), "probe_w_noscore",
                                       score_root=str(tmp / "scores"))
        self.assertFalse(st["placed"])
        self.assertFalse(st["left_out"])

    def test_a_stopped_stem_is_named_at_exit_even_when_the_reader_catches_it(self):
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, True)
        d = tmp / "wir" / "Corpus" / "Early_Choral" / "Bach,_Johann_Sebastian" / "Chorales" / "000"
        d.mkdir(parents=True)
        shutil.copyfile(FIX / "bwv10.7.analysis.txt", d / "analysis.txt")
        (d / "remote.json").write_text(json.dumps({"music21": ["probe_w_noscore.mxl"]}),
                                       encoding="utf-8")
        (tmp / "scores").mkdir()
        code = textwrap.dedent(f"""
            import sys
            sys.path.insert(0, {str(_TOOLS)!r})
            import dcml_parser as dcml
            try:
                dcml.load_wir_regions({str(tmp / "wir")!r}, "probe_w_noscore",
                                      score_root={str(tmp / "scores")!r})
            except Exception:
                pass
        """)
        r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        lines = [ln for ln in r.stderr.splitlines() if ln.strip()]
        self.assertEqual(len(lines), 1, r.stderr)
        self.assertIn("stopped on", lines[0])
        self.assertTrue(lines[0].endswith("probe_w_noscore"), lines[0])


_TOOL = _TOOLS / "robust_stop_diff.py"
_RUN = "bwv1.6@0  [0,480) dur=   480  our=CMaj(0) -> dcml_root=7  cls=b"


def _write_side(folder: Path, score_map, reference: bool):
    folder.mkdir(parents=True, exist_ok=True)
    cov = {"wir_covered": 2, "wir_parse_fail": 0, "wir_parse_fail_stems": [],
           "wir_source_sha256": "0" * 64}
    if score_map is not None:
        cov["wir_score_sha256_by_stem"] = score_map
    agg = {"scored_dur": 9600, "unscored_dur": 0, "b_cls_b_dur": 480, "b_cls_a_dur": 0,
           "b_key_agree": 4800, "b_key_agree_local": 4800, "b_key_fail": 0}
    summary = {p: {"agg": agg, "coverage": cov} for p in _PRESETS}
    for p in _PRESETS:
        (folder / f"{p}_variant_b_root_fail_runs.txt").write_text(
            f"=== {p} ===\n(count = 1; identity = stem@runStartTick)\n{_RUN}\n", encoding="utf-8")
    (folder / "summary.json").write_text(json.dumps(summary), encoding="utf-8")
    if reference:
        presets = {p: {"scored_dur": 9600, "unscored_dur": 0, "class_b_root_disagree_dur": 480,
                       "class_a_root_disagree_dur": 0, "key_agree_pct": 50.0,
                       "key_agree_pct_local": 50.0, "key_parse_fail_pct": 0.0,
                       "coverage": {k: v for k, v in cov.items()
                                    if k != "wir_score_sha256_by_stem"}} for p in _PRESETS}
        (folder / "manifest.json").write_text(json.dumps({"presets": presets}), encoding="utf-8")


class TestChangedScoreWarns(unittest.TestCase):

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def _run(self, ref_map, cand_map):
        _write_side(self.root / "ref", ref_map, True)
        _write_side(self.root / "cand", cand_map, False)
        r = subprocess.run([sys.executable, str(_TOOL), "--reference", str(self.root / "ref"),
                            "--candidate", str(self.root / "cand")], capture_output=True)
        return r.returncode, r.stdout.decode("utf-8").replace("\r\n", "\n")

    def test_a_changed_score_is_named_and_does_not_fail(self):
        rc, out = self._run({"bwv1.6": "a" * 64, "bwv2.6": "b" * 64},
                            {"bwv1.6": "a" * 64, "bwv2.6": "c" * 64})
        self.assertEqual(rc, 0, out)
        for p in _PRESETS:
            block = out.split(f"=== {p} ===\n", 1)[1].split("\n=== ", 1)[0]
            self.assertIn("!! SCORE CHANGED: bwv2.6", block)
            self.assertNotIn("bwv1.6 —", block)
        self.assertEqual(out.count("SCORE CHANGED"), 3)
        self.assertIn("\nOVERALL: PASS", out)

    def test_a_reference_without_score_hashes_says_so_once(self):
        rc, out = self._run(None, {"bwv1.6": "a" * 64})
        self.assertEqual(rc, 0, out)
        self.assertEqual(out.count("the reference records no per-stem score hashes"), 1)
        self.assertNotIn("SCORE CHANGED", out)

    def test_equal_scores_say_nothing(self):
        rc, out = self._run({"bwv1.6": "a" * 64}, {"bwv1.6": "a" * 64})
        self.assertEqual(rc, 0, out)
        self.assertNotIn("SCORE", out.replace("SCORED", ""))


if __name__ == "__main__":
    unittest.main()
