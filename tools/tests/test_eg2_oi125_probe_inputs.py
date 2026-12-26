#!/usr/bin/env python3
"""
test_eg2_oi125_probe_inputs.py — what tools/cc_oi125_extrapolation_probe.py checks before it counts
(fix plan run 6, piece K7):

  1. each corpus is validated at the read (H-7.7-31);
  2. a stem a load failure drops is counted and named (H-7.7-32).

Every corpus is a temporary folder with a made-up manifest, and no score or annotation is read.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_eg2_oi125_probe_inputs -v
"""
from __future__ import annotations

import contextlib
import hashlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import characterise_bir_false as cbf          # noqa: E402
import run_bach_preset as rbp                  # noqa: E402  (the manifest's name's one home, OI-409)
import cc_oi125_extrapolation_probe as oi125   # noqa: E402


def _corpus(folder: Path, arm: str, files: dict) -> Path:
    """A corpus folder holding `files` ({stem: .ours.json text}) and a complete manifest."""
    folder.mkdir(parents=True, exist_ok=True)
    scores = {}
    for stem, text in files.items():
        p = folder / f"{stem}.ours.json"
        p.write_text(text, encoding="utf-8")
        scores[stem] = {"status": "OK", "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
    manifest = {"schema": 2, "preset": "Baroque", "git_hash": "h", "complete": True,
                "expected_count": len(files), "ours_count": len(files),
                "inference_arm": arm, "scores": scores}
    (folder / rbp.MANIFEST_NAME).write_text(json.dumps(manifest), encoding="utf-8")
    return folder


class _Tmp(unittest.TestCase):
    def setUp(self):
        self._td = tempfile.TemporaryDirectory()
        self.addCleanup(self._td.cleanup)
        self.tmp = Path(self._td.name)


class Oi125ChecksItsCorpus(_Tmp):
    def _run(self):
        out = io.StringIO()
        with mock.patch.object(oi125, "_ROOT", self.tmp), \
                mock.patch.object(oi125, "PRESETS", ["baroque"]), \
                contextlib.redirect_stdout(out):
            rc = oi125.main()
        return rc, out.getvalue()

    def test_a_corpus_without_a_manifest_is_refused(self):
        (self.tmp / "tools" / "corpus" / "baroque").mkdir(parents=True)
        with self.assertRaises(cbf.CorpusValidationError):
            self._run()

    def test_a_skipped_stem_is_counted_and_named(self):
        _corpus(self.tmp / "tools" / "corpus" / "baroque", "joint", {"s1": "{"})
        rc, out = self._run()
        self.assertEqual(rc, 0)
        self.assertIn("stems skipped by a load failure       : 1", out)
        self.assertIn("'s1'", out)


if __name__ == "__main__":
    unittest.main()
