# Cowork handoff entry 1346 — 2026-11-30 — THE CORRECTED STANDING APPLIER-RUN INSTRUCTION AND FIRST EDIT LIST ARE CHECKED; THE RERUN GOES TO CLAUDE CODE

**The current entry point.** Entry 1345 stands as written; this entry takes over from it as the entry point. The rules
and the plan in force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`; this sitting added one
paragraph to its §6 item 2 and one line to its closing record of updates, and removed nothing. The user's words, the
files staged and the shell use are in the log beside this entry. **[checked]** means read at the object by this sitting;
**[relayed]** means not; **[reading]** means this sitting's inference.

## 1. State

- **Git** [checked at `.git/HEAD`, `.git/refs/heads/master` and `.git/refs/remotes/origin/master`]: `HEAD` is
  `ref: refs/heads/master`; master and origin/master are both at `5c57d177e33c322876875e36783f7b73c17d2da0`. The central
  repository itself was not read.
- **`CLAUDE.md`** 162,011 bytes, 1795952985242; **`CLAUDE_ARCHIVE.md`** 34,353 bytes, 1795952985242 [checked at the
  folder listing; equal to entry 1345 §1].
- **Session-start read values** [checked at the folder listing and the staged copy; equal to entry 1345 §1, so nothing
  was read in full]: `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207;
  `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416.
- **Changed by this sitting, in place:** the standing instruction
  `records/cc/instructions/cc_instruction_applier_run_standing_2026_11_30.md` and the edit list
  `records/cowork/edit_lists/edit_list_l3_act_first_surface_9_2026_11_30.md` (each a check record in its banner,
  nothing else), and the standing file. New and untracked: this entry and its log.
- **No Claude Code run is in progress.**
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **Both corrected files hold at the tip; nothing needed correcting** [checked at the tip's commit and trees, read by
   `gitobj.py` with every hash recomputed, and at staged copies of the working-tree files]. The details are in the two
   check records. In short:
   - the edit list and the instruction are tracked (`80908521…`, `2ea96098…`), so the corrected finding rule is the one
     that finds the edit list; the first run's report is tracked (`bbcb06a9…`) and no `…_run_2.md` exists;
   - H4 and H5 reproduced by this sitting's own in-memory replay: each current text once, at lines 1816 and 1504, the
     result `9a78f4bd…`; §3's eleven changes give `1b54c76d…` and `7efbdcf2…` from `d86ac8ab…` and `678727e2…`;
     `rebuild.py` is `d994c92f…`;
   - untracked in `records/cowork/handoff/` are exactly entries 1344 and 1345 with their logs; in
     `records/cc/instructions/` only the excepted duplicate; none in `records/cowork/edit_lists/`; nothing in
     `records/cowork/rulings/` or `ratification_surfaces/` newer than what the first run landed; the three tracked
     modifications are at H6's blobs in the tree;
   - the guard state on disk is the tree's `db6c7f54…` (run 83, passing 70, failing 13, `unclassified_candidates`
     empty), none of act 3's six tools failing.
2. **For H6, `<N>` is 1346**, named in the edit list's banner.
3. **Not established** [reading]: whether a passing guard reads `tools/audit/stretch_verify/` without naming it, and so
   would turn red once act 4 removes `rebuild.py`; act 8 reports such a result and does not commit it, not a STOP.
   Whether the guard admits `git diff --name-only` on a folder; §1 check 0 has its fallback.
4. **Self-check of what this sitting wrote** (coherence, completeness, correctness, words that claim too much): each
   claim in the two check records names the object that established it, and what was not checked is said. Principles
   touched: #6, #12, #14, #15, #19; conforming. No comparison of measured quantities, so #24 does not arise.
5. **Capacity and degradation, judged out loud:** the work fitted this sitting. No degradation tell of mine was seen.
   Nothing seen here suggests Opus was insufficient for this work.

## 3. The next step

The applier run goes to Claude Code, as the standing file §6 item 2 says. Then a Cowork sitting verifies the run's
commits at the objects before the second list is written.

**Carried, for the user, not acted on** (his standing instruction of 2026-09-26): entries 1335 to 1345 §3 stand. The
five verdicts missing from `gen_guard_classification.py` stay owed, not placed (the standing file §6 item 2).

## 4. Who does what, in this order

1. **THE USER opens ONE NEW Claude Code session** in `C:\s\MS` and gives it exactly this text:
   > Read and execute `records/cc/instructions/cc_instruction_applier_run_standing_2026_11_30.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
2. **While Claude Code runs, nothing is written under `records/cowork/handoff/` or `records/cowork/rulings/`** (the
   standing file §2 item 12). Do not start a Cowork session that writes there until Claude Code has finished.
3. **When Claude Code has finished**, THE USER opens ONE NEW Cowork session in the Project `C:\s\MS`, with the folder
   `C:\s\MS` connected, and gives it exactly this text. Nothing needs attaching.
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_forty_six.md, and verify at the objects the commits of the applier run its §4 handed to Claude Code, before the second edit list is written. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
4. **This session is read only** once this entry is landed (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**
