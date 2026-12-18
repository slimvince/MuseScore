# CC instruction — the audit's inventory gap: land the generator's fix, list the header rows it missed, and audit the 86 of them that belong to the first two portions (verdicts, then the catalogue), then the freeze commit

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** The user ruled on 2026-12-18 at 12:31 ("as
> recommended", question 4 of the second pass's adjudication) that one small run fixes the inventory generator and
> audits the rows it missed, before the second portion's P4. The Cowork side wrote the fix and reconciled it against a
> compiler; this run lands it, lists the rows, and audits the first two portions' share of them. **It is not blind:**
> you read the blind passes' tables, the adjudications and the catalogue. **Use no subagent:** every verdict and every
> finding is written by this session.
>
> **Checked before release by the writer:** `gap_rows.py` was run on a clone at `af59513131` with the fixed generator
> in place and gave the expected output of act 2 byte for byte, and its row list's blob; with the first version in
> place its reconciliation fails, as it should. `gap_check.py` was run on made-up tables for both batches, one valid
> set (0 problems) and one with planted errors (each found), and on an empty folder (exit 2).
>
> **Fresh reader's check:** RECORDED, 2026-12-18. A fresh reader checked every path, the blob table, act 3's counts,
> the cited sections and the scripts (it ran `gap_rows.py` on an extract of `af59513131`, also with every header in
> CRLF: same output and blob), and found three points of the first kind (two blobs swapped in check 5; the expected
> output's line count; batch 1's rule for a row answering to L2, which the check script routes away), all corrected,
> with three wording points (act 4's finding rules, rule 3's scripts, this line), all taken.

## 0. What this run does, in plain words

The audit's inventory (`tools/audit/gen_inventory.py`) lists every field and function declaration of a header as a
row. Its scan missed several forms, among them MuseScore's own style of a class whose opening brace is on the line
after its name, so some rows were never audited. The second pass over the second portion found it (its hits H-2-61 and
H-3-40, and run 4's self-check). The Cowork side fixed the scan (`extract_fields_and_decls`) and checked it against a
compiler's list of the members and declarations of the 68 headers involved: the fixed scan lists every field
statement the compiler lists (1,218) and every declaration, two defaulted destructors aside. Its record is the
adjudication's §5 (`records/cowork/audit_portion2/pass2_adjudication_portion2_2026_12_18.md`).

`records/cowork/audit_portion2/scripts/gap_rows.py` compares the first version's scan (read from git at
`6160c788ce`) with the fixed one, places each missing row in its portion as the row lists were cut, drops rows in
code the settling step exempted, and checks that the generator on disk is the fixed one. It finds **21 rows of the
first portion (L0/L1; batch `1`), 65 of the second (L2; batch `2`) and 273 of later portions (batch `-`)**. This run
gives the 86 rows of batches 1 and 2 a verdict each, in the blind pass's form, then reviews them against the
catalogue. The 273 are left for their portions; the inventory's other outputs are regenerated at portion 3's opening.

**This instruction's path** is `records/cc/instructions/cc_instruction_audit_gap_rows_2026_12_18.md`.

## 1. Rules for every act

1. **Nothing in the repository is changed** but: the files act 1 lands (as they are on disk, never edited); the row
   list of act 2 (`tools/audit/specaudit/gap_rows.csv`, written by the script); the four tables of act 5, new, in
   `tools/audit/specaudit/gap/batch1/` and `tools/audit/specaudit/gap/batch2/`; and the report. No source file, test,
   golden, specification or other record or tool is edited, and the inventory's committed outputs are not
   regenerated. `STATUS.md` is not updated. No open-items row and no decisions-register entry is written: what would
   go to a row goes in the report. `DEFECT_TYPES.md` is edited only by act 1's landing.
2. **Never stage** `tools/audit/claude_md_finer_archive.json` (modified, not yours), nor any path that is modified or
   untracked when you start and is not named in act 1 or act 2. Stage each file by its own path; never `git add -A`
   or a folder.
3. **The working-tree read rule.** Read files with the Read and Grep tools, not with shell text utilities; the shell
   is for `git`, for `python` on the scripts this instruction names, and for `python -c` on the tables you wrote and, read only, on
   committed tables (`git show <commit>:<path>` piped in; where a hook refuses one, use the Read tool) (`CLAUDE.md`,
   its conventions, and `docs/rules/bash_rules.md`). Every command that may return non-zero ends with
   `; echo "exit:$?"`; large output goes to a file in your scratchpad, read with the Read tool.
4. **A claim that nothing else does X** (no other reader, no other writer, no second copy) is checked over the whole
   tree it answers for: `src/`, and `tools/batch_analyze.cpp` where it concerns a caller (the audit's rule 3, in
   `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2). A row's `consumers` cell names the search that settled it.
5. **A surprise is a STOP** (#13): where §2's checks or act 2's output do not give what they say, or the code
   contradicts a premise this instruction states, stop, write what you found in the report, make no commit after
   act 1 but the report's, and end. An error in a table is not a surprise: it is corrected until the check passes.
6. **No table is changed after the freeze commit**, whatever the self-check finds; what it finds goes in the report.
7. **Every number in the report is read at its object** by the tool named beside it (a script's output line,
   `git rev-parse`, `git hash-object`).
8. **Who counts as a reader, and the arm.** Production is the in-app notation surface at its defaults, and in the
   batch tool `--joint-inference` and the joint diagnostic options (`tools/batch_analyze.cpp` 5215 to 5243), which the
   second portion's adjudication §1 (ruled 2026-12-17, 22:49) counts as production; the batch tool's other diagnostic
   options and the tests are not (reading C, 2026-12-16 11:17). The legacy arm is the code that runs only when
   `useJointNotationRecord` is false, or only on the batch tool's default pipeline. A field takes the arm of its
   readers; a declaration the arm of its definition. Code reached only by tests is unreached. The row list's
   `settled` column is the settling step's reading, `file-scope` where no unit holds the line: a row's own trace
   at the code wins over it, and the reason says so.
9. **Words.** Write American English (`neighbor`, `behavior`, `normalized`). Name a function, type or field only after
   reading its declaration, and as the code spells it.

## 2. What you read, and the first checks

**Reads:**
- `CLAUDE.md` and `STATUS.md` (your boot reads), and `CLAUDE.md`'s table "Read when the task touches it" as it
  directs;
- this instruction; `docs/rules/bash_rules.md`; `docs/rules/self_check.md`, all **before act 3**;
- `cowork_audit_protocol.md` lines 1 to 176; `PHASE_CONSTRAINTS_AND_STOP_RULES.md` §2.2;
  `cowork_spec_code_audit_adjudication_method.md`;
- `DEFECT_TYPES.md` whole, **after act 1** (act 1 lands DT-28 to DT-31);
- the verdict rules: act 2 of `records/cc/instructions/cc_instruction_audit_portion2_batch8_2026_12_17.md` (its
  sections "What each row is compared with", "The rubric (P2)", the verdict table, "What the words mean", "The tag",
  "A disagreement", "Who counts as a reader", "Three clarifications", "Names and spelling", and the last paragraph),
  and act 4 of the same file for the tables' form; for batch 1, the same rules with L0/L1 in place of L2 (§3, act 3);
- the second portion's adjudications (`records/cowork/audit_portion2/adjudication_portion2_2026_12_17.md` and
  `pass2_adjudication_portion2_2026_12_18.md`, the latter after act 1) and the first portion's
  (`records/cowork/audit_rewrite1/adjudication_rewrite1_portion1_2026_12_16.md`); the rulings log's entries of
  2026-12-16, 11:17, 13:07, 15:13 and 20:39, 2026-12-17, 22:49, and 2026-12-18, 12:31
  (`records/cowork/rulings/cowork_rulings_log.md`, after act 1);
- the second pass's run 1 `catalog.csv` (`tools/audit/specaudit/pass2_portion2/run1/`), whose REVIEW and MECHANICAL
  lines state each type's shape;
- the row lists `tools/audit/specaudit/portion1_rows.csv` and `portion2_rows.csv`, and the blind passes' tables
  (`tools/audit/specaudit/rewrite1_portion1/` for the first portion; `tools/audit/specaudit/portion2/batch1/` to `batch9/` for
  the second), to give a missed row the same answer as its unit's listed rows where the code is the same;
- `records/cowork/audit_settling/out/settle_reading_c.csv`; `tools/batch_analyze.cpp` where a claim concerns a caller;
- the specifications at the statements a row needs: `cowork_derived_specification_l0_l1_2026_09_03.md` (batch 1) and
  `cowork_derived_specification_l2_2026_10_10.md` (batch 2), the L3 specification beside them where a row answers to
  L3; `FRAMEWORK.md` §5 (the charters);
- the code: the rows' files (act 3's tables), and any other file under `src/` a verdict takes you to.

**First checks, in order; any that fails is a STOP:**
1. **This file's banner** records a fresh reader's check (above). Otherwise STOP before any other act.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `af59513131564db118cca1f0bbebe84c4d5f2ac2`, and
   `git remote -v` shows no push URL for `upstream` other than a disabled one.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and
   `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report (this file cannot carry its own hash).
5. `git hash-object` gives these blobs on disk, each in its own call:

   | Path | Blob | State |
   |---|---|---|
   | `records/cowork/progress.md` | `0fc89ce63831eb5eedbea72ecd8852e0e36cde7a` | modified |
   | `records/cowork/rulings/cowork_rulings_log.md` | `bcf2f5cbddd644ad5f35cca785429a1f63b3fde2` | modified |
   | `DEFECT_TYPES.md` | `6543fee212d11139b5c91efb9cd7f566586454ce` | modified |
   | `tools/audit/gen_inventory.py` | `2a2ae8a5ee36be7f2e08799901e3940dc085d658` | modified |
   | `records/cowork/audit_portion2/pass2_adjudication_portion2_2026_12_18.md` | `bf0bd0ea468274a8094508eeeb60eec1169a939e` | untracked |
   | `records/cowork/audit_portion2/pass2_adjudication_portion2_2026_12_18.csv` | `5968572712fd3d66627fc054858aabe32f39a351` | untracked |
   | `records/cowork/audit_portion2/scripts/gap_rows.py` | `0b22f0a8474e969ff2eee87ac2661b817d1c45ff` | untracked |
   | `records/cowork/audit_portion2/gap_check.py` | `780e43e088a31363b879b4cc5119ff623bff969c` | untracked |
   | `records/cowork/audit_portion2/expected_gap_rows_stdout_2026_12_18.txt` | `045d62f085f60d69eef8c9be29f52ad7a0787476` | untracked |
   | this instruction | check 4's blob | untracked |

6. `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` list nothing;
   `git ls-files -- tools/audit/specaudit/gap_rows.csv tools/audit/specaudit/gap/` and
   `git ls-files -o -- tools/audit/specaudit/gap_rows.csv tools/audit/specaudit/gap/` list nothing.
7. Make an empty folder in your scratchpad and run
   `python -I records/cowork/audit_portion2/gap_check.py --repo . --commit HEAD --batch 1 --out <that folder>; echo "exit:$?"`:
   it exits 2 (no row list at HEAD, no tables), which shows it runs.

## 3. The acts, in order

### Act 1 — land the waiting records and the generator's fix

Stage the paths of check 5's table, each by its own path, and nothing else; `git diff --cached --stat` shows them and
no other file. Commit with the subject `record: the ruling of 2026-12-18 12:31 on the second pass's adjudication, DT-28 to DT-31, the inventory generator's fix (header fields and declarations), and the gap run's dispatch`,
push to `origin`, and check that `git rev-parse HEAD` and `git rev-parse origin/master` agree. Record the commit's hash:
it is **the landing commit**.

### Act 2 — the row list

Run, from the repository's root,
`python -I records/cowork/audit_portion2/scripts/gap_rows.py tools/audit/specaudit/gap_rows.csv > "<scratchpad>/gap_rows_out.txt" 2>&1; echo "exit:$?"`.
It exits 0, its output is the three lines of `records/cowork/audit_portion2/expected_gap_rows_stdout_2026_12_18.txt`
line for line (compare with the Read tool; line endings aside), and `git hash-object tools/audit/specaudit/gap_rows.csv`
gives `b3ce8e6b18b6722fa62f7a69b8ca1a00bc978916`. Anything else is a STOP. Commit the row list alone (subject
`audit: the header rows the inventory's first version missed, listed by gap_rows.py`), push, and check the refs: this
is **the row-list commit**. Then run check 7's command again with `--commit HEAD`: it now exits 2 for want of tables
only (its message names the missing `verdicts.csv`).

### Act 3 — a verdict for every row of batches 1 and 2

The rows are `gap_rows.csv`'s lines with `batch` `1` (21) and `2` (65); the row's address is
`<file>:<line>:<kind>:<n>`, from its columns.

**Batch 1** (the first portion's rows; fields 16, declarations 5; tags `L0` 16, `L1` 3, `mixed` 2):

| File | Rows |
|---|---|
| `src/composing/analysis/notemodel/note_model.h` | 16 |
| `src/composing/analysis/scoreharvest/metricweights.h` | 2 |
| `src/composing/analysis/joint/jointdecoder.h` | 1 |
| `src/composing/analysis/joint/jointfactadapter.h` | 1 |
| `src/composing/analysis/section/sectionrecordadapter.h` | 1 |

**Batch 2** (the second portion's rows; fields 38, declarations 27; all tagged `L2`):

| File | Rows |
|---|---|
| `src/composing/analysis/joint/jointadapter.h` | 16 |
| `src/composing/analysis/joint/jointtables.h` | 16 |
| `src/composing/analysis/joint/jointdecoder.h` | 6 |
| `src/composing/analysis/joint/labelclass.h` | 6 |
| `src/composing/analysis/function/forwardoverride.h` | 5 |
| `src/composing/analysis/engravingbridge/regiontonecollector.h` | 4 |
| `src/composing/analysis/types/analysistypes.h` | 4 |
| `src/composing/analysis/function/functionresolver.h` | 3 |
| `src/composing/analysis/section/sectionrecordadapter.h` | 2 |
| `src/composing/analysis/joint/jointprimitives.h` | 1 |
| `src/composing/analysis/region/harmonicrhythm.h` | 1 |
| `src/composing/analysis/region/sparsechordrefinement.h` | 1 |

For every row, apply the verdict rules §2 names (the batch-8 instruction's act 2): the four answers, the family's word
(`fields` derived, `decls` code), the tag check, a finding for every disagreement or absence. **Batch 2's rows** are
compared as that act says for L2. **Batch 1's rows** are compared with the charters of `FRAMEWORK.md` §5 for L0 and L1
and the statements of the L0/L1 specification that bear on them, and a `mixed` row with every charter in its
`charters` column. A row tagged `L0` whose code answers to `L1`, or the reverse, keeps its verdict (its tag check
`WRONG:L1` or `WRONG:L0`, with a finding of kind `TAG`). A row whose code answers to a layer outside L0 and L1 (L2
among them) takes that `WRONG:<layer>` with a finding of kind `TAG`, verdict `-` and disagreement `NONE`: it goes to
that layer's portion, as the batch-8 rule says.
Where a missed row belongs to a unit whose other rows the blind pass judged (the row lists and the tables §2 names),
give it the same answer where the code is the same, and say so in the reason; where your answer differs, the reason
says why. Append each file's lines as soon as they are done, so that nothing is lost if the session's context is
compacted; after a compaction, re-read this instruction's §1 to §3 and go on from the first row that has no line.

### Act 4 — the catalogue, over the same 86 rows

Take each of the 86 rows again and, for each type of `DEFECT_TYPES.md` that run 1's `catalog.csv` classes `REVIEW` or
`MECHANICAL`, and for DT-28 to DT-31, ask whether the row's code shows that type's shape. An instance is a finding of
the table of its batch: kind `DISAGREEMENT` (with its class), `ABSENT` or `TAG` as fits; its `text` **begins
`DT-<n>: `**. A finding the verdicts of act 3 already state is not written twice: add `DT-<n>: ` to the front of its
text instead. Each such finding is named in its row's `finding` cell (several joined by `;`); one of kind
`DISAGREEMENT` sets the row's `disagreement` to its class where that is `NONE`, and where the row already carries
another class it keeps the class of its first finding and the report lists the row. A finding of kind `ABSENT` also
carries a class in `five_way`. An instance that fits two types is one finding, its text naming both
(`DT-<n>, DT-<m>: `). The report gives, per type, the rows read at the code and the findings.

### Act 5 — the four tables, and the check

`tools/audit/specaudit/gap/batch1/verdicts.csv` and `findings.csv`, and the same two in `gap/batch2/`, UTF-8,
comma-separated, one header line, fields with a comma quoted, in the blind pass's form:
- `verdicts.csv` — `address,unit,kind,family,verdict,tag_check,compared,assumes,publishes,consumers,edges,reason,disagreement,finding`;
  `unit` is the row's file.
- `findings.csv` — `finding,kind,five_way,where,text`, numbered `G-1-1`, `G-1-2`, … in batch 1 and `G-2-1`, … in
  batch 2.

**Before the check, go over your working notes once:** every problem you noted at these rows' code is a finding. Then
run, for each batch,
`python -I records/cowork/audit_portion2/gap_check.py --repo . --commit HEAD --batch <1 or 2> --out tools/audit/specaudit/gap/batch<1 or 2> > "<scratchpad>/check<1 or 2>.txt" 2>&1; echo "exit:$?"`.
Correct every problem it prints and run it again, until both exit 0. Each last line is a count line.

### Act 6 — the freeze commit

Commit exactly the four tables. Subject: `audit: the inventory gap's 86 rows of the first two portions, verdicts and
the catalogue, frozen before the self-check`. Push, and check the refs agree.

## After the freeze commit

### Act 7 — the self-check

Carry out `CLAUDE.md`'s self-check (`docs/rules/self_check.md`) on what this run wrote. **Change no table.** Write what
it finds in the report.

### Act 8 — the report, and its commit

Write `records/cc/reports/cc_report_audit_gap_rows_2026_12_18.md`: the start time and the Python version; each first
check's result; act 2's output verbatim and the row list's blob; the landing, row-list and freeze commits' hashes; per
batch, the counts of each verdict and tag check; every finding, grouped DISAGREEMENT, ABSENT, TAG and by catalogue
type; every row whose answer differs from its unit's listed rows, and why; what would go to open-items rows; both
check lines, verbatim; the self-check; and what did not happen. Commit the report alone (subject `report: the audit's
inventory gap run, 2026-12-18`), push, and check the refs. If a STOP ended the run, the report says where, and it is
the only commit after the last one made.

### What this run does not do

It audits none of the 273 rows of later portions, regenerates none of the inventory's outputs, counts no branch's
fires, runs no build, test or measurement, changes no code or specification, writes no open-items row, decides no
class (it proposes), and certifies nothing: the second portion's certification waits on P4's run and the user.
