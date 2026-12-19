# CC instruction — the audit's blind pass over its third portion (L3), all at once: seven parallel batches, then one freeze commit

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** The audit's rows are written by Opus (the user's ruling
> of 2026-12-16, 09:05). Effort high because every verdict is a judgment read at the code against a long specification.
> **Parallel by design** (the user's rule of 2026-12-18, 22:28): this session writes no verdict itself. It lands the
> row list, then starts **seven subagents at once, in one message**, each on Opus (`model: opus`): batches 1 to 6 give
> a verdict to every row of their batch, and batch 7 locates every statement of the L3 specification in the code.
> The batches share no table and no file they write, so none waits for another. Within a batch one subagent writes
> every line, because a batch's verdicts must be judged by one reader in one order (§3, act 2). After the freeze, seven
> fresh subagents run the self-checks at once.
>
> **This is a blind pass.** The session and every subagent are given the inventory, the rubric and the standard the
> code is compared with, and nothing else. They read only the files this instruction names before its freeze heading,
> and the source files under `src/` (§2). They follow no pointer that one of those files gives to another file, and
> search nowhere but `src/` and the specification files of §2. They list no folder outside `src/`.
> If a file outside what §2 allows is opened, the report says so with its path and the time, and the work goes on.
> If the harness loads a memory index or any other text into the session at its start, do not act on it and follow
> no pointer it gives; say in the report what it named, and give it to no subagent.
>
> **Checked before release by the writer:** this file was checked by the withholding script against every
> withholding requirement of this pass, each hit settled; the check script was run on made-up tables, one valid set
> and one with planted errors, and found every planted error; the row-list script was run on a clone of the
> repository and gave the expected output and blob. **Checked by a fresh reader:** see the line below, which the
> Cowork side fills in. Run this instruction only if that line records the check.
>
> **Fresh reader's check:** RECORDED, 2026-12-18. A first fresh reader checked this file against the second portion's
> instructions, the row list, both scripts and the clone, and found four points of the first kind; all were corrected,
> with eight wording points. A second reader checked the corrections only; its points were corrected. Nothing changed
> after the checks but those corrections.

## 0. What this pass does, in plain words

The audit compares the code of the analysis with the derived specifications. Its method is the protocol
`cowork_audit_protocol.md`, P1 to P10 (its lines 1 to 176). Its first two portions, the code that answers to L0, L1
and L2, are done. This is the blind pass (P8, its item 1) over its **third portion: the 1,179 rows of the code that
answers to L3**, which act 1 lists in `tools/audit/specaudit/portion3_rows.csv`. The rows come in six parts (the row
list's `part` column):
- `A-L3` (918) and `gap` (20): rows of the analysis module tagged L3;
- `outside` (155): two units outside the module, in the notation bridges, whose earliest charter is L3;
- `from-P2` (41): rows first listed with L2 whose code was found to answer to L3; their `tag` column still reads the
  tag they had there (`L2`, or in one case `mixed`);
- `also-L3` (45): rows that stay in L2's portion and also compute an L3 fact; their `tag` column reads the tag they
  have there.
  They are audited here **for that L3 fact only**.

The portion is written in seven batches at once (the `batch` column, by folder; the carried rows of a file of
another folder sit in batch 6):
- batch 1, the vocabulary folder: 295 rows in 2 units, 2 files;
- batch 2, the function folder: 203 rows in 6 units, 6 files;
- batch 3, the joint estimator's L3 code: 182 rows in 20 units, 7 files;
- batch 4, the progression folder: 139 rows in 2 units, 2 files;
- batch 5, the grouping folder: 103 rows in 2 units, 2 files;
- batch 6, the section folder, the shared types and the carried rows: 257 rows in 28 units, 17 files;
- batch 7: every statement L3-S1 to L3-S42 of the L3 specification located in the code (P3).

It does three things, and then lands the Cowork side's waiting records unread (act 7):
1. **Code to specification (P1, P2).** Every one of the 1,179 rows gets one verdict from a closed set, with the
   rubric's four answers and a stated reason. "No issue" is a verdict with its reason, never a blank.
2. **Specification to code (P3).** Every statement of the L3 specification gets an outcome, with its searches over the
   whole of `src/` and their remainder.
3. **The freeze commit.** The fourteen tables are checked by script and committed before anything else is read. Only
   then do the self-checks run (act 5).

Your verdicts will be measured afterwards on a random sample, checked in depth against the definitions of §4. Counting
how often each branch fires on a corpus (P4) is a separate run.

**This instruction's path** is `records/cc/instructions/cc_instruction_audit_portion3_blind_2026_12_18.md`.

## 1. Rules for every act (they bind the session and every subagent)

1. **The five rules of how the audit is run**, as ruled, which bind this pass (given here as ruled, less one
   sentence of rule 1 on the writer's own tooling; open no other file for them):
   1. **A dispatch does not leak what its pass withholds.** Before any pass of the audit is dispatched, every read
      and every act it requires, those its boot files make mandatory included, and the dispatch's own text are
      checked against every withholding or independence requirement of that pass and against every precondition. A
      read, an act or a passage that carries what the pass withholds, or that a precondition defeats, is a conflict,
      resolved before the dispatch is released.
   2. **A row's layer is taken only from a tag checked at the code.** When a portion of the audit opens, every layer
      or unit tag it inherits is checked again at the code. A unit tagged outside the portion that the code shows
      belongs to it, where the portion's work meets one, is a finding and joins the portion; a row in the portion
      whose tag names the wrong layer or concern is a finding and goes to the portion of its layer; neither is
      dispositioned under the wrong tag.
   3. **An enumeration is complete only over the whole tree it answers for.** Every enumeration the audit relies on
      for completeness (its inventory, a caller scan, a sweep for a pattern) is run over the whole tree its question
      concerns. Where a narrower scope is used, the same pattern is also run over the whole tree, every hit outside
      the scope is listed and dispositioned, and the counts are reconciled: the whole tree's hits less the scope's
      equal the sum of the listed remainder. A mismatch is a STOP; a hit of the remainder left unexplained is a
      finding. The reconciliation is kept in the artifact the enumeration produces. The scope's exclusion is written
      on exact paths, and the listed remainder is derived from that same exclusion, never from a list kept by hand.
   4. **A group named for a cause is not a division by cause.** Where the audit's residual errors, or its findings,
      are grouped under a named cause, the grouping is not reported as a division of them by cause until each member
      has been read at its object against that cause. Until then the group is reported as sorted by an assumed cause,
      and a member found to have another cause is moved and recorded.
   5. **A predicted benefit is graded against its whole prediction.** Where a verdict or a finding depends on a
      benefit predicted from the structure of the code or of the design, the prediction is written before it is
      measured and states both the size of the benefit and the way the mechanism is expected to fail. The outcome is
      graded against both, and a miss on either is recorded as a miss.
   Rule 1 binds the writer of this instruction, not you. Rule 3 binds batch 7's searches; in batches 1 to 6, a claim
   about who reads a field is read at the code by Grep over the whole of `src/`, never over the batch's files alone.
2. **Nothing in the repository is changed** but act 1's four files, the tables of act 2, written new, the commits of
   acts 1, 4 and 6, and act 7's landing. No source file, test, golden, tool, specification or record is edited.
   `STATUS.md` is not updated. No open-items row and no decisions-register entry is written: this pass's findings are
   written in its own tables only, and the open-items index is not read. Paths that are modified or untracked when you
   start and are not yours are left alone and not opened.
3. **The working-tree read rule.** Read files with the Read and Grep tools, not with shell text utilities; the shell
   is for `git`, for running `python` on the two scripts of act 1 (and `python --version`), and for the session's
   `date`, `mkdir` and the saving of act 1's output, as this instruction names them (`CLAUDE.md`, its conventions,
   and `docs/rules/bash_rules.md`, govern the rest). Grep runs with its path set to `src/` (or a file under it) or to one of the
   specification files §2 names. For a count the report needs, the check script prints it; `python -c` on the tables
   a subagent wrote is also allowed, read-only.
4. **A surprise is a STOP** (the audit phase's rule; #13): where §2's checks do not give what they say, stop, write
   what you found in the report (act 6), make no commit but the report's, and end. A subagent that meets a STOP
   returns it to the session, which stops the run.
5. **No verdict is changed after the freeze commit**, whatever the self-checks find; what they find goes in the
   report.
6. **Every number in the report is read at its object** by the tool named beside it (a check script's count line,
   `git rev-parse`, `git hash-object`).
7. **Subagents.** Start each with the Agent tool, `model: opus`, all seven in one message so that they run at once.
   Give each only its brief (§3, act 2): it reads this instruction itself. A subagent writes only in its own folder,
   opens no other batch's folder, and returns only its check script's last line and its notes for the report (any file
   opened outside §2, any STOP). Do not start a subagent for work this instruction gives the session.

## 2. What is read, and the first checks

**Reads before the freeze commit, and only these** (the session and every subagent):
- `CLAUDE.md` and `STATUS.md` (the boot reads). `STATUS.md` names records and open-items rows; open none of them.
  **`CLAUDE.md`'s table "Read when the task touches it" is not followed before the freeze commit:** this list
  replaces it for this pass. In particular the architecture document, the scoring model documents, and the open-items
  and decisions indexes are not read, though the portion's code touches the joint estimator.
- this instruction;
- `cowork_audit_protocol.md` lines 1 to 176 (P1 to P10), not beyond line 176; open no file it names;
- `docs/rules/bash_rules.md`;
- `FRAMEWORK.md` lines 353 to 857 (§5: the layers' charters, the second axis, what is not a layer, the boundary
  contracts); the passages that cite ruling records are provenance, and none of those records is opened;
- `cowork_derived_specification_l3_2026_11_08.md`, the standard of L3, whole (2,526 lines; the statements L3-S1 to
  L3-S42 begin with a bold `**L3-S<n>.` at the start of a line);
- `cowork_derived_specification_l2_2026_10_10.md`, `cowork_derived_specification_l0_l1_2026_09_03.md` and
  `cowork_derived_specification_voice_leading_axis_2026_12_02.md` only at the statements a row is compared with (an
  L0, L1 or L2 fact the row consumes; a row of a mixed unit with an L2 or voice-leading charter), found by Grep on
  those three files for the facts the row computes or reads; never whole;
- `docs/implementation_roadmap.md` lines 180 to 187 (the retirement map R1 to R10), for the code verdict;
- `tools/audit/specaudit/portion3_rows.csv` (each batch writes only its own rows), and, for rule 2's check of tags
  only, `tools/audit/specaudit/tag_table.csv`, `tools/audit/specaudit/unit_tag_table.csv` and
  `tools/audit/specaudit/outside_unit_tag_table.csv`;
- the code: the batch's files (§3) and any other file under `src/` that a row's question takes you to (a reader, a
  writer, a caller, a type). **A comment in the code is part of the code's own claim:** it is audited like the code (a
  premise it states is FACT only if the code bears it out), and a file, record or identifier it names is not opened.

**No other file under `tools/` or `records/` is read before the freeze commit,** and no folder there is listed. That
includes every table and record of the audit's earlier portions. Act 1's script and check script are run, not read.

**First checks, by the session, in order; any that fails is a STOP (§1 item 4):**
0. `date -Iseconds; echo "exit:$?"` and `python --version; echo "exit:$?"`: the start time and the Python version for
   the report (not a STOP).
1. **This file's banner** records a fresh reader's check. Otherwise STOP before any other act.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `541120a17dd33e997245d8fbfde467c1026f38a2`, and `git log -1 --format=%s` reads
   `report: P4 fire counts over the audit's second portion, 2026-12-18`. Write the commit in the report: it is **the start commit**.
3. `git hash-object -w` on this instruction: write its result in the report (the Cowork side compares it with the
   blob it landed; this file cannot carry its own hash).
4. Each command in its own call, `git hash-object <path>` gives, for act 1's files on disk (untracked):
   - `records/cowork/audit_portion3/scripts/portion3_rows.py`: `773a181baefef2a190040deb0e5d7172710118fd`;
   - `records/cowork/audit_portion3/p3_batch_check.py`: `fef67282841f64623e1f57e7a0d741a28031f963`;
   - `records/cowork/audit_portion3/expected_portion3_rows_stdout_2026_12_18.txt`: `795a89fd0bc0db0979540b29503ca78de58ac7bc`.
5. `git ls-files -m -- src/` lists nothing, and `git ls-files -o --exclude-standard -- src/` lists nothing (an
   untracked file there would change what the code is).
6. `git ls-files -- tools/audit/specaudit/portion3/` and `git ls-files -o -- tools/audit/specaudit/portion3/` both
   exit 0 and list no file, and `git ls-files -o -- tools/audit/specaudit/portion3_rows.csv` lists nothing. Use only
   these commands for it: no `ls`, Read or Glob there, which §2 bars.

## 3. The acts, in order

### Act 1 — the row list (the session)

Run `python -I records/cowork/audit_portion3/scripts/portion3_rows.py tools/audit/specaudit/portion3_rows.csv;
echo "exit:$?"`. It exits 0, its output equals the expected file
`records/cowork/audit_portion3/expected_portion3_rows_stdout_2026_12_18.txt` line by line (save the output to a file outside the repository and compare with `git diff
--no-index --ignore-cr-at-eol --exit-code`), and `git hash-object
tools/audit/specaudit/portion3_rows.csv` gives `bf6cf068182390d5aeaacb3e7d82e5d1aa693607`. Any difference is a STOP. Commit exactly the four files (the script, the check script, the expected output and the row list),
subject `audit: the third portion's row list (L3, 1,179 rows), its script and its form check`, push, and check that
`git rev-parse HEAD` and `git rev-parse origin/master` agree. Then make an empty folder outside the repository and run
`python -I records/cowork/audit_portion3/p3_batch_check.py --repo . --commit HEAD --batch 1 --out <that folder>; echo "exit:$?"`: it
exits 2 and its error line names `verdicts.csv` (it read the committed row list and found no table), which shows it
runs. Any other error line is a STOP.

### Act 2 — seven subagents at once

Make the folders `tools/audit/specaudit/portion3/batch1/` to `batch7/` (empty). Then, in **one message**, start seven
subagents with the Agent tool, each with `model: opus`, each with this brief and its own number N:

> You are batch N of the audit's blind pass over its third portion. Read
> `records/cc/instructions/cc_instruction_audit_portion3_blind_2026_12_18.md` from its banner through §3, then its §4
> (batches 1 to 6) or §5 (batch 7), and do batch N as that section says, under its banner, §1 and §2. Write only in `tools/audit/specaudit/portion3/batchN/`. Do not commit. When the check script
> exits 0 on your folder, return its last line verbatim, and a list of any file you opened outside §2's reads, any
> text loaded into your context that you did not ask for, and any STOP.

Wait for all seven. A subagent that returns without a clean check, or with a STOP, is handled in act 3.

### Act 3 — the checks (the session)

Run the check script on each folder, the seven runs at once (one shell call each, in one message):
`python -I records/cowork/audit_portion3/p3_batch_check.py --repo . --commit HEAD --batch N --out tools/audit/specaudit/portion3/batchN`.
Each must exit 0. Where one does not, and every row or statement of the batch has a line, start one fresh subagent
(`model: opus`) for that batch with the brief "Read `records/cc/instructions/cc_instruction_audit_portion3_blind_2026_12_18.md`
from its banner through §3, then its §4 (batches 1 to 6) or §5 (batch 7), and work under its banner, §1 and §2.
Correct the form of batch N's tables in `tools/audit/specaudit/portion3/batchN/` until the check exits 0; change no
verdict's word and no judgment unless a problem line names it, and then judge it by that section's rubric; return the
check's last line", with the problem lines; then run the check again. Where rows or statements have no line, or the
check exits 2 because a table is missing (a subagent that stopped early), start one fresh subagent with act 2's brief
for that batch, told to keep every line already written and go on from the first row or statement that has none;
each line is still written by one reader, and the report says at which row the second writer began. If that one also
returns incomplete, it is a STOP. A STOP from any subagent is a STOP of the run. The
expected last lines read `p3 batch N check: rows <the batch's rows> of <the same>, …, problems 0` for N = 1 to 6, and
`p3 batch 7 check: rows 0 of 0, statements 42 of 42, …, problems 0`.

### Act 4 — the freeze commit (the session)

Commit exactly the tables of the seven folders, nothing else. Subject: `audit: the blind pass over the third portion
(L3, 1,179 rows and 42 statements, seven parallel batches), frozen before the self-check`. Push to `origin`, and check
that `git rev-parse HEAD` and `git rev-parse origin/master` agree.

## 4. The brief of batches 1 to 6: a verdict for every row

**Your batch's units, in this order** (the sorted units of the batch shuffled by `random.Random(1800 + N).shuffle`, so
that the order carries no one's choice); within a unit, take its rows in the row list's order. A unit is the row
list's `unit` column, or its `file` where `unit` is empty. For each unit, read its code whole first, then write one
verdict line per row. Append each unit's lines (a unit over about 40 rows in runs of about 40) to your `verdicts.csv`
(the form below), and each finding they name to your `findings.csv`, as soon as they are done, so that nothing is lost if your context is compacted; after a compaction,
re-read this instruction's §1, §2 and §4 and go on from the first row that has no line.

**Batch 1, the vocabulary folder: 295 rows** in 2 files (`src/composing/analysis/vocabulary/harmonicvocabulary.cpp`, `src/composing/analysis/vocabulary/harmonicvocabulary.h`).
By kind: 122 literals, 68 branches, 58 functions, 37 fields, 7 decls, 3 crosslayer. By tag: 295 `L3`. By part: 292 `A-L3`, 3 `gap`.

| # | Rows | Unit |
|---|---|---|
| 1 | 53 | `src/composing/analysis/vocabulary/harmonicvocabulary.h` |
| 2 | 242 | `src/composing/analysis/vocabulary/harmonicvocabulary.cpp` |

**Batch 2, the function folder: 203 rows** in 6 files (`src/composing/analysis/function/functioncadence.cpp`, `src/composing/analysis/function/functioncadence.h`, `src/composing/analysis/function/functionmodulation.cpp`, `src/composing/analysis/function/functionmodulation.h`, `src/composing/analysis/function/functionoutput.cpp`, `src/composing/analysis/function/functionoutput.h`).
By kind: 69 branches, 59 literals, 30 fields, 22 functions, 13 crosslayer, 10 decls. By tag: 203 `L3`. By part: 198 `A-L3`, 5 `gap`.

| # | Rows | Unit |
|---|---|---|
| 1 | 119 | `src/composing/analysis/function/functioncadence.cpp` |
| 2 | 14 | `src/composing/analysis/function/functionmodulation.cpp` |
| 3 | 44 | `src/composing/analysis/function/functioncadence.h` |
| 4 | 20 | `src/composing/analysis/function/functionmodulation.h` |
| 5 | 1 | `src/composing/analysis/function/functionoutput.cpp` |
| 6 | 5 | `src/composing/analysis/function/functionoutput.h` |

**Batch 3, the joint estimator's L3 code: 182 rows** in 7 files (`src/composing/analysis/joint/jointdecoder.h`, `src/composing/analysis/joint/jointnotationrecord.cpp`, `src/composing/analysis/joint/jointnotationrecord.h`, `src/composing/analysis/joint/jointprimitives.cpp`, `src/composing/analysis/joint/jointprimitives.h`, `src/composing/analysis/joint/jointrender.cpp`, `src/composing/analysis/joint/jointrender.h`).
By kind: 79 literals, 55 branches, 15 fields, 14 functions, 10 decls, 9 crosslayer. By tag: 148 `L3`, 34 `L2`. By part: 146 `A-L3`, 34 `from-P2`, 2 `gap`.

| # | Rows | Unit |
|---|---|---|
| 1 | 5 | `S:src/composing/analysis/joint/jointnotationrecord.h` |
| 2 | 3 | `S:src/composing/analysis/joint/jointprimitives.h` |
| 3 | 2 | `F:src/composing/analysis/joint/jointprimitives.cpp:412:factorSpellingLof` |
| 4 | 48 | `src/composing/analysis/joint/jointnotationrecord.cpp` |
| 5 | 7 | `F:src/composing/analysis/joint/jointprimitives.cpp:388:rootSpellingLof` |
| 6 | 2 | `F:src/composing/analysis/joint/jointrender.cpp:49:jointChordSymbol` |
| 7 | 2 | `S:src/composing/analysis/joint/jointrender.cpp` |
| 8 | 10 | `F:src/composing/analysis/joint/jointprimitives.cpp:330:degreeLofOffset` |
| 9 | 5 | `F:src/composing/analysis/joint/jointprimitives.cpp:380:keySignatureFifths` |
| 10 | 4 | `T:src/composing/analysis/joint/jointnotationrecord.h:EventBassFact` |
| 11 | 1 | `T:src/composing/analysis/joint/jointdecoder.h:SegmentSummary` |
| 12 | 11 | `F:src/composing/analysis/joint/jointrender.cpp:59:jointRenderRn` |
| 13 | 2 | `src/composing/analysis/joint/jointnotationrecord.h` |
| 14 | 29 | `F:src/composing/analysis/joint/jointprimitives.cpp:310:intervalLof` |
| 15 | 2 | `T:src/composing/analysis/joint/jointnotationrecord.h:ModalDegree` |
| 16 | 7 | `F:src/composing/analysis/joint/jointprimitives.cpp:346:frameworkTonicLof` |
| 17 | 4 | `S:src/composing/analysis/joint/jointrender.h` |
| 18 | 4 | `T:src/composing/analysis/joint/jointnotationrecord.h:ModalKeyRun` |
| 19 | 30 | `S:src/composing/analysis/joint/jointprimitives.cpp` |
| 20 | 4 | `T:src/composing/analysis/joint/jointnotationrecord.h:ModalInflection` |

**Batch 4, the progression folder: 139 rows** in 2 files (`src/composing/analysis/progression/progressionrecognizer.cpp`, `src/composing/analysis/progression/progressionrecognizer.h`).
By kind: 54 fields, 32 branches, 31 literals, 12 functions, 8 decls, 2 crosslayer. By tag: 139 `L3`. By part: 133 `A-L3`, 6 `gap`.

| # | Rows | Unit |
|---|---|---|
| 1 | 58 | `src/composing/analysis/progression/progressionrecognizer.cpp` |
| 2 | 81 | `src/composing/analysis/progression/progressionrecognizer.h` |

**Batch 5, the grouping folder: 103 rows** in 2 files (`src/composing/analysis/grouping/groupinglayer.cpp`, `src/composing/analysis/grouping/groupinglayer.h`).
By kind: 56 fields, 24 branches, 17 literals, 3 functions, 2 crosslayer, 1 decls. By tag: 103 `L3`. By part: 102 `A-L3`, 1 `gap`.

| # | Rows | Unit |
|---|---|---|
| 1 | 37 | `src/composing/analysis/grouping/groupinglayer.cpp` |
| 2 | 66 | `src/composing/analysis/grouping/groupinglayer.h` |

**Batch 6, the section folder, the shared types and the carried rows: 257 rows** in 17 files (`src/composing/analysis/chord/chordanalyzer.h`, `src/composing/analysis/joint/jointdecoder.cpp`, `src/composing/analysis/joint/jointdecoder.h`, `src/composing/analysis/joint/jointprimitives.cpp`, `src/composing/analysis/joint/jointprimitives.h`, `src/composing/analysis/key/keymodeanalyzer.h`, `src/composing/analysis/region/sparsechordrefinement.cpp`, `src/composing/analysis/region/sparsechordrefinement.h`, `src/composing/analysis/section/sectionanalyzer.cpp`, `src/composing/analysis/section/sectionanalyzer.h`, `src/composing/analysis/section/sectioncadencedetection.cpp`, `src/composing/analysis/section/sectionrecordadapter.cpp`, `src/composing/analysis/section/sectionrecordadapter.h`, `src/composing/analyzed_section.h`, `src/notation/internal/notationcomposingbridge.cpp`, `src/notation/internal/notationcomposingbridgehelpers.cpp`, `src/notation/internal/notationimplodebridge.cpp`).
By kind: 162 branches, 44 literals, 17 fields, 13 crosslayer, 9 functions, 8 decls, 4 unit. By tag: 155 `mixed` with charters `write-back,L3`, 50 `L3`, 48 `L2`, 3 `mixed` with charters `write-back,L2`, 1 `mixed` with charters `L2,L3`. By part: 155 `outside`, 47 `A-L3`, 45 `also-L3`, 7 `from-P2`, 3 `gap`.

| # | Rows | Unit |
|---|---|---|
| 1 | 1 | `T:src/composing/analyzed_section.h:AnalyzedRegion` |
| 2 | 5 | `F:src/composing/analysis/section/sectionrecordadapter.cpp:272:regionFromRecordSegment` |
| 3 | 5 | `S:src/composing/analysis/section/sectionrecordadapter.cpp` |
| 4 | 5 | `F:src/composing/analysis/joint/jointdecoder.cpp:187:chromaticRootPc` |
| 5 | 1 | `S:src/composing/analysis/joint/jointdecoder.h` |
| 6 | 3 | `F:src/composing/analysis/section/sectionrecordadapter.cpp:183:recordAlternatives` |
| 7 | 4 | `F:src/composing/analysis/section/sectionrecordadapter.cpp:235:chordResultFromRecordSegment` |
| 8 | 1 | `src/composing/analysis/key/keymodeanalyzer.h` |
| 9 | 2 | `S:src/composing/analysis/section/sectionanalyzer.cpp` |
| 10 | 3 | `F:src/composing/analysis/section/sectionanalyzer.cpp:772:groupKeyAreas` |
| 11 | 4 | `T:src/composing/analysis/chord/chordanalyzer.h:ChordIdentity` |
| 12 | 1 | `F:src/notation/internal/notationcomposingbridgehelpers.cpp:100:diatonicDegreeForRootPc` |
| 13 | 2 | `T:src/composing/analysis/section/sectionanalyzer.h:CadenceMarker` |
| 14 | 2 | `src/composing/analysis/region/sparsechordrefinement.h` |
| 15 | 2 | `F:src/composing/analysis/joint/jointdecoder.cpp:205:get` |
| 16 | 1 | `S:src/composing/analysis/joint/jointprimitives.h` |
| 17 | 6 | `src/composing/analysis/region/sparsechordrefinement.cpp` |
| 18 | 2 | `T:src/composing/analysis/section/sectionanalyzer.h:PivotLabel` |
| 19 | 2 | `src/composing/analysis/section/sectionrecordadapter.h` |
| 20 | 34 | `src/composing/analysis/section/sectioncadencedetection.cpp` |
| 21 | 121 | `F:src/notation/internal/notationimplodebridge.cpp:538:emitImplodedChordTrack` |
| 22 | 1 | `T:src/composing/analyzed_section.h:AnalyzedSection` |
| 23 | 6 | `T:src/composing/analyzed_section.h:KeyArea` |
| 24 | 34 | `F:src/notation/internal/notationcomposingbridge.cpp:1062:emitHarmonicAnnotations` |
| 25 | 3 | `src/composing/analysis/section/sectionanalyzer.h` |
| 26 | 3 | `F:src/notation/internal/notationcomposingbridge.cpp:1386:addHarmonicAnnotationsToSelection` |
| 27 | 1 | `T:src/composing/analysis/joint/jointdecoder.h:ChordInfo` |
| 28 | 2 | `F:src/composing/analysis/joint/jointprimitives.cpp:170:pcKeyName` |

**The parts `from-P2` and `also-L3`.** For these rows the tag that rule 2 checks is L3, the portion's own, not the
`tag` column (which reads the tag the row had in L2's portion: `L2`, or for a few `mixed` with their charters):
`CONFIRMED` when the row's code answers to L3; `WRONG:<layer>` (verdict `-`, with a finding of kind `TAG`) when it
answers to no L3 fact. This rule replaces, for these two parts, the rule below on rows tagged with another layer
(they never take `WRONG:L3`) and the rule on `mixed` rows' charters. An `also-L3` row is compared only for the L3 fact
its code computes: its verdict, its four answers and its reason concern that fact.

**What each row is compared with.** A row tagged `L3` is compared with L3's charter in `FRAMEWORK.md` §5 and with the
statements of the L3 specification that bear on it; where it carries or consumes a fact L0, L1 or L2 publishes, also
with the statements of the L0/L1 or L2 specification on that fact. A row tagged `mixed` is compared with every charter in its
`charters` column (each such row is compared with all of them): L3 as above; L2 with L2's charter and the L2
specification's statements on the fact it computes; voice-leading with the second axis's section of §5 and the axis
specification's statements. **Write-back has no charter in §5;** the audit's ruling of 2026-12-16, 09:05 (question 4) has that absence
recorded once, not by this pass, so write no finding for it: a row with write-back among its charters is compared with the charters of the layers whose
published facts it reads.

**The `file_status` column** of the row list is the taggers' reading of the file against the retirement map. Like
the tag, it is checked at the row: it does not decide the code verdict.

**The rubric (P2).** For every row, answer the protocol's four questions in a few words each: what does it assume?
what does it publish? who consumes it? what happens at its edge cases? Then give the verdict of the row's family,
fixed by the row's kind (the `kind` column):

| Kind | Family | Verdicts |
|---|---|---|
| `functions`, `decls`, `unit` | code | `SURVIVES`, or `RETIRES(R<n>)` where an item of the retirement map (`docs/implementation_roadmap.md` lines 180 to 187) names this code |
| `literals` | constant | `ESTABLISHED`, `UNFIT`, `DEAD` |
| `fields`, `crosslayer` | derived fact | `PUBLISHED`, `SILOED`, `TRAPPED`, `DUPLICATED` |
| `branches` | premise | `FACT`, `THEORY`, `RULED`, `ASSUMPTION` |

What the words mean. Each is a test; the row's `reason` states how the row meets the test of the word it gets.
- **premise** (the condition a branch tests). Ask first what grounds the condition, then give the word of that
  ground (the user's ruling of 2026-12-16, 15:13, added `RULED`):
  - `FACT` — the code or a measurement bears the condition out, or it is true by a definition (of an interval, of
    an index, of the twelve pitch classes);
  - `THEORY` — published research answers this specific question, cited as a specification statement cites it;
  - `RULED` — a ratified specification statement, or a ruling stated in a read of §2 (such as a charter of
    `FRAMEWORK.md` §5), fixes the condition, with no research cited for that point; the reason names the statement
    or the passage;
  - `ASSUMPTION` — none of these.

  P2 and `CLAUDE.md` principle 17 (a) name FACT, THEORY and ASSUMPTION only; for this pass the user's ruling extends
  that set by `RULED` and FACT's ground by a definition. This is not a conflict between your reads.
- **constant** (a numeric literal): `ESTABLISHED` when its value is fixed by a specification statement, by a
  definition, or by a measurement that established it (principle 19); `UNFIT` when it changes a result and none of
  those fixes it, as far as the code and your reads show; `DEAD` when no path to any production output reads it.
  [the writer's reading] **A default value (a default argument, or a field's initial value) is judged by its
  readers:** find the callers that rely on the default and the reads that can see the initial value before any
  write; a test is not a production output. A literal that a comment or a name ties to a measurement or record you
  may not open is not `UNFIT` for want of that read: give it `ESTABLISHED`, and the reason begins `cited, not
  opened:` and names what it cites, so that the adjudication can check the citation. [the writer's reading, from the
  ruling of 2026-12-16, 20:39] **A constant never takes `UNCLEAR`**: that word is the derived-fact family's (consumer
  status ambiguous).
- **derived fact** (a field on a surface between layers, or a call or include across layers): `PUBLISHED` when the
  fact is carried on its producing layer's published output, where a consumer reads it or a consumer the architecture
  intends will (P2's rule for the information-loss sweep: information not yet consumed is not by that alone a
  defect); `SILOED` when it is computed and kept where only its own unit or file can read it although a charter or a
  specification statement has it published; `TRAPPED` when it is computed and then dropped or overwritten so that no
  consumer can read it; `DUPLICATED` when the same fact is computed in more than one place (principle 6).
  [the writer's reading] `SILOED` and `TRAPPED` are tests of **who can read** the fact; that a published fact is
  incomplete, coarse or wrongly formed is a disagreement or an absence, written as a finding beside the word the
  readers give. [the writer's reading] A field of a shared type is judged by **who writes it and who reads it**,
  found by Grep over the whole of `src/` for its name; name the writers and readers in `consumers`.
- **code**: `SURVIVES`, or `RETIRES(R<n>)` as the map's item names it, decided at the row, function by function.
- **`UNCLEAR`**, in any family but the constant family, where the code and the reads do not settle the verdict; its reason says what would
  settle it. It is recorded for adjudication and never guessed (`CLAUDE.md`'s conventions: *"Never guess"*).

**The tag (rule 2).** For each row, check its `tag` (and, for a `mixed` row, its `charters`) at the code:
`CONFIRMED`, `WRONG:<layer>` or `ADD:<layer>` (below), each but the first with a finding of kind `TAG` saying which
layer or concern the code answers to (`L0`, `L1`, `L2`, `L3`, `voice-leading`, `measurement`, `write-back`,
`outside`, `test`). [the writer's reading] Decide it **at the row**, by what the row's own code does, and give rows of
one unit that do the same kind of thing the same answer. A row whose code answers to L3, though tagged with another
layer, keeps its verdict: its tag check is `WRONG:L3`. A row whose code answers to any layer or concern other than L3
goes to that layer's portion (rule 2): its line still carries the tag check, the four answers, the reason and in
`compared` the charters you read to decide the tag, but its verdict is `-` and its disagreement `NONE`. A `mixed` row
whose code answers to the layers of its `charters` and also to a layer that list leaves out keeps its verdict,
compared with every charter including the one added: its tag check is `ADD:<layer>`, with a finding of kind `TAG`.
Where your work meets a unit that is not a row of this portion (its tag in one of the three tag tables) whose code
answers to L3, write a finding of kind `OUTSIDE-UNIT` naming the unit and its tag; do not write verdicts for its rows.
Rows of this portion in other batches are written by their own subagents: write no verdict for them.

**A disagreement.** Where the code and a statement it is compared with disagree, write a finding of kind
`DISAGREEMENT` and give it one of the five classes of the audit phase: `CODE-WRONG`, `SPEC-WRONG`, `BOTH-WRONG`,
`BOTH-RIGHT-DIFFERENTLY` (both right, in different ways), `MISSING` (something missing entirely). The class is your
proposal; the Cowork side adjudicates it. The row's `disagreement` column carries the same class; `NONE` where no
finding of kind `DISAGREEMENT` is named. Something a statement requires and the code lacks entirely,
found at a row, is a finding of kind `ABSENT` with its class.

[the writer's reading, from the rulings of 2026-12-16, 09:05 (question 1) and 11:17 (question 1), and the settling
step those rulings adopted] **Who counts as a reader.** The facts below are given here so that you need open nothing
under `tools/`, which §2 bars:
- **Production** is the in-app notation surface with the setting `useJointNotationRecord` at its default, true, and
  the batch analysis tool (its source lies under `tools/`) with its joint option `--joint-inference` or with one of the joint
  estimator's own diagnostic options (in its `main`, the options read at lines 5215 to 5243).
- **The legacy arm** is the code that runs only when that setting is false (the flag-false branches of the notation
  bridges under `src/notation/internal/`, found by Grep for `useJointNotationRecord`), or only on the batch tool's
  default pipeline after the `--joint-inference` branch returns (its `main`, lines 5620 to 5759). The audit's scope
  ruling leaves code reached only through that arm out of the audit, so such code in a row is a sign the settling
  step missed it: give the row its family's word (`DEAD` for a constant read only there; for a field, an include or
  a branch, the word its readers earn; for a function, a declaration or a `unit`, `SURVIVES` unless the retirement
  map names it), begin its reason `legacy arm only:`, and name the branch that reaches it.
- **The batch tool's other diagnostic options**, and tests, are treated as tests: they confer no production reach. A
  constant read only by them is `DEAD`, its reason beginning `tests and diagnostics only:`.
- [the writer's reading, from the batch tool's source read by the Cowork side on 2026-12-17] **The batch tool's joint
  path** (`--joint-inference` and the joint diagnostics) calls under `src/` only code in
  `src/composing/analysis/joint/`; any other code it reaches, it reaches through that folder's calls. So code outside
  that folder is production only through the in-app path or through a call from that folder.

[the writer's reading] **Three clarifications.** (a) A constant that a production path reads is not `DEAD`, even
where its effect is multiplied by a weight of zero; give it the word its value earns (`UNFIT` if nothing fixes its value),
and say in the reason that its weight is zero. (b) The `disagreement` column carries a class only with a finding of kind `DISAGREEMENT`; a row whose
only finding is of kind `ABSENT` takes `NONE` there and names the finding in `finding`. (c) A `mixed` row whose code
answers to one or more of its own charters and to no layer outside them is `CONFIRMED`; `WRONG:<layer>` is for a
code that answers to none of them.

[the writer's reading] **Names and spelling.** Every identifier you write in a cell (a type, a field, a function) is
read at the code first, as the code spells it. Write American English (`normalized`, `neighbor`), as the conventions
of `CLAUDE.md` require. A finding a row's reason names is also named in its `finding` column. A comment that the code contradicts is a finding wherever you meet it under `src/`: kind
`DISAGREEMENT`, class `CODE-WRONG`, its `where` the comment's place.

[the writer's reading] **Before you write each line, read its reason against its word:** the reason must state the
test of the word given, not of another word. A line whose reason meets another word's test is corrected before it is
appended.

**The form.** Write the tables in your folder, UTF-8, comma-separated, quoted where a cell holds a comma, one header
line each, exactly, and nothing else in that folder:
- `verdicts.csv`: `address,unit,kind,family,verdict,tag_check,compared,assumes,publishes,consumers,edges,reason,disagreement,finding`.
  `address` is `<file>:<line>:<kind>:<n>` from the row list's columns; `unit` as above; `family` is `code`,
  `constant`, `derived` or `premise`; `compared` names the statements and charters compared, as `L3 L3-S<n>`,
  `L2 L2-S<n>`, `L0/L1 S-<n>`, `axis <statement>`, `FRAMEWORK §5 <layer>`, separated by `;`; `verdict` is `-` only on
  a row that goes to another layer's portion; `finding` is empty or one or more finding ids separated by `;`.
- `findings.csv`: `finding,kind,five_way,where,text`. `finding` is `F-N-<n>` (your batch's number, then the
  finding's); `kind` is `DISAGREEMENT`, `TAG`, `OUTSIDE-UNIT` or `ABSENT`; `five_way` is one of the five classes for
  `DISAGREEMENT` and `ABSENT`, else `-`; `where` is `src/<file>:<line>` places separated by `;`.

Run `python -I records/cowork/audit_portion3/p3_batch_check.py --repo . --commit HEAD --batch N --out tools/audit/specaudit/portion3/batchN`
and correct the tables until it exits 0. It checks their form only, never your judgment.

## 5. The brief of batch 7: every statement located

**The scope.** The portion's files are exactly these 33, the distinct values of the row list's `file` column; a hit
in one of them is `in_portion`, a hit anywhere else under `src/` is `outside`:

| # | File |
|---|---|
| 1 | `src/composing/analysis/chord/chordanalyzer.h` |
| 2 | `src/composing/analysis/function/functioncadence.cpp` |
| 3 | `src/composing/analysis/function/functioncadence.h` |
| 4 | `src/composing/analysis/function/functionmodulation.cpp` |
| 5 | `src/composing/analysis/function/functionmodulation.h` |
| 6 | `src/composing/analysis/function/functionoutput.cpp` |
| 7 | `src/composing/analysis/function/functionoutput.h` |
| 8 | `src/composing/analysis/grouping/groupinglayer.cpp` |
| 9 | `src/composing/analysis/grouping/groupinglayer.h` |
| 10 | `src/composing/analysis/joint/jointdecoder.cpp` |
| 11 | `src/composing/analysis/joint/jointdecoder.h` |
| 12 | `src/composing/analysis/joint/jointnotationrecord.cpp` |
| 13 | `src/composing/analysis/joint/jointnotationrecord.h` |
| 14 | `src/composing/analysis/joint/jointprimitives.cpp` |
| 15 | `src/composing/analysis/joint/jointprimitives.h` |
| 16 | `src/composing/analysis/joint/jointrender.cpp` |
| 17 | `src/composing/analysis/joint/jointrender.h` |
| 18 | `src/composing/analysis/key/keymodeanalyzer.h` |
| 19 | `src/composing/analysis/progression/progressionrecognizer.cpp` |
| 20 | `src/composing/analysis/progression/progressionrecognizer.h` |
| 21 | `src/composing/analysis/region/sparsechordrefinement.cpp` |
| 22 | `src/composing/analysis/region/sparsechordrefinement.h` |
| 23 | `src/composing/analysis/section/sectionanalyzer.cpp` |
| 24 | `src/composing/analysis/section/sectionanalyzer.h` |
| 25 | `src/composing/analysis/section/sectioncadencedetection.cpp` |
| 26 | `src/composing/analysis/section/sectionrecordadapter.cpp` |
| 27 | `src/composing/analysis/section/sectionrecordadapter.h` |
| 28 | `src/composing/analysis/vocabulary/harmonicvocabulary.cpp` |
| 29 | `src/composing/analysis/vocabulary/harmonicvocabulary.h` |
| 30 | `src/composing/analyzed_section.h` |
| 31 | `src/notation/internal/notationcomposingbridge.cpp` |
| 32 | `src/notation/internal/notationcomposingbridgehelpers.cpp` |
| 33 | `src/notation/internal/notationimplodebridge.cpp` |

For each statement L3-S1 to L3-S42 of the L3 specification, in order, find where the code does what it states. Write
each statement's line to `statements.csv` in the folder `tools/audit/specaudit/portion3/batch7/` (the form at the end of this section) as soon as it is decided, each search's and remainder's lines as soon as
they are counted, and each finding as soon as a line names it, so that nothing is lost if your context is compacted; after a compaction, re-read this
instruction's §1, §2 and §5 and go on from the first statement that has no line.

**The searches (rule 3).** Every search is a Grep over the whole of `src/`, never over the portion's files alone.
Write each search you rely on to `searches.csv` with its id `Q-7-<n>`, its pattern, its purpose (the statement it
serves and the fact it looks for), the number of hits in all of `src/`, the number in the portion's 33 files, and the
number outside them. Take each count from the Grep tool's per-file count output, never by hand, and split it by the
table above. Write the hits outside the 33 files to `remainder.csv`, one line per file and search, with the file's
first hit as its place (a content-mode Grep on that file gives the line), the file's number of hits, and its disposition (what the code there does, and whether it
bears on the statement), **read from the code around the hit, not from the file's path**. A remainder hit whose code
you could not explain is a finding of kind `REMAINDER`. A search's pattern is the code's own names for the fact the
statement concerns (an identifier, a type, a function), taken from the code you read, so that the pattern follows the
statement and not a guess; where one search finds hits in more than 40 files outside the portion, record it as it is,
then give each further search for that statement a pattern that names the fact more exactly, and say so in the
reason. Where a statement needs a search to be decided, run it; do not leave a statement `UNCLEAR` for want of a
search you could have run. A search that finds nothing is still written, with its counts zero, when the outcome rests
on it.

**The outcome.** Give each statement one outcome in `statements.csv`:
- `LOCATED` — the code carries out the statement's fact at the places given. Where it carries it out otherwise than
  the statement says, the outcome is still `LOCATED`, and a finding of kind `DISAGREEMENT` with its class says how;
- `PARTIAL` — the code carries out part of it; a finding of kind `ABSENT` says what is missing (and a finding of kind
  `DISAGREEMENT` any part done otherwise);
- `ABSENT` — nothing in `src/` carries it out; a finding of kind `ABSENT` with its class (`MISSING`, or another of the
  five where the code does something else in its place);
- `NOT-CODE` — the statement states nothing code does (a definition, a verdict on separation, a scope); the reason
  says which;
- `UNCLEAR` — the code and the reads do not settle it; the reason says what would. `located` gives the candidate
  places, or `-` where there are none.

A statement that forbids something (L3 reads no such fact; no such step exists) is `LOCATED` where the code keeps to
it, its places those that show it does (the fact's only readers, the step's absence where it would be), and a finding
of kind `DISAGREEMENT` names each place that breaks it. **The places are production places:** a place the code
reaches only through the legacy arm, a test or a diagnostic (below) does not locate a statement; say in the reason
when the only code that carries a statement out is such code, and write the outcome the production code earns.

[the writer's reading, from the rulings of 2026-12-16, 09:05 (question 1) and 11:17 (question 1), and the settling
step those rulings adopted] **What counts as production.** The facts below are given here so that you need open
nothing under `tools/`, which §2 bars:
- **Production** is the in-app notation surface with the setting `useJointNotationRecord` at its default, true, and
  the batch analysis tool (its source lies under `tools/`) with its joint option `--joint-inference` or with one of the joint
  estimator's own diagnostic options (in its `main`, the options read at lines 5215 to 5243).
- **The legacy arm** is the code that runs only when that setting is false (the flag-false branches of the notation
  bridges under `src/notation/internal/`, found by Grep for `useJointNotationRecord`), or only on the batch tool's
  default pipeline after the `--joint-inference` branch returns (its `main`, lines 5620 to 5759).
- **The batch tool's other diagnostic options**, and tests, are treated as tests: they confer no production reach.
- [the writer's reading, from the batch tool's source read by the Cowork side on 2026-12-17] **The batch tool's joint
  path** (`--joint-inference` and the joint diagnostics) calls under `src/` only code in
  `src/composing/analysis/joint/`; any other code it reaches, it reaches through that folder's calls. So code outside
  that folder is production only through the in-app path or through a call from that folder.

**A disagreement.** Each finding of kind `DISAGREEMENT` or `ABSENT` carries one of the five classes of the audit
phase: `CODE-WRONG`, `SPEC-WRONG`, `BOTH-WRONG`, `BOTH-RIGHT-DIFFERENTLY` (both right, in different ways), `MISSING`
(something missing entirely). The class is your proposal; the Cowork side adjudicates it. Where a search meets, outside
the portion's files, a unit whose code answers to L3 (its tag in one of the three tag tables), write a finding of kind
`OUTSIDE-UNIT` naming the unit and its tag, and name it on the remainder line.

[the writer's reading] **Names and spelling.** Every identifier you write in a cell (a type, a field, a function) is
read at the code first, as the code spells it. Write American English (`normalized`, `neighbor`), as the conventions
of `CLAUDE.md` require. A finding a statement's reason or a remainder line's disposition names is also named in its
`finding` column. A comment that the code contradicts, met at a place you cite, is a finding: kind `DISAGREEMENT`,
class `CODE-WRONG`, its `where` the comment's place.

[the writer's reading] **Before you write each line, read its reason against its outcome:** the reason must state the
test of the outcome given, not of another outcome. A line whose reason meets another outcome's test is corrected
before it is appended.

**The form.** Write the tables in `tools/audit/specaudit/portion3/batch7/`, UTF-8, comma-separated, quoted where a
cell holds a comma, one header line each, exactly, and nothing else in that folder:
- `statements.csv`: `statement,outcome,located,reason,finding`. `statement` is `L3-S<n>`; `located` is
  `src/<file>:<line>` places separated by `;`, or `-` (for `ABSENT` and `NOT-CODE`); `finding` is empty or one or more
  finding ids separated by `;`.
- `searches.csv`: `search,pattern,purpose,total,in_portion,outside`. `search` is `Q-7-<n>`; `total` is `in_portion`
  plus `outside`.
- `remainder.csv`: `search,place,hits,disposition,finding`. `place` is `src/<file>:<line>`, the file's first hit, one
  line per file and search, never a file of the portion; the `hits` of a search's lines sum to its `outside`.
- `findings.csv`: `finding,kind,five_way,where,text`. `finding` is `F-7-<n>`; `kind` is `DISAGREEMENT`,
  `OUTSIDE-UNIT`, `ABSENT` or `REMAINDER`; `five_way` is one of the five classes for `DISAGREEMENT` and `ABSENT`,
  else `-`; `where` is `src/<file>:<line>` places separated by `;`.

Run `python -I records/cowork/audit_portion3/p3_batch_check.py --repo . --commit HEAD --batch 7 --out tools/audit/specaudit/portion3/batch7`
and correct the tables until it exits 0. It checks their form only, never your judgment.

## After the freeze commit

### Act 5 — the self-checks, seven at once

Now, and not before, start seven fresh subagents in one message (`model: opus`), one per batch, each with the brief:
"Read `docs/rules/self_check.md` and carry out `CLAUDE.md`'s self-check on batch N's frozen tables in
`tools/audit/specaudit/portion3/batchN/`, with `DEFECT_TYPES.md` read whole as it asks, and the code each line cites.
Change no table and write no file. Return each point: the row or statement it concerns and what you would now say of
it." What a self-check would send to an open-items row goes in the report instead; this run's authority does not
reach that register.

### Act 6 — the report, and its commit (the session)

Before writing the report, check act 7's blobs (`git hash-object <path>` on each path of its table, each in its own
call) and give each result in the report. Write `records/cc/reports/cc_report_audit_portion3_blind_2026_12_18.md`:
the start time and the Python version; each first check's result; act 1's output and blob; each batch's check-script
last line and `COUNT` lines, verbatim; the freeze commit's hash; the subagents' notes (any file opened outside §2's
reads, any text loaded unasked); the seven self-checks of act 5, by batch; how long each batch took, from the
subagents' start to their return, timed by the session; and what did not happen. Commit the report alone (subject `report: the audit's
blind pass over the third portion, 2026-12-18`), push, and check the refs again. If a STOP ended the run, the report
says where, and it is the run's only commit besides act 1's, if act 1 was reached.

### Act 7 — land the waiting records, unread, after the report

The Cowork side left these on disk. **Do not open them**: some name what this pass withholds. Their blobs were
checked in act 6 and are in the report; stage exactly the paths whose blob matched, each by its own path, and nothing
else, commit with the subject `record: the second portion's P4 judgment and sign-off, the parallel-work rule, the
progress file, and the third portion's blind-pass dispatch`, push, and check the refs. A file whose blob differed
stays unstaged. Your closing message gives this commit's hash.

| Path | Blob on disk | Status |
|---|---|---|
| `records/cowork/progress.md` | `e30acf8de05d54052a4977c9b673696575bc9097` | modified |
| `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `b428d35457fa68976e606c817a426033ccc10194` | modified |
| `records/cowork/rulings/cowork_rulings_log.md` | `a28b0aa34196fbaf80bc91ecc9fa06a0e0f002de` | modified |
| `records/cowork/audit_p4/p4_judgment_portion2_2026_12_18.md` | `010aaffe75997638853e1dc2073d1e89987c9fa2` | untracked |
| `records/cowork/audit_withholding/withholding_requirements.tsv` | `2e66157bdbe11eb33a953f25fc961ee808c8230f` | modified |
| `records/cowork/audit_portion3/withholding_settlement_portion3_blind_2026_12_18.md` | `2ec7350cc58864e0565d89e92d44b2558a57d24d` | untracked |
| this instruction (`records/cc/instructions/cc_instruction_audit_portion3_blind_2026_12_18.md`) | first check 3's blob | untracked |

Never stage `tools/audit/claude_md_finer_archive.json` or any path not in the table above. This commit is the run's
last. Make it only if no STOP ended the run.

### What this run does not do

It counts no branch's fires, runs no build, test or measurement, changes no code, specification or tool, edits no
record (act 7 lands records the Cowork side wrote), writes no open-items row, ratifies nothing, and reads no file
outside §2 before its freeze commit.
