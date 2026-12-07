# Cowork handoff entry 1584 — 2026-12-07 — THE DISPATCH'S FIRST RUN STOPPED ON A WRITING-SIDE SURFACE NEVER LANDED; THE DISPATCH IS CORRECTED IN PLACE AND RECHECKED BY TOOL

**The current entry point.** It takes over from entry 1583, whose §3 step 2 it did. The rules and the plan are in
`records/cowork/handoff/cowork_rules_and_plan_in_force.md`, under the leaner method (its §2 item 32). **[checked]** read
or run at the object; **[reading]** this sitting's inference.

## 1. State

- **The current commit** [checked at the refs]: `96ad49fb514c4ba88c149fb1515fb676dbb7edaa`, `origin/master` the same.
  It is the stopped run's report commit, whose parent is `150296de71…` [checked: the commit object, its hash recomputed].
- **Session-start values** [checked]: `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207;
  `tools/audit/nongating_apparatus_rows.json` 178,409 / 1796597307743. All unchanged.
- **Landed by this sitting, not in git**, each staged back and compared by SHA-256 (values in the log): the dispatch,
  corrected in place; the standing file (one *Added* line under Next); this entry and its log.
- **No Claude Code run is in progress.** Model `claude-opus-5-5`; no sign that it was not sufficient.

## 2. What this sitting established

1. **The run stopped as its report says, and did nothing else** [checked]. The report
   (`records/cc/reports/cc_report_applier_extension_and_landing_2026_12_07.md`) was read whole. Its commit carries that
   file alone on top of the start commit. No act ran.
2. **The cause is writing-side work that was never landed, not damage** [checked: the start commit's blob `154b814d06…`
   and the working tree's `37513f8547…`, compared in the container]. The sitting booted on entry 1540 changed the
   opening surface's status to RULED and added three dated, marked amendments (§2 item 3, §3 items 10 and 13, §4), with
   the former wording kept. The dispatch's STOP rule did not allow for a tracked surface amended on the writing side.
3. **The dispatch is corrected in place**, with four changes, each recorded in its banner with the former wording kept:
   the start commit; the surface in the landing set, pinned to its blob; the STOP rule's exception for it; and the
   report under its own name, so the committed report of the stopped run is not overwritten. It keeps its file name
   because §6's applier text names it. §6 is byte-identical, so the earlier tool check of the three tool files stands.
4. **Every other expected value was rechecked by tool on staged copies**, so that the rerun does not stop on a stale
   one [checked]: §1 check 5's five specification blobs, check 6's two edit lists, the applier and the README, the
   `claude_md_finer_archive.json` blob test (line endings only), and §2 item 3's three files. Git's index was compared
   with the disk under `records/cowork/`, `reading_pass/`, `records/cc/instructions/` and `ratification_surfaces/`: the
   only tracked modifications are the standing file, `reading_pass/research_sorting.md` and the surface, all three now
   in the landing set. **Not checkable from here:** the exit codes of act 1's and act 3's generators.
5. **A lesson:** a dispatch that lands writing-side files has its STOP list checked against the index before it is
   handed over, not only its expected blobs. **Errors:** the earlier sitting's STOP list missed one amended surface;
   corrected as an apparent error under the user's rule of 2026-09-22. Not counted as a tell.

## 3. The next step

1. **Now:** the user hands the corrected dispatch to Claude Code (§4 step 1).
2. **Then:** as entry 1583 §3 step 2 says: a new Cowork sitting verifies the run at the objects (#19). The report to
   read is `records/cc/reports/cc_report_applier_extension_and_landing_2026_12_07_rerun.md`. If the run holds, the same
   sitting writes, and checks by tool, the instruction for the one run that applies both lists. Reads as entry 1583
   §3 step 2, with this entry added.

## 4. Who does what

1. **Now:** give Claude Code, in a NEW session:

   ```
   Read and execute `records/cc/instructions/cc_instruction_applier_extension_and_landing_2026_12_07.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

   Wait for its closing message. Do not start any Cowork session that writes under `records/cowork/` or
   `ratification_surfaces/` while it runs.
2. **After it ends:** connect `C:\s\MS` to ONE NEW Cowork session and paste:

   ```
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_five_hundred_eighty_four.md: do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, reading_pass\tools\replay_edit_list.py, reading_pass\tools\interface_check.py, reading_pass\tools\per_file_list.py, reading_pass\tools\rival_chains.py, tools\audit\stretch_verify\apply_edit_list.py and tools\audit\stretch_verify\test_apply_edit_list.py on container copies, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

   The line is entry 1583's with the entry's name changed.

The log is `cowork_handoff_entry_one_thousand_five_hundred_eighty_four_log.md`. **This session is read only** once this
entry is landed.
