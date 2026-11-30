# Cowork handoff entry 1345 — 2026-11-30 — THE STANDING APPLIER-RUN INSTRUCTION AND THE FIRST EDIT LIST ARE CORRECTED FOR THE RERUN, NOT CHECKED

**The current entry point.** Entry 1344 stands as written; this entry takes over from it as the entry point. The rules
and the plan in force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`; this sitting added one
paragraph to its §6 item 2 and one line to its closing record of updates, and removed nothing. The user's words, the
files staged and the shell use are in the log beside this entry. **[checked]** means read at the object by this sitting;
**[relayed]** means not; **[reading]** means this sitting's inference.

## 1. State

- **Git** [checked at `.git/HEAD`, `.git/refs/heads/master` and `.git/refs/remotes/origin/master`]: `HEAD` is
  `ref: refs/heads/master`; master and origin/master are both at `5c57d177e33c322876875e36783f7b73c17d2da0`. The central
  repository itself was not read.
- **`CLAUDE.md`** 162,011 bytes, 1795952985242; **`CLAUDE_ARCHIVE.md`** 34,353 bytes, 1795952985242 [checked at the
  folder listing; equal to entry 1344 §1].
- **Session-start read values** [checked: the first two at the folder listing, the third by its staged copy's size and
  modification time; equal to entry 1344 §1, so nothing was read in full]: `STATUS.md` 12,041 / 1795856653795;
  `DECISIONS.md` 120,603 / 1794081137207; `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416.
- **Changed by this sitting, in place:** the standing instruction
  `records/cc/instructions/cc_instruction_applier_run_standing_2026_11_30.md` (now blob `f3b3ea20…`, from `2ea96098…`),
  the edit list `records/cowork/edit_lists/edit_list_l3_act_first_surface_9_2026_11_30.md` (now `ef00b09f…`, from
  `80908521…`), and the standing file. New and untracked: this entry and its log.
- **No Claude Code run is in progress.**
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **What in the two files the current tip had overtaken** [checked at the tip's commit and trees, read by `gitobj.py`
   with every hash recomputed, and at staged copies of the working-tree files]:
   - the edit list's H2 named the first run's start commit `500e20b1…`;
   - its H6 named paths the first run's landing commit `7184dbed8a` had already landed; the edit list and the
     instruction are now tracked, so the instruction's way of finding the edit list (the one untracked file under
     `records/cowork/edit_lists/`, §0 and §1 checks 0 and 5) would have found none and stopped;
   - the first run's report is tracked at the tip (blob `bbcb06a9…`), so the instruction's act 7 would have written
     the rerun's report over it [reading: entry 1332 §3 (d) named only H2 and H6; this third point is this sitting's
     finding];
   - the banner rule of §1 check 0 was met by the check of entry 1331 alone, so a corrected file could have run
     unchecked.
2. **What still holds at the tip** [checked]: the L3 file is `b4397e72…` in the tip's tree and on disk, and the two
   edits replayed in memory give each current text once, at lines 1816 and 1504, and the after-blob `9a78f4bd…` (H4,
   H5); the applier, the README and `rebuild.py` are at the start blobs §3 of the edit list gives, in the tip's tree and
   on disk; `tools/audit/claude_md_finer_archive.json` is `1df4f207…` in the tip's tree; the guard state on disk is the
   tip's `db6c7f54…` (run 83, passing 70, failing 13, `unclassified_candidates` empty), none of act 3's six tools is
   failing and `gen_status_batch_bound.py --check` passed; untracked in the four record folders are only entry 1344
   and its log and the excepted duplicate; no file in `ratification_surfaces/` is newer than the first run's landing.
3. **The corrections, each marked at its place with its former wording kept (#12)** [checked at the written files]:
   - the edit list: a correction record in its banner; H2 now `5c57d177…`; a new H6 for the rerun (entries 1344 to
     `<N>` with their logs, untracked; the standing file, the instruction and the edit list, tracked modifications, each
     with its blob at the tip; a new act-1 subject), the first run's H6 kept below it marked FORMER and NOT IN FORCE; a
     note under H7 naming the rerun's report `…_run_2.md` and its subject;
   - the instruction: a correction record in its banner; §0 and §1 checks 0 and 5 find an edit list that is untracked
     or tracked and modified, with `git diff --name-only` beside `git ls-files` and the existing fallback to the
     sanctioned enumeration; §1 check 0 requires a check recorded after a banner's latest correction, by a sitting other
     than its writer; act 7 and §4 item 11 write a rerun's report as `…_run_<n>.md`; act 8's orientation note names the
     tip's guard state.
   **Not established** [reading]: whether the repository's shell guard admits `git diff --name-only` on a folder; §1
   check 0 falls back to the sanctioned enumeration if it does not.
4. **Self-check of what this sitting wrote** (coherence, completeness, correctness, words that claim too much): each
   "unchanged" claim in the two correction records names the object that established it; the claim on
   `ratification_surfaces/` is narrowed to what was checked (modification times and entry 1331's check, not a
   listing-against-tree comparison). Principles touched: #6, #12, #14, #19; conforming. No comparison of measured
   quantities, so #24 does not arise.
5. **Capacity and degradation, judged out loud:** the work fitted this sitting. No degradation tell of mine was seen.
   Nothing seen here suggests Opus was insufficient for this work.

## 3. The next step

The standing file §6 item 2: a Cowork sitting that did not write this correction checks both files against the tip
`5c57d177…`, records its check in both banners below the correction records, names `<N>` (its own handoff entry) in the
edit list's banner, and then tells the user to hand the run to Claude Code with the long opening line of 2026-10-26,
naming the standing instruction. Then a sitting verifies the run's commits at the objects before the second list is
written.

**Carried, for the user, not acted on** (his standing instruction of 2026-09-26): entries 1335 to 1344 §3 stand. The
five verdicts missing from `gen_guard_classification.py` stay owed, not placed (the standing file §6 item 2).

## 4. Who does what, in this order

1. **THE USER opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and gives
   it exactly this text. Nothing needs attaching.
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_forty_five.md, and check the corrected standing applier-run instruction and first edit list as its §3 describes. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
2. **Nothing goes to Claude Code from this entry.** The instruction to hand the applier run to Claude Code comes only
   from the sitting that checks it (the user's rule of 2026-10-26).
3. **This session is read only** once this entry is landed (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**
