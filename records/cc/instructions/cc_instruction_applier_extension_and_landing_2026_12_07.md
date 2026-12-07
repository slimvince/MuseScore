# CC instruction — the applier's extension for edits that build on one another, with its tests; the landing of every writing-side file not yet in git; and the owed regeneration of `defense_share.json`

> **STATUS: WRITTEN AND CHECKED BY TOOL 2026-12-07** by the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_two.md`, whose handoff entry is
> **1583**, model `claude-opus-5-5`. Under Ruling 1 (4) of
> `records/cowork/rulings/cowork_rulings_2026_12_07_leaner_working_method_sitting.md` (the user's "B"), a check that a
> tool can make is made by the writing sitting and recorded here, and no second sitting repeats it. **The check, made
> by tool on container copies:** the three tool files were rebuilt from this file's own text (§6's replacements applied
> to the applier's and the README's current blobs, and §6's test file written out) and each gave the expected blob §6
> states; the rebuilt applier then applied both edit lists over copies of the five specification files and gave both
> lists' H4 blobs and the combined changes §3 act 4 (c) states; the rebuilt tests gave 34 of 34 on the rebuilt applier
> and 27 of 34, failing exactly the seven cases §3 act 4 (b) names, on the applier at the start blob. Run by Claude Code
> when the user hands it over; the Cowork side never runs it. **If any expected result does not appear, stop at that
> step and report it.**
>
> **CORRECTED 2026-12-07, after its first run STOPPED at §1 check 4,** by the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_eighty_three.md` (handoff entry **1584**).
> The first run's report is `records/cc/reports/cc_report_applier_extension_and_landing_2026_12_07.md`, commit
> `96ad49fb514c4ba88c149fb1515fb676dbb7edaa`. It stopped on one path:
> `ratification_surfaces/cowork_coherence_review_opening_surface_2026_12_06.md`, tracked and modified. **The
> modification is writing-side work that was never landed:** the sitting booted on entry 1540 marked the surface
> RULED and added three amendments dated 2026-12-07, each marked, with the former wording kept [checked: the start
> commit's blob `154b814d06…` against the working tree, compared in the container]. This dispatch's STOP rule did not
> allow for a tracked surface amended on the writing side. **Four corrections, nothing else changed:** (1) the start
> commit in §1 check 2 is the stopped run's report commit; (2) that surface joins the landing set in §1 check 4, pinned
> to its blob; (3) the STOP rule excepts it; (4) the report of this run gets its own file name (act 5 and §4 item 10),
> so the stopped run's committed report is not overwritten. The file keeps its name because §6's applier text names
> it, so all of §6's blobs stand. **Checked by tool before this correction was landed, on staged copies (the same
> method as above):** every expected value in §1 checks 5 and 6 (the five specification files, both edit lists, the
> applier and its README) reproduced; so did the blob test for `tools/audit/claude_md_finer_archive.json`, which the
> first run did not reach (it is listed only because of line endings), and §2 item 3's three sizes and modification
> times. Comparing git's index with the disk found no tracked modification under `records/cowork/`, `reading_pass/`,
> `records/cc/instructions/` or `ratification_surfaces/` other than the standing file, `reading_pass/research_sorting.md`
> and that surface. What could not be checked from the writing side: the exit codes of act 1's and act 3's generators,
> which only a run can produce.

## 0. What this file is

**The rulings it carries out.**
- **Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`** (the user's "B",
  15:56): the applier `tools/audit/stretch_verify/apply_edit_list.py` is extended so that an edit whose current text
  lies inside, or across, text that earlier edits in the same run put into the same file is admitted, the edits
  concerned being treated as one combined change measured from the file's text before the run, and checks C1 to C4
  applied to that combined change; every other refusal stands. The record asks for a test that every existing refusal
  still fires and a test on the chained edits of the coherence review's edit lists. **You author no code and no text:
  every word you write into a file is given in §6, with the blob it must give.**
- **Ruling 1 (5) of the leaner-method record** (the user's "B", 22:15): Claude Code takes every mechanical batch,
  landing included. So this run also lands **every writing-side file not yet in git**, found by your own enumeration
  (§1 check 4), including both edit lists, which no applier run has landed.
- **The owed regeneration of `tools/audit/defense_share.json`** (the standing file's Owed list, which says the next
  Claude Code dispatch, whatever it is, does it): the commit `110383e4b0…` (OI-384) grew the list of gating rows, so
  `tools/audit/gen_defense_share.py` now re-derives a larger whole session-start read than the artifact records.

**What this file does NOT do.** It does not apply either edit list to the working tree: that is a later run, after a
Cowork sitting has verified this one (#19). No specification file, no `src/` file, no golden, no test of the analysis,
nothing under `tools/corpus/` or `tools/robust_stop/`, no measurement of the analysis, no decisions-register entry, no
open-items row, no `STATUS.md` edit, no recommendation anywhere. It decides no algorithm. Nothing in the edit lists is
judged by you.

**Four orders from `cowork_audit_protocol.md`, carried because this run does not read it:**
- **(i) The pin:** this file is pinned with `git hash-object -w` (§1 check 3) and proven unmoved before act 2 stages it.
- **(ii) The report's self-check, all five items:** the guiding principles touched and conformance; the conventions
  (American English, no self-invented labels, music-theory words in their musical sense only, every non-musical use
  qualified); every number and premise cited to its object (D-431); the file-tools rule (D-253); uncertainty on any
  comparison (#24). §4 item 7.
- **(iii) Numbers in the report:** every number is read at its object in this session, with the command or tool named
  beside it; nothing is copied from this file as a result. §4 item 8.
- **(iv) A waiting instruction runs only if its banner records its check as made:** §1 check 0.

**ON ANY STOP: restore nothing that is committed.** Report the STOP, what stands on disk and what is committed, as §4
item 10 says.

## 1. First checks — before any other act

Every shell command carries `; echo "exit:$?"` (`CLAUDE.md`, the bash-rules section, Rule 1). A command whose output
may be long is redirected to a file in your session scratchpad and read with the Read tool (Rule 2). Below,
*"<scratch>"* means your session scratchpad folder.

0. **The banner** above must record a check. It records a check by tool made by the writing sitting, which Ruling 1 (4)
   of the leaner-method record admits for a mechanical check. Missing: STOP.
1. **The start time.** `date -Iseconds; echo "exit:$?"`. Record it.
2. **The tip.** Read with the Read tool: `.git/HEAD` must read `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` must both read `96ad49fb514c4ba88c149fb1515fb676dbb7edaa` (the first run's report
   commit; *former value, kept:* `150296de7132a454dd00bf10a0631759d654c603`, its parent). Record it as **the start
   commit**. Anything else: STOP.
3. **The pin.** Declare in the report that this file was read before it was pinned. Then
   `git hash-object -w records/cc/instructions/cc_instruction_applier_extension_and_landing_2026_12_07.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
4. **The working tree.** `python tools/audit/changed_paths.py > "<scratch>/paths_start.txt" 2>&1; echo "exit:$?"` (the
   sanctioned enumeration; the shell guard refuses `git status`), read with the Read tool. Do not pipe it, and put no
   repository path inside a `python -c` string. Sort every listed path into exactly one class:
   - **The landing set** (landed by act 2):
     - every untracked file under `records/cowork/handoff/`, `records/cowork/rulings/`, `records/cowork/edit_lists/`
       and `ratification_surfaces/` (subfolders included);
     - `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, if listed as modified;
     - `ratification_surfaces/cowork_coherence_review_opening_surface_2026_12_06.md`, listed as modified, **after its
       test:** `git hash-object` on it must print `37513f854774e11333c4f3f11a44ad1a93c3dc6a`; anything else: STOP
       (*added 2026-12-07 by the correction in the banner*);
     - every untracked file under `reading_pass/` (subfolders included), and every file there listed as modified;
     - every file at the repository root whose name begins `cowork_` and ends `.md`, if untracked or modified, **except
       the four specification files of check 5**, which must not be listed at all;
     - `docs/research_papers/BIBLIOGRAPHY.md` and `docs/research_papers/README.md`, if listed as modified;
     - this file, untracked.
     The set must hold this file; otherwise STOP. Each of the two edit lists of check 6 must be in the set, or else
     tracked and not listed (then `git rev-parse <the start commit>:<path>; echo "exit:$?"` must print its blob in
     check 6); otherwise STOP.
   - **STOP if listed:** any tracked modification under `records/cowork/handoff/` other than the standing file, under
     `records/cowork/rulings/`, `records/cowork/edit_lists/` or `ratification_surfaces/` (except the opening surface
     the landing set names, with its blob); `FRAMEWORK.md` or any of the
     four root specification files of check 5, listed at all; any file under `tools/audit/stretch_verify/`, listed at
     all; any untracked or modified file under `records/cc/instructions/` other than this file and
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (that one is
     not landed, not touched, not a STOP); a tracked modification of an artifact act 1 or act 3 may rewrite
     (`tools/audit/defense_share.json`, `tools/audit/evidence_pin_membership.json`, `tools/audit/per_session_reading.json`,
     or the artifact of any other tool act 3 names).
   - **Not a modification, after its test:** `tools/audit/claude_md_finer_archive.json`, if listed: `git hash-object` on
     it must print `1df4f20771b6782cbb965c293db4d445bc7ec892` and `git ls-tree <the start commit> --
     tools/audit/claude_md_finer_archive.json; echo "exit:$?"` the same blob.
   - **Listed, not landed, not a STOP:** `tools/audit/guard_state.json` (report its `git hash-object` blob; it is never
     staged before act 6, which rewrites it and compares with the start commit's blob, not with this one);
     `tools/audit/changed_paths_establishment.json` (never staged); untracked files
     under `records/cc/reports/`; the untracked paths earlier sessions reported and did not land (under
     `scratch_artifacts/`; `Claude outputs/`; `Codex research inventory/`; `docs/research_papers/polyph9-release/`;
     `docs/research_papers/desktop.ini`; `docs/research_papers/rowe`; the two PDFs under `external resarch summary/`;
     `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`); and any other path, each listed in the report.
   **Record the landing set path by path, and the set of tracked modifications.**
5. **The five specification files.** For each, each in its own call, `git rev-parse <the start commit>:<path>; echo
   "exit:$?"` and `git hash-object <path>; echo "exit:$?"` must both print the blob given:
   - `FRAMEWORK.md`: `ac073d5293ea034edcccfb98068dd419f74ccb64`
   - `cowork_derived_specification_l0_l1_2026_09_03.md`: `76460cca53ae30a5fa30d4499b51ead87147a0ee`
   - `cowork_derived_specification_l2_2026_10_10.md`: `4649056173649f55758c6f2d320e2771fb65c7bd`
   - `cowork_derived_specification_l3_2026_11_08.md`: `dc6dde0b115daa5506583189ad449f5f55f82ca3`
   - `cowork_derived_specification_voice_leading_axis_2026_12_02.md`: `fbb84aff7e34c5600e5862d5c94e6006d778c573`
   Anything else: STOP.
6. **The two edit lists and the three tool files.** `git hash-object <path>; echo "exit:$?"` must print:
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
3. **The session-start read by size and modification time (ruling 2 of 2026-11-27).** The recorded values, from handoff
   entry 1583 §1: `STATUS.md` 12,041 bytes, modification time 1795856653795; `DECISIONS.md` 120,603 bytes, modification
   time 1794081137207; `tools/audit/nongating_apparatus_rows.json` 178,409 bytes, modification time 1796597307743. The
   shell guard refuses PowerShell `Get-Item` on a repository path and the file tools report neither size nor time, so
   for each of the three files, each command in its own call: (1) `git rev-parse <the start commit>:<path>; echo
   "exit:$?"` and `git hash-object <path>; echo "exit:$?"` must print the same blob; (2) `git cat-file -s <that blob>;
   echo "exit:$?"` gives the blob's size; (3) the Grep tool, in count mode, with the pattern `\r$` on the file, gives
   the lines ending in a carriage return; (4) the blob's size plus that count must equal the recorded size. All four
   holding: the file is equal and is not read. Any one not holding: read it in full (`DECISIONS.md` in ranges of about
   150 lines; of the gating answer only `★_the_live_gating_answer` → `gating_ids`). This route does not read the
   modification time; declare that, as a check narrower than the recorded one. Do not route around the guard.
4. **`DEFECT_TYPES.md` whole**, for the self-check (ruling "1a" of
   `records/cowork/rulings/cowork_rulings_2026_11_28_reading_list_sitting.md`).
5. **The applier, `tools/audit/stretch_verify/apply_edit_list.py`, and `tools/audit/stretch_verify/README.md`**, each
   whole, with the Read tool, before act 4 (the Edit tool needs them read).
6. **Not read:** handoff entries, ruling records, surfaces and edit lists (you land them and run the applier on the
   lists; you do not read them), `cowork_handoff.md`, the protocol, `BUILD_AND_TEST.md`, the specification files.

## 3. The acts, in order

**No file is edited or created in the working tree until act 2 is committed, pushed and verified**, except in your
scratchpad and except act 1's artifact.

1. **The owed regeneration of `tools/audit/defense_share.json`.**
   - `python tools/audit/gen_defense_share.py --check > "<scratch>/ds_check1.txt" 2>&1; echo "exit:$?"`. **Exit 0:**
     report that it is already current, and skip to act 2. **Exit 2:** STOP. **Exit 1:** go on.
   - `python tools/audit/gen_defense_share.py > "<scratch>/ds_write.txt" 2>&1; echo "exit:$?"`, then the `--check` form
     again, which must give exit 0.
   - `git diff <the start commit> -- tools/audit/defense_share.json > "<scratch>/ds_diff.txt"; echo "exit:$?"`, read
     whole. **Admitted, and only this:** every changed line changes only the value of
     `the_whole_ordinary_session_start_read` (under `the_denominators_both_re_derived_through_the_imported_reader_at_this_tree`)
     or of `share_of_the_whole_ordinary_session_start_read` (under `the_totals`), or a sentence that carries one of
     those two values. Any other change: STOP. Report both values, old and new, as the diff shows them.
   - Stage `tools/audit/defense_share.json` alone. Subject exactly:
     `record: defense_share.json regenerated for the session-start read the OI-384 commit grew`. PUSH; verify that
     `.git/refs/remotes/origin/master` equals the new tip; `git show --stat <the new tip>; echo "exit:$?"` must show
     that path alone.
2. **The landing commit.** Immediately before staging: read `.git/refs/heads/master` (the tip after act 1, or the start
   commit if act 1 committed nothing) and hash this file again (equal to its pin). Stage exactly the landing set, each
   path by name (never a folder or a pattern). Subject exactly:
   `record: the Cowork side's writing-side files not yet in git landed, both coherence-review edit lists included`.
   PUSH; verify; `git show --stat <the new tip>; echo "exit:$?"` must show exactly the landing set: each path that was
   tracked as modified, every other path added.
3. **The artifacts the landing may turn red.** Run `tools/audit/changed_paths.py` again as in §1 check 4: no untracked
   file may remain under `records/cowork/handoff/`, `records/cowork/rulings/`, `records/cowork/edit_lists/`,
   `ratification_surfaces/` or `reading_pass/`, nor any `cowork_*.md` file at the repository root, and the tracked
   modifications must be the recorded set less what acts 1 and 2 committed; otherwise STOP. Then run with `--check`,
   each in its own call, and record the exit code: `tools/audit/gen_status_batch_bound.py`,
   `tools/audit/gen_evidence_pin_membership.py`, `tools/audit/gen_session_start_read_size.py`,
   `tools/audit/gen_defense_share.py`, `tools/audit/gen_l3_outgoing_population.py`,
   `tools/audit/gen_per_session_reading.py`.
   - **Exit 0:** nothing more.
   - **Exit 1, except `gen_status_batch_bound.py`:** run the writing form (`python <tool>; echo "exit:$?"`), then
     `--check` again, which must give 0. Then `git diff <the landing commit> -- <its artifact> > "<scratch>/<tool>_diff.txt";
     echo "exit:$?"`, read it, and report the movement by field. **A movement is admitted only where every moved field
     is caused by a path the landing commit added or modified**; name it. Otherwise STOP.
   - **Exit 1 from `gen_status_batch_bound.py`, exit 2 from any, or a second `--check` that fails:** STOP.
   If any artifact was rewritten: stage exactly those by name, subject exactly
   `record: artifacts regenerated after the landing commit of the applier-extension run`, PUSH, verify, and
   `git show --stat` must show those artifacts alone. Otherwise no commit here.
4. **The applier's extension and its tests.**
   - **(a) Write the three files.** Apply §6's eight applier replacements, in order, to
     `tools/audit/stretch_verify/apply_edit_list.py` with the Edit tool, each old text found exactly once; apply §6's
     two README replacements, in order, to `tools/audit/stretch_verify/README.md` the same way; create
     `tools/audit/stretch_verify/test_apply_edit_list.py` with the Write tool, its content exactly §6's test file block
     followed by one line feed. Then `git hash-object <path>; echo "exit:$?"` for each must print:
     - `tools/audit/stretch_verify/apply_edit_list.py`: `03821fa3e2b5da524c17707bf609aa3dbe1fa69f`
     - `tools/audit/stretch_verify/README.md`: `3231509918e70a432fe88cdb26d8c1bfb2b12f08`
     - `tools/audit/stretch_verify/test_apply_edit_list.py`: `4a175860d82b347dd7768457379d0aaf5d256542`
     Any other blob: STOP. Do not try to repair a difference by hand; report it.
   - **(b) The tests, on the extended applier and on the applier as it was.**
     `python -I tools/audit/stretch_verify/test_apply_edit_list.py "<scratch>/tests_new" > "<scratch>/tests_new.txt" 2>&1; echo "exit:$?"`.
     Expected: exit 0; the last line `34 of 34 cases passed`; every case line begins `PASS`.
     Then, for the applier as it was: make the folder `<scratch>/old_applier`; `git show <the start
     commit>:tools/audit/stretch_verify/apply_edit_list.py > "<scratch>/old_applier/apply_edit_list.py"; echo "exit:$?"`;
     `git hash-object "<scratch>/old_applier/apply_edit_list.py"; echo "exit:$?"` must print
     `d6f879185036d491ae7cf9f4367989d08ceed11d`; copy `tools/audit/stretch_verify/test_apply_edit_list.py` into that
     folder with `cp` (if the shell guard refuses it, with the Read tool and the Write tool), and `git hash-object` on
     the copy must print `4a175860d82b347dd7768457379d0aaf5d256542`; then
     `python -I "<scratch>/old_applier/test_apply_edit_list.py" "<scratch>/tests_old" > "<scratch>/tests_old.txt" 2>&1; echo "exit:$?"`.
     Expected: exit 1; the last line `27 of 34 cases passed`; the lines beginning `FAIL` exactly these seven cases:
     `chain_inside`, `chain_across`, `chain_three_and_one_apart`, `touching_not_combined`,
     `later_edit_before_a_combined_change`, `two_files_each_chained`, `chain_undoing_to_no_change_still_refused`; every
     case whose name begins `refuse_` a `PASS`. This shows that every refusal the applier had still fires on the
     extended one, and that the tests tell the two apart. Anything else in (b): STOP.
   - **(c) The chained edits of both edit lists, on copies.** Make `<scratch>/lists/R`. Write each of the five
     specification files of §1 check 5 into it, at the same name, from the start commit, each in its own call:
     `git show <the start commit>:<path> > "<scratch>/lists/R/<path>"; echo "exit:$?"`. Each copy's `git hash-object`
     must print its blob in §1 check 5. Then
     `python -I tools/audit/stretch_verify/apply_edit_list.py records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md "<scratch>/lists/R" "<scratch>/lists/report_1.json" > "<scratch>/lists/out_1.txt" 2>&1; echo "exit:$?"`.
     Expected: exit 0; in the report, `outcome` `applied`, `checks` all `true`, 63 edits each with `occurrences` 1,
     `combined` exactly `[[10, 11, 12], [16, 17, 18], [20, 21], [37, 38, 39]]`, and each file's `after` blob:
     - `FRAMEWORK.md`: `1dd0c7626467cca8af441a865be468bea9c3b1a7`
     - `cowork_derived_specification_l0_l1_2026_09_03.md`: `06e6afa6ba845bfabed677c0d15e298623563c1a`
     - `cowork_derived_specification_l2_2026_10_10.md`: `55927cb4434f4648e5bca1e03d4735cdac051894`
     - `cowork_derived_specification_l3_2026_11_08.md`: `32aad5605b113446e1767bc8fe740cd7cf131227`
     - `cowork_derived_specification_voice_leading_axis_2026_12_02.md`: `6ff375c61716f4d7637d3ecd6c0b5b4b4efc3b12`
     Then, on the same folder,
     `python -I tools/audit/stretch_verify/apply_edit_list.py records/cowork/edit_lists/edit_list_coherence_review_second_2026_12_07.md "<scratch>/lists/R" "<scratch>/lists/report_2.json" > "<scratch>/lists/out_2.txt" 2>&1; echo "exit:$?"`.
     Expected: exit 0; `outcome` `applied`, `checks` all `true`, 61 edits each with `occurrences` 1, `combined` exactly
     `[[9, 22], [25, 29], [26, 30]]`, and each file's `after` blob:
     - `FRAMEWORK.md`: `6590781709ae0f9ccdc256731d43c9bd843a7e47`
     - `cowork_derived_specification_l0_l1_2026_09_03.md`: `6fcddfc972357c5ca19e4419cfb901f31f674120`
     - `cowork_derived_specification_l2_2026_10_10.md`: `1b5e07abab050f06acfc1e61f060d90fcdbaea37`
     - `cowork_derived_specification_l3_2026_11_08.md`: `3d7c9878a1d98b28bb8a39d78e07bad50ec47a38`
     - `cowork_derived_specification_voice_leading_axis_2026_12_02.md`: `79ec12b0448b2961f351a5d29dda9e2ea0ff82d2`
     Read the `combined` field and the blobs at each report with the Read tool or the Grep tool. Then
     `git hash-object` on each of the five files in `<scratch>/lists/R` must print the second list's blobs above. The
     working tree's specification files are not touched: run `tools/audit/changed_paths.py` again; none of the five may
     be listed. Anything else in (c): STOP.
   - **(d) Who else reads the applier.** The Grep tool, files-with-matches mode, for `apply_edit_list` under `tools/`;
     list every hit outside `tools/audit/stretch_verify/` in the report. Report only; not a STOP.
   - **(e) The commit.** Stage exactly the three files by name. Subject exactly:
     `tools: the applier admits edits that build on one another, with its tests (Ruling 1 of the applier chained-edits record, 2026-12-07)`.
     PUSH; verify; `git show --stat` must show exactly the three files: the applier and the README modified, the test
     file added.
5. **The report**, `records/cc/reports/cc_report_applier_extension_and_landing_2026_12_07_rerun.md` (*former name,
   kept:* `records/cc/reports/cc_report_applier_extension_and_landing_2026_12_07.md`, now the stopped first run's
   report, which is committed and is not touched), carrying §4 items 1 to 9. Stage it alone, subject exactly
   `report: the applier-extension and landing run of 2026-12-07, rerun`. PUSH; verify;
   `git show --stat` must show that path alone.
6. **The end-state guard run.**
   `python tools/audit/gen_guard_state.py > "<scratch>/guard_out.txt" 2>&1; echo "exit:$?"`. Read
   `tools/audit/guard_state.json` → `summary` (Grep for `"summary"` first) and `the_population` →
   `unclassified_candidates`, and the same fields at the start commit
   (`git show <the start commit>:tools/audit/guard_state.json > "<scratch>/guard_start.json"; echo "exit:$?"`).
   Expected: `unclassified_candidates` empty; `run` equal; the set of `failing_tools` equal to the start's, except that
   `tools/audit/gen_defense_share.py` may have left it if the start listed it; `passing` and `failing` moved by exactly
   that. If all hold: stage `tools/audit/guard_state.json` alone, subject exactly
   `close: end-state guard run after the applier-extension and landing run of 2026-12-07`, PUSH, verify, `git show
   --stat` showing that path alone. If not: do not commit it; `git restore tools/audit/guard_state.json; echo
   "exit:$?"`, and report the difference tool by tool.

## 4. What the report states, and the same in your closing message

1. §1's results, each value as printed; the pin and its declared departure; §2 item 3's result for each file; the
   landing set as found, path by path; every other listed path with its class.
2. Act 1: the exit codes, the two moved values old and new, and the commit's full hash, or that it was current.
3. The landing commit by full hash, verified, and `origin/master` at it; act 3's results per tool (exit codes; any
   movement by field and its cause; the regeneration commit's hash if one was made).
4. Act 4: (a)'s three blobs; (b)'s two last lines and every `FAIL` line of each run; (c)'s two reports' `outcome`,
   `checks`, `combined` and `after` blobs, as read; (d)'s hits; (e)'s commit by full hash, verified.
5. Act 6's comparison, field by field.
6. Every departure from this file, declared; and a sentence that no recommendation is written anywhere.
7. **The self-check** (`CLAUDE.md`, its last section, with order (ii)): re-read the diff of every file you created or
   changed (`git diff <the commit before act 4> <act 4's commit> > "<scratch>/ext_diff.txt"; echo "exit:$?"`, and act 1's
   and act 3's diffs) against all five items and `DEFECT_TYPES.md`; say, per file and item, what you checked and found.
   A violation found is reported, not fixed.
8. Every value read at its object in this session, with the command or tool named (order (iii)).
9. The start time and `date -Iseconds` taken just before the report, with the difference.
10. **In the closing message only:** the report commit and the end-state commit by full hash, verified, and
    `origin/master` at the last; act 6's result. Last sentence, exactly: *"The applier-extension and landing run ends
    here. Its commits and the report are pushed. Nothing else was done."* If the run stopped, write *"The
    applier-extension and landing run stopped as the report says"* in place of the second sentence; if the report was not
    yet written, write it with what was done, commit it alone with the subject
    `report: the applier-extension and landing run of 2026-12-07, rerun, stopped as the report says`, at the rerun's
    report name of act 5, and push.

## 5. Stop conditions

STOP and do nothing further except §4 item 10 when: the banner lacks its check; any check in §1 fails or a path §1
check 4 names as a STOP is listed; `CLAUDE.md` is not in context; act 1's diff moves anything not admitted, or its
second `--check` fails; a check before act 2 fails or a commit shows another path; act 3 finds an untracked file left, a
different set of modifications, `gen_status_batch_bound.py` red, an exit 2, a failing second `--check`, or a movement
not admitted; act 4 (a), (b) or (c) differs from what is expected; a push cannot be verified; this file seems to
conflict with `CLAUDE.md` or itself. **Not a STOP:** act 4 (d)'s hits; an end-state guard result other than expected
(reported, not committed).

## 6. The exact text of the three tool files

**The applier**, `tools/audit/stretch_verify/apply_edit_list.py`: eight replacements, applied in this order with the
Edit tool, each old text found exactly once in the file as it stands. The text between each pair of five-backtick lines
is exact, indentation included; where an old text ends at a line end, so does its new text.

**Applier replacement 1.** Old text, exactly:

`````
this script until a Cowork sitting has verified its pilot (#19).")
`````

New text, exactly:

`````
this script until a Cowork sitting has verified its pilot (#19).")
The admission of edits that build on one another (WHAT IT DOES, its second paragraph) was added on
Ruling 1 of records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md by the
run of records/cc/instructions/cc_instruction_applier_extension_and_landing_2026_12_07.md, with its
tests in test_apply_edit_list.py. It is NOT YET ESTABLISHED: nothing may rest on it until a Cowork
sitting has verified that run at the objects (#19).
`````

**Applier replacement 2.** Old text, exactly:

`````
  text began is recorded. Before anything is written it checks:
    C1 each edit's new text stands in the final text of its file at the place the edit put it;
    C2 replacing every placed new text by its edit's current text, the last placement in the
       file first, gives back the file's text before any edit, character for character;
    C3 each file's length after equals its length before plus, over its edits, the length of
       the new text minus the length of the current text, in characters;
    C4 the files changed are exactly the files the edits name.
`````

New text, exactly:

`````
  text began is recorded.
  An edit whose current text lies inside, or across, new text that earlier edits of the same run
  placed in the same file is admitted: the edits concerned become one combined change, whose
  current text is the stretch of the file's text before the run that they replace together, and
  whose new text is what stands there after this edit. Each edit's own current text must still
  occur exactly once in its turn. A change is an edit that was not combined, or a combined change.
  Before anything is written it checks:
    C1 each change's new text stands in the final text of its file at the place the change put it;
    C2 replacing every change's new text by its current text, the last in the file first, gives
       back the file's text before any edit, character for character;
    C3 each file's length after equals its length before plus, over its changes, the length of
       the new text minus the length of the current text, in characters;
    C4 the files changed are exactly the files the edits name.
`````

**Applier replacement 3.** Old text, exactly:

`````
  - a current text that occurs other than exactly once (overlapping occurrences counted) in
    its file's text at the time it is applied;
  - a current text whose span overlaps the new text an earlier edit placed in the same file
    (one edit rewriting another's text is outside what this script can check);
`````

New text, exactly:

`````
  - a current text that occurs other than exactly once (overlapping occurrences counted) in
    its file's text at the time it is applied;
`````

**Applier replacement 4.** Old text, exactly:

`````
  edits       : per edit, its number, its file, the line counts of its current and new texts,
                the occurrence count found and the line number recorded (null where the run
                stopped before reaching that edit);
`````

New text, exactly:

`````
  edits       : per edit, its number, its file, the line counts of its current and new texts,
                the occurrence count found and the line number recorded (null where the run
                stopped before reaching that edit), and combined_with: the earlier edits it was
                combined with in its turn (empty when none);
  combined    : each combined change as the list of its edit numbers, or null when the run stopped
                before the checks;
`````

**Applier replacement 5.** Old text, exactly:

`````
                                'occurrences': None, 'line': None})
`````

New text, exactly:

`````
                                'occurrences': None, 'line': None, 'combined_with': []})
`````

**Applier replacement 6.** Old text, exactly:

`````
        end = idx + len(cur)
        for p in f['placements']:
            ps, pe = p['start'], p['start'] + len(p['new'])
            if max(idx, ps) < min(end, pe) or (ps == pe and idx < ps < end):
                raise Refusal('Edit %d: its current text overlaps the new text Edit %d placed in %s'
                              % (e['number'], p['number'], e['file']))
        rep['line'] = t.count('\n', 0, idx) + 1
        f['text'] = t[:idx] + new + t[end:]
        delta = len(new) - len(cur)
        for p in f['placements']:
            if p['start'] + len(p['new']) <= idx:
                continue
            if p['start'] >= end:
                p['start'] += delta
            else:
                raise Refusal('Edit %d: internal position error against Edit %d' % (e['number'], p['number']))
        f['placements'].append({'number': e['number'], 'start': idx, 'current': cur, 'new': new})
`````

New text, exactly:

`````
        end = idx + len(cur)
        # the earlier placements in this file whose new text this edit's current text lies inside or across
        hit = [p for p in f['placements']
               if max(idx, p['start']) < min(end, p['start'] + len(p['new']))
               or (len(p['new']) == 0 and idx < p['start'] < end)]
        rep['line'] = t.count('\n', 0, idx) + 1
        f['text'] = t[:idx] + new + t[end:]
        delta = len(new) - len(cur)
        if hit:
            # one combined change: the span [a, b) of the text before this edit that covers this edit's current
            # text and every placement it touches, measured back to the file's text before the run
            a = min([idx] + [p['start'] for p in hit])
            b = max([end] + [p['start'] + len(p['new']) for p in hit])
            for p in f['placements']:
                if any(p is q for q in hit):
                    continue
                if not (p['start'] + len(p['new']) <= a or p['start'] >= b):
                    raise Refusal('Edit %d: internal position error against Edit %d' % (e['number'], p['number']))
            before_run = t[a:b]
            for p in sorted(hit, key=lambda q: q['start'], reverse=True):
                s = p['start'] - a
                before_run = before_run[:s] + p['current'] + before_run[s + len(p['new']):]
            numbers = sorted([e['number']] + [n for p in hit for n in p['numbers']])
            f['placements'] = [p for p in f['placements'] if not any(p is q for q in hit)]
            placed = {'number': e['number'], 'numbers': numbers, 'start': a, 'current': before_run,
                      'new': f['text'][a:b + delta]}
            rep['combined_with'] = [n for n in numbers if n != e['number']]
        else:
            a, b = idx, end
            placed = {'number': e['number'], 'numbers': [e['number']], 'start': idx, 'current': cur, 'new': new}
        for p in f['placements']:
            if p['start'] + len(p['new']) <= a:
                continue
            if p['start'] >= b:
                p['start'] += delta
            else:
                raise Refusal('Edit %d: internal position error against Edit %d' % (e['number'], p['number']))
        f['placements'].append(placed)
`````

**Applier replacement 7.** Old text, exactly:

`````
    report['checks'] = {'C1': c1, 'C2': c2, 'C3': c3, 'C4': c4}
`````

New text, exactly:

`````
    report['combined'] = [p['numbers'] for f in files.values() for p in f['placements'] if len(p['numbers']) > 1]
    report['checks'] = {'C1': c1, 'C2': c2, 'C3': c3, 'C4': c4}
`````

**Applier replacement 8.** Old text, exactly:

`````
              'files': [], 'edits': [], 'checks': {'C1': None, 'C2': None, 'C3': None, 'C4': None}}
`````

New text, exactly:

`````
              'files': [], 'edits': [], 'combined': None,
              'checks': {'C1': None, 'C2': None, 'C3': None, 'C4': None}}
`````

**The README**, `tools/audit/stretch_verify/README.md`: two replacements, in this order, the same way. The second one's
old text begins with a line feed: the blank line before the heading.

**README replacement 1.** Old text, exactly:

`````
"**Not yet established**: see *The applier* below") |
`````

New text, exactly:

`````
"**Not yet established**: see *The applier* below"). Since 2026-12-07 it admits an edit that builds on earlier edits as one combined change, **not yet established**: see the last paragraph of *The applier* |
`````

**README replacement 2.** Old text, exactly:

`````

## Limits — where the scripts STOP or do not reach
`````

New text, exactly:

`````

**Extended 2026-12-07: edits that build on one another** (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md`, the user's "B"), by the run of `records/cc/instructions/cc_instruction_applier_extension_and_landing_2026_12_07.md`. An edit whose current text lies inside, or across, new text that earlier edits of the same run put into the same file is admitted, the edits concerned being treated as one combined change measured from the file's text before the run, and checks C1 to C4 applied to that combined change; every other refusal stands. Its tests are `test_apply_edit_list.py` in this folder (`python3 -I test_apply_edit_list.py <empty scratch folder>`), which also show every earlier refusal still firing. **Not yet established:** nothing may rest on the extension until a Cowork sitting has verified that run at the objects (#19). The rest of the applier stays established as above.

## Limits — where the scripts STOP or do not reach
`````

**The test file**, `tools/audit/stretch_verify/test_apply_edit_list.py`: the text between the two five-backtick lines,
followed by one line feed.

`````
"""Tests of apply_edit_list.py: every refusal its docstring lists, and the admission of edits that
build on one another (Ruling 1 of
records/cowork/rulings/cowork_rulings_2026_12_07_applier_chained_edits_sitting.md).

Usage: python3 -I test_apply_edit_list.py <empty scratch folder>

Each case builds its own folder under the scratch folder, runs the applier in this script's folder
as a separate process (python -I), and compares exit code, outcome, refusal text, files and report
with what the case expects. A refused case must leave every file under its base folder byte for byte
as it was. It prints one line per case, then the number passed, and exits 0 only if all passed.

Not tested: the refusal "unexpected error" (no input provokes it without changing the applier), and
the LIMITS of the docstring (a failure while moving files into place, or while writing the final
report, after files were moved).
"""
import sys, os, json, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
APPLIER = os.path.join(HERE, 'apply_edit_list.py')
F = '````'


def edit(n, path_line, cur, new, fences=None):
    if fences is None:
        body = [path_line, '', 'Current text:', '', F, cur, F, '', 'New text:', '', F, new, F, '']
    else:
        body = [path_line, ''] + fences
    return '\n'.join(['### Edit %d — case' % n, ''] + body)


def lst(*edits):
    return '# Edit list for a test\n\n## 2. The edits\n\n' + '\n'.join(edits)


def run_case(root, name, files, listing, expect_exit, expect_refusal=None, expect_files=None,
             expect_combined=None, list_bytes=None, report_in_missing_folder=False, prepare=None):
    d = os.path.join(root, name)
    base = os.path.join(d, 'base')
    os.makedirs(base)
    for p, data in files.items():
        full = os.path.join(base, *p.split('/'))
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, 'wb') as fh:
            fh.write(data if isinstance(data, bytes) else data.encode('utf-8'))
    lp = os.path.join(d, 'list.md')
    if listing is not None or list_bytes is not None:
        with open(lp, 'wb') as fh:
            fh.write(list_bytes if list_bytes is not None else listing.encode('utf-8'))
    if prepare:
        prepare(base)
    before = snapshot(base)
    rp = os.path.join(d, 'no_such_folder', 'report.json') if report_in_missing_folder else os.path.join(d, 'report.json')
    proc = subprocess.run([sys.executable, '-I', APPLIER, lp, base, rp],
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    out = proc.stdout.decode('utf-8', 'replace')
    problems = []
    if proc.returncode != expect_exit:
        problems.append('exit %d, expected %d' % (proc.returncode, expect_exit))
    report = None
    if not report_in_missing_folder:
        try:
            report = json.load(open(rp, encoding='utf-8'))
        except Exception as ex:
            problems.append('report unreadable: %s' % ex)
    else:
        if 'the report file cannot be written' not in out:
            problems.append('no report-file refusal printed')
    if report is not None:
        if expect_exit == 0:
            if report['outcome'] != 'applied':
                problems.append('outcome %r' % report['outcome'])
            if any(v is not True for v in report['checks'].values()):
                problems.append('checks %r' % report['checks'])
        else:
            if report['outcome'] != 'refused':
                problems.append('outcome %r' % report['outcome'])
            if expect_refusal and (report['refusal'] is None or expect_refusal not in report['refusal']):
                problems.append('refusal %r, expected it to contain %r' % (report['refusal'], expect_refusal))
        if expect_combined is not None and report.get('combined') != expect_combined:
            problems.append('combined %r, expected %r' % (report.get('combined'), expect_combined))
    after = snapshot(base)
    if expect_exit != 0:
        if after != before:
            problems.append('a refused run changed the base folder')
    if expect_files is not None:
        for p, text in expect_files.items():
            got = after.get(p)
            if got != text.encode('utf-8'):
                problems.append('file %s is %r, expected %r' % (p, got, text))
    print('%s  %s%s' % ('PASS' if not problems else 'FAIL', name, '' if not problems else '  ' + '; '.join(problems)))
    return not problems


def snapshot(base):
    snap = {}
    for dp, _ds, fs in os.walk(base):
        for f in fs:
            full = os.path.join(dp, f)
            snap[os.path.relpath(full, base).replace('\\', '/')] = open(full, 'rb').read()
    return snap


def main(argv):
    if len(argv) != 2:
        print(__doc__.split('\n\n')[1])
        return 2
    root = argv[1]
    if os.path.exists(root) and os.listdir(root):
        print('the scratch folder must be empty or absent')
        return 2
    os.makedirs(root, exist_ok=True)
    T = 'alpha beta gamma\ndelta\n'
    one = lambda cur, new: lst(edit(1, '**File:** `a.md`', cur, new))
    cases = [
        # --- every refusal the docstring lists ---
        ('refuse_cr_in_list', {'a.md': T}, None, 2, 'the edit list contains a carriage return',
         dict(list_bytes=one('beta', 'BETA').replace('\n', '\r\n').encode('utf-8'))),
        ('refuse_cr_in_file', {'a.md': 'alpha beta\r\n'}, one('beta', 'BETA'), 2, 'the file a.md contains a carriage return', {}),
        ('refuse_list_missing', {'a.md': T}, None, 2, 'the edit list cannot be read', {}),
        ('refuse_file_missing', {}, one('beta', 'BETA'), 2, 'the file a.md cannot be read under the base folder', {}),
        ('refuse_list_not_utf8', {'a.md': T}, None, 2, 'the edit list is not valid UTF-8',
         dict(list_bytes=one('beta', 'BETA').encode('utf-8') + b'\xff')),
        ('refuse_file_not_utf8', {'a.md': b'beta \xff\n'}, one('beta', 'BETA'), 2, 'the file a.md is not valid UTF-8', {}),
        ('refuse_no_edit', {'a.md': T}, '# nothing\n', 2, 'holds no edit', {}),
        ('refuse_number_gap', {'a.md': T}, lst(edit(1, '**File:** `a.md`', 'beta', 'B'), edit(3, '**File:** `a.md`', 'delta', 'D')),
         2, 'do not run 1, 2, 3', {}),
        ('refuse_no_file_line', {'a.md': T}, lst(edit(1, 'File: a.md', 'beta', 'B')), 2, 'has no "**File:**" line', {}),
        ('refuse_file_line_neither_form', {'a.md': T}, lst(edit(1, '**File:** a.md', 'beta', 'B')), 2, 'is of neither form', {}),
        ('refuse_unclosed_backtick', {'a.md': T}, lst(edit(1, '**File:** `a.md', 'beta', 'B')), 2, 'opens a backtick and does not close it', {}),
        ('refuse_as_edit_unknown', {'a.md': T}, lst(edit(1, '**File:** as Edit 4', 'beta', 'B')), 2, 'names no earlier edit', {}),
        ('refuse_path_empty', {'a.md': T}, lst(edit(1, '**File:** ``', 'beta', 'B')), 2, 'the file path is empty', {}),
        ('refuse_path_backslash', {'a.md': T}, lst(edit(1, '**File:** `x\\a.md`', 'beta', 'B')), 2, 'contains a backslash', {}),
        ('refuse_path_leading_slash', {'a.md': T}, lst(edit(1, '**File:** `/a.md`', 'beta', 'B')), 2, 'begins with "/"', {}),
        ('refuse_path_dotdot', {'a.md': T}, lst(edit(1, '**File:** `x/../a.md`', 'beta', 'B')), 2, 'contains a ".." part', {}),
        ('refuse_path_colon', {'a.md': T}, lst(edit(1, '**File:** `C:/a.md`', 'beta', 'B')), 2, 'contains a colon', {}),
        ('refuse_three_fences', {'a.md': T}, lst(edit(1, '**File:** `a.md`', None, None, fences=[F, 'beta', F, F, 'B'])),
         2, 'fence line(s) found, so not exactly two fenced blocks', {}),
        ('refuse_heading_inside_fence', {'a.md': T}, lst(edit(1, '**File:** `a.md`', 'beta\n## S8.', 'B\n## S8.')),
         2, 'fence line(s) found, so not exactly two fenced blocks', {}),
        ('refuse_empty_current', {'a.md': T}, one('', 'B'), 2, 'the current text is empty', {}),
        ('refuse_not_found', {'a.md': T}, one('omega', 'B'), 2, 'occurs 0 time(s)', {}),
        ('refuse_found_twice', {'a.md': 'beta beta\n'}, one('beta', 'B'), 2, 'occurs 2 time(s)', {}),
        ('refuse_found_twice_overlapping', {'a.md': 'aaa\n'}, one('aa', 'B'), 2, 'occurs 2 time(s)', {}),
        ('refuse_check_c4', {'a.md': T}, one('beta', 'beta'), 2, 'check(s) failed: C4', {}),
        ('refuse_write_failure', {'a.md': T}, one('beta', 'B'), 2, 'a changed file could not be written',
         dict(prepare=lambda base: os.makedirs(os.path.join(base, 'a.md.apply_edit_list.tmp')))),
        ('refuse_report_not_writable', {'a.md': T}, one('beta', 'B'), 2, None, dict(report_in_missing_folder=True)),
        # --- the admission of edits that build on one another, and what still holds ---
        ('chain_inside', {'a.md': 'A B C\n'},
         lst(edit(1, '**File:** `a.md`', 'B', 'X Y Z'), edit(2, '**File:** as Edit 1', 'Y', 'W')),
         0, None, dict(expect_files={'a.md': 'A X W Z C\n'}, expect_combined=[[1, 2]])),
        ('chain_across', {'a.md': 'A B C\n'},
         lst(edit(1, '**File:** `a.md`', 'B', 'X Y'), edit(2, '**File:** as Edit 1', 'Y C', 'Q')),
         0, None, dict(expect_files={'a.md': 'A X Q\n'}, expect_combined=[[1, 2]])),
        ('chain_three_and_one_apart', {'a.md': 'one\ntwo\nthree\nfour\n'},
         lst(edit(1, '**File:** `a.md`', 'two', 'two\nnote 1'), edit(2, '**File:** as Edit 1', 'note 1', 'note 1\nnote 2'),
             edit(3, '**File:** as Edit 1', 'note 2\nthree', 'note 2\nnote 3\nthree'), edit(4, '**File:** as Edit 1', 'four', 'FOUR')),
         0, None, dict(expect_files={'a.md': 'one\ntwo\nnote 1\nnote 2\nnote 3\nthree\nFOUR\n'}, expect_combined=[[1, 2, 3]])),
        ('touching_not_combined', {'a.md': 'A B C\n'},
         lst(edit(1, '**File:** `a.md`', 'B', 'XY'), edit(2, '**File:** as Edit 1', ' C', '-C')),
         0, None, dict(expect_files={'a.md': 'A XY-C\n'}, expect_combined=[])),
        ('later_edit_before_a_combined_change', {'a.md': 'A B C\n'},
         lst(edit(1, '**File:** `a.md`', 'C', 'X Y'), edit(2, '**File:** as Edit 1', 'Y', 'Z'), edit(3, '**File:** as Edit 1', 'A', 'AAA')),
         0, None, dict(expect_files={'a.md': 'AAA B X Z\n'}, expect_combined=[[1, 2]])),
        ('two_files_each_chained', {'a.md': 'A B\n', 'd/b.md': 'P Q\n'},
         lst(edit(1, '**File:** `a.md`', 'B', 'B1'), edit(2, '**File:** `d/b.md`', 'Q', 'Q1'),
             edit(3, '**File:** as Edit 1', 'B1', 'B2'), edit(4, '**File:** as Edit 2', 'Q1', 'Q2')),
         0, None, dict(expect_files={'a.md': 'A B2\n', 'd/b.md': 'P Q2\n'}, expect_combined=[[1, 3], [2, 4]])),
        ('chain_current_text_twice_still_refused', {'a.md': 'A B C\n'},
         lst(edit(1, '**File:** `a.md`', 'B', 'X X'), edit(2, '**File:** as Edit 1', 'X', 'W')),
         2, 'occurs 2 time(s)', {}),
        ('chain_undoing_to_no_change_still_refused', {'a.md': 'A B C\n'},
         lst(edit(1, '**File:** `a.md`', 'B', 'X'), edit(2, '**File:** as Edit 1', 'X', 'B')),
         2, 'check(s) failed: C4', {}),
    ]
    passed = 0
    for name, files, listing, code, refusal, extra in cases:
        extra = dict(extra)
        ok = run_case(root, name, files, listing, code, refusal,
                      expect_files=extra.pop('expect_files', None),
                      expect_combined=extra.pop('expect_combined', None), **extra)
        passed += ok
    print('%d of %d cases passed' % (passed, len(cases)))
    return 0 if passed == len(cases) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
`````
