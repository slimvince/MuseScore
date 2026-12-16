# CC instruction — the audit's blind pass over its first portion, rewritten by Opus: a verdict for every row, every statement of the L0/L1 specification located in the code, then the freeze commit

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** An earlier blind pass over the same portion was
> measured on a random sample and its error rate came out above the threshold the user ruled (more than one
> disagreement in 120 rows); by that ruling Opus writes the portion again, whole. **This pass is not a correction of
> the earlier one: you do not read it.** Its tables, its report and every record about it are outside your reads
> (§2), and nothing of them is in this instruction. **Use no subagent:** every verdict, outcome and finding is
> written by this session.
>
> **This is a blind pass.** You are given the inventory, the rubric and the standard the code is compared with, and
> nothing else. You read only the files this instruction names before its freeze heading, and the source files under
> `src/` (§2). You follow no pointer that one of those files gives to another file, and you search nowhere but `src/`
> and the specification files of §2. You list no folder outside `src/`.
> If you find that you have opened a file outside what §2 allows, say so in the report with its path and the time,
> and go on.
>
> **Checked before release by the writer:** this file and its check script were checked by the withholding script
> against every withholding requirement of this pass, each hit settled; the check script was run on made-up tables,
> one valid and one with planted errors, and found every planted error. **Checked by a fresh reader:** see the line
> below, which the Cowork side fills in. Run this instruction only if that line records the check.
>
> **Fresh reader's check:** RECORDED, 2026-12-16. A fresh reader checked this file, its check script and the
> settlement of every withholding hit; its findings were corrected. The record of the check is the Cowork side's.

## 0. What this pass does, in plain words

The audit compares the code of the analysis with the derived specifications. Its method is the protocol
`cowork_audit_protocol.md`, P1 to P10 (its lines 1 to 176). This pass is a blind pass (P8, its item 1) over the
audit's first portion: 293 rows of the inventory, the code that answers to L0 and L1, listed in
`tools/audit/specaudit/portion1_rows.csv`. It does three things:

1. **Code to specification (P1, P2).** Every one of the 293 rows gets one verdict from a closed set, with the
   rubric's four answers and a stated reason. "No issue" is a verdict with its reason, never a blank.
2. **Specification to code (P3).** Every statement of the derived L0/L1 specification, S-1 to S-54, is located in the
   code, or recorded as absent, or recorded as stating nothing the code does.
3. **The freeze commit.** The five tables are checked by script and committed before anything else is read. Only
   then does the session run its self-check (act 6).

Your verdicts will themselves be measured afterwards on a random sample of 120 rows, checked in depth against the
definitions of §3. Counting how often each branch fires on a corpus (P4) is **not** part of this pass; it is a
separate batch.

**This instruction's path** is `records/cc/instructions/cc_instruction_audit_rewrite1_portion1_2026_12_16.md`.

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

   Rule 1 binds the writer of this instruction, not you.
2. **Nothing in the repository is changed** but the five tables of §3 act 4, written new, and the two commits of
   acts 5 and 8. No source file, test, golden, tool, specification or record is edited. `STATUS.md` is not updated.
   No open-items row and no decisions-register entry is written: this pass's findings are written in its own tables
   only, and the open-items index is not read. Paths that are modified or untracked when you start and are not
   yours are left alone and not opened.
3. **The working-tree read rule.** Read files with the Read and Grep tools, not with shell text utilities; the shell
   is for `git` and for running `python` on the check script (`CLAUDE.md`, its conventions, and
   `docs/rules/bash_rules.md`). Grep runs with its path set to `src/` (or a file under it) or to one of the
   specification files §2 names. For a count the report needs, the check script prints it (act 4); `python -c` on the
   five tables you wrote is also allowed.
4. **A surprise is a STOP** (the audit phase's rule; #13): where §2's checks do not give what they say, stop, write
   what you found in the report (act 8), make no commit but the report's, and end.
5. **No verdict is changed after the freeze commit**, whatever the self-check finds; what it finds goes in the report.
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
- `cowork_derived_specification_l0_l1_2026_09_03.md`, the standard of L0 and L1, whole (1,818 lines; the statements
  S-1 to S-54 begin with a bold `**S-<n>.` at the start of a line);
- `cowork_derived_specification_l2_2026_10_10.md`, `cowork_derived_specification_l3_2026_11_08.md` and
  `cowork_derived_specification_voice_leading_axis_2026_12_02.md` only at the statements a row of a mixed unit with
  an L2, L3 or voice-leading charter is compared with (found by Grep on those three files for the facts the row
  computes); never whole;
- `docs/implementation_roadmap.md` lines 180 to 187 (the retirement map R1 to R10), for the code verdict;
- `tools/audit/specaudit/portion1_rows.csv` (the 293 rows), and, for rule 2's check of tags only,
  `tools/audit/specaudit/tag_table.csv`, `tools/audit/specaudit/unit_tag_table.csv` and
  `tools/audit/specaudit/outside_unit_tag_table.csv`;
- the code: the 14 files of the portion — `src/composing/analysis/engravingbridge/regiontonecollector.h`,
  `src/composing/analysis/engravingbridge/regiontoneprimitives.cpp`, `src/composing/analysis/joint/jointdecoder.cpp`,
  `src/composing/analysis/joint/jointdecoder.h`, `src/composing/analysis/joint/jointfactadapter.cpp`,
  `src/composing/analysis/joint/jointfactadapter.h`, `src/composing/analysis/notemodel/note_model.cpp`,
  `src/composing/analysis/notemodel/note_model.h`, `src/composing/analysis/scoreharvest/metricweights.cpp`,
  `src/composing/analysis/scoreharvest/metricweights.h`, `src/composing/analysis/section/sectionrecordadapter.cpp`,
  `src/composing/analysis/slicing/slicer.cpp`, `src/composing/analysis/slicing/slicer.h` and
  `src/notation/internal/notationcomposingbridgehelpers.h` — and any other file under `src/` that a row's question
  takes you to (a callee, a caller, a reader, a type). **A comment in the code is part of the code's own claim:** it is
  audited like the code (a premise it states is FACT only if the code bears it out), and a file, record or
  identifier it names is not opened.

**No other file under `tools/` or `records/` is read before the freeze commit,** and no folder there is listed.

**First checks, in order; any that fails is a STOP (§1 item 4):**
1. `git rev-parse HEAD` and `git rev-parse origin/master` both give `e5d5878502de90646dba9ca8a5b79ac87529a490`.
2. `git hash-object -w` on this instruction: write its result in the report (the Cowork side compares it with the
   blob it landed; this file cannot carry its own hash). `git hash-object -w` on
   `records/cowork/audit_rewrite1/rewrite1_check.py` gives `4c5d9037bfb511c8c90b1215a7b7c196019bd225`.
3. `git ls-files -m` lists none of the 14 files above and nothing else under `src/`, and
   `git ls-files -o --exclude-standard -- src/` lists nothing (an untracked file there would enter every count).
4. The folder `tools/audit/specaudit/rewrite1_portion1/` does not exist yet.
5. Make an empty folder outside the repository with `mkdir` (allowed for this check), then run
   `python -I records/cowork/audit_rewrite1/rewrite1_check.py --repo . --commit HEAD --out <that folder>`; it
   exits 2 (it finds no tables), which shows it runs.

## 3. The acts, in order

### Act 1 — read the reads of §2

Read the protocol's lines 1 to 176 whole, then `FRAMEWORK.md` lines 353 to 857, then the L0/L1 specification whole.
Write nothing yet.

### Act 2 — the verdict for every row (code to specification)

Work through the portion **in this order of units**, drawn at random so that the order carries no one's choice (the sorted units shuffled by
`random.Random(1513).shuffle`); within a unit, take its rows in the row list's order. A unit is the row list's `unit` column, or its `file`
where `unit` is empty. For each unit, read its code whole first, then write one verdict line per row.

| # | Rows | Unit |
|---|---|---|
| 1 | 7 | `F:src/composing/analysis/engravingbridge/regiontonecollector.h:73:isChordTrackStaff` |
| 2 | 2 | `F:src/composing/analysis/joint/jointfactadapter.cpp:205:measureNumberOf` |
| 3 | 1 | `S:src/composing/analysis/joint/jointfactadapter.h` |
| 4 | 2 | `T:src/composing/analysis/scoreharvest/metricweights.h:PedalWindow` |
| 5 | 3 | `T:src/composing/analysis/joint/jointdecoder.h:EventRec` |
| 6 | 3 | `F:src/composing/analysis/joint/jointfactadapter.cpp:60:round4` |
| 7 | 4 | `F:src/composing/analysis/section/sectionrecordadapter.cpp:310:analyzeSectionFromRecord` |
| 8 | 12 | `F:src/composing/analysis/joint/jointfactadapter.cpp:130:buildGrid` |
| 9 | 7 | `F:src/composing/analysis/scoreharvest/metricweights.cpp:131:buildPedalWindowIndex` |
| 10 | 7 | `F:src/composing/analysis/joint/jointfactadapter.cpp:67:beatClass` |
| 11 | 1 | `src/composing/analysis/slicing/slicer.cpp` |
| 12 | 1 | `F:src/composing/analysis/joint/jointfactadapter.cpp:239:buildEventMeasMap` |
| 13 | 3 | `F:src/composing/analysis/joint/jointdecoder.cpp:74:eventBassPc` |
| 14 | 13 | `S:src/composing/analysis/joint/jointfactadapter.cpp` |
| 15 | 5 | `F:src/composing/analysis/joint/jointdecoder.cpp:169:approachWindowPcs` |
| 16 | 3 | `F:src/composing/analysis/joint/jointfactadapter.cpp:191:gridIndexOf` |
| 17 | 2 | `T:src/composing/analysis/joint/jointdecoder.h:NoteRec` |
| 18 | 5 | `F:src/composing/analysis/engravingbridge/regiontonecollector.h:92:staffIsEligible` |
| 19 | 27 | `F:src/composing/analysis/joint/jointfactadapter.cpp:323:buildAdapterFacts` |
| 20 | 49 | `src/composing/analysis/notemodel/note_model.cpp` |
| 21 | 5 | `F:src/composing/analysis/joint/jointdecoder.cpp:153:overlapPcs` |
| 22 | 8 | `T:src/composing/analysis/joint/jointfactadapter.h:AdapterFacts` |
| 23 | 9 | `S:src/composing/analysis/scoreharvest/metricweights.cpp` |
| 24 | 10 | `S:src/composing/analysis/engravingbridge/regiontoneprimitives.cpp` |
| 25 | 13 | `T:src/composing/analysis/joint/jointdecoder.h:Piece` |
| 26 | 43 | `src/composing/analysis/notemodel/note_model.h` |
| 27 | 3 | `S:src/notation/internal/notationcomposingbridgehelpers.h` |
| 28 | 2 | `src/composing/analysis/slicing/slicer.h` |
| 29 | 3 | `F:src/composing/analysis/scoreharvest/metricweights.cpp:55:safeBeatType` |
| 30 | 8 | `F:src/composing/analysis/joint/jointdecoder.cpp:93:prepare` |
| 31 | 6 | `F:src/composing/analysis/joint/jointfactadapter.cpp:212:notePaddedBeat` |
| 32 | 6 | `F:src/composing/analysis/joint/jointfactadapter.cpp:256:eventMeasureBeat` |
| 33 | 10 | `F:src/composing/analysis/joint/jointfactadapter.cpp:114:beatDurTicks` |
| 34 | 10 | `S:src/composing/analysis/engravingbridge/regiontonecollector.h` |

The rows sum to 293. Append each unit's lines to `verdicts.csv` (act 4's form) as soon as the unit is done, so that
nothing is lost if the session's context is compacted; after a compaction, re-read this instruction's §1 to §3 and
go on from the first unit that has no line.

**What each row is compared with.** A row tagged `L0` or `L1` is compared with that layer's charter in `FRAMEWORK.md`
§5 and with the statements of the L0/L1 specification that bear on it. A row tagged `mixed` is compared with every
charter in its `charters` column (each such row is compared with all of them): L0 and L1 as above; L2 with L2's
charter and the L2 specification's statements on the fact it computes; voice-leading with the second axis's
section of §5 and the axis specification's statements; L3 with L3's charter and the L3 specification's statements.
**Write-back has no charter in §5:** a row with write-back among its charters is compared with the charters of the
layers whose published facts it reads, and the absent charter is written once, in this pass, as a finding of kind
`CHARTER`.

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
  [the writer's reading] **A default value (a default argument, or a
  field's initial value) is judged by its readers:** find the callers
  that rely on the default and the reads that can see the initial value before any write; a test is not a
  production output. A literal that a comment or a name ties to a measurement or record you may not open is
  `UNCLEAR`, never `UNFIT`, and the reason names what it cites.
- **derived fact** (a field on a surface between layers, or a call or include across layers): `PUBLISHED` when the
  fact is carried on its producing layer's published output, where a consumer reads it or a consumer the architecture
  intends will (P2's rule for the information-loss sweep: information not yet consumed is not by that alone a
  defect); `SILOED` when it is computed and kept where only its own unit or file can read it although a charter or a
  specification statement has it published; `TRAPPED` when it is computed and then dropped or overwritten so that no
  consumer can read it; `DUPLICATED` when the same fact is computed in more than one place (principle 6).
  [the writer's reading] `SILOED` and `TRAPPED` are tests of **who can read** the fact; that a published fact is incomplete, coarse or
  wrongly formed is a disagreement or an absence, written as a finding beside the word the readers give.
- **code**: `SURVIVES`, or `RETIRES(R<n>)` as the map's item names it, decided at the row, function by function.
- **`UNCLEAR`**, in any family, where the code and the reads do not settle the verdict; its reason says what would
  settle it. It is recorded for adjudication and never guessed (`CLAUDE.md`'s conventions: *"Never guess"*).

**The tag (rule 2).** For each row, check its `tag` (and, for a `mixed` row, its `charters`) at the code:
`CONFIRMED`, `WRONG:<layer>` or `ADD:<layer>` (below), each but the first with a finding of kind `TAG` saying which
layer or concern the code answers to (`L0`, `L1`, `L2`, `L3`, `voice-leading`, `measurement`, `write-back`,
`outside`, `test`). [the writer's reading] Decide it **at the row**, by what the row's own code does, and give rows of one function that do
the same kind of thing the same answer. A row whose code answers to L0 or L1, though tagged with the other of the
two, keeps its verdict, given under the tag the code shows. A row whose code answers to any other layer or concern
goes to that layer's portion (rule 2): its line still carries the tag check, the four answers, the reason and in
`compared` the charters you read to decide the tag, but its verdict is `-` and its disagreement `NONE`. A `mixed` row
whose code answers to the layers of its `charters` and also to a layer that list leaves out keeps its verdict,
compared with every charter including the one added: its tag check is `ADD:<layer>`, with a finding of kind `TAG`.
Where your work meets a unit outside the portion (its tag in one of the three tag tables) whose code answers to L0
or L1, write a finding of kind `OUTSIDE-UNIT` naming the unit and its tag; do not write verdicts for its rows.

**A disagreement.** Where the code and a statement it is compared with disagree, write a finding of kind
`DISAGREEMENT` and give it one of the five classes of the audit phase: `CODE-WRONG`, `SPEC-WRONG`, `BOTH-WRONG`,
`BOTH-RIGHT-DIFFERENTLY` (both right, in different ways), `MISSING` (something missing entirely). The class is your
proposal; the Cowork side adjudicates it. The row's `disagreement` column carries the same class; `NONE` where the
row agrees with every statement it was compared with.

[the writer's reading] **Before you write each line, read its reason against its word:** the reason must state the test of the word given,
not of another word. A line whose reason meets another word's test is corrected before it is appended.

### Act 3 — every statement located (specification to code)

For each statement S-1 to S-54 of the L0/L1 specification, in order, find where the code does what it states. Every
search is a Grep over the whole of `src/`, never over the portion's files alone (rule 3). Write each search you rely
on to `searches.csv` with its pattern, the statement it serves, the number of hits in all of `src/`, the number in
the portion's 14 files, and the number outside them; write the hits outside the 14 files to `remainder.csv`, one
line per file, with the file's first hit as its place, the file's number of hits, and its disposition (what the code
there does, and whether it bears on the statement), **read from the code around the hit, not from the file's path**.
A search's pattern is the code's own names for the fact the statement concerns (an identifier, a type, a function),
taken from the code you read, so that the pattern follows the statement and not a guess; where one search finds hits
in more than 40 files outside the portion, record it as it is, then give each further search for that statement a
pattern that names the fact more exactly, and say so in the reason. Take each hit count from the Grep tool's count
output, not by hand. A hit that answers to L0 or L1 in a unit outside the portion is also an `OUTSIDE-UNIT` finding
(act 2). Where a statement needs a search to be decided, run it; do not leave a statement `UNCLEAR` for want of a
search you could have run.

Then give the statement one outcome in `statements.csv`:
- `LOCATED` — the code does what the statement says, at the places given;
- `PARTIAL` — the code does part of it; a finding of kind `ABSENT` says what is missing;
- `ABSENT` — nothing in `src/` does it; a finding of kind `ABSENT`, class `MISSING` or another of the five;
- `NOT-CODE` — the statement states nothing code does (a definition, a verdict on separation, a scope); the reason
  says which;
- `UNCLEAR` — the reason says what would settle it.

### Act 4 — the five tables, and the check

Write the tables in the new folder `tools/audit/specaudit/rewrite1_portion1/`, UTF-8, comma-separated, quoted where a
cell holds a comma, one header line each, exactly:
- `verdicts.csv`: `address,unit,kind,family,verdict,tag_check,compared,assumes,publishes,consumers,edges,reason,disagreement,finding`.
  `address` is `<file>:<line>:<kind>:<n>` from the row list's columns; `unit` as act 2 defines it; `family` is
  `code`, `constant`, `derived` or `premise`; `compared` names the statements and charters compared, as
  `L0/L1 S-<n>`, `FRAMEWORK §5 <layer>`, `L2 <statement>`, `L3 <statement>`, `axis <statement>`, separated by
  `;`; `verdict` is `-` only on a row that goes to another layer's portion (act 2); `finding` is empty or
  one or more `F-<n>` separated by `;`.
- `statements.csv`: `statement,outcome,located,reason,finding`. `located` is `src/<file>:<line>` places separated by
  `;`, or `-`.
- `searches.csv`: `search,pattern,purpose,total,in_portion,outside`. `search` is `Q-<n>`.
- `remainder.csv`: `search,place,hits,disposition,finding`. `place` is `src/<file>:<line>`, one line per file and
  search; the `hits` of a search's lines sum to its `outside`.
- `findings.csv`: `finding,kind,five_way,where,text`. `kind` is `DISAGREEMENT`, `TAG`, `OUTSIDE-UNIT`, `ABSENT`,
  `REMAINDER` (a remainder hit left unexplained, rule 3) or `CHARTER`; `five_way` is one of the five classes for
  `DISAGREEMENT` and `ABSENT`, else `-`.

Run `python -I records/cowork/audit_rewrite1/rewrite1_check.py --repo . --commit HEAD --out tools/audit/specaudit/rewrite1_portion1`
and correct the tables until it exits 0. It checks their form only (every row once, every word of its family, every
statement once, every search reconciled, every finding written and named, the write-back charter's finding written
once), never your judgment. After any problems it prints `COUNT` lines: the counts the report gives. Its last line is
expected to read `rewrite1 check: rows 293 of 293, statements 54 of 54, … problems 0`.

### Act 5 — the freeze commit

Commit exactly these paths, nothing else: this instruction, `records/cowork/audit_rewrite1/rewrite1_check.py` and the
five tables. Subject: `audit: the blind pass over the first portion, rewritten by Opus, frozen before the self-check
(293 rows, 54 statements)`. Push to `origin`, and check that `git rev-parse HEAD` and `git rev-parse origin/master`
agree.

## After the freeze commit

### Act 6 — the self-check

Now, and not before, read `docs/rules/self_check.md` and carry out `CLAUDE.md`'s self-check on what this pass wrote,
with `DEFECT_TYPES.md` read whole as it asks. **Change no table.** Write what it finds in the report: for each point,
the row or statement it concerns and what you would now say of it. What the self-check would send to an open-items
row goes in the report instead; this run's authority does not reach that register.

### Act 7 and act 8 — the report, and its commit

Write `records/cc/reports/cc_report_audit_rewrite1_portion1_2026_12_16.md`: the start time and the Python version;
each first check's result; the check script's last line, verbatim; the counts of verdicts by family and word, of
`tag_check` values, of statement outcomes and of findings by kind (the check script's `COUNT` lines, verbatim); the
freeze commit's hash; any file opened outside §2's reads; the self-check of act 6; and what did not happen. Commit the
report alone (subject `report: the audit's blind pass over the first portion, rewritten by Opus, 2026-12-16`), push,
and check the refs again. If a STOP ended the run, the report says where, and it is the only commit.

### What this pass does not do

It counts no branch's fires, runs no build, test or measurement, changes no code, specification, tool or record, writes
no open-items row, ratifies nothing, and reads no file outside §2 before its freeze commit.
