# CC instruction — the audit's blind pass over its second portion, run 2 of 9: a verdict for every row of batch 2 (the joint estimator's primitives, 376 rows), then the freeze commit

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** The audit's rows are written by Opus from here on
> (the user's ruling of 2026-12-16, 09:05: when a portion's sampled error rate exceeds the threshold's bound, Opus
> rewrites its rows and then writes the rest; that has happened). Effort high because every verdict is a judgment read at the code
> against a long specification. **Use no subagent:** every verdict and finding is written by this session.
>
> **This is a blind pass.** You are given the inventory, the rubric and the standard the code is compared with, and
> nothing else. You read only the files this instruction names before its freeze heading, and the source files under
> `src/` (§2). You follow no pointer that one of those files gives to another file, and you search nowhere but `src/`
> and the specification files of §2. You list no folder outside `src/`.
> If you find that you have opened a file outside what §2 allows, say so in the report with its path and the time,
> and go on.
>
> **Checked before release by the writer:** this file was checked by the withholding script against every
> withholding requirement of this pass, each hit settled; the check script was run on made-up tables, one valid set
> and one with planted errors, and found every planted error. **Checked by a fresh reader:** see the line below,
> which the Cowork side fills in. Run this instruction only if that line records the check.
>
> **Fresh reader's check:** RECORDED, 2026-12-17. A fresh reader checked this file against run 1's, the row list, the
> check script, the rulings and the code; its findings were corrected (who counts as a reader, given here instead of
> a trace into `tools/`; the legacy arm and the batch tool's options as the settling step defines them; the finding
> kind of a contradicted comment; act 7's blob checks recorded in the report). Nothing changed after the check but
> these corrections.

## 0. What this pass does, in plain words

The audit compares the code of the analysis with the derived specifications. Its method is the protocol
`cowork_audit_protocol.md`, P1 to P10 (its lines 1 to 176). Its first portion, the code that answers to L0 and L1,
is done. This is the blind pass (P8, its item 1) over its **second portion: the 2,643 rows of the code that answers
to L2**, listed in `tools/audit/specaudit/portion2_rows.csv`. The portion is too large for one session, so its blind
pass is written in nine runs: runs 1 to 8 each give a verdict to every row of one batch (the row list's `batch`
column, whole files together, by folder), and run 9 locates every statement of the L2 specification in the code.
Run 1 (batch 1, the shared types) is done. **This is run 2: batch 2, the joint estimator's primitives, 376 rows** in
ten files under `src/composing/analysis/joint/`: `jointembeddedartifacts`, `jointprimitives`, `jointtables`,
`jointweights` and `labelclass`, each `.cpp` and `.h`.

It does two things, and then lands the Cowork side's waiting records unread (act 7):
1. **Code to specification (P1, P2).** Every one of the batch's 376 rows gets one verdict from a closed set, with the
   rubric's four answers and a stated reason. "No issue" is a verdict with its reason, never a blank.
2. **The freeze commit.** The two tables are checked by script and committed before anything else is read. Only
   then does the session run its self-check (act 5).

Locating the specification's statements in the code (P3) is run 9's work, not this run's. Your verdicts will be
measured afterwards on a random sample, checked in depth against the definitions of §3. Counting how often each
branch fires on a corpus (P4) is a separate batch.

**This instruction's path** is `records/cc/instructions/cc_instruction_audit_portion2_batch2_2026_12_17.md`.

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

   Rule 1 binds the writer of this instruction, not you. Rule 3 binds run 9's searches; in this run, a claim about
   who reads a field is read at the code by Grep over the whole of `src/`, never over the batch's files alone.
2. **Nothing in the repository is changed** but the two tables of act 3, written new, the commits of acts 4 and 6,
   and act 7's landing. No source file, test, golden, tool, specification or record is edited. `STATUS.md` is not updated. No
   open-items row and no decisions-register entry is written: this pass's findings are written in its own tables
   only, and the open-items index is not read. Paths that are modified or untracked when you start and are not yours
   are left alone and not opened.
3. **The working-tree read rule.** Read files with the Read and Grep tools, not with shell text utilities; the shell
   is for `git` and for running `python` on the check script (`CLAUDE.md`, its conventions, and
   `docs/rules/bash_rules.md`). Grep runs with its path set to `src/` (or a file under it) or to one of the
   specification files §2 names. For a count the report needs, the check script prints it (act 3); `python -c` on the
   two tables you wrote is also allowed.
4. **A surprise is a STOP** (the audit phase's rule; #13): where §2's checks do not give what they say, stop, write
   what you found in the report (act 6), make no commit but the report's, and end.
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
- `cowork_derived_specification_l2_2026_10_10.md`, the standard of L2, whole (2,778 lines; the statements L2-S1 to
  L2-S49 begin with a bold `**L2-S<n>.` at the start of a line);
- `cowork_derived_specification_l0_l1_2026_09_03.md`, `cowork_derived_specification_l3_2026_11_08.md` and
  `cowork_derived_specification_voice_leading_axis_2026_12_02.md` only at the statements a row is compared with (an
  L0 or L1 fact the row consumes; a row of a mixed unit with an L3 or voice-leading charter), found by Grep on those
  three files for the facts the row computes or reads; never whole;
- `docs/implementation_roadmap.md` lines 180 to 187 (the retirement map R1 to R10), for the code verdict;
- `tools/audit/specaudit/portion2_rows.csv` (the portion's rows; this run writes only those of batch 2), and, for
  rule 2's check of tags only, `tools/audit/specaudit/tag_table.csv`, `tools/audit/specaudit/unit_tag_table.csv` and
  `tools/audit/specaudit/outside_unit_tag_table.csv`;
- the code: the batch's ten files — `src/composing/analysis/joint/jointembeddedartifacts.cpp`,
  `src/composing/analysis/joint/jointembeddedartifacts.h`, `src/composing/analysis/joint/jointprimitives.cpp`,
  `src/composing/analysis/joint/jointprimitives.h`, `src/composing/analysis/joint/jointtables.cpp`,
  `src/composing/analysis/joint/jointtables.h`, `src/composing/analysis/joint/jointweights.cpp`,
  `src/composing/analysis/joint/jointweights.h`, `src/composing/analysis/joint/labelclass.cpp` and
  `src/composing/analysis/joint/labelclass.h` — and any other file under `src/` that a row's question takes you to (a reader,
  a writer, a caller, a type). **A comment in the code is part of the code's own claim:** it is audited like the code
  (a premise it states is FACT only if the code bears it out), and a file, record or identifier it names is not
  opened.

**No other file under `tools/` or `records/` is read before the freeze commit,** and no folder there is listed. That
includes every table and record of the audit's first portion and of this portion's other runs.

**First checks, in order; any that fails is a STOP (§1 item 4):**
0. `date -Iseconds; echo "exit:$?"` and `python --version; echo "exit:$?"`: the start time and the Python version for
   the report (not a STOP).
1. **This file's banner** records a fresh reader's check. Otherwise STOP before any other act.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `cbc28200f4d4d36784eca542418dff3874e5b73f`, and `git log -1 --format=%s` reads
   `report: the audit's blind pass over the second portion, run 1 of 9, 2026-12-17`. Write the commit in the report:
   it is **the start commit**.
3. `git hash-object -w` on this instruction: write its result in the report (the Cowork side compares it with the
   blob it landed; this file cannot carry its own hash).
4. Each command in its own call, `git rev-parse HEAD:<path>` and `git hash-object <path>` both give:
   - `tools/audit/specaudit/portion2_rows.csv`: `1a8b205142ffeb1a10b481cba766a1dc2582f888`;
   - `records/cowork/audit_portion2/p2_batch_check.py`: `4107e606d520f38d239362cfe75707de4a80981f`.
5. `git ls-files -m -- src/` lists nothing, and `git ls-files -o --exclude-standard -- src/` lists nothing (an
   untracked file there would change what the code is).
6. The folder `tools/audit/specaudit/portion2/batch2/` does not exist yet.
7. Make an empty folder outside the repository with `mkdir` (allowed for this check), then run
   `python -I records/cowork/audit_portion2/p2_batch_check.py --repo . --commit HEAD --batch 2 --out <that folder>`;
   it exits 2 (it finds no tables), which shows it runs.

## 3. The acts, in order

### Act 1 — read the reads of §2

Read the protocol's lines 1 to 176 whole, then `FRAMEWORK.md` lines 353 to 857, then the L2 specification whole.
Write nothing yet.

### Act 2 — the verdict for every row of batch 2 (code to specification)

Work through the batch **in this order of units**, drawn at random so that the order carries no one's choice (the
sorted units of batch 2 shuffled by `random.Random(1702).shuffle`); within a unit, take its rows in the row list's
order. A unit is the row list's `unit` column, or its `file` where `unit` is empty. For each unit, read its code whole
first, then write one verdict line per row.

| # | Rows | Unit |
|---|---|---|
| 1 | 14 | `src/composing/analysis/joint/jointweights.cpp` |
| 2 | 15 | `src/composing/analysis/joint/labelclass.cpp` |
| 3 | 2 | `T:src/composing/analysis/joint/jointprimitives.h:ChordFactor` |
| 4 | 7 | `F:src/composing/analysis/joint/jointprimitives.cpp:147:familyKeyOf` |
| 5 | 5 | `T:src/composing/analysis/joint/jointprimitives.h:Framework` |
| 6 | 3 | `T:src/composing/analysis/joint/jointprimitives.h:Node` |
| 7 | 1 | `F:src/composing/analysis/joint/jointprimitives.cpp:528:t1CtxChain` |
| 8 | 1 | `F:src/composing/analysis/joint/jointprimitives.h:177:ofClass` |
| 9 | 8 | `F:src/composing/analysis/joint/jointprimitives.cpp:47:degreeNum` |
| 10 | 6 | `F:src/composing/analysis/joint/jointprimitives.cpp:422:keyCollectionMask` |
| 11 | 7 | `src/composing/analysis/joint/jointembeddedartifacts.h` |
| 12 | 3 | `F:src/composing/analysis/joint/jointprimitives.cpp:93:splitDegree` |
| 13 | 2 | `F:src/composing/analysis/joint/jointprimitives.h:176:keyStr` |
| 14 | 11 | `src/composing/analysis/joint/labelclass.h` |
| 15 | 2 | `F:src/composing/analysis/joint/jointprimitives.cpp:170:pcKeyName` |
| 16 | 46 | `S:src/composing/analysis/joint/jointprimitives.cpp` |
| 17 | 2 | `F:src/composing/analysis/joint/jointprimitives.cpp:479:emitDisplay` |
| 18 | 7 | `F:src/composing/analysis/joint/jointprimitives.cpp:87:majRelColl` |
| 19 | 1 | `F:src/composing/analysis/joint/jointprimitives.h:178:ofStr` |
| 20 | 6 | `F:src/composing/analysis/joint/jointprimitives.cpp:514:keyChangeKind` |
| 21 | 3 | `F:src/composing/analysis/joint/jointprimitives.cpp:484:emitContextChain` |
| 22 | 4 | `F:src/composing/analysis/joint/jointprimitives.cpp:580:appliedRelParent` |
| 23 | 2 | `F:src/composing/analysis/joint/jointprimitives.cpp:90:pythonMod` |
| 24 | 11 | `F:src/composing/analysis/joint/jointprimitives.cpp:164:pcToFifths` |
| 25 | 1 | `F:src/composing/analysis/joint/jointprimitives.cpp:77:maskOf` |
| 26 | 10 | `F:src/composing/analysis/joint/jointprimitives.cpp:110:chordRoot` |
| 27 | 22 | `src/composing/analysis/joint/jointtables.cpp` |
| 28 | 10 | `src/composing/analysis/joint/jointtables.h` |
| 29 | 4 | `F:src/composing/analysis/joint/jointprimitives.cpp:565:t3EntryParent` |
| 30 | 5 | `F:src/composing/analysis/joint/jointprimitives.cpp:500:foldFifthsDiff` |
| 31 | 9 | `F:src/composing/analysis/joint/jointprimitives.cpp:88:minRelColl` |
| 32 | 11 | `F:src/composing/analysis/joint/jointprimitives.cpp:177:frameworkAndRoot` |
| 33 | 4 | `F:src/composing/analysis/joint/jointprimitives.cpp:279:noteCategory` |
| 34 | 6 | `src/composing/analysis/joint/jointweights.h` |
| 35 | 1 | `F:src/composing/analysis/joint/jointprimitives.cpp:72:isDimQuality` |
| 36 | 3 | `src/composing/analysis/joint/jointembeddedartifacts.cpp` |
| 37 | 11 | `F:src/composing/analysis/joint/jointprimitives.cpp:238:memberPcs` |
| 38 | 1 | `F:src/composing/analysis/joint/jointprimitives.cpp:536:t4CtxChain` |
| 39 | 3 | `F:src/composing/analysis/joint/jointprimitives.cpp:494:collectionFifths` |
| 40 | 25 | `S:src/composing/analysis/joint/jointprimitives.h` |
| 41 | 4 | `F:src/composing/analysis/joint/jointprimitives.h:66:neumaierSum` |
| 42 | 2 | `F:src/composing/analysis/joint/jointprimitives.cpp:128:splitByPipe` |
| 43 | 6 | `F:src/composing/analysis/joint/jointprimitives.cpp:543:t1OutcomeParent` |
| 44 | 5 | `F:src/composing/analysis/joint/jointprimitives.cpp:598:relationCell` |
| 45 | 1 | `F:src/composing/analysis/joint/jointprimitives.cpp:159:startsWith` |
| 46 | 3 | `F:src/composing/analysis/joint/jointprimitives.cpp:263:chordFactorPcs` |
| 47 | 14 | `F:src/composing/analysis/joint/jointprimitives.cpp:441:spellingBin` |
| 48 | 6 | `F:src/composing/analysis/joint/jointprimitives.cpp:506:cofDistance` |
| 49 | 5 | `F:src/composing/analysis/joint/jointprimitives.cpp:461:spellingParent` |
| 50 | 35 | `F:src/composing/analysis/joint/jointprimitives.cpp:61:qualTemplates` |

The 50 units' rows sum to 376: 158 literals, 86 branches, 60 functions, 36 declarations, 23 fields and 13 cross-layer
includes, every row tagged `L2`. Append each unit's lines to `verdicts.csv` (act 3's form) as soon as they are done, so that nothing is lost if the
session's context is compacted; after a compaction, re-read this instruction's §1 to §3 and go on from the first row
that has no line.

**What each row is compared with.** A row tagged `L2` is compared with L2's charter in `FRAMEWORK.md` §5 and with the
statements of the L2 specification that bear on it; where it carries or consumes a fact L0 or L1 publishes, also with
the statements of the L0/L1 specification on that fact. A row tagged `mixed` is compared with every charter in its
`charters` column (each such row is compared with all of them): L2 as above; L3 with L3's charter and the L3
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
one unit that do the same kind of thing the same answer. A row whose code answers to L2, though tagged with another
layer, keeps its verdict: its tag check is `WRONG:L2`. A row whose code answers to any layer or concern other than L2
goes to that layer's portion (rule 2): its line still carries the tag check, the four answers, the reason and in
`compared` the charters you read to decide the tag, but its verdict is `-` and its disagreement `NONE`. A `mixed` row
whose code answers to the layers of its `charters` and also to a layer that list leaves out keeps its verdict,
compared with every charter including the one added: its tag check is `ADD:<layer>`, with a finding of kind `TAG`.
Where your work meets a unit that is not a row of this portion (its tag in one of the three tag tables) whose code
answers to L2, write a finding of kind `OUTSIDE-UNIT` naming the unit and its tag; do not write verdicts for its rows.
Rows of this portion in other batches are written by their own runs: write no verdict for them.

**A disagreement.** Where the code and a statement it is compared with disagree, write a finding of kind
`DISAGREEMENT` and give it one of the five classes of the audit phase: `CODE-WRONG`, `SPEC-WRONG`, `BOTH-WRONG`,
`BOTH-RIGHT-DIFFERENTLY` (both right, in different ways), `MISSING` (something missing entirely). The class is your
proposal; the Cowork side adjudicates it. The row's `disagreement` column carries the same class; `NONE` where the
row agrees with every statement it was compared with. Something a statement requires and the code lacks entirely,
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
  a branch, the word its readers earn), begin its reason `legacy arm only:`, and name the branch that reaches it.
- **The batch tool's other diagnostic options**, and tests, are treated as tests: they confer no production reach. A
  constant read only by them is `DEAD`, its reason beginning `tests and diagnostics only:`.

[the writer's reading] **Names and spelling.** Every identifier you write in a cell (a type, a field, a function) is
read at the code first, as the code spells it. Write American English (`normalized`, `neighbor`), as the conventions
of `CLAUDE.md` require. A comment that the code contradicts is a finding wherever you meet it under `src/`: kind
`DISAGREEMENT`, class `CODE-WRONG`, its `where` the comment's place.

[the writer's reading] **Before you write each line, read its reason against its word:** the reason must state the
test of the word given, not of another word. A line whose reason meets another word's test is corrected before it is
appended.

### Act 3 — the two tables, and the check

Write the tables in the new folder `tools/audit/specaudit/portion2/batch2/`, UTF-8, comma-separated, quoted where a
cell holds a comma, one header line each, exactly, and nothing else in that folder:
- `verdicts.csv`: `address,unit,kind,family,verdict,tag_check,compared,assumes,publishes,consumers,edges,reason,disagreement,finding`.
  `address` is `<file>:<line>:<kind>:<n>` from the row list's columns; `unit` as act 2 defines it; `family` is
  `code`, `constant`, `derived` or `premise`; `compared` names the statements and charters compared, as
  `L2 L2-S<n>`, `L0/L1 S-<n>`, `L3 <statement>`, `axis <statement>`, `FRAMEWORK §5 <layer>`, separated by `;`;
  `verdict` is `-` only on a row that goes to another layer's portion (act 2); `finding` is empty or one or more
  finding ids separated by `;`.
- `findings.csv`: `finding,kind,five_way,where,text`. `finding` is `F-2-<n>` (the run's number, then the finding's);
  `kind` is `DISAGREEMENT`, `TAG`, `OUTSIDE-UNIT` or `ABSENT`; `five_way` is one of the five classes for
  `DISAGREEMENT` and `ABSENT`, else `-`; `where` is `src/<file>:<line>` places separated by `;`.

Run `python -I records/cowork/audit_portion2/p2_batch_check.py --repo . --commit HEAD --batch 2 --out tools/audit/specaudit/portion2/batch2`
and correct the tables until it exits 0. It checks their form only (every row of the batch once, every word of its
family, every finding written and named, every finding id carrying the run's number), never your judgment. After any
problems it prints `COUNT` lines: the counts the report gives. Its last line is expected to read
`p2 batch 2 check: rows 376 of 376, statements 0 of 0, … problems 0`.

### Act 4 — the freeze commit

Commit exactly the two tables, nothing else. Subject: `audit: the blind pass over the second portion, run 2 of 9,
batch 2 (the joint estimator's primitives, 376 rows), frozen before the self-check`. Push to `origin`, and check that
`git rev-parse HEAD` and `git rev-parse origin/master` agree.

## After the freeze commit

### Act 5 — the self-check

Now, and not before, read `docs/rules/self_check.md` and carry out `CLAUDE.md`'s self-check on what this run wrote,
with `DEFECT_TYPES.md` read whole as it asks. **Change no table.** Write what it finds in the report: for each point,
the row it concerns and what you would now say of it. What the self-check would send to an open-items row goes in the
report instead; this run's authority does not reach that register.

### Act 6 — the report, and its commit

Before writing the report, check act 7's blobs (`git hash-object <path>` on each path of its table, each in its own
call) and give each result in the report. Write `records/cc/reports/cc_report_audit_portion2_batch2_2026_12_17.md`: the start time and the Python version;
each first check's result; the check script's last line, verbatim; the counts of verdicts by family and word, of
`tag_check` values and of findings by kind (the check script's `COUNT` lines, verbatim); the freeze commit's hash;
any file opened outside §2's reads; the self-check of act 5; and what did not happen. Commit the report alone
(subject `report: the audit's blind pass over the second portion, run 2 of 9, 2026-12-17`), push, and check the refs
again. If a STOP ended the run, the report says where, and it is the only commit.

### Act 7 — land the waiting records, unread, after the report

The Cowork side left these on disk. **Do not open them**: some name what this pass withholds. Their blobs were
checked in act 6 and are in the report; stage exactly the paths whose blob matched, each by its own path, and nothing else,
commit with the subject `record: the second portion's run-1 withholding record and amended requirements, the rulings
log of 2026-12-17 07:45, the progress file, and run 2's dispatch`, push, and check the refs. A file whose blob
differed stays unstaged. Your closing message gives this commit's hash.

| Path | Blob on disk | Status |
|---|---|---|
| `records/cowork/rulings/cowork_rulings_log.md` | `fc4e7ed977382effe8290d16b8172b5f3c819058` | modified |
| `records/cowork/progress.md` | `0b6ad288a5805701037022a8749fe0cffe0a6074` | modified |
| `records/cowork/audit_withholding/withholding_requirements.tsv` | `249490598151eba05e3c3f0c8be671b8c2af682b` | modified |
| `records/cowork/audit_portion2/withholding_settlement_batch1_2026_12_17.md` | `3a9f19baba438b904d8726453902cf52dfd6c1b9` | untracked |
| this instruction (`records/cc/instructions/cc_instruction_audit_portion2_batch2_2026_12_17.md`) | first check 3's blob | untracked |

Never stage `tools/audit/claude_md_finer_archive.json` or any other path that is modified or untracked when you
start. This commit is the run's last. Make it only if no STOP ended the run.


### What this run does not do

It locates no statement (run 9 does), counts no branch's fires, runs no build, test or measurement, changes no code,
specification or tool, edits no record (act 7 lands records the Cowork side wrote), writes no open-items row, ratifies nothing, and reads no file outside §2 before its
freeze commit.
