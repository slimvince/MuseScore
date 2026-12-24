# V1: review of run 10's measurements

`<S>` = the session's scratchpad. My scripts and their outputs are in `<S>/V1/` (`recompute`, `drafts`, `seeds`, `r_act5_act7`,
`regrade`, `bound`). I ran no analysis or test program.

## First kind

**F1. The list of whole-score runs is not complete (rule 11).** Affects `act9/S6_table.md` and `S6_whole_score_runs.tsv`,
and any sentence in §6 that says every run is listed. Every row present matches its log; these runs are missing:

| Missing | Evidence |
|---|---|
| R's trial run: 10 processes on bwv164.6, 27.4 s | `R/smoke/_run_record.json` |
| B1's own proof: 20 joint, 20 legacy, 4 key-menu runs and the `--span-study` growth runs on 4 chorales with two programs (481 s in all) | `B1/proof/prove_b1_1.txt`, `B1/chain.log` |
| B1's own tests: composing (139 s), notation (16 s) and pipeline (2 s) (both failed where scores were missing in that worktree), 8 `test_batch_analyze_*` (296 s) | `B1/chain.log`, `chain2.log` |
| The same B1 proof repeated on the main tree's build | `act4/B1-1/own/` (20 joint, 20 legacy and the rest) |
| B2's own suite: composing (120.9 s) and 7 `test_batch_analyze_*` | `B2/suite.log` |
| B2-1's new Python test in its act 4 proof (110 s in `report_notes.md`); the "suite B2-1" row has 21 runs without it | the tsv's "suite B2-1" rows |
| B1-2's composing tests and 9 `test_batch_analyze_*` (15:13 to 15:21) | `B1b/chain2.log` |
| Act 4b's guard test in the main tree (102 s) and the snapshot run that wrote the produced values | `B3/guard_before_main.txt`, `B3/produced/`, `report_notes.md` |
| Act 7's three `bwv438__B2` runs: two of the five growths reach the whole score (`"whole": true`) | `act7/out/r1..r3/bwv438__B2.jsonl` |
| B1-2's product runs in which a growth reaches the whole score: 26 output files | `B1b/out/reader`, `out/subpiece`, `out2/reader`, `out2/reader_fresh` |

Right: add them with their wall times, or say what the list leaves out. `gen_s6.py` reads none of these logs (for B1-2 it
keeps only paths with a folder `whole`; for act 7 only names with `__whole`).

**F2. Draft §3.4: "Every selection cut at 8 bars had nothing but empty analyses after that step"** is established for 32 of
the 49 only. The other 17 (13 of (ii)'s 45, all 4 of (iii)'s) were ended by a time cap, so their later steps were never
analyzed; for 8 of (ii)'s 13 there is no whole-score analysis either. Right, as `S_findings.md` words it: every *later
stored* step was empty; 17 of the 49 were ended by a cap before the whole score.

**F3. (ii)'s "whole score" row is not over the same selections as the baseline row beside it.** Affects draft §3.5 (63.11 /
22.67 / 67.02 against 63.03 / 22.55 / 66.96), the same pair in `S_findings.md`, and the column "whole-score reading, every
selection %" of `S_settings_tables.md`. The baseline row covers 7,132 selections (18,634,260 graded ticks). The whole-score
row covers 6,459 (16,987,140), because 668 have an empty whole-score reading and 35 have none stored. So "every selection"
is wrong for (ii). On the 6,459 selections graded on both sides:

| | root | numeral | local key |
|---|---|---|---|
| baseline | 63.14 | 22.77 | 66.88 |
| whole score | 63.11 | 22.67 | 67.02 |

The order of the two rows turns round for the root and the numeral. Right: give both on the same selections, or state both
counts and that the rows cannot be compared. (i) is not affected (4,394 on both sides).

**F4. "None of the 48 combinations differs ... in root, numeral or local key" (draft §3.5; `S_findings.md`) is not
established for (ii)'s local key with stop test B at step 1.** The interval is computed as the instruction says and is
quoted correctly: +0.2404 [-0.0031, +0.4820], shown as [-0.00, +0.48]. But its lower end is 0 to within the noise of 2,000
draws: with 40 other seeds it lies between -0.002 and +0.026 and is above 0 in 39 of the 40 (`seeds.txt`). The same
near-zero lower end holds for all 12 step-1 combinations with B (E3's is -0.0091). Right: with the prescribed seed the
interval just holds 0, and whether it does depends on the seed. Say so and claim neither "no difference" nor a difference.
The statement stands for the root and the numeral (0 of 40 seeds), and for (i).

**F5. Two wrong counts in the draft.**
- §5, "run on the 20 chorales with four builds": the ten flags ran with three (the start build, its rebuild, the old
  state); two flags also with `bc2f85900b` and `28b050e76d`. Five builds in all.
- §3.6, "Two of S's predictions missed": more did. Also missed: in (ii), limit 32 within 0.3 points of limit 8 (0.63 to
  0.28 is 0.35); in (iii), 2 to 4 % cut at 8 bars (1.74) and 2 to 3 % undeterminable (1.74).

## Other points

1. **Draft §3.3, cost of E3.** The ratios 1.00 and 0.99 leave out the runs a cap ended. Over every selection the means are 4.98
   to 3.87 s (ii) and 18.02 to 14.20 s (iii), lower bounds. The draft gives neither these nor the bound `S_findings.md` states
   ("The paired ratios above leave these runs out").
2. **Draft §3.4, cost table:** (ii) at limit 32 (3.64 s) is also a lower bound (1 capped run) and is not marked "at least".
3. **Brief item 6** asks §3 to say that the limit hardly ever binds in (i) and (ii), so its effect is mostly in (iii). The draft
   omits it; `S_findings.md` qualifies it (by share yes, by count (ii) has more).
4. **Wording, rule 14:** "B's gain in agreement" (draft §3.6) sounds like a merit; "difference" is neutral. Nothing else
   recommends a setting, openly or by wording.
5. **Act 7, "growths slower than the whole-score decode":** 2 of A2's 5 and 2 of B1's 9 have ranges that overlap the
   decode's (bwv164.6 bars 2 and 8; bwv164.6 bar 5, bwv438 bar 8). Clear of the spread: A1 0, A2 3, B1 7.
6. **Act 7, the two sides differ in content:** the growth's time holds everything it does; the decode's is `decodeMs` alone,
   as run 9 measured it. Loading and assembly add 16 to 21 ms on the short scores, 135 and 192 ms on the two long ones.
   That alone turns bwv164.6 bar 5, B1.
7. **Act 7, the program used is not recorded** in `log.tsv`, the outputs or `act7_run.txt`. The outputs show B2's product
   mode, not that it was HEAD's build. "Nothing else ran" is recorded only before each start (CPU load up to 34 %), and
   another project uses the PC.
8. **(ii) step comparison:** 6 of the 1,431 pairs were cut by a cap and kept in. The paired figures use the selections
   determinable (and answered) under both (1,422 for the human figures). The draft mentions cut pairs only for (iii).
9. **(iii) re-run, "equal on 230 of 230":** capped runs were compared only on the steps both runs have.
10. **G-1's bound of 0.032 points** comes from run 8's 534 whole pieces, not from (ii)'s selections. It holds there too: I
    get 0.025 (baseline) and 0.023 (whole score).
11. **`held/B1-2.md`, the stable sort's effect, "19 of 636 scores (43 events)"** counts scores with a differing value. Counting
    note order as well, 23 scores and 111 events differ (`B1b/facts_old_stable.txt`).

## What was checked, and passed

- **Independent recomputation from the raw outputs, with my own evaluator, agreement function and draws:** all selection
  counts; the cuts at 8, 16 and 32 bars; every B, E2, E3 and step-2 row (answers that differ, cost ratio, paired
  differences: 36). All points equal S's; interval ends agree to 0.10 points with another seed. The human-analysis rows start
  from S's per-reading tallies, not from the documents; the next line tests those tallies. Example, (ii), B against A,
  agreement: +2.413 [2.008, 2.888]; S: +2.413 [2.007, 2.903]. Limit 8, (ii): 45 of 7,162.
- **Grades:** the raw documents of 30 random (ii) pieces re-graded with the main tree's committed graders: 3,716 readings, 0
  unlike S's tallies (landing grader). (i)'s tallies were not re-graded; S's check against a8's totals was read.
- **The draft's §3 figures by script:** 75 figures and every interval equal the JSON files. No limit changes an answer. No
  interval of the 48 combinations leaves out 0 with the prescribed seed.
- **Interval method:** 2,000 draws, seed 20261224, pieces resampled, percentile, difference of pooled ratios over the same
  selections: as instructed. E1, A and B match the C++ `equalRun` code at the landing. No difference whose interval holds 0
  is called a finding.
- **R and act 5, my own comparison of the output folders:** start against start 0 of 200 differ; start against its rebuild
  0 of 200; old against start 9 and 6 files on the two named flags, 0 on the other eight; old = `bc2f85900b` (0 of 40);
  `bc2f85900b` to `28b050e76d` the same 9 and 6 files; `28b050e76d` = start (0 of 40). Every old entry is still there,
  unchanged and in order; 11 blocks and 14 entries are added (bwv80.8's added block is the first occurrence).
- **R's premises by `git`:** the commit list is complete (20 commits); `bc2f85900b` is the parent of `28b050e76d`; no change
  to `muse` or `tools/CMakeLists.txt`.
- **Act 7:** all 140 rows equal the raw outputs and `lines.md`; 105 processes, exit 0. Example, bwv164.6 bar 1, A1:
  1,294 / 2,953 ms = 0.44.
- **Held notes:** every figure of `G-1.md` equals the two a8 summaries (three presets) and G's files; every figure of
  `B1-2.md` equals `findings_*.md`, `findings_readings.txt` and `times.txt` (point 11 is about wording).
- **Draft §1:** figures equal the G0 files and `git` (instruction blob, 17 files, 352 of 352, 442 rows, start lines).

## Not checked

- The human analyses themselves, and (ii)'s local-key comparison beyond how labels resolve (declared as a bound).
- That act 7 ran HEAD's build, and what else ran on the PC during it (no record).
- Whether later steps of the 17 capped selections would be empty (needs long analyses).
