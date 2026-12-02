# Cowork handoff entry 1429 — 2026-12-02 — THE LANDING RUN AND THE APPLIER RUN VERIFIED AT THE OBJECTS; THE APPLICATION LEFT SIX DERIVED FILES OUT OF DATE, AND REGENERATING THEM COMES BEFORE ANY CLAUDE CODE RUN

**The current entry point.** Entry 1428 stands as written; this entry takes over from it. The rules and the plan in force
are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. The user's words and the files staged are in the log
beside this entry. **[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]** means
this sitting's inference.

## 1. State

- **Session-start values** [checked at the folder listings]: `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md`
  120,603 / 1794081137207; `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416 (all equal to entry
  1428 §1).
- **The connected folder:** `C:\s\MS` only. `C:\s\ms-antigravity` was not connected to this sitting.
- **Git** [checked at the three reference files]: analysis repository `master` = `origin/master` at
  `5c5ec2588c4cbdfe20abad9a283b44189b1bed24`. Research repository not read; `main` at
  `8ce517e56fa6b87f7151c21d50586b6301d78eec` [relayed, entry 1423].
- **Written by this sitting, not yet in git**, each landed with the commit tool and proved by staging back and comparing
  [checked]; sizes and SHA-1 in the log: `records/cowork/handoff/cowork_rules_and_plan_in_force.md` (one Done line, one
  Owed item removed as done, one Owed item added, the Next line, the provenance line); this entry and its log.
- **Still not in git from earlier sittings:** nothing from entries 1418 to 1428; all of it is in the landing commit below.
- **No Claude Code run is in progress.** **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The seven commits from `ac7d32ee4f` to `5c5ec2588c`, walked tree by tree** [checked, every object by `gitobj.py`
   with its hash recomputed]. Each commit's parent is the one before; each changes exactly these paths:
   - `18d87997ce`, the landing run's landing commit: 35 paths, 2 modified and 33 added, exactly the landing set its
     report lists. Among them, as entry 1428 §3 item 2 asked: the research-repository instruction and both of its
     reports. The landing instruction's blob is the run's pin, `49fb3026ae…`.
   - `34d8eafda6`: `tools/audit/evidence_pin_membership.json` and `tools/audit/per_session_reading.json` alone, the two
     regenerated files the report names.
   - `1da059a913`: the landing run's report alone.
   - `f16ecec683`: `tools/audit/guard_state.json` alone. Its summary at this commit and at its parent are equal: 83 run,
     70 passing, 13 failing, the same 13 failing tools, no unclassified guard [checked, both blobs written out with
     `blobout.py`]. This commit is not in the landing run's report, and that run's closing message was not pasted; it
     was verified at the objects alone.
   - `163c5d3982`, the applier run's landing commit: the lighter applier instruction (blob = its pin `384d2eafa2…`) and
     the edit list (blob = its pin `048b657d71…`), nothing else.
   - `30754a4635`, the application: `FRAMEWORK.md` → `ac073d5293…`, `cowork_derived_specification_l2_2026_10_10.md` →
     `4649056173…`, `CLAUDE.md` → `60d00376c0…`, each from the start blob and to the expected blob that the edit list's H4
     gives [checked at H4's lines].
   - `5c5ec2588c`: the applier run's report alone.
2. **Every one of the 45 paths those commits touch equals the file on disk** [checked, blob hash of each staged file].
   `tools/audit/guard_state.json` equals the `f16ecec683` blob once Windows line endings are turned into Unix ones,
   which is what `git restore` writes on this machine; so the applier run's discarded guard result is not on disk.
3. **Both reports were read whole, with their declared departures**; none of those departures changes what landed,
   which items 1 and 2 verify at the objects. The applier run's handling of the end-state guard result follows its
   instruction (not committed, `git restore`, reported, not a STOP), and its changed closing sentence is right: the
   instruction prescribes only a sentence saying the end-state run was committed, and it was not [checked at the
   instruction's §3 act 7, §4 item 10 and §5].
4. **The application left six derived files out of date** [relayed: Claude Code's closing message only; the guard result
   was discarded as act 7 orders, so it is not at any object]. They are `gen_per_session_reading.py` (exit 2: the
   session-start read now 229,962 characters, the artifact says 229,735), `gen_session_start_read_size.py`,
   `gen_defense_share.py`, `gen_l3_outgoing_population.py`, `gen_specification_document_set.py` and
   `gen_l0_l1_outgoing_population.py` (exit 1). One piece agrees at the object: the two lines the application added to
   `CLAUDE.md` are 228 bytes and, with one `§`, 227 characters, the gap reported; `CLAUDE.md` grew by exactly 228 bytes
   (162,011 to 162,239, H4) [checked at H4 and at the added lines on disk; reading, that the gap is wholly this].
5. **Why the six must be regenerated before any Claude Code run** [reading, from the applier instruction's §5 at the
   object and the landing run's report §2]: both route-C runs check these artifacts in their act 2, and stop on an exit
   2, or on a movement that their own landing commit did not cause. The next landing run would meet both. The edit
   list's banner had named this as not checked. Under the standing file §3 item 8 (3), a repair is a dispatch of its own.
6. **The ledger cannot start in this sitting**: it is built from the research's own indexes (the placement procedure §2
   step 2), and `C:\s\ms-antigravity` was not connected.
7. **Degradation, judged out loud:** no tell from the user's list seen. The sitting stops because its step is done and
   the next two steps need a fresh sitting with the research folder connected.

## 3. The next step

1. **A regeneration dispatch for the six derived files, first**, written by a Cowork sitting, checked by a sitting that
   did not write it, and handed by the checker to the user for Claude Code. **It must land the untracked writing-side
   files first**, as the landing run does: `gen_per_session_reading.py` stops, exit 2, on any file under
   `records/cowork/handoff/` that no commit added (the standing file §3 item 8 (1)), and this entry and its log are
   such files. Then it runs each of the six tools' `--check`, the writing form where one fails, admits only movement
   caused by the application commit `30754a4635` or by its own landing commit, commits and pushes the regenerated
   files, and ends with the end-state guard run, expected back at 70 passing and 13 failing [reading]. Whether this is
   a new instruction or the landing instruction with its act 2 widened for this one run is for the writer to settle
   from the record. The writer establishes each tool's writing form and what its movement may be from the tool itself,
   not from this entry. **Reading:** the applier run's report §2 and this entry §2 items 4 and 5; the landing
   instruction whole; each of the six tools at its argument handling. Model: `claude-opus-5-5`.
2. **Then the placement procedure's step 2, the ledger** (entry 1421 §3 item 2), with `C:\s\ms-antigravity`
   connected. It is a new kind of work, so the standing file §2 items 9 and 16 apply before it begins: the procedure,
   the reading list, the model and the ambition for it are stated, and the standing reads are put to the user
   [reading: whether a surface is owed, or the record already settles them, is for that sitting to settle from the
   record first]. Carried: entry 1421 §3 items 3 to 5.

**Carried, for the user, not acted on:** as entry 1424.

## 4. Who does what

1. **THE USER opens ONE NEW Cowork session** on `C:\s\MS`, with `C:\s\ms-antigravity` also connected, and pastes this
   as its first message, exactly:

   ```
   Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_four_hundred_twenty_nine.md: do the first step of its §3 that is not yet done and continue as it says. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

2. **Nothing is given to Claude Code until a Cowork session has written and checked the regeneration dispatch**; that
   session gives the instruction for it.

**This session is read only** once this entry is landed.

**If the user overrules any of this or changes the order, the session follows him.**
