# CC instruction: the audit's blind pass over its portions 4 to 7, all at once (thirty parallel batches in three waves, then one freeze commit)

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** The audit's rows are written by Opus (the user's ruling
> of 2026-12-16, 09:05). Effort high, because every verdict is a judgment read at the code against a long standard.
> **Parallel by design** (the user's rule of 2026-12-18, 22:28, and the user's approval of 2026-12-19, 22:49, to put
> more work in each dispatch): this session writes no verdict itself. It lands the row list, then starts **thirty
> subagents in three waves of ten**, each wave in one message, each subagent on Opus (`model: opus`). Twenty-eight
> batches give a verdict to every row of their batch; two locate the statements of a specification in the code. The
> batches share no table and no file they write, so none waits for another; the waves only bound how many run at once.
> Within a batch one subagent writes every line, because a batch's verdicts must be judged by one reader in one order
> (§3, act 2). After the freeze, thirty fresh subagents run the self-checks, again in three waves of ten.
>
> **This is a blind pass.** The session and every subagent are given the inventory, the rubric and the standards the
> code is compared with, and nothing else. They read only the files this instruction names before its freeze heading,
> the source files under `src/`, and the measurement tools' source under `tools/` outside `tools/audit/` (§2). They
> follow no pointer that one of those files gives to another file, search nowhere but where §2 allows, and list no
> folder outside those. If a file outside what §2 allows is opened, the report says so with its path and the time,
> and the work goes on. If the harness loads a memory index or any other text into the session at its start, do not
> act on it and follow no pointer it gives; say in the report what it named, and give it to no subagent.
> **Read this file in two parts:** lines 1 to 771 first (the Read tool's offset and limit), and the rest, from
> the heading "After the freeze commit", only after act 4's commit.
>
> **Checked before release by the writer:** this file was checked by the withholding script against every
> withholding requirement of this pass, each hit settled; the check script was run on made-up tables for every batch,
> one valid set and one with planted errors, and found every planted error; the row-list script was run on a clone of
> the repository and gave the expected output and blob. **Checked by a fresh reader:** see the line below, which the
> Cowork side fills in. Run this instruction only if that line records the check.
>
> **Fresh reader's check:** RECORDED, 2026-12-20. A first fresh reader checked this file against the third portion's
> dispatch, the row list, both scripts, the specifications and the clone, and found six points of the first kind,
> all corrected: the row script now reads the earlier verdict tables' paths with forward slashes on Windows; Grep
> under `tools/` now excludes `tools/audit/` with the glob `!tools/audit/**`; the axis specification and the
> measurement design are read only by line, from an index of their statements; batch 7.S finds the portion's files by
> Grep on the row list; the measurement tools' tag check and their readers are stated; the part `moved` is excepted
> from the rule on rows tagged with another layer. Twelve wording points were taken. A second reader checked the
> corrections only; its six further points (a Glob rule a subagent could follow, the default-value rule scoped to
> portions 4 to 6, the session's two-part reading moved into this banner, the line numbers recounted after this
> banner was filled, the amended MP-3 (c) lines, and the `where` of a statement-level absence) were corrected, with
> four wording points. Nothing changed after the checks but those corrections.

## 0. What this pass does, in plain words

The audit compares the code of the analysis with the derived specifications. Its method is the protocol
`cowork_audit_protocol.md`, P1 to P10 (its lines 1 to 176). Its first three portions, the code that answers to L0 to
L3, are done. This is the blind pass (P8, its item 1) over the **last four portions at once: 7,070 rows**, which act 1
lists in `tools/audit/specaudit/bundle47_rows.csv` (its `portion` column):

| Portion | Its layer or concern | Rows | Batches | Standard the rows are compared with |
|---|---|---|---|---|
| 4 | `voice-leading` (the second axis) | 446 | 4.1, 4.2, and 4.S for the statements | `FRAMEWORK.md` §5, the second axis; the axis specification |
| 5 | `write-back` (code that writes the reading into the score) | 700 | 5.1 to 5.3 | the charters of the layers whose published facts it reads |
| 6 | `outside` (code outside every layer's charter) | 1,134 | 6.1 to 6.5 | `FRAMEWORK.md` §1.1, §3.3 and §5's "NOT A LAYER" |
| 7 | `measurement` (the measurement tools) | 4,790 | 7.1 to 7.18, and 7.S for the statements | the measurement design, chapters 1 to 6 |

The rows come in parts (the row list's `part` column):
- `A` and `gap`: rows of the analysis module tagged with the portion's layer;
- `outside`: units outside the module (in the notation bridges and elsewhere under `src/`) whose earliest charter is
  the portion's, each as one `unit` row with its branch and literal rows;
- `moved`: rows first listed with L2 or L3 whose code an earlier pass found to answer to this portion's layer; their
  `tag` column still reads the tag they had there (`L2` or `L3`);
- `B`: the rows of the 46 measurement tools under `tools/` that the user's ruling of 2026-12-16, 09:05 (question 2)
  admits, all tagged `measurement`;
- `B-file`: one row of kind `file` for each of those tools that is a data file with no code row, so that it too gets
  a disposition.

It does three things, and then lands the Cowork side's waiting records unread (act 7):
1. **Code to specification (P1, P2).** Every one of the 7,070 rows gets one verdict from a closed set, with the
   rubric's four answers and a stated reason. "No issue" is a verdict with its reason, never a blank.
2. **Specification to code (P3).** Every statement of the voice-leading axis specification (batch 4.S, 27 statements)
   and of the measurement design's chapters 1 to 6 (batch 7.S, 74 statements) gets an outcome, with its searches over
   the whole tree it concerns and their remainder.
3. **The freeze commit.** The tables of all thirty batches are checked by script and committed before anything else
   is read. Only then do the self-checks run (act 5).

Your verdicts will be measured afterwards on a random sample, checked in depth against the definitions of §4.
Counting how often each branch fires on a corpus (P4) is a separate run.

**This instruction's path** is `records/cc/instructions/cc_instruction_audit_bundle47_blind_2026_12_20.md`.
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
   Rule 1 binds the writer of this instruction, not you. Rule 3 binds the searches of batches 4.S and 7.S; in the row
   batches, a claim about who reads a field or calls a function is read at the code by Grep over the whole tree it
   concerns (§2: `src/`, and for code under `tools/` also `tools/` outside `tools/audit/`, by Grep with the glob
   `!tools/audit/**`), never over the batch's files alone.
2. **Nothing in the repository is changed** but act 1's four files, the tables of act 2, written new, the commits of
   acts 1, 4 and 6, and act 7's landing. No source file, test, golden, tool, specification or record is edited.
   `STATUS.md` is not updated. No open-items row and no decisions-register entry is written: this pass's findings are
   written in its own tables only, and the open-items index is not read. Paths that are modified or untracked when you
   start and are not yours are left alone and not opened.
3. **The working-tree read rule.** Read files with the Read and Grep tools, not with shell text utilities; the shell
   is for `git`, for running `python` on the two scripts of act 1 (and `python --version`), and for the session's
   `date`, `mkdir` and the saving of act 1's output, as this instruction names them (`CLAUDE.md`, its conventions,
   and `docs/rules/bash_rules.md`, govern the rest). Grep runs with its path set to `src/` (or a file under it), to
   one of the specification files §2 names but the axis specification and the measurement design (which are read
   only with the Read tool at §2's lines, from the index §2 gives), to the row list
   `tools/audit/specaudit/bundle47_rows.csv`, or to `tools/` with the glob `!tools/audit/**` (so that nothing under
   `tools/audit/` is searched; the path is given from the repository's root) or a file under `tools/` outside
   `tools/audit/`. `FRAMEWORK.md` and the protocol are read by Read at §2's lines, not by Grep. Glob runs only under
   `src/`, or under `tools/` with a pattern that cannot reach `tools/audit/` (such as `tools/*.py` or a path in
   another subfolder). For a count the report
   needs, the check script prints it; `python -c` on the tables a subagent wrote is also allowed, read-only.
4. **A surprise is a STOP** (the audit phase's rule; #13): where §2's checks do not give what they say, stop, write
   what you found in the report (act 6), make no commit but the report's, and end. A subagent that meets a STOP
   returns it to the session, which stops the run.
5. **No verdict is changed after the freeze commit**, whatever the self-checks find; what they find goes in the
   report.
6. **Every number in the report is read at its object** by the tool named beside it (a check script's count line,
   `git rev-parse`, `git hash-object`).
7. **Subagents.** Start each with the Agent tool, `model: opus`, ten in one message so that they run at once (§3).
   Give each only its brief (§3, act 2): it reads this instruction itself. A subagent writes only in its own folder,
   opens no other batch's folder, and returns only its check script's last line and its notes for the report (any file
   opened outside §2, any STOP). Do not start a subagent for work this instruction gives the session.


## 2. What is read, and the first checks

**Reads before the freeze commit, and only these** (the session and every subagent):
- `CLAUDE.md` and `STATUS.md` (the boot reads). `STATUS.md` names records and open-items rows; open none of them.
  **`CLAUDE.md`'s table "Read when the task touches it" is not followed before the freeze commit:** this list
  replaces it for this pass. In particular the architecture document, the scoring model documents, and the open-items
  and decisions indexes are not read.
- this instruction;
- `cowork_audit_protocol.md` lines 1 to 176 (P1 to P10), not beyond line 176; open no file it names;
- `docs/rules/bash_rules.md`;
- `FRAMEWORK.md` lines 128 to 134 (§1.1), 258 to 265 (§3.3) and 353 to 857 (§5: the layers' charters, the second
  axis, what is not a layer, the boundary contracts); the passages that cite ruling records are provenance, and none
  of those records is opened;
- for portion 4 (batches 4.1, 4.2, 4.S), and for any row of another portion that consumes or measures a fact of the
  axis: `cowork_derived_specification_voice_leading_axis_2026_12_02.md`, lines 82 to 371, 477 to 736, 792 to 1032
  and 1124 to 1429 (its terms and its statements Shape 1 to 8, MP-1 to MP-6, SP-1 to SP-6, PW-1 to PW-4, VC-1 to
  VC-3, each a heading `### ... statement <id> —`), and no other line of it. Its statements begin at these lines:
  Shape-1 123, Shape-2 144, Shape-3 186, Shape-4 219, Shape-5 249, Shape-6 286, Shape-7 320, Shape-8 346, MP-1 496, MP-2 520, MP-3 561, MP-4 618, MP-5 653, MP-6 677, SP-1 813, SP-2 853, SP-3 897, SP-4 920, SP-5 962, SP-6 987, PW-1 1142, PW-2 1170, PW-3 1212, PW-4 1271, VC-1 1324, VC-2 1349, VC-3 1399. MP-3 (c) has an amended wording, ruled and not yet entered in this file: the measurement design's lines
  6426 to 6432 give it, and batch 4.S and any row compared with MP-3 (c) read those seven lines too;
- for portion 7 (batches 7.1 to 7.18, 7.S): `cowork_derived_specification_measurement_design_2026_12_09.md`, lines
  115 to 225, 237 to 528, 654 to 1043, 1154 to 1510, 1646 to 2014, 2239 to 2528, 2661 to 3046, 3253 to 3641, 3914 to
  4664, 4842 to 5140, 5301 to 5646 and 5991 to 6603 (its terms and the statements M-S1 to M-S74 of chapters 1 to 6,
  each beginning with a bold `**M-S<n>.` at the start of a line), and no other line of it: its sections of open
  questions, of comparison with today's measurement design and of questions set aside are not read. The statements
  begin at these lines (statement number, line): 1 239, 2 267, 3 280, 4 327, 5 357, 6 385, 7 400, 8 444, 9 460, 10 498, 11 656, 12 685, 13 702, 14 733, 15 755, 16 793, 17 830, 18 859, 19 894, 20 944, 21 1008, 22 1024, 23 1156, 24 1203, 25 1258, 26 1290, 27 1334, 28 1369, 29 1447, 30 1486, 31 1648, 32 1666, 33 1740, 34 1775, 35 1801, 36 1829, 37 1853, 38 1868, 39 1904, 40 2241, 41 2320, 42 2379, 43 2451, 44 2663, 45 2797, 46 2983, 47 3255, 48 3403, 49 3464, 50 3547, 51 3605, 52 3916, 53 4109, 54 4176, 55 4268, 56 4328, 57 4405, 58 4448, 59 4545, 60 4844, 61 4907, 62 4958, 63 4991, 64 5026, 65 5303, 66 5427, 67 5472, 68 5555, 69 5608, 70 5993, 71 6110, 72 6186, 73 6271, 74 6328. Two have amended wordings that replace a part of them:
  M-S3 (e) at line 1955 and M-S28 (f) at line 1978. A row batch reads the terms (lines 115 to 225) and only the
  statements that bear on its rows; batch 7.S reads every statement;
- in both specifications, as in `FRAMEWORK.md`, an identifier or record a passage cites as its ground (a ruling, a
  register row, an open question) is provenance: none of them is opened or looked up;
- `cowork_derived_specification_l0_l1_2026_09_03.md`, `cowork_derived_specification_l2_2026_10_10.md` and
  `cowork_derived_specification_l3_2026_11_08.md` only at the statements a row is compared with (an L0 to L3 fact
  the row consumes, writes back or measures), found by Grep on those files for the facts the row reads; never whole;
- `docs/implementation_roadmap.md` lines 180 to 187 (the retirement map R1 to R10), for the code verdict;
- `tools/audit/specaudit/bundle47_rows.csv` (each batch writes only its own rows), and, for rule 2's check of tags
  only, `tools/audit/specaudit/tag_table.csv`, `tools/audit/specaudit/unit_tag_table.csv` and
  `tools/audit/specaudit/outside_unit_tag_table.csv`;
- the code: the batch's files (§4) and any other file under `src/`, or under `tools/` outside `tools/audit/`, that a
  row's question takes you to (a reader, a writer, a caller, an import, a type). **A comment in the code is part of
  the code's own claim:** it is audited like the code (a premise it states is FACT only if the code bears it out),
  and a file, record or identifier it names is not opened unless it is code this item allows.

**No other file under `records/`, and no file under `tools/audit/` but the four tables above, is read before the
freeze commit,** and no folder there is listed. That includes every table and record of the audit's earlier
portions. Act 1's script and check script are run, not read.

**First checks, by the session alone and only at its start (a subagent runs none of them), in order; any that fails is
a STOP (§1 item 4):**
0. `date -Iseconds; echo "exit:$?"` and `python --version; echo "exit:$?"`: the start time and the Python version for
   the report (not a STOP).
1. **This file's banner** records a fresh reader's check. Otherwise STOP before any other act.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `c4a3ad6ec30143fe00506cca3ddc2348ed70b25c`, and
   `git log -1 --format=%s` reads `report: P4 fire counts over the audit's third portion, 2026-12-19`. Write the
   commit in the report: it is **the start commit**.
3. `git hash-object -w` on this instruction: write its result in the report (the Cowork side compares it with the
   blob it landed; this file cannot carry its own hash).
4. Each command in its own call, `git hash-object <path>` gives, for act 1's files on disk (untracked):
   - `records/cowork/audit_bundle47/scripts/bundle47_rows.py`: `bdc79dbbe00da3e29e0d290adc524e8a92e86f81`;
   - `records/cowork/audit_bundle47/bundle47_check.py`: `6f8922e006e93c1a5ce1bf2a60813961a1393b13`;
   - `records/cowork/audit_bundle47/expected_bundle47_rows_stdout_2026_12_20.txt`: `55c61e46eecbaa750dfc82387ceae7cbb24427a4`.
5. `git ls-files -m -- src/ tools/` lists nothing, or exactly one path, a `.json` file under `tools/audit/` that
   earlier runs left modified (not opened, not staged; act 7 names it), and
   `git ls-files -o --exclude-standard -- src/` lists nothing (an untracked file there would change what the code is).
6. `git ls-files -- tools/audit/specaudit/bundle47/` and `git ls-files -o -- tools/audit/specaudit/bundle47/` both
   exit 0 and list no file, and `git ls-files -o -- tools/audit/specaudit/bundle47_rows.csv` lists nothing. Use only
   these commands for it: no `ls`, Read or Glob there, which §2 bars.

## 3. The acts, in order

**The session reads this file in two parts:** lines 1 to 771 first (with the Read tool's offset and limit), and
the rest, from the heading "After the freeze commit", only after act 4's commit.

### Act 1: the row list (the session)

Run `python -I records/cowork/audit_bundle47/scripts/bundle47_rows.py tools/audit/specaudit/bundle47_rows.csv;
echo "exit:$?"`. It exits 0, and its output equals the expected file
`records/cowork/audit_bundle47/expected_bundle47_rows_stdout_2026_12_20.txt`, shown only by its blob, which the
session does not read otherwise (save the output to a file outside the repository with the Bash tool's `>`
redirection, then `git hash-object --path records/cowork/audit_bundle47/expected_bundle47_rows_stdout_2026_12_20.txt
<the saved file>` must give the expected file's blob of first check 4; `--path` makes git end the lines as the
repository does), and `git hash-object tools/audit/specaudit/bundle47_rows.csv` gives
`c35d34efe01d922978e872b0ab85fb85baa392ec`. Any difference is a STOP. Commit exactly the four files (the script, the check script, the expected
output and the row list), subject `audit: the row list of portions 4 to 7 (7,070 rows), its script and its form
check`, push, and check that `git rev-parse HEAD` and `git rev-parse origin/master` agree. Then make an empty folder
outside the repository and run `python -I records/cowork/audit_bundle47/bundle47_check.py --repo . --commit HEAD
--batch 4.1 --out <that folder>; echo "exit:$?"`: it exits 2 and its error line names `verdicts.csv` (it read the
committed row list and found no table), which shows it runs. Any other error line is a STOP.

### Act 2: thirty subagents, in three waves of ten

Make the thirty folders `tools/audit/specaudit/bundle47/<batch>/` (empty), one for each batch:
`4.1`, `4.2`, `4.S`, `5.1` to `5.3`, `6.1` to `6.5`, `7.1` to `7.18` and `7.S`. Then start the subagents with the
Agent tool, each with `model: opus`, **ten in one message**, in these three waves:
- wave 1: `4.S`, `7.S`, `4.1`, `4.2`, `5.1`, `5.2`, `5.3`, `6.1`, `6.2`, `6.3`;
- wave 2: `6.4`, `6.5`, `7.1`, `7.2`, `7.3`, `7.4`, `7.5`, `7.6`, `7.7`, `7.8`;
- wave 3: `7.9` to `7.18`.

Start wave 2 when wave 1 has returned, and wave 3 when wave 2 has. Each subagent gets this brief, with its own
batch B:

> You are batch B of the audit's blind pass over its portions 4 to 7. Read
> `records/cc/instructions/cc_instruction_audit_bundle47_blind_2026_12_20.md` with the Read tool's offset and limit,
> only lines 1 to 771 (never past the heading "After the freeze commit"): its banner through §3, then its §4 (a
> row batch) or §5 (batch 4.S or 7.S); do batch B as that section says, under its banner, §1 and §2's reads (the
> first checks are the session's, not yours). Write only
> in `tools/audit/specaudit/bundle47/B/`. Do not commit. When the check script exits 0 on your folder, return its last
> line verbatim, and a list of any file you opened outside §2's reads, any text loaded into your context that you did
> not ask for, and any STOP.

A subagent that returns without a clean check, or with a STOP, is handled in act 3; the next wave does not wait for
that handling.

### Act 3: the checks (the session)

When all three waves have returned, run the check script on each folder, ten runs at once (one shell call each, in
one message): `python -I records/cowork/audit_bundle47/bundle47_check.py --repo . --commit HEAD --batch B --out
tools/audit/specaudit/bundle47/B`. Each must exit 0. Where one does not, and every row or statement of the batch has a
line, start one fresh subagent (`model: opus`) for that batch with the brief "Read
`records/cc/instructions/cc_instruction_audit_bundle47_blind_2026_12_20.md`, lines 1 to 771 only, from its
banner through §3, then its §4 (a row batch) or §5 (batch 4.S or 7.S), and work under its banner, §1 and §2's reads.
Correct the form of batch B's tables in
`tools/audit/specaudit/bundle47/B/` until the check exits 0; change no verdict's word and no judgment unless a problem
line names it, and then judge it by that section's rubric; return the check's last line", with the problem lines;
then run the check again. Where rows or statements have no line, or the check exits 2 because a table is missing (a
subagent that stopped early), start one fresh subagent with act 2's brief for that batch, told to keep every line
already written and go on from the first row or statement that has none; each line is still written by one reader,
and the report says at which row the second writer began. Start these second subagents ten at most in one message.
If one also returns incomplete, it is a STOP. A STOP from any subagent is a STOP of the run. The expected last lines
read `bundle47 batch B check: rows <the batch's rows> of <the same>, ..., problems 0` for a row batch,
`bundle47 batch 4.S check: rows 0 of 0, statements 27 of 27, ..., problems 0` and
`bundle47 batch 7.S check: rows 0 of 0, statements 74 of 74, ..., problems 0`.

### Act 4: the freeze commit (the session)

Commit exactly the tables of the thirty folders, nothing else. Subject: `audit: the blind pass over portions 4 to 7
(7,070 rows and 101 statements, thirty parallel batches), frozen before the self-check`. Push to `origin`, and check
that `git rev-parse HEAD` and `git rev-parse origin/master` agree.

## 4. The brief of the row batches: a verdict for every row

**Your batch's rows, in the row list's order** (an order no one chose); your batch's rows are the row list's lines
given beside your batch below. A unit is the row list's `unit` column, or its `file` where `unit` is empty; a unit's
rows need not be next to each other, and a unit may be shared with a neighboring batch (you write only your own
rows). At the first row of each unit, read the unit's code whole, then write one verdict line per row. Append each unit's lines (a
unit over about 40 rows in runs of about 40) to your `verdicts.csv` (the form below), and each finding they name to
your `findings.csv`, as soon as they are done, so that nothing is lost if your context is compacted; after a
compaction, re-read this instruction's §1, §2 and §4 and go on from the first row that has no line. For the batches
of portion 7 the units are not listed here: take them from your batch's lines of the row list. Read only those lines
of the row list (the Read tool's offset and limit; the header is line 1).

**Batch 4.1 (voice-leading): 207 rows** in 6 files and 7 units. Its lines in the row list: 2 to 208.
By kind: 74 branches, 73 literals, 25 fields, 19 crosslayer, 8 functions, 8 decls. By tag: 207 `voice-leading`. By part: 205 `A`, 2 `gap`.

| # | Rows | Unit |
|---|---|---|
| 1 | 85 | `src/composing/analysis/chord/chordvoicing.cpp` |
| 2 | 13 | `S:src/composing/analysis/engravingbridge/phraseboundaryview.cpp` |
| 3 | 4 | `F:src/composing/analysis/engravingbridge/phraseboundaryview.cpp:243:maxNormalizeInPlace` |
| 4 | 5 | `S:src/composing/analysis/engravingbridge/phraseboundaryview.h` |
| 5 | 14 | `F:src/composing/analysis/joint/jointfactadapter.cpp:279:melodic` |
| 6 | 46 | `src/composing/analysis/voiceleading/textureclassifier.cpp` |
| 7 | 40 | `src/composing/analysis/voiceleading/textureclassifier.h` |

**Batch 4.2 (voice-leading): 239 rows** in 5 files and 5 units. Its lines in the row list: 209 to 447.
By kind: 145 literals, 42 fields, 25 branches, 13 functions, 10 decls, 4 crosslayer. By tag: 239 `voice-leading`. By part: 234 `A`, 5 `gap`.

| # | Rows | Unit |
|---|---|---|
| 1 | 129 | `src/composing/analysis/voiceleading/textureclassifierreference.h` |
| 2 | 37 | `src/composing/analysis/voiceleading/voiceleadingprofiles.cpp` |
| 3 | 43 | `src/composing/analysis/voiceleading/voiceleadingprofiles.h` |
| 4 | 9 | `src/composing/analysis/voiceleading/voicelinearview.cpp` |
| 5 | 21 | `src/composing/analysis/voiceleading/voicelinearview.h` |

**Batch 5.1 (write-back): 324 rows** in 2 files and 4 units. Its lines in the row list: 448 to 771.
By kind: 203 branches, 109 literals, 6 functions, 3 fields, 2 crosslayer, 1 decls. By tag: 324 `write-back`. By part: 323 `A`, 1 `gap`.

| # | Rows | Unit |
|---|---|---|
| 1 | 1 | `T:src/composing/analysis/chord/chordanalyzer.h:Options` |
| 2 | 2 | `T:src/composing/analysis/chord/chordanalyzer.h:ClosePositionVoicing` |
| 3 | 320 | `src/composing/analysis/chord/chordsymbolformatter.cpp` |
| 4 | 1 | `src/composing/analysis/chord/chordanalyzer.h` |

**Batch 5.2 (write-back): 304 rows** in 12 files and 15 units. Its lines in the row list: 772 to 1075.
By kind: 139 branches, 125 literals, 16 functions, 12 fields, 5 unit, 4 crosslayer, 3 decls. By tag: 287 `write-back`, 17 `L2`. By part: 256 `A`, 31 `outside`, 17 `moved`.

| # | Rows | Unit |
|---|---|---|
| 1 | 185 | `src/composing/analysis/chord/chordsymbolformatter.cpp` |
| 2 | 3 | `src/composing/analysis/function/functionromannumeral.cpp` |
| 3 | 10 | `src/composing/analysis/function/functionromannumeral.h` |
| 4 | 58 | `src/composing/analysis/key/keymodeformatting.cpp` |
| 5 | 2 | `src/composing/analysis/function/functionrelationallabel.cpp` |
| 6 | 1 | `src/composing/analysis/function/functionrelationallabel.h` |
| 7 | 6 | `src/composing/analysis/function/tonicizationlabeler.cpp` |
| 8 | 1 | `src/composing/analysis/function/tonicizationlabeler.h` |
| 9 | 2 | `src/composing/analysis/key/keymodeanalyzer.h` |
| 10 | 2 | `T:src/composing/analyzed_section.h:AnalyzedRegion` |
| 11 | 2 | `F:src/notation/internal/notationcomposingbridge.cpp:585:buildNoteContextFromRecord` |
| 12 | 1 | `F:src/notation/internal/notationcomposingbridge.cpp:985:analyzeNoteHarmonicContext` |
| 13 | 25 | `F:src/notation/internal/notationcomposingbridge.cpp:818:harmonicAnnotation` |
| 14 | 1 | `F:src/notation/internal/notationcomposingbridge.cpp:1001:formatChordResultForStatusBar` |
| 15 | 5 | `F:src/notation/internal/notationcomposingbridgehelpers.cpp:77:scoreNoteSpelling` |

**Batch 5.3 (write-back): 72 rows** in 4 files and 10 units. Its lines in the row list: 1076 to 1147.
By kind: 59 branches, 10 unit, 3 literals. By tag: 72 `write-back`. By part: 72 `outside`.

| # | Rows | Unit |
|---|---|---|
| 1 | 3 | `S:src/notation/internal/notationimplodebridge.cpp` |
| 2 | 2 | `F:src/notation/internal/notationimplodebridge.cpp:107:fallbackModeSuffix` |
| 3 | 2 | `F:src/notation/internal/notationimplodebridge.cpp:114:keyAnnotationBaseLabel` |
| 4 | 8 | `F:src/notation/internal/notationimplodebridge.cpp:154:collectStableKeyAnnotationCandidates` |
| 5 | 1 | `F:src/notation/internal/notationimplodebridge.cpp:304:sameUserFacingInference` |
| 6 | 20 | `F:src/notation/internal/notationimplodebridge.cpp:331:addChordChainFromPitches` |
| 7 | 6 | `F:src/notation/internal/notationimplodebridge.cpp:1384:populateChordTrack` |
| 8 | 1 | `S:src/notation/internal/notationimplodebridge.h` |
| 9 | 17 | `F:src/notation/internal/notationinteraction.cpp:8256:addAnalyzedHarmonyToSelection` |
| 10 | 12 | `F:src/notationscene/qml/MuseScore/NotationScene/notationcontextmenumodel.cpp:55:appendAnalysisItemsForContext` |

**Batch 6.1 (outside): 212 rows** in 11 files and 13 units. Its lines in the row list: 1148 to 1359.
By kind: 107 branches, 35 functions, 25 decls, 22 literals, 12 fields, 6 crosslayer, 5 unit. By tag: 147 `outside`, 62 `L3`, 3 `L2`. By part: 127 `A`, 65 `moved`, 16 `outside`, 4 `gap`.

| # | Rows | Unit |
|---|---|---|
| 1 | 15 | `src/composing/analysis/joint/jointnotationproducer.cpp` |
| 2 | 12 | `src/composing/analysis/joint/jointnotationproducer.h` |
| 3 | 81 | `src/composing/analysis/param/paramoverride.cpp` |
| 4 | 23 | `src/composing/analysis/param/paramoverride.h` |
| 5 | 2 | `src/composing/analysis/chord/analysisutils.h` |
| 6 | 1 | `src/composing/analysis/key/modepriorpresets.h` |
| 7 | 61 | `src/composing/analysis/vocabulary/harmonicvocabulary.cpp` |
| 8 | 1 | `src/composing/analysis/vocabulary/harmonicvocabulary.h` |
| 9 | 3 | `F:src/app/appfactory.cpp:297:newGuiApp` |
| 10 | 3 | `F:src/app/appfactory.cpp:439:addConsoleModules` |
| 11 | 6 | `F:src/appshell/qml/MuseScore/AppShell/appmenumodel.cpp:103:setupConnections` |
| 12 | 3 | `F:src/appshell/qml/MuseScore/AppShell/appmenumodel.cpp:481:makeTuneSelectionItem` |
| 13 | 1 | `S:src/appshell/qml/MuseScore/AppShell/appmenumodel.h` |

**Batch 6.2 (outside): 160 rows** in 1 files and 1 units. Its lines in the row list: 1360 to 1519.
By kind: 143 functions, 12 literals, 3 crosslayer, 2 branches. By tag: 160 `outside`. By part: 160 `A`.

| # | Rows | Unit |
|---|---|---|
| 1 | 160 | `src/composing/composingconfiguration.cpp` |

**Batch 6.3 (outside): 205 rows** in 3 files and 3 units. Its lines in the row list: 1520 to 1724.
By kind: 146 decls, 48 fields, 8 crosslayer, 3 functions. By tag: 205 `outside`. By part: 143 `gap`, 62 `A`.

| # | Rows | Unit |
|---|---|---|
| 1 | 191 | `src/composing/composingconfiguration.h` |
| 2 | 9 | `src/composing/composingmodule.cpp` |
| 3 | 5 | `src/composing/composingmodule.h` |

**Batch 6.4 (outside): 317 rows** in 10 files and 10 units. Its lines in the row list: 1725 to 2041.
By kind: 158 decls, 84 literals, 33 functions, 28 crosslayer, 14 branches. By tag: 317 `outside`. By part: 219 `A`, 98 `gap`.

| # | Rows | Unit |
|---|---|---|
| 1 | 132 | `src/composing/icomposinganalysisconfiguration.h` |
| 2 | 18 | `src/composing/icomposingchordstaffconfiguration.h` |
| 3 | 3 | `src/composing/icomposingconfiguration.h` |
| 4 | 7 | `src/composing/intonation/equal_temperament.h` |
| 5 | 42 | `src/composing/intonation/just_intonation.h` |
| 6 | 21 | `src/composing/intonation/kirnberger.h` |
| 7 | 26 | `src/composing/intonation/pythagorean.h` |
| 8 | 26 | `src/composing/intonation/quarter_comma_meantone.h` |
| 9 | 19 | `src/composing/intonation/tuning_registry.cpp` |
| 10 | 23 | `src/composing/intonation/tuning_system.h` |

**Batch 6.5 (outside): 240 rows** in 12 files and 18 units. Its lines in the row list: 2042 to 2281.
By kind: 157 branches, 56 literals, 16 unit, 7 functions, 4 crosslayer. By tag: 240 `outside`. By part: 170 `outside`, 70 `A`.

| # | Rows | Unit |
|---|---|---|
| 1 | 49 | `src/composing/intonation/tuning_utils.h` |
| 2 | 21 | `src/composing/intonation/werckmeister.h` |
| 3 | 1 | `S:src/notation/internal/notationanalysisinternal.h` |
| 4 | 4 | `S:src/notation/internal/notationcomposingbridge.cpp` |
| 5 | 1 | `S:src/notation/internal/notationcomposingbridgehelpers.cpp` |
| 6 | 1 | `S:src/notation/internal/notationharmonicrhythmbridge.cpp` |
| 7 | 3 | `F:src/notation/internal/notationinteraction.cpp:8822:addAnalyzedTuning` |
| 8 | 1 | `F:src/notation/internal/notationtuningbridge.cpp:73:analysisConfig` |
| 9 | 3 | `F:src/notation/internal/notationtuningbridge.cpp:81:preferredTuningSystem` |
| 10 | 9 | `F:src/notation/internal/notationtuningbridge.cpp:170:computeTieChainOffset` |
| 11 | 7 | `F:src/notation/internal/notationtuningbridge.cpp:479:hasTuningAnchorExpression` |
| 12 | 2 | `F:src/notation/internal/notationtuningbridge.cpp:512:computeSusceptibility` |
| 13 | 39 | `F:src/notation/internal/notationtuningbridge.cpp:533:applyTuningAtNote` |
| 14 | 94 | `F:src/notation/internal/notationtuningbridge.cpp:747:applyRegionTuning` |
| 15 | 1 | `S:src/notation/internal/notationtuningbridge.h` |
| 16 | 1 | `S:src/notationscene/qml/MuseScore/NotationScene/notationcontextmenumodel.h` |
| 17 | 2 | `F:src/preferences/qml/MuseScore/Preferences/composingpreferencesmodel.cpp:337:setTuningMode` |
| 18 | 1 | `S:src/preferences/qml/MuseScore/Preferences/composingpreferencesmodel.h` |

**Batch 7.1 (measurement): 242 rows** in 15 files and 17 units. Its lines in the row list: 2282 to 2523.
By kind: 177 literals, 36 fields, 13 crosslayer, 7 functions, 6 branches, 3 decls. By tag: 184 `L2`, 58 `measurement`. By part: 184 `moved`, 58 `A`.

**Batch 7.2 (measurement): 320 rows** in 3 files and 20 units. Its lines in the row list: 2524 to 2843.
By kind: 134 branches, 83 crosslayer, 75 literals, 17 functions, 11 io. By tag: 320 `measurement`. By part: 320 `B`.

**Batch 7.3 (measurement): 305 rows** in 1 files and 38 units. Its lines in the row list: 2844 to 3148.
By kind: 200 branches, 68 literals, 37 functions. By tag: 305 `measurement`. By part: 305 `B`.

**Batch 7.4 (measurement): 303 rows** in 1 files and 13 units. Its lines in the row list: 3149 to 3451.
By kind: 220 branches, 70 literals, 13 functions. By tag: 303 `measurement`. By part: 303 `B`.

**Batch 7.5 (measurement): 192 rows** in 1 files and 12 units. Its lines in the row list: 3452 to 3643.
By kind: 140 branches, 40 literals, 12 functions. By tag: 192 `measurement`. By part: 192 `B`.

**Batch 7.6 (measurement): 259 rows** in 4 files and 16 units. Its lines in the row list: 3644 to 3902.
By kind: 204 branches, 24 literals, 13 functions, 10 io, 6 crosslayer, 2 file. By tag: 259 `measurement`. By part: 257 `B`, 2 `B-file`.

**Batch 7.7 (measurement): 319 rows** in 5 files and 38 units. Its lines in the row list: 3903 to 4221.
By kind: 193 branches, 44 literals, 35 io, 33 functions, 13 crosslayer, 1 file. By tag: 319 `measurement`. By part: 318 `B`, 1 `B-file`.

**Batch 7.8 (measurement): 264 rows** in 2 files and 42 units. Its lines in the row list: 4222 to 4485.
By kind: 150 branches, 43 literals, 40 functions, 14 io, 12 fields, 5 crosslayer. By tag: 264 `measurement`. By part: 264 `B`.

**Batch 7.9 (measurement): 247 rows** in 1 files and 44 units. Its lines in the row list: 4486 to 4732.
By kind: 139 branches, 43 functions, 34 fields, 27 literals, 3 io, 1 crosslayer. By tag: 247 `measurement`. By part: 247 `B`.

**Batch 7.10 (measurement): 319 rows** in 2 files and 43 units. Its lines in the row list: 4733 to 5051.
By kind: 209 branches, 41 functions, 31 fields, 28 literals, 8 io, 2 crosslayer. By tag: 319 `measurement`. By part: 319 `B`.

**Batch 7.11 (measurement): 272 rows** in 5 files and 34 units. Its lines in the row list: 5052 to 5323.
By kind: 132 branches, 70 literals, 29 functions, 21 io, 17 fields, 2 file, 1 crosslayer. By tag: 272 `measurement`. By part: 270 `B`, 2 `B-file`.

**Batch 7.12 (measurement): 270 rows** in 3 files and 30 units. Its lines in the row list: 5324 to 5593.
By kind: 150 branches, 61 literals, 27 functions, 22 io, 10 crosslayer. By tag: 270 `measurement`. By part: 270 `B`.

**Batch 7.13 (measurement): 248 rows** in 5 files and 41 units. Its lines in the row list: 5594 to 5841.
By kind: 148 branches, 38 literals, 37 functions, 20 io, 4 crosslayer, 1 file. By tag: 248 `measurement`. By part: 247 `B`, 1 `B-file`.

**Batch 7.14 (measurement): 316 rows** in 6 files and 49 units. Its lines in the row list: 5842 to 6157.
By kind: 169 branches, 50 literals, 48 io, 43 functions, 4 crosslayer, 2 file. By tag: 316 `measurement`. By part: 314 `B`, 2 `B-file`.

**Batch 7.15 (measurement): 317 rows** in 4 files and 31 units. Its lines in the row list: 6158 to 6474.
By kind: 127 literals, 113 branches, 48 io, 27 functions, 1 crosslayer, 1 file. By tag: 317 `measurement`. By part: 316 `B`, 1 `B-file`.

**Batch 7.16 (measurement): 227 rows** in 3 files and 71 units. Its lines in the row list: 6475 to 6701.
By kind: 125 literals, 68 functions, 18 branches, 8 crosslayer, 7 io, 1 fields. By tag: 227 `measurement`. By part: 227 `B`.

**Batch 7.17 (measurement): 266 rows** in 3 files and 104 units. Its lines in the row list: 6702 to 6967.
By kind: 129 literals, 101 functions, 23 branches, 8 crosslayer, 5 io. By tag: 266 `measurement`. By part: 266 `B`.

**Batch 7.18 (measurement): 104 rows** in 1 files and 15 units. Its lines in the row list: 6968 to 7071.
By kind: 59 branches, 19 literals, 14 functions, 8 io, 4 crosslayer. By tag: 104 `measurement`. By part: 104 `B`.


**The parts `B` and `B-file`.** Every row of the 46 measurement tools is `measurement` by the ruling that admits
them (2026-12-16, 09:05, question 2): its tag check is `CONFIRMED`, also for a tool that is a test or that runs the
analysis (the batch analysis tool). Where a tool's code computes a fact an analysis layer publishes, the row is also
compared with that layer's statements on the fact (§2's reads), and a disagreement is a finding as anywhere.

**The part `moved`.** For these rows the tag that rule 2 checks is the portion's layer, not the `tag` column (which
reads the tag the row had in an earlier portion): `CONFIRMED` when the row's code answers to the portion's layer;
`WRONG:<layer>` (verdict `-`, with a finding of kind `TAG`) when it answers to another.

**What each row is compared with,** by portion:
- **Portion 4, voice-leading.** The second axis's section of `FRAMEWORK.md` §5 and the axis specification's
  statements that bear on the row (§2's lines); where the row consumes a fact L0 to L3 publish, also the statements
  of that layer's specification on that fact.
- **Portion 5, write-back.** **Write-back has no charter in §5;** the audit's ruling of 2026-12-16, 09:05 (question
  4) has that absence recorded once, not by this pass, so write no finding for it. A write-back row is audited as a
  consumer: it is compared with the charters, and the specification statements, of the layers whose published facts
  it reads (what it writes into the score must be what those layers publish, no more and no other).
- **Portion 6, outside.** Code outside every charter is dispositioned, not skipped. Its standard is `FRAMEWORK.md`
  §1.1, §3.3's statement that the analysis does not depend on any preset a user may have chosen, and §5's "NOT A
  LAYER" (lines 793 to 802); where the row reads or writes a fact a layer publishes, also that layer's charter and
  statements. A row of a `unit` of part `outside` is compared as its unit's code does it.
- **Portion 7, measurement.** Where the tool computes what the measurement design specifies (a metric, a grading
  convention, a reading of a ground-truth standard, a corpus split, a report), the row is compared with the
  statements M-S1 to M-S74 that specify it (§2's lines). Where it computes nothing the design specifies, the row is
  dispositioned outside a charter: `compared` reads `none: outside the measurement design`, the verdict is its
  family's word by its readers, and the disagreement is `NONE`. A row under `src/` in portion 7 is compared the same
  way.

**The `file_status` column** of the row list is the taggers' reading of the file against the retirement map (empty
for the measurement tools). Like the tag, it is checked at the row: it does not decide the code verdict.

**The rubric (P2).** For every row, answer the protocol's four questions in a few words each: what does it assume?
what does it publish? who consumes it? what happens at its edge cases? Then give the verdict of the row's family,
fixed by the row's kind (the `kind` column):

| Kind | Family | Verdicts |
|---|---|---|
| `functions`, `decls`, `unit`, `io`, `file` | code | `SURVIVES`, or `RETIRES(R<n>)` where an item of the retirement map (`docs/implementation_roadmap.md` lines 180 to 187) names this code |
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
  **In portion 7 every option of every tool, and every test, is a reader** (the rules below on the legacy arm and on
  diagnostics concern portions 4 to 6 only): "production output" there means any output of a tool (a table, a
  report, a figure, a value it writes or prints) under any option, and a test's pass or fail result. A literal of a
  test tool is `ESTABLISHED` when a definition, a specification statement or a measurement fixes it, `UNFIT` when it
  changes a pass or fail result or an output and nothing fixes it, and `DEAD` when it reaches no assertion and no
  output. A row under `src/` in portion 7 is read the same way: the tools and tests that call it are its readers.
  [the writer's reading] **A default value (a default argument, or a field's initial value) is judged by its
  readers:** find the callers that rely on the default and the reads that can see the initial value before any
  write; in portions 4 to 6 a test is not a production output. A literal that a comment or a name ties to a measurement or record you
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
  found by Grep over the whole of `src/` for its name (for a field under `tools/`, also over `tools/` with the
  glob `!tools/audit/**`); name the writers and readers in `consumers`.
- **code**: `SURVIVES`, or `RETIRES(R<n>)` as the map's item names it, decided at the row, function by function. A
  row of kind `io` is a read or write of a file by a tool; a row of kind `file` is a data file of a tool, judged by
  who reads it and what it holds.
- **`UNCLEAR`**, in any family but the constant family, where the code and the reads do not settle the verdict; its reason says what would
  settle it. It is recorded for adjudication and never guessed (`CLAUDE.md`'s conventions: *"Never guess"*).

**The tag (rule 2).** For each row, check its `tag` (and, for a `mixed` row, its `charters`) at the code:
`CONFIRMED`, `WRONG:<layer>` or `ADD:<layer>` (below), each but the first with a finding of kind `TAG` saying which
layer or concern the code answers to (`L0`, `L1`, `L2`, `L3`, `voice-leading`, `measurement`, `write-back`,
`outside`, `test`). [the writer's reading] Decide it **at the row**, by what the row's own code does, and give rows of
one unit that do the same kind of thing the same answer. **The portion's layer** is the one of §0's table:
`voice-leading` for portion 4, `write-back` for 5, `outside` for 6, `measurement` for 7. A row whose code answers to
its portion's layer, though tagged with another layer, keeps its verdict: its tag check is `WRONG:<the portion's
layer>` (except the part `moved`, above). A row whose code answers to any layer or concern other than its portion's goes to that layer's portion (rule
2): its line still carries the tag check, the four answers, the reason and in `compared` the charters you read to
decide the tag, but its verdict is `-` and its disagreement `NONE`; this holds also when that layer is L0 to L3, whose
portions are done (the Cowork side carries such rows back). A `mixed` row
whose code answers to the layers of its `charters` and also to a layer that list leaves out keeps its verdict,
compared with every charter including the one added: its tag check is `ADD:<layer>`, with a finding of kind `TAG`.
Where your work meets a unit that is not a row of this portion (its tag in one of the three tag tables) whose code
answers to the layer of your portion, write a finding of kind `OUTSIDE-UNIT` naming the unit and its tag; do not
write verdicts for its rows. Code under `tools/` that is not a row is not such a unit: the ruling of 2026-12-16,
09:05 (question 2) left the other tools out of the audit.
Rows of this portion in other batches are written by their own subagents: write no verdict for them.

**A disagreement.** Where the code and a statement it is compared with disagree, write a finding of kind
`DISAGREEMENT` and give it one of the five classes of the audit phase: `CODE-WRONG`, `SPEC-WRONG`, `BOTH-WRONG`,
`BOTH-RIGHT-DIFFERENTLY` (both right, in different ways), `MISSING` (something missing entirely). The class is your
proposal; the Cowork side adjudicates it. The row's `disagreement` column carries the same class; `NONE` where no
finding of kind `DISAGREEMENT` is named. Something a statement requires and the code lacks entirely,
found at a row, is a finding of kind `ABSENT` with its class.

[the writer's reading, from the rulings of 2026-12-16, 09:05 (question 1) and 11:17 (question 1), and the settling
step those rulings adopted] **Who counts as a reader** of code under `src/`. The facts below are given here so that you
need not establish them again:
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
- **Portion 7** (code under `tools/`, and its rows under `src/`) is judged by what reaches a tool's outputs or a
  test's result (§4's constant rule); the four items above concern portions 4 to 6 only. A function or constant that
  no option of any tool and no test reaches is `DEAD` or, for code, `SURVIVES` with a reason that begins
  `unreached:`.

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
  `L2 L2-S<n>`, `L0/L1 S-<n>`, `axis <statement id>`, `measurement M-S<n>`, `FRAMEWORK §1.1`, `FRAMEWORK §3.3`,
  `FRAMEWORK §5 <layer>`, `FRAMEWORK §5 not a layer`, or `none: outside the measurement design` (below), separated by
  `;`; `verdict` is `-` only on
  a row that goes to another layer's portion; `finding` is empty or one or more finding ids separated by `;`.
- `findings.csv`: `finding,kind,five_way,where,text`. `finding` is `F-B-<n>` (your batch, as `4.1` or `7.12`, then
  the finding's number); `kind` is `DISAGREEMENT`, `TAG`, `OUTSIDE-UNIT` or `ABSENT`; `five_way` is one of
  the five classes for `DISAGREEMENT` and `ABSENT`, else `-`; `where` is `src/<file>:<line>` or `tools/<file>:<line>`
  places separated by `;`.

Run `python -I records/cowork/audit_bundle47/bundle47_check.py --repo . --commit HEAD --batch B --out tools/audit/specaudit/bundle47/B`
and correct the tables until it exits 0. It checks their form only, never your judgment.


## 5. The brief of batches 4.S and 7.S: every statement located

**The scope.** Batch 4.S locates the 27 statements of the voice-leading axis specification (Shape statements 1 to 8,
MP-1 to MP-6, SP-1 to SP-6, PW-1 to PW-4, VC-1 to VC-3), read at §2's lines. Batch 7.S locates the 74 statements
M-S1 to M-S74 of the measurement design's chapters 1 to 6, read at §2's lines; where a statement has an amended
wording beside it, the amended wording is the one located. The portion's files are the distinct values of the row
list's `file` column for its portion (`4` or `7` in the `portion` column); a hit in one of them is `in_portion`, a hit
anywhere else in the searched tree is `outside`. Find them by Grep on the row list
`tools/audit/specaudit/bundle47_rows.csv` (its rows of portion 4 are lines 2 to 447; of portion 7, lines 2282 to
7071), not by reading it whole: a count-mode Grep for `^7,[^,]*,[^,]*,<file>,` (or `^4,...`) says whether a file is
the portion's. Batch 7.S reads the measurement design's statements one by one at the lines §2 gives,
and writes each statement's line as soon as it is decided: it will likely be compacted.

For each statement of your specification, in its order in the file, find where the code does what it states. Write
each statement's line to `statements.csv` in your folder `tools/audit/specaudit/bundle47/B/` (the form at the end of
this section) as soon as it is decided, each search's and remainder's lines as soon as
they are counted, and each finding as soon as a line names it, so that nothing is lost if your context is compacted; after a compaction, re-read this
instruction's §1, §2 and §5 and go on from the first statement that has no line.

**The searches (rule 3).** Every search is a Grep over the whole tree, never over the portion's files alone: for
batch 4.S the whole of `src/`; for batch 7.S the whole of `src/` and the whole of `tools/` with the glob `!tools/audit/**`,
two Greps whose counts are added. Write each search you rely on to `searches.csv` with its id `Q-B-<n>` (`Q-4.S-3`),
its pattern, its purpose (the statement it serves and the fact it looks for), the number of hits in the whole tree,
the number in the portion's files, and the number outside them. Take each count from the Grep tool's per-file count
output, never by hand, and split it by the portion's files. Write the hits outside the portion's files to
`remainder.csv`, one line per file and search, with the file's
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
- `ABSENT` — nothing in the searched tree carries it out; a finding of kind `ABSENT` with its class (`MISSING`, or another of the
  five where the code does something else in its place);
- `NOT-CODE` — the statement states nothing code does (a definition, a verdict on separation, a scope); the reason
  says which;
- `UNCLEAR` — the code and the reads do not settle it; the reason says what would. `located` gives the candidate
  places, or `-` where there are none.

A statement that forbids something (the axis reads no such fact; no such step exists) is `LOCATED` where the code keeps to
it, its places those that show it does (the fact's only readers, the step's absence where it would be), and a finding
of kind `DISAGREEMENT` names each place that breaks it. **For batch 4.S the places are production places:** a
place the code reaches only through the legacy arm, a test or a diagnostic (below) does not locate a statement; say
in the reason when the only code that carries a statement out is such code, and write the outcome the production
code earns. **For batch 7.S the places are the measurement tools' code** (the row list's portion 7 files, or other
code under `tools/` outside `tools/audit/` or under `src/` that a tool calls); a measurement the design specifies
that no tool computes is `ABSENT`.

[the writer's reading, from the rulings of 2026-12-16, 09:05 (question 1) and 11:17 (question 1), and the settling
step those rulings adopted] **What counts as production** for batch 4.S. The facts below are given here so that
you need not establish them again:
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
the portion's files and under `src/`, a unit whose code answers to your portion's layer (its tag in one of the three
tag tables), write a finding of kind `OUTSIDE-UNIT` naming the unit and its tag, and name it on the remainder line.

[the writer's reading] **Names and spelling.** Every identifier you write in a cell (a type, a field, a function) is
read at the code first, as the code spells it. Write American English (`normalized`, `neighbor`), as the conventions
of `CLAUDE.md` require. A finding a statement's reason or a remainder line's disposition names is also named in its
`finding` column. A comment that the code contradicts, met at a place you cite, is a finding: kind `DISAGREEMENT`,
class `CODE-WRONG`, its `where` the comment's place.

[the writer's reading] **Before you write each line, read its reason against its outcome:** the reason must state the
test of the outcome given, not of another outcome. A line whose reason meets another outcome's test is corrected
before it is appended.

**The form.** Write the tables in `tools/audit/specaudit/bundle47/B/`, UTF-8, comma-separated, quoted where a cell
holds a comma, one header line each, exactly, and nothing else in that folder:
- `statements.csv`: `statement,outcome,located,reason,finding`. `statement` is the statement's id: for batch 4.S
  `Shape-<n>` (for "Shape statement <n>"), `MP-<n>`, `SP-<n>`, `PW-<n>` or `VC-<n>`; for batch 7.S `M-S<n>`.
  `located` is `src/<file>:<line>` or `tools/<file>:<line>` places separated by `;`, or `-` (for `ABSENT` and
  `NOT-CODE`); `finding` is empty or one or more finding ids separated by `;`.
- `searches.csv`: `search,pattern,purpose,total,in_portion,outside`. `search` is `Q-B-<n>`; `total` is `in_portion`
  plus `outside`.
- `remainder.csv`: `search,place,hits,disposition,finding`. `place` is `src/<file>:<line>` or `tools/<file>:<line>`
  (never under `tools/audit/`), the file's first hit, one line per file and search, never a file of the portion; the
  `hits` of a search's lines sum to its `outside`.
- `findings.csv`: `finding,kind,five_way,where,text`. `finding` is `F-B-<n>`; for a finding of kind `ABSENT` on a
  statement nothing carries out, `where` is `-`; `kind` is `DISAGREEMENT`,
  `OUTSIDE-UNIT`, `ABSENT` or `REMAINDER`; `five_way` is one of the five classes for `DISAGREEMENT` and `ABSENT`,
  else `-`; `where` is `src/<file>:<line>` or `tools/<file>:<line>` places separated by `;`.

Run `python -I records/cowork/audit_bundle47/bundle47_check.py --repo . --commit HEAD --batch B --out tools/audit/specaudit/bundle47/B`
and correct the tables until it exits 0. It checks their form only, never your judgment.


## After the freeze commit

### Act 5: the self-checks, thirty, in three waves of ten

Now, and not before, start thirty fresh subagents (`model: opus`), one per batch, ten in one message, in act 2's three
waves, each with the brief: "Read `docs/rules/self_check.md` and carry out `CLAUDE.md`'s self-check on batch B's
frozen tables in `tools/audit/specaudit/bundle47/B/`, with `DEFECT_TYPES.md` read whole as it asks, and the code each
line cites. Change no table and write no file. Return each point: the row or statement it concerns and what you would
now say of it." What a self-check would send to an open-items row goes in the report instead; this run's authority
does not reach that register.

### Act 6: the report, and its commit (the session)

Before writing the report, check act 7's blobs (`git hash-object <path>` on each path of its table, each in its own
call) and give each result in the report. Write `records/cc/reports/cc_report_audit_bundle47_blind_2026_12_20.md`:
the start time and the Python version; each first check's result; act 1's output and blob; each batch's check-script
last line and `COUNT` lines, verbatim, grouped by portion; the freeze commit's hash; the subagents' notes (any file
opened outside §2's reads, any text loaded unasked); the thirty self-checks of act 5, by batch; how long each wave
took, timed by the session with `date`, and each batch's duration as the Agent tool reports it (named as the
source); and what did not happen. Commit
the report alone (subject `report: the audit's blind pass over portions 4 to 7, 2026-12-20`), push, and check the refs
again. If a STOP ended the run, the report says where, and it is the run's only commit besides act 1's, if act 1 was
reached.

### Act 7: land the waiting records, unread, after the report

The Cowork side left these on disk. **Do not open them**: some name what this pass withholds. Their blobs were
checked in act 6 and are in the report; stage exactly the paths whose blob matched, each by its own path, and nothing
else, commit with the subject `record: the third portion's P4 judgment and sign-off, the plan for portions 4 to 7,
the rules in force, the progress file, and the blind dispatch of portions 4 to 7`, push, and check the refs. A file
whose blob differed stays unstaged. Your closing message gives this commit's hash.

| Path | Blob on disk | Status |
|---|---|---|
| `records/cowork/progress.md` | `f2c240ea862d09a59da1e302f2d4f5d18d63075e` | modified |
| `records/cowork/rulings/cowork_rulings_log.md` | `4a3f16917b16da798cc600a3777421e04eaaa2b2` | modified |
| `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `963da8c9d0178dc36f275779c5f9be3853f39653` | modified |
| `records/cowork/audit_withholding/withholding_requirements.tsv` | `7b619bfaad57064e1a2a43b90a5eaa3d1c8b113b` | modified |
| `records/cowork/audit_p4/p4_judgment_portion3_2026_12_20.md` | `42f2d640ab6977b99cedfb82a785cfdeab4e17b9` | untracked |
| `records/cowork/audit_plan_portions4to7_2026_12_19.md` | `294311d0b8a4a820aa28c5d3c20619d7d6c9be7d` | untracked |
| `records/cowork/audit_bundle47/withholding_settlement_bundle47_blind_2026_12_20.md` | `d957402d6d8a33360363ba1290967407bea1b18c` | untracked |
| this instruction (`records/cc/instructions/cc_instruction_audit_bundle47_blind_2026_12_20.md`) | first check 3's blob | untracked |

Never stage `tools/audit/claude_md_finer_archive.json` or any path not in the table above. This commit is the run's
last. Make it only if no STOP ended the run.

### What this run does not do

It counts no branch's fires, runs no build, test or measurement, changes no code, specification or tool, edits no
record (act 7 lands records the Cowork side wrote), writes no open-items row, ratifies nothing, and reads no file
outside §2 before its freeze commit.
