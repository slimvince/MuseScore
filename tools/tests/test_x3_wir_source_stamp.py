#!/usr/bin/env python3
"""Run 7 of the fix plan, piece X3, patch X3-3: the When in Rome source fingerprint has one home in
a8_rebaseline_measure (fold_wir_source, wir_source_sha256), which a8's measure_preset folds through,
and classify_key_disagreement stamps, per preset, the corpus it reads and that fingerprint
(finding H-7.8-11).

a8's output is unchanged (it is proved byte-identical); classify_key_disagreement's report gains
two stamps per preset (corpus_git_hash, wir_source_sha256).  Every file here is made up in a
temporary folder; the When in Rome lookup is replaced by a stand-in, so no ignored data is read.
It fails on the code before X3-3 (none of the three functions exists).

Run (from the repository root):
    python -m unittest discover -s tools/tests -p "test_x3_wir_source_stamp.py" -v
"""
from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

_TOOLS_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_TOOLS_DIR))

import a8_rebaseline_measure as a8          # noqa: E402
import classify_key_disagreement as ckd     # noqa: E402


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


class ClassifyKeyDisagreementPresetStamp(unittest.TestCase):

    def test_corpus_hash_and_fingerprint_per_preset(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            corpus = root / "jazz"
            corpus.mkdir()
            (corpus / "corpus_manifest.json").write_text(json.dumps({"git_hash": "abc123"}),
                                                         encoding="utf-8")
            wir = {"bwv2": root / "bwv2.txt", "bwv10": root / "bwv10.txt"}
            wir["bwv2"].write_bytes(b"m1 C: I\n")
            wir["bwv10"].write_bytes(b"m1 G: I\n")
            with mock.patch.object(ckd.dcml, "find_wir_file",
                                   side_effect=lambda base, stem: str(wir[stem])):
                stamp = ckd._preset_stamp(corpus, ["bwv2", "bwv10"])
            self.assertEqual(stamp["corpus_git_hash"], "abc123")
            # a8's order: the sorted .ours.json paths ("bwv10.ours.json" < "bwv2.ours.json")
            self.assertEqual(stamp["wir_source_sha256"],
                             _by_hand([("bwv10", wir["bwv10"].read_bytes()),
                                       ("bwv2", wir["bwv2"].read_bytes())]))

    def test_no_manifest_no_corpus_hash(self):
        with tempfile.TemporaryDirectory() as d:
            stamp = ckd._preset_stamp(Path(d), [])
        self.assertIsNone(stamp["corpus_git_hash"])
        self.assertEqual(stamp["wir_source_sha256"], hashlib.sha256().hexdigest())

    def test_each_preset_reads_its_own_folder(self):
        self.assertEqual(ckd._preset_corpus_dir("Jazz"),
                         ckd._REPO_ROOT / "tools" / "corpus" / "jazz")


if __name__ == "__main__":
    unittest.main()
