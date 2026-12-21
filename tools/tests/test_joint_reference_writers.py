#!/usr/bin/env python3
"""The joint reference generators refuse to overwrite their tracked output and stamp what they write (OI-391).

The three generators of the references the batch_analyze joint drivers read —
tools/joint_estimator/gen_note_events.py (note_events/note_events.json + note_events_summary.txt),
gen_decode_parity_ref.py (decode_parity_ref.json) and gen_posterior_slice.py (posterior_slice_ref.json) —
each, per writer: (1) refuse, before any work, while an output exists and --update-reference is not given,
leaving the file byte-unchanged; (2) write with --update-reference; (3) stamp the repository's HEAD at run
time and whether the tree was clean. Every output path is redirected to a temporary folder and the
expensive steps (music21 parsing, the decodes) are replaced by small stand-ins, so no tracked file is
touched and no ignored data folder is needed. A stand-in that raises proves the refusal comes before
any work.
"""
from __future__ import annotations

import contextlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

_TOOLS_DIR = Path(__file__).resolve().parent.parent
_JE_DIR = _TOOLS_DIR / "joint_estimator"
_REPO = _TOOLS_DIR.parent
sys.path.insert(0, str(_TOOLS_DIR))
sys.path.insert(0, str(_JE_DIR))

import gen_note_events as gne        # noqa: E402
import gen_decode_parity_ref as gdp  # noqa: E402
import gen_posterior_slice as gps    # noqa: E402


def _git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(_REPO), *args], capture_output=True, text=True,
                          check=True).stdout


def _must_not_run(*_a, **_k):
    raise AssertionError("work started before the overwrite guard")


class _TmpCase(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.tmp = Path(self._td.name)

    def tearDown(self):
        self._td.cleanup()

    def assertRefused(self, fn, *paths_unchanged):
        before = {p: p.read_bytes() for p in paths_unchanged if p.exists()}
        with self.assertRaises(SystemExit) as cm, contextlib.redirect_stdout(io.StringIO()):
            fn()
        self.assertIn("REFUSED", str(cm.exception))
        self.assertIn("--update-reference", str(cm.exception))
        for p, b in before.items():
            self.assertEqual(p.read_bytes(), b, f"{p} changed although the run was refused")

    def assertStamped(self, prov: dict, head_key: str):
        self.assertEqual(prov[head_key], _git("rev-parse", "HEAD").strip())
        expected_clean = _git("status", "--porcelain", "--untracked-files=no").strip() == ""
        self.assertIs(prov["instrument_tree_clean"], expected_clean)


class TheSharedGuard(_TmpCase):
    def test_refuses_an_existing_file_without_the_option(self):
        f = self.tmp / "ref.json"
        f.write_text("old", encoding="utf-8")
        self.assertRefused(lambda: gne.refuse_overwrite([f], False), f)

    def test_passes_with_the_option_or_when_absent(self):
        f = self.tmp / "ref.json"
        gne.refuse_overwrite([f], False)          # absent: nothing to overwrite
        f.write_text("old", encoding="utf-8")
        gne.refuse_overwrite([f], True)           # present, but asked for

    def test_tree_clean_reads_tracked_changes_only(self):
        expected = _git("status", "--porcelain", "--untracked-files=no").strip() == ""
        self.assertIs(gne.git_tree_clean(), expected)


class GenDecodeParityRef(_TmpCase):
    def test_refused_before_any_work(self):
        art = self.tmp / "decode_parity_ref.json"
        art.write_text("old", encoding="utf-8")
        with mock.patch.object(gdp, "ART_PATH", art), \
                mock.patch.object(gdp, "_selected_weights", _must_not_run), \
                mock.patch.object(gdp, "_decode_all", _must_not_run):
            self.assertRefused(lambda: gdp.main([]), art)

    def test_written_with_the_option_and_stamped(self):
        art = self.tmp / "decode_parity_ref.json"
        art.write_text("old", encoding="utf-8")
        decoded = {"s1": {"total_score": -1.0, "n_segments": 0, "sig_fifths": 0,
                          "declared_mode": "major", "segments": []}}
        with mock.patch.object(gdp, "ART_PATH", art), \
                mock.patch.object(gdp, "_selected_weights", lambda: ({"w": 1.0}, "start0", 0.5)), \
                mock.patch.object(gdp, "_decode_all", lambda w, label: (decoded, {"corpus_git_hash": "h"}, 0.0)), \
                mock.patch.object(gdp.pd, "identity_weights", lambda: {"w": 0.0}), \
                contextlib.redirect_stdout(io.StringIO()):
            gdp.main(["--update-reference"])
        out = json.loads(art.read_text(encoding="utf-8"))
        self.assertEqual(out["selected_weights"], {"w": 1.0})
        self.assertEqual(out["selected"], decoded)
        self.assertStamped(out["provenance"], "instrument_commit")


def _fake_slice_arm():
    seg = {"i": 0, "j": 1, "span": [0, 480], "committed_key": "C", "committed_class": "I",
           "committed_root_pc": 0, "degree": "I", "quality": "M", "inversion": 0, "target": None,
           "key_axis": {"keys": ["C"], "scores": [-1.0], "committed": 0},
           "chord_axis": {"classes": ["I"], "scores": [-1.0], "committed": 0}}
    return {"s1": {"n_segments": 1, "total_score": -1.0, "sig_fifths": 0, "declared_mode": "major",
                   "seg_tuples": [], "posterior": [], "segments": [seg]}}


class GenPosteriorSlice(_TmpCase):
    def _patched(self, art):
        return [mock.patch.object(gps, "ART_PATH", art),
                mock.patch.object(gps.pd, "load_pieces", lambda: ({"s1": None}, {"corpus_git_hash": "h"})),
                mock.patch.object(gps.pd, "identity_weights", lambda: {}),
                mock.patch.object(gps, "build_arm",
                                  lambda w, stems, need_chord=True: (_fake_slice_arm(), {"corpus_git_hash": "h"})),
                mock.patch.object(gps, "establish_a",
                                  lambda arm: (True, {"s5_unaffected": 1, "exceptions": []})),
                mock.patch.object(gps, "establish_b", lambda arm: (True, {"pieces_compared": 1}))]

    def test_refused_before_any_work(self):
        art = self.tmp / "posterior_slice_ref.json"
        art.write_text("old", encoding="utf-8")
        with mock.patch.object(gps, "ART_PATH", art), \
                mock.patch.object(gps.pd, "load_pieces", _must_not_run), \
                mock.patch.object(gps, "build_arm", _must_not_run):
            self.assertRefused(lambda: gps.main([]), art)

    def test_subset_dry_run_is_not_refused_and_writes_nothing(self):
        art = self.tmp / "posterior_slice_ref.json"
        art.write_text("old", encoding="utf-8")
        with contextlib.ExitStack() as st:
            for p in self._patched(art):
                st.enter_context(p)
            st.enter_context(contextlib.redirect_stdout(io.StringIO()))
            gps.main(["--stems", "s1"])
        self.assertEqual(art.read_text(encoding="utf-8"), "old")

    def test_written_with_the_option_and_stamped(self):
        art = self.tmp / "posterior_slice_ref.json"
        art.write_text("old", encoding="utf-8")
        with contextlib.ExitStack() as st:
            for p in self._patched(art):
                st.enter_context(p)
            st.enter_context(contextlib.redirect_stdout(io.StringIO()))
            gps.main(["--update-reference"])
        out = json.loads(art.read_text(encoding="utf-8"))
        self.assertEqual(out["pieces"]["s1"]["segments"][0]["key_scores"], [-1.0])
        self.assertStamped(out["provenance"], "instrument_commit")


_COVERED = ("bwv145.5", "bwv352", "bwv254")   # main() reconciles these three by name


def _fake_note_record(stem):
    return {"stem": stem, "meter": [4, 4], "n_quarter": 4, "multi_meter": False, "beat_fallbacks": 0,
            "notes": [], "events": []}


class GenNoteEvents(_TmpCase):
    def _paths(self):
        out_dir = self.tmp / "note_events"
        out_dir.mkdir()
        return out_dir, out_dir / "note_events.json", out_dir / "note_events_summary.txt"

    def test_refused_before_any_work_when_either_output_exists(self):
        out_dir, out_json, out_summary = self._paths()
        for existing in (out_json, out_summary):
            for p in (out_json, out_summary):
                if p.exists():
                    p.unlink()
            existing.write_text("old", encoding="utf-8")
            with mock.patch.object(gne, "OUT_DIR", out_dir), \
                    mock.patch.object(gne, "OUT_JSON", out_json), \
                    mock.patch.object(gne, "OUT_SUMMARY", out_summary), \
                    mock.patch.object(gne, "FOLD_ARTIFACT", self.tmp / "absent_fold.json"), \
                    mock.patch.object(gne, "extract_stem", _must_not_run):
                self.assertRefused(lambda: gne.main([]), existing)

    def test_written_with_the_option_and_stamped(self):
        out_dir, out_json, out_summary = self._paths()
        prior = {"provenance": {}, "pieces": {s: _fake_note_record(s) for s in _COVERED}}
        out_json.write_text(json.dumps(prior), encoding="utf-8")
        out_summary.write_text("old", encoding="utf-8")
        fold = self.tmp / "fold_assignment.json"
        fold.write_text(json.dumps({"stem_index": {s: 0 for s in _COVERED}}), encoding="utf-8")
        recon = {"pc_constant_regions": 1, "matched": 1, "cited_clean_region": None, "mismatch": None}
        with mock.patch.object(gne, "OUT_DIR", out_dir), \
                mock.patch.object(gne, "OUT_JSON", out_json), \
                mock.patch.object(gne, "OUT_SUMMARY", out_summary), \
                mock.patch.object(gne, "FOLD_ARTIFACT", fold), \
                mock.patch.object(gne, "extract_stem", _fake_note_record), \
                mock.patch.object(gne, "reconcile_stem", lambda stem, packed: dict(recon)), \
                mock.patch.object(gne, "_rel", lambda p: Path(p).as_posix()), \
                contextlib.redirect_stdout(io.StringIO()):
            gne.main(["--update-reference"])
        out = json.loads(out_json.read_text(encoding="utf-8"))
        self.assertEqual(sorted(out["pieces"]), sorted(_COVERED))
        self.assertNotEqual(out_summary.read_text(encoding="utf-8"), "old")
        self.assertStamped(out["provenance"], "corpus_git_hash")   # this file's run-time HEAD field


if __name__ == "__main__":
    unittest.main()
