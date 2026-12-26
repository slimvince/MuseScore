#!/usr/bin/env python3
"""Run 7 of the fix plan, piece X3, patch X3-3: the When in Rome source fingerprint has one home in
a8_rebaseline_measure (fold_wir_source, wir_source_sha256), which a8's measure_preset folds through
(finding H-7.8-11).

a8's output is unchanged (it is proved byte-identical).  Every file here is made up in a temporary
folder; the When in Rome lookup is replaced by a stand-in, so no ignored data is read.
It fails on the code before X3-3 (neither function exists).

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_x3_wir_source_stamp.py" -v
"""
from __future__ import annotations

import hashlib
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import a8_rebaseline_measure as a8          # noqa: E402


def _by_hand(pairs):
    """The fingerprint as a8 has always written it: per stem, stem + NUL + sha256(file bytes)."""
    h = hashlib.sha256()
    for stem, data in pairs:
        h.update(stem.encode("utf-8") + b"\0" + hashlib.sha256(data).digest())
    return h.hexdigest()


class WirSourceFingerprint(unittest.TestCase):

    def test_the_fingerprint_over_ordered_pairs(self):
        with tempfile.TemporaryDirectory() as d:
            a = Path(d) / "a.txt"
            b = Path(d) / "b.txt"
            a.write_bytes(b"Time Signature: 4/4\nm1 C: I\n")
            b.write_bytes(b"m1 a: i\n")
            got = a8.wir_source_sha256([("s1", a), ("s2", b)])
            self.assertEqual(got, _by_hand([("s1", a.read_bytes()), ("s2", b.read_bytes())]))
            # the order is part of the fingerprint
            self.assertNotEqual(got, a8.wir_source_sha256([("s2", b), ("s1", a)]))
        self.assertEqual(a8.wir_source_sha256([]), hashlib.sha256().hexdigest())

    def test_an_unreadable_file_raises(self):
        missing = Path(tempfile.gettempdir()) / "x3_no_such_dir" / "analysis.txt"
        self.assertFalse(missing.exists())
        with self.assertRaises(OSError):
            a8.wir_source_sha256([("s1", missing)])

    def test_measure_preset_stamps_the_same_fingerprint(self):
        # a8's measure_preset with every reader stubbed (test_a8_wir_fingerprint_read's pattern):
        # its coverage.wir_source_sha256 equals wir_source_sha256 over its one covered stem.
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            corpus = root / "corpus" / "baroque"
            corpus.mkdir(parents=True)
            (corpus / "probe01.ours.json").write_text("{}", encoding="utf-8")
            wir = root / "analysis.txt"
            wir.write_bytes(b"Time Signature: 4/4\n")
            out = root / "out"
            out.mkdir()
            with mock.patch.object(a8.cbf, "validate_corpus_dir", return_value={}), \
                 mock.patch.object(a8.dcml, "wir_left_out_stems", return_value=set()), \
                 mock.patch.object(a8.cmp, "load_analysis", return_value=(None, [object()])), \
                 mock.patch.object(a8.dcml, "find_wir_file", return_value=str(wir)), \
                 mock.patch.object(a8.dcml, "load_wir_regions", return_value=[object()]), \
                 mock.patch.object(a8.dcml, "wir_placement_status",
                                   return_value={"placed": True, "score": None}), \
                 mock.patch.object(a8, "build_piece_grid",
                                   side_effect=lambda stem, *a: a8.PieceGrid(stem)), \
                 mock.patch.object(a8, "batch_gate_cases", return_value=[]):
                res = a8.measure_preset("baroque", out, corpus_root=str(root / "corpus"),
                                        expect_arm="any")[0]
            self.assertEqual(res["coverage"]["wir_source_sha256"],
                             a8.wir_source_sha256([("probe01", wir)]))


if __name__ == "__main__":
    unittest.main()
