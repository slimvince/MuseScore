# K, run 13: prediction (written before any change, build, test or survey; not edited afterwards)

Base 389a8fd3d57ad080bd836b63f72cb18a0b5f77d9. Worktree C:/w13/K, build folder C:/b13/K.

## Premises
1. VERIFIED (read): jointdecoder.cpp calls normalizePc (lines 200, 298, 436-439) and does not include chord/analysisutils.h, where it is defined (line 69); jointprimitives.cpp includes it by "composing/analysis/chord/analysisutils.h".
2. VERIFIED (git): before run 12's stopgap the order was the one of records/cc/reports/run12/R_as_returned.patch: notatedmarks directly after note_model in the notemodel/ group. The stopgap put it last (500b33c5b1).
3. UNVERIFIED: with that order and no include, this worktree's unity build fails in jointdecoder.cpp (run 12 saw it in the main tree). Test: build before adding the include.
4. VERIFIED (read): tempoWords() takes each word alone; nothing looks at the word before. So "senza rallentare" gives Rallentando.
5. UNVERIFIED: in the scores at hand, "senza"/"non" stands directly before the slowing word (Liszt, Ravel, per run 12's V2). Test: a read-only survey of the texts in tools/dcml.
6. VERIFIED (read): batch_analyze refuses, before it loads the score, an option only the old analysis reads without --legacy-analysis (isLegacyOnlyOption; exit 1, "belongs to the old analysis"). So a refusal can be tested with a score path that does not exist and no analysis is run.
7. VERIFIED (read): a8_rebaseline_measure.py refuses a legacy corpus unless --expect-arm legacy, so stage5_fit_driver.py's measure() must say it too, or the driver still stops after its regen.
8. VERIFIED (read): run_dlc_baseline.py runs the present analysis without an override and is refused with one; its results.json and output folders are shared by both.
9. VERIFIED (read): tools/tests/test_characterise_bir_false_reading.py pins the default arm legacy; the brief does not name that expectation.
10. VERIFIED (git grep): no "DIAG20" is printed anywhere in src/ or tools/batch_analyze.cpp, and "notation-prepared"/"notation-refreshed" are no modes of the tool: run_diag20_targeted.py and refresh_divergence_20260424/corpus_sweep.py are dead for older reasons than run 12.

## What I will change
- K-1: include in jointdecoder.cpp; CMakeLists order restored. Neutral.
- K-2: notatedmarks.cpp: a tempo-change word directly after "senza" or "non" is skipped; tests in notated_marks_tests.cpp. Not neutral for the reader, neutral for every output (no consumer).
- K-3: BUILD_AND_TEST.md, tools/CMakeLists.txt, keycollectionprobe.h: texts only. Neutral.
- K-4: the scripts of run 12's report §7, with a test over them; test_check_parity_launcher.py uses the real launcher. Neutral for the product.

## What I expect
- Item 1: build fails without the include, passes with it, in the restored order; composing 1240 + my new tests, notation 77 (73+4), snapshots 14 (13+1), except tests that miss data in a worktree.
- Item 2: the new test fails on the base code (Rallentando published) and passes after; the existing marks tests unchanged.
- Fixed selection: 0 differences in analysis outputs and written annotations (the reader has no consumer; the include changes no value).
- Item 4: every caller that uses a legacy-only option lacks the flag before (test fails for each) and gives it after; with the flag the real program gets as far as failing to load the missing score.
- characterise_bir_false.py: listed, default unchanged (premise 9).
- No corpus pass of the old analysis is run (rule 2), so the fit driver and the dlc driver are proved by their commands, not by figures.
