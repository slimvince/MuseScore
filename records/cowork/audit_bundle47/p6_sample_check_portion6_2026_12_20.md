# P6 check, portion 6 (outside): piece p6

Cowork worker, 2026-12-20. Checked: the 120 addresses in `p6_sample_portion6.txt`, each read at its code against §4 of the dispatch. Callers were traced with Grep over `src/` and `tools/` (excluding `tools/audit/`) before agreeing with any DEAD, UNFIT or "no caller" verdict. The table is `p6_p6.csv` beside this file.

Sample by batch: 6.1 24, 6.2 16, 6.3 19, 6.4 37, 6.5 24. Every row's tag check is CONFIRMED, and I agree with every tag.

**Result: 1 disagreement in 120.** The Wilson 95% upper bound is 4.6% (for 0 in 120 it would be 3.1%).

## The disagreement

- **`src/composing/intonation/just_intonation.h:66:literals:1`** (+3.9, the 9/8 major second). Frozen verdict: ESTABLISHED. Mine: UNFIT.
  - The cents value does follow from 9/8 by definition.
  - But the row's own reason says the choice of 9/8 over 10/9 is "the code's stated convention".
  - No specification statement, definition or measurement fixes that choice, and the value changes production output (the in-app "Tune as" command). That is §4's test for UNFIT.
  - Consequence: one cent-level constant of the tuning feature, not the analysis. Self-check 6.4 point 12 raised the same point and also named `:105` (45/32), which is not in this sample.

## Agreed, but noted

- **`kirnberger.h:72`** (C#). ESTABLISHED with "cited, not opened" is the word §4 prescribes. The value follows from the code's own construction (schisma on F–C), but whether that construction is Kirnberger III's is unchecked; see `adj_p6.md`.
- **`paramoverride.cpp:261:literals:2`.** DEAD is right, and more strongly than the reason says: `registerBool` has no caller, so not even tests reach the branch.
- **`composingconfiguration.cpp:833`.** SURVIVES is right. The setter is reached through `applyModePriorPreset` (`:878`), not directly by the preferences page as the reason says.
- **`just_intonation.h:88`.** SURVIVES is right. Its CODE-WRONG link to F-6.4-5 is misplaced.
- **The legacy-arm setter rows.** The "legacy arm only:" opening is loose, because these setters are also reached from the preferences page (self-check 6.3 point 1). The word is unchanged.
