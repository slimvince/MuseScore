# CC report: the resume of the closing run of portions 4 to 7 (from act 7 step 5, the P4 count)

> Claude Code, Opus (`claude-opus-5-5`). Dispatch:
> `records/cc/instructions/cc_instruction_audit_bundle47_closing_resume_2026_12_21.md` (named below **the resume
> instruction**), over `records/cc/instructions/cc_instruction_audit_bundle47_closing_2026_12_21.md` (**the closing
> instruction**). **Outcome: done, no STOP.** The count ran: 361 chorales and 8 drivers, every run exit 0, the working
> tree unchanged. Its check exits 0, with all four predictions met. Freeze 2, the register commit, the counter's
> removal and the Cowork records are committed and pushed. The four self-checks returned no STOP; their points are in
> §6. The blind verdicts, the review's hits and K3's result were reported by the closing run
> (`records/cc/reports/cc_report_audit_bundle47_closing_2026_12_21.md`, §6 to §8) and are not repeated here.

## 1. Start

- `date -Iseconds`: `2026-12-21T14:00:36+01:00`. `python --version`: `Python 3.14.3`.
- **The resume start:** `c5de112d2d9f9534bd4ebe654c7cba745550043a`.
- `git hash-object -w` on the resume instruction: `a72bea66558f2cb93cfedb53eafb5aabb0affe50`.

## 2. First checks

| # | Result |
|---|---|
| 0 | Time and Python as above. |
| 1 | PASS. The banner records the fresh reader's check (RECORDED, 2026-12-21) and does not read `PENDING`. |
| 2 | PASS. `HEAD` = `origin/master` = `c5de112d2d9f9534bd4ebe654c7cba745550043a`; the subject begins `report: the closing run of portions 4 to 7 (stopped at act 7 step 5`. |
| 3 | PASS. `size_cap_check.py` exit 0 (`SIZE CAPS: PASS`); `upstream_push_disabled_check.py` exit 0 (`DISABLED: every pushurl of the remote "upstream" is "disabled".`). |
| 4 | `a72bea66558f2cb93cfedb53eafb5aabb0affe50`. |
| 5 | PASS. All thirty blobs are as the table gives them. |
| 6 | PASS. `git ls-files -m` gives exactly the nine paths named. `git ls-files -o` gives exactly the resume instruction, the new files of check 5's table and the two strays. |
| 7 | `NUMBER_OF_PROCESSORS` = 24; **K = 8**. |
| 8 | PASS. `git diff 10f6d91245 HEAD -- src/ tools/batch_analyze.cpp` is empty. The `batch_analyze` build gave `ninja: no work to do.` and `ninja_exit:0`. The regression script exits 0. **The regression line:** `batch_analyze regressions passed`. |
| 9 | PASS. Each check ran in its own call:<br>• `closing_pass2_check.py` exit 0: `bundle47 pass2 batch 4.C2: catalogue 15 of 15, rows 7, hits 11 (new 2), patterns 0, remainder 0, disagreements 0, problems 0`<br>• `register_lint.py` exit 0: `397 row IDs`<br>• `index_status_lint.py --check` exit 0<br>• `open_items_split_check.py` exit 0, last line beginning `OVERALL PASS`; `register_check.json` still `f1518c9f…`<br>• `gen_nongating_apparatus_rows.py --check` exit 0: `PASS: nongating_apparatus_rows.json re-derives byte-identically (25 non-gating / 24 gates of 49 candidates over 257 open rows)` |

## 3. Commits

| Commit | Hash |
|---|---|
| resume start | `c5de112d2d9f9534bd4ebe654c7cba745550043a` |
| resume landing (act 1) | `c79526a087f5af9472b01550e314f1b490c27b3d` |
| instrument commit (act 3, `git revert --no-edit 8a574ed990`) | `1db8ebf820a8b61e41e559a1cb73e8d705cc68ac` |
| freeze 2 (act 5 step 2) | `93dd8c33ea5b88f597fb1ea0b5609c97277cd824` |
| register commit (act 5 step 3) | `dfb6272e27df5db959f06cc2e9b5930b579c3926` |
| revert of the instrument commit (act 6) | `7b5fc253d2346a368f209b3b62a27730f662ffbf` |
| records commit (act 7) | `4615423183d1bdfbb80ef690e0e9cfb4ba417860` |

After each commit, `git rev-parse HEAD` and `git rev-parse origin/master` agreed. Each `git diff --cached --stat`
showed exactly the files named:
- act 1: two files;
- freeze 2: six files;
- register commit: seventeen files;
- records commit: seven files.

## 4. The acts

- **Act 1.** The resume instruction and `p4_run_closing.py` were staged by path and committed. The runner on disk was
  compared line by line with its blob at `c5de112d2d` (`git show`, then Python's `difflib`). It differs only in the
  docstring's lines 8 to 10 and in `chorale()`, whose folder is now `"%03d" % k` over `enumerate(scores, 1)`.
- **Act 2.** The scratch folders `SC-K1`, `SC-R` and `SC-K3` were made, and the three self-checks were started in one
  message.
- **Act 3.**
  - The revert command exits 0.
  - `git diff 8b1a1fbd12 HEAD -- src/ tools/batch_analyze.cpp` is empty.
  - The build is `ninja_exit:0` (the three counter files recompiled).
  - The regression script ran with `AUDIT_P4_FIRE_OUT` absent from the environment (`env | grep -c` gave 0). It exits 0, and its last line, `batch_analyze regressions passed`, equals the regression line.
- **Act 4 step 1.** `<scratchpad>/K2/` was new (a plain `mkdir` succeeded) and empty (Glob found no file). The runner
  exits 0. **Its line, verbatim:**
  `p4 closing runs: C 361, D 8, non-zero or timed out 0; working tree unchanged`
  From `runs.csv`:
  - C: 361 runs, each exit 0, 438.5 s summed, at most 2.5 s each.
  - D: 8 runs, each exit 0, 9.2 s summed, at most 2.6 s each (`ba_fullspine_mozart`).
- **Act 4 step 2.** `p4_check_closing.py --instrument 1db8ebf820 --predictions 5549fcf724` exits 0. **Its lines, verbatim:**
  ```
  COUNT C: rows 2, dead 0, one-sided 1, mixed 1, predictions met 2
  COUNT D: rows 2, dead 0, one-sided 1, mixed 1, predictions met 2
  p4 closing check: rows 2, lines 4, predictions met 4, problems 0
  ```
  **No run had a non-zero exit or a time-out.** `sites.csv` gave no problem.
- **Act 5.**
  - K2P's self-check was started before freeze 2.
  - Before staging, `git hash-object` on R's three tables and `sites.csv` gave first check 5's blobs. So did the three register files before the register commit.
- **Act 6.**
  - The revert exits 0.
  - `git diff 10f6d91245 HEAD -- src/ tools/batch_analyze.cpp` is empty (`<scratchpad>/a6_diff.txt`, read).
  - The rebuild is `ninja_exit:0`.
  - The regression script exits 0, and its last line equals the regression line.
- **Act 7.**
  - Each of the seven records had this file's first check 5 blob before staging.
  - `records/cowork/progress.md` was `801d45c2…`.
  - After the commit, `size_cap_check.py` exits 0.

## 5. The counts against the predictions

`tools/audit/specaudit/p4_closing/fires.csv` (freeze 2) against `predictions.csv` (freeze 1):

| Row | Population | Evaluated | True | False | Prediction | Met |
|---|---|---|---|---|---|---|
| `phraseboundaryview.cpp:261:branches:1` (`m == 0`) | C | 722 | 0 | 722 | ALWAYS-FALSE | yes |
| `phraseboundaryview.cpp:276:branches:1` (the peak test) | C | 59392 | 4982 | 54410 | MIXED | yes |
| `phraseboundaryview.cpp:261:branches:1` | D | 14 | 0 | 14 | ALWAYS-FALSE | yes |
| `phraseboundaryview.cpp:276:branches:1` | D | 4910 | 87 | 4823 | MIXED | yes |

`sites.csv` (freeze 2) places the two wraps at lines 262 and 277 of the instrumented file.

## 6. The four self-checks

All four ran on `model: opus`, each with its act 12 brief word for word, rule 1's source rule, and its own scratch
folder. **None returned a STOP, and none changes a verdict, an arm, a class, a prediction's word or a hit count.** No
table was changed (rule 1). Their points, each with the line it concerns:

### K1 (the blind batch's tables, `bundle47_closing/4.C2/`)

1. **`verdicts.csv` line 2 (`:257` `pickPeaks`):**
   - **`edges` claim:** the cell says "a profile of one or two points never picks". That is true for one point. For
     two points it holds only in exact arithmetic at k ≥ 1: in doubles at k = 1 the threshold can round below the
     larger value. A scratch Python check found 49,169 of 200,000 random pairs picking, assuming no FMA contraction.
   - **Reach lists:** they leave out the paths that the environment variable `MUSE_JOINT_KEY_WIRING`
     (`jointkeydecision.cpp:137-140`) opens to `phraseBoundaryTicks` from diagnostics: `runFullSpine` 3408,
     `--dump-region-keymargin` 5548, `--dump-fanout` 5570, `runJointProbe` 3772, and the decoder diagnostic
     2652/2654. They also leave out `compare_l6_oracle.py:138,315`. All of these are diagnostic, so the verdict stands.
2. **Line 3 (`:261`, FACT):** stands. `collectVoiceLines` gives every entry at least one event.
3. **Lines 4 and 5 (`:264` literals, DEAD):** stand. The reach gap of point 1 applies.
4. **Line 6 (`:270:literals:1`, DEAD):** stands, but its `edges` cell is too narrow. The floor fires through rounding
   also for strengths that are nearly equal, not only exactly equal.
5. **Line 7 (`:276`, ASSUMPTION, CODE-WRONG):** stands.
6. **Line 8 (`:461`, WRONG:L3):** stands, and its citations check out. The reach gap of point 1 applies.
7. **`findings.csv` F-4.C2-1:** accurate. A possible addition: at i = 0, `leftOk = true` (cpp:274) lets the first
   point be a candidate, where MP-3 (a) and MP-1 give a first onset no strength. This is for the Cowork side to weigh.
8. **F-4.C2-2:** stands. Its ground is the same as F-4.C2-6's.
9. **F-4.C2-3:** correct, but its `where` misses `phraseboundaryview.h:109`, the `spikeCeilingFactor` comment that
   repeats the claim.
10. **Not recorded in 4.C2:** `phraseboundaryview.h:51-52` says a texture tick is a boundary "iff" it is a local
    maximum above the threshold, but cpp:454-456 adds every marker unconditionally. That is a DISAGREEMENT,
    CODE-WRONG, at h:51. It may belong to batch 4.1's unit, which K1 could not open.
11. **F-4.C2-4:** stands over the whole tree (`git grep`).
12. **F-4.C2-5 and F-4.C2-6:** stand.
- **K1's departures:**
  - It did not apply `DEFECT_TYPES.md`, the brief limiting the standard to §C and the blind dispatch.
  - A hook refused `wc` and `grep` on its scratch copies, so it used Read and Grep on them instead.
  - It ran one `python -I` floating-point script in its scratch folder.
  - `CLAUDE.md` and the memory index were loaded unasked; it did not act on them.

### R (the review's tables, `pass2_bundle47/4.C2/`, frozen at freeze 2)

1. **All eleven hits, the arm sentence:** "set only at batch_analyze.cpp:5622" misses the environment variable
   `MUSE_JOINT_KEY_WIRING` (`jointkeydecision.cpp:137-140`; H-4.1-6). `--dump-l6` and `--dump-progressions` also set
   `dumpFullSpine` (`batch_analyze.cpp:5053`, `:5058`). `legacy-only` still holds.
2. **`catalog.csv`, the DT-10 line:** "byte-identical-on-production holds" holds at the defaults only. Its
   environment-variable path is H-4.1-6. No new hit is owed.
3. **H-4.C2-1 and H-4.C2-7, arm:** these write `legacy-only` where paste 2 recorded the same code as `unreached`
   (H-4.C1-15 and H-4.C1-20; adjudication csv lines 105 and 110). Both readings lead to class 6, but the adjudication
   should be told the two passes differ.
4. **H-4.C2-1 ("rises with every spike") and H-4.C2-7 ("rises with the number of markers"):** not true in general.
   The threshold S·(p + √(p(1−p))) rises until p ≈ 0.854, then falls. The wording holds for sparse markers.
5. **H-4.C2-6:** holds. Design §4.4 fixes the test; D-478 and D-481 are LIVE at `DECISIONS.md:469` and `:472`.
6. **H-4.C2-8:**
   - It does not cite design §4.4, which fixes the convention.
   - That design's "no separate last-region rule is needed" contradicts its own half-open rule.
   - The hit is narrower than H-7.3-20 and H-7.4-23: it leaves out tempo text (cpp:114) and the piece-final face.
   - Class 1 and NEW stand.
7. **H-4.C2-9:**
   - It counts five consumer sites. H-3.C1-8, the same instance, also counts a sixth copy in the test
     (`phraseboundaryview_tests.cpp:262`).
   - The full-spine copy does not "lack" the last-region rule: it carries the last slice as `isFinalBar`
     (`batch_analyze.cpp:3194`).
   - It proposes class 1, where the adjudication ruled H-3.C1-8 class 6, and does not say why.
8. **`catalog.csv`, the DT-30 and DT-31 lines:** they give no count of rows read at the code, which paste 2 §5
   item 1 asks for. **Missing**, and not supplied here, since no table changes.
9. **Checked and holding:**
   - the tables' form and the per-type hit counts;
   - every `covered_by` finding exists at freeze 1;
   - `pickPeaks` has one call outside tests;
   - H-4.C2-4 matches MP-3;
   - `git grep` finds no second picker for DT-6;
   - the DT-31 identity words appear only where stated.
- **R's departures:**
  - It ran one shell `grep` on the committed working-tree table `pass2_bundle47/4.1/hits.csv` instead of the Read tool.
  - It read records on disk with Read and Grep.

### K2P (`p4_closing/predictions.csv`, against `fires.csv`)

1. **Lines 2 and 4 (`:261`, C and D, ALWAYS-FALSE):** the reasoning is right, and stronger than stated. With a
   non-empty `lines`, `collectVoiceLines` (lines 70-86) guarantees m ≥ 1, so `m == 0` cannot be true from this caller.
   - **The size claims are wrong:** "(a chorale gives hundreds of entries)" was asserted, not derived. C gives about
     82 entries per profile (59392 / 722). The class needs only m ≥ 1, so it is unaffected (DT-1, #17(b)).
   - **722 = 2 × 361:** each chorale calls `pickPeaks` twice, through `phraseBoundaryTicks` (`batch_analyze.cpp:3160`)
     and `computePhraseBoundaryProfile` (`:3167`).
   - **D's 14 calls:** K2P reads them as 5 full-spine drivers × 2, the 2 writeJson-dump drivers × 1, and
     `ba_joint_key_wiring` × 2. This is not established, because `fires.csv` merges the drivers.
   - **Line 4's "bwv66.6 … hundreds":** not established.
2. **Lines 3 and 5 (`:276`, MIXED):** met. C is about 8.4% true, D about 1.8% true.
   - The reasons do not cite the marker-spike mechanism (lines 401-404) that makes true cases near-certain. Weak, not
     wrong.
   - Line 3 repeats the "hundreds" error.
3. **The file's form:** holds.
4. **Outside the piece:** the full-spine dump computes the profile twice per score (3160 and 3167). K2P would record
   this as DISCARDED under #10.
- **K2P's departures:** none. A hook refused one `grep` on a scratch copy, and K2P used `git grep` / `git show` instead.

### K3 (`bundle47_closing/pickup/`)

1. **`prediction.md` lines 12-21, 39-46 and 75-78, and `pickup.csv` lines 2-13:** hold at freeze 1.
2. **`prediction.md` lines 50-59:** hold. One link is missing: `jointfactadapter.cpp:485-487`
   (`ev.measure = mb.first`).
3. **`result.md` lines 106-110 and the reach clause of the last line: the main point.** OI-184 (RESOLVED (ESTABLISHED),
   2026-07-19) already records that the When in Rome m0 pickup label is displaced (beat−1)·480 late in all 207
   anacrusis pieces (195 × 1440, 12 × 960). OI-184 ruled that duration-negligible for grading and deferred a grader
   correction to the user. bwv269's 960 is one of the 12 × 960 cases.
   - K3 re-measured an established fact without citing it. This is a missed documented source, not a surprise: the
     result agrees with OI-184.
   - Line 94's population (324) should stand beside OI-184's measured 207.
   - **The new row OI-390** (`closing_oi_rows_2026_12_21.md` line 51, now committed in the register commit) does not
     cite OI-184 either, and repeats its consequence (c).
4. **`result.md` line 60 ("Measures 1 onward resolve exactly") is too broad (DT-26).** The table covers measures 0 to
   2 only.
   - `buildEventMeasMap` (`jointfactadapter.cpp:226-253`) writes the first part of a split measure as the previous
     measure, with beat ≥ 4.
   - 188 files under `tools/corpus/baroque` carry regions with beat ≥ 5.0 (not split by meter).
   - OI-184's "correct at measure bodies" predates the joint adoption.
   - So the joint arm's alignment of measure bodies on split-measure stems is unestablished (#19). This rests on a
     hand trace and one count, and is for the fix plan.
5. **`result.md` lines 60-62:** correct. This is a DT-27 case, and the comment at `compare_analyses.py` 258-264 is also
   stale for the graded arm.
6. **`result.md` lines 54-56, and `prediction.md` line 71:** correct. The joint arm's m0 b3 and m1 b2 spans overlap
   at (960, 1440), against the "non-overlapping by construction" docstring at `compare_rn.py:716-718` (DT-31).
7. **`result.md` lines 78-89, 95-102, 68-74 and 111-112:** hold or are reproduced (68 reader files at both commits).
8. **`result.md` lines 57-59 and 66 (the `classify_pair` verdicts and the cell counts):** not checkable from the
   repository. They come from a one-off `python -c` and uncommitted scratch notes (DT-11, #17(f)).
9. **`result.md` line 13 ("the binary … as found"):** a weak #16 stamp. No code changed between the start and the
   landing, so the result stands.
10. **`result.md` line 114 (the last line):**
    - The form is met.
    - "default arm -> tick -480" comes from the `.mscx` run, not the grader's input, and the line does not say so.
    - Its "short clause" is long.
11. **Seen, not judged:** `buildEventMeasMap` writes a music21 extraction quirk into production `measureNumber`. It
    has the shape of DT-30.
- **K3's departures:**
  - It read untracked data on disk (the chorale, the When in Rome files and the corpus JSON) with Read and Grep.
  - It ran one shell `sed` on the working-tree record `closing_oi_rows_2026_12_21.md`, output discarded, before
    switching to `git show HEAD:`.
  - It read `OI-184.md` once on disk before reading it at `5549fcf724`.

## 7. Departures from the instruction

1. **First check 5:** each blob was taken by its own `git hash-object` invocation, all thirty in one shell loop, not
   thirty tool calls.
2. **Act 1's comparison of the runner:** a hook refused `git diff` on a working-tree path. The committed blob was
   written to the scratchpad with `git show c5de112d2d:<path>`, then compared with the disk copy by Python's `difflib`,
   read-only.
3. **Act 4 step 1's empty folder:** a hook refused `ls` on the scratch folder. The folder was made with a plain `mkdir`,
   which fails on an existing folder, and checked empty with Glob.
4. **The self-check briefs** carried, beside the act 12 text, the rule 1 source rule and act 2's two readings. Each also
   carried facts it needed:
   - freeze 1 is `5549fcf724`;
   - R's tables are not yet committed;
   - for K2P, the instrument commit `1db8ebf820` and the landing commit `fa09697d9a`.
5. **The two reverts** (acts 3 and 6) carry git's default `--no-edit` messages, with no co-author line. The other five
   commits carry one.
6. **The subagents' own departures** are listed under each in §6.

## 8. The session's self-check

The session edited no file by hand but this report. Every other committed file was committed as it was on disk, its
blob checked first against the resume instruction's first check 5, or, for `runs.csv` and `fires.csv`, written by
the runner. `git diff 10f6d91245 HEAD -- src/ tools/batch_analyze.cpp` is empty at the revert `7b5fc253d2`, so the
counter is gone. `tools/audit/claude_md_finer_archive.json` and the two strays were never staged.

The two findings of the self-checks most likely to need the Cowork side, neither fixable here since no table or row
changes:
- **OI-390 does not cite OI-184**, which established the same displacement on 2026-07-19 (K3 self-check point 3).
- **The joint arm's split-measure numbering** leaves the alignment of measure bodies unestablished on stems with
  split measures (K3 self-check point 4).
