# Cowork handoff entry 1583 — 2026-12-07 — THE DISPATCH IS WRITTEN AND CHECKED BY TOOL: THE APPLIER'S EXTENSION, THE LANDING, AND THE OWED REGENERATION; THE SECOND EDIT LIST CORRECTED SO THE APPLIER CAN PARSE IT

**The current entry point.** It takes over from entry 1582, whose §3 step it does. The rules and the plan are in
`records/cowork/handoff/cowork_rules_and_plan_in_force.md`, under the leaner method (its §2 item 32). **[checked]** read
or run at the object; **[reading]** this sitting's inference.

## 1. State

- **Session-start values** [checked]: `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207;
  `tools/audit/nongating_apparatus_rows.json` 178,409 / 1796597307743. All unchanged.
- **The current commit** [checked at the refs]: `150296de7132a454dd00bf10a0631759d654c603`, `origin/master` the same.
- **Landed by this sitting, not in git**, each staged back and compared by SHA-256 (values in the log): the dispatch
  `records/cc/instructions/cc_instruction_applier_extension_and_landing_2026_12_07.md`; the second edit list, corrected;
  the standing file (an *Added* line under Next; a note on two Owed items); this entry and its log.
- **No Claude Code run is in progress.** Model `claude-opus-5-5`; no sign that it was not sufficient.

## 2. What this sitting established

1. **The extension, built and tested in the container** [checked by tool]. An edit whose current text lies inside or
   across new text that earlier edits put into the same file is merged with them into one change, measured from the
   file's text before the run; C1 to C4 run on that change; every other refusal stands. On the first list it combines
   exactly Edits 10–12, 16–18, 20–21 and 37–39 (the seven chained edits, eight overlaps, as recorded) and gives the
   first list's five H4 blobs. Its 34 tests all pass; on the applier at its start blob the same tests pass every refusal
   case and fail exactly the seven chained cases.
2. **The second edit list could not be parsed by the applier** [checked by tool]. Edits 12, 20, 28 and 37 each carried a
   heading line (`## …` or `### …`) inside both fences, and the applier ends an edit at such a line: refused at Edit 12
   before any edit, on the old applier and the new one alike. The tool check of entry 1581 used the replay tool's parser,
   which reads fences differently, so it missed this. **Corrected** as an apparent error under the user's rule of
   2026-09-22 and the leaner-method ruling (2): the heading line removed from the end of both blocks of the four edits,
   and for Edit 20 the preceding line of `FRAMEWORK.md` added at the start of both, since its current text was otherwise
   found twice. No word an edit adds changed; former wording in the list's banner. With the extension, the corrected
   list gives its five H4 blobs, combining Edits 9–22, 25–29 and 26–30. H5 named only 22 and 30; corrected, former
   wording kept.
3. **The dispatch** carries the three tool files' exact text and their blobs, and was checked by rebuilding all three
   from its own text, then rerunning the tests and both lists with the rebuilt applier: every expected value reproduced.
   It also carries the Owed regeneration of `tools/audit/defense_share.json`. Not carried, as not mechanical: the
   grading tool's open-items row (`tools/dcml_parser.py`), the three staleness fixes of the audit findings, and the
   lighter instruction's change, which belongs with the instruction for the run that applies both lists.
4. **A lesson:** a mechanical check of an edit list is made with the applier itself on container copies, now allowed,
   not with a second parser. **Errors:** none counted as tells.

## 3. The next step

1. **Now:** the user hands the dispatch to Claude Code (§4 step 1).
2. **Then:** a new Cowork sitting verifies that run at the objects (#19): each commit and its tree, the three tool blobs,
   the report whole, and Claude Code's closing message as unverified. If it holds, the same sitting writes, and checks
   by tool, the instruction for the one run that applies both lists (two applier invocations, first list then second,
   on lists already in git), carrying §2 item 23 of the standing file (the run regenerates what its own application
   makes stale). Model `claude-opus-5-5`; reads: this entry, the dispatch, its report, the standing file §2 items 23 and
   32, §3 item 8 and §5's four orders.

## 4. Who does what

1. **Now:** give Claude Code, in a new session:

   ```
   Read and execute `records/cc/instructions/cc_instruction_applier_extension_and_landing_2026_12_07.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

   Wait for its closing message. Do not start any Cowork session that writes under `records/cowork/` while it runs.
2. **After it ends:** connect `C:\s\MS` to ONE NEW Cowork session and paste:

   ```
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_five_hundred_eighty_three.md: do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, reading_pass\tools\replay_edit_list.py, reading_pass\tools\interface_check.py, reading_pass\tools\per_file_list.py, reading_pass\tools\rival_chains.py, tools\audit\stretch_verify\apply_edit_list.py and tools\audit\stretch_verify\test_apply_edit_list.py on container copies, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

   The line is entry 1582's with the entry's name changed and the test file added.

The log is `cowork_handoff_entry_one_thousand_five_hundred_eighty_three_log.md`. **This session is read only** once this
entry is landed.
