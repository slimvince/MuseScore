# CC instruction — P4 over the audit's first portion: how often each of its 94 branches fires on two sets of scores, with a counter that is removed again at the end

> **For Claude Code on Sonnet (`claude-sonnet-5-5`), effort high** (the ruling of 2026-12-16, 01:39: Claude Code with
> Sonnet does the audit's mechanical batches). **Use no subagent.**
>
> **Checked before release by the writer:** the check script was run on made-up tables in a scratch copy of the
> repository, one valid set and one with planted errors, and found every planted error. **Checked by a fresh
> reader:** yes, 2026-12-16 21:40, before landing. It found four points (the test's two includes, commas in chorale
> file names, the disabled-test count in the pass line, counting by the id's text and where the 94 addresses come
> from); all four are fixed. Nothing changed after that but these fixes. Run this instruction only if this banner
> records a fresh reader's check and says which changes, if any, came after it.

## 0. What this run does, in plain words

The audit's protocol (`cowork_audit_protocol.md`, P4) asks, for every branch of an audited portion, how often it
fires on a fixed set of scores: a branch that never fires, or always goes the same way, is found by counting, without
anyone suspecting it. The first portion has 94 branch rows (`tools/audit/specaudit/portion1_rows.csv`, kind
`branches`): 45 in `jointfactadapter.cpp`, 21 in `note_model.cpp`, 11 in `jointdecoder.cpp`, 8 in `metricweights.cpp`,
6 in `regiontonecollector.h`, 3 in `sectionrecordadapter.cpp`, all under `src/composing/analysis/`.

The run, in order: it lands the Cowork side's waiting records (act 1); writes its predictions before anything is
counted (act 2); adds a counter to each of the 94 branches and a test that drives the production path over two sets
of scores, and proves the counter changes nothing (act 3); counts (act 4); freezes the counts (act 5); removes the
counter and the test again, so `src/` is exactly as it was (act 6); and reports (act 7). This is the disposition the
project already uses for such counters (`open_items/OI-110.md`: off by default, byte-identical when off, removed in
its own commit with the adding commit's hash recorded so it can be re-added with one cherry-pick).

The two sets of scores:
- **A, the Bach chorales:** the 361 `.mscx` files of `tools/dcml/bach_chorales/MS3/` (a git-ignored clone on this
  machine), the repertoire the joint estimator was fitted on.
- **B, the large scores:** the 23 files of `tools/extra scores/large/` (the folder name has a space), as listed in
  `kLargeCorpus` of `src/notation/tests/pipeline_snapshot_tests/pipeline_snapshot_tests.cpp`.

**This instruction's path** is `records/cc/instructions/cc_instruction_audit_p4_portion1_2026_12_16.md`.

## 1. Rules for every act

1. **What may change.** Act 1's files, as they are on disk. The predictions table (act 2). In act 3 only: one new
   header `src/composing/analysis/auditfirecounter.h`, the 94 branch conditions wrapped as act 3 says, one `#include`
   of that header in each of the six files, and in `pipeline_snapshot_tests.cpp` one new DISABLED test with the two
   includes it needs (`composing/analysis/auditfirecounter.h` and `composing/analysis/section/sectionrecordadapter.h`);
   all of it is removed in act 6. The tables of act 5. The report. Nothing else: no constant, no behaviour, no golden, nothing
   under `tools/corpus/` or `tools/robust_stop/`, no other tool, specification or record. `STATUS.md` is not updated;
   no open-items row or register entry is written.
2. **Never stage** `tools/audit/claude_md_finer_archive.json`, nor any path that is modified or untracked when you
   start and is not named here. Stage each file by its own path; never `git add -A` or a folder.
3. **Shell:** `docs/rules/bash_rules.md`. Build and test as `BUILD_AND_TEST.md` says (from Git Bash:
   `/c/Qt/Tools/Ninja/ninja.exe -C /c/s/MS/ninja_build_rel <targets>`; the test executables in `ninja_build_rel/`).
   Every command that may return non-zero ends with `; echo "exit:$?"`; long output goes to a file in your scratchpad,
   read with the Read tool. **Never stop a running build or measurement**; if one seems stuck, report it and wait.
4. **A surprise is a STOP** (#13): a first check that does not give what it says, a test that fails with the counter
   off, a count that cannot be produced, or a score that crashes the production path. Stop, write what you found in
   the report, and end. If the counter is already committed when you stop, do act 6 first, so `src/` is left as it
   was.
5. **No table is changed after the freeze commit.** Every number in the report is read at its object (the check
   script's lines, `git rev-parse`, `git diff`).

## 2. What you read, and the first checks

**Reads:** `CLAUDE.md` and `STATUS.md` (your boot reads), and `CLAUDE.md`'s table "Read when the task touches it" as it
directs; this instruction; `docs/rules/bash_rules.md`; `BUILD_AND_TEST.md`; `cowork_audit_protocol.md` P4 (lines 76
to 83); `open_items/OI-110.md`; `tools/audit/specaudit/portion1_rows.csv`; the first pass's
`tools/audit/specaudit/rewrite1_portion1/verdicts.csv` (its `edges` and `reason` columns help the predictions); the
six source files; `pipeline_snapshot_tests.cpp` (how it loads a score, `kLargeCorpus`, the earlier DISABLED drivers);
`src/notation/internal/notationcomposingbridge.cpp` lines 1386 to 1510 (`addHarmonicAnnotationsToSelection`, the
production call sequence); `src/composing/analysis/joint/jointnotationproducer.h`.

**First checks, in order; any that fails is a STOP:**
1. **This file's banner** records a fresh reader's check. Otherwise STOP before any other act.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `b518af54bb9d0b01f50ec2f4e5a4fae0a21ee04f` (**the
   start commit**), and `git remote -v` shows no working push URL for `upstream`.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and
   `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report.
5. `git hash-object` gives these blobs on disk:

   | Path | Blob | State |
   |---|---|---|
   | `DEFECT_TYPES.md` | `b0582e92f2fbef14315ca756a876f17b8a58b567` | modified |
   | `records/cowork/rulings/cowork_rulings_log.md` | `14ee47804e8ff66252afda74c9ddf59ca064b647` | modified |
   | `records/cowork/progress.md` | `a0f59196795f4b1921075d48592b228d64d9308c` | modified |
   | `records/cowork/audit_pass2/pass2_judgment_portion1_2026_12_16.md` | `166a14f93ce6bc8df01b78b0dff96c7d02b4b0ca` | untracked |
   | `records/cowork/audit_p4/p4_check.py` | `a801116585b7533c1cb5aa2c87f27bc1ae99c8d7` | untracked |
   | this instruction | check 4's blob | untracked |

6. `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` list nothing; the folder
   `tools/audit/specaudit/p4_portion1/` does not exist; `tools/dcml/bach_chorales/MS3/` holds 361 `.mscx` files and
   `tools/extra scores/large/` the 23 files `kLargeCorpus` names.
7. **The build is current and green before you touch anything:** build `composing_tests` and
   `pipeline_snapshot_tests`, then run `composing_tests.exe` and `pipeline_snapshot_tests.exe` (no filter; the
   DISABLED tests do not run). Record each one's pass line (`[  PASSED  ] N tests.`). A failure here is a STOP: the counter's proof in act 3
   needs a green start.

## 3. The acts, in order

### Act 1 — land the waiting records

Stage the six paths of check 5's table, each by its own path, and nothing else; `git diff --cached --stat` shows six
files, three of them new. Commit with the subject `record: the second pass's check and its rulings of 2026-12-16
20:39, DT-27 in the catalogue, the P4 check script and dispatch`, push to `origin`, and check that the two refs agree.
That is **the landing commit**.

### Act 2 — the predictions, before any count

Write `tools/audit/specaudit/p4_portion1/predictions.csv` — `address,population,prediction,reason` — two lines for
each of the 94 branch rows, one per population (`A`, `B`). `address` is the row's address as `verdicts.csv` writes it
(`<file>:<line>:branches:<n>`). `prediction` is what you expect the branch to do on that population: `DEAD` (its
condition is never evaluated), `ALWAYS-TRUE`, `ALWAYS-FALSE`, or `MIXED`; `reason` is one sentence from the code (for
example: "the score always has a first measure"). For a ternary or an `else if`, the condition is the one the row's
line tests. Commit this file alone (subject `audit: P4 predictions for the first portion's 94 branches, written
before any count`), push. That is **the predictions commit**. The audit's rule 5 grades the outcome against it.

### Act 3 — the counter, the test, and the proof that the counter changes nothing

1. **The header** `src/composing/analysis/auditfirecounter.h`, header-only, in the namespace
   `mu::composing::analysis::audit`: an `inline bool fire(const char* id, bool cond)` that returns `cond` unchanged,
   and, only while a global flag is on, adds one to the true or false count of `id`, keyed by the id's string content
   (never by the pointer: the same literal is compiled into several translation units); `setEnabled(bool)`, `reset()`, and a
   read of all counts. Off by default. No allocation, lock or I/O happens while the flag is off.
2. **The 94 wraps.** In each branch row's condition, wrap the tested expression once:
   `if (cond)` becomes `if (audit::fire("<address>", cond))`; `c ? x : y` becomes `audit::fire("<address>", c) ? x : y`;
   `else if (cond)` likewise. `<address>` is the row's address exactly. The expression is evaluated once, as before.
   Add the include to each of the six files. Where a row's line holds no condition you can wrap (a row the inventory
   placed on a line whose test is elsewhere), wrap the test the row's `context` in `tools/audit/specaudit/
   specaudit_branches.csv` names, and say so in the report. A row you cannot place at all is a STOP.
3. **The test:** `TEST(AuditPortion1Fire, DISABLED_Sweep)` in `pipeline_snapshot_tests.cpp`. For each score of A, then
   of B: load it as the file's other drivers do; with the counter **off**, compute `excludeStaves =
   chordTrackExcludeStaves(score)` and the score's event count from `buildAdapterFacts(score, std::string(),
   excludeStaves)` (this decides the cap below and fills `scores.csv`; it is not counted); then switch the counter
   on and run the production sequence of `addHarmonicAnnotationsToSelection` over the whole score, without its
   selection test and without writing anything into the score: `produceNotationRecord(score, std::string(), excludeStaves)`,
   and, if the record is `ok`, `analyzeSectionFromRecord(score, <score start>, <score end>, excludeStaves,
   rec.record)`; switch the counter off; close the score. **A score of B with more than 4,000 events** (the cap the
   large-score profile already uses) is run as facts only: `buildAdapterFacts(score, std::string(), excludeStaves)`
   (counter on) instead of the production sequence, because its decode may not finish; its line in `scores.csv` says so. The test
   accumulates the counts per population and writes `fires.csv` and `scores.csv` (act 5) to
   `tools/audit/specaudit/p4_portion1/`, taking the 94 addresses from `tools/audit/specaudit/portion1_rows.csv`
   (kind `branches`) at run time, so a branch never reached gets its `0,0,0` line. It quotes every text field as
   CSV does (double quotes around it, an inner quote doubled): chorale file names contain commas. It changes no golden.
4. **Build** `composing_tests` and `pipeline_snapshot_tests`. **The proof:** run `composing_tests.exe` and
   `pipeline_snapshot_tests.exe` (no filter) with the counter compiled in and off; each must give the same pass line
   (`[  PASSED  ] N tests.`) as first check 7, the snapshot goldens byte-identical; the count of disabled tests rises
   by one and is not compared. Any difference is a STOP.
5. Commit the header, the six files and the test file (subject `audit: default-off P4 fire counter on the first
   portion's 94 branches and its DISABLED sweep test; removed again at the end of this run`), push. That is **the
   instrument commit**; record its hash for the one-cherry-pick re-add.

### Act 4 — count

Run `pipeline_snapshot_tests.exe --gtest_also_run_disabled_tests --gtest_filter='*AuditPortion1Fire*'`, its output to
a scratchpad file. Do not stop it. Read its pass line and the tables it wrote.

### Act 5 — the tables, the check, the freeze

In `tools/audit/specaudit/p4_portion1/`, beside `predictions.csv`, UTF-8, comma-separated, one header line:
- `fires.csv` — `address,population,evaluated,true_count,false_count`: one line per branch row per population (188),
  written by the test; a row never reached has `0,0,0`.
- `scores.csv` — `population,score,events,run,note`: one line per score (361 for A, 23 for B). `events` is the event
  count of the uncounted `buildAdapterFacts` call; `run` is `full`, `facts-only` or `load-failed`;
  `note` says why for any score not run in full.
- `sites.csv` — `address,site`, written by you: for each branch row, the `<file>:<line>` of its wrap at the instrument
  commit.

Run `python -I records/cowork/audit_p4/p4_check.py --repo . --instrument <the instrument commit> --predictions <the
predictions commit> --out tools/audit/specaudit/p4_portion1 > "<scratchpad>/p4_check.txt" 2>&1; echo "exit:$?"`. A
problem in `sites.csv` you correct and run again; a problem in the test's own tables is a STOP (the count is wrong,
not the table). When it exits 0, commit the three tables (subject `audit: P4 fire counts of the first portion's 94
branches on the Bach chorales and the large scores, frozen`), push. That is **the freeze commit**.

### Act 6 — remove the counter

`git revert --no-edit <the instrument commit>`, push. Then `git diff <the start commit> HEAD -- src/` must print
nothing (into a scratchpad file; read it); otherwise STOP. Rebuild `composing_tests` and `pipeline_snapshot_tests`
so the build folder matches the tree again, and run both once more: the pass lines of first check 7.

### Act 7 — the report

Write `records/cc/reports/cc_report_audit_p4_portion1_2026_12_16.md`: the start time and Python version; each first
check's result and pass line; the five commits' hashes (landing, predictions, instrument, freeze, revert); any row
wrapped by its `context` instead of its line; the facts-only and load-failed scores; the check script's population
lines and count line, verbatim; per population the rows that were DEAD, ALWAYS-TRUE and ALWAYS-FALSE, each with its
prediction; the rows dead on one population and live on the other; and what did not happen. Commit the report alone
(subject `report: P4 fire counts over the audit's first portion, 2026-12-16`), push, check the refs.

### What this run does not do

It judges no row, changes no verdict, fixes nothing, tunes nothing, moves no golden, and leaves `src/` as it found it.
The meaning of each count is the Cowork side's to read.
