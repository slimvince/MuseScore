# Piece W, run 5 — prediction (#17b), written before any change in the worktree

Written 2026-12-22, before `W.patch` is applied in `wt-W` and before any edit. Not edited afterwards.

## What the patch will be

Run 4's `records/cc/reports/run4_wir/W.patch` (45 files) applied unchanged, plus:

1. `tools/wir_placement_check.py`: check 3's verdict moved out of `main` into one function that `main` calls
   (it runs music21's comparison and the root test and returns the check-3 record and `held["3"]`); its verdict
   stays `not outside` (no dependence on the root test). No figure, check or table changes.
2. `tools/wir_placement_check.py`: the summary label of check 3 changes from "music21's whole-file placement and
   the root test" to wording that says the verdict is music21's whole-file placement and that the root test only
   lists chorales under 85 % (not judged). The check-3 section heading likewise.
3. `tools/wir_placement_check.py`: the offsets file's and the leave-out list's sha256 in `fingerprints.sides` are
   taken over the bytes with CRLF replaced by LF, and each record carries a field saying so beside the hash; the
   Markdown's inputs line says so too. The scores' and the analyses' hashes are not changed (not in the brief).
4. New test files (not edits of W's test files): one for check 3's verdict (held with a chorale under 85 % and no
   unexplained music21 difference; not held when music21 has an unexplained difference), one for the
   line-ending-independent hash (a CRLF copy and an LF copy give the same hash, equal to sha256 of the LF bytes,
   and different from sha256 of the raw CRLF bytes; the record says how it was taken).

## Expected effect

- **a8 path unchanged:** the sections of my patch for `tools/a8_rebaseline_measure.py`, `tools/dcml_parser.py`,
  `tools/compare_analyses.py` and `tools/robust_stop_diff.py` are byte-identical to `W.patch`'s. So every a8
  figure equals run 4's `a8_W/` (root agreement 86.0859 per preset, hard stop 1,049,640, scored 8,078,400,
  unscored 40,320) and, with T, `a8_WT/` — no figure moves.
- **The check script's figures:** every judged check's verdict and every figure of its table are unchanged against
  run 4's `checks_R3` (the edits touch only where the verdict line lives, a label and two hash fields).
- **The fingerprints:** the leave-out list's recorded hash on both sides becomes the LF-normalized one; with the same
  content as run 4 that is `dac4f092…` (run 4's LF hash in `wt-W`) whether the checkout has CRLF or LF, so the
  `d7f75057…` (CRLF) value no longer appears. The offsets file's recorded hash becomes its LF-normalized hash on
  both sides likewise.
- **Tests:** W's own tests (29, as run 4) pass; the new files add about 4–6 tests, all passing. In the worktree,
  `tools/tests` ran at 198 at the landing; with this patch about 227 + 4..6 = 231..233. A mutant setting the verdict
  to `not outside and not under` fails the new verdict test; a mutant hashing raw bytes fails the new hash test.
- `test_dcml_parser.py` errors in the worktree for want of ignored data (as in run 4); not a surprise.
