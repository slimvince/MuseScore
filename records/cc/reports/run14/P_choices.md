# P: what goes and what is changed, with the reason

## Goes, whole file (57)

- `tools/stage5_fit_driver.py`: fits the old scorer's constants (inventory F)
- `tools/theta_fit.py`: fits the old override thresholds (inventory F)
- `tools/stage5_2_2b_dlc_probe.py`: measures old gates with --param-override (inventory F)
- `tools/stage5_2_2b_snapshot_preview.py`: measures old gates with --param-override (inventory F)
- `tools/stage5_2_2c_byteproof.py`: proof of an old retirement, through the fit driver (inventory F)
- `tools/stage5_2_2d_surface.py`: sweep of old constants (inventory F)
- `tools/stage5_15_13_population.py`: population of old readings, through the fit driver (inventory F)
- `tools/c1_gen_devbed.py`: named in the brief: makes the old key decoder's development set
- `tools/c1_gen_substrate.py`: makes old dumps for the old calibration (inventory F; K)
- `tools/c1_reliability.py`: reliability of the old confidences (inventory F)
- `tools/cc_e0_fullspine_measure.py`: runs batch_analyze's old modes or options (inventory F); nothing left to run
- `tools/cc_eg2_probe.py`: compares two arms of the old full-spine (inventory F). No staying script imports it; merge_runs has lived in a8_rebaseline_measure.py since run 6
- `tools/cc_stepM_l5_measure.py`: runs batch_analyze's old modes or options (inventory F); nothing left to run
- `tools/cc_layer4_chord_baseline.py`: runs batch_analyze's old modes or options (inventory F); nothing left to run
- `tools/decode_chord_corpus.py`: runs batch_analyze's old modes or options (inventory F); nothing left to run
- `tools/decode_keymode_corpus.py`: runs batch_analyze's old modes or options (inventory F); nothing left to run
- `tools/check_parity.py`: runs batch_analyze's old modes or options (inventory F); nothing left to run
- `tools/survey_1pc_dominant_slices.py`: runs batch_analyze's old modes or options (inventory F); nothing left to run
- `tools/refresh_divergence_20260424/corpus_sweep.py`: named in the brief: runs --dump-regions notation-*
- `tools/classify_key_disagreement.py`: runs batch_analyze's old modes or options (inventory F); nothing left to run
- `tools/measure_joint_probe.py`: runs batch_analyze's old modes or options (inventory F); nothing left to run
- `tools/measure_fanout.py`: runs batch_analyze's old modes or options (inventory F); nothing left to run
- `tools/compare_l6_oracle.py`: runs batch_analyze's old modes or options (inventory F); nothing left to run
- `tools/compare_progressions_oracle.py`: runs batch_analyze's old modes or options (inventory F); nothing left to run
- `tools/run_diag20_targeted.py`: named in the brief: runs --diagnose-measures
- `tools/notation_seams/classify_dualarm.py`: classifies old against record output (inventory F); its generated reports stay
- `tools/notation_seams/reconcile_switch_goldens.py`: one-time reconciliation at the switch from the old arm (inventory F)
- `tools/cc_oi170_measure_artifact.sh`: K; measures the old key-collection probe through --legacy-analysis
- `tools/stage5_2_2e_liveness.py`: K; liveness of old constants
- `tools/stage5_2_2b_evidence.py`: named in the brief: evidence on the old gates
- `tools/stage5_2_2b_jointfit.py`: named in the brief: fit of the old constants
- `tools/stage5_2_2b_surface.py`: named in the brief: sweep of the old constants
- `tools/stage5_2_2c_sweep.py`: named in the brief: sweep of the old constants
- `tools/stage5_2_2d_sweep.py`: named in the brief: sweep of the old constants
- `tools/analyze_diag20.py`: L.6, decided: goes. It reads the output of run_diag20_targeted.py, which goes
- `tools/audit/l3/measure_l3_firerate.py`: K; runs --decode-keymode under --legacy-analysis
- `tools/calibration_fit.py`: fits calibration maps of the old confidences from c1_reliability's tables; imports c1_reliability
- `tools/conformal_check.py`: checks the old calibration; reads only calibration_fit's inputs
- `tools/l15_split.py`: splits the old key decoder's readings; input only from old dumps
- `tools/cc_oi168_probe_report.py`: report on an old signature probe of the old analyzer
- `tools/cc_layer3_sweep_grade.py`: reads only *.decode.json, which only --decode-keymode writes
- `tools/diag_iter8_bir_false.py`: L.6, decided: goes. It measures which of the old analyzer's temporal gates could mend its inversion errors
- `tools/term_inventory/gen_term_inventory.py`: lists the old analyzer's scoring terms by opening chordanalyzer.h/.cpp, postscoringgates.cpp and sectionanalyzer.cpp, which are deleted. Its outputs term_inventory.csv and term_inventory_summary.json stay (cited by records)
- `tools/test_batch_analyze_B5.py`: every check is of an old dump, except the joint key menu (M takes over its content: X deletes this file only after M's patch) and --dump-manifest, which test_batch_analyze_B2_2.py now checks on --dump-vl
- `tools/tests/test_check_parity_launcher.py`: tests check_parity; its launcher cases live on in tests/test_run_bach_preset_launcher.py (timeout, refused option, missing score)
- `tools/tests/test_legacy_callers_give_the_flag.py`: K's test of the old flag; its run_dlc_baseline cases that survive live on in tests/test_run_dlc_baseline.py
- `tools/tests/test_measure_joint_probe_pedal.py`: tests measure_joint_probe.py
- `tools/tests/test_measure_joint_probe_summary.py`: tests measure_joint_probe.py
- `tools/tests/test_measure_fanout_cap.py`: tests measure_fanout.py
- `tools/tests/test_stage5_fit_driver_guards.py`: tests stage5_fit_driver.py
- `tools/tests/test_c1_phrase_end_targets.py`: tests c1_reliability.py
- `tools/tests/test_calibration_family_reads.py`: tests calibration_fit.py and its family
- `tools/tests/test_reliability_direction.py`: tests c1_reliability.py
- `tools/tests/test_theta_fit_admissibility.py`: tests theta_fit.py
- `tools/tests/test_theta_fit_reads.py`: tests theta_fit.py
- `tools/tests/test_theta_fit_squash_note.py`: tests theta_fit.py
- `tools/tests/test_compare_progressions_oracle_matcher.py`: tests compare_progressions_oracle.py; its matching cases are now in tests/test_key_change_matcher.py, on the matcher itself

## Goes in part (X removes)

- `tools/run_bach_preset.py`: LEGACY_ONLY_OPTIONS, the ten old options and --legacy-analysis in main() (arguments, checks, extra_flags), the ARM_LEGACY branch of requested_arm, and their comments (for_X-1.patch)
- `tools/run_dlc_baseline.py`: --legacy-analysis, --param-override and the two matching parameters of _run_one (for_X-1.patch)
- `tools/cc_layer3_keymode_baseline.py`: _directional; from the CHARACTERIZATION SCAFFOLD heading down to main(): _CHURCH_MODE_PREFIXES ... characterize_main, _MODE_TONIC_OFFSET ... decompose_main; options --decode-dir, --characterize, --corpus-xml-dir, --decompose (for_X-1.patch)
- `tools/test_batch_analyze_default_arm.py`: LEGACY_ONLY, refused(), checks 2 and 3 (for_X-1.patch)
- `tools/test_batch_analyze_B1.py`: check_repeated_measure_number, check_single_measure_number, check_key_candidates_missing_tick and the --legacy-analysis in every run; the staff-eligibility checks are M's to move
- `tools/tests/test_run_bach_preset_arm.py`: test_legacy_analysis_asks_for_the_old_arm_and_is_passed_through, test_an_old_option_needs_the_flag_and_empties_nothing, the --legacy-analysis case of test_the_other_arm_in_the_output_stops_the_run (for_X-1.patch)
- `tools/tests/test_run_bach_preset_report.py`: class FullspineNoOverrideNeedsTheDump (for_X-1.patch)
- `tools/notation_seams/README.md`: the commands of the P6 capture and classifier (for_X-1.patch)

## Changed (P-1.patch)

- `tools/characterise_bir_false.py`: --expect-arm's default was the old analysis's arm; now the joint one, as a8's. A behavior change of the command's default only (a8 passes its own value). Test: tests/test_characterise_bir_false_reading.py, MainArmDemandTests. The old case sets the brief names are not in this file; they are in BUILD_AND_TEST.md (Corpus Regression Check)
- `tools/analyze_inversion_errors.py`: dropped INVERSION_SUSPICION_MARGIN (a copy of an old preference's default) and the blocker analysis, which ran only on regions carrying chordScoreMargin, a field the joint writer never emits. Output on tools/corpus/baroque unchanged but for the sentence that lists what is not computed
- `tools/audit/hardening_battery.py`: its calibration and --fixture gates run calibration_fit.py and stage5_fit_driver.py, which go; both gates dropped, the rest renumbered
- `tools/a8_rebaseline_measure.py, compare_analyses.py, compare_rn.py, dcml_parser.py, dcml_joint_grade.py, run_validation.py, run_bach_preset.py`: comments and docstrings only: they named going scripts as present callers
- `tools/test_batch_analyze_span_study.py`: the 'beside another dump' refusal is checked with --dump-vl instead of --dump-fullspine
- `tools/test_batch_analyze_B3.py`: the unwritable-output check uses --dump-vl instead of --decode-keymode
- `tools/test_batch_analyze_B2_2.py`: no longer passes --legacy-analysis (not needed); new check of --dump-manifest on --dump-vl
- `tools/tests/test_characterise_bir_false_reading.py`: the default is now the joint arm
- `tools/tests/test_cross_language_constants.py`: the INVERSION_SUSPICION_MARGIN check goes with the constant and with the C++ preference
- `tools/tests/test_dcml_root_conventions.py`: the local-key case read compare_l6_oracle; it now reads dcml_joint_grade.annotation_local_key, the staying reader, with the same expected values
- `tools/tests/test_key_change_matcher.py`: the cases that went through compare_l6_oracle and compare_progressions_oracle now call key_change_matcher itself
- `tools/tests/test_eg2_oi125_probe_inputs.py`: cc_eg2_probe's class dropped; the oi125 probe's kept
- `tools/tests/test_x3_merge_runs.py`: the check that cc_eg2_probe keeps no copy dropped
- `tools/tests/test_x3_wir_source_stamp.py`: classify_key_disagreement's class dropped
- `tools/tests/test_layer3_layer4_wir_calls.py, test_wir_transposed_pc.py`: cc_layer4_chord_baseline's cases dropped; layer 3's kept
- `tools/tests/test_run_bach_preset_score_files.py`: measure_joint_probe's source check dropped
- `tools/tests/test_metric_primitives_l0l1.py`: comment and docstring only
- `tools/tests/test_run_bach_preset_launcher.py`: NEW: the launcher cases of test_check_parity_launcher.py that are about the staying launcher
- `tools/tests/test_run_dlc_baseline.py`: NEW: the run_dlc_baseline cases of test_legacy_callers_give_the_flag.py that survive

## Stays, looked at

- `tools/run_dlc_baseline.py`: K's one staying script: it is the wave-1 baseline of the joint analysis
- `tools/batch old readers: iterNN_*, diag_*, survey_*, enumerate_* scripts not listed above`: read .ours.json or committed data only, use no old option and import nothing that goes
- `tools/diag_iter8_gates_detailed.py, stage5_2_2b_analyze.py, stage5_2_2c_3way.py, stage5_2_2c_winnerdiff.py, refresh_divergence_20260424/compare.py`: on no list. The two stage5_2_2c scripts compare any two corpora; the other three are post-processors of the old analysis's data that still run on committed data. NOT marked; the session may decide to add them
- `tools/validate_slices_corpus.py`: needs --validate-slices only (X-9)
- `tools/key_change_matcher.py, tools/producer_key_modes.py`: no staying program calls key_change_matcher after the deletion (its test does); producer_key_modes is read by test_metric_primitives_l0l1.py
- `tools/param_manifest.json`: read by tools/audit generators
- `tools/calibration_maps/, tools/fit_ledgers/, tools/stage5_split_registry.json`: data. Without a program that reads them after the deletion, except fit_ledgers (stage5_2_2b_analyze.py). NOT marked

## tools/audit

Changed: `hardening_battery.py`. Goes: `l3/measure_l3_firerate.py`.

Every other tools/audit script only names what goes, as text it writes or as a comment, and neither imports nor runs it:
`decisions/gen_phase1w_legacy_verification.py`, `gen_pass2_sample_l5.py`, `l3/gen_l3_dispositions.py`,
`l4/pass1_decoder_aggregate_decode.py`, `l4/pass1_decoder_aggregate_fullspine.py`, `l4/pass1_oracle_dispositions.py`,
`l5/gen_grading_fitting_dispositions.py`, `l5/gen_harness_dispositions.py`,
`notation_surface/gen_notation_surface_audit.py`, `specaudit/bundle47_pass2_sweep.py`, `specaudit/p2_pass2_sweep.py`,
`specaudit/p3_pass2_sweep.py`, `specaudit/pass2_sweep.py`, `gen_inventory.py`. They are generators of dated audits; they were left as they are.
The two l4 aggregators read stored dumps and say in a comment which command made them.

`corpus_arm_stamp.py` imports run_bach_preset and characterise_bir_false for the arm names and the validation only, and keeps working.
`gen_inventory.py` reads the list of tracked files and matches its own table against it, so a deleted file simply no longer matches; its table still names deleted files as history.

Proof: the 91 tools/audit scripts with `--check` (all but the shell guard, two helpers and the two apply_* ones) and register_lint were run in the worktree at the landing
commit and with P-1, for_X-1 and the deletions in place (audit_start.json, audit_x.json, compared by audcmp.py): same exit code and same closing
output (last 1500 characters) for every one. 40 exit 0 in both; the others already stop, are stale or time out at the landing commit in the worktree. register_lint takes no --check; run plainly it passes at the landing commit and with P-1.
One of them (which one was not traced) rewrites tools/audit/decisions/verbatim_subject_consistency.json even with --check; restored, not in the patch.
