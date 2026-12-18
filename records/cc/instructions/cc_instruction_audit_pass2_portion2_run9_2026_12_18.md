# CC instruction — the audit's second pass over its second portion, run 9: batch 8 (the region and section folders, 257 rows) reviewed against the ten REVIEW types (P8, item 2), then the freeze commit

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** Run 1 of this pass (the sweep) classed every catalogue
> type and ran the seven mechanical ones over all 2,643 rows (`39ec07dbef`, report `de211aee5a`). This is run 9 of
> nine: it reviews the 257 rows of batch 8 against the ten types run 1 classed REVIEW. **It is not blind:** you read
> the catalogue, the blind pass's tables, the adjudication and run 1. **Use no subagent:** every hit and every reading
> is written by this session.
>
> **Checked before release by the writer:** the check script's batch-run form was run on made-up tables for batch 1,
> one valid and one with planted errors, and found every planted error. **Checked by a fresh reader:** see the line
> below, which the Cowork side fills in. Run this instruction only if that line records the check.
>
> **Fresh reader's check:** RECORDED, 2026-12-18. A fresh reader checked run 2's file against run 1's, the check
> script, the row list, run 1's tables, the blind pass's batch-1 tables, the adjudication and the settle table, and
> found four points of the first kind (the arm of a field inside a live type; a hit changing several rows' verdicts;
> instances of run 1's mechanical types met in review; the adjudication sections owed), all corrected (the check script
> now allows a hit under a mechanical type), with five wording points (rows sent to other layers; two rulings added
> to the reads; the `hits` column; untracked files in check 6; the tag's source), all taken. The same template serves
> runs 3 to 9; each run's file differs only in its batch, its start commit, its landing table and its owed items.
> After run 2, the writer added three rules from run 2's report and nothing else: the settle table's gaps (rule 8),
> a problem noticed in a batch file is a hit (act 3, item 2), and one tag hit per mechanism (act 3, item 4).
> After run 3, the writer added to rule 8 that a traced arm wins over the defaults, and what production is for this
> portion (the adjudication's §1), and nothing else. After run 5, a sweep of the working notes before act 4's check. After
> run 7, `python -c` allowed read-only on earlier committed tables (rule 3).

## 0. What this run does, in plain words

The audit's protocol is `cowork_audit_protocol.md`, P1 to P10 (its lines 1 to 176). P8's second pass applies every
type of known problem in the catalogue `DEFECT_TYPES.md` (DT-1 to DT-27) across the portion's 2,643 rows. Run 1 did
the mechanical types by script. **This run takes the 257 rows of batch 8 (the row list's `batch` column equal to
`8`) one by one, and for each of the ten REVIEW types (DT-1, DT-2, DT-6, DT-8, DT-9, DT-10, DT-17, DT-19, DT-21,
DT-22) asks whether the row's code shows that type's shape**, as run 1's `catalog.csv` states it in each type's
`reason`. Each instance found is a hit, matched against the blind pass's findings (F-<run>-<n>) and either named as
covered by one or recorded as new. A hit that means a row's verdict should be another word of its family is a
disagreement with the blind pass, and feeds the audit's error estimate.

Before the review, act 1 lands the Cowork side's waiting records in one commit.

**This instruction's path** is `records/cc/instructions/cc_instruction_audit_pass2_portion2_run9_2026_12_18.md`.

## 1. Rules for every act

1. **Nothing in the repository is changed** but: the files act 1 lands (as they are on disk, never edited); the three
   tables of act 4, new, in `tools/audit/specaudit/pass2_portion2/run9/`; and the report. No source file, test,
   golden, tool, specification or record is edited. `STATUS.md` is not updated. No open-items row and no
   decisions-register entry is written: what would go to a row goes in the report. A new problem TYPE (a pattern, not
   an instance) is proposed in the report; `DEFECT_TYPES.md` is not edited.
2. **Never stage** `tools/audit/claude_md_finer_archive.json` (modified, not yours), nor any path that is modified or
   untracked when you start and is not named in act 1. Stage each file by its own path; never `git add -A` or a
   folder.
3. **The working-tree read rule.** Read files with the Read and Grep tools, not with shell text utilities; the shell
   is for `git`, for `python` on the check script, and for `python -c` on the tables you wrote and, read only, on the committed tables of the blind pass and of this
   pass's earlier runs (`git show <commit>:<path>` piped in; runs 3 and 7 needed it; where a hook refuses one, use the Read tool) (`CLAUDE.md`, its
   conventions, and `docs/rules/bash_rules.md`). Every command that may return non-zero ends with `; echo "exit:$?"`;
   large output goes to a file in your scratchpad, read with the Read tool.
4. **A claim that nothing else does X** (no other caller, no consumer, no second copy) is checked over the whole tree
   it answers for: `src/`, and `tools/batch_analyze.cpp` where it concerns a caller (the audit's rule 3, in
   `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2). A hit that rests on such a claim names, in its `text`, the search
   that settled it.
5. **A surprise is a STOP** (#13): where §2's checks do not give what they say, or the code contradicts a premise
   this instruction states, stop, write what you found in the report, make no commit after act 1 but the report's,
   and end. An error in a table is not a surprise: it is corrected until the check script passes.
6. **No table is changed after the freeze commit**, whatever the self-check finds; what it finds goes in the report.
7. **Every number in the report is read at its object** by the tool named beside it (the check script's count line,
   `git rev-parse`, `git hash-object`).
8. **The arm of every hit** is the arm of the code it concerns: the unit (function or type) whose lines hold the
   instance, read from `records/cowork/audit_settling/out/settle_reading_c.csv` (`live`; `legacy-only` for a unit
   settled `exempt`; `unreached`), and `none` for a hit with no code place. These readings of the adjudications
   override the table:
   - the files under `src/composing/analysis/function/` and `src/composing/analysis/chord/chordslicedecoder.h` and
     `.cpp` are reached by no production path: `legacy-only` where the table says `exempt`, otherwise `unreached`;
   - `src/composing/analysis/key/keymodesequence.*`, `src/composing/analysis/section/jointkeydecision.*`,
     `src/composing/analysis/section/localmodulationdetector.*` and `src/composing/analysis/section/cadencekeyanchor.*`
     are `legacy-only`;
   - `detectOnsetSubBoundaries` and `detectBassMovementSubBoundaries` (`engravingbridge/regiontoneprimitives.cpp`,
     with their local types) are `legacy-only`;
   - the joint arm's files (`src/composing/analysis/joint/`) are `live` where the table has no unit for the line.
   A declaration in a header takes the arm of its definition. **A field, a field's default, an include or a
   file-scope constant takes the arm of its readers, whatever the arm of the type or file that holds it:** `live` if
   any reader in a unit that is `live` under this rule reads it, else `legacy-only` if a reader in a `legacy-only`
   unit does, else `unreached`. (Run 1 gave eight hits `live` by a file-wide rule where the code they concern is
   legacy-only; this rule replaces that one.) **The settle table has gaps** (run 2 found a unit missing, and two
   functions marked live only because a local variable elsewhere shares their name): where the table has no unit
   for the code, or its witness is not a real call of it (a name shared by an unrelated function or variable), take
   the arm from the code's callers, traced as rule 4 says, and say so in the hit's `text`. **A traced arm wins over
   every default above**, the joint files' `live` included.
   **What production is, for this portion:** the in-app notation surface at its defaults, and in the batch tool
   `--joint-inference` and the joint diagnostic options (`tools/batch_analyze.cpp` 5215 to 5243), which the
   adjudication's §1 (ruled 2026-12-17, 22:49) counts as production paths. The batch tool's other diagnostic options
   and the tests are not production (reading C, 2026-12-16 11:17). Code reached only by tests is `unreached`.
9. **Words.** Write American English (`neighbor`, `behavior`, `normalized`). Name a function, type or field only after
   reading its declaration, and as the code spells it.

## 2. What you read, and the first checks

**Reads:**
- `CLAUDE.md` and `STATUS.md` (your boot reads), and `CLAUDE.md`'s table "Read when the task touches it" as it
  directs;
- this instruction; `docs/rules/bash_rules.md`; `docs/rules/self_check.md`, all **before act 3**;
- `cowork_audit_protocol.md` lines 1 to 176, and `DEFECT_TYPES.md` whole (a type's row begins `| DT-<n> |`);
- `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2 (the audit's five rules);
- `cowork_spec_code_audit_adjudication_method.md` (the seven classes, for a new hit's proposed class);
- run 1: `tools/audit/specaudit/pass2_portion2/run1/` (its five tables; `catalog.csv`'s REVIEW lines are this run's
  tests) and its report `records/cc/reports/cc_report_audit_pass2_portion2_run1_2026_12_17.md`;
- the blind pass for this batch: `tools/audit/specaudit/portion2/batch8/verdicts.csv` and `findings.csv`, and its
  report `records/cc/reports/cc_report_audit_portion2_batch8_2026_12_17.md`; the other batches' `findings.csv`
  (`batch1/` to `batch9/`) to match a hit to a finding written elsewhere;
- the adjudication: `records/cowork/audit_portion2/adjudication_portion2_2026_12_17.md` and its `.csv`, and the
  rulings log's entries of 2026-12-16, 13:07 and 20:39, and of 2026-12-17, 22:49 and 22:52
  (`records/cowork/rulings/cowork_rulings_log.md`);
- `tools/audit/specaudit/portion2_rows.csv` (the batch's rows) and the specaudit tag tables beside it
  (`tag_table.csv`, `unit_tag_table.csv`, `outside_unit_tag_table.csv`), for DT-19 and DT-21;
- `records/cowork/audit_settling/out/settle_reading_c.csv` (rule 8); `tools/param_manifest.json`, for DT-2;
  `tools/batch_analyze.cpp`, where a claim concerns a caller;
- the specifications, at the statements a hit needs: `cowork_derived_specification_l2_2026_10_10.md`, and beside it
  the L0/L1 and L3 specifications;
- the code: the batch's files (act 3's table), and any other file under `src/` a hit takes you to.

**First checks, in order; any that fails is a STOP:**
1. **This file's banner** records a fresh reader's check (above). Otherwise STOP before any other act.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `951c49d63a8780fde7ff7bb5e0a18d82ba2664cd`, and `git remote -v` shows no push URL
   for `upstream` other than a disabled one.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and
   `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report (this file cannot carry its own hash).
5. `git hash-object` gives these blobs on disk, each in its own call:

   | Path | Blob | State |
   |---|---|---|
   | `records/cowork/progress.md` | `e6c53d17b2cb4b7d97c1959b770c17b56e7a6f0b` | modified |
   | `records/cowork/rulings/cowork_rulings_log.md` | `632493750ed05b65856406719ca159b7f93277ce` | modified |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `e14b28b7ab981dbf19fe5a7444e401e2b226b290` | modified |
   | this instruction | check 4's blob | untracked |

6. `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` list nothing, and
   `git ls-files -- tools/audit/specaudit/pass2_portion2/run9/` and
   `git ls-files -o -- tools/audit/specaudit/pass2_portion2/run9/` list nothing.
7. Make an empty folder in your scratchpad and run
   `python -I records/cowork/audit_portion2/p2_pass2_check.py --repo . --commit HEAD --run 9 --batches 8 --out <that folder>; echo "exit:$?"`:
   it exits 2 (no tables), which shows it runs.

## 3. The acts, in order

### Act 1 — land the waiting records

Stage the paths of check 5's table, each by its own path, and nothing else; `git diff --cached --stat` shows them and
no other file. Commit with the subject `record: the harvest ruling of 2026-12-18 12:04, the plan, the progress file, and the second pass's run 9 dispatch`, push to `origin`, and check that `git rev-parse HEAD` and `git rev-parse origin/master` agree.
Record the commit's hash: it is **the landing commit**.

### Act 2 — read

Read §2's reads; the catalogue and run 1's `catalog.csv` before the batch's rows. Write nothing yet.

### Act 3 — the review, row by row

**The batch's files** (257 rows: literals 104, crosslayer 80, branches 38, fields 19, functions 12, decls 4):

| # | File | Rows |
|---|---|---|
| 1 | `src/composing/analysis/region/harmonicrhythm.h` | 24 |
| 2 | `src/composing/analysis/region/regionanalyzer.cpp` | 26 |
| 3 | `src/composing/analysis/region/regionanalyzer.h` | 5 |
| 4 | `src/composing/analysis/region/sparsechordrefinement.cpp` | 44 |
| 5 | `src/composing/analysis/region/sparsechordrefinement.h` | 3 |
| 6 | `src/composing/analysis/section/cadencekeyanchor.cpp` | 6 |
| 7 | `src/composing/analysis/section/cadencekeyanchor.h` | 2 |
| 8 | `src/composing/analysis/section/jointkeydecision.cpp` | 54 |
| 9 | `src/composing/analysis/section/jointkeydecision.h` | 4 |
| 10 | `src/composing/analysis/section/localmodulationdetector.cpp` | 4 |
| 11 | `src/composing/analysis/section/localmodulationdetector.h` | 1 |
| 12 | `src/composing/analysis/section/sectionanalyzer.cpp` | 19 |
| 13 | `src/composing/analysis/section/sectionanalyzer.h` | 7 |
| 14 | `src/composing/analysis/section/sectionrecordadapter.cpp` | 55 |
| 15 | `src/composing/analysis/section/sectionrecordadapter.h` | 3 |

1. Take each of the batch's 257 rows (its address `<file>:<line>:<kind>:<n>` as in the blind pass's `verdicts.csv`)
   and read it at its code. For each of the ten REVIEW types, ask whether the row shows that type's shape as run 1's
   `catalog.csv` states it. A type whose shape cannot occur in the row's family (for example DT-1, which concerns
   premise rows, on a constant row) is answered by that fact; the report gives, per type, how many rows needed
   reading at the code and how many were answered by family. A row the blind pass sent to another layer (verdict
   `-`, `tag_check` `WRONG:<layer>`) is reviewed too, and counts among the rows checked.
2. Each instance is a hit. A hit about a row carries that row's address; one instance spanning several rows is one
   hit on its first row, naming the others' places in `where`, **unless it changes the verdict of several rows: then
   it is written once per row so changed**, each with that row's address, so that each line of `disagreements.csv`
   names a hit on its own row. An instance in a batch file off every row's line goes in with address `-` and its
   place. **A problem you notice in a batch file is a hit, never only a note in the report**; one in a file another
   batch covers goes in the report, for that batch's run.
   **An instance of a type run 1 classed MECHANICAL** (a copy, DT-3; a stale line anchor, DT-12; a comment the code
   contradicts, DT-27; a field no one reads, DT-5; and the rest of run 1's seven) that run 1's hits do not hold is a
   hit too, under its own type; it has no `catalog.csv` line (the check allows it), and the report lists these
   apart. The adjudication's §4, item 5 files the blind pass's missed comment findings and stale anchors here, in
   every batch.
3. Match each hit against the blind pass's findings (all nine batches) and run 1's hits. One already stated by a
   finding is covered by it. One that repeats a run-1 hit is left out, and the report lists it by run 1's hit number,
   with any verdict change it implies (which then goes in `disagreements.csv` on a hit of this run's own that states
   the change).
4. **DT-21 (the tag):** read each row's tag (`portion2_rows.csv`'s `tag` column) again at the code, against the blind
   pass's `tag_check` in `verdicts.csv`. Where you would
   write another tag, the hit's `text` begins `tag: <the blind pass's value> -> <yours>.`; a tag is not a verdict, so
   it goes in no line of `disagreements.csv`, and the report counts tag disagreements apart. One tag change that
   covers many rows of one mechanism is one hit, naming the rows' range in its `text`. A row the blind pass sent
   to another layer keeps `-` as its verdict; undoing its route is a DT-21 hit, in its `text` only.
5. **A verdict disagreement:** where a hit means the row's verdict should be another word of its family, it goes in
   `disagreements.csv`. A constant is never `UNCLEAR` (the ruling of 2026-12-16, 20:39); a `DEAD` constant that a
   production path reads is `ESTABLISHED` or `UNFIT` (the adjudication's §4, item 2); a constant duplicated
   elsewhere stays `ESTABLISHED` if a fit or a definition fixes it: a copy is a DT-3 hit, not a verdict. A derived
   row the blind pass left `UNCLEAR` takes another word where this review settles it (run 1 moved four that way).

**Owed to this batch by the adjudication:** two items.
   - **The adjudication's §4, item 3:** the blind pass (its run 8) wrote `CONFIRMED` on rows of a non-mixed unit whose code answers to both L2 and L3 (for example the record adapter's spelled root and the bass of each rival), for want of a tag word; the tag vocabulary has `ADD:L3` for this. Where a row's code computes an L3 fact, write a DT-21 hit on that row whose `text` begins `tag: CONFIRMED -> ADD:L3.` (one hit per mechanism, act 3, item 4), and count these in the report apart from the other tag disagreements. The blind pass's report for batch 8 names the rows it marked so.
   - **The §4, item 5 filing** of act 3, item 2 (the blind pass's run 8 listed comments wrongly describing legacy code as live, a function copied verbatim between two files, the 0.8 threshold stored as two constants, and one consumers cell partly wrong, none filed).
   **Run 9 is the pass's last run:** add to the report one line giving the pass's verdict disagreements over all 2,643 rows, read from the nine runs' committed `disagreements.csv` (runs 1 to 8 by `git show`, this run's from your table).

### Act 4 — the three tables, and the check

All three in `tools/audit/specaudit/pass2_portion2/run9/`, UTF-8, comma-separated, one header line, fields with a
comma quoted:

- `catalog.csv` — `dt,kind,rows_checked,hits,script,reason`: one line for each of the ten REVIEW types, `kind`
  `REVIEW`, `rows_checked` `257`, `hits` the number of lines of `hits.csv` with this `dt` (covered and NEW alike),
  `script` `-`, and in `reason` one sentence on what the review found in this batch.
- `hits.csv` — `hit,dt,address,where,text,covered_by,arm,proposed_class`: numbered `H-9-1`, `H-9-2`, … in order.
  `address` is a row of this batch or `-`; `where` is one or more `<path>:<line>` joined by `;`, or `-`. `text` is one
  plain sentence a reader who does not know the code can follow. `covered_by` is the finding or findings that already
  state this instance (`F-1-9;F-9-3`), or `NEW`. `arm` by rule 8. `proposed_class` is `-` for a covered hit; for a NEW
  one, the class of the adjudication method (`1` to `7`), `NOT-ADJUDICABLE`, or `APPARATUS` for a hit about the
  project's own tools or records; such a hit names a place under `src/` or `tools/`, and one whose only place is a
  record or a root document goes in the report, not in the table.
- `disagreements.csv` — `address,pass1_verdict,pass2_verdict,dt,hit`: one line per row whose verdict a hit changes
  (act 3, item 5). `pass1_verdict` as in the blind pass's `verdicts.csv`.

**Before the check, go over your working notes once:** every problem you noted in a batch file is in `hits.csv` (runs
2 to 5 each left some only in the report, because they were found after the freeze). Then run
`python -I records/cowork/audit_portion2/p2_pass2_check.py --repo . --commit HEAD --run 9 --batches 8 --out
tools/audit/specaudit/pass2_portion2/run9 > "<scratchpad>/check.txt" 2>&1; echo "exit:$?"`. Correct every problem it
prints in your tables and run it again, until it exits 0. Its last line is the count line.

### Act 5 — the freeze commit

Commit exactly the three tables. Subject: `audit: the second pass over the second portion, run 9, batch 8 reviewed
against the ten REVIEW types, frozen before the self-check`. Push, and check the refs agree.

## After the freeze commit

### Act 6 — the self-check

Carry out `CLAUDE.md`'s self-check (`docs/rules/self_check.md`) on what this run wrote. **Change no table.** Write what
it finds in the report.

### Act 7 — the report, and its commit

Write `records/cc/reports/cc_report_audit_pass2_portion2_run9_2026_12_18.md`: the start time and the Python version;
each first check's result; the landing commit's and the freeze commit's hashes; per REVIEW type the rows read at the
code, the rows answered by family, and the hits (new and covered); every NEW hit with its proposed class; every verdict
disagreement, and their count over 257 rows (it feeds the audit's error estimate, P6); the tag disagreements, counted
apart; run-1 hits left out as repeats; the owed items and what was found; new problem types proposed; what would go to
open-items rows; the check script's last line, verbatim; the self-check; and what did not happen. Commit the report
alone (subject `report: the audit's second pass over the second portion, run 9, 2026-12-18`), push, and check the
refs. If a STOP ended the run, the report says where, and it is the only commit after act 1 (or the only commit, if
the STOP came before act 1).

### What this run does not do

It counts no branch's fires, runs no build, test or measurement, changes no code, specification, catalogue or record
but those named in §1, writes no open-items row, reviews no row outside batch 8, decides no class (it proposes), and
certifies nothing: the portion's certification waits on the other runs, P4's run and the user.
