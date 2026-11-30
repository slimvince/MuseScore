# Cowork handoff entry 1353 — 2026-11-30 — THE CORRECTIONS ARE CHECKED; THE SECOND L3-ACT APPLIER RUN IS READY TO HAND TO CLAUDE CODE

**The current entry point.** Entry 1352 stands as written; this entry takes over from it. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`; this sitting added one paragraph to its §6 item 2
and one provenance line, and removed nothing. The user's words, the files staged and the shell use are in the log beside
this entry. **[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]** means this
sitting's inference.

## 1. State

- **Git** [checked at `.git/HEAD`, `.git/refs/heads/master` and `.git/refs/remotes/origin/master`]: `HEAD` is
  `ref: refs/heads/master`; master and origin/master are both at `7bf1245075fb07594b4b8219f2cdbb93bb044902`. The commit,
  its root tree and the trees of `records/`, `records/cowork/`, `records/cc/`, the four record folders and
  `ratification_surfaces/` were read by `gitobj.py`, each hash recomputed. The central repository itself was not read.
- **Session-start values** [checked at staging; equal to entry 1352 §1, so none was read in full]: `STATUS.md` 12,041 /
  1795856653795; `DECISIONS.md` 120,603 / 1794081137207; `tools/audit/nongating_apparatus_rows.json` 178,066 /
  1788814584416. `CLAUDE.md` 162,011 / 1795952985242.
- **The three target files on disk** equal H4's start blobs in the start commit's root tree [checked: staged copies
  hashed as git blobs]: the L3 file `9a78f4bd…`, `FRAMEWORK.md` `c13bf1df…`, IC-L1 `56918ce4…`.
- **Changed by this sitting, in place:** the second edit list and the standing instruction (a check record in each
  banner, nothing else), and the standing file (§6 item 2 and the provenance). New and untracked: this entry and its log.
  Each landing was proved by staging back and comparing.
- **No Claude Code run is in progress.**
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **Capacity, judged out loud before starting:** the work needed the edit list's banner and header, Edit 60, the
   instruction's banner, §1, act 5 and §5, the two ruling records and a replay; it fitted one sitting.
2. **Entry 1351's Edit 60 correction holds** [checked]: the granularity ruling (§1 of its record) and its surface's table
   of the file's parts put the eight faces, the added statements and §0, §1, §2, §4, §5 with the *Notes* on eleven
   surfaces, and the banner on none; so *"Every part of this file"* claimed too much and *"This file's statements and
   sections"* does not. A read-only replay of all sixty edits (the staged applier's `parse_edit_list`, its order and its
   overlap rule, in memory, over staged copies) reproduces H4's three after-blobs, the L3 file's
   `c22cedeb255003a56794228cf54aa2ae33e4b8ea` included, C1 to C4 true, H5's sixty lines and H5a's sixty line pairs.
3. **Entry 1352's corrections hold against Ruling 1 of the lighter-route record** [checked]: the instruction's act 5
   and §5 (the diff read whole and reported, not compared with header lines and not a STOP; the hash checks and act 5
   (c) kept as STOPs); the list's H5a mark (orientation only), H6's two added paths and act 1's subject.
4. **The untracked set** [checked, each folder's listing against its tree by full name]: entries 1347 to 1352 with
   their logs; the second edit list; the lighter-route ruling record; its surface; and the excepted duplicate in
   `records/cc/instructions/`. The standing file and the instruction differ from H6's start blobs. **`<N>` for H6 is
   1353**, named in the edit list's banner with act 1's exact subject.
5. **Self-check of what this sitting wrote** (coherence, completeness, correctness, words that claim too much): the
   two check records claim only what the replay and the tree comparisons gave; the one item not checked (whether a guard
   reads the target files in a way the edits change) is stated as such. Principles touched: #12, #14, #15, #19;
   conforming. No comparison of measured quantities, so #24 does not arise.
6. **Degradation and the model:** no tell seen. Nothing seen suggests Opus was insufficient for the work.

## 3. The next step

**The run.** The user hands the second L3-act applier run to Claude Code with the long opening line of 2026-10-26,
naming the standing instruction. While it runs, nothing is written under `records/cowork/handoff/` or
`records/cowork/rulings/` (the standing file §2 item 12). Then a Cowork sitting verifies the run's commits at the
objects, the diff in the report read against H5a for orientation. After that, the lighter instruction and the
landing-run instruction (Ruling 1 (d) of the lighter-route record) are written, and checked by another sitting, before
the next list's run.

**Carried, for the user, not acted on** (his standing instruction of 2026-09-26): entries 1335 to 1352 §3 stand. The
five verdicts missing from `gen_guard_classification.py` stay owed, not placed (the standing file §6 item 2).

## 4. Who does what, in this order

1. **THE USER hands the run to Claude Code**: open ONE NEW Claude Code session in `C:\s\MS` and give it exactly this
   text, nothing else:
   > Read and execute `records/cc/instructions/cc_instruction_applier_run_standing_2026_11_30.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
2. **While Claude Code runs, nothing is written under `records/cowork/handoff/` or `records/cowork/rulings/`** (the
   standing file §2 item 12). Do not start a Cowork session that writes there until Claude Code has finished. Do not
   add, edit or remove any file in those folders, in `records/cowork/edit_lists/` or in `records/cc/instructions/`
   before the run starts either: an untracked file there that H6 does not name stops the run.
3. **When Claude Code has finished**, THE USER opens ONE NEW Cowork session in the Project `C:\s\MS`, with the folder
   `C:\s\MS` connected, and gives it exactly this text. Nothing needs attaching.
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_fifty_three.md, and verify the commits of the second L3-act applier run at the objects as its §3 says. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
4. **This session is read only** once this entry is landed (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**
