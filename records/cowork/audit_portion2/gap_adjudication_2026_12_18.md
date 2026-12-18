# The Cowork side's adjudication of the inventory gap run, 2026-12-18

> Cowork, Opus (`claude-opus-5-5`). The run: landing `439ef920fa`, row list `032b32bf4b` (blob `b3ce8e6b…`), freeze
> `aeecd6f95b`, report `80119c39dd`. Both form checks re-run on a clone at the freeze commit with the landed
> `gap_check.py`: `gap batch 1 check: rows 21 of 21, … findings 18, problems 0` and `gap batch 2 check: rows 65 of 65,
> … findings 37, problems 0`, matching the run's. Nothing here edits a frozen table. Every route below follows a
> route already ruled (the first portion's adjudication, ruled 2026-12-16 16:35; the second portion's, ruled
> 2026-12-17 22:49; its second pass's, ruled 2026-12-18 12:31), so no new question is put to the user.

## 1. The verdicts

Batch 1 (21 rows): PUBLISHED 15, SURVIVES 5, DUPLICATED 1; tag checks CONFIRMED 8, WRONG:L1 12, WRONG:L0 1. Batch 2
(65 rows): PUBLISHED 32, SURVIVES 25, UNCLEAR 4, RETIRES(R6) 2, DUPLICATED 1, `-` 1; tag checks CONFIRMED 62, ADD:L3
2, WRONG:measurement 1. The 86 rows were not in the P6 sample of 120 (drawn before they were listed); they are 3% of
the two portions' rows, reviewed against the catalogue in the same run, and no sample is drawn for them.

## 2. The 55 findings

**Covered (46): routed with the finding or hit they restate.** G-1-2, G-1-4 to G-1-7, G-1-10, G-1-12 to G-1-18 (the
first portion's F-2, F-8, F-16, F-17, F-22, F-26, F-29, F-32 to F-35, F-38, F-39 and its second pass's H-34, H-35,
H-87; the second portion's F-8-1 and F-8-4 and H-9-8); G-2-1 to G-2-22, G-2-24 to G-2-28, G-2-30 to G-2-33, G-2-35,
G-2-37 (the second portion's findings and hits each names). G-1-18's back-edge is already in the fix plan's
layering item (the first portion's adjudication §3, point 3). A restatement at a declaration or a field changes no
route.

**New (5):**
- **G-1-11, class 1, the fix plan (L1 facts):** the joint note record carries one note's pitch class twice, the
  emission from the sounding pitch and the spelling term from the written spelling; on a part shown transposed the
  two disagree for the same note (DT-28). Joins F-2 (the concert spelling) in the fix plan's L1 item.
- **G-1-9, class 1, comment (group E):** a comment names two callers of the pedal index that do not exist (DT-12).
- **G-2-23, class 1, comment (group E):** a comment claims an exact identity with a computation that no longer exists
  (DT-31, DT-12).
- **G-1-3, class 6, no fix:** the selection span's promise is borne out by no code; reached only by legacy and
  unreached code.
- **G-2-36, class 6, no fix:** three copies of four sentinel values, legacy only (DT-3).

**Tags (4), accepted:** G-1-1 (twelve note-model rows answer to L1, as F-16 read their unit: they stay in the
certified first portion, the layer of the fix moves); G-1-8 (the pedal index declaration answers to L0); G-2-29
(`HarmonicRegion::fanout` to the measurement portion, as F-6-3 placed its kin); G-2-34 (ADD:L3 on two record-adapter
declarations, as H-9-18 and H-9-19 were accepted).

## 3. Points the run left

DT-23 is classed not applicable by the second pass's run 1, though widened on 2026-12-18: the third portion's second
pass classes it again. The certifying words "the two fitted features" on `priorTerms` are unchecked against the fit
records: owed to the third portion's DT-2 sweep, or to the fix plan's prior item if sooner. The self-check's five
points change no route.

## 4. What is left for the second portion

P4 (dispatched with this record), then the user's sign-off with the harvest list
(`pass2_adjudication_portion2_2026_12_18.md` §8).
