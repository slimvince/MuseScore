# CC instruction — the applier-extension run resumed a second time: the Cowork handoff files landed before the generator that cannot pass without them is required to pass

> **STATUS: WRITTEN AND CHECKED BY TOOL 2026-12-07** by the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_five.md`, whose handoff entry is
> **1586**, model `claude-opus-5-5`, under Ruling 1 (4) of
> `records/cowork/rulings/cowork_rulings_2026_12_07_leaner_working_method_sitting.md`. **The check, made by tool on
> staged copies, each git object's SHA-1 recomputed:** both refs read `f163efee3e81f204b22abcc5fb696eeae3707ca3`; that
> commit's parent is `fce85facee…`, and its tree differs from its parent's only by adding
> `records/cc/reports/cc_report_applier_extension_resume_2026_12_07.md`, at the blob of the file on disk. So every file
> the earlier two dispatches pin has the same blob at `f163efee…` as at `fce85facee…`. On disk, the first resume
> dispatch hashes to its recorded pin `f78c2b19…`, the earlier dispatch to `7396379a…`, the three regenerations to the
> blobs §1 check 5 gives, and entry 1585 and the standing file to the SHA-256 values entry 1585's log records. Every full
> hash below was compared by tool with a value established in this sitting. **The cause of the stop was read in the
> generator's code** (§0). What could not be checked from the writing side: the exit codes of the generators, which
> only a run can produce.

## 0. What this file is

**Why it exists.** The run of `records/cc/instructions/cc_instruction_applier_extension_resume_2026_12_07.md` (called
**the first resume dispatch** below; on disk at blob `f78c2b19df0ac8c063efb3082af789b7ba0e75e9`, the pin its run
recorded) stopped at its act A. Its report is `records/cc/reports/cc_report_applier_extension_resume_2026_12_07.md`,
commit `f163efee3e81f204b22abcc5fb696eeae3707ca3`. `tools/audit/gen_per_session_reading.py --check` exited 2 with
`STOP: a member of a derived population has no add-commit:
records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_five.md`.

**The cause, read in the generator's code.** Its function `population_rows` lists the folder `records/cowork/handoff/`
on disk and stops on any file whose name begins `cowork_handoff_entry_` that git has never added. Its other two
populations use the prefixes `cc_instruction_l3_comparison_tabulation_` and `cc_report_l3_comparison_tabulation_`,
which no file of this run matches. So **no `--check` run of this generator can pass while a Cowork handoff entry or
its log is uncommitted**, and the first resume dispatch required one to pass at act A while landing entry 1585 only at
act C. That is a defect of the writing side (`DEFECT_TYPES.md` DT-20), and Claude Code's stop was correct.

**Why a new file and not a correction in place.** The first resume dispatch's pin `f78c2b19…` is recorded in a
committed report, so that file stays unchanged; it is landed by act C below.

**What this file changes, and nothing else.** It carries out the first resume dispatch by pointing at it, never
copying it, with four changes:
1. **§1 below replaces the first resume dispatch's §1**, for the new tip and the larger landing set.
2. **Act A's first bullet:** five of the six `--check` runs must exit 0, as there. `gen_per_session_reading.py --check`
   must instead exit **2**, its whole output exactly one line,
   `STOP: a member of a derived population has no add-commit: records/cowork/handoff/<name>`, where `<name>` is one of
   the four handoff files of §1 check 5's landing set. Any other exit or output from it: STOP.
3. **Act C's first bullet:** the landing set is the seven paths of §1 check 5, this file's pin is the one re-proven, and
   the subject is exactly `record: the Cowork sittings of handoff entries 1585 and 1586, writing-side files landed`.
4. **Act D and the closing message** use this file's report name and wording (§3 and §4 below).

**Everything else holds exactly as the first resume dispatch writes it**: its §0 (what it does not do, the four
orders, the rule on any STOP), its §2, act A's second and third bullets (the admitted movements and the commit subject),
act B, act C's second bullet (the earlier dispatch's act 3 after the landing), act E and its §5. **Wherever that file
or the earlier dispatch it points at says "the start commit", read this file's start commit, `f163efee…`.** Where it
says "this file" about the pin or the landing, read this file.

## 1. First checks — before any other act

Every shell command carries `; echo "exit:$?"`; long output goes to a file in your scratchpad, read with the Read tool
(`CLAUDE.md`, the bash-rules section). *"<scratch>"* is your scratchpad folder.

0. **The banner** above must record a check by tool. Missing: STOP.
1. **The start time.** `date -Iseconds; echo "exit:$?"`. Record it.
2. **The tip.** With the Read tool: `.git/HEAD` must read `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` must both read `f163efee3e81f204b22abcc5fb696eeae3707ca3`. Record it as **the start
   commit**. Anything else: STOP.
3. **The pin.** Declare in the report that this file was read before it was pinned. Then
   `git hash-object -w records/cc/instructions/cc_instruction_applier_extension_resume_second_2026_12_07.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
4. **The two earlier dispatches.** `git hash-object` on each, each in its own call:
   - `records/cc/instructions/cc_instruction_applier_extension_resume_2026_12_07.md` must print
     `f78c2b19df0ac8c063efb3082af789b7ba0e75e9`;
   - `records/cc/instructions/cc_instruction_applier_extension_and_landing_2026_12_07.md` must print
     `7396379a3e22ce08ede21d51a9d882904602a0af`, and `git rev-parse <the start commit>:<that path>; echo "exit:$?"` the
     same.
   Anything else: STOP.
5. **The working tree.** `python tools/audit/changed_paths.py > "<scratch>/paths_start.txt" 2>&1; echo "exit:$?"`, read
   with the Read tool; do not pipe it, and put no repository path inside a `python -c` string. Sort every listed path
   into exactly one class:
   - **The three regenerations**, each listed as modified, and `git hash-object` must print:
     - `tools/audit/evidence_pin_membership.json`: `28e0d49da2d11f7e260f51a5e5763e780eeb177c`
     - `tools/audit/l3_outgoing_population.json`: `83db930c3081038743eab95047cc2912926b9adc`
     - `tools/audit/per_session_reading.json`: `343bb7933ebdd93a76252e3dcbffb0f8ab6ea00b`
     Any of the three not listed, or another blob: STOP.
   - **The landing set** (landed by act C), exactly these seven:
     - this file, untracked;
     - `records/cc/instructions/cc_instruction_applier_extension_resume_2026_12_07.md`, untracked;
     - `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_five.md`, untracked;
     - `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_five_log.md`, untracked;
     - `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_six.md`, untracked;
     - `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_six_log.md`, untracked;
     - `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, listed as modified.
     Any of the seven not listed: STOP.
   - **Not a modification, after its test:** `tools/audit/claude_md_finer_archive.json`, if listed: `git hash-object` on
     it must print `1df4f20771b6782cbb965c293db4d445bc7ec892` and `git ls-tree <the start commit> --
     tools/audit/claude_md_finer_archive.json; echo "exit:$?"` the same blob. Otherwise STOP.
   - **STOP if listed:** any other untracked or modified file under `records/cowork/`, `ratification_surfaces/` or
     `reading_pass/`; any `cowork_*.md` file at the repository root; any of the five specification files of check 6;
     any file under `tools/audit/stretch_verify/`; any untracked or modified file under `records/cc/instructions/` other
     than the two of the landing set and
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (not landed, not
     touched, not a STOP); a modification of `tools/audit/defense_share.json`, of `tools/audit/guard_state.json`, or of
     the artifact of any other tool act A names.
   - **Listed, not landed, not a STOP:** `tools/audit/changed_paths_establishment.json`; untracked files under
     `records/cc/reports/`; the paths the first resume run's report lists as listed, not landed (under
     `scratch_artifacts/`; `Claude outputs/`; `Codex research inventory/`; `docs/research_papers/polyph9-release/`;
     `docs/research_papers/desktop.ini`; `docs/research_papers/rowe`; the two PDFs under `external resarch summary/`;
     `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`); and any other path, each listed in the report.
6. **The five specification files** and **7. the two edit lists and the three tool files:** the first resume
   dispatch's §1 checks 6 and 7 exactly, with its start commit read as this file's. Anything else: STOP.

## 2. What you read

The first resume dispatch's §2, with two changes: item 1 is this file, your first tool call, alone; and **the first
resume dispatch whole is read after §1 check 4 and before act A**, since its acts are what you carry out. The
session-start read by size (its item 3) is against the same three values, which the start commit leaves unchanged.

## 3. The acts

**A, B, C and E:** as §0 says — the first resume dispatch's acts, with this file's four changes. Before act B, the tip
must be act A's commit; before act C's staging, the tip must be act B's commit.

**D. The report**, `records/cc/reports/cc_report_applier_extension_resume_second_2026_12_07.md`, carrying the earlier
dispatch's §4 items 1 to 9 as the first resume dispatch's act D applies them, plus: act A's exit and output of
`gen_per_session_reading.py --check`, as printed. Stage it alone, subject exactly
`report: the applier-extension second resume run of 2026-12-07`. PUSH; verify; `git show --stat` must show that path
alone.

## 4. The closing message

The earlier dispatch's §4 item 10, with its sentences changed to name this run. The last sentence, exactly: *"The
applier-extension second resume run ends here. Its commits and the report are pushed. Nothing else was done."* If the
run stopped, write *"The applier-extension second resume run stopped as the report says"* in place of the second
sentence. If the report was not yet written, write it with what was done, at act D's name, commit it alone with the
subject `report: the applier-extension second resume run of 2026-12-07, stopped as the report says`, and push.

## 5. Stop conditions

The first resume dispatch's §5, with §1 above in place of its §1 and act A's first bullet as changed in §0 item 2.
Also STOP if this file seems to conflict with the first resume dispatch or the earlier dispatch in a way §0 does not
settle.
