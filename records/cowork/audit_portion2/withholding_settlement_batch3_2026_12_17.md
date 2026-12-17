# The withholding check of the second portion's run 3 (batch 3), and how each hit is settled

> Cowork, 2026-12-17, the session started 07:14, model `claude-opus-5-5`, at `refs/heads/master` = `f052af463a…`.
> **Algorithm: none.** Landed by run 4's last act, after run 3's freeze; the dispatch does not name it.

## The run

`withholding_check.py` on `records/cc/instructions/cc_instruction_audit_portion2_batch3_2026_12_17.md` at
`f052af463a`, requirements unchanged since run 1 (blob `2494905981…`, now in git). Count line:

`withholding check: required reads 20, freeze marker line 339: ## After the freeze commit, conflicts 139 (read 0,
token 139), pointers 113, review 3, after-freeze 2`

**The dispatch's own text has no conflict.** After-freeze: `DEFECT_TYPES.md` (the self-check) and the progress file
(act 7, landed unread).

## The 139 token conflicts

132 in the specifications, protocol, roadmap, `FRAMEWORK.md` and `STATUS.md`: **settled as in run 1.** 7 in the
batch's code (open-items ids in comments of `jointdecoder.cpp`, `jointdecoder.h` and `jointnotationrecord.h`): the
code is what the pass audits, and it opens no record they name. **Residue, declared:** the comments' own words.

## The three review rows

Lines 25 and 126 as in runs 1 and 2. Line 33 says two of the batch's files also hold first-portion rows, which are
not this run's: it names no row, verdict or finding, and keeps the pass from writing verdicts outside its batch.
**Withholds nothing.** The 3 rows the first portion's tag check moved to L2 are in this batch; that they were moved
is the residue run 1's settlement declared.

## The writer's own reading for P5

New against run 2: first check 6 uses `git ls-files` instead of a folder listing (run 2's check touched `tools/`).
Nothing else changed but the batch's facts and its seed (1703).

## The fresh reader's findings, and what was done

A fresh reader checked the dispatch against run 2's, the row list, the check script and the clone, and confirmed the
batch facts, the unit order, the first checks and act 7. **Of the first kind, corrected:** a row moved from the first
portion whose code answers to L1 after all had no form the check script accepts (now `WRONG:L1`, verdict `-`, with a
TAG finding); first check 6's `git ls-files -o` warns on a missing folder (now said to be expected). No leak found.
