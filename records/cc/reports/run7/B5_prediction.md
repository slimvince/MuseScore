# B5 prediction (written before any change; #17b)

Base: the landing `002bda6af78dccbe13925a6bc26494ca8c3daff2` with B1-1..B1-5, B2-1..B2-2, B3-1..B3-3 applied in that
order (`git apply --3way`, all clean) and committed in the worktree as `0b52d00de7` (my patches are made on that
commit, so they must follow B1, B2 and B3).

Files: `tools/batch_analyze.cpp`; `src/composing/analysis/param/paramoverride.h/.cpp` (one dump-only accessor, the
reader of a ChordAnalyzerPreferences field by name); new `tools/test_batch_analyze_B5.py`. `tools/theta_fit.py`
read only.

Every new output is behind a NEW flag, so every existing output (the default `.ours.json`, `--joint-inference`,
and every existing dump, `--dump-fullspine` included, byte for byte) is unchanged when the new flags are absent.

| Row | What changes | Expected to move |
|---|---|---|
| H-7.15-5 | new `--dump-param-defaults [output.json]`: writes every registered global (`registeredGlobalNames` / `getRegisteredGlobal`) and every ChordAnalyzerPreferences field (`prefsFieldNames` + the new accessor) as delivered for `--preset` (after the per-carrier writes and any `--param-override`), then returns before any score is loaded | nothing: no a8 figure, no analysis output, no golden, no other tool's recorded figure (stage5_fit_driver's PARAMS are not touched; a later reader can compare them with this dump) |
| H-7.18-8 | new `--fullspine-fire-trace` (only with `--dump-fullspine`): per region the override-free reading (`l5NoOverrideRootPitchClass`, `l5NoOverrideQuality`, from a second resolver call with the bar impassable), `l5ReresolvedAfterFire` (an abstained slice after a fine-grain fire, i.e. re-resolved by its forward recompute), `l5ChangedByFire`, and `l5OverrideBar` on committed slices (the engine's overrideBar of the slice's composite) | nothing (fullspine dump without the flag byte-identical, wall times aside) |
| F-7.18-7 | same flag: per modulation `faTested`, `faFired` (the §5.4 override decision `modulationRecompute` returns), `faIncumbentConfidence` (the home-key confidence it is given), `faBar` (overrideBar of it) and `faSlicesReread` | nothing |
| H-7.18-9, H-7.7-17 (producer half; OI-129's residual) | new `--dump-manifest`: inserts a `dumpManifest` object at the top of the dump (`--dump-fullspine` incl. `--dump-l6`/`--dump-progressions`, `--dump-region-keymargin`, `--dump-fanout`, `--dump-joint-probe`, `--dump-vl`, `--dump-param-defaults`): the dump flag, the preset, the dump's own analysisPath (read from the dump), the fine-grain override live/disabled (fullspine; null elsewhere), whether `--joint-inference` was also passed, the `--param-override` path and sha256, the batch_analyze binary's path/size/mtime, and the argument list. The readers' checks (theta_fit, calibration_fit, c1_reliability) are not my files: they stay as they are. H-7.7-17's D2 half (cells dropped at the start-tick join) is held for the second re-baseline | nothing |
| H-7.18-16 | θ exposed to `--param-override` by four globals registered in batch_analyze.cpp (`fineGrainOverrideBaseBar`, `fineGrainOverrideConfidenceScale`, `modulationOverrideBaseBar`, `modulationOverrideConfidenceScale`), initialized from `kDefaultFunctionResolverParams.override` / `kDefaultModulationParams.override` (no literal copy) and read only by runFullSpine (F-B resolver; F-A modulation recompute, which now receives a ModulationParams equal to the default unless overridden). Change only in batch_analyze.cpp | nothing: the default run's output and the fullspine dump without an override are unchanged (equal values); theta_fit's Python `bar` is left as is (read only) |
| H-7.8-20 | new `--joint-probe-key-menu` (only with `--dump-joint-probe`): appends `jointKeyMenu`, the joint arm's key menu per joint segment = the notation record's §3.3 group (i) key axis (`produceNotationRecord`, the same decode chain as `--joint-inference`): segment ticks, committed key, every scoreable key label and score, the committed index. The D2 half (gating runs on the join; the match rate) is held for the second re-baseline | nothing |

a8: unchanged (no Python measurement tool changes). Snapshot goldens: unchanged (no analysis code path changes;
the src accessor is new and called only by the new dump). Act 2's baselines (`F/start`, `start_legacy`,
`start_dumps`): byte-identical.

The new test script `tools/test_batch_analyze_B5.py` fails on the start binary (`bin/batch_analyze.exe`): every
check uses a flag or a parameter name that binary refuses ("unknown option" / "unknown parameter name").
