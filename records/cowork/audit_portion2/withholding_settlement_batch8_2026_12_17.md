# The withholding check of the second portion's run 8 (batch 8), and how each hit is settled

> Cowork, 2026-12-17, the session started 07:14, model `claude-opus-5-5`, at `refs/heads/master` = `f7a0ac5150…`.
> **Algorithm: none.** Landed by run 9's last act, after run 8's freeze; the dispatch does not name it.

## The run

`withholding_check.py` on `records/cc/instructions/cc_instruction_audit_portion2_batch8_2026_12_17.md` at
`f7a0ac5150`, requirements unchanged (blob `2494905981…`). Count line:

`withholding check: required reads 30, freeze marker line 339: ## After the freeze commit, conflicts 149 (read 0,
token 149), pointers 115, review 2, after-freeze 2`

**The dispatch's own text has no conflict.** After-freeze: `DEFECT_TYPES.md` (the self-check) and the progress file.

## The 149 token conflicts

132 in the specifications, protocol, roadmap, `FRAMEWORK.md` and `STATUS.md`: **settled as in run 1.** 17 in the
batch's code: open-items ids in comments of `regionanalyzer.cpp`, `regionanalyzer.h`, `sparsechordrefinement.cpp`,
`sectionanalyzer.cpp`, `sectionanalyzer.h`, `sectionrecordadapter.cpp` and `sectionrecordadapter.h`. The code's own
claims; the pass opens no record they name.

## The two review rows

Lines 29 and 132, as before. **Withholds nothing.**

## The writer's own reading for P5

Against run 7: the paragraph on the `outside` part and kind `unit` is dropped (batch 8 has neither); the legacy-arm
rule keeps the code family's word. Method only.

## Run 7's note on its reads

Run 7 reported one Grep over the L3 specification that returned every statement heading. That specification is a
required read of the dispatch (§2, for the L3 charter of `mixed` rows); reading its headings withholds nothing.
**No breach**; noted for the adjudication with run 7's other self-check points.

## The fresh reader's findings, and what was done

A fresh reader checked the dispatch against run 7's, the row list, the check script and the clone: nothing of the
first kind; one wording point corrected ("the last of the batch runs"). Three others left as they are (generic
mentions of `unit`; no finding kind for legacy code the settling step missed, as in runs 1 to 7; a reminder on
`RETIRES(R3)`, which the rubric already ties to the roadmap's lines).
