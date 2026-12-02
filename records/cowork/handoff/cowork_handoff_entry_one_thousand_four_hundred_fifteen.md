# Cowork handoff entry 1415 — 2026-12-02 — THE LANDING INSTRUCTION'S CORRECTED SENTENCE IS CHECKED, NO CORRECTION; THE LANDING RUN AND THEN THE APPLIER RUN GO TO CLAUDE CODE

**The current entry point.** Entry 1414 stands as written; this entry takes over from it. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, changed by this sitting by one progress note in
its §6, marked entry 1415. The user's words, the files staged and the shell use are in the log beside this entry.
**[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]** means this sitting's
inference.

## 1. State

- **Session-start values** [checked at the staging result; equal to entry 1414 §1, so none was read in full]:
  `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207;
  `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416.
- **The connected folder:** `C:\s\MS` was among the connected folders at the device-info call.
- **Git** [relayed from entry 1414 §1, not re-read]: the tip was `a0aa2d0ac9e72bbec30b5ed1cab50b46a4679563`; no Claude
  Code run since, as far as this sitting knows. Each run checks its own start commit.
- **Written by this sitting**, each landing proved by staging back and comparing byte for byte: one check line in the
  banner of `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`; the standing file's §6 note; this entry
  and its log.
- **No Claude Code run is in progress** at the time of writing. **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **Session start** [checked]: the device-info call; the three compares from one staging call (all equal); the
   standing file's §2 and its §6 note marked entry 1414.
2. **The landing instruction's corrected §0 sentence agrees with the ruling and with every other clause; no
   correction** [checked at Ruling 1 (c) of `records/cowork/rulings/cowork_rulings_2026_11_30_lighter_applier_route_sitting.md`
   and at its surface's alternatives B and C, lines 121 to 160]. The ruling's (c) names only handoff entries, their logs
   and the standing file for the landing run; the reach to every other writing-side file rests on C being *"As B"* and
   B giving *"All writing-side files"* to the landing run [reading, the same reading entries 1413 and 1414 took]. C keeps
   with an applier run its own edit list and *"a modified standing instruction if there is one"*: exactly the two
   exceptions the sentence now names. C also lets an applier run land ruling records and surfaces; the landing
   instruction lands them too, on §0's own P-4 ground, which is an overlap and not a conflict. Against the rest of the
   file: §0's *"does NOT do"* paragraph (*"lands no edit list and no applier-run instruction"*), §1 check 4 (edit lists
   and the lighter applier-run instruction not landed, not a STOP; the landing set includes `reading_pass/` and the axis
   draft), act 2 and §5 all agree. Its banner now records the check, naming this entry.
3. **Both instructions carry the checks their banners ask for** [checked at each banner]: the landing instruction, a
   check after its latest correction by a sitting other than its correctors (this one); the lighter applier
   instruction, checked 2026-11-30 by entry 1356 and not corrected since; the edit list, checked by entry 1414
   (relayed from entry 1414 §2 item 2, not re-read; that entry says it needs no further check).
4. **Why the landing run goes first** [checked at the lighter applier instruction §0 and §1]: the applier run STOPs on
   any untracked file under `records/cowork/handoff/`, because `gen_per_session_reading.py` stops on one. This entry,
   its log and the standing file are therefore landed on the device before the landing run starts, so that run commits
   them.
5. **Capacity and degradation:** well within; none of the tells seen.
6. **Shell use, declared:** container only, within the opening line: read-only searches on staged copies; `python3 -I`
   scripts that edited container copies; one `python3 -I` read of a saved folder listing. No device-shell call.

## 3. The next step

1. **The user runs the two Claude Code runs**, in the order of §4.
2. **Then a NEW writing sitting** verifies both runs as its first act (the standing file §3 item 8), from their reports
   and the commits they name. The comparison with the external compilation then waits for the user's word that it is
   ready.

**Carried, for the user, not acted on:** as entry 1412.

## 4. Who does what, in this order

1. **THE USER opens ONE NEW Claude Code session** in `C:\s\MS` and gives it exactly this text:
   > Read and execute `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
2. **Wait** until its closing message ends with *"The landing run ends here. The landing, the report and the end-state
   guard run are committed and pushed. Nothing else was done."* If it ends *"The landing run stopped as the report
   says"*, do not start step 3; open a new Cowork session with the text of step 5 instead.
3. **THE USER opens ANOTHER NEW Claude Code session** in `C:\s\MS` (not the one from step 1) and gives it exactly this
   text:
   > Read and execute `records/cc/instructions/cc_instruction_applier_run_lighter_2026_11_30.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
4. **Wait** until its closing message ends with *"The applier run ends here. The landing, the application, the report
   and the end-state guard run are committed and pushed. Nothing else was done."* (or *"The applier run stopped as the
   report says"*). Both runs push to the central repository themselves.
5. **THE USER then opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and
   gives it this text:
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_four_hundred_fifteen.md: verify the two Claude Code runs as the first act (the standing file §3 item 8), then continue as the standing file's §6 says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.

**What not to do:** do not start step 3 before step 2's closing sentence; do not run both at once; do not give either
text to a Cowork session; do not let any Cowork session write under `records/cowork/handoff/` or
`records/cowork/rulings/` while either run is going (the standing file §2 item 12). The model for the Claude Code runs is
yours to choose.

**This session is read only** once this entry is landed.

**If the user overrules any of this or changes the order, the session follows him.**
