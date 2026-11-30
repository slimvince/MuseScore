# Cowork handoff entry 1331 — 2026-11-30 — THE FIRST EDIT LIST AND THE STANDING APPLIER-RUN INSTRUCTION ARE CHECKED, CORRECTED IN PLACE AND LANDED; NEXT, THE USER HANDS THE RUN TO CLAUDE CODE

**The current entry point.** Entry 1330 is superseded as entry point and stands otherwise. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`; this sitting added to its §6 item 2 and its
provenance, and removed nothing. The user's words, the files staged and the shell use are in the log beside this entry.
**[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]** means this sitting's
inference.

## 1. State

- **Git** [checked, at the two reference files and `.git/HEAD`]: `ref: refs/heads/master`; `refs/heads/master` and
  `refs/remotes/origin/master` both read `500e20b16ac6836f1f396835c6ad62cf71ff707d`.
- **`CLAUDE.md`** 162,011 bytes, 1795952985242; **`CLAUDE_ARCHIVE.md`** 34,353 bytes, 1795952985242 [checked at the
  listing].
- **Session-start read values** [checked at the listing; equal to entry 1330 §1, so nothing was read in full]:
  `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207;
  `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416.
- **Unamended:** the L3 file, 220,485 bytes, 1795385040971, hashing to its start-commit blob `b4397e72…` [checked].
- **Landed by this sitting, each proved by staging back and comparing** [checked]: the corrected edit list
  `records/cowork/edit_lists/edit_list_l3_act_first_surface_9_2026_11_30.md` and the corrected standing instruction
  `records/cc/instructions/cc_instruction_applier_run_standing_2026_11_30.md`, each with its check recorded in its
  banner; the standing file's update; this entry and its log.
- **No Claude Code run is in progress.** The run may now be handed over (§4).
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The edit list's edits hold** [checked]: each current text is one whole line found exactly once at lines 1816 and
   1504 of the start-commit blob; every inserted word is surface 9 §3 and §4, joined as the list's §1 declares; the
   applier's own code, run in memory with nothing written, gives `applied`, C1 to C4 true, H5's line numbers and counts,
   and the after-blob `9a78f4bd…` (221,531 bytes, 2,134 line feeds).
2. **The landing list holds** [checked]: listing minus start tree, folder by folder, gives exactly H6's untracked set,
   the duplicate instruction excepted; `<N>` is 1331, recorded in the edit list's banner.
3. **The eleven one-off changes hold as text** [checked]: each old text occurs once at the start-commit blobs of the
   applier and the README, which the working-tree files equal; `rebuild.py` equals `d994c92f…`. N1, N2 and N4, run in
   memory on the changed applier, give the expected refusals and write nothing.
4. **Corrected, former wordings kept** [checked against the applier's code]: the docstring text in Changes 3 and 4 said
   a refusal writes no file under the base folder; if the first move into place fails, or a temporary file cannot be
   written, temporary files are left behind. A third *LIMITS* item now says so; the applier's expected blob becomes
   `1b54c76d…` (17,238 bytes), recomputed from the list's own blocks; act 4's commit subject drops "two"; the
   instruction's act 5 (c) checks for such files. Also narrowed: two sentences of the edit list's §3 (a colon in a path;
   whether a move failure can be provoked). In the instruction: the *H6's path missing* STOP contradicted the next item
   on the tracked modification, and §2 item 4 named act 6 for the diff, which act 5 reads.
5. **Checked and found to hold against the pilot dispatch and the protocol** [checked]: the four orders, the five
   self-check items (identical to the protocol's list), the usage and exit codes, the guard baseline (the working-tree
   `guard_state.json` equals its start blob: run 83, passing 70, failing 13), and the `claude_md_finer_archive.json`
   exception. Entry 1295 §2 items 2 to 4 support the docstring's and README's claim of establishment within a bound.
6. **Capacity and degradation, judged out loud:** the check fitted this sitting; no degradation tell noticed.

## 3. The next step

**The standing file §6 item 2, continued.** The user hands the run to Claude Code (§4 step 1). When Claude Code has
finished, a new Cowork sitting verifies its commits at the objects (the landing, the artifacts if any, act 4's commit,
the application, the report, the end-state guard run), reading Claude Code's report in full, before the second edit
list is written.

**Carried, for the user, not acted on:** as entry 1327 §3.

## 4. Who does what, in this order

1. **THE USER gives Claude Code exactly this text**, in a new Claude Code session in `C:\s\MS`:
   > Read and execute `C:\s\MS\records\cc\instructions\cc_instruction_applier_run_standing_2026_11_30.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
2. **Wait for Claude Code's closing message.** Its last sentence says whether the run ended or stopped. Do not open a
   Cowork session that writes into `records/cowork/handoff/` or `records/cowork/rulings/` while it runs (the standing
   file §2 item 12): its act 3 runs tools that list those folders.
3. **Then THE USER opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and
   gives it exactly this text. Nothing needs attaching.
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_thirty_one.md. Claude Code has finished the applier run; verify its commits at the objects. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
4. **This session is read only** once this entry is landed (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**
