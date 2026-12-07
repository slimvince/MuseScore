# Cowork handoff entry 1585 — 2026-12-07 — THE RERUN HOLDS AT THE OBJECTS AND STOPPED RIGHTLY AT ACT 3; A RESUME DISPATCH IS WRITTEN AND CHECKED BY TOOL

**The current entry point.** It takes over from entry 1584, whose §3 step 2 it did, as far as the run allowed. The rules
and the plan are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, under the leaner method (its §2 item
32). **[checked]** read or run at the object; **[reading]** this sitting's inference.

## 1. State

- **The current commit** [checked at the refs and the commit object]: `fce85facee4076d24e342dc4f800888ae2339c2b`,
  `origin/master` the same. It is the rerun's report commit.
- **Session-start values** [checked by directory listing]: `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md`
  120,603 / 1794081137207; `tools/audit/nongating_apparatus_rows.json` 178,409 / 1796597307743. All unchanged.
- **On disk, uncommitted, left by the rerun** [checked]: the three regenerated artifacts named in §2 item 3, at the
  blobs the resume dispatch pins.
- **Landed by this sitting, not in git**, each staged back and compared by SHA-256 (values in the log): the resume
  dispatch; the standing file (one *Added* line under Next, two dated notes on two Owed items, the trailer); this entry
  and its log.
- **No Claude Code run is in progress.** Model `claude-opus-5-5`; no sign that it was not sufficient.

## 2. What this sitting established

1. **The rerun's commits hold what its report says, and no other path** [checked: every object's SHA-1 recomputed]. The commit chain
   is `96ad49fb51… → f5773d1f60… → a3085e91be… → fce85facee…`. Act 1 changed `tools/audit/defense_share.json` alone,
   one value, 229962 → 229975. The landing changed 3 tracked paths and added 132, the opening surface at its pinned blob
   `37513f85…` and the earlier dispatch at its pin `7396379a…`. The report commit added the report alone. The landed
   standing file and entry 1584 equal the SHA-256 values in entry 1584's log.
2. **The stop is correct under the dispatch's rule** [checked]. At the start commit `OPEN_ITEMS.md` is 368,345 bytes,
   while `l3_outgoing_population.json` records 365,718 (eight times) and `per_session_reading.json` records the whole
   session-start read as 229,962. Both were already out of date from the OI-384 commit, like `defense_share.json`,
   and the dispatch's Owed list named only that one.
3. **The three regenerations on disk were compared field by field with their committed blobs** [checked]. Every moved
   field comes either from the landing's paths or from the OI-384 commit's growth of `OPEN_ITEMS.md` and of the gating
   list; nothing else moved. The fields are listed in the resume dispatch's act A.
4. **A resume dispatch, not a correction in place.** The earlier dispatch's §6 names its own path in the applier text,
   so its file must stay unchanged; it is committed, and its §1 checks would stop at once. The resume dispatch,
   `records/cc/instructions/cc_instruction_applier_extension_resume_2026_12_07.md`, points at it for act 4, §6, act 3
   (after its own landing) and act 6, and copies none of them. Its every full hash was compared by tool with a value
   established this sitting; the guard state at the start commit lists none of the six generators as failing, so the
   earlier act 6 expectation holds. **Not checkable from here:** the generators' exit codes. **Not checked by listing:**
   untracked files under `records/cowork/handoff/`, `ratification_surfaces/` and `reading_pass/` (the rulings folder
   was listed and holds nothing newer than the landing); the dispatch's STOP catches any.
5. **A lesson:** when an Owed item names one artifact made stale by a commit, the writing side checks every artifact the
   dispatch's act 3 names at the start commit against the same cause, not only the one named. **Errors:** this sitting
   called the device shell once, against the opening instruction; the call was refused and nothing ran. Counted as one
   tell. One tell is not two; no handover is owed for it.
6. **An observation, no act** [reading]: in `per_session_reading.json` the "latest three" handoff files are now entries
   1562 and 1563, not the newest, because the landing added all ninety in one commit at one time. The generator's
   tie-break was not read.

## 3. The next step

1. **Now:** the user hands the resume dispatch to Claude Code (§4 step 1).
2. **Then:** a new Cowork sitting verifies that run at the objects (#19): each commit and its tree, the three tool blobs,
   the report whole, and Claude Code's closing message as unverified. The report to read is
   `records/cc/reports/cc_report_applier_extension_resume_2026_12_07.md`. If the run holds, the same sitting writes, and
   checks by tool, the instruction for the one run that applies both lists, as entry 1583 §3 step 2 says. Reads as
   entry 1583 §3 step 2, with entries 1584 and 1585 added.

## 4. Who does what

1. **Now:** give Claude Code, in a NEW session:

   ```
   Read and execute `records/cc/instructions/cc_instruction_applier_extension_resume_2026_12_07.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

   Wait for its closing message. Do not start any Cowork session that writes under `records/cowork/` or
   `ratification_surfaces/` while it runs, and do not touch the three regenerated files under `tools/audit/`.
2. **After it ends:** connect `C:\s\MS` to ONE NEW Cowork session and paste:

   ```
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_five_hundred_eighty_five.md: do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, reading_pass\tools\replay_edit_list.py, reading_pass\tools\interface_check.py, reading_pass\tools\per_file_list.py, reading_pass\tools\rival_chains.py, tools\audit\stretch_verify\apply_edit_list.py and tools\audit\stretch_verify\test_apply_edit_list.py on container copies, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

   The line is entry 1584's with the entry's name changed.

The log is `cowork_handoff_entry_one_thousand_five_hundred_eighty_five_log.md`. **This session is read only** once this
entry is landed.
