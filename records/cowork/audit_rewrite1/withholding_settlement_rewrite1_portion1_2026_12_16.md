# The withholding check of the rewrite's dispatch over the first portion, and how each hit is settled

> Cowork, 2026-12-16, the session started 15:05 on `records/cowork/progress.md` ("Next", item 2), model
> `claude-opus-5-5`, at `refs/heads/master` = `e5d5878502…`. **Algorithm: none.** This record names the earlier
> pass's records, so it is landed only after the rewrite's freeze commit (kept in the project's files until then),
> and the dispatch does not name it.

## The run

`records/cowork/audit_withholding/withholding_check.py` (blob `3a4b9fb0fe…`, as established) on
`records/cc/instructions/cc_instruction_audit_rewrite1_portion1_2026_12_16.md`, at commit `e5d5878502…`, with the
requirements file as amended below (blob `bf668fd463…`). Count line:

`withholding check: required reads 28, freeze marker line 329: ## After the freeze commit, conflicts 132 (read 0,
token 132), pointers 115, review 1, after-freeze 1`

**The dispatch's own text has no conflict.** Its one review row is line 3 (below). The one after-freeze row is
`DEFECT_TYPES.md`, read in the self-check after the freeze commit, as ruled.

## The requirements added for this pass

Five rows: the earlier pass's tables (`tools/audit/specaudit/pass1_portion1/`), its Cowork records
(`records/cowork/audit_pass1/`: its check script, its withholding settlement, the P6 sample record that names its
verdicts), its dispatch, the token `pass1_portion1`, and a review row for "earlier pass". Its report is already
withheld (`records/cc/reports/`), and so is the progress file.

## The 132 token conflicts

Every one is in a required read, and the required reads are those of the earlier dispatch less its check script:
the files read are unchanged between `5e243cbe10` and `e5d5878502` (`git diff --stat` lists only the eight added
files of the earlier pass). The counts by file equal the earlier settlement's groups 1 to 7 and 9 (L0/L1
specification 40; L2 and axis specifications 18; protocol 30; `FRAMEWORK.md` 5; `STATUS.md` 6; roadmap 10; L3
specification 8; the portion's code 15). The earlier settlement's group 8 (the withholding script named in rule 1)
is gone: the rewrite's rule 1 no longer names the script. **Each is settled as the earlier record settles it, with its
declared residues** (`records/cowork/audit_pass1/withholding_settlement_pass1_portion1_2026_12_16.md`).

## The review row

Line 3 tells the pass that an earlier blind pass over the same portion exists, that its sampled error rate passed the
ruled threshold, and that it is not to be read. It names none of its verdicts, findings or rows. It is needed so the
pass knows why the portion is graded again and leaves the earlier tables alone. **Withholds nothing.**

## The writer's own reading for P5

Read whole for suspects in words no pattern matches. New against the earlier dispatch, all method, none naming a row,
a file or a fault in the code:
1. `RULED` added to the premise words, as the user ruled at 15:13, with FACT now covering a definition.
2. The constant family: a default value is judged by its readers; a test is not a production output.
3. The derived family: `SILOED` and `TRAPPED` test who can read the fact; an incomplete fact is a finding beside it.
4. Each reason read against its word before the line is written; the tag decided at the row and alike for rows of
   one function that do the same kind of thing.
5. Act 3: remainder dispositions read from the code around the hit, counts from Grep's count output, no statement
   left `UNCLEAR` for want of a search.

Items 2 to 4 come from the diagnosis of the earlier pass's P6 sample, item 5 from its own self-check. They say how a
word is tested, not where a test fails. A reader of the earlier pass's results could guess that some default values,
some flags and some tags were among its errors; the rewrite cannot, since it is told none of them. **Residue,
declared:** a pass that follows rule 2 will look harder at default values than the earlier one did, which is the
purpose.

## The check script

`records/cowork/audit_rewrite1/rewrite1_check.py` (blob `4c5d9037bf…`) is the earlier check with one word added
(`RULED`) and its names changed. On made-up tables at `e5d5878502`: a valid set (every premise RULED) passes, `rows
293 of 293, … problems 0`; a set with seven planted errors (a word not of its family twice, a missing row, a
disagreement with no finding, a LOCATED with no place, a search that does not reconcile, an unnamed finding) gives
eight problems, every planted error caught; an empty folder exits 2.

## The fresh reader's findings, and what was done

A fresh reader (a subagent given the dispatch, the check script with its made-up tables, this record, the
requirements, the script's output, and the earlier pass's dispatch, settlement, tables and sample record) reproduced
the withholding output byte for byte and the check script's results, and found no verdict or finding of the earlier
pass in the dispatch or a mandatory read. **Of the first kind, all corrected:** the check script's blob was a
placeholder (now `4c5d9037bf…`); `RULED` was narrower than the ruling (now a specification statement or a ruling
stated in a read of §2, such as a charter); `RULED` and FACT's definition ground conflict on their face with P2 and
principle 17 (a) (now the dispatch says the ruling extends them for this pass); the five rules were abridged while
said to be whole (now given as ruled, less rule 1's sentence on the writer's tooling); the new method guidance was
not marked as the writer's reading (now marked, five places). **Residue, declared (the reader's judgement, accepted):**
the default-value rule, the who-can-read rule and the alike-tags rule map one to one onto the earlier sample's
disagreements, and so steer the rewrite's attention to those kinds of row; they name no row, and the rewrite is not
measured on rediscovering them. **Run hazards, acted on:** an untracked file under `src/` would enter every count
(first check 3 now asks `git ls-files -o --exclude-standard -- src/` to be empty); the earlier pass's records must
stay uncommitted until the rewrite's freeze commit, or first check 1 STOPs (the progress file says so). **Recorded:**
the rewrite writes the write-back `CHARTER` finding again; it replaces the earlier pass's, which the rewrite
supersedes whole. **Of the second kind, corrected:** "§4" for the self-check (act 6); the order seed's method
stated; the report's commit is act 8.
