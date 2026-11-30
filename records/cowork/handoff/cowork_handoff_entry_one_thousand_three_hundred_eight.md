# Cowork handoff entry 1308 — 2026-11-29 — THE `CLAUDE.md` SPLIT IS DONE AND VERIFIED; NEXT: THE STANDING APPLIER-RUN INSTRUCTION

**The current entry point.** Entry 1307 is superseded as entry point and stands otherwise. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, updated by this sitting in §6 (the *Done* line,
step C) and its provenance only. The user's words, the files staged and the declared shell use are in the log beside it,
`cowork_handoff_entry_one_thousand_three_hundred_eight_log.md`. **[checked]** means read at the object by this sitting;
**[relayed]** means not; **[reading]** means this sitting's inference.

## 1. State

- **Git** [checked]: `refs/heads/master` and `refs/remotes/origin/master` both read
  `500e20b16ac6836f1f396835c6ad62cf71ff707d`.
- **`CLAUDE.md`:** 162,011 bytes on disk, modification time 1795952985242, git blob
  `14d07eb47acd1b9c194d8459f30a7bf7fa10d7bf`, which is the blob the current commit holds. **`CLAUDE_ARCHIVE.md`:** 34,353
  bytes, modification time 1795952985242, blob `db6fb47c2d32b4556cb518c5b92972e351a5c06f`, also the committed blob
  [checked both; no carriage returns in either].
- **Session-start read values** (unchanged by the split, so the next sitting compares them): `STATUS.md` 12,041 /
  1795856653795; `DECISIONS.md` 120,603 / 1794081137207; `tools/audit/nongating_apparatus_rows.json` 178,066 /
  1788814584416 [checked at the folder listing before the run; neither commit touches them, see §2 item 1].
- **Landed by this sitting** (after the run): the standing file's §6 update, this entry and its log. All three are
  untracked; the next Claude Code dispatch's first act lands them (P-4 clause).
- **No Claude Code run is in progress.** None is owed until the next dispatch is written.
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **Both commits, at git's own objects** [checked: each commit and tree read with `gitobj.py`, hash ok each, and each
   tree compared with its parent's, one level down every changed path].
   - `32579802cc022cdf5c4f814f5af8141b764928eb`, parent `d7b7756b66`, subject as the dispatch's Step 2 gives. It adds
     exactly the 33 paths of the dispatch's Step 2 and changes nothing else: 26 under `records/cowork/handoff/`, 2 under
     `records/cowork/rulings/`, 3 under `ratification_surfaces/`, the dispatch under `records/cc/instructions/`, and the
     script under `tools/audit/`. No entry was removed or changed.
   - `500e20b16ac6836f1f396835c6ad62cf71ff707d`, parent `32579802cc`, subject as the dispatch's Step 5 gives. It changes
     exactly `CLAUDE.md` (`e644b47d53` → `14d07eb47a`) and `CLAUDE_ARCHIVE.md` (`bd6433803a` → `db6fb47c2d`), and adds
     `tools/audit/claude_md_split_2026_11_29.json` (blob `5ae52137c8`). Nothing else.
   - The two new blobs equal the hashes of the dispatch's Step 3 item 1, and equal what this sitting built in memory
     from the old files with the script before the run.
2. **The landed files equal the copies checked before the run** [checked by blob hash of staged copies]: the dispatch
   (`f589575cf8`), the script (`e4e8901259`, the copy whose sha256 matched the dispatch's Step 1 item 5), entry 1307 and
   its log, the standing file, the split surface, the check file and the two split ruling records.
3. **The report file** [checked, read from its blob]: base commit, old and new blobs as above; 29 passages; 14,384
   characters moved, 4,547 of pointers, 1,247 added; `CLAUDE.md` 169,182 → 160,592 characters; checks (a), (b) and (c)
   all true.
4. **Claude Code's report, read in full.** Its findings and this sitting's reading of each:
   - **It swapped three kinds of command because the project's shell read guard refused them** (`git status` and
     `git diff`; a `python -c` naming a repository path; `wc`). It used `tools/audit/changed_paths.py`, which it says
     the guard names as the substitute, and hashed the script through `git hash-object -w` and `git cat-file`. The
     results it reports agree with what this sitting found at the objects (§2 items 1 and 2), so the swaps did not
     change the outcome [checked at the outcome; the guard's wording was not read, relayed]. **This is a defect of the
     dispatch and of this sitting's check of it:** neither the writer nor this sitting tested the dispatch's commands
     against the guard. A later dispatch writer should use the guard's substitutes from the start [reading].
   - **Step 0 sizes:** it took them from the committed files, not from disk (the guard blocks `wc`), so two differ from
     the disk sizes the dispatch gave. Its explanation, line endings, fits the `DECISIONS.md` figures (772 bytes over
     773 lines) [reading; not a STOP under the dispatch's own Step 0].
   - **`tools/audit/claude_md_finer_archive.json` was already modified before the run.** It left it alone. Its disk
     modification time is 1789658152126 (2026-09-17), far older than this split [checked at the folder listing]. Why it
     differs from its committed version was not established [reading: it is a separate open question].
   - **Step 4: nothing a session must act on moved.** This agrees with the check before the run.
   - **Self-check, reported and not fixed:**
     (a) **The identifiers M1-1 to M5-10 now stand 29 times in `CLAUDE.md`.** Each pointer also says in plain words
     what the moved text is, and each identifier is the heading under which the text stands in `CLAUDE_ARCHIVE.md`. It
     is still a numbering scheme made for this split, which the convention against self-invented labels names [reading:
     a real tension, put to the user, see §3].
     (b) **`tools/audit/decisions/backbone_decisions.json` cites `CLAUDE.md` by line number** (127 times, it says),
     some already stale before the split; the split shifts lines further [relayed; not counted here]. This widens an
     existing stale-reference problem. It is staleness in a generated register, so it is fixed in a dispatch of its
     own, not asked about (the user's rule of 2026-09-22) [reading].
     (c) The M1-4 class label and the "So" after M4-3: both pointers name the premise the next sentence rests on, as
     designed in entry 1307 §2 item 5 [checked at the new text]. Nothing owed.
     (d) **The cited 2026-09-08 ruling:** Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_09_08_defense_satellite_sitting.md`
     is the source of the rule that a session intending to change a rule reads its defence first [checked at that
     record, its §1]. The citation is right.
   - Its commits carry the `Co-Authored-By` line but no session link line. Nothing owed [reading].
5. **Degradation:** no tell seen in this sitting [reading]. **On the model (2026-11-12):** nothing suggests Opus was
   insufficient [reading].

## 3. The next step

**The plan's next item is §6 item 2 of the standing file: the standing applier-run instruction, with the first applier
run.** Before it, the first family's edit list must exist; `records/cowork/edit_lists/` held only the pilot's when the
standing file was last checked. The next Cowork sitting starts there: it makes the session-start read against §1's
values, reads the standing file's §2, §3 and §6, and settles from the record what the first family is and who writes
its edit list.

**Two things for the user, not acted on here:**
1. **The M-identifiers in `CLAUDE.md`** (§2 item 4 (a)). If the user wants them out, a decision surface is owed; the
   act would be a documentation-only edit of the 29 pointers and the 29 archive headings. If not, nothing is owed.
2. **`tools/audit/claude_md_finer_archive.json`**, modified on disk since 2026-09-17 and never committed (§2 item 4).
   Whether to keep, commit or restore it is not settled by this sitting.

Owed, by dispatch, as staleness: the line-number citations in `backbone_decisions.json` (§2 item 4 (b)), to be placed
in the plan by the next sitting.

## 4. Who does what, in this order

1. **Nothing goes to Claude Code now.** No dispatch is written.
2. **THE USER opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and gives it
   exactly this:
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_eight.md. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
3. That session tells the user what to hand to Claude Code, and when, once it has written and checked a dispatch.
   This entry gives no line for Claude Code.
4. **This sitting is read only once this entry is landed** (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**
