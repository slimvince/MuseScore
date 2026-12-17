# The withholding check of the second portion's run 4 (batch 4), and how each hit is settled

> Cowork, 2026-12-17, the session started 07:14, model `claude-opus-5-5`, at `refs/heads/master` = `eb5d191884…`.
> **Algorithm: none.** Landed by run 5's last act, after run 4's freeze; the dispatch does not name it.

## The run

`withholding_check.py` on `records/cc/instructions/cc_instruction_audit_portion2_batch4_2026_12_17.md` at
`eb5d191884`, requirements unchanged (blob `2494905981…`). Count line:

`withholding check: required reads 23, freeze marker line 320: ## After the freeze commit, conflicts 134 (read 0,
token 134), pointers 115, review 2, after-freeze 2`

**The dispatch's own text has no conflict.** After-freeze: `DEFECT_TYPES.md` (the self-check) and the progress file
(act 7, landed unread).

## The 134 token conflicts

132 in the specifications, protocol, roadmap, `FRAMEWORK.md` and `STATUS.md`: **settled as in run 1.** 2 in the
batch's code (`modepriorpresets.cpp:145`, `modepriorpresets.h:89`, an open-items id in a comment): the code's own
claim; the pass opens no record. **Withholds nothing beyond the declared residue.**

## The two review rows

Lines 25 and 123, as in runs 1 to 3. **Withholds nothing.**

## The writer's own reading for P5

New against run 3, all method, from run 3's report and check: a constant read on a production path is not DEAD even
when its weight is zero; a row whose only finding is ABSENT takes `NONE` in the disagreement column (run 3's first
check run failed on it); a mixed row whose code answers to one of its own charters is CONFIRMED (run 3 read the rule
the other way on 11 rows, which goes to adjudication). None names a row of this batch, which has no mixed row.

## The fresh reader's findings, and what was done

A fresh reader checked the dispatch against run 3's, the row list, the check script and the clone, and confirmed
the batch facts, the unit order, the first checks and act 7. Nothing of the first kind; three wording points corrected
(an unfixed zero-weighted constant is UNFIT; CONFIRMED only with no layer outside a row's charters; NONE where no
DISAGREEMENT finding is named).
