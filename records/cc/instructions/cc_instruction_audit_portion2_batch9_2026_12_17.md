# CC instruction — the audit's blind pass over its second portion, run 9 of 9: every statement of the L2 specification located in the code, then the freeze commit

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** The audit's passes are written by Opus from here on
> (the user's ruling of 2026-12-16, 09:05: when a portion's sampled error rate exceeds the threshold's bound, Opus
> rewrites its rows and then writes the rest; that has happened). Effort high because every outcome is a judgment read at the code
> against a long specification. **Use no subagent:** every outcome, search and finding is written by this session.
>
> **This is a blind pass.** You are given the inventory, the rubric and the standard the code is compared with, and
> nothing else. You read only the files this instruction names before its freeze heading, and the source files under
> `src/` (§2). You follow no pointer that one of those files gives to another file, and you search nowhere but `src/`
> and the specification files of §2. You list no folder outside `src/`.
> If you find that you have opened a file outside what §2 allows, say so in the report with its path and the time,
> and go on.
> If the harness loads a memory index or any other text into the session at its start, do not act on it and follow
> no pointer it gives; say in the report what it named.
>
> **Checked before release by the writer:** this file was checked by the withholding script against every
> withholding requirement of this pass, each hit settled; the check script was run on made-up tables, one valid set
> and one with planted errors, and found every planted error. **Checked by a fresh reader:** see the line below,
> which the Cowork side fills in. Run this instruction only if that line records the check.
>
> **Fresh reader's check:** RECORDED, 2026-12-17. A fresh reader checked this file against run 8's, the first
> portion's statement act, the check script, the row list and the clone, and found five points of the first kind,
> all corrected, with four wording points. Nothing changed after the check but these corrections.

## 0. What this pass does, in plain words

The audit compares the code of the analysis with the derived specifications. Its method is the protocol
`cowork_audit_protocol.md`, P1 to P10 (its lines 1 to 176). Its first portion, the code that answers to L0 and L1,
is done. This is the blind pass (P8, its item 1) over its **second portion: the 2,643 rows of the code that answers
to L2**, listed in `tools/audit/specaudit/portion2_rows.csv`. The portion is too large for one session, so its blind
pass is written in nine runs: runs 1 to 8 each give a verdict to every row of one batch (the row list's `batch`
column, whole files together, by folder), and run 9 locates every statement of the L2 specification in the code.
Runs 1 to 8, the verdicts for every row, are done. **This is run 9, the last: every statement of the L2
specification, L2-S1 to L2-S49, located in the code (P3).** It writes no verdict for a row.

It does two things, and then lands the Cowork side's waiting records unread (act 7):
1. **Specification to code (P3).** Each of the 49 statements gets one outcome from a closed set, with the places in
   the code that carry it out and a stated reason; every search it relies on is run over the whole of `src/`, and its
   hits outside the portion's files are listed and dispositioned (rule 3).
2. **The freeze commit.** The four tables are checked by script and committed before anything else is read. Only
   then does the session run its self-check (act 5).

Your outcomes will be measured afterwards on a random sample with the rows of runs 1 to 8, checked in depth against
the definitions of act 2. Counting how often each branch fires on a corpus (P4) is separate work.

**This instruction's path** is `records/cc/instructions/cc_instruction_audit_portion2_batch9_2026_12_17.md`.

## 1. Rules for every act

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

   Rule 1 binds the writer of this instruction, not you. Rule 3 binds every search of this run (act 2): the scope is
   the portion's files, written on exact paths in act 2's table, and the whole tree is `src/`. Its STOP is for a
   mismatch at the code: a search whose per-file counts do not add up to its whole-tree count when you count them
   again. An error in a table (a remainder line missing or miscounted) is corrected until the check script passes.
2. **Nothing in the repository is changed** but the four tables of act 3, written new, the commits of acts 4 and 6,
   and act 7's landing. No source file, test, golden, tool, specification or record is edited. `STATUS.md` is not updated. No
   open-items row and no decisions-register entry is written: this pass's findings are written in its own tables
   only, and the open-items index is not read. Paths that are modified or untracked when you start and are not yours
   are left alone and not opened.
3. **The working-tree read rule.** Read files with the Read and Grep tools, not with shell text utilities; the shell
   is for `git`, for running `python` on the check script, and for first checks 0 and 7 (`CLAUDE.md`, its conventions, and
   `docs/rules/bash_rules.md`). Grep runs with its path set to `src/` (or a file under it) or to one of the
   specification files §2 names, or to one of the three tag tables §2 names. For a count the report needs, the check script prints it (act 3); `python -c` on the
   four tables you wrote is also allowed.
4. **A surprise is a STOP** (the audit phase's rule; #13): where §2's checks do not give what they say, stop, write
   what you found in the report (act 6), make no commit but the report's, and end.
5. **No table is changed after the freeze commit**, whatever the self-check finds; what it finds goes in the report.
6. **Every number in the report is read at its object** by the tool named beside it (the check script's count line,
   `git rev-parse`, `git hash-object`).

## 2. What you read, and the first checks

**Reads before the freeze commit, and only these:**
- `CLAUDE.md` and `STATUS.md` (your boot reads). `STATUS.md` names records and open-items rows; open none of them.
  **`CLAUDE.md`'s table "Read when the task touches it" is not followed before the freeze commit:** this list
  replaces it for this pass. In particular the architecture document's section on the joint estimator and the
  factorization contract it points to, the scoring model documents, and the open-items and decisions indexes are not
  read, though the portion's code touches the joint estimator.
- this instruction;
- `cowork_audit_protocol.md` lines 1 to 176 (P1 to P10), not beyond line 176; open no file it names;
- `docs/rules/bash_rules.md`;
- `FRAMEWORK.md` lines 353 to 857 (§5: the layers' charters, the second axis, what is not a layer, the boundary
  contracts); the passages that cite ruling records are provenance, and you open none of those records;
- `cowork_derived_specification_l2_2026_10_10.md`, the standard of L2, whole (2,778 lines; the statements L2-S1 to
  L2-S49 begin with a bold `**L2-S<n>.` at the start of a line);
- `cowork_derived_specification_l0_l1_2026_09_03.md`, `cowork_derived_specification_l3_2026_11_08.md` and
  `cowork_derived_specification_voice_leading_axis_2026_12_02.md` only at the statements an L2 statement names or
  rests on (an L0 or L1 fact L2 consumes; an L3 fact L2 must not consume), found by Grep on those three files; never
  whole;
- `tools/audit/specaudit/portion2_rows.csv` (the portion's rows; its `file` column gives the portion's files, which
  act 2's table lists), and, for the `OUTSIDE-UNIT` finding only, `tools/audit/specaudit/tag_table.csv`,
  `tools/audit/specaudit/unit_tag_table.csv` and `tools/audit/specaudit/outside_unit_tag_table.csv`;
- the code: any file under `src/` that a statement or a search takes you to (the place that carries a fact out, its
  writer, its reader, its type). **A comment in the code is part of the code's own claim:** a file, record or
  identifier it names is not opened, and a comment that says the code does what the code does not is not a location.

**No other file under `tools/` or `records/` is read before the freeze commit,** and no folder there is listed. That
includes every table and record of the audit's first portion and of this portion's other runs (runs 1 to 8 wrote
verdicts for the portion's rows; you do not read them, so that your locations are your own).

**First checks, in order; any that fails is a STOP (§1 item 4):**
0. `date -Iseconds; echo "exit:$?"` and `python --version; echo "exit:$?"`: the start time and the Python version for
   the report (not a STOP).
1. **This file's banner** records a fresh reader's check. Otherwise STOP before any other act.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `4bbf2113b5393a9b7f9a9c0373bd31e8a471fd7c`, and `git log -1 --format=%s` reads
   `record: the second portion's run-7 withholding record, the progress file, and run 8's dispatch`. Write the commit in the report:
   it is **the start commit**.
3. `git hash-object -w` on this instruction: write its result in the report (the Cowork side compares it with the
   blob it landed; this file cannot carry its own hash).
4. Each command in its own call, `git rev-parse HEAD:<path>` and `git hash-object <path>` both give:
   - `tools/audit/specaudit/portion2_rows.csv`: `1a8b205142ffeb1a10b481cba766a1dc2582f888`;
   - `records/cowork/audit_portion2/p2_batch_check.py`: `4107e606d520f38d239362cfe75707de4a80981f`.
5. `git ls-files -m -- src/` lists nothing, and `git ls-files -o --exclude-standard -- src/` lists nothing (an
   untracked file there would change what the code is).
6. `git ls-files -- tools/audit/specaudit/portion2/batch9/` and
   `git ls-files -o -- tools/audit/specaudit/portion2/batch9/` both exit 0 and list no file (the folder holds
   nothing yet; a warning that the folder cannot be opened is expected and is not a failure). Use only these two
   commands for it: no `ls`, Read or Glob there, which §2 bars.
7. Make an empty folder outside the repository with `mkdir` (allowed for this check), then run
   `python -I records/cowork/audit_portion2/p2_batch_check.py --repo . --commit HEAD --batch 9 --out <that folder>`;
   it exits 2 (it finds no tables), which shows it runs.

## 3. The acts, in order

### Act 1 — read the reads of §2

Read the protocol's lines 1 to 176 whole, then `FRAMEWORK.md` lines 353 to 857, then the L2 specification whole.
Write nothing yet.

### Act 2 — every statement located (specification to code)

**The scope.** The portion's files are exactly these 72, the distinct values of the row list's `file` column; a hit
in one of them is `in_portion`, a hit anywhere else under `src/` is `outside`:

| # | File |
|---|---|
| 1 | `src/composing/analysis/chord/analysisutils.h` |
| 2 | `src/composing/analysis/chord/chordanalyzer.cpp` |
| 3 | `src/composing/analysis/chord/chordanalyzer.h` |
| 4 | `src/composing/analysis/chord/chorddiagnose.cpp` |
| 5 | `src/composing/analysis/chord/chordpostpasses.cpp` |
| 6 | `src/composing/analysis/chord/chordslicedecoder.cpp` |
| 7 | `src/composing/analysis/chord/chordslicedecoder.h` |
| 8 | `src/composing/analysis/chord/postscoringgates.cpp` |
| 9 | `src/composing/analysis/decode/chordpathdecoder.h` |
| 10 | `src/composing/analysis/engravingbridge/regiontonecollector.cpp` |
| 11 | `src/composing/analysis/engravingbridge/regiontoneprimitives.cpp` |
| 12 | `src/composing/analysis/engravingbridge/spellingview.cpp` |
| 13 | `src/composing/analysis/engravingbridge/spellingview.h` |
| 14 | `src/composing/analysis/function/forwardoverride.cpp` |
| 15 | `src/composing/analysis/function/forwardoverride.h` |
| 16 | `src/composing/analysis/function/functionprogression.cpp` |
| 17 | `src/composing/analysis/function/functionprogression.h` |
| 18 | `src/composing/analysis/function/functionrelationallabel.cpp` |
| 19 | `src/composing/analysis/function/functionrelationallabel.h` |
| 20 | `src/composing/analysis/function/functionresolver.cpp` |
| 21 | `src/composing/analysis/function/functionresolver.h` |
| 22 | `src/composing/analysis/function/harmonicfunctionlayer.cpp` |
| 23 | `src/composing/analysis/function/harmonicfunctionlayer.h` |
| 24 | `src/composing/analysis/function/tonicizationlabeler.cpp` |
| 25 | `src/composing/analysis/function/tonicizationlabeler.h` |
| 26 | `src/composing/analysis/harmony/harmonicsegmenter.cpp` |
| 27 | `src/composing/analysis/harmony/harmonicsegmenter.h` |
| 28 | `src/composing/analysis/joint/jointadapter.cpp` |
| 29 | `src/composing/analysis/joint/jointadapter.h` |
| 30 | `src/composing/analysis/joint/jointdecoder.cpp` |
| 31 | `src/composing/analysis/joint/jointdecoder.h` |
| 32 | `src/composing/analysis/joint/jointembeddedartifacts.cpp` |
| 33 | `src/composing/analysis/joint/jointembeddedartifacts.h` |
| 34 | `src/composing/analysis/joint/jointnotationrecord.h` |
| 35 | `src/composing/analysis/joint/jointprimitives.cpp` |
| 36 | `src/composing/analysis/joint/jointprimitives.h` |
| 37 | `src/composing/analysis/joint/jointtables.cpp` |
| 38 | `src/composing/analysis/joint/jointtables.h` |
| 39 | `src/composing/analysis/joint/jointweights.cpp` |
| 40 | `src/composing/analysis/joint/jointweights.h` |
| 41 | `src/composing/analysis/joint/labelclass.cpp` |
| 42 | `src/composing/analysis/joint/labelclass.h` |
| 43 | `src/composing/analysis/key/keymodeanalyzer.cpp` |
| 44 | `src/composing/analysis/key/keymodeanalyzer.h` |
| 45 | `src/composing/analysis/key/keymodesequence.cpp` |
| 46 | `src/composing/analysis/key/keymodesequence.h` |
| 47 | `src/composing/analysis/key/keyresolver.cpp` |
| 48 | `src/composing/analysis/key/keyresolver.h` |
| 49 | `src/composing/analysis/key/modepriorpresets.cpp` |
| 50 | `src/composing/analysis/key/modepriorpresets.h` |
| 51 | `src/composing/analysis/region/harmonicrhythm.h` |
| 52 | `src/composing/analysis/region/regionanalyzer.cpp` |
| 53 | `src/composing/analysis/region/regionanalyzer.h` |
| 54 | `src/composing/analysis/region/sparsechordrefinement.cpp` |
| 55 | `src/composing/analysis/region/sparsechordrefinement.h` |
| 56 | `src/composing/analysis/scoreharvest/metricweights.cpp` |
| 57 | `src/composing/analysis/scoreharvest/metricweights.h` |
| 58 | `src/composing/analysis/section/cadencekeyanchor.cpp` |
| 59 | `src/composing/analysis/section/cadencekeyanchor.h` |
| 60 | `src/composing/analysis/section/jointkeydecision.cpp` |
| 61 | `src/composing/analysis/section/jointkeydecision.h` |
| 62 | `src/composing/analysis/section/localmodulationdetector.cpp` |
| 63 | `src/composing/analysis/section/localmodulationdetector.h` |
| 64 | `src/composing/analysis/section/sectionanalyzer.cpp` |
| 65 | `src/composing/analysis/section/sectionanalyzer.h` |
| 66 | `src/composing/analysis/section/sectionrecordadapter.cpp` |
| 67 | `src/composing/analysis/section/sectionrecordadapter.h` |
| 68 | `src/composing/analysis/types/analysistypes.h` |
| 69 | `src/composing/analyzed_section.h` |
| 70 | `src/notation/internal/notationcomposingbridge.cpp` |
| 71 | `src/notation/internal/notationcomposingbridge.h` |
| 72 | `src/notation/internal/notationcomposingbridgehelpers.cpp` |

For each statement L2-S1 to L2-S49 of the L2 specification, in order, find where the code does what it states. Write
each statement's line to `statements.csv` in the folder `tools/audit/specaudit/portion2/batch9/` (act 3's form) as soon as it is decided, and each search's lines as soon as
they are counted, so that nothing is lost if the session's context is compacted; after a compaction, re-read this
instruction's §1 to §3 and go on from the first statement that has no line.

**The searches (rule 3).** Every search is a Grep over the whole of `src/`, never over the portion's files alone.
Write each search you rely on to `searches.csv` with its id `Q-9-<n>`, its pattern, its purpose (the statement it
serves and the fact it looks for), the number of hits in all of `src/`, the number in the portion's 72 files, and the
number outside them. Take each count from the Grep tool's per-file count output, never by hand, and split it by the
table above. Write the hits outside the 72 files to `remainder.csv`, one line per file and search, with the file's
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

A statement that forbids something (L2 reads no such fact; no such step exists) is `LOCATED` where the code keeps to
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
- [the writer's reading] **What you cannot trace.** You cannot see which code under `src/` the batch tool's joint
  path calls. A place that the in-app record path does not reach, and that is not on the legacy arm or reached only
  from tests, may still be reached by that tool: count it as a production place, and begin the reason
  `batch tool reach unchecked:` naming the place, so that the adjudication can check it. Do not write `UNCLEAR` for
  this alone.

**A disagreement.** Each finding of kind `DISAGREEMENT` or `ABSENT` carries one of the five classes of the audit
phase: `CODE-WRONG`, `SPEC-WRONG`, `BOTH-WRONG`, `BOTH-RIGHT-DIFFERENTLY` (both right, in different ways), `MISSING`
(something missing entirely). The class is your proposal; the Cowork side adjudicates it. Where a search meets, outside
the portion's files, a unit whose code answers to L2 (its tag in one of the three tag tables), write a finding of kind
`OUTSIDE-UNIT` naming the unit and its tag, and name it on the remainder line.

[the writer's reading] **Names and spelling.** Every identifier you write in a cell (a type, a field, a function) is
read at the code first, as the code spells it. Write American English (`normalized`, `neighbor`), as the conventions
of `CLAUDE.md` require. A finding a statement's reason or a remainder line's disposition names is also named in its
`finding` column. A comment that the code contradicts, met at a place you cite, is a finding: kind `DISAGREEMENT`,
class `CODE-WRONG`, its `where` the comment's place.

[the writer's reading] **Before you write each line, read its reason against its outcome:** the reason must state the
test of the outcome given, not of another outcome. A line whose reason meets another outcome's test is corrected
before it is appended.

### Act 3 — the four tables, and the check

Write the tables in the new folder `tools/audit/specaudit/portion2/batch9/`, UTF-8, comma-separated, quoted where a
cell holds a comma, one header line each, exactly, and nothing else in that folder:
- `statements.csv`: `statement,outcome,located,reason,finding`. `statement` is `L2-S<n>`; `located` is
  `src/<file>:<line>` places separated by `;`, or `-` (for `ABSENT` and `NOT-CODE`); `finding` is empty or one or more
  finding ids separated by `;`.
- `searches.csv`: `search,pattern,purpose,total,in_portion,outside`. `search` is `Q-9-<n>`; `total` is
  `in_portion` plus `outside`.
- `remainder.csv`: `search,place,hits,disposition,finding`. `place` is `src/<file>:<line>`, the file's first hit, one
  line per file and search, never a file of the portion; the `hits` of a search's lines sum to its `outside`.
- `findings.csv`: `finding,kind,five_way,where,text`. `finding` is `F-9-<n>`; `kind` is `DISAGREEMENT`,
  `OUTSIDE-UNIT`, `ABSENT` or `REMAINDER`; `five_way` is one of the five classes for `DISAGREEMENT` and `ABSENT`,
  else `-`; `where` is `src/<file>:<line>` places separated by `;`.

Run `python -I records/cowork/audit_portion2/p2_batch_check.py --repo . --commit HEAD --batch 9 --out tools/audit/specaudit/portion2/batch9`
and correct the tables until it exits 0. It checks their form only (every statement once, every outcome a word of the
set, its places in the tree, every search reconciled with its remainder, every finding written and named, every id
carrying the run's number), never your judgment. After any problems it prints `COUNT` lines: the counts the report
gives. Its last line is expected to read `p2 batch 9 check: rows 0 of 0, statements 49 of 49, … problems 0`.

### Act 4 — the freeze commit

Commit exactly the four tables, nothing else. Subject: `audit: the blind pass over the second portion, run 9 of 9,
the L2 specification's 49 statements located, frozen before the self-check`. Push to `origin`, and check that
`git rev-parse HEAD` and `git rev-parse origin/master` agree.

## After the freeze commit

### Act 5 — the self-check

Now, and not before, read `docs/rules/self_check.md` and carry out `CLAUDE.md`'s self-check on what this run wrote,
with `DEFECT_TYPES.md` read whole as it asks. **Change no table.** Write what it finds in the report: for each point,
the statement, search or finding it concerns and what you would now say of it. What the self-check would send to an open-items row goes in the
report instead; this run's authority does not reach that register.

### Act 6 — the report, and its commit

Before writing the report, check act 7's blobs (`git hash-object <path>` on each path of its table, each in its own
call) and give each result in the report. Write `records/cc/reports/cc_report_audit_portion2_batch9_2026_12_17.md`: the start time and the Python version;
each first check's result; the check script's last line, verbatim; the counts of statement outcomes and of findings
by kind (the check script's `COUNT` lines, verbatim); the freeze commit's hash;
any file opened outside §2's reads; the self-check of act 5; and what did not happen. Commit the report alone
(subject `report: the audit's blind pass over the second portion, run 9 of 9, 2026-12-17`), push, and check the refs
again. If a STOP ended the run, the report says where, and it is the only commit.

### Act 7 — land the waiting records, unread, after the report

The Cowork side left these on disk. **Do not open them**: some name what this pass withholds. Their blobs were
checked in act 6 and are in the report; stage exactly the paths whose blob matched, each by its own path, and nothing
else, commit with the subject `record: the second portion's run-8 withholding record, the progress file, and run 9's
dispatch`, push, and check the refs. A file whose blob differed stays unstaged. Your closing message gives this
commit's hash.

| Path | Blob on disk | Status |
|---|---|---|
| `records/cowork/progress.md` | `f95e0d68068fa2d087c24f3eeea188f89c0c39d5` | modified |
| `records/cowork/audit_portion2/withholding_settlement_batch8_2026_12_17.md` | `ed1cf10176d76922fdfcfcb31d0fbae44756ca86` | untracked |
| this instruction (`records/cc/instructions/cc_instruction_audit_portion2_batch9_2026_12_17.md`) | first check 3's blob | untracked |

Never stage `tools/audit/claude_md_finer_archive.json` or any path not in the table above. This commit is the run's last. Make it only if no STOP ended the run.

### What this run does not do

It writes no verdict for a row (runs 1 to 8 did), counts no branch's fires, runs no build, test or measurement, changes no code,
specification or tool, edits no record (act 7 lands records the Cowork side wrote), writes no open-items row, ratifies nothing, and reads no file outside §2 before its
freeze commit.
