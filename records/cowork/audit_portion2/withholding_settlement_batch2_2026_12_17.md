# The withholding check of the second portion's run 2 (batch 2), and how each hit is settled

> Cowork, 2026-12-17, the session started 07:14, model `claude-opus-5-5`, at `refs/heads/master` = `cbc28200f4…`.
> **Algorithm: none.** Landed after run 2's freeze commit (by run 3's last act); the dispatch does not name it.

## The run

`records/cowork/audit_withholding/withholding_check.py` on
`records/cc/instructions/cc_instruction_audit_portion2_batch2_2026_12_17.md` at `cbc28200f4`, with the requirements
as amended for run 1 (no new row). Count line:

`withholding check: required reads 25, freeze marker line 356: ## After the freeze commit, conflicts 155 (read 0,
token 155), pointers 113, review 2, after-freeze 3`

**The dispatch's own text has no conflict.** The three after-freeze rows are `DEFECT_TYPES.md` (the self-check, as
ruled) and the rulings log and progress file, which act 7 lands unread after the report.

## The 155 token conflicts

All in required reads. 132 are the same files and counts that run 1's settlement settled (specifications, protocol,
roadmap, `FRAMEWORK.md`, `STATUS.md`); **settled as there.** The other 23 are in the batch's code:
`jointembeddedartifacts.cpp` (19: open-items ids and `dcml_parser` inside the embedded fit artifacts' provenance
strings, lines 50 to 128), `jointembeddedartifacts.h` (2), `jointprimitives.h` (1) and `labelclass.h` (1), ids in
comments. The code is what the pass audits; it opens no record an id names. **Residue, declared:** the embedded
provenance text, including one sentence on a substrate repair the fit expects, is read as the code's own claim.

## The two review rows

Lines 25 and 128, as in run 1. **Withholds nothing.**

## The writer's own reading for P5

New against run 1, all method, drawn from run 1's report and self-check, naming no row of this batch: who counts as a
reader (production, the legacy arm and the batch tool's other options, given as the settling step defines them, so
the pass opens nothing under `tools/`), with the reason prefixes `legacy arm only:` and `tests and diagnostics only:`
(the scope ruling of 2026-12-16, 09:05, question 1, and the settling ruling of 11:17); identifiers read at the code
before they are written; American English; a contradicted comment is a finding wherever met under `src/` (kind DISAGREEMENT, class CODE-WRONG). **Residue,
declared:** that rule is near the catalogue's wrong-arm comment type, which the pass does not see; it is stated in
general terms and names no type. The landing moved after
the report (act 7), because a landing before the freeze would make withheld files required reads.
**Residue, declared:** the legacy-arm rule tells the pass that such rows exist in the portion, which the scope ruling
already says.

## The fresh reader's findings, and what was done

A fresh reader checked the dispatch against run 1's, the row list, the check script, the rulings and the code, and
confirmed the batch facts, the unit order and the first checks. **Of the first kind, corrected:** the legacy-arm rule
asked for a trace into `tools/`, which §2 bars (now the facts are given in the dispatch, and the batch tool is named
without its path so it is not a required read); its definition of the legacy arm was wider than the settling step's
(now the bridges' flag-false branches and the batch tool's default pipeline only, the joint diagnostic options
production, the others treated as tests); a contradicted comment had no finding kind (now DISAGREEMENT, CODE-WRONG);
act 7's blob checks had no home in the record (now in the report). **Of the second kind:** "holds for deletion"
corrected to "leaves out of the audit"; a legacy-only row read as a sign the settling step missed it.
