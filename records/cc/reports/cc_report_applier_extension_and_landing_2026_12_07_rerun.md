# CC report — the applier-extension and landing run of 2026-12-07, rerun: STOPPED at act 3

> Run by Claude Code (model `claude-opus-5-5`) under
> `records/cc/instructions/cc_instruction_applier_extension_and_landing_2026_12_07.md` (the corrected file). **The run
> STOPPED at act 3**, because two regenerated artifacts moved fields that no path of the landing commit caused (§3
> below). Acts 1 and 2 are committed and pushed. The act 3 regenerations stand on disk, uncommitted. Act 4, act 5 in its
> ordinary form, and act 6 were not done. No recommendation is written anywhere.

## 1. The first checks (§1) and the reads (§2)

Every value below was read at its object in this session; the command or tool is named beside it.

- **Check 0, the banner.** It records a check by tool made by the writing sitting, plus a correction checked by tool on
  staged copies (the Read tool, the instruction's lines 3–35). Holds.
- **Check 1, the start time.** `2026-12-07T22:44:51+01:00` (`date -Iseconds`).
- **Check 2, the tip.** `.git/HEAD` = `ref: refs/heads/master`. `.git/refs/heads/master` and
  `.git/refs/remotes/origin/master` both = `96ad49fb514c4ba88c149fb1515fb676dbb7edaa` (the Read tool). **The start
  commit** is `96ad49fb514c4ba88c149fb1515fb676dbb7edaa`.
- **Check 3, the pin.** *Declared departure, as the file orders:* the file was read (the first tool call, alone) before
  it was pinned. `git hash-object -w` printed `7396379a3e22ce08ede21d51a9d882904602a0af`. Immediately before act 2's
  staging, `git hash-object` printed the same blob, so the file was unmoved.
- **Check 4, the working tree.** `python tools/audit/changed_paths.py` gave exit 0 and listed
  `532 changed path record(s) [worktree]` (the Read tool on the scratchpad output). Sorted:
  - **The landing set, 135 paths** (derived from the listing by a scratchpad script that applies §1 check 4's rules, then
    compared against `git diff --cached --name-status` and against the commit's `--name-status`: 0 missing, 0 extra):
    - **tracked and modified, 3:** `ratification_surfaces/cowork_coherence_review_opening_surface_2026_12_06.md` (its
      test: `git hash-object` printed `37513f854774e11333c4f3f11a44ad1a93c3dc6a`, the pinned blob);
      `reading_pass/research_sorting.md`; `records/cowork/handoff/cowork_rules_and_plan_in_force.md`;
    - **untracked, under `ratification_surfaces/`, 15:** `cowork_coherence_review_closing_surface_2026_12_07.md`,
      `cowork_coherence_review_edit_list_wordings_surface_2026_12_07.md`,
      `cowork_coherence_review_group_a_surface_2026_12_07.md`, `cowork_coherence_review_group_b_surface_2026_12_07.md`,
      `cowork_coherence_review_group_c_item_10_finding_13_surface_2026_12_07.md`,
      `cowork_coherence_review_group_c_item_10_finding_2_surface_2026_12_07.md`,
      `cowork_coherence_review_group_c_item_10_finding_4_part_i_surface_2026_12_07.md`,
      `cowork_coherence_review_group_c_item_10_finding_4_part_ii_surface_2026_12_07.md`,
      `cowork_coherence_review_group_c_item_10_finding_4_parts_iii_iv_surface_2026_12_07.md`,
      `cowork_coherence_review_group_c_item_9_surface_2026_12_07.md`,
      `cowork_coherence_review_group_d_item_11_surface_2026_12_07.md`,
      `cowork_coherence_review_joint_ratification_surface_2026_12_07.md`,
      `cowork_coherence_review_kind_3_surface_2026_12_07.md`,
      `cowork_coherence_review_second_edit_list_wordings_surface_2026_12_07.md`,
      `cowork_leaner_working_method_surface_2026_12_07.md`;
    - **untracked, under `reading_pass/tools/`, 4:** `interface_check.py`, `per_file_list.py`, `replay_edit_list.py`,
      `rival_chains.py`;
    - **untracked, under `records/cowork/edit_lists/`, 6:**
      `edit_list_coherence_review_joint_ratification_2026_12_07.md`, `edit_list_coherence_review_second_2026_12_07.md`,
      `interface_check_joint_ratification_2026_12_07.md`, `per_file_list_joint_ratification_2026_12_07.md`,
      `rival_chains_joint_ratification_2026_12_07.md`, `rival_chains_tool_output_2026_12_07.md`;
    - **untracked, under `records/cowork/handoff/`, 90:** the entry files and their logs for entries 1540–1559,
      1560–1579, 1580, 1581, 1582, 1583 and 1584, each named `cowork_handoff_entry_one_thousand_five_hundred_<n>.md`
      with its `_log.md`. These are the 90 lines 39–128 of the listing, every one added by the landing commit. The
      authoritative path-by-path list is the landing commit's tree diff (`git show --name-status a3085e91be…`).
    - **untracked, under `records/cowork/rulings/`, 16:** the sixteen `cowork_rulings_2026_12_07_*_sitting.md` records
      (applier chained edits; leaner working method; coherence review closing, edit-list wordings, group a, group b,
      group c item 10 findings 13, 2, 4 part i, 4 part ii, 4 parts iii–iv, group c item 9, group d item 11, joint
      ratification, kind 3, second edit-list wordings);
    - **this file**, `records/cc/instructions/cc_instruction_applier_extension_and_landing_2026_12_07.md`, untracked.
    - No `cowork_*.md` file at the repository root was listed, and neither `docs/research_papers/BIBLIOGRAPHY.md` nor
      `docs/research_papers/README.md` was listed. Both edit lists were in the set, untracked.
  - **STOP classes:** none listed.
  - **Not a modification, after its test:** `tools/audit/claude_md_finer_archive.json`. `git hash-object` printed
    `1df4f20771b6782cbb965c293db4d445bc7ec892`, and `git ls-tree 96ad49fb51… -- tools/audit/claude_md_finer_archive.json`
    printed the same blob.
  - **Listed, not landed, not a STOP:**
    `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`;
    `Claude outputs/`; `Codex research inventory/`; `docs/research_papers/desktop.ini`;
    `docs/research_papers/polyph9-release/`; `docs/research_papers/rowe`; the two PDFs under
    `external resarch summary/`; 387 path records under `scratch_artifacts/` (listing lines 145–531);
    `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`. `tools/audit/guard_state.json` and
    `tools/audit/changed_paths_establishment.json` were **not listed**. No untracked file under `records/cc/reports/` was
    listed.
  - **The set of tracked modifications at start:** the three landing-set paths above, plus
    `tools/audit/claude_md_finer_archive.json`.
- **Check 5, the five specification files.** For each file, `git rev-parse 96ad49fb51…:<path>` and `git hash-object <path>`
  printed the expected blob: `FRAMEWORK.md` `ac073d5293ea034edcccfb98068dd419f74ccb64`;
  `cowork_derived_specification_l0_l1_2026_09_03.md` `76460cca53ae30a5fa30d4499b51ead87147a0ee`;
  `cowork_derived_specification_l2_2026_10_10.md` `4649056173649f55758c6f2d320e2771fb65c7bd`;
  `cowork_derived_specification_l3_2026_11_08.md` `dc6dde0b115daa5506583189ad449f5f55f82ca3`;
  `cowork_derived_specification_voice_leading_axis_2026_12_02.md` `fbb84aff7e34c5600e5862d5c94e6006d778c573`.
- **Check 6.** `git hash-object` on the joint-ratification edit list printed `e5c63f2dd18ed5931374844882d14105109af570`,
  and on the second edit list `c9de7201a254003834528b43ca1d1eb4563003e8`. The applier printed
  `d6f879185036d491ae7cf9f4367989d08ceed11d` on disk and at the start commit (`git rev-parse`). The README printed
  `6e29994a7659a3490cffab0e06c8e263b36b762c` on disk and at the start commit. The Glob tool found no
  `tools/audit/stretch_verify/test_apply_edit_list.py`. All as expected.
- **§2 item 2.** `CLAUDE.md` was in context as a project memory file and was not read again.
- **§2 item 3, the session-start read by size.** For each file, `git rev-parse` at the start commit equalled
  `git hash-object`; then `git cat-file -s` on the blob; then the Grep tool in count mode for `\r$`:
  - `STATUS.md`: blob `ff151de4e3ada8c213dc080e794438a093c357c1`, size 12,041, carriage returns 0; sum 12,041 =
    recorded 12,041.
  - `DECISIONS.md`: blob `262c97c150468dd674368ff5b53ebc98ac5762d0`, size 119,831, carriage returns 772; sum 120,603 =
    recorded 120,603.
  - `tools/audit/nongating_apparatus_rows.json`: blob `f398a27c8c380a1914e74898a9d627b75380a2ed`, size 175,758,
    carriage returns 2,651; sum 178,409 = recorded 178,409.
  All four conditions held for each file, so none was read. *Declared:* this route does not read the modification time,
  so it is a narrower check than the recorded one.
- **§2 items 4 and 5.** `DEFECT_TYPES.md`, the applier and `tools/audit/stretch_verify/README.md` were read whole with the
  Read tool.

## 2. Act 1: the owed regeneration of `defense_share.json`

- `gen_defense_share.py --check`: exit **1** ("STALE vs the measurement: defense_share.json does not re-derive").
- The writing form: exit 0. Then `--check` again: exit **0**.
- `git diff 96ad49fb51… -- tools/audit/defense_share.json` (the Read tool) shows one changed line:
  `the_whole_ordinary_session_start_read` (under
  `the_denominators_both_re_derived_through_the_imported_reader_at_this_tree`) **229962 → 229975**.
  `share_of_the_whole_ordinary_session_start_read` does **not** appear in the diff. The generator's own output prints
  `of the whole session-start read (229975): 2.91%`. The movement is admitted.
- Commit **`f5773d1f60edc6211c1bd683435a386af07f70a8`**, subject
  `record: defense_share.json regenerated for the session-start read the OI-384 commit grew`. Pushed;
  `.git/refs/heads/master` and `.git/refs/remotes/origin/master` both read `f5773d1f60…` (the Read tool);
  `git show --stat` shows `tools/audit/defense_share.json | 2 +-` alone.

## 3. Act 2, the landing commit, and act 3, where the run stopped

- **Act 2.** The tip immediately before staging was `f5773d1f60…`, and the pin was unmoved (§1 above). The 135 paths were
  staged by explicit name (`git --literal-pathspecs add --pathspec-from-file=<the scratchpad list>`; no folder, no
  pattern). Commit **`a3085e91be15ef5faf1d7c343ba6dcdc735e6894`**, subject
  `record: the Cowork side's writing-side files not yet in git landed, both coherence-review edit lists included`.
  Pushed; `.git/refs/heads/master` and `.git/refs/remotes/origin/master` both read `a3085e91be…`.
  `git show --name-status` gives exactly the landing set: 3 `M` (the three tracked paths) and 132 `A`, with 0 missing and
  0 extra (a scratchpad comparison script).
- **Act 3, the re-enumeration.** `changed_paths.py` gave exit 0 and `397 changed path record(s)` (532 − 135). No untracked
  file remains under `records/cowork/handoff/`, `records/cowork/rulings/`, `records/cowork/edit_lists/`,
  `ratification_surfaces/` or `reading_pass/`, and none is a root `cowork_*.md` (the Grep tool on the output). The only
  tracked modification is `tools/audit/claude_md_finer_archive.json`, which is the recorded set less what acts 1 and 2
  committed. This holds.
- **Act 3, the six `--check` runs** (each in its own call):

  | Tool | First `--check` | Writing form | Second `--check` |
  |---|---|---|---|
  | `gen_status_batch_bound.py` | 0 | — | — |
  | `gen_evidence_pin_membership.py` | 1 | 0 | 0 |
  | `gen_session_start_read_size.py` | 0 | — | — |
  | `gen_defense_share.py` | 0 | — | — |
  | `gen_l3_outgoing_population.py` | 1 | 0 | 0 |
  | `gen_per_session_reading.py` | 1 | 0 | 0 |

- **The movements by field**, from `git diff a3085e91be… -- <artifact>` (the Read tool and the Grep tool):
  - **`tools/audit/evidence_pin_membership.json` — ADMITTED.** `counts.ruling_records_read` 319 → 335 (+16). The list of
    ruling records read gains the sixteen `cowork_rulings_2026_12_07_*` records. `named_in_a_ruling_record_but_not_generated`
    gains seven surfaces dated 2026-12-07 (closing; edit-list wordings; group c item 10 finding 13; group c item 10
    finding 2; joint ratification; second edit-list wordings; leaner working method), each paired with its 2026-12-07
    ruling record. Every one of these is a path the landing commit added.
  - **`tools/audit/l3_outgoing_population.json` — NOT ADMITTED.** 80 changed lines. 78 of them are `"bytes"` or
    `"line_number"` lines, and the other 2 are `summed_bytes_of_the_distinct_names_that_resolve` 836128 → 838755. The
    `bytes` of the `OPEN_ITEMS.md` entries move 365718 → 368345 (+2627), and every recorded `OPEN_ITEMS.md` line number
    shifts +1 (e.g. 292 → 293). **The cause is not a path the landing commit added or modified.**
    `git cat-file -s` gives `OPEN_ITEMS.md` 365,718 bytes at `110383e4b0~1` and 368,345 at `110383e4b0` (the OI-384
    commit, which `git show --stat` shows adding 1 line to `OPEN_ITEMS.md`). `git diff 96ad49fb51… a3085e91be… --stat --
    OPEN_ITEMS.md tools/audit/nongating_apparatus_rows.json` printed nothing, so the landing touched neither file.
  - **`tools/audit/per_session_reading.json` — NOT ADMITTED, in part.** Movements caused by the landing: the latest three
    handoff entry files (now entries 1563 log, 1562 and 1562 log, `added_in_commit` `a3085e91be…`, 7,978 characters
    against 11,153), with the totals they feed (`without_the_injected_copy_of_CLAUDE_md` 656171 → 653009, `with_it`
    816990 → 813828, `under_ruling_2_of_2026_11_01` 719912 → 716750, the batch side's `characters` 954551 → 951389), and
    `the_population_count` 1703 → 1793 (+90, the 90 handoff files landed). **Not caused by the landing:**
    `nongating_apparatus_rows.json → ★_the_live_gating_answer → gating_ids` 2826 → 2839, and with it
    `total_characters` and every `the_whole_ordinary_session_start_read` / ordinary session-start-read value
    229962 → 229975. This is the same growth from the OI-384 commit that act 1 admitted for `defense_share.json`; the
    landing commit did not touch `nongating_apparatus_rows.json` (the empty diff above).
- **THE STOP.** §3 act 3 says *"A movement is admitted only where every moved field is caused by a path the landing
  commit added or modified; … Otherwise STOP"*, and §5 lists *"a movement not admitted"*. Two artifacts carry such
  movements, so the run stopped here. The third, `evidence_pin_membership.json`, is admitted on its own, but no act 3
  commit was made, because the run stopped before the commit step.
- **What the stop shows, as a fact, with no fix proposed.** At the start commit, `l3_outgoing_population.json` and
  `per_session_reading.json` were already stale against the OI-384 commit, in the same way `defense_share.json` was. The
  instruction's Owed list named only `defense_share.json`. Its banner states that act 3's exit codes could not be checked
  from the writing side.

## 4. What stands on disk, and what is committed

- **Committed and pushed:** `f5773d1f60edc6211c1bd683435a386af07f70a8` (act 1) and
  `a3085e91be15ef5faf1d7c343ba6dcdc735e6894` (act 2), plus this report's commit. Nothing committed was restored.
- **On disk, regenerated, uncommitted, not restored:** `tools/audit/evidence_pin_membership.json`,
  `tools/audit/l3_outgoing_population.json` and `tools/audit/per_session_reading.json`, each now passing its own
  `--check`.
- **Untouched:** `tools/audit/stretch_verify/apply_edit_list.py` and `README.md` (no edit was made);
  `test_apply_edit_list.py` does not exist; the five specification files; `tools/audit/guard_state.json` (act 6 was not
  run).
- **Not done:** act 4 (a)–(e), act 5's ordinary report, act 6.

## 5. Declared departures

- The pre-pin read of the instruction (ordered by the file itself; §1 above).
- The two commit messages, and this report's, carry a `Co-Authored-By` trailer line after the exact subject, under the
  session's standing attribution instruction. Each subject line is exactly as ordered.
- Staging used `git --literal-pathspecs add --pathspec-from-file` with a scratchpad file naming all 135 paths one by one.
  This is the act's "each path by name", made in one call.
- One of my `git diff` calls was refused by the shell guard, because it passed the hash through a shell variable. It was
  reissued with the literal hash; no read was routed around the guard.
- This report was written under §4 item 10 for a stopped run, at act 5's rerun name.

No recommendation is written anywhere.

## 6. The self-check (`CLAUDE.md`, the last section; order (ii))

I re-read the diff of each file committed or rewritten.

- **`tools/audit/defense_share.json` (act 1):** one value changed, generated by its own tool and not hand-typed (#17f,
  D-431). No convention issue. The comparison is exact, with no sampling, so #24 does not apply.
- **The landing commit:** this run authored no content in it; the files are the writing side's. The check was on
  membership and status only.
- **The three act 3 artifacts:** generated, not hand-edited. Their movements are read and attributed above; the
  attribution is cited at the git objects.
- **This report:** American English; no self-invented labels; music-theory words used only for what the repository
  already names (no new collision introduced); every number cited to its command or tool; file-tools rule (D-253): working-tree content
  was read with the Read and Grep tools, and git was used only for object queries by explicit hash, `hash-object`, and
  the sanctioned enumeration tool.
- **`DEFECT_TYPES.md`:** DT-11 (hand-transcribed number). The numbers in this report are copied from generated diffs and
  command output read in this session; they are not measurement figures of the analysis. DT-26 (scope-assumed
  enumeration): the landing set was reconciled arithmetically, 135 staged = 135 derived, and 532 − 135 = 397 at the
  re-enumeration. No violation found.

## 7. Times

Start `2026-12-07T22:44:51+01:00`; just before this report `2026-12-07T22:48:07+01:00`; a difference of 3 minutes
16 seconds (`date -Iseconds`, both).
