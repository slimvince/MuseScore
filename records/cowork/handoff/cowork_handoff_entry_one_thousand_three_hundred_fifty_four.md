# Cowork handoff entry 1354 — 2026-11-30 — THE SECOND L3-ACT APPLIER RUN IS VERIFIED AT THE OBJECTS

**The current entry point.** Entry 1353 stands as written; this entry takes over from it. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`; this sitting added one paragraph to its §6 item 2
and removed nothing. The user's words, the files staged and the shell use are in the log beside this entry.
**[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]** means this sitting's
inference.

## 1. State

- **Git** [checked at `.git/HEAD`, `.git/refs/heads/master` and `.git/refs/remotes/origin/master`]: `HEAD` is
  `ref: refs/heads/master`; master and origin/master are both at `069b5c196d9419ad6b560b09081a37b06a73ad4b`. The six
  commits of the run, the start commit `7bf1245075…`, all seven root trees and every subtree down to each changed path
  were read by `gitobj.py` (and a read-only tree comparison written in the container on the same loader), each hash
  recomputed. The central repository itself was not read; origin/master is the local reference file.
- **Session-start values** [checked at staging; equal to entry 1353 §1, so none was read in full]: `STATUS.md` 12,041 /
  1795856653795; `DECISIONS.md` 120,603 / 1794081137207; `tools/audit/nongating_apparatus_rows.json` 178,066 /
  1788814584416. `CLAUDE.md` 162,011 / 1795952985242.
- **The working tree** [checked at the folder listing]: the three target files stand at the after-sizes H4 gives
  (245,260, 170,858 and 147,128 bytes), written during the run. Nothing else was compared.
- **Changed by this sitting:** the standing file, §6 item 2 (one paragraph added). New and untracked: this entry and its
  log. Each landing proved by staging back and comparing.
- **No Claude Code run is in progress.**
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The chain** [checked]: six commits, each the parent of the next, starting from H2's `7bf1245075…`: the landing
   `5e535c40…`, the regeneration `8c9e2c96…`, act 4's `3c98010a…`, the application `14cae30b…`, the report `b33d29ce…`,
   the end-state guard run `069b5c19…`. Each subject is the one the instruction or the header orders, exactly, followed
   by the attribution line, as the report's departure 2 declares.
2. **The landing** [checked, tree against parent tree]: exactly nineteen paths, the seventeen added (entries 1347 to
   1353 with their logs, the second edit list, the lighter-route ruling record, its surface) and the two H6
   modifications, whose parent blobs are H6's `424cff14…` and `2f1753ed…`. The landed blobs of the edit list
   (`d5263020…`), the instruction (`9a496867…`), the standing file, entry 1353 and its log equal the files on disk
   hashed as git blobs, so what landed is what entry 1353 checked.
3. **The regeneration** [checked, the two blobs written out by `blobout.py` and compared]: only
   `tools/audit/evidence_pin_membership.json` (ruling records read 290 to 291, the lighter-route ruling record added to
   its list) and `tools/audit/per_session_reading.json` (population 1316 to 1330, the three newest entries now three of
   the landing's, and the character totals each +3,372). Every moved value follows from a path the landing added.
4. **Act 4 and the application** [checked, tree against parent tree]: act 4 changed exactly the applier
   (`1b54c76d…` to `d6f87918…`) and its README (`7efbdcf2…` to `6e29994a…`), §5's start and expected blobs. The
   application changed exactly the three H4 files, from H4's start blobs to H4's three after-blobs (the L3 file
   `c22cedeb…`, `FRAMEWORK.md` `5a7bf96e…`, IC-L1 `76460cca…`), the blobs entry 1353 reproduced by its own replay of the
   same edit list blob. The report's two printed applier outputs were compared by a read-only script with H5: all sixty
   edits match H5's line, current-text and new-text counts, each found once, C1 to C4 true, outcome applied, and the
   copy and working-tree outputs are identical. The diff was not read line by line (ruling "E").
5. **The end-state guard run** [checked, both blobs written out and compared]: `summary` identical to the start
   commit's (run 83, passing 70, failing 13, the same failing tools), `unclassified_candidates` empty in both. The only
   changes are printed lines: the two totals the regeneration moved, and one informational line of the boot-pack tool
   (marked there *"NOT COMPARED; sets no exit code"*) whose rendering of the charter grew from 40,574 to 45,892
   characters because `FRAMEWORK.md` grew. No guard turned red.
6. **One finding, carried, not acted on** [checked at the edit list]: the British spelling *"summarises"* appears twice
   in the new texts, Edit 33 (L3-S37's body) and Edit 37 (L3-S37's premise). Both are the face (h) surface's wording,
   as each edit says; in Edit 37 it is inside a quotation of boundaries Ruling 1, which stays as quoted. The L3 file's
   unchanged text already carries other British spellings (the report names *"analysed"* and *"tonicisation"*)
   [relayed from the report]. [reading] Under #10's worth test it bears on neither inference nor the specification's
   comparability with code; the sitting that next writes against the L3 file settles from the record whether it is
   fixed with the file's other British spellings or recorded as discarded.
7. **Self-check of what this sitting wrote** (coherence, completeness, correctness, words that claim too much): every
   value above was read at its object or produced by the script named; the only claim not checked here is that the
   pushes reached the central repository beyond the local reference file. Principles touched: #12, #14, #15, #19;
   conforming. No comparison of measured quantities, so #24 does not arise.
8. **Degradation and the model:** no tell seen. Nothing seen suggests Opus was insufficient for the work.

## 3. The next step

**The writing sitting** (Ruling 1 (d) of the lighter-route record): it writes the lighter instruction as a new file,
the present one kept as it stands, and the landing-run instruction, settling first from the record the three points the
surface's §7 leaves open. With them, as decided context-saving acts under the standing file §2 item 8:
- **(a) the reading lists fitted to route C**, for Claude Code and for the Cowork verifier, read against the
  reading-list surface `ratification_surfaces/cowork_reading_list_surface_applier_work_2026_11_28.md` §2. Measured by
  this sitting [checked]: of the 44,460 characters of the present instruction, 14,447 are its banner's history of
  corrections and checks; of the edit list's first 253 lines, 14,469 characters are banner history and 11,847 the
  header. The new instruction can start with a short banner, its history staying in the old file. `CLAUDE.md`
  (162,011 bytes) reaches Claude Code whole as a memory file and is outside an instruction's reach. A change to a read
  a ruling fixed (`DEFECT_TYPES.md` whole, 18,368 bytes, ruling "1A") is put to the user only if the writer judges it
  worth its cost;
- **(b) the standing file's finished history moved out under its own §1 item 3** (a done plan step moves to the
  *Done* line, its detail staying in the entry that did it) [checked: §6 item 2 runs to 27,607 of the file's 85,672
  characters, and the closed L3 act's *"Now first"* item follows it]. [reading] §1 item 1's *"former wordings kept"*
  reaches changed rules, not finished plan steps, as §1 item 3's own bracket reads it.

The writer judges capacity out loud and may split. A sitting that wrote none of it checks each file before it is used.

**Carried, for the user, not acted on** (his standing instruction of 2026-09-26): entries 1335 to 1353 §3 stand. The
five verdicts missing from `gen_guard_classification.py` stay owed, not placed (the standing file §6 item 2).

## 4. Who does what, in this order

1. **THE USER opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and gives
   it exactly this text. Nothing needs attaching. Nothing goes to Claude Code now.
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_fifty_four.md, and write the lighter applier-run instruction and the landing-run instruction as its §3 says, with the reading lists fitted and the standing file's finished history moved out. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
2. **This session is read only** once this entry is landed (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**
