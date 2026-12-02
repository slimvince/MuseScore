# Cowork handoff entry 1427 — 2026-12-02 — THE LANDING RUN STOPPED BEFORE LANDING, VERIFIED; THE LANDING INSTRUCTION CORRECTED TO TAKE THE RESEARCH-REPOSITORY INSTRUCTION AND ITS TWO REPORTS; A CHECK OF THAT CORRECTION IS NEXT

**The current entry point.** Entry 1426 stands as written; this entry takes over from it. The rules and the plan in force
are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. The user's words and the files staged are in the log
beside this entry. **[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]** means
this sitting's inference.

## 1. State

- **Session-start values** [checked at the folder listings]: `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md`
  120,603 / 1794081137207; `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416 (all equal to entry
  1426 §1).
- **The connected folders:** `C:\s\MS` and `C:\s\ms-antigravity`.
- **Git** [checked at the three reference files and the commit object]: analysis repository `master` = `origin/master`
  at `ac7d32ee4f6fe866be974a23b1148b01251b09c5`, whose parent is `9a3a154692a474bd6c10f03fb58bf200d1ddd52a`. Research
  repository not read; `main` at `8ce517e56fa6b87f7151c21d50586b6301d78eec` [relayed, entry 1423].
- **Written by this sitting, not yet in git**, each landed with the commit tool and proved by staging back and comparing
  [checked]; sizes and SHA-1 in the log:
  - `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`: one correction paragraph in its banner, one
    paragraph in §0, two changes in §1 check 4;
  - `records/cowork/handoff/cowork_rules_and_plan_in_force.md`: one Done line, the Next line, the provenance line;
  - this entry and its log.
- **Still not in git from earlier sittings:** everything entries 1424 §1, 1425 §1 and 1426 §1 list, and the
  research-repository instruction and its two reports (entry 1423 §1) [relayed, except as the stopped run's report
  lists them, which this sitting read]. The landing run takes them, except the lighter applier instruction and the
  edit list, which the applier run lands.
- **No Claude Code run is in progress.** **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The landing run of 2026-12-02 stopped at its §1 check 4, before landing anything, as its report says** [checked].
   Its one commit, `ac7d32ee4f`, adds exactly one path,
   `records/cc/reports/cc_report_landing_run_stopped_9a3a154692.md`, and nothing else: the trees of `9a3a154692` and
   `ac7d32ee4f` were walked with `gitobj.py` down to `records/cc/reports`, and differ only by that entry. Its blob
   `11271be647…` equals the working copy's hash. Its subject is the one the instruction's §4 item 7 gives for a stop
   before any landing commit. The applier run was rightly not given to Claude Code (entry 1426 §4 step 2).
2. **The cause of the stop is a gap in the record, not a fault of the run** [checked]. The untracked file is
   `records/cc/instructions/cc_instruction_research_repository_2026_12_02.md`. That instruction's §0 says *"The report
   is landed by the next landing run"*; entry 1423 §1 gives the instruction and both its reports to the next landing
   run. The landing instruction had never been widened to take them, and its §1 check 4 made any other untracked file
   under `records/cc/instructions/` a STOP. The run applied that check correctly.
3. **Corrected** (under the user's rule of 2026-09-22, an apparent error is fixed without asking): the landing
   instruction's §0 and §1 check 4 now take that instruction and its two reports,
   `records/cc/reports/cc_report_research_repository_stopped.md` and
   `records/cc/reports/cc_report_research_repository_8ce517e56f.md`, each if untracked or modified; the STOP clause
   reads *"not in the landing set"*. Each change is marked at its place with its former wording, and the banner records
   the correction and that it waits for a check. Nothing else in the file changed (the diff against the file as entry
   1426 landed it, SHA-1 `3523a7a477…`, shows only these four places). It changes no specification and no algorithm.
4. **Not established:** whether landing these three paths moves any act-2 artifact. The instruction's act 2 admits a
   movement only where a path the landing commit added caused it, so such a movement would be admitted and reported,
   not a stop [reading].
5. **Degradation, judged out loud:** no tell from the user's list seen. The sitting stops because the corrected
   instruction cannot run until a sitting other than this one checks it (its §1 check 0).

## 3. The next step

1. **A new Cowork sitting checks entry 1427's correction** to the landing instruction (it wrote no part of it), at the
   objects: the stopped run's report §1 check 4 list against the corrected landing set; that no untracked or modified
   path the report lists would still be a STOP; the diff against the file as entry 1426 landed it. If it holds, that
   sitting adds its check line and hands the landing run, and then the applier run, to the user one at a time, as
   entry 1426 §4 steps 1 and 2 gave them.
2. **Then a new Cowork sitting verifies both runs as its first act** (as entry 1426 §3 item 2).
3. **Then the procedure's step 2, the ledger** (entry 1421 §3 item 2). Carried: entry 1421 §3 items 3 to 5.

**Carried, for the user, not acted on:** as entry 1424.

## 4. Who does what

1. **THE USER opens ONE NEW Cowork session** on `C:\s\MS`, with `C:\s\ms-antigravity` also connected, and pastes this
   as its first message, exactly:

   ```
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_four_hundred_twenty_seven.md: do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

2. **Nothing is given to Claude Code by this sitting.** The instruction to hand the landing run to Claude Code comes
   from the sitting that checks the correction (the user's rule of 2026-10-26).

**This session is read only** once this entry is landed.

**If the user overrules any of this or changes the order, the session follows him.**
