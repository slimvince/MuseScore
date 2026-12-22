"""The check script fingerprints the offsets file and the leave-out list independently of line
endings (run 4's reviewer 2, point 8: one leave-out list, two hashes, LF against CRLF; ruled
2026-12-22, 13:18, Part B: the record hashes each file independently of line endings).

wir_placement_check.sha256_file_lf hashes a file's bytes with CRLF replaced by LF, so a CRLF copy
and an LF copy of one content give the same hash, equal to sha256 of the LF bytes (the git
object's content); input_file_record, which main uses for both files on both sides, carries that
hash and says beside it how it was taken.
"""
from __future__ import annotations

import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

_TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_TOOLS))

import wir_placement_check as wpc  # noqa: E402

LF = b'{\n  "stems": {\n    "bwv348": {"reason": "r", "open_item": "OI-405"}\n  }\n}\n'
CRLF = LF.replace(b"\n", b"\r\n")


class TestLineEndingIndependentHash(unittest.TestCase):

    def setUp(self):
        self._d = tempfile.TemporaryDirectory()
        d = Path(self._d.name)
        self.lf, self.crlf = d / "lf.json", d / "crlf.json"
        self.lf.write_bytes(LF)
        self.crlf.write_bytes(CRLF)

    def tearDown(self):
        self._d.cleanup()

    def test_a_crlf_copy_and_an_lf_copy_give_the_same_hash(self):
        self.assertNotEqual(self.lf.read_bytes(), self.crlf.read_bytes())
        self.assertEqual(wpc.sha256_file_lf(self.crlf), wpc.sha256_file_lf(self.lf))
        self.assertEqual(wpc.sha256_file_lf(self.crlf), hashlib.sha256(LF).hexdigest())
        # the raw-bytes hash differs, so the test would fail on a raw hash
        self.assertNotEqual(wpc.sha256_file(self.crlf), wpc.sha256_file(self.lf))

    def test_the_record_carries_the_hash_and_says_how_it_was_taken(self):
        rec_lf, rec_crlf = wpc.input_file_record(str(self.lf)), wpc.input_file_record(str(self.crlf))
        self.assertEqual(set(rec_lf), {"path", "sha256", "sha256_of"})
        self.assertEqual(rec_lf["sha256"], rec_crlf["sha256"])
        self.assertEqual(rec_crlf["sha256"], hashlib.sha256(LF).hexdigest())
        self.assertIn("CRLF replaced by LF", rec_crlf["sha256_of"])
        self.assertEqual(rec_crlf["path"], str(self.crlf))

    def test_a_side_without_the_file_records_no_hash(self):
        for path in (None, str(Path(self._d.name) / "absent.json")):
            rec = wpc.input_file_record(path)
            self.assertIsNone(rec["sha256"])
            self.assertEqual(rec["path"], path)


if __name__ == "__main__":
    unittest.main()
