# CC instruction — P4 over the audit's second portion (L2): how often each of its 560 branches fires on two sets of scores, driven through the in-app annotation and status-bar paths, with a counter that is removed again at the end

> **For Claude Code on Sonnet (`claude-sonnet-5-5`), effort high** (the ruling of 2026-12-16, 01:39: Claude Code with
> Sonnet does the audit's mechanical batches). **Use no subagent.** This is the first portion's P4 run
> (`records/cc/instructions/cc_instruction_audit_p4_portion1_2026_12_16.md`, done 2026-12-16 with 0 problems) applied
> to the second portion, changed in: the rows (560), the files (26), the driver (the annotation path and the status
> bar instead of the record calls alone), large scores (skipped above the event cap, since every path decodes the
> whole score), and the rules for `switch`/`case` rows.
>
> **Checked before release by the writer:** the check script was run on made-up tables in a scratch copy of the
> repository (560 sites marked at the row lines), one valid set (0 problems) and one with planted errors (each found).
>
> **Fresh reader's check:** RECORDED, 2026-12-18. A fresh reader checked the blobs, every cited path and function, the
> test target's links, the check script, and sampled the branch rows at their lines. It found four points of the first
> kind (no rule for the 53 `switch`/`case` rows and a `constexpr` function; the unqualified call in two files outside
> the namespace; large scores that a range cap does not cap, since every path decodes the whole score; restoring
> `src/` after a STOP inside act 3), all corrected, and five wording points (the order of `n`, lines a wrap spans, the
> build's compiler environment, the settings read through callees, the event count), all taken.

## 0. What this run does, in plain words

The audit's protocol (`cowork_audit_protocol.md`, P4) asks, for every branch of an audited portion, how often it
fires on a fixed set of scores: a branch that never fires, or always goes the same way, is found by counting. The
second portion has **560 branch rows** (`tools/audit/specaudit/portion2_rows.csv`, kind `branches`) in 26 files: 25
under `src/composing/analysis/` and `src/notation/internal/notationcomposingbridge.cpp`. Many are in code no
production path reaches (the function folder, the slice decoder, legacy helpers); they are expected to count zero,
and the predictions say so.

The run, in order: land the Cowork side's waiting records (act 1); write the predictions before anything is counted
(act 2); add a counter to each of the 560 branches and a test that drives the production paths over two sets of
scores, and prove the counter changes nothing (act 3); count (act 4); freeze (act 5); remove the counter and the test
again, so `src/` is exactly as it was (act 6); report (act 7). The counter is the one the first portion used
(`open_items/OI-110.md`'s disposition: off by default, byte-identical when off, removed in its own commit).

The two sets of scores:
- **A, the Bach chorales:** the 361 `.mscx` files of `tools/dcml/bach_chorales/MS3/` (a git-ignored clone on this
  machine).
- **B, the large scores:** the 23 files of `tools/extra scores/large/` (the folder name has a space), as listed in
  `kLargeCorpus` of `src/notation/tests/pipeline_snapshot_tests/pipeline_snapshot_tests.cpp`.

**This instruction's path** is `records/cc/instructions/cc_instruction_audit_p4_portion2_2026_12_18.md`.

## 1. Rules for every act

1. **What may change.** Act 1's files, as they are on disk. The predictions table (act 2). In act 3 only: one new
   header `src/composing/analysis/auditfirecounter.h`, the 560 branch conditions wrapped as act 3 says (with the
   counting statements and the one `constexpr` removal its switch rule names), one `#include` of that header in each
   of the 26 files, and in `pipeline_snapshot_tests.cpp` one new DISABLED test with the includes it needs; all of it is
   removed in act 6. The tables of act 5. The report. Nothing else: no constant,
   no behavior, no golden, nothing under `tools/corpus/` or `tools/robust_stop/`, no other tool, specification or
   record. `STATUS.md` is not updated; no open-items row or register entry is written.
2. **Never stage** `tools/audit/claude_md_finer_archive.json`, nor any path that is modified or untracked when you
   start and is not named here. Stage each file by its own path; never `git add -A` or a folder.
3. **Shell:** `docs/rules/bash_rules.md`. Build and test as `BUILD_AND_TEST.md` says (from Git Bash:
   `/c/Qt/Tools/Ninja/ninja.exe -C /c/s/MS/ninja_build_rel <targets>`; the test executables in `ninja_build_rel/`).
   The first portion's P4 run found that line fails from Git Bash without the compiler's environment
   (`Cannot open include file: 'cstddef'`) and built through a scratch `.bat` that calls `vcvars64.bat` and then the
   same `ninja` targets, as `setup_and_build.bat` does: do the same.
   Every command that may return non-zero ends with `; echo "exit:$?"`; long output goes to a file in your scratchpad,
   read with the Read tool. **Never stop a running build or measurement**; if one seems stuck, report it and wait.
4. **A surprise is a STOP** (#13): a first check that does not give what it says, a test that fails with the counter
   off, a count that cannot be produced, or a score that crashes a production path. Stop, write what you found in the
   report, and end. If the counter is already committed when you stop, do act 6 first, so `src/` is left as it was;
   if you stop inside act 3 before its commit, restore every changed file under `src/` with `git checkout -- <path>`,
   each by its own path, and delete the new header, so `src/` is left as it was.
5. **No table is changed after the freeze commit.** Every number in the report is read at its object (the check
   script's lines, `git rev-parse`, `git diff`).

## 2. What you read, and the first checks

**Reads:** `CLAUDE.md` and `STATUS.md` (your boot reads), and `CLAUDE.md`'s table "Read when the task touches it" as it
directs; this instruction; the first portion's P4 instruction and report
(`records/cc/reports/cc_report_audit_p4_portion1_2026_12_16.md`); `docs/rules/bash_rules.md`; `BUILD_AND_TEST.md`;
`cowork_audit_protocol.md` P4 (lines 76 to 83); `open_items/OI-110.md`; `tools/audit/specaudit/portion2_rows.csv`;
the blind pass's `tools/audit/specaudit/portion2/batch1/` to `batch8/` `verdicts.csv` (their `edges`, `consumers` and
`reason` columns help the predictions); `records/cowork/audit_settling/out/settle_reading_c.csv` (which units are
live, exempt or unreached); the 26 source files; `pipeline_snapshot_tests.cpp` (how it loads a score, `kLargeCorpus`,
`endTickForMeasureCap`, the range-selection driver near its line 430, and the earlier DISABLED drivers);
`src/notation/internal/notationcomposingbridge.h` and `.cpp` (`addHarmonicAnnotationsToSelection`,
`analyzeHarmonicContextAtTick`); `src/composing/composingconfiguration.cpp` (the settings' defaults); the first
portion's instrument commit `39ae85235d` (`git show`), whose counter header this run reuses.

**First checks, in order; any that fails is a STOP:**
1. **This file's banner** records a fresh reader's check. Otherwise STOP before any other act.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `80119c39dd42a456dcf022ad96f0e11d300bc45c` (**the
   start commit**), and `git remote -v` shows no working push URL for `upstream`.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and
   `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report.
5. `git hash-object` gives these blobs on disk:

   | Path | Blob | State |
   |---|---|---|
   | `records/cowork/progress.md` | `f25e2adb80f653102f12e42117d3b49939ccc109` | modified |
   | `records/cowork/audit_portion2/gap_adjudication_2026_12_18.md` | `aacfd4acfb157573ef24f28176f06f74fcc9c7b1` | untracked |
   | `records/cowork/audit_p4/p4_check_portion2.py` | `bc764c2b63b860ce3827678b50aaceed0ca46619` | untracked |
   | this instruction | check 4's blob | untracked |

6. `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` list nothing; the folder
   `tools/audit/specaudit/p4_portion2/` does not exist; `tools/dcml/bach_chorales/MS3/` holds 361 `.mscx` files and
   `tools/extra scores/large/` the 23 files `kLargeCorpus` names.
7. **The build is current and green before you touch anything:** build `composing_tests` and
   `pipeline_snapshot_tests`, then run `composing_tests.exe` and `pipeline_snapshot_tests.exe` (no filter; the
   DISABLED tests do not run). Record each one's pass line (`[  PASSED  ] N tests.`). A failure here is a STOP.

## 3. The acts, in order

### Act 1 — land the waiting records

Stage the four paths of check 5's table, each by its own path, and nothing else; `git diff --cached --stat` shows
four files, three of them new. Commit with the subject `record: the gap run's adjudication, the progress file, and
the second portion's P4 check script and dispatch`, push to `origin`, and check that the two refs agree. That is
**the landing commit**.

### Act 2 — the predictions, before any count

Write `tools/audit/specaudit/p4_portion2/predictions.csv` — `address,population,prediction,reason` — two lines for
each of the 560 branch rows, one per population (`A`, `B`). `address` is the row's address as `verdicts.csv` writes it
(`<file>:<line>:branches:<n>`). `prediction` is what you expect the branch to do on that population under act 3's
driver: `DEAD` (its condition is never evaluated), `ALWAYS-TRUE`, `ALWAYS-FALSE`, or `MIXED`; `reason` is one
sentence from the code. A branch in a unit the settle table gives as `exempt` or `unreached`, or reached by no call
from act 3's driver, is predicted `DEAD`, and its reason says which. For a ternary or an `else if`, the condition is
the one the row's line tests. Commit this file alone (subject `audit: P4 predictions for the second portion's 560
branches, written before any count`), push. That is **the predictions commit**.

### Act 3 — the counter, the test, and the proof that the counter changes nothing

1. **The header** `src/composing/analysis/auditfirecounter.h`: take it as it is at `39ae85235d`
   (`git show 39ae85235d:src/composing/analysis/auditfirecounter.h`), unchanged: `audit::fire(id, cond)` returns
   `cond` and counts only while enabled, keyed by the id's string content; off by default.
2. **The 560 wraps.** Always write the call fully qualified, `mu::composing::analysis::audit::fire` (shown below as
   `fire`): two of the files sit outside that namespace. In each branch row's condition, wrap the tested expression
   once: `if (cond)` becomes `if (fire("<address>", cond))`; `c ? x : y` becomes `fire("<address>", c) ? x : y`;
   `else if (cond)` likewise. A condition split over several lines, or a `?` that begins its line, is wrapped whole,
   the call spanning the lines. `<address>` is the row's address exactly. The expression is evaluated once, as before.
   Where several tests stand on one row's line, `n` counts them from left to right.
   **`switch` and `case` rows (53: 6 `switch`, 47 `case`).** A `case` label cannot be wrapped. For each `switch` that
   has rows: take its value once into a new local just before it (`const auto auditSwitchValue = <expr>;`, a name not
   used in that scope) and switch on that local; for the `switch` row itself, if it has one, add
   `fire("<switch address>", true);` before the `switch` (its count is how often the switch is reached); and for each
   `case` row add `fire("<case address>", auditSwitchValue == <label>);` before the `switch`, one per row, in the order of
   the labels (two labels on one line are `n` 1 and 2, left to right). `keyModeIsMajor` (`keymodeanalyzer.h`) is
   `inline constexpr`; drop `constexpr` from it in the instrument commit only (act 6 restores it). If the build then
   fails because a constant expression needs it, that is a STOP. Add the include to each of the 26 files (in `notationcomposingbridge.cpp`
   as `composing/analysis/auditfirecounter.h`, the form its other composing includes take). Where a row's line holds
   no condition you can wrap, wrap the test the row's `context` in `tools/audit/specaudit/specaudit_branches.csv`
   names, and say so in the report. Where two rows share one condition (the same line, `n` 1 and 2 for two tests),
   wrap each test with its own address. A row you cannot place at all is a STOP.
3. **The settings.** In the test, before any score, set the composing configuration to the defaults
   `composingconfiguration.cpp` declares (`setDefaultValue`) for every setting that `addHarmonicAnnotationsToSelection`
   and `analyzeHarmonicContextAtTick` read, directly and through their callees (`useJointNotationRecord` true,
   `useRegionalAccumulation` true and the minimum display duration among them), and record each value in the report.
4. **The test:** `TEST(AuditPortion2Fire, DISABLED_Sweep)` in `pipeline_snapshot_tests.cpp`. For each score of A, then
   of B: load it as the file's other drivers do; with the counter **off**, compute `excludeStaves =
   chordTrackExcludeStaves(score)` and the score's event count, the size of the event list of
   `buildAdapterFacts(score, std::string(), excludeStaves)` (as the large-score profile reads it; for `scores.csv`, not
   counted). **A score with more than 4,000 events** (the cap the large-score profile uses) is not run further: both
   in-app paths decode the whole score whatever the range, and such a decode may not finish; its `run` is `skipped`.
   For every other score, switch the counter **on** and run the two in-app paths:
   - **the annotation:** select the range from the first ChordRest segment to the score's end over all staves (as the
     driver near line 430 does) and call `addHarmonicAnnotationsToSelection(score, true, true, false)`;
   - **the status bar:** call `analyzeHarmonicContextAtTick(score, tick)` three times, after the annotation: at the
     first ChordRest tick of the first measure, of the middle measure, and of the last measure (each call decodes the
     whole score, so more calls would add hours and no branch);
   switch the counter off; close the score without saving.
   Four whole-score decodes per score: expect the sweep to take some hours (a chorale's decode takes seconds); do not
   stop it. The test accumulates the counts per population and writes `fires.csv` and `scores.csv` (act 5)
   to `tools/audit/specaudit/p4_portion2/`, taking the 560 addresses from `portion2_rows.csv` (kind `branches`) at run
   time, so a branch never reached gets its `0,0,0` line. It quotes every text field as CSV does (chorale file names
   contain commas). It changes no golden.
5. **Build** `composing_tests` and `pipeline_snapshot_tests`. **The proof:** run `composing_tests.exe` and
   `pipeline_snapshot_tests.exe` (no filter) with the counter compiled in and off; each must give the same pass line
   as first check 7, the snapshot goldens byte-identical; the count of disabled tests rises by one and is not
   compared. Any difference is a STOP.
6. Commit the header, the 26 files and the test file (subject `audit: default-off P4 fire counter on the second
   portion's 560 branches and its DISABLED sweep test; removed again at the end of this run`), push. That is **the
   instrument commit**; record its hash for the one-cherry-pick re-add.

### Act 4 — count

Run `pipeline_snapshot_tests.exe --gtest_also_run_disabled_tests --gtest_filter='*AuditPortion2Fire*'`, its output to a
scratchpad file. Do not stop it. Read its pass line and the tables it wrote.

### Act 5 — the tables, the check, the freeze

In `tools/audit/specaudit/p4_portion2/`, beside `predictions.csv`, UTF-8, comma-separated, one header line:
- `fires.csv` — `address,population,evaluated,true_count,false_count`: one line per branch row per population
  (1,120), written by the test; a row never reached has `0,0,0`.
- `scores.csv` — `population,score,events,run,note`: one line per score (361 for A, 23 for B). `events` is the event
  count of the uncounted `buildAdapterFacts` call; `run` is `full`, `skipped` or `load-failed`; `note` says why for
  any score not run in full.
- `sites.csv` — `address,site`, written by you: for each branch row, the `<file>:<line>` of its wrap at the instrument
  commit.

Run `python -I records/cowork/audit_p4/p4_check_portion2.py --repo . --instrument <the instrument commit> --predictions
<the predictions commit> --out tools/audit/specaudit/p4_portion2 > "<scratchpad>/p4_check.txt" 2>&1; echo "exit:$?"`.
A problem in `sites.csv` you correct and run again; a problem in the test's own tables is a STOP (the count is wrong,
not the table). When it exits 0, commit the three tables (subject `audit: P4 fire counts of the second portion's 560
branches on the Bach chorales and the large scores, frozen`), push. That is **the freeze commit**.

### Act 6 — remove the counter

`git revert --no-edit <the instrument commit>`, push. Then `git diff <the start commit> HEAD -- src/` must print
nothing (into a scratchpad file; read it); otherwise STOP. Rebuild `composing_tests` and `pipeline_snapshot_tests`
so the build folder matches the tree again, and run both once more: the pass lines of first check 7.

### Act 7 — the report

Write `records/cc/reports/cc_report_audit_p4_portion2_2026_12_18.md`: the start time and Python version; each first
check's result and pass line; the settings of act 3 and their values; the five commits' hashes (landing,
predictions, instrument, freeze, revert); any row wrapped by its `context` instead of its line; the skipped and
load-failed scores; the sweep's duration; the check script's population lines and count line, verbatim; per population the rows that were
DEAD, ALWAYS-TRUE and ALWAYS-FALSE, each with its prediction, grouped by file; the rows dead on one population and live
on the other; the rows whose outcome differs from their prediction; and what did not happen. Commit the report alone
(subject `report: P4 fire counts over the audit's second portion, 2026-12-18`), push, check the refs.

### What this run does not do

It judges no row, changes no verdict, fixes nothing, tunes nothing, moves no golden, drives neither the implode nor
the tuning path (their branches belong to the write-back portion), and leaves `src/` as it found it. The meaning of
each count is the Cowork side's to read.
