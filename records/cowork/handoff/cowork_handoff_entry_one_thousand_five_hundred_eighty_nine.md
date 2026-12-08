# Cowork handoff entry 1589 — 2026-12-08 — THE APPLICATION RUN STOPPED CORRECTLY ON A WRITING-SIDE DEFECT; THE CORRECTED INSTRUCTION RUNS ONLY LIVE GUARDS

**The current entry point.** It takes over from entry 1588, whose §3 step 2 it did as far as the run went. The rules
and the plan are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, under the leaner method (its §2 item 32).
**[checked]** read or run at the object; **[reading]** this sitting's inference.

## 1. State

- **The current commit** [checked at the refs]: `297b1c6add5c08c645990c0c8cdfac6249a23bcc`, `origin/master` the same.
- **Session-start values** [checked: the commits since entry 1588's start change only paths under `records/`, read at
  the tree objects, so the three files are as entry 1588 recorded them, not read]: `STATUS.md` 12,041; `DECISIONS.md`
  120,603; `tools/audit/nongating_apparatus_rows.json` 178,409.
- **Landed by this sitting, not in git**, each staged back and compared by SHA-256 (values in the log): the instruction
  `records/cc/instructions/cc_instruction_coherence_review_application_run_resumed_2026_12_08.md`; the standing file
  (one *Added* line under Next, the trailer); this entry and its log. The instruction lands them.
- **No Claude Code run is in progress.** Model `claude-opus-5-5`; no sign that it was not sufficient.

## 2. What this sitting established

1. **The stopped run, verified at the objects** [checked by reading the loose objects on staged copies, each SHA-1
   recomputed]: commit `723030840c4015ca3199edd4ffcf4a5f6d4c992f`, parent `ca85dd90c0…`, subject as ordered; its tree
   differs from the start's only under `records/cc/instructions/` and `records/cowork/handoff/`, by exactly the six
   files, each at the blob the instruction gave (the log blob `c6daab0f…`, the instruction `db423c6b…`). Commit
   `297b1c6add5c08c645990c0c8cdfac6249a23bcc`, parent the landing, adds the report alone; its blob `26dcf629…` equals the
   file on disk. The report was read whole; Claude Code's closing message agrees with it.
2. **The cause of the stop** [checked at the start commit's `tools/audit/guard_state.json`, `historical_records` →
   `tools`, 25 invocations]: three of the eight tools the instruction's act 2 ran — `gen_l0_l1_outgoing_population.py`,
   `gen_l3_outgoing_population.py`, `gen_per_session_reading.py` — are retired, each with `--check` as its retired
   invocation and its artifact frozen as committed (#12). Act 2 would have stopped again at (e) and at (h). The other
   five, and `gen_derivation_boot_pack.py`, are in `runs` with `--check`, exit 0, `PASS`. The stop and Claude Code's
   restore of the rewritten artifact were correct.
3. **The corrected instruction** [checked: written as an edited copy of the checked instruction of 2026-12-07, each
   change by exact replacement, the diff read whole]: new start commit; a landing set of four (this file's two, the
   standing file, the instruction); act 2 and act 6 run only the five live guards (and the boot pack in act 6), and no
   tool listed under `historical_records` in any form, act 9 included; one stopped-report path, whether the stop comes
   before or after the landing. Everything else — §1 checks 5 to 7, §2, acts 3 to 5, act 8's expected values — is the
   checked text unchanged; none of it depends on the two commits, which touch only `records/` [checked above].
4. **For the retrospective, not acted on** [checked at the standing file's §6 lines, not at git]: the four point-in-time
   tools were retired on 2026-12-06 (commits `8cd378df4f…`, `ce5461eae4…`, `110383e4b0…`), yet the dispatches of
   2026-12-07 regenerated two of their frozen artifacts (`l3_outgoing_population.json` and `per_session_reading.json` in
   `9e26a33a3c…`; `per_session_reading.json` again in `e10ac4ac63…`). Each dispatch carried the act-2 tool list from
   the one before, and no sitting checked that list against `historical_records`. Whether those two artifacts should go
   back to their frozen blobs is the retrospective's question [reading: it does not touch the application].
5. **Capacity and degradation:** capacity was not judged out loud before the work began, the same departure from the
   standing file §2 item 5 as entry 1588's; the step fitted one sitting. Degradation tells: none observed.

## 3. The next step

1. **Now:** the user hands the corrected instruction to Claude Code (§4 step 1).
2. **Then:** a new Cowork sitting verifies that run at the objects (#19): each commit and its tree, the five
   specification files at the second list's H4 expected blobs, any regenerated artifact's two blobs, the report
   `records/cc/reports/cc_report_coherence_review_application_run_resumed_2026_12_08.md` whole, and Claude Code's
   closing message as unverified. Then the coherence review's retrospective, which takes §2 item 4 and the revision of
   the working method (the standing file §6). Model `claude-opus-5-5`.

## 4. Who does what

1. **Now:** give Claude Code, in a NEW session:

   ```
   Read and execute `records/cc/instructions/cc_instruction_coherence_review_application_run_resumed_2026_12_08.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

   Wait for its closing message. Do not start any Cowork session that writes under `records/cowork/` or
   `ratification_surfaces/` while it runs, and do not touch the five specification files.
2. **After it ends:** connect `C:\s\MS` to ONE NEW Cowork session and paste:

   ```
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_five_hundred_eighty_nine.md: do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, reading_pass\tools\replay_edit_list.py, reading_pass\tools\interface_check.py, reading_pass\tools\per_file_list.py, reading_pass\tools\rival_chains.py, tools\audit\stretch_verify\apply_edit_list.py and tools\audit\stretch_verify\test_apply_edit_list.py on container copies, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

   The line is entry 1588's with the entry's name changed.

The log is `cowork_handoff_entry_one_thousand_five_hundred_eighty_nine_log.md`. **This session is read only** once this
entry is landed.
