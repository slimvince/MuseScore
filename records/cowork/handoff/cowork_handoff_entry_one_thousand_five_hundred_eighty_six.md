# Cowork handoff entry 1586 — 2026-12-07 — THE RESUME RUN STOPPED RIGHTLY AT ACT A ON A WRITING-SIDE ORDERING DEFECT; A SECOND RESUME DISPATCH IS WRITTEN AND CHECKED BY TOOL

**The current entry point.** It takes over from entry 1585, whose §3 step 2 it did as far as the run allowed. The rules
and the plan are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, under the leaner method (its §2 item
32). **[checked]** read or run at the object; **[reading]** this sitting's inference.

## 1. State

- **The current commit** [checked at the refs and the commit object]: `f163efee3e81f204b22abcc5fb696eeae3707ca3`,
  `origin/master` the same. It is the resume run's report commit.
- **Session-start values** [relayed from the resume run's report, which derived them by size at that commit; the commit
  adds only the report, so they are unchanged]: `STATUS.md` 12,041; `DECISIONS.md` 120,603;
  `tools/audit/nongating_apparatus_rows.json` 178,409.
- **On disk, uncommitted** [checked by hashing staged copies]: the three regenerations at the blobs both resume
  dispatches pin; the first resume dispatch at its pin `f78c2b19…`; entry 1585, its log and the standing file as
  entry 1585's log records them.
- **Landed by this sitting, not in git**, each staged back and compared by SHA-256 (values in the log): the second
  resume dispatch; the standing file (one *Added* line under Next, two dated notes on two Owed items, the trailer); this
  entry and its log.
- **No Claude Code run is in progress.** Model `claude-opus-5-5`. **A suspicion, with its evidence, as the user asked
  on 2026-11-12:** three runs in a row stopped on defects of the writing side's dispatches [checked at the banners and
  reports]. The dispatch written at entry 1583, on `claude-opus-5-5`, left an amended surface out of its landing set
  (first run), and its Owed list named one of three stale artifacts (rerun), which its correction at entry 1584, whose
  model that banner does not record, did not catch. The resume dispatch of entry 1585, on `claude-opus-5-5`, ordered a
  check its own files make fail. Whether a Fable sitting would have caught them is not known.

## 2. What this sitting established

1. **The resume run's one commit holds what its report says, and no other path** [checked: every object's SHA-1
   recomputed]. `f163efee…`'s parent is `fce85facee…`; the trees differ only at
   `records/cc/reports/cc_report_applier_extension_resume_2026_12_07.md`, added, at blob `e4acc73c…`, which equals the
   file on disk. The report was read whole; Claude Code's closing message agrees with it and was treated as unverified.
2. **The stop is correct, and the defect is ours** [checked in the generator's code]. `gen_per_session_reading.py`'s
   `population_rows` lists `records/cowork/handoff/` on disk and stops (exit 2) on any `cowork_handoff_entry_*` file
   git has never added. Its other two populations use the prefixes `cc_instruction_l3_comparison_tabulation_` and
   `cc_report_l3_comparison_tabulation_`, which no file of this run matches. The resume dispatch required its
   `--check` to pass at act A and landed entry 1585 only at act C, so act A could never pass (DT-20). Its boot-chain
   anchors sit in entries 118 and 152, and it does not read the standing file, so this sitting's edits cannot trip an
   earlier stop.
3. **A second resume dispatch, not a correction in place,** because the first resume dispatch's pin is recorded in a
   committed report: `records/cc/instructions/cc_instruction_applier_extension_resume_second_2026_12_07.md`. It points
   at the first resume dispatch and copies none of it, with four changes: a new §1 (tip `f163efee…`; a landing set of
   seven, adding the first resume dispatch and this entry and its log); act A expects that one stop from
   `gen_per_session_reading.py` and still requires 0 from the other five; act C lands the seven; a new report name. After
   act C's landing no handoff file is untracked, so the earlier dispatch's act 3 can then run that generator. Every full
   hash in it was compared by tool with a value established this sitting.
4. **A lesson:** before a dispatch orders a generator's `--check`, the writing side checks whether any file it writes
   and leaves uncommitted lies in that generator's inputs, and orders the landing first where it does. This is the same
   kind of miss as entry 1585 §2 item 5's lesson, at a different place.
5. **Degradation tells:** none observed this sitting.

## 3. The next step

1. **Now:** the user hands the second resume dispatch to Claude Code (§4 step 1).
2. **Then:** a new Cowork sitting verifies that run at the objects (#19): each commit and its tree, the three tool
   blobs, the report whole, and Claude Code's closing message as unverified. The report to read is
   `records/cc/reports/cc_report_applier_extension_resume_second_2026_12_07.md`. If the run holds, the same sitting
   writes, and checks by tool, the instruction for the one run that applies both lists, as entry 1583 §3 step 2 says,
   and before ordering any `--check` it applies §2 item 4's lesson. Reads as entry 1583 §3 step 2, with entries 1584 to
   1586 added.

## 4. Who does what

1. **Now:** give Claude Code, in a NEW session:

   ```
   Read and execute `records/cc/instructions/cc_instruction_applier_extension_resume_second_2026_12_07.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

   Wait for its closing message. Do not start any Cowork session that writes under `records/cowork/` or
   `ratification_surfaces/` while it runs, and do not touch the three regenerated files under `tools/audit/`.
2. **After it ends:** connect `C:\s\MS` to ONE NEW Cowork session and paste:

   ```
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_five_hundred_eighty_six.md: do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, reading_pass\tools\replay_edit_list.py, reading_pass\tools\interface_check.py, reading_pass\tools\per_file_list.py, reading_pass\tools\rival_chains.py, tools\audit\stretch_verify\apply_edit_list.py and tools\audit\stretch_verify\test_apply_edit_list.py on container copies, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

   The line is entry 1585's with the entry's name changed.

The log is `cowork_handoff_entry_one_thousand_five_hundred_eighty_six_log.md`. **This session is read only** once this
entry is landed.
