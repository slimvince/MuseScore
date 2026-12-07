# CC instruction — the applier-extension run resumed after its stop at act 3: the three regenerations already on disk committed, then the applier's extension and its tests, then this sitting's files landed, the report and the end-state guard run

> **STATUS: WRITTEN AND CHECKED BY TOOL 2026-12-07** by the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_four.md`, whose handoff entry is
> **1585**, model `claude-opus-5-5`. Under Ruling 1 (4) of
> `records/cowork/rulings/cowork_rulings_2026_12_07_leaner_working_method_sitting.md`, a check that a tool can make is
> made by the writing sitting and recorded here. **The check, made by tool on staged copies of the git objects and of
> the working-tree files, each object's SHA-1 recomputed:** the refs read `fce85facee…`; the commit chain
> `96ad49fb51… → f5773d1f60… → a3085e91be… → fce85facee…`; the act 1 commit changes `tools/audit/defense_share.json`
> alone, one value, 229962 → 229975; the landing commit changes exactly 3 tracked paths and adds 132 paths, the opening
> surface at `37513f85…` and the earlier dispatch at its pin `7396379a…`; the report commit adds the report alone. At
> the current commit the five specification files, the applier and its README stand at the blobs §1 checks 6 and 7
> give, and `tools/audit/guard_state.json` lists none of the six generators of act A as failing. **The three
> regenerations on disk were compared field by field with their committed blobs** (§3 act A gives the result), and their
> blobs are pinned below. What could not be checked from the writing side: the exit codes of the generators, which only
> a run can produce.

## 0. What this file is

**Why it exists.** The run of `records/cc/instructions/cc_instruction_applier_extension_and_landing_2026_12_07.md`
(called **the earlier dispatch** below; committed at blob `7396379a3e22ce08ede21d51a9d882904602a0af`) stopped at its
act 3. Its report is `records/cc/reports/cc_report_applier_extension_and_landing_2026_12_07_rerun.md`, commit
`fce85facee4076d24e342dc4f800888ae2339c2b`. Acts 1 and 2 are committed (`f5773d1f60…`, `a3085e91be…`). Act 3 stopped
because two regenerated artifacts, `tools/audit/l3_outgoing_population.json` and `tools/audit/per_session_reading.json`,
moved fields that the landing did not cause. **The cause is the OI-384 commit `110383e4b0…`**: it grew `OPEN_ITEMS.md`
by one line (365,718 → 368,345 bytes) and grew the list of gating rows, so the whole session-start read rose
229,962 → 229,975. That is the same cause the earlier dispatch already admitted for `defense_share.json` in act 1. Its
Owed list named only that one artifact. That omission is an apparent error on the writing side, corrected here under
the user's rule of 2026-09-22.

**Why a new file and not a correction in place.** §6 of the earlier dispatch names that dispatch's own path in the
applier text it orders, so its blobs hold only if its file is unchanged. It is now committed, and its §1 checks would
STOP at once (it is no longer untracked, and act 3's regenerations are tracked modifications). **This file therefore
carries out the earlier dispatch's remaining acts by pointing at it, never copying it:** its act 4 and its §6 exactly as
written there, with this file's start commit in place of the earlier one.

**The rulings it carries out** are the earlier dispatch's (its §0): Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`, and Ruling 1 (5) of the
leaner-method record (Claude Code takes every mechanical batch, landing included).

**What this file does NOT do.** It applies neither edit list to the working tree. No specification file, no `src/`
file, no golden, no test of the analysis, nothing under `tools/corpus/` or `tools/robust_stop/`, no measurement of the
analysis, no decisions-register entry, no open-items row, no `STATUS.md` edit, no recommendation anywhere. **You author
no code and no text** beyond the report.

**The four orders from `cowork_audit_protocol.md`** are the earlier dispatch's §0 (i) to (iv), and apply to this file:
(i) the pin (§1 check 3, proven unmoved before act C stages it); (ii) the report's self-check, all five items;
(iii) every number in the report read at its object in this session, the command or tool named beside it;
(iv) a waiting instruction runs only if its banner records its check (§1 check 0).

**ON ANY STOP: restore nothing that is committed.** Report the STOP, what stands on disk and what is committed, as §4
says.

## 1. First checks — before any other act

Every shell command carries `; echo "exit:$?"` (`CLAUDE.md`, the bash-rules section, Rule 1). A command whose output
may be long is redirected to a file in your session scratchpad and read with the Read tool (Rule 2). *"<scratch>"* is
your session scratchpad folder.

0. **The banner** above must record a check by tool. Missing: STOP.
1. **The start time.** `date -Iseconds; echo "exit:$?"`. Record it.
2. **The tip.** With the Read tool: `.git/HEAD` must read `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` must both read `fce85facee4076d24e342dc4f800888ae2339c2b`. Record it as **the start
   commit**. Anything else: STOP.
3. **The pin.** Declare in the report that this file was read before it was pinned. Then
   `git hash-object -w records/cc/instructions/cc_instruction_applier_extension_resume_2026_12_07.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
4. **The earlier dispatch.**
   `git hash-object records/cc/instructions/cc_instruction_applier_extension_and_landing_2026_12_07.md; echo "exit:$?"`
   and `git rev-parse <the start commit>:records/cc/instructions/cc_instruction_applier_extension_and_landing_2026_12_07.md; echo "exit:$?"`
   must both print `7396379a3e22ce08ede21d51a9d882904602a0af`. Anything else: STOP.
5. **The working tree.** `python tools/audit/changed_paths.py > "<scratch>/paths_start.txt" 2>&1; echo "exit:$?"` (the
   sanctioned enumeration; the shell guard refuses `git status`), read with the Read tool. Do not pipe it, and put no
   repository path inside a `python -c` string. Sort every listed path into exactly one class:
   - **The three regenerations** (committed by act A), each listed as modified, **after its test** — `git hash-object
     <path>; echo "exit:$?"` must print:
     - `tools/audit/evidence_pin_membership.json`: `28e0d49da2d11f7e260f51a5e5763e780eeb177c`
     - `tools/audit/l3_outgoing_population.json`: `83db930c3081038743eab95047cc2912926b9adc`
     - `tools/audit/per_session_reading.json`: `343bb7933ebdd93a76252e3dcbffb0f8ab6ea00b`
     Any of the three not listed, or another blob: STOP.
   - **This sitting's landing set** (landed by act C), exactly these four:
     - this file, untracked;
     - `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_five.md`, untracked;
     - `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_five_log.md`, untracked;
     - `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, listed as modified.
     Any of the four not listed: STOP.
   - **Not a modification, after its test:** `tools/audit/claude_md_finer_archive.json`, if listed: `git hash-object`
     on it must print `1df4f20771b6782cbb965c293db4d445bc7ec892` and `git ls-tree <the start commit> --
     tools/audit/claude_md_finer_archive.json; echo "exit:$?"` the same blob. Otherwise STOP.
   - **STOP if listed:** any other untracked or modified file under `records/cowork/`, `ratification_surfaces/` or
     `reading_pass/`; any `cowork_*.md` file at the repository root; any of the five specification files of check 6;
     any file under `tools/audit/stretch_verify/`; any untracked or modified file under `records/cc/instructions/`
     other than this file and
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (that one is
     not landed, not touched, not a STOP); a modification of `tools/audit/defense_share.json`, of
     `tools/audit/guard_state.json`, or of the artifact of any other tool act A names.
   - **Listed, not landed, not a STOP:** `tools/audit/changed_paths_establishment.json` (never staged); untracked files
     under `records/cc/reports/`; the untracked paths earlier runs reported and did not land (under
     `scratch_artifacts/`; `Claude outputs/`; `Codex research inventory/`; `docs/research_papers/polyph9-release/`;
     `docs/research_papers/desktop.ini`; `docs/research_papers/rowe`; the two PDFs under `external resarch summary/`;
     `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`); and any other path, each listed in the report.
6. **The five specification files.** For each, each in its own call, `git rev-parse <the start commit>:<path>; echo
   "exit:$?"` and `git hash-object <path>; echo "exit:$?"` must both print the blob given:
   - `FRAMEWORK.md`: `ac073d5293ea034edcccfb98068dd419f74ccb64`
   - `cowork_derived_specification_l0_l1_2026_09_03.md`: `76460cca53ae30a5fa30d4499b51ead87147a0ee`
   - `cowork_derived_specification_l2_2026_10_10.md`: `4649056173649f55758c6f2d320e2771fb65c7bd`
   - `cowork_derived_specification_l3_2026_11_08.md`: `dc6dde0b115daa5506583189ad449f5f55f82ca3`
   - `cowork_derived_specification_voice_leading_axis_2026_12_02.md`: `fbb84aff7e34c5600e5862d5c94e6006d778c573`
   Anything else: STOP.
7. **The two edit lists and the three tool files.** `git hash-object <path>; echo "exit:$?"` must print:
   - `records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md`:
     `e5c63f2dd18ed5931374844882d14105109af570`
   - `records/cowork/edit_lists/edit_list_coherence_review_second_2026_12_07.md`:
     `c9de7201a254003834528b43ca1d1eb4563003e8`
   - `tools/audit/stretch_verify/apply_edit_list.py`: `d6f879185036d491ae7cf9f4367989d08ceed11d`, and
     `git rev-parse <the start commit>:tools/audit/stretch_verify/apply_edit_list.py; echo "exit:$?"` the same;
   - `tools/audit/stretch_verify/README.md`: `6e29994a7659a3490cffab0e06c8e263b36b762c`, and the same at the start
     commit;
   - `tools/audit/stretch_verify/test_apply_edit_list.py` must not exist (the Glob tool).
   Anything else: STOP.

## 2. What you read

1. **This file**, your first tool call, alone.
2. **`CLAUDE.md`** is loaded whole as a project memory file. Do not read it again. If it is not in your context: STOP.
3. **The session-start read by size**, by the earlier dispatch's §2 item 3 route exactly (its four steps, each command
   in its own call), against the values recorded in handoff entry 1585 §1: `STATUS.md` 12,041 bytes;
   `DECISIONS.md` 120,603 bytes; `tools/audit/nongating_apparatus_rows.json` 178,409 bytes. Declare that the route does
   not read the modification time.
4. **`DEFECT_TYPES.md` whole**, for the self-check.
5. **The earlier dispatch whole**, after §1 check 4 and before act B: its act 4 and its §6 are what act B carries out,
   and its §4 is what the report carries.
6. **The applier, `tools/audit/stretch_verify/apply_edit_list.py`, and `tools/audit/stretch_verify/README.md`**, each
   whole, with the Read tool, before act B (the Edit tool needs them read).
7. **Not read:** handoff entries, ruling records, surfaces and edit lists, `cowork_handoff.md`, the protocol,
   `BUILD_AND_TEST.md`, the specification files.

## 3. The acts, in order

**A. The three regenerations already on disk.**
- Run with `--check`, each in its own call, output redirected to the scratchpad, and record the exit code:
  `tools/audit/gen_status_batch_bound.py`, `tools/audit/gen_evidence_pin_membership.py`,
  `tools/audit/gen_session_start_read_size.py`, `tools/audit/gen_defense_share.py`,
  `tools/audit/gen_l3_outgoing_population.py`, `tools/audit/gen_per_session_reading.py`. **Every one must exit 0.**
  Any other exit: STOP. Do not run any writing form in this act.
- For each of the three regenerations,
  `git diff <the start commit> -- <its path> > "<scratch>/<name>_diff.txt"; echo "exit:$?"`, read whole, and report the
  movement by field. **Admitted, and only this** (found by the writing sitting at the blobs, to be confirmed by you):
  - `tools/audit/evidence_pin_membership.json`: `counts.ruling_records_read` 319 → 335; the list of ruling records
    read gains the sixteen `records/cowork/rulings/cowork_rulings_2026_12_07_*_sitting.md` records;
    `named_in_a_ruling_record_but_not_generated` gains seven surfaces dated 2026-12-07, each paired with its 2026-12-07
    ruling record. Every one of these is a path the landing commit `a3085e91be…` added.
  - `tools/audit/l3_outgoing_population.json`: the `bytes` of every `OPEN_ITEMS.md` entry 365718 → 368345;
    `summed_bytes_of_the_distinct_names_that_resolve` 836128 → 838755; every recorded `OPEN_ITEMS.md` `line_number`
    raised by exactly 1. Caused by the OI-384 commit's line in `OPEN_ITEMS.md`.
  - `tools/audit/per_session_reading.json`: from the OI-384 commit, the gating list's characters 2826 → 2839 and every
    whole session-start-read value 229962 → 229975, wherever it is repeated (`total_characters` and each side's first
    summed member included); from the landing commit, the boot chain's latest three handoff files (their names,
    `added_in_commit` `a3085e91be…`, times and characters), their total 11153 → 7978 wherever it is repeated,
    `the_population_count` 1703 → 1793, and the side totals that sum them (`without_the_injected_copy_of_CLAUDE_md`
    656171 → 653009, `with_it` 816990 → 813828, `under_ruling_2_of_2026_11_01` 719912 → 716750, the Cowork side's
    `characters` 954551 → 951389).
  Any other moved field: STOP.
- Stage exactly the three by name. Subject exactly:
  `record: artifacts regenerated after the landing commit of the applier-extension run`. PUSH; verify that
  `.git/refs/remotes/origin/master` equals the new tip; `git show --stat <the new tip>; echo "exit:$?"` must show those
  three paths alone.

**B. The applier's extension and its tests:** the earlier dispatch's §3 act 4, items (a) to (e), exactly as written
there, with its §6 as the text to apply, and with **"the start commit" read as this file's start commit**
(`fce85facee…`; at it the applier and the five specification files have the blobs the earlier dispatch expects, §1
checks 6 and 7 above). Every expected value and every STOP of act 4 holds unchanged, including the commit subject of
(e). **Before (a), the tip must be act A's commit.**

**C. This sitting's files landed, and what that landing makes stale.**
- Immediately before staging: read `.git/refs/heads/master` (act B's commit) and hash this file again (equal to its pin;
  otherwise STOP). Stage exactly the four paths of §1 check 5's landing set, each by name. Subject exactly:
  `record: the Cowork sitting of handoff entry 1585's writing-side files landed`. PUSH; verify; `git show --stat`
  must show exactly those four: the standing file modified, the other three added.
- Then the earlier dispatch's §3 act 3, exactly as written there (the re-enumeration and the six `--check` runs), with
  **"the landing commit" read as this act's commit**, and **"the recorded set less what acts 1 and 2 committed" read as
  this file's §1 check 5 set less what acts A, B and C committed** (that leaves at most
  `tools/audit/claude_md_finer_archive.json`, after its test). Its admission rule holds unchanged: a movement is admitted only
  where every moved field is caused by a path this act's commit added or modified. If any artifact was rewritten,
  commit with the subject exactly `record: artifacts regenerated after the landing commit of the applier-extension
  resume run`.

**D. The report**, `records/cc/reports/cc_report_applier_extension_resume_2026_12_07.md`, carrying the earlier
dispatch's §4 items 1 to 9 as they apply to this run: item 1 for this file's §1 and §2; item 2 stating that act 1 ran
in the earlier run (`f5773d1f60…`) and is not repeated; item 3 for acts A and C; item 4 for act B; item 5 for act E.
Stage it alone, subject exactly `report: the applier-extension resume run of 2026-12-07`. PUSH; verify;
`git show --stat` must show that path alone.

**E. The end-state guard run:** the earlier dispatch's §3 act 6, exactly as written there, with "the start commit"
read as this file's start commit. The commit subject there holds.

## 4. The closing message

The earlier dispatch's §4 item 10, with its sentences changed to name this run. The last sentence, exactly: *"The
applier-extension resume run ends here. Its commits and the report are pushed. Nothing else was done."* If the run
stopped, write *"The applier-extension resume run stopped as the report says"* in place of the second sentence. If the
report was not yet written, write it with what was done, at act D's name, commit it alone with the subject
`report: the applier-extension resume run of 2026-12-07, stopped as the report says`, and push.

## 5. Stop conditions

STOP and do nothing further except §4 when: the banner lacks its check; any check in §1 fails or a path §1 check 5
names as a STOP is listed; `CLAUDE.md` is not in context; act A finds an exit other than 0 or a moved field not
admitted; any STOP of the earlier dispatch's act 4 in act B, or of its act 3 in act C; a commit shows another path; a
push cannot be verified; this file seems to conflict with `CLAUDE.md`, with itself, or with the earlier dispatch in a
way its §0 does not settle. **Not a STOP:** act 4 (d)'s hits; an end-state guard result other than expected (reported,
not committed, as the earlier dispatch's act 6 says).
