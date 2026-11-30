# Cowork handoff entry 1347 — 2026-11-30 — THE FIRST APPLIER RUN'S COMMITS ARE VERIFIED AT THE OBJECTS; THE SECOND EDIT LIST IS NEXT

**The current entry point.** Entry 1346 stands as written; this entry takes over from it as the entry point. The rules
and the plan in force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`; this sitting added one
paragraph to its §6 item 2 and removed nothing. The user's words, the files staged and the shell use are in the log
beside this entry. **[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]** means
this sitting's inference.

## 1. State

- **Git** [checked at `.git/HEAD`, `.git/refs/heads/master` and `.git/refs/remotes/origin/master`]: `HEAD` is
  `ref: refs/heads/master`; master and origin/master are both at `7bf1245075fb07594b4b8219f2cdbb93bb044902`. The central
  repository itself was not read.
- **`CLAUDE.md`** 162,011 bytes, 1795952985242; **`CLAUDE_ARCHIVE.md`** 34,353 bytes, 1795952985242 [checked at the
  folder listing; equal to entry 1346 §1].
- **Session-start read values** [checked at the folder listings; equal to entry 1346 §1, so nothing was read in full]:
  `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207;
  `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416.
- **Changed by this sitting, in place:** the standing file (one paragraph in §6 item 2). New and untracked: this entry
  and its log.
- **No Claude Code run is in progress.**
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The run's six commits form one line from `5c57d177…`, and each holds exactly what the standing instruction and the
   edit list order** [checked: each commit read by `gitobj.py`, its hash recomputed; each tree compared with its
   parent's by a read-only script of this sitting's own over staged loose objects, every object's hash recomputed]. Each
   subject is the one ordered, `<N>` being 1346.
   - `8862583ca602…`, **the landing**: nine paths. Six added, entries 1344, 1345 and 1346 with their logs; three
     modified from H6's start blobs (`cbdf1fa6…`, `2ea96098…`, `80908521…`) to `424cff14…` (the standing file),
     `2f1753ed…` (the instruction) and `1e842efe…` (the edit list). The last two are the pins Claude Code reported.
   - `89fe23583af0…`, **the regeneration**: `tools/audit/per_session_reading.json` alone, `eb93aa22…` → `7213c4a7…`.
     Every moved field traces to the landing [checked by a field-by-field comparison of the two blobs]: the population
     1310 → 1316, which is the six added files; the "three latest" entries are now three of those six, and their
     character sum 11,199 → 10,280; the four totals that contain that sum each move by the same −919. So the movement is
     admitted under act 3's rule.
   - `d048d8c540b8…`, **act 4**: exactly the applier `d86ac8ab…` → `1b54c76d…`, the README `678727e2…` → `7efbdcf2…`,
     and `rebuild.py` (`d994c92f…`) deleted.
   - `d9b609ce6dd5…`, **the application**: the L3 file alone, `b4397e72…` → `9a78f4bd…`. Replaying the edit list's own
     four fenced blocks on the start blob, read-only, finds each current text once, at lines 1816 and 1504, and gives
     the committed blob byte for byte (221,531 bytes, 2,134 line feeds). The difference is four lines added, none
     removed.
   - `f77a0b509bb7…`, **the report**: adds
     `records/cc/reports/cc_report_applier_run_edit_list_l3_act_first_surface_9_2026_11_30_run_2.md` (`c74ef0c2…`) alone.
   - `7bf1245075fb…`, **the end-state guard run**: `tools/audit/guard_state.json` alone, `db6c7f54…` → `db0be9e0…`. The
     summary is unchanged (run 83, passing 70, failing 13, not run 5, historical records 20, the same set of thirteen
     failing tools) and `unclassified_candidates` stays empty; inside `runs`, the one difference is the printed output of
     `gen_per_session_reading.py`. **So no guard turned red when `rebuild.py` was removed**, which answers, for this
     guard set, the point entry 1346 §2 item 3 left open.
2. **The working tree equals the tip for every file the run wrote** [checked: staged copies hashed as git blobs, with
   and without line-ending normalization, both equal]: the L3 file, the applier, the README, the two regenerated or
   rewritten artifacts, the report, and the landed standing file, instruction, edit list and entry 1346.
   `tools/audit/stretch_verify/` now holds seven files, with no `rebuild.py` [checked at the folder listing], as the
   README's new paragraph says.
3. **The report was read whole.** The values this sitting checked hold at their objects: the hashes, the moved fields,
   the applier's printed output against H5, and the commit times (14:31:10 to 14:45:57) after its stated start
   (14:30:25). Its declared departure in act 5 compares the same two contents, because act 4's tree carries the L3 file
   at `b4397e72…` [checked at the tree comparison].
4. **Found, for the writer of the second list; none is a defect of the run:**
   - (a) **Act 5 of the standing instruction orders `git diff -- <file>`, which the repository's guard refuses** (the
     report §6 item 2 and §8, the shape `DEFECT_TYPES.md` catalogues as DT-20) [relayed from the report; the guard's
     refusal itself was not observed here]. The instruction is the same file every run, so it is corrected before the
     next run, to the explicit-hash form the run used. That is staleness of the kind the user's rule of 2026-09-22 has
     fixed without asking, and its check can go with the second list's check [reading].
   - (b) **Two reserved words stand bare in a non-musical sense in the inserted L3 text**: "register" twice in Edit 2
     (the decisions register) and "note" in Edit 1's "Staleness note" [checked at the committed blob]. They are surface
     9's ruled wording (the edit list §1). Whether and how they are qualified is not settled here [reading].
   - (c) **The applier's docstring and the README's new paragraph say the colon refusal and the removal were made "in
     the first applier run".** They were made in the second run on the first list (commit `d048d8c5…`); the first run
     (entry 1332) stopped at act 3 [checked at the committed README and the commits above]. A reader could look in the
     wrong commits. Staleness; not fixed here, because changing a tool file is a Claude Code act [reading].
   - (d) The README's new paragraph names "the two places" where a run that does not end "applied" can leave files
     changed. That is accurate, and it does not mention the third LIMITS item, on temporary files left with no file
     changed [checked at the staged README]. Noted, not a fault [reading].
5. **Self-check of what this sitting wrote** (coherence, completeness, correctness, words that claim too much): each
   claim names the object that established it; "exactly", "alone" and "every" each rest on the tree comparison or
   field comparison named beside them, and reach no further than the six commits and the files named. Principles
   touched: #12, #15, #19; conforming. No comparison of measured quantities, so #24 does not arise.
6. **Capacity and degradation, judged out loud:** the work fitted this sitting. No degradation tell of mine was seen.
   Nothing seen here suggests Opus was insufficient for this work.

## 3. The next step

**The first applier run is verified; the standing file §6 item 2 is done.** Next is **the second edit list**: all the
L3 ratification act's other amendments (faces (a) to (h), surface 10, surface 11 parts 1 and 2), written against the
L3 text at `7bf1245075…` (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_30_l3_act_edit_list_cut_sitting.md`,
"D"). Its writer also settles the reading file's §15 line (the standing file §3 item 5) and items 4 (a) to (c) above,
and judges out loud, before starting, whether the list fits one sitting (the standing file §2 item 5).

**Carried, for the user, not acted on** (his standing instruction of 2026-09-26): entries 1335 to 1346 §3 stand. The
five verdicts missing from `gen_guard_classification.py` stay owed, not placed (the standing file §6 item 2).

## 4. Who does what, in this order

1. **THE USER opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and gives
   it exactly this text. Nothing needs attaching.
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_forty_seven.md, and write the second edit list of the L3 ratification act as its §3 says. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
2. **Nothing goes to Claude Code now.** The next Claude Code run is handed over only by the Cowork sitting that checks
   the second list and the corrected standing instruction.
3. **This session is read only** once this entry is landed (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**
