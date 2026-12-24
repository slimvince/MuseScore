# V2: review of run 10's commits and held patches

## First kind

**None.** I found no point that requires a commit to be reverted, or that makes a held patch or its note wrong.

## Other points

1. **B3, a file outside its heading, not declared.** `B3.patch` changes a comment in `src/composing/analysis/joint/jointboundedspan.h`. The file is not in B3's heading and `B3.md` does not say so (`B1-2.md` does declare its two such files). No code changes there.
2. **B1-2 and B2, the pickup was never sampled.** `--span-study` refuses a selection of measure 0 ("the pickup, is never a selection"), so neither the 200-selection parity nor the constructions comparison holds one. With B3 a click on a pickup note does ask for the pickup bar. I tested that myself (below): no difference from the whole-score reading on 2 scores. The notes do not mention the gap.
3. **B3, a one-bar score.** The bar of a single note is then the whole score, so the request counts as a whole-score request. It is harmless; it is the only whole-score request I found that the user did not state.
4. **B3, `prediction.md` premise 8 is false.** It says a submenu that shows one action twice updates only its first item. `AbstractMenuModel::updateState` updates every item, so all chord track items follow the selection. Only the premise is wrong; the patch and `B3.md` do not depend on it.
5. **B2-1, test location.** `tools/test_batch_analyze_span_product.py` is in `tools/`, not `tools/tests/` as rule 1 words it. It follows the naming pattern the suite picks up.
6. **T-3 landed after B1-1.** Its ruled sentence ("decodes the WHOLE score once per call") and the signature at `ARCHITECTURE.md:130` describe the producer before B1-1. The instruction foresees this and puts it in section 9 of the report; it must be listed there.
7. **`act4/B3/span_product.txt` holds only a usage error.** The valid run of that test is in `act4/B3/suite/` and passes.

## What I checked, and how

**Every diff was read whole**, except the body of B3's `.mscx` test score.

| Piece | Scope | Code |
|---|---|---|
| T-1, T-2, T-3 | only T's named files | no code |
| B1-1 | only what its brief allows | no bug found |
| B2-1 | only what its brief allows (point 5) | no bug found; nothing in the application calls the loop at that commit |
| G-1 | within its heading | no bug found |
| B1-2 and its variant | two files outside the heading, both declared | no bug found |
| B3 | point 1 | no bug found |

In B3 I traced the cache key and when it is dropped, the bypass inside an open command, failed analyses, only-rest selections, chords cut at either end of the selection, tied chains begun before the tuned range, and the enabling of the two commands.

**The tests fail on the code before, or are exempt.**
- G-1: I ran both new files on a scratch copy. Before: 3 of 7 tests fail in one file, and 3 tests in the other (5 failures, 6 errors; the errors only say the new function is missing). After: all pass. `test_metric_scripts.py` gives the same 5 failures before and after there, on a copy without the corpora; it passes in the run's own suite.
- B3's guard: the evidence shows 25 fail and 6 pass before, and the 6 are the ones the note names. The failures I read are on behavior (counts, writes outside the selection). All 18 mutations are caught.
- B1-1 (5 tests), B2-1 (8 tests and the product-mode script) and B1-2 (5 tests) use only their own new API: exempt by rule 6. B3's 14 new cache tests also use its new request function.

**Outputs, compared again by me on the saved files** (`V2/cmp/`):
- B1-1, B2-1 and B3: the joint pass 705 of 705 files equal, the legacy pass 705 of 705, the dumps 20 of 20 identical.
- HEAD's Jazz and Default passes equal the start's Baroque pass in all 352 analysis files, with the `preset` key removed.
- T-1, T-2, T-3: all 16 a8 files are byte-identical to the start's.
- The suites I read (T-3, B2-1, HEAD) pass, and only `composing_tests` grows: 1189, 1194, 1202. With B1-2 and B3 it is 1207.

**Every caller states its span.** `git grep` at `5cda119f32`: every call of the score overload passes an `AnalysisSpan`, which has no default. The other calls use the overload that takes notes already read.

**B3 leaves no implicit whole-score path** on the record path. `wholeScore()` is chosen in one place, when the requested ticks cover the whole score; both fallbacks are gone; a failed analysis returns nothing. The old analysis behind the switched-off setting is unchanged.

**The held notes match the evidence**, figure by figure: G-1 (a8 totals and percentages, 7 places, 0.032 points), B1-2 (both tables, 50 of 285, 4 of 23, 25 of 792, the 4 answers, the times, the variant's counts), B3 (7 of 122, 8 of 11, every table row, the times). None recommends a value for a setting; B3's note says the placeholders are not a recommendation.

**B2's parity:** 200 selections, 2 cut by the time cap, 24,748 steps, 0 differences; the negative controls all trigger.

**The decisions register is true to Q2 (a) and Q4.**
- The quoted rulings and the user's words are exact in `cowork_rulings_log.md`.
- The quotes of D-011, D-020, D-681 and D-682 stand at their cited lines at HEAD. D-682 does not name the user as ratifier.
- T-3's sentence is the instructed one. `ARCHITECTURE.md` keeps 8,267 lines and only lines 126 to 130 differ.
- The register's checks give the same exit codes before and after each T commit in T's worktree, with the same 4 misses and 19 line drifts, all older than this run.

**The patches apply.** G-1, B1-2 and B3 each apply on `5cda119f32`; the variant and B3 apply on B1-2. The worktree `C:/w10/B3` equals B1-2 plus B3 plus the one declared extra line.

## My own runs (at most 3 processes at once)

| Run | Whole-score analyses | Wall time |
|---|---|---|
| B3's 31 guard and 14 cache tests: 45 of 45 pass | yes, on the small test scores | 101 s |
| My probe in B3's tree: every note tick of the first two bars and the last bar of chorale 001, Chopin op. 30/1 and Corelli op. 1/8a (the first two have a pickup). Chord, quality and key equal the whole-score reading at every tick; chord symbols on a pickup note are written on it | one for each of 3 scores | 27 s |
| `--span-study` on 6 scores (24 runs) | none: the 6 `measures` runs worked, the 18 with a pickup selection were refused (point 2) | 3 to 5 s each |

For the probe I added one test to `C:/w10/B3`, then restored the file and rebuilt.

**Two traces outside `V2/`.** Checking that the patches apply (`git apply --cached` with an index file in `V2/`) left a few unreferenced objects in the repository's git store; no file, index or ref changed. I also wrote three temporary files to `/tmp` and deleted them.

## What I could not check

- The whole application with B3: not built or started, by me or by the run. The menus were read in code only.
- Which reading is better where B3's snapshots move: no human analysis was compared.
- The effect of the stable-sort variant on whole-score readings: not measured by anyone.
- I did not repeat the full corpus passes, the full suites, the timings, the parity run or the mutations; I read or compared their saved outputs.
