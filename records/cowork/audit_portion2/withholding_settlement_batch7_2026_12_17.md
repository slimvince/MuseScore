# The withholding check of the second portion's run 7 (batch 7), and how each hit is settled

> Cowork, 2026-12-17, the session started 07:14, model `claude-opus-5-5`, at `refs/heads/master` = `d8d670fa1e…`.
> **Algorithm: none.** Landed by run 8's last act, after run 7's freeze; the dispatch does not name it.

## The run

`withholding_check.py` on `records/cc/instructions/cc_instruction_audit_portion2_batch7_2026_12_17.md` at
`d8d670fa1e`, requirements unchanged (blob `2494905981…`). Count line:

`withholding check: required reads 26, freeze marker line 340: ## After the freeze commit, conflicts 137 (read 0,
token 137), pointers 118, review 2, after-freeze 2`

**The dispatch's own text has no conflict.** After-freeze: `DEFECT_TYPES.md` (the self-check) and the progress file.

## The 137 token conflicts

132 in the specifications, protocol, roadmap, `FRAMEWORK.md` and `STATUS.md`: **settled as in run 1.** 5 in the
batch's code: open-items ids (OI-194, OI-204) in comments of `notationcomposingbridge.cpp`. The code's own claims;
the pass opens no record they name.

## The two review rows

Lines 29 and 132, as before. **Withholds nothing.**

## The writer's own reading for P5

New against run 6: a paragraph on the `outside` part's 36 rows (units in files outside the settling step's file
table, tagged by unit) and on kind `unit` (one row for a whole unit; the code family's verdict for the unit as a
whole). Method only.

## Run 6's note on the row list

Run 6 reported `collectionMask` (`analysisutils.h:103`) missing from the row list. Checked against the settling
step's output: its 17 rows are all exempt, reached only through the batch tool's legacy key decision
(`settle_reading_c.csv` line 7). **The row list is right**, as with run 5's note.

## The fresh reader's findings, and what was done

A fresh reader checked the dispatch against run 6's, the row list, the check script (run on a made-up 213-row
table: kind `unit` and the `outside` part pass) and the clone. One point of the first kind: the new paragraph said a
`unit` row's unit has no finer rows, false for four of the seven; corrected (the `unit` row judges the whole unit,
finer rows keep their own lines). Also corrected: the legacy-arm rule now names the code family's word
(`SURVIVES` unless the retirement map names it), and the `outside` part is said not to mean `WRONG:outside` by
itself. Left as is: write-back has no portion of its own (run 5 sent rows there without trouble; the adjudication
routes them).
