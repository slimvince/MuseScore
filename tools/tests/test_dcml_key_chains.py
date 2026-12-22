"""Run 6 of the fix plan, piece K1, patch K1-2: a DCML local key or applied target written as a
chain (`vi/V`, `V/vi`, `V/V/V`) is resolved through every link (F-7.11-9, the TSV half).

The rule is ms3 2.7.1's (read in its wheel: `ms3/utils/functions.py`, `resolve_relative_keys`
lines 5556-5583 and `rel2abs_key` lines 5299-5375; `ms3/transformations.py` lines 913-945, where a
chained local key is resolved against the global key and a chained relativeroot within the local
key): the chain is read right to left, each link a degree of the key named by the link to its right,
whose mode its case gives. The expected keys below are ms3's own docstring examples, written as
tonics in C major / C minor, and rows of the form the DCML tables hold (`Ger6/vi`: numeral `vii`,
relativeroot `V/vi`). Every fixture is written to a temporary folder.
"""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import dcml_parser as dcml  # noqa: E402

DCML = dcml.CONVENTION_DCML


class ChainedKeys(unittest.TestCase):

    def key(self, chain, context):
        return dcml._resolve_dcml_key(chain, context, convention=DCML)

    def test_ms3_rel2abs_key_examples(self):
        # rel2abs_key('vi', 'VI', global_minor=False) -> '#iv': vi of A major = F# minor
        self.assertEqual(self.key('vi/VI', 'C'), 'f#')
        # rel2abs_key('vi', 'vi', global_minor=False) -> 'iv': vi of A minor = F minor
        self.assertEqual(self.key('vi/vi', 'C'), 'f')
        # rel2abs_key('vi', 'VI', global_minor=True) -> 'iv': vi of Ab major = F minor
        self.assertEqual(self.key('vi/VI', 'c'), 'f')
        # rel2abs_key('vi', 'vi', global_minor=True) -> 'biv': vi of Ab minor = Fb minor (pc 4)
        self.assertEqual(dcml._key_to_tonic_pc(self.key('vi/vi', 'c')), 4)
        self.assertTrue(self.key('vi/vi', 'c').islower())

    def test_ms3_resolve_relative_keys_examples(self):
        # resolve_relative_keys('V/V/V') -> 'VI' in major, '#VI' in minor: A major either way
        self.assertEqual(self.key('V/V/V', 'C'), 'A')
        self.assertEqual(self.key('V/V/V', 'c'), 'A')

    def test_single_links_unchanged(self):
        self.assertEqual(self.key('vi', 'C'), 'a')
        self.assertEqual(self.key('V', 'c'), 'G')
        self.assertEqual(self.key('F#', 'C'), 'F#')
        self.assertEqual(self.key('', 'C'), 'C')


class ChainedRowsInATable(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "chains.harmonies.tsv"
        self.path.write_text(
            "mn\tmn_onset\tquarterbeats\tglobalkey\tlocalkey\trelativeroot\tchord\tnumeral\n"
            "1\t0\t0\tC\tI\t\tI\tI\n"
            "1\t1/2\t2\tC\tI\tV/vi\tGer6/vi\tvii\n"
            "2\t0\t4\tC\tvi/V\t\ti\ti\n"
            "2\t1/2\t6\tC\tvi/V\tV/iv\tV7/V/iv\tV\n",
            encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_rows_rooted_through_the_whole_chain(self):
        regs = dcml.parse_abc_harmonies_file(str(self.path))
        # I in C; vii of V of vi in C = vii of E = D#; i in vi of V = E minor; V of V of iv of e = V of
        # V of a = V of E = B.
        self.assertEqual([r.root_pc for r in regs], [0, 3, 4, 11])

    def test_effective_key_of_a_chained_relativeroot(self):
        self.assertEqual(dcml._resolve_effective_dcml_key('I', 'C', 'V/vi', convention=DCML), 'E')
        self.assertEqual(dcml._resolve_effective_dcml_key('vi/V', 'C', '', convention=DCML), 'e')


if __name__ == "__main__":
    unittest.main()
