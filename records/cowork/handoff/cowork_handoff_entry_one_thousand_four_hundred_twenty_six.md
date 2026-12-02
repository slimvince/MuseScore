# Cowork handoff entry 1426 — 2026-12-02 — ENTRY 1425'S TWO CORRECTIONS ARE CHECKED, NO CORRECTION; THE LANDING RUN AND THEN THE APPLIER RUN ARE HANDED OVER BY THIS SITTING

**The current entry point.** Entry 1425 stands as written; this entry takes over from it. The rules and the plan in force
are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. The user's words and the files staged are in the log
beside this entry. **[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]** means
this sitting's inference.

## 1. State

- **Session-start values** [checked at the folder listings]: `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md`
  120,603 / 1794081137207; `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416 (all equal to entry
  1425 §1).
- **The connected folders:** `C:\s\MS` and `C:\s\ms-antigravity`.
- **Git** [checked at the three reference files]: analysis repository `master` = `origin/master` at
  `9a3a154692a474bd6c10f03fb58bf200d1ddd52a`. Research repository not read; `main` at
  `8ce517e56fa6b87f7151c21d50586b6301d78eec` [relayed, entry 1425].
- **Written by this sitting, not yet in git**, each landed with the commit tool and proved by staging back and comparing
  [checked]; sizes and SHA-1 in the log:
  - `records/cc/instructions/cc_instruction_applier_run_lighter_2026_11_30.md`: one check line in its banner;
  - `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`: one check line in its banner;
  - `records/cowork/handoff/cowork_rules_and_plan_in_force.md`: one Done line, the Next line, the first Owed item, the
    provenance line;
  - this entry and its log.
- **Still not in git from earlier sittings:** everything entries 1424 §1 and 1425 §1 list [relayed]. The landing run
  takes them with the files above, except the lighter applier instruction and the edit list, which the applier run lands
  (the landing instruction §1 check 4) [checked at that check].
- **No Claude Code run is in progress.** **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The lighter applier instruction's §2 item 3, as entry 1425 corrected it, holds** [checked]. Its four steps are the
   route the applier run's report records (`records/cc/reports/cc_report_applier_run_edit_list_axis_consume_and_profiles_2026_12_02.md`
   §1, the session-start read, and §6 item 2), in the same order and with the same pass condition; the modification
   time is not read and is declared, as the run did. The guard's code lists `get-item` among the PowerShell reading
   commands it refuses and exempts `git cat-file` given an explicit hash (`tools/audit/shell_read_guard.py`,
   `POWERSHELL_UTILITIES` and `GIT_OBJECT_READ`). Against the committed blob `c05d6b22f8…` (tree of `9a3a154692`, walked
   with `gitobj.py`, blob written with `blobout.py`), the file differs only by the banner paragraphs of entries 1418 and
   1425 and by §2 item 3.
2. **The landing instruction's added passage holds** [checked]: the same four steps, step (4) taking the size from the
   newest handoff entry's §1, where §2 already takes the three values. Against the committed blob `66972403d9…`, the
   file differs only by entry 1425's banner paragraph and the added passage.
3. **Noted, not corrected, because neither changes what a run does or concludes:** in both files step (1) says the
   blob equality *"shows the file's content equals the start commit's"*, which holds with line ends normalized as git
   normalizes them (steps (3) and (4) account for the carriage returns); in the landing instruction the added passage's
   end is not marked at its place (it ends at *"Do not route around the guard."*). A correction would need a further
   checking sitting before either run [reading]. Each check line records both points.
4. **Not re-read by this sitting:** the two landing reports of 2026-12-02 on their use of `Get-Item` (entry 1425 read
   them); whether exactly one edit list is untracked (the applier run's §1 check 0 stops if not).
5. **Degradation, judged out loud:** no tell from the user's list seen. The sitting stops because its step is done and
   the next acts are Claude Code's.

## 3. The next step

1. **The landing run, then the applier run**, handed over by this sitting (§4). The landing run comes first because
   handoff entries are untracked (the plan file §3, route C).
2. **Then a new Cowork sitting verifies both runs as its first act** (the plan file §3, item 8, *"The reading lists,
   fitted"*: the three git reference files; each commit and its trees down to each changed path with `gitobj.py`;
   `blobout.py` where a report names a movement; each report whole; Claude Code's closing messages treated as
   unverified; each changed file's blob against H4's expected blob; each landing commit against its report's list).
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
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_four_hundred_twenty_six.md: do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

   With it, paste Claude Code's closing message(s) from steps 1 and 2.

Steps 1 and 2 are given to the user in this session's chat one at a time (the plan file §2 item 18): step 1 now, step 2
when he returns with the landing run's closing message.

**This session is read only** once this entry is landed.

**If the user overrules any of this or changes the order, the session follows him.**
