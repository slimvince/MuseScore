# P6 check of portion 5's sample (120 rows), 2026-12-20

> Cowork adjudication worker, piece `p5`. Sample: `p6_sample_portion5.txt` (120 addresses: 58 in batch 5.1, 52 in 5.2,
> 10 in 5.3). Each row was read at its code against the dispatch's §4 definitions. The table is `p6_p5.csv`.

**Disagreements: 0 of 120. Wilson 95% upper bound: 3.1%** (0/120, z = 1.96). The verdicts stand.

What was checked:
- **DEAD literals (22).** Each was checked against the arm:
  - `csfTonicizationScales`, `csfTonicizationParent`, `csfIsDegreeMajorThird` and the V/x test are read only inside
    the tonicization branch (`chordsymbolformatter.cpp:909`). The record arm leaves `function.nextRootPc` at -1 in
    `chordResultFromRecordSegment`, and the dormant setters are test-only.
  - The Dorian, Phrygian and Locrian rows of `csfChromaticRoman` are unreachable because the record arm's mode is
    Ionian or Aeolian only.
  - Extension levels 11 and 13 are unreachable because the record arm sets only seventh flags.
  - Each value was matched to its row number. The C++ inventory skips 0 and 1, so for example `:802` literal 3 is the
    value 2, PhrygianDominant → Phrygian, as the reason says.
- **ESTABLISHED literals (16).** These are values fixed by definition: intervals, TPC enum values, pitch classes, table
  sizes. The Ionian and Aeolian rows of `csfChromaticRoman` (`:458`, `:463`) are read on the record arm, so they are
  ESTABLISHED rather than DEAD.
- **ASSUMPTION branches (26).** These are the extension, add and sus conventions no statement fixes, plus the
  flat-preference and "jazz/pop" rewrites. RULED (6) are the quality switches; FACT (39) are guards and case labels.
- **SURVIVES, DUPLICATED, PUBLISHED, and the one `-` row.** These were read at the units and their callers. The `-` row
  is the "Tune as" submenu, routed to outside.

One citation to carry to the adjudication. Row `chordsymbolformatter.cpp:144:literals:1` is ESTABLISHED "cited, not
opened" (the Iter 89 spelling survey), as §4 orders. At the citation, though, it is a count over the tuning corpora with
no held-out split, so under #19 and #20 it is a tuning record, not an establishing measurement. The value only makes the
code honor the authored TPC (G#), which is what L3-S2 wants anyway, so no fix follows.

Rows whose reasons are imprecise but whose words stand:
- `notationimplodebridge.cpp:242`: the edge note (self-check 5.3 point 10).
- Three FACT premises inside `addAnalyzedHarmonyToSelection` (`notationinteraction.cpp:8261, 8274, 8340`): the function
  has no caller, but reach does not change a premise's word.
