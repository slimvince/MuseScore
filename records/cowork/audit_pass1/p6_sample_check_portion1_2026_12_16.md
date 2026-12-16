# P6 sample check of the first blind pass over the first portion, 2026-12-16

Cowork, session of 2026-12-16 from 15:05 (`claude-opus-5-5`). Item 2 of `records/cowork/progress.md`'s "Next".
Table: `p6_sample_check_portion1_2026_12_16.csv` beside this file (one line per sampled row).

## 1. The pass, verified at the objects

- `HEAD` = `origin/master` = `e5d5878502de…` (the report, alone); its parent `28d720d9f3` is the freeze commit and
  holds exactly the instruction, `pass1_check.py` and the five tables [`git show --stat`, device].
- The instruction's blob in `HEAD` is `e0deba1d956cd1825fac473d47c027b8c1234700` and the check's
  `e2620b818eb5bc136fdc41e1648a13cbf36e5441`, equal to the landed blobs and to the report's [`git ls-tree`,
  `git hash-object`, device].
- The check, run on a container clone at `28d720d9f3` (`python3 -I … --out tools/audit/specaudit/pass1_portion1`),
  ends `rows 293 of 293, statements 54 of 54, searches 26, remainder 330, findings 49, problems 0`, as the report says.
- The tables are unchanged between the freeze commit and `HEAD` [`git diff --stat 28d720d9f3 HEAD`, empty].
- The three session-start files are unchanged: `STATUS.md` 12,041 / 1795856653; `DECISIONS.md` 122,453 /
  1797373985; `tools/audit/nongating_apparatus_rows.json` 178,752 / 1797374192 [`stat`, device].

## 2. The sample

Seed 1321685318, recorded before the pass; `random.Random(1321685318).sample(sorted(addresses), 120)` over the
293 addresses `<file>:<line>:<kind>:<n>` of `tools/audit/specaudit/portion1_rows.csv`; all 120 have a verdict line.
Each row was read at its code (and at callers and readers where the verdict turns on them) against the dispatch's
own definitions of the verdict words (its §3 act 2).

| Outcome | Rows |
|---|---|
| Agree | 105 |
| Agree, on a reading the rubric leaves open (§4) | 6 |
| Agree, borderline | 2 |
| **Disagree on the verdict** | **5** |
| Disagree on the tag check only (L0 vs L1, verdict unchanged) | 2 |

**The rate: 5 verdict disagreements in 120 (4.2%), 95% Wilson interval 1.8% to 9.4%.** With the two tag rows, 7
(upper bound 11.6%). Either way the upper bound is above 5% (more than one in 120), so **the ruling of 2026-12-16,
09:05 (question 6, A) applies: Opus rewrites this portion's rows, then writes the rest.**

## 3. The disagreements

1. `regiontonecollector.h:194` literal 0.25, UNFIT → **DEAD**. Production passes the threshold explicitly
   (`regionanalyzer.cpp:1095-1096`, from the configuration via `notationharmonicrhythmbridge.cpp:85,118`); only
   tests use the default. Its copy at `notationcomposingbridgehelpers.h:121` (not sampled) has no caller at all.
2. `jointdecoder.h:50` literal 0.0, ESTABLISHED → **DEAD**. The pass's reason ("no result reads the default") is
   DEAD's definition; it gave DEAD on the same ground at `jointfactadapter.cpp:259`.
3. `jointdecoder.h:56` literal 0.0: as 2.
4. `note_model.h:91` `NoteEvent.staffEligible`, SILOED → **PUBLISHED**: read outside its file (`slicer.cpp:40`).
   The folding of three reasons into one flag is F-21's disagreement, which stands.
5. `note_model.h:119` `NotatedNote.staffEligible`: as 4.
6. (tag) `note_model.cpp:275` and `:276`, the tie-start link: CONFIRMED (L0), though the pass's own F-20 puts tie
   resolution in L1 and gave WRONG:L1 to line 206 of the same function.

## 4. Diagnosis (P6: which step let them through)

- **A word applied against its own definition** (2, 3, 4, 5): the reason states one word's test and the verdict
  gives another. Nothing checks a reason against its word; the check script checks form only.
- **A default argument not traced to its callers** (1): the verdict was given from the declaration.
- **A rubric gap, not counted as errors:** six sampled premises are THEORY where the ground is a ratified
  specification statement or a definition, not cited research (`regiontonecollector.h:96`, `:102`;
  `jointdecoder.cpp:162`; `jointfactadapter.cpp:399`; `note_model.cpp:227`; `sectionrecordadapter.cpp:344`). The
  dispatch defines THEORY as "published research …, as a specification statement cites it" and gives no word for
  a premise a ruling fixes; the pass read it as THEORY throughout (19 rows in the portion). The rewrite's
  dispatch needs that word settled first.

## 5. Spot checks of findings (not part of the rate)

F-6 (the "DORMANT" comment is wrong: `produceNotationRecord` is called from `notationimplodebridge.cpp:1421` and
`notationcomposingbridge.cpp:733`) and F-22 (`Note::tpc()` follows `concertPitchIdx()`, `note.h:220-222`,
`note.cpp:700-703`) are borne out at the code.
