# Piece R, run 9: the old state and the commit list (item 1)

All from git object queries on the worktree C:/w9/R (landing c38c69fcb2).

## Run 7's nine commits (verified by subject; `git log --reverse ff475d1b45..1778418a7d`)

| # | Commit | Subject |
|---|---|---|
| 1 | f12bf6efc3d0a65c724af237304a85fcc8b86fae | fix (run 7, B1): comments and help text name the --joint-key-wiring path, and say the notation modes run on the bridge's fallbacks |
| 2 | c882f2a785d24a1307694bb36d665d65ccde6b61 | fix (run 7, B1): one copy each in the tool: deriveBaseRomanNumeral, kBatchAlternativesCap, one quality name and pitch-class name table, one cadence-region builder, the uncertain bar read from its defaults |
| 3 | 7adf257ca081701c66fd4d6fee4afab11a1ebe2a | fix (run 7, B1): template labels looked up by interval content against analysis::kTemplateIntervals, with a static_assert |
| 4 | bc2f85900b1799e760f6a195ecf94c6fe18342d3 | fix (run 7, B1): the tool uses the analysis' own staff-eligibility rule, engravingbridge::staffIsEligible at tick 0 |
| 5 | 28b050e76d7bfad9e2b8392ee292bdaedb4a8519 | fix (run 7, B1): diagnostics never drop data silently: a count of regions in no measure, a stub entry for a requested tick no region holds, one --diagnose-measures block per measure sharing a number |
| 6 | 19bc455a3608a12f825ffade4d9d99b21470b75c | fix (run 7, B2): the dumps share one measure-and-beat helper and one candidate-symbol helper, read the phrase profile once, take every score read before the legacy wall-time call, use the reach-back defaults from regionanalyzer.h, and say they grade the L1.5 phrase proxy |
| 7 | 54cdc0575df59f1f0e05ab22928a6c395dbb8acb | fix (run 7, B5): publish the registered parameters in a dump (--dump-param-defaults) and expose theta to --param-override |
| 8 | 480ea71a761d0f0f3321727195e81f80e0128539 | fix (run 7, B5): fullspine fire trace (--fullspine-fire-trace) and a dump manifest (--dump-manifest) stamping each dump's preset, analysis path and override setting |
| 9 | a83614ca86209f880eeec8cac0812854c68aebed | fix (run 7, B5): a joint-arm carried-key menu in --dump-joint-probe (--joint-probe-key-menu) |

The earliest by `git log --reverse` is f12bf6efc3.

## The old state

**bb9bb1dae7efcc5e9a44724f5324a96f99a68897** (`git rev-parse f12bf6efc3^`), subject
`fix (run 7, L): measure_joint_probe's pedal owed-P1 check reads the pedal note, pedalBassPc`.

## The commit list (old state, exclusive, to the start commit 215d336a73, inclusive)

`git log --reverse bb9bb1dae7..215d336a73 -- tools/batch_analyze.cpp src/ ':!src/*/tests/*'`: every commit touching
`tools/batch_analyze.cpp` or a source under `src/` compiled into `batch_analyze` (its target links `composing_analysis`,
`notation`, `engraving`, `iex_musicxml`, `muse_global`, `muse_draw`; `tools/CMakeLists.txt`). Each file below is in one
of those libraries (`src/composing/analysis/CMakeLists.txt` lists `param/paramoverride.*` and `joint/*`;
`src/notation/CMakeLists.txt` lists `internal/notationcomposingbridge.*`). Files under `src/*/tests/` are not compiled
into `batch_analyze` and are excluded. `tools/CMakeLists.txt` is touched by none of them. The landing c38c69fcb2
touches neither `tools/batch_analyze.cpp` nor `src/` (`git diff --stat 215d336a73 c38c69fcb2 -- tools/batch_analyze.cpp src/`
is empty).

| # | Commit | Files compiled into batch_analyze | Subject |
|---|---|---|---|
| 1 | f12bf6efc3d0a65c724af237304a85fcc8b86fae | tools/batch_analyze.cpp | fix (run 7, B1): comments and help text name the --joint-key-wiring path, and say the notation modes run on the bridge's fallbacks |
| 2 | c882f2a785d24a1307694bb36d665d65ccde6b61 | tools/batch_analyze.cpp | fix (run 7, B1): one copy each in the tool: deriveBaseRomanNumeral, kBatchAlternativesCap, one quality name and pitch-class name table, one cadence-region builder, the uncertain bar read from its defaults |
| 3 | 7adf257ca081701c66fd4d6fee4afab11a1ebe2a | tools/batch_analyze.cpp | fix (run 7, B1): template labels looked up by interval content against analysis::kTemplateIntervals, with a static_assert |
| 4 | bc2f85900b1799e760f6a195ecf94c6fe18342d3 | tools/batch_analyze.cpp | fix (run 7, B1): the tool uses the analysis' own staff-eligibility rule, engravingbridge::staffIsEligible at tick 0 |
| 5 | 28b050e76d7bfad9e2b8392ee292bdaedb4a8519 | tools/batch_analyze.cpp | fix (run 7, B1): diagnostics never drop data silently: a count of regions in no measure, a stub entry for a requested tick no region holds, one --diagnose-measures block per measure sharing a number |
| 6 | 19bc455a3608a12f825ffade4d9d99b21470b75c | tools/batch_analyze.cpp | fix (run 7, B2): the dumps share one measure-and-beat helper and one candidate-symbol helper, read the phrase profile once, take every score read before the legacy wall-time call, use the reach-back defaults from regionanalyzer.h, and say they grade the L1.5 phrase proxy |
| 7 | c40f5a4e651f7b3077a534093f4d1f688394c45a | tools/batch_analyze.cpp, src/composing/analysis/joint/jointdecoder.cpp, jointdecoder.h, jointrender.cpp | fix (run 7, B3): the joint render's comments and names, one tick constant, preset names read from their tables, and two dead or duplicate code paths |
| 8 | 7ec815844f1d5afff4aabf1ed696360f5b85fa8b | tools/batch_analyze.cpp | fix (run 7, B3): an argument that matches no option now fails, before any score loads |
| 9 | a13c7082b461025bdfdbe7b9e24e718643e796c2 | tools/batch_analyze.cpp | fix (run 7, B3): an output that cannot be written now fails: the diagnostic writers share one checked helper, and the standard and joint writers check the write |
| 10 | 54cdc0575df59f1f0e05ab22928a6c395dbb8acb | tools/batch_analyze.cpp, src/composing/analysis/param/paramoverride.cpp, paramoverride.h | fix (run 7, B5): publish the registered parameters in a dump (--dump-param-defaults) and expose theta to --param-override |
| 11 | 480ea71a761d0f0f3321727195e81f80e0128539 | tools/batch_analyze.cpp | fix (run 7, B5): fullspine fire trace (--fullspine-fire-trace) and a dump manifest (--dump-manifest) stamping each dump's preset, analysis path and override setting |
| 12 | a83614ca86209f880eeec8cac0812854c68aebed | tools/batch_analyze.cpp | fix (run 7, B5): a joint-arm carried-key menu in --dump-joint-probe (--joint-probe-key-menu) |
| 13 | fa953c483a024502a897a40965ff5c833e25500a | src/notation/internal/notationcomposingbridge.cpp, notationcomposingbridge.h | perf (run 7, P2): the status bar reads its display preferences before the decode and skips the decode when nothing is shown |
| 14 | 92e1ae24ef9025476addf81bfdd1874bea9b5df8 | src/composing/analysis/joint/jointadapter.cpp, jointadapter.h | perf (run 7, P4): two call counters, emissionLogpCallCount() and spellingLogpCallCount(), that a test can read |
| 15 | 25300827fc2057a90fb716c9c12df4355a068fc8 | src/composing/analysis/joint/jointdecoder.cpp, jointdecoder.h, jointprimitives.cpp, jointprimitives.h | perf (run 7, P4): each note's emission inputs computed once per decode: emission per category, spelling per key, boundary per event |
| 16 | 38e4a290b095c6ab1c081d8c3ff39221ce58e26b | src/composing/analysis/joint/jointdecoder.cpp, jointdecoder.h | perf (run 7, P5): the decoder's content scoring in parallel, each compensated sum on one thread (OI-387's remedy 5) |
| 17 | 8e909cdca4c18c4c4b18a13064e1cc50151cd7ac | src/composing/analysis/joint/jointrender.h | fix (run 8, T): run 7's stale texts: the jointrender.h twin of H-7.1-14, theta_fit's three statements B5 made false, and R-2's gate block (C) sentence |
| 18 | 2efc3a0315aa9e50222dac30a16b8832a2b865d4 | tools/batch_analyze.cpp | fix (run 8, B): B2-2 re-made: --validate-slices lists every violation with counts and its B-statement, records an empty slice list as a violation; --dump-vl applies the tool's staff exclusion |

### Which of the 18 R's command's path (legacy, Baroque, the five dumps) can run (for act 5's attribution)

From the diffs (reading, not measured): the lines R's command runs come from #2 (cap, cadence-region builder, L5
inline numeral), #4 (staff rule), #5 (no-measure counter), #7 (Baroque preset carrier: `bassNoteRootBonus` write removed,
which keeps the struct default 0.70 (`analysistypes.h:196` at bb9bb1dae7); `kWStepIn` read from the registered global, whose
initializer is 0.125 (`harmonicfunctionlayer.h:127`); the unknown-preset message only on error), #8 (the
unknown-option and third-argument branches; not taken by this command), #9 (the standard writer's write check, same
bytes), #10 to #12 (option parsing, `registerFullSpineOverrideBar()`, and refusal checks that are false here). #13 to #17
are on the joint decoder, the notation bridge (used by `--dump-regions notation*` only) and a header comment; #18 is
`--validate-slices` and `--dump-vl`. None of them is expected to change R's command's output (prediction.md).
