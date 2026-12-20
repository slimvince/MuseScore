# P6 check of portion 7's 120 sampled rows (piece p7)

Every one of the 120 addresses in `p6_sample_portion7.txt` was read at its code in `/tmp/ms` (origin/master `f3aeb75130`) and judged against §4 of the dispatch. For portion 7, every option of every tool and every test counts as a reader. Before agreeing with any DEAD verdict, I traced its callers.

Sample by frozen word: 45 FACT, 3 ASSUMPTION, 1 RULED; 25 SURVIVES; 18 ESTABLISHED, 9 UNFIT, 9 DEAD; 9 PUBLISHED, 1 UNCLEAR. Every tag check is CONFIRMED, and I agree with all of them.

**Disagreements on the verdict: 1 of 120 (0.83 %). Wilson 95 % upper bound: 4.57 %.**

## The disagreement

- `tools/dcml_parser.py:524:branches:1` (7.11). Frozen verdict ASSUMPTION; mine FACT. The test `line.startswith('m') and not line.startswith('Note:')` ends the header at the first measure line. That is RomanText's own grammar: measure lines start `m<N>`, and no header field starts with a lower-case m. The format is a cited, published definition (glossary of the measurement design, line 129: Tymoczko, Gotham, Cuthbert and Ariza, ISMIR 2019). So the premise is true by a definition, and THEORY would also be defensible. The `Note:` exclusion does nothing, because `Note:` starts with a capital N. Line 523 has the same reasoning ("As line 523"). It was not in the sample, but it should move with this row. The case is borderline: the frozen batch may not have been able to open the format's paper.

## Agreed in verdict, but with a defect in the reason (not counted)

- `tools/theta_fit.py:218:functions:1` (7.18). SURVIVES is correct. But the reason says `fit_fb` "keeps the held-out pieces out of the choice, as M-S19 (b) requires", and that is false. The candidate filter `dominates_current(bb, cs, fires)` (line 230) runs over all fires, held-out ones included, so held-out pieces limit which bars may be chosen. This row needs an M-S19 (b) CODE-WRONG finding. This confirms, at the code, the theta_fit self-check point in the report.
- `tools/c1_reliability.py:145:branches:1` (7.6). FACT is correct. A minor edge case: a `signed_gap` of exactly 0 prints "over-confident".

## Checks behind the DEAD and UNCLEAR rows

- 8 DEAD rows are bounds in `KeyModeAnalyzerPreferences::bounds()` (`analysistypes.h:834`). A Grep over `src/` and `tools/` (outside `tools/audit/`) finds no caller, and `ParameterBoundsMap` appears in no other file. Confirmed.
- `analysistypes.h:457:literals:2` (DEAD) is in `ChordAnalyzerPreferences::bounds()`. Its only caller is `chordanalyzer_tests.cpp:288`, which asserts only `bassRootThirdOnlyMultiplier` and `bassRootAloneMultiplier`. Confirmed.
- `batch_analyze.cpp:95:crosslayer:1` (UNCLEAR). The tool names none of the six inline helpers in `analysisutils.h`. UNCLEAR, with the build test that would settle it, is the correct word.

## Inventory note (the brief's float-literal gap)

The ordinal `n` of two sampled test literals rests on the Python inventory skipping the `1.0`: `test_metric_primitives_l0l1.py:547` gives n=2 → `3` and n=3 → `1440`. The frozen reasons match those values, so the numbering is consistent, and neither verdict depends on the dropped literal.
