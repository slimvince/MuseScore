#!/usr/bin/env python3
"""a8's When in Rome source fingerprint never stands for a file it could not read
(tools/a8_rebaseline_measure.py; fix plan run 6, piece K8; pass-2 hit H-7.2-10, DT-23).

An OSError while reading a graded When in Rome file for the wir_source_sha256 fingerprint was
folded into empty bytes, with no counter and no message, so the published fingerprint could stand
for a source other than the one graded. Now the run ends, naming the stem and the file.

Every reader a8 calls is replaced by a stub (the corpus check, the loaders, the placement status,
the grid): the test reaches only the fingerprint step, on a made-up one-stem corpus in a
temporary folder whose When in Rome file does not exist. No ignored data is read.

Run:
    cd C:\\s\\MS && python -m unittest tools.tests.test_a8_wir_fingerprint_read -v
"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

_TOOLS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS))

import a8_rebaseline_measure as a8   # noqa: E402


class WirFingerprintRead(unittest.TestCase):
    def _measure(self, wir_file: Path):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            corpus = root / "corpus" / "baroque"
            corpus.mkdir(parents=True)
            (corpus / "probe01.ours.json").write_text("{}", encoding="utf-8")
            out = root / "out"
            out.mkdir()
            with mock.patch.object(a8.cbf, "validate_corpus_dir", return_value={}), \
                 mock.patch.object(a8.dcml, "wir_left_out_stems", return_value=set()), \
                 mock.patch.object(a8.cmp, "load_analysis", return_value=(None, [object()])), \
                 mock.patch.object(a8.dcml, "find_wir_file", return_value=str(wir_file)), \
                 mock.patch.object(a8.dcml, "load_wir_regions", return_value=[object()]), \
                 mock.patch.object(a8.dcml, "wir_placement_status",
                                   return_value={"placed": True, "score": None}), \
                 mock.patch.object(a8, "build_piece_grid",
                                   side_effect=lambda stem, *a: a8.PieceGrid(stem)), \
                 mock.patch.object(a8, "batch_gate_cases", return_value=[]):
                return a8.measure_preset("baroque", out, corpus_root=str(root / "corpus"),
                                         expect_arm="any")

    def test_an_unreadable_graded_file_ends_the_run(self):
        missing = Path(tempfile.gettempdir()) / "a8_k8_no_such_dir" / "analysis.txt"
        self.assertFalse(missing.exists())
        with self.assertRaises(SystemExit) as ctx:
            self._measure(missing)
        msg = str(ctx.exception.code)
        self.assertIn("probe01", msg)
        self.assertIn("cannot be read for the source fingerprint", msg)

    def test_a_readable_file_is_fingerprinted(self):
        with tempfile.TemporaryDirectory() as d:
            wir = Path(d) / "analysis.txt"
            wir.write_bytes(b"Time Signature: 4/4\n")
            res = self._measure(wir)[0]
        self.assertEqual(res["coverage"]["wir_covered"], 1)
        self.assertEqual(len(res["coverage"]["wir_source_sha256"]), 64)


if __name__ == "__main__":
    unittest.main()
