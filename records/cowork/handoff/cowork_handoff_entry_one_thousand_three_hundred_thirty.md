# Cowork handoff entry 1330 — 2026-11-30 — THE FIRST EDIT LIST AND THE STANDING APPLIER-RUN INSTRUCTION ARE WRITTEN AND LANDED, NOT CHECKED; NEXT, A SITTING THAT WROTE NEITHER CHECKS BOTH

**The current entry point.** Entry 1329 is superseded as entry point and stands otherwise. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`; this sitting added to its §6 item 2 and its
provenance, and removed nothing. The user's words, the files staged and the shell use are in the log beside this entry.
**[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]** means this sitting's
inference.

## 1. State

- **Git** [checked, at the two ref files]: `refs/heads/master` and `refs/remotes/origin/master` both read
  `500e20b16ac6836f1f396835c6ad62cf71ff707d`.
- **`CLAUDE.md`** 162,011 bytes, 1795952985242; **`CLAUDE_ARCHIVE.md`** 34,353 bytes, 1795952985242 [checked at the
  listing].
- **Session-start read values** [checked at the listing and at staging; equal to entry 1329 §1, so nothing was read in
  full]: `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207;
  `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416.
- **Unamended:** the L3 file, `cowork_derived_specification_l3_2026_11_08.md`, 220,485 bytes, 1795385040971, blob
  `b4397e72…`, equal to its blob in the start commit's tree [checked by `gitobj.py` and a read-only hash].
- **Landed by this sitting, all untracked, each proved by staging back and comparing** [checked]: the edit list
  `records/cowork/edit_lists/edit_list_l3_act_first_surface_9_2026_11_30.md` (27,403 bytes); the standing instruction
  `records/cc/instructions/cc_instruction_applier_run_standing_2026_11_30.md` (22,950 bytes); the standing file's
  update; this entry and its log.
- **No Claude Code run is in progress, and none may start** until a sitting that wrote neither file has checked both.
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The edit list** [checked]: two edits to the L3 file, the surface 9 record's two fixes in its order; each current
   text one whole line (1816, 1504) found exactly once at the start-commit blob; every inserted word the surface's
   (§3, §4); five layout choices declared in its §1 (the wrapped lines joined into one, one blank line after the
   key-areas quotation, none after the *In short* line). Parsed by the changed applier's own parsing function, in
   memory, and applied in memory: expected after-blob `9a78f4bd…` (221,531 bytes, 2,134 line feeds).
2. **Its header (§0)** carries the start commit, the three values, the target's start and expected blobs, the expected
   applier output, the landing list and the two commit subjects. **The landing list** was derived at the objects: the
   start commit's trees for `records/cowork/handoff`, `rulings`, `edit_lists`, `records/cc/instructions` and
   `ratification_surfaces` against the folder listings [checked]: entries 1308 to 1330 with their logs, seventeen ruling
   records, seventeen surface files (the external audit report among them), the two new files, and one tracked
   modification, the standing file (start-commit blob `2b71572b…`). Older untracked files outside the names tested in
   `rulings` and `ratification_surfaces` were not enumerated one by one; the instruction's §1 check 5 stops on any such
   file in the three record folders [reading].
3. **The one-off acts (§3)**, with the three open points settled from the record [reading, the user may overrule]: the
   drive prefix closed in code (a colon in a path refused, with negative test N4); the two non-total places stated in a
   new *LIMITS* part of the docstring, not closed, because the failure they need cannot be made on purpose and so could
   not be tested (#19); the docstring's *"NOT YET ESTABLISHED"* fixed as staleness, former wording kept; the reading
   file's §15 line left to the second list's writer. Eleven exact text changes to the applier and the README, made on
   container copies and replayed from the list's own blocks: applier `d86ac8ab…` → `919dc7b3…`, README `678727e2…` →
   `7efbdcf2…` [checked]; `rebuild.py` at `d994c92f…` is removed by `git rm`.
4. **The standing instruction**: one file for every run; a run's edit list is the one untracked file under
   `records/cowork/edit_lists/`; the four protocol orders carried whole, with the five self-check items from entry 1262
   §2 item 2; the applier tried on a copy before the working tree; the guard run compared with the start commit's
   `guard_state.json`.
5. **The README's claim that entry 1295's sitting verified the pilot** is [relayed] through the standing file §3 item 2;
   entry 1295 was not re-read.
6. **Capacity, judged out loud:** writing both files filled this sitting; the check is a different sitting's by rule. No
   degradation tell noticed.

## 3. The next step

**The standing file §6 item 2, continued.** The next Cowork sitting, which wrote neither file:
1. makes the session-start read against §1's values, and reads the standing file's §2, §3, §5 and §6, the cut ruling
   record, this entry, and the two files whole;
2. checks both for coherence, completeness, correctness and words that claim too much, each fact at its object: every
   current text once at the start-commit blob; every word against surface 9 §3 and §4; the expected blobs recomputed; the
   eleven changes against the applier and README blobs; the landing list against the trees (adding its own entry and
   log, and any file it lands); the instruction against the pilot dispatch and the four orders. It corrects in place,
   former wordings kept, and records its check in both banners, naming its own entry;
3. then, and only that sitting, tells the user to hand the run to Claude Code with the long opening line of 2026-10-26,
   naming the standing instruction; it stays open while Claude Code runs, or a later sitting verifies the commits at the
   objects (the reading-list surface §2.4).

**Carried, for the user, not acted on:** as entry 1327 §3.

## 4. Who does what, in this order

1. **Nothing goes to Claude Code now.** The two files are not checked.
2. **THE USER opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and gives
   it exactly this text. Nothing needs attaching.
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_thirty.md. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
3. **Do not open that session while this one is still writing.** This session is read only once this entry is landed
   (the user's rule of 2026-10-14).
4. Any line for Claude Code comes from the session that checks the files. This entry gives none.

**If the user overrules any of this or changes the order, the session follows him.**
