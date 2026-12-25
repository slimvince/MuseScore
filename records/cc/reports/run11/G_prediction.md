# G: prediction (run 11), written before anything is changed or measured

## What will change
`tools/compare_rn.py` (`classify_pair`, with two helpers) and two new test files under `tools/tests/`: run 10's held
`records/cc/reports/run10/held/G-1.patch`, re-applied on the landing `9717475ec2` without a change of content.

## What will be measured
The two new test files on the code before and after; the whole `tools/tests` unit suite in the worktree before and
after; a8 from the worktree (corpus and When in Rome read from the main tree) before and after; `robust_stop_diff.py`.

## Premises
| premise | status, evidence |
|---|---|
| `tools/compare_rn.py` at the landing is the blob the patch was made on | verified: `git rev-parse HEAD:tools/compare_rn.py` = `840bccbd2e...`, the patch's index line; `git apply --check` exit 0 |
| run 10's figures are consistent | verified by arithmetic: 4,319,760 + 1,538,400 = 5,858,160; with 1,047,960 + 90,720 + 1,081,560 the sum is 8,078,400 |
| the a8 start equals run 10's "before" | verified in `G0/a8_start/summary.json` (baroque, jazz): exact 4,318,800, partial 1,541,760, key_disagree 1,045,800, quality_disagree 90,480 |
| the worktree has no corpus and no When in Rome clone, and a8 takes the clone from its own repository root | verified: instruction rule 6; `a8_rebaseline_measure.py:75` (`WIR_DIR`). a8 is therefore run through a scratch wrapper that sets `WIR_DIR` to the main tree and passes `--corpus-root`; the wrapper is established by reproducing `a8_start` byte for byte on the code before |
| the corpus and the clone are unchanged since run 10's measurement | unverified; the "before" reproduction and the coverage hashes in `summary.json` will show it |
| the fail-before claim of the two test files | unverified here (stated in `held/G-1.md`); will be run |

## Expected
- Before: the wrapper's a8 is identical to `G0/a8_start` (16 of 16 files). If not, the wrapper is not established: STOP.
- New tests on the code before: failures or errors, all from the label reading (`TheItalianSixthIsCompared`,
  `TheNeapolitanIsCompared`, and the check of the new helper `_augmented_sixth`); after: all pass (6 + 7 = 13 tests).
- a8 after, each preset, of 8,078,400 scored ticks: Roman numerals 5,858,160 (72.516 %), exact 4,319,760, partial
  1,538,400, key_disagree 1,047,960, quality_disagree 90,720, root_err 1,081,560 (unmoved).
- Only `summary.json` differs from `a8_start` (15 of 16 files identical), and in it only `bucket_dur` (four entries),
  `b_rn_agree` and `b_rn_dis` (2,217,840 to 2,220,240).
- `robust_stop_diff.py`: `OVERALL: PASS`, class-(b) duration 1,007,640 with delta 0, 3100 runs, (+0 / -0).
- The `tools/tests` suite: the same results as before plus 13 passing tests. Tests that read ignored data may skip or
  fail in the worktree on both sides; the main tree's count (513 at the start) would become 526.
