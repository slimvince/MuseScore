# Items 5 and 6: the lists that were already saved, and the check by lot

Checked on 2026-12-26 against commit `2c4a93dc01387244cd1428beabdffd259711153a` (tag `pre-deletion-2026-12-25`), by scripts, except where "by reading" is said.

## Item 5: where the old analysis was right and the present one is wrong

**Already saved.** `records/cowork/fix_plan/loss_proof_2026_12_25/old_right_present_wrong_places.csv` holds 3,878 places in 316 pieces. Each row gives the piece, the start in ticks, the length in beats, the human chord and key, what the old and the present analysis said, in which respect the present one is wrong, and which old parts made the old one right. This is the list that OI-192 asks for (`open_items/OI-192.md`). No new pass was made.

## Item 6: every value of the old code

**Already saved.** `records/cowork/fix_plan/loss_check_2026_12_25/all_named_values_2026_12_25.csv`.

- It has 1,730 rows: **1,730 with a name** and 0 numbers inside formulas.
- A random sample of 40 named rows (Python `random`, seed 20261226) was compared with the code: **40 match, 0 differ**. In 33 the line number is the same; in 6 the text stands on another line of the same file; one spans several lines and was found as whole text.
- All 1,730 rows were compared as well. 1,472 stand on the same line, 199 have moved, 55 are longer texts found in the file, and **4 are no longer in the code**: `regiontonecollector.cpp` `staffIdx = 0` (line 99 in the list), `writtenEndTick = 0` (103), `attackBeatWeight = 0.0` (104), and `tools/batch_analyze.cpp` `onsetMask = 0` (5314). They are zero start values of working variables, removed by runs 12 and 13 after the list was made. They carry no musical meaning.

## The check by lot: does the deletion take anything that is not saved?

From the inventory's groups A.1, A.2, B, C and E.2, 75 files, 12 were drawn with Python's `random.Random(20261226).sample`. (A first draw with the same seed was thrown away before anything was compared, because one path in the list of files was mistyped.) Each was read whole and compared with `records/cowork/fix_plan/loss_proof_2026_12_25/account_every_item.csv` and the saved files.

| Group | File | Items in the account | Musical idea or value not saved? |
|---|---|---|---|
| A.1 | `chord/keycollectionprobe.cpp` | 4 | none; it only counts |
| A.1 | `chord/postscoringgates.cpp` | 14 | none: R03-18 to R03-29 |
| A.1 | `chord/chordpathdecoder.h` | 15 | none; declarations |
| A.1 | `function/harmonicfunctionlayer.cpp` | 24 | none: R03-21, R04-09 to R04-18 |
| A.1 | `key/keyresolver.h` | 10 | none; declarations |
| A.2 | `key/keymodeanalyzer.cpp` | 63 | none: R02-02 to R02-16, P03-78 |
| B | `src/notation/internal/notationcomposingbridge.h` | 11 | none; declarations |
| C | `function/functioncadence.cpp` | 20 | none: R05-02 to R05-08 |
| C | `function/functionmodulation.h` | 30 | none: R05-07, R13-09 and neighbors |
| C | `function/functionprogression.h` | 8 | none |
| C | `function/functionresolver.h` | 34 | none |
| C | `progression/progressionrecognizer.cpp` | 22 | none: R05-17 to R05-20 |

Paths without a folder in front are under `src/composing/analysis/`. **Nothing uncovered was found**, so nothing had to be added. Twelve files of 75 are a sample: this supports the full account, it does not replace it.
