# K3, the When in Rome pickup check: the result

Written by piece K3 of `records/cc/instructions/cc_instruction_audit_bundle47_closing_2026_12_21.md` (§K3 items 4 and
5), 2026-12-21T13:33:33+01:00, at HEAD `fa09697d9acb0bd02d4ad32dd30997082f92c50e` (the landing commit). The prediction,
`prediction.md` beside this file, was written at 13:31:38, before either run.

## The commands run, and their exits

Each from Git Bash in `c:/s/MS`, with `QT_QPA_PLATFORM=offscreen` (what `run_bach_preset.py`'s `_qt_subprocess_env`
sets) and `<K3>` the piece's scratch folder `C:/Users/vince/AppData/Local/Temp/claude/s/907079824225/scratchpad/K3`.
The arguments are those `run_bach_preset.py` `_run_batch_analyze` gives (lines 321 to 322: score, output,
`--preset <preset>`, then its extra flags; its default preset is `Baroque`, line 408; the joint arm adds
`--joint-inference <dir>`, line 545). No build was made: the binary is `ninja_build_rel/batch_analyze.exe` as found.

1. `python tools/audit/changed_paths.py > <K3>/changed_before.txt`: exit 0.
2. Default arm: `ninja_build_rel/batch_analyze.exe "C:/s/MS/tools/dcml/bach_chorales/MS3/001 Aus meines Herzens
   Grunde.mscx" "<K3>/001_default.ours.json" --preset Baroque`: exit 0, stderr empty.
3. Joint arm: the same with output `<K3>/001_joint.ours.json` and `--joint-inference "$(cygpath -am
   tools/joint_estimator)"` (`C:/s/MS/tools/joint_estimator`): exit 0, stderr empty.
4. `python tools/audit/changed_paths.py > <K3>/changed_after.txt`: exit 0. Compared with step 1, the only new record is
   `tools/audit/specaudit/bundle47_closing/` (this piece's `prediction.md`, written before the runs); no tracked file
   changed, so neither run wrote into the working tree.
5. `python -I <K3>/pickup_check.py C:/s/MS <K3>/001_joint.ours.json <K3>/001_default.ours.json
   C:/s/MS/tools/audit/specaudit/bundle47_closing/pickup/pickup.csv <K3>/pickup_notes.txt` followed by the three
   committed corpus files `tools/corpus/{baroque,default,jazz}/bwv269.ours.json` (read only, written to the notes
   only): exit 0, `pickup.csv rows: 12`.

The script imports the grader's modules with `sys.path` set to `tools/`, loads each output with
`compare_analyses.load_analysis`, loads the When in Rome regions exactly as `a8_rebaseline_measure.measure_preset`
does (`dcml_parser.load_wir_regions(str(a8_rebaseline_measure.WIR_DIR), stem)`, stem `bwv269`, the stem
`find_wir_file` maps to `Chorales/001`), and resolves them with `_infer_ticks_per_beat`, `_build_measure_anchors` and
`_dcml_time_spans(ours_regions, wir_regions)`, as `build_piece_grid` calls it (`a8_rebaseline_measure.py` line 234). It
also calls `compare_rn.grid_score_regions` and `compare_rn._active_index_at`, to show which label a cell is graded
against. It re-implements nothing of the grader; the true ticks come from the score (first measure `len="1/4"` under
3/4: pickup 480 ticks, its note at tick 0 is beat 3; a full measure 1,440 ticks).

## What the table shows against the prediction

`pickup.csv`, 12 lines (two arms, the six When in Rome labels of measures 0 to 2):

| Label | True | Joint, predicted | Joint, resolved | Default, predicted | Default, resolved |
|---|---|---|---|---|---|
| m0 b3 I | 0 | 960 | **960** | -480 | **-480** |
| m1 b2 IV6 | 960 | 960 | 960 | 480 | 480 |
| m1 b3 V6 | 1440 | 1440 | 1440 | 960 | 960 |
| m2 b1 I | 1920 | 1920 | 1920 | 480 | 480 |
| m2 b2 V | 2400 | 2400 | 2400 | 960 | 960 |
| m2 b3 vi | 2880 | 2880 | 2880 | 1440 | 1440 |

**Every tick is as predicted, on both arms.** The objects behind it, from `<K3>/pickup_notes.txt`:

- **Joint arm.** The first region reads `measureNumber` 0, `beat` 1.0, tick 0 (the metrical grid's pickup measure 0,
  `jointfactadapter.cpp` line 173); the anchors are m0 -> 0, m1 -> 480, m2 -> 1920. So m0 b3 resolves to
  0 + 2 x 480 = 960, the start of the next label (m1 b2 IV6): **the pickup label is placed one label late**, its span
  (960, 1440) the same as the IV6's. In the grid, ticks 0 to 960 have no When in Rome span (`unscored` 960), and the
  cell 960 to 1440 is graded against the I of m0 (`_active_index_at` returns the first containing span), where our
  region is C major (IV6) and the true label is IV6: a cell that should be `exact` is graded `root_err`
  (`compare_rn.classify_pair` on our region at tick 960 gives `root_err` against m0 b3 I and `exact` against m1 b2
  IV6, a one-off `python -I -c` call in this piece's session, exit 0).
  Measures 1 onward resolve exactly. The comment above `EXTRAPOLATION_BEATS_PER_MEASURE` (lines 248 to 252: our
  regions start at measure 1) does not hold on the joint arm: there the pickup is anchored, so `_dcml_tick_for` never
  extrapolates it, and the comment's own premise is the one the joint writer breaks.
- **Default arm, on this `.mscx`.** The first region reads `measureNumber` 1 (the `.mscx` marks no measure irregular,
  so `locateMeasureByTick` counts the pickup as 1); anchors m1 -> 0, m2 -> 480, m3 -> 1920. So When in Rome's m1 meets
  our pickup and every label from m1 on is placed one numbered measure early; m0 b3 is extrapolated to -480. On this
  input the default arm's alignment is wrong throughout (grid: `exact` 3,600, `root_err` 24,720 of 30,240 scored),
  not only at the pickup. **This is not the grader's input** (below); it is recorded, not judged.
- **The grader's own input, read only.** The graded corpus `tools/corpus/<preset>/` is made by `run_bach_preset.py`
  from `tools/corpus/<stem>.xml`, not from the `.mscx`. Its committed `bwv269.ours.json` in `baroque`, `default` and
  `jazz` each carries `analysisPath` `joint` and `source` `bwv269.xml` (the `baroque` manifest: `inference_arm`
  `joint`), its first region `measureNumber` 0, `beat` 1.0, tick 0, and resolves m0 b3 to 960 with the same spans,
  the same `unscored` 960 and the same cell 960 to 1440 graded against the I. So the misplacement is in the graded
  corpus itself, on all three presets. `tools/corpus/` is git-ignored, so those files carry no commit of their own;
  the fresh joint run at the landing commit gives the same numbering, which is what bears on the question.

## Whether the misplacement reaches the graded number

Yes, on this chorale. `a8_rebaseline_measure.py` (the When in Rome grader of gate block (A), whose default arm is
`joint`, `EXPECT_ARM_DEFAULT`) reaches `_dcml_time_spans` by two paths, and both carry the misplaced span:

1. `build_piece_grid` (line 234, `cmp._dcml_time_spans`) builds the union-of-boundaries grid; `PieceGrid.add_cell`
   grades each cell, and `measure_preset` sums them into every respect of the summary: root (`b_root_agree`,
   `b_root_dis`, and the class split `b_cls_a_*`, `b_cls_b_*`), Roman numeral (`b_rn_*`), key against the global and
   the local key (`b_key_*`, `b_key_*_local`), the music21-filtered variant (`a_*`), `scored_dur` and
   `unscored_dur`, and the failing-cell and failing-run enumerations. Its self-check oracle
   `compare_rn.grid_score_regions` (`compare_rn.py` line 735) calls the same resolver, so the assertion that the two
   agree cannot see it.
2. `batch_gate_cases` (line 276, `cmp.align_dcml_regions`, which calls `_dcml_time_spans` at `compare_analyses.py`
   line 701 in its default `time-overlap` mode) gives `batch_gate_count` and the mapping.

On bwv269 the effect is 960 ticks moved from scored to unscored, and one 480-tick cell graded against the wrong label.
How far it reaches over the corpus was not measured: by the code, every chorale whose first measure is shorter than
its time signature has its pickup numbered 0 on the joint arm, and every When in Rome label in measure 0 then resolves
late by the pickup's missing length (nominal minus actual); paste 2's report gives 324 chorale analysis files with an
`m0 b` line, a number this piece did not recount. Other readers of the same resolver, named only, not traced:
`git grep -l -e _dcml_time_spans -e align_dcml_regions HEAD -- tools ':!tools/audit'` lists 68 files (code, the
resolver's own file, and JSON artifacts that name it), among them `characterise_bir_false.py`,
`classify_key_disagreement.py`, `measure_joint_probe.py`, `oracle_root_metric.py`, `theta_fit.py`, six tracked
`tools/cc_*` files the Grep tool does not see (`cc_e0_fullspine_measure.py`, `cc_eg2_probe.py`,
`cc_layer3_keymode_baseline.py`, `cc_layer3_sweep_grade.py`, `cc_layer4_chord_baseline.py`, `cc_stepM_l5_measure.py`),
and `joint_estimator/gen_note_tables.py` (the ground-truth segments of the joint estimator's note tables, resolved by
`_dcml_time_spans`).

## Notes

- The prediction held in every tick, so the result raises no surprise and no STOP. The question was owed as
  UNVERIFIED (paste 2's report §10.4; the adjudication of paste 2, §4 item 7); it is now measured on one chorale.
- An earlier probe of the same mapping exists: `tools/joint_estimator/gen_wir_alignment_probe.py` (OI-184, dispatch
  of 2026-07-19), which swept whole-piece offsets against the then committed Default reference. It was not read
  beyond its docstring, and its result was not opened.
- Seen in passing, not examined: the joint arm's first region (tick 0) carries `bassPitchClass` null and `bassIsRoot`
  false in both the fresh run and the committed corpus file, though the default arm finds the bass G2 there.

pickup check: joint arm m0 b3 -> tick 960 (true 0); default arm -> tick -480 (true 0); misplaced on the joint arm: YES; it reaches the a8 grader through build_piece_grid and align_dcml_regions, and the committed joint corpus file of bwv269 shows the same span on all three presets
