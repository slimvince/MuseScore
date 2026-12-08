# CC report — the working method's stage 1: the resumed run (2026-12-08)

> Carried out from `records/cc/instructions/cc_instruction_working_method_stage1_resume_2026_12_08.md` (the resume
> dispatch), which runs acts 3 to 8 of `records/cc/instructions/cc_instruction_working_method_stage1_landing_2026_12_08.md`
> (the first dispatch). Model `claude-opus-5-5`. Nothing here changes the analysis.
>
> **Outcome in one line:** commits R1 and R2 landed, the baseline held, the trial swap changed the result of 16 guard
> runs, 12 of them could not be pointed at `docs/rules`, so the swap was undone and **not committed**. The guard state
> was committed after the undo.

## 1. First checks

- **Start time:** 2026-12-08T13:06:08+01:00.
- **Start commit:** `.git/HEAD` read `ref: refs/heads/master`; `refs/heads/master` and `refs/remotes/origin/master`
  both read `f5a66a862efaaad5b222bf2f68dc914c959d6900` (commit B of the first run), as required.
- **Pin of the resume dispatch:** `02f777697be3549d7ac9467d9684f76dc8f17157`.
- **Session-start read:** all three files unchanged since the start commit, so not read:

  | File | Blob at start commit = working tree | Blob size | Lines ending in CR | Sum | Expected |
  |---|---|---|---|---|---|
  | `STATUS.md` | `ff151de4e3ada8c213dc080e794438a093c357c1` | 12,041 | 0 | 12,041 | 12,041 |
  | `DECISIONS.md` | `262c97c150468dd674368ff5b53ebc98ac5762d0` | 119,831 | 772 | 120,603 | 120,603 |
  | `tools/audit/nongating_apparatus_rows.json` | `f398a27c8c380a1914e74898a9d627b75380a2ed` | 175,758 | 2,651 | 178,409 | 178,409 |

- **Working tree:** `changed_paths.py` listed 399 records. Tracked modifications: `records/cowork/progress.md` and
  `tools/audit/claude_md_finer_archive.json` (the permitted exception: working tree and start commit both
  `1df4f20771b6782cbb965c293db4d445bc7ec892`). Untracked under the stop-class directories: only the resume dispatch and
  `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (not landed, not
  a stop). Every hash in the resume dispatch's §2 check 6 printed its expected value: `progress.md` `2fae6294…`,
  `CLAUDE.md` `60d00376…`, the standing file `92c9db17…`, the `CLAUDE.md` draft `492f5d86…`, the standing-file draft
  `b50c2d9f…`, `evidence_pin_membership.json` `28e0d49d…`, `gen_evidence_pin_membership.py` `2aeed1b3…`. No stop.
- **Listed, not landed, not a stop:** `Claude outputs/`, `Codex research inventory/`, `docs/research_papers/desktop.ini`,
  `docs/research_papers/polyph9-release/`, `docs/research_papers/rowe`, two PDFs under `external resarch summary/`,
  the session-18 instruction file named above, about 390 entries under `scratch_artifacts/`, and
  `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`. (`tools/audit/changed_paths_establishment.json`,
  which the first dispatch expected among these, was not listed.)

## 2. Commits

| Name | Commit | `--stat` |
|---|---|---|
| A (first run) | `d599f6fbbf555d875aa164e0431587d92f4a8082` | — (landed by the first run) |
| B (first run) | `f5a66a862efaaad5b222bf2f68dc914c959d6900` | — (landed by the first run) |
| R1 | `ec5b65e4492559be3f6e549d5b893437534d39c9` | `records/cc/instructions/cc_instruction_working_method_stage1_resume_2026_12_08.md` added, 128 lines; `records/cowork/progress.md` modified, 56 lines changed; 2 files |
| R2 | `029785a68974e9c9e72c0c3f2284e4d3eb30afa3` | `tools/audit/evidence_pin_membership.json` only, 8 insertions, 1 deletion |
| guard state | `31ee8f7449f20f55a9ba10afcc50001ceb0b6ae4` | `tools/audit/guard_state.json` only, 2 insertions, 2 deletions |
| C, D | not made | the stop path was taken |

Every push was verified: `refs/heads/master` and `refs/remotes/origin/master` both held the new commit.

## 3. Act R2 — the stale artifact brought up to date

The writing run printed `ruling records read 339` and `members 8 — pinned 6, UNRESOLVED 0`, exit 0. The new blob is
`b4564d238cfdee44e16a9834ae9855c2e858161b`. A comparison script, which read only scratchpad copies of the old blob
(`28e0d49d…`) and the new one, found exactly the three expected differences and nothing else:

- `counts` → `ruling_records_read`: 335 → 339;
- the `ruling_records_read` list: nothing removed, and exactly the four ruling records of 2026-12-08 added
  (`…_redesign_first_sitting.md`, `…_retrospective_ratification_sitting.md`, `…_retrospective_route_sitting.md`,
  `…_working_method_redesign_sitting.md`);
- `named_in_a_ruling_record_but_not_generated` → `documents`: the old entries unchanged, plus one new key,
  `cowork_retrospective_route_surface_2026_12_08.md`, whose value is
  `["records/cowork/rulings/cowork_rulings_2026_12_08_retrospective_route_sitting.md"]`.

Script result: PASS. `--check` then exited 0 with first line `the evidence pin's class membership re-derives`.

## 4. Act 3 — the baseline run (B1) against the start

B1: 78 runs, 65 passing, 13 failing, 5 not run, 25 historical — the same summary as the start commit's guard state
(`7687453b…`), with the same 13 failing tools. `the_population` → `unclassified_candidates` is empty in both. **No run
passed at the start and failed in B1, so no stop.** Two differences, both listed and not a stop:

1. `gen_evidence_pin_membership.py --check` (PASS in both): stdout `ruling records read 335` → `339`, as the resume
   dispatch expected.
2. `gen_filing_convention_application.py --check` (FAIL in both, as at the start): its stderr list of derived
   candidates with no authored verdict grew from 23 to 24 entries. The one added is
   `records/cc/instructions/cc_instruction_working_method_stage1_landing_2026_12_08.md`, the first dispatch, landed in
   commit A. Nothing removed; the other stderr lines are identical.

## 5. Act 4 — the trial swap (B2) and D

Both `git mv -f` commands succeeded; `CLAUDE.md` then hashed to `492f5d86…` and the standing file to `b50c2d9f…`, as
required. B2: 78 runs, 55 passing, 23 failing. **D, the runs whose exit code, verdict, stdout or stderr differ between
B1 and B2, has 16 members.** Ten of them passed in B1 and fail in B2. No run is in D because of the standing file: no
file under `tools/`, `hooks/`, `.claude/` or `reading_pass/tools/` names it (see §7).

## 6. Act 5 — each run in D

The test for "can be pointed": (1) the tool opens the working-tree `CLAUDE.md` through one path constant on one line;
(2) every heading or quoted string it looks for occurs in exactly one `docs/rules` file, the same file for all of them;
(3) with only that constant changed, the tool alone gives B1's exit code, and every differing stdout line contains
`CLAUDE.md` or `docs/rules/`.

**Could be pointed (all three conditions held; reverted afterwards on the stop path):**

| Run | Where it opens the file | What it looks for | Pointed at | Result alone |
|---|---|---|---|---|
| `tools/audit/local_patches_check.py` (no arguments) | constant `CLAUDE_MD`, line 61; read at line 115 | heading `## Local patches — do not revert`, then its `###` subsections and `**File:**` fields | `docs/rules/local_patches.md` (the heading occurs only there) | exit 0, stdout identical to B1 |
| `tools/audit/local_patches_check.py --establish --check` | the same | the same | the same | exit 0, stdout identical to B1 |
| `tools/audit/decisions/gen_true_half_reach.py --check` | constant `CLAUDE_MD`, line 42; read at line 140 | anchors `**★ HOW FAR THE DOC-SYNC HALF REACHES INTO A DOCUMENT'S ACCOUNT OF ITSELF` and `**★ AND IT BEARS ON A GATE VERDICT` (lines 51–52) | `docs/rules/conventions.md` (both occur only there) | exit 0, stdout identical to B1 |
| `tools/audit/decisions/gen_true_half_reach_rows.py --check` | imports `locate_ruling` from `gen_true_half_reach.py` (line 61), so it opens the file through that tool's constant; no edit of its own | the same two anchors | through the row above | exit 0, stdout identical to B1 |

**Could not be pointed — the list the next decision needs:**

| Run | B1 → B2 | Where it opens the file | What it looks for | Condition that failed |
|---|---|---|---|---|
| `tools/audit/gen_specification_document_set.py --check` | PASS → FAIL | constant `CLAUDE`, line 110; read at line 803 | five deciding-clause anchors of decisions-register rules (h), (i), (k), (k1) (lines 129–135); all five occur only in `docs/rules/decisions_register.md` | **(3)**: pointed alone it exits 1, `STALE: specification_document_set.json does not re-derive` — the artifact records each clause as `CLAUDE.md:<line>` (line 828). Restored at once. |
| `tools/audit/gen_session_start_read_size.py --check` | PASS → FAIL | `at_tree("CLAUDE.md")` line 633 and `git_show(rev, "CLAUDE.md")` line 637 (git revisions), plus name comparisons at lines 603 and 725 | rule (a)'s clause, the membership block (*"Always read these two files…"*, now in `build_and_test.md`), and the six session-start spans | **(1)** literal at several lines and read at git revisions; **(2)** the six spans now sit in six different `docs/rules` files. B2: `STOP: rule (a)'s clause could not be located in CLAUDE.md`. |
| `tools/audit/gen_defense_share.py --check` | PASS → FAIL | `reader.at_tree("CLAUDE.md")` line 394, measured through `gen_session_start_read_size.measure` | the six session-start spans and the defense markers inside them | **(1)** and **(2)**, as the row above; B2 raises the same Stop from the imported tool. |
| `tools/audit/gen_derivation_boot_pack.py --check` | PASS → FAIL | `"file": "CLAUDE.md"` in authored passage records (lines 4290–4525, 4705) and `ARCHIVE_OF` (line 8027) | passages located by anchor; B2 stops on `**Delegation pointer` (now `guiding_principles.md:281`) | **(1)**: the path is held in many data records, not one constant. |
| `tools/audit/decisions/gen_retired_subject_moves.py --check` | PASS → FAIL | through the imported `gen_home_classification` and `gen_phase1p_delegation_bar` (lines 63–66); compares `home_document(e) == "CLAUDE.md"` at line 250 | the delegation anchor `The ratified contract for the ORDER OF WORK from here to the precision phase` (now `guiding_principles.md:282`) | **(1)**: a list of surfaces in another module, and a name comparison on data. |
| `tools/audit/decisions/gen_reads5_repack.py --check` | PASS → FAIL | through `gen_phase1m_measurements.RATIFIED_SURFACES` (used at line 156; the list is at that module's line 66 — a historical-record tool, imported, not run) | it counts the lines of the ratified surfaces, `CLAUDE.md` among them; B2: `STALE: reads5_repack.json does not re-derive` | **(1)**: a list in another module; it measures the whole file. |
| `tools/audit/decisions/gen_phase1p_delegation_bar.py --check` | FAIL → FAIL (stderr changed) | `RATIFIED_SURFACES` list, line 95; read at line 783 | anchors `Read \`docs/scoring_model.md\` at the start of any session` (now `scoring_model_rules.md:8`) and `The ratified contract for the ORDER OF WORK…` (now `guiding_principles.md:282`) | **(1)** a list, not one constant; **(2)** the anchors are in two different files. |
| `tools/audit/decisions/gen_home_classification.py --check` | FAIL → FAIL (stdout and stderr changed) | through `gen_phase1p_delegation_bar` (import at line 129) | `The ratified contract for the ORDER OF WORK…` | **(1)** and **(2)**, inherited from the tool above. |
| `tools/audit/decisions/gen_cluster_dispositions.py --verify` | FAIL → FAIL (stdout changed) | the `home` field of each entry in `backbone_decisions.json` (read at line 348) | each register entry's verbatim quote at its cited home; in B2, 59 entries homed in `CLAUDE.md` are not found (473/477 → 414/477) | **(1)**: the path is taken from a data file. |
| `tools/audit/decisions/reaim_home_anchors.py --check` | PASS → PASS (stdout changed) | the `home` field in `backbone_decisions.json` (lines 58–75) | line drift of each cited home; 74 → 27 drifted | **(1)**: the path is taken from a data file. |
| `tools/audit/gen_phase3_gate_partition.py --check` | FAIL → FAIL (stdout changed) | `"file": "CLAUDE.md"` in authored quote records (lines 73 and 543) | two phase-2 clause quotes at expected lines 1149 and 1154 | **(1)**: the path is held in data records. |
| `tools/audit/prune_at_amendment_lint.py --check` | PASS → PASS (stdout changed) | the file list `gen_governing_surface_spans.FILES` (line 175), with `ENROLLED_SCOPE` (line 85) and a name comparison at line 122 | preserve-in-place patterns over the whole file, cut by `gen_claude_md_finer_spans` | **(1)**: the list lives in another module; the file is measured whole. |

Twelve runs could not be pointed, so the stop path was taken. Every uncommitted change was undone:
`git restore --source=HEAD --staged --worktree` on `CLAUDE.md`, the standing file and both drafts, and on the two
pointed tools (`tools/audit/local_patches_check.py`, `tools/audit/decisions/gen_true_half_reach.py`). Then `git
hash-object` gave `CLAUDE.md` `60d00376c00d133e2b673982aacf8f95e48f4093`, the standing file
`92c9db179a129f41ca57cfdb9051da0c2b684348`, the drafts `492f5d865de3d49648e2bbe3dcc98e6ac0132161` and
`b50c2d9fb0a23dc3ea0ffb0b433340d51706a525`. `changed_paths.py` showed one tracked modification,
`tools/audit/claude_md_finer_archive.json` (the permitted one). (`evidence_pin_membership.json` now hashes to R2's
committed blob `b4564d23…`, not the §2 value `28e0d49d…`, because R2 changed it on purpose.) Act 6 was skipped.

## 7. Act 4's two searches (information only)

- **`CLAUDE\.md`:** 276 files under `tools/`, none under `hooks/`, `.claude/` or `reading_pass/tools/` (all three
  directories exist). Of the 276, the Python files are: under `tools/audit/` — `gen_withheld_family_reading.py`,
  `gen_guard_state.py`, `gen_guard_classification.py`, `gen_derivation_boot_pack.py`, `gen_defense_share.py`,
  `gen_claude_md_split_2026_11_29.py`, `gen_status_batch_bound.py`, `gen_specification_document_set.py`,
  `gen_per_session_reading.py`, `gen_l3_outgoing_population.py`, `gen_l2_outgoing_population.py`,
  `gen_artifact_inventory.py`, `gen_ratification_surface_set.py`, `gen_evidence_pin_membership.py`,
  `gen_discard_records.py`, `gen_sole_carrier_subclass.py`, `gen_phase1_gate_readers.py`,
  `gen_session_start_read_size.py`, `prune_at_amendment_lint.py`, `gen_claude_md_prune_backlog.py`,
  `gen_governing_surface_spans.py`, `gen_claude_md_growth.py`, `gen_july_screen.py`, `gen_period_stratum_split.py`,
  `gen_artifact_inventory_surface.py`, `gen_governing_surface_readers.py`, `gen_retirement_census_movement.py`,
  `gen_decisions_filter.py`, `gen_claude_md_finer_surface.py`, `gen_post_split_archive.py`, `gen_gating_row_sizing.py`,
  `gen_nongating_apparatus_rows.py`, `gen_claude_md_finer_archive.py`, `gen_claude_md_finer_spans.py`,
  `gen_status_residue_move.py`, `gen_governing_surface_split.py`, `gen_census_movement_classification.py`,
  `claude_md_rule_triage.py`, `gen_doc_change_candidates.py`, `gen_phase1_finish_line.py`,
  `gen_phase1_completion_inventory.py`, `gen_oi367_opening_correction.py`, `shell_read_guard.py`,
  `gen_oi357_partial_signature_establishment.py`, `gen_oi357_production_arm_run.py`, `gen_reserved_word_scanner.py`,
  `oi349_record_arm_precondition_probe.py`, `gen_phase3_gate_partition.py`, `instrument_arm_declaration_effect.py`,
  `corpus_arm_stamp.py`, `changed_paths.py`, `local_patches_check.py`, `process_check.py`, `gen_inventory.py`,
  `l5/gen_grading_fitting_dispositions.py`, `l5/gen_instruments_core_dispositions.py`; under `tools/audit/decisions/` —
  `gen_phase1w_legacy_verification.py`, `gen_decisions_register.py`, `gen_reads4_oi326_application.py`,
  `gen_decision_harvest.py`, `gen_retired_subject_moves.py`, `gen_phase1p_delegation_bar.py`,
  `gen_cluster_dispositions.py`, `gen_true_half_reach_rows.py`, `gen_finish_line_item1_routes.py`,
  `gen_outstanding_delegations.py`, `gen_live_prohibition_pointers.py`, `gen_item1_rehome_blocker.py`,
  `gen_reads5_repack.py`, `gen_true_half_reach.py`, `gen_reads6_yield.py`, `gen_reads2_yield.py`,
  `gen_decision_clusters.py`, `gen_phase1m_measurements.py`, `gen_phase1g_triage.py`; elsewhere in `tools/` —
  `run_bach_preset.py`, `a8_rebaseline_measure.py`, `notation_seams/choose_exposure_constants.py`,
  `joint_estimator/search_direct.py`, `joint_estimator/fit_run.py`, `joint_estimator/probe_run.py`,
  `joint_estimator/gen_fold_assignment.py`, `term_inventory/gen_term_inventory.py`, `robust_stop_restamp.py`,
  `measure_joint_probe.py`, `stage5_fit_driver.py`, `dcml_parser.py`, `robust_stop_diff.py`,
  `build_score_census_registry.py`; and one C++ file, `tools/batch_analyze.cpp`. The remainder are JSON, Markdown and
  CSV artifacts, boot-pack files and snapshots.
- **`cowork_rules_and_plan_in_force`:** no file under `tools/`, `hooks/`, `.claude/` or `reading_pass/tools/`.

## 8. Act 7 — the end-state run

After the undo, the guard runner produced `guard_state.json` blob `61b612780acb7e277dc91ddb8777800eb07d055c`, byte
for byte the same as B1. The comparison script agrees: no run differs, the summary is equal (78 / 65 / 13). The
stop-path condition (no difference at all) holds, so it was committed as `31ee8f7449` (§2). Against the start
commit's guard state it carries only the two B1 differences in §4.

## 9. Self-check

I re-read the diff of every commit made and every tool touched. The commits change only what the resume dispatch
named: R1 the two Cowork files, R2 the one artifact (its change checked by script to be exactly the three expected
differences), and the guard state written by the guard runner. Two tools were edited, one constant each
(`local_patches_check.py` line 61, `gen_true_half_reach.py` line 42), and a third
(`gen_specification_document_set.py` line 110) was edited and restored at once when it failed condition 3. All three
are back at HEAD, so no tool's code changed in this run. No historical-record tool was run in any form
(`gen_phase1m_measurements.py` was only searched, as a module another tool imports). The only tool run in writing mode
was `gen_evidence_pin_membership.py`, once, in R2. Staging was by explicit path only, every shell command ended with
`echo "exit:$?"`, long output went to the scratchpad, and working-tree files were read with the file tools. Nothing
under `src/`, no specification, no measured value and nothing under `tools/robust_stop/` was touched. No violation
found.

## 10. What goes back to the user

The swap is not committed. The twelve runs in §6's second table depend on `CLAUDE.md` in ways a one-line path change
cannot fix. They are in three groups: tools that take the path from a data file or a list held in another module;
tools that measure `CLAUDE.md` as a whole or by its session-start spans, which the split spreads over six files; and
one tool whose committed artifact records `CLAUDE.md:<line>` citations. What happens to them is the user's decision,
as the first dispatch's §4 says.
