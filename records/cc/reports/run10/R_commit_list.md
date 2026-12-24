# Piece R, run 10: the commit list, and which flags' output each commit reaches (items 2 and 4)

**Range:** the old state `bb9bb1dae7efcc5e9a44724f5324a96f99a68897` (exclusive) to the start commit
`c13a8842687772fc00c35060a64bbe992efe6e5b` (inclusive). Rows 1 to 18 are run 9's list
(`records/cc/reports/run9/R_commit_list.md`), rows 19 and 20 its extension from `215d336a73`:
`git log --reverse 215d336a73..c13a884268 -- tools/batch_analyze.cpp src/ ':!src/*/tests/*'` gives exactly these two.
No commit of the range touches `tools/CMakeLists.txt` or `muse`. The landing `0256de7116` changes neither the tool nor
`src/`.

**How the reach was found:** by reading each diff against the control flow of `main` and the ten flags' writers in
`tools/batch_analyze.cpp`, and the scores (`scan_scores.txt`); not by running old code. Over the whole range the only
non-test sources under `src/` that changed are `joint/` (rows 7, 14 to 17, 20), `param/paramoverride.*` (row 10) and
the notation bridge (row 13) (`git diff --stat bb9bb1dae7 c13a884268 -- src ':!src/*/tests/*'`); the analysis code the
ten flags call is otherwise the same at both ends. None of the ten flags calls the joint module (only
`--joint-probe-key-menu` does) or the notation bridge.

**Reach words:** **output** = changed lines that run and write or compute a value the dump publishes; **runs** = changed
lines run but cannot reach the dump; **-** = not run by the ten commands.

| # | Commit | Flags whose output it reaches | Do the 20 chorales reach the changed branch, and can the output differ? |
|---|---|---|---|
| 1 | f12bf6efc3 (B1) | - (comments, help) | no |
| 2 | c882f2a785 (B1) | `--diagnose-measures` (quality names), `--dump-key-candidates` (tonic names), `--dump-region-keymargin` (the `uncertain` bar) | yes, every region. Same tables, and the bar reads 1.0, the old literal: equal expected. Also **runs**: the alternatives cap (3, as before) in `analyzeScore`, which none of the ten publishes |
| 3 | 7adf257ca0 (B1) | `--diagnose-measures` (`template_name`) | yes, every listed template. The 17 labels read equal: equal expected |
| 4 | bc2f85900b (B1) | all but `--dump-vl` (the staff exclusion set; `--decode-keymode` reads only the reference staff). `--dump-vl` ignored the set until row 18 | the rule runs, its changed cases do not occur: no part name holds "chord", no percussion, no staff not printed. Equal expected |
| 5 | 28b050e76d (B1) | `--diagnose-measures` (one block per measure bearing a number), `--dump-key-candidates` (a stub for a tick no region holds) | **yes, and the output differs by design**: 9 chorales have a number borne by two measures with regions, 6 have quarter ticks in no region (names in `prediction.md`). The count of regions in no measure goes to stderr only |
| 6 | 19bc455a36 (B2) | `--decode-keymode`, `--decode-chords`, `--dump-fullspine` (measure and beat, chord symbols, phrase ticks, score reads before the legacy call), `--reachback-ab` (reach-back defaults) | yes, every slice and every range. Defaults equal the removed literals (8, 0, 0.0). Equal expected; the one path to a difference is a score changed by the legacy call that the old `--dump-fullspine` then read (measure number, beat) |
| 7 | c40f5a4e65 (B3) | all that read the chord preferences or `kWStepIn` (not `--decode-keymode`, `--dump-vl`): the Baroque preset's delivery | yes, once per run. `bassNoteRootBonus` default 0.70 and `kWStepIn` initializer 0.125 equal the removed literals: equal expected |
| 8 | 7ec815844f (B3) | - (unknown options, a third path) | no: the ten commands give neither |
| 9 | a13c7082b4 (B3) | all ten (the write itself and the exit code) | the write yes, its failure branch no: same bytes expected |
| 10 | 54cdc0575d (B5) | `--dump-fullspine` (both override bars read from registered values) | yes where an override is tested. The values start from the engine's defaults: equal expected |
| 11 | 480ea71a76 (B5) | `--dump-fullspine` (readings through shared helpers, the modulation loop); **runs** for `--dump-vl`, `--dump-region-keymargin`, `--dump-fanout`, `--dump-joint-probe` (the manifest step returns the dump unchanged) | yes, every slice. Equal expected |
| 12 | a83614ca86 (B5) | `--dump-joint-probe` (the closing characters, written in two parts) | yes, every score. Equal expected |
| 13 | fa953c483a (P2) | - (notation bridge) | no |
| 14 | 92e1ae24ef (P4) | - (joint adapter) | no |
| 15 | 25300827fc (P4) | - (joint decoder) | no |
| 16 | 38e4a290b0 (P5) | - (joint decoder) | no |
| 17 | 8e909cdca4 (run 8, T) | - (a header comment) | no |
| 18 | 2efc3a0315 (run 8, B) | `--dump-vl` (the voice view is built from the notes of staves not excluded) | the copy runs on every score, the exclusion never: no staff is excluded. Equal expected |
| 19 | bdf3cbe4eb (run 9, S), "tool (run 9, S): the span study's diagnostic flag --span-study (run 8's S-1, its test corrected in check_facts)"; `tools/batch_analyze.cpp`, additions only | - ; **runs**: two tests that `--span-study` was not given | no |
| 20 | 4df1072099 (run 9, F), "perf (run 9, F): P5 removed: the decoder's content scoring back on the calling thread, its thread-count setting and its tests removed"; `tools/batch_analyze.cpp` (the span study's header line), `joint/jointdecoder.cpp`, `.h` | - | no |

**For attribution (act 5 step 3):** an expected difference points to row 5 (`28b050e76d`, parent `bc2f85900b`). For an
unexpected one, the rows to build first are, per flag:

| Flag | Rows that reach its output |
|---|---|
| `--dump-fullspine` | 6, 10, 11, then 7, 4, 9 |
| `--decode-keymode` | 6, then 4, 9 |
| `--decode-chords` | 6, then 7, 4, 9 |
| `--reachback-ab` | 6, then 7, 4, 9 |
| `--diagnose-measures` | 5, 3, 2, then 7, 4, 9 |
| `--dump-key-candidates` | 5, 2, then 7, 4, 9 |
| `--dump-region-keymargin` | 2, then 7, 4, 9 |
| `--dump-vl` | 18, then 9 |
| `--dump-fanout` | 7, 4, 9 (no commit changed its writer) |
| `--dump-joint-probe` | 12, then 7, 4, 9 |

## Not provable by an old-against-current run
The old state refuses or lacks these, so there is no old output to compare:
- `--dump-param-defaults` (row 10);
- the four override-bar names in `--param-override` (row 10: `fineGrainOverrideBaseBar`,
  `fineGrainOverrideConfidenceScale`, `modulationOverrideBaseBar`, `modulationOverrideConfidenceScale`);
- `--fullspine-fire-trace` and `--dump-manifest` (row 11);
- `--joint-probe-key-menu` (row 12);
- `--span-study` (row 19).

At the old state an unknown option was taken as a path, not refused (row 8), so running one there would write the
standard output into a file of that name: do not run them on the old build.

`--help` is left out: its text changed by design (rows 1, 5, 7, 9 to 12, 19). Rows 7, 8 and 9 also changed error
handling (the unknown-preset message, unknown options, a failed write), which these commands do not reach.
