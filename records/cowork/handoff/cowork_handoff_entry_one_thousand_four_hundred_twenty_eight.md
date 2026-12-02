# Cowork handoff entry 1428 — 2026-12-02 — ENTRY 1427'S CORRECTION TO THE LANDING INSTRUCTION IS CHECKED, NO CORRECTION; THE LANDING RUN AND THEN THE APPLIER RUN ARE HANDED OVER BY THIS SITTING

**The current entry point.** Entry 1427 stands as written; this entry takes over from it. The rules and the plan in force
are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. The user's words and the files staged are in the log
beside this entry. **[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]** means
this sitting's inference.

## 1. State

- **Session-start values** [checked at the folder listings]: `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md`
  120,603 / 1794081137207; `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416 (all equal to entry
  1427 §1).
- **The connected folders:** `C:\s\MS` and `C:\s\ms-antigravity`.
- **Git** [checked at the three reference files]: analysis repository `master` = `origin/master` at
  `ac7d32ee4f6fe866be974a23b1148b01251b09c5` (unchanged since entry 1427). Research repository not read; `main` at
  `8ce517e56fa6b87f7151c21d50586b6301d78eec` [relayed, entry 1423].
- **The files entry 1427 landed** match the SHA-1 its log records (the landing instruction, the standing file, entry
  1427) [checked].
- **Written by this sitting, not yet in git**, each landed with the commit tool and proved by staging back and comparing
  [checked]; sizes and SHA-1 in the log:
  - `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`: one check line in its banner;
  - `records/cowork/handoff/cowork_rules_and_plan_in_force.md`: one Done line, the Next line, the provenance line;
  - this entry and its log.
- **Still not in git from earlier sittings:** everything entries 1424 §1 to 1427 §1 list, and the research-repository
  instruction and its two reports [checked at the stopped run's report §1 check 4, except entry 1427's own files,
  checked at their hashes]. The landing run takes them, except the lighter applier instruction and the edit list, which
  the applier run lands.
- **No Claude Code run is in progress.** **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **Entry 1427's correction holds at the diff** [checked]. The stopped landing run pinned the landing instruction with
   `git hash-object -w` before entry 1427 touched it; that blob, `f25e46453c8b18adc2ab308df594e7fe57ab0b66`, was
   written out with `blobout.py` (its hash recomputed) and its SHA-1 is `3523a7a477…`, the file as entry 1426 landed
   it. Against it the current file differs at exactly the four places entry 1427 names (its banner paragraph, §0's added
   paragraph, §1 check 4's landing-set sentence and its STOP clause), and each former wording marked at its place
   matches the pinned text.
2. **No path the stopped run's report lists would still be a STOP** [checked]. The STOP file,
   `records/cc/instructions/cc_instruction_research_repository_2026_12_02.md`, and the two reports the run listed as
   other untracked paths are now in the landing set. The other paths keep their class: the 18 handoff files, the
   standing file, the 5 ruling records, the 3 root `cowork_*.md` files and the landing instruction are landed; the edit
   list, the lighter applier instruction and the stretch-9 instruction are not landed and not a STOP; the rest are the
   expected untracked paths. Entry 1427 and this entry, each with its log, are untracked under
   `records/cowork/handoff/` and so in the landing set too.
3. **The correction's ground holds** [checked]: the research-repository instruction's §0 says *"The report is landed by
   the next landing run"* (its line 44), and entry 1423 §1 gives the instruction and both reports to the next landing
   run.
4. **Noted, not corrected:** the research-repository instruction names a third report path for a stopped second run,
   `cc_report_research_repository_stopped_second_run.md`; the stopped run's report does not list it, it is not in the
   landing set, and under `records/cc/reports/` it would be listed and not a STOP (§1 check 4, *"List any other in the
   report; not landed, not a STOP"*). The check line records this.
5. **Not established, as entry 1427 §2 item 4:** whether landing the three added paths moves an act-2 artifact; such a
   movement is admitted if a path the landing commit added caused it [reading].
6. **Degradation, judged out loud:** no tell from the user's list seen. The sitting stops because its step is done and
   the next acts are Claude Code's.

## 3. The next step

1. **The landing run, then the applier run**, handed over by this sitting (§4), as entry 1426 §3 item 1 gave them.
2. **Then a new Cowork sitting verifies both runs as its first act** (as entry 1426 §3 item 2), including that the
   landing commit adds the research-repository instruction and its two reports.
3. **Then the procedure's step 2, the ledger** (entry 1421 §3 item 2). Carried: entry 1421 §3 items 3 to 5.

**Carried, for the user, not acted on:** as entry 1424.

## 4. Who does what

1. **THE USER gives Claude Code the landing run**, in a new Claude Code session on `C:\s\MS`, pasting exactly:

   ```
   Read and execute `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

   Wait for its closing message. **Nothing is written into `C:\s\MS` by any Cowork session while it runs.**
2. **Only if the landing run ended without a STOP and reports its commit pushed**, THE USER gives Claude Code the
   applier run, in another new Claude Code session, pasting exactly:

   ```
   Read and execute `records/cc/instructions/cc_instruction_applier_run_lighter_2026_11_30.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

   If the landing run stopped, do **not** give the applier run; go to step 3.
3. **When the applier run has ended (or the landing run stopped), THE USER opens ONE NEW Cowork session** on `C:\s\MS`,
   with `C:\s\ms-antigravity` also connected, and pastes this as its first message, exactly:

   ```
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_four_hundred_twenty_eight.md: do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

   With it, paste Claude Code's closing message(s) from steps 1 and 2.

Steps 1 and 2 are given to the user in this session's chat one at a time (the plan file §2 item 18): step 1 now, step 2
when he returns with the landing run's closing message.

**This session is read only** once this entry is landed.

**If the user overrules any of this or changes the order, the session follows him.**
