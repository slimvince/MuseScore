# P6 sample check of the Opus rewrite of the first portion, 2026-12-16

Cowork, session of 2026-12-16 from 15:05 (`claude-opus-5-5`). Table: `p6_sample_check_rewrite1_portion1_2026_12_16.csv`
beside this file (one line per sampled row); the drawn addresses beside it.

## 1. The rewrite, verified at the objects

- `HEAD` = `origin/master` = `2a207b8acc…` (the report alone); its parent `4b77b537b6…` is the freeze commit and holds
  exactly the instruction, `rewrite1_check.py` and the five tables in `tools/audit/specaudit/rewrite1_portion1/`
  [`git show --stat`]. Its parent is `e5d5878502…`, as the instruction's first check required.
- The instruction's blob in `HEAD` is `7a0d7a1a10…` and the check's `4c5d9037bf…`, the landed blobs [`git ls-tree`].
- The check, run on the container clone at `4b77b537b6`, ends `rewrite1 check: rows 293 of 293, statements 54 of 54,
  searches 25, remainder 205, findings 79, problems 0`, as the report says; the tables are unchanged to `HEAD`.
- The three session-start files are unchanged (12,041 / 1795856653; 122,453 / 1797373985; 178,752 / 1797374192)
  [`stat`, device, 16:00].
- The rewrite's withholding settlement record is landed at `records/cowork/audit_rewrite1/` (blob `2db0160e63…`,
  equal on both sides).

## 2. The sample

Seed 41592653, recorded in the progress file at 15:40, before the rewrite ran; drawn as before
(`random.Random(41592653).sample(sorted(addresses), 120)` over the 293 addresses of `portion1_rows.csv`). 61 of the
120 rows were also in the first sample. Each row was read at its code, and at callers and readers where the word
turns on them, against the definitions of the rewrite's instruction (§3 act 2, with `RULED`).

| Outcome | Rows |
|---|---|
| Agree | 117 |
| Agree, on a reading also open to another word | 3 |
| Disagree on the verdict | **0** |
| Disagree on the tag check | **0** |

**The rate: 0 in 120, 95% Wilson upper bound 3.1%.** Below 5%: by the ruling of 2026-12-16, 09:05 (question 6, A)
the portion's verdicts stand as the rewrite wrote them. Two of the rows the first sample found wrong fell in this sample
again (`regiontonecollector.h:194`, the 0.25 default; `note_model.h:119`, `NotatedNote.staffEligible`); both are right here.

The three readings: `jointdecoder.cpp:126` is FACT on the condition as written, the pickup's exclusion carried as a
CODE-WRONG finding (ASSUMPTION also defensible); `regiontoneprimitives.cpp:30` and `:33` are includes judged
DUPLICATED by the raw walks they serve (PUBLISHED also defensible). None changes a finding.

## 3. What this check does not cover

P6 samples the rows only. The statements and searches were not sampled, and the rewrite's own self-check (after its
freeze) says some ABSENT outcomes rest on searches by the specification's names rather than the code's, and names
S-32, S-40 to S-42, S-52 and S-54 for a search again by the code's own names (one such search found
`collectMarkerTicks`, an existing reader of boundary evidence). It also reports `NoteModel::extend` missing from the
portion's row list (an inventory question, rule 3), copied constants and one back-edge noted in reasons but not filed,
and one declared departure from its reads (L2 and L3 statement headings displayed). These go to the adjudication.

## 4. Next

Adjudicate the rewrite's 79 findings and its self-check's points (P5/P6's STOP diagnosis is not owed: no
disagreement); settle the statements named above by a search on the code's names; place `NoteModel::extend`; then
the second pass with the catalogue (P8) and P4's fire counts, both owed before the portion is certified.
