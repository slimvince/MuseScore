# P6 sample check of the blind pass over the second portion (L2), 2026-12-17

Cowork, session of 2026-12-17 from 07:14 (`claude-opus-5-5`). Table: `p6_sample_check_portion2_2026_12_17.csv`
beside this file (one line per sampled row); the drawn addresses beside it.

## 1. The pass, verified at the objects

Nine runs, each re-checked on the container clone with `p2_batch_check.py` at its freeze commit, 0 problems each:
runs 1 to 8 (freezes `9594e9e48c`, `1164da958a`, `2a07bf7dbb`, `0bc1a154d9`, `5a4473a751`, `c75da1569e`,
`8cdc52a32c`, `f0a80c8c82`): 2,643 rows, 172 findings; run 9 (freeze `7d01ed776e`): 49 statements (24 LOCATED,
17 PARTIAL, 8 ABSENT), 46 searches, 175 remainder hits, 40 findings. Last landing `0fc996936a`.

## 2. The sample

Seed 27182818, recorded in the progress file on the device at 22:47, before the draw; drawn as in the first portion
(`random.Random(27182818).sample(sorted(addresses), 120)` over the 2,643 addresses of `portion2_rows.csv`). By run:
25, 17, 15, 15, 12, 14, 14, 8; by family: 57 constant, 24 premise, 22 derived, 17 code. Each row was read at its
code, and at callers and readers where the word turns on them (the legacy arm checked at the notation bridges'
`useJointNotationRecord` branches and at the batch tool's `main`), against the definitions of its run's dispatch.

| Outcome | Rows |
|---|---|
| Agree | 116 |
| Agree, on a reading also open to another word | 3 |
| Disagree on the verdict | **1** (found at the adjudication, below) |
| Disagree on the tag check | **0** |

**The rate: 1 in 120, 95% Wilson upper bound 4.6%** (first written 0 in 120, 3.1%; corrected the same evening when
the adjudication read the batch tool). Below 5%: by the ruling of 2026-12-16, 09:05 (question 6, A)
the portion's verdicts stand as the pass wrote them.

The three readings: `jointprimitives.cpp:298` (the line-of-fifths degree table, `WRONG:L3`): the L2 specification's
line 1232 puts the spelled root with L3's chord symbol, while L2-S10 has a chord spelled; `jointadapter.cpp:328`
(the `1e-6` fallback, DEAD because the compiled-in table always carries the entry); `jointtables.cpp:98` (UNCLEAR on
a premise that rests on the embedded tables). None changes a finding.

**The one disagreement** (`jointweights.cpp:51`, literal 1, DEAD): the adjudication read the batch tool's source and
found `identityWeights` called by two of the joint estimator's own diagnostic options (`--joint-decode-corpus`,
`--joint-decode-from-adapter`), which the ruled definition counts as production. The identity 1.0 is fixed by
definition: `ESTABLISHED`. The pass was barred from `tools/` and said its verdict rested on that; the error is in an
input it could not read, not in its reading.

Noted, not a disagreement: run 1 gave preference fields read only by the legacy scorer `PUBLISHED` (their reader
reads them), before later runs began such reasons with `legacy arm only:`; the word is the one its readers earn.

## 3. What this check does not cover

P6 samples the rows only; run 9's statements and searches were not sampled. The runs' self-checks name points for
the adjudication: DEAD verdicts that rest on the batch tool's reach (runs 1, 2, 3, 6, 8; run 9's two places marked
`batch tool reach unchecked:`); run 3's 11 mixed rows written `WRONG:L2` and 8 zero-weight constants written DEAD;
run 8's rows answering to both L2 and L3 written `CONFIRMED`; run 9's L2-S8 search not recorded; names and British
spellings in cells; missed comment findings.

## 4. Next

Adjudicate the pass's 212 findings and the self-checks' points; then the second pass with the catalogue (P8) and
P4's fire counts, both owed before the portion is certified.
