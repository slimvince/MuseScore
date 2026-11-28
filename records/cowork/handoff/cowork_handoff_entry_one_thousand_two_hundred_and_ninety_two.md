# Cowork handoff entry 1292 — 2026-11-28 — THE PILOT DISPATCH WRITTEN AND LANDED, NOT CHECKED; TWO PARTS OF THE PLAN LEFT OUT AND DECLARED; HANDED OVER FOR ITS CHECK

**The current entry point.** Entry 1291 is superseded as entry point. It stands otherwise. **[checked]** means read at
the object by this sitting; **[relayed]** means not; **[reading]** means this sitting's inference.

## 0. The user's rules in force, and his words to this sitting

**Carried unchanged:** entry 1291 §0, and through it entries 1290 to 1259 §0. The leave to run scripts is as entry 1290
§0 gives it. §4 below gives the next sitting the same line.

**New, in this sitting:** no ruling. No algorithm is changed. The currently decided L3 method stands as the ruling
record of 2026-11-28 (application approach) §1 gives it.

**His words to this sitting:** "Standby"; the opening instruction (entry 1291 §4 step 2's line, verbatim).

## 1. State

- **Boot [checked]:**
  - The device-info call came first, with `C:\s\MS` connected.
  - Entry 1292 was confirmed free by staging at boot.
  - Read whole: entries 1291 and 1290; the edit list; the reading-list surface; the session 41 instruction;
    `tools/audit/stretch_verify/README.md` and `rebuild.py`; the application-approach and pilot-source ruling records
    (read because two points this sitting writes rest on them: Ruling 1 (b)'s *"rather than standing beside it"*, and
    the pilot-source ruling's byte-for-byte expectation).
  - Read in part: the L3 application dispatch at Task 1 (lines 6100–6192) and the declared start state (lines
    353–360); `tools/audit/gen_guard_state.py` lines 30–37.
- **The session-start read by ruling 2 [checked, at the listings of the top folder and `tools/audit/`]:**
  `DECISIONS.md` 120,603 / 1794081137207, `STATUS.md` 12,041 / 1795856653795,
  `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416. All three equal entry 1291 §1, so none was read.
- **Git [checked, at the reference files]:** `.git/HEAD` *"ref: refs/heads/master"*; `refs/heads/master` and
  `refs/remotes/origin/master` both `249fa4da9bb4b2158b8cc3f2d39e04019a28b909`.
- **Untracked files the next Claude Code instruction's first act must land.** Claude Code is not running. They are
  entry 1291 §1's list, plus this entry and the pilot dispatch. The dispatch's §4 act 1 names every one of them, and
  also the entry of the sitting that checks it. Each must be committed by that act, before any tool that lists those
  folders runs (entry 1284 §2). **No Cowork sitting may write into `records/cowork/handoff/`, `records/cowork/rulings/`
  or `records/cowork/edit_lists/` while Claude Code runs the pilot** (the fault that stopped session 40).
- **The model:** `claude-opus-5-5`.

## 2. What this sitting did and established

1. **The pilot dispatch is written and landed, NOT CHECKED:**
   `records/cc/instructions/cc_instruction_pilot_applier_l3_cadence_mass_2026_11_28.md`, 41,043 bytes, modification
   time 1795864597169 at this sitting's re-staging [checked]. Its parts:
   - §1, the first checks: the tip; the pin; the objects of the start commit and of the two comparison commits, by
     `git rev-parse` and `git log`; the working tree.
   - §2, the reading list, after the reading-list surface §2.1.
   - §3, the applier's contract: `tools/audit/stretch_verify/apply_edit_list.py`.
   - §4, eleven acts: landing; regenerating the artifacts the landing turns red; writing the applier; preparing the two
     base files in the scratchpad, Task 1's creation step included; three negative tests; applying the edit list; the
     comparison; and three commits (the applier with the README, the report, the end-state guard run).
   - §5, the report; §6, the stop conditions.
2. **The known-failing guard set [checked at `tools/audit/guard_state.json`, 137,917 bytes, 1795859426343, its
   `summary`]:** run 83, passing 70, failing 13. `failing_tools` holds the same thirteen tools as the L3 application
   dispatch's line 358, with `gen_cluster_dispositions.py` run with `--verify`. `unclassified_candidates` is empty. The
   dispatch's act 11 carries the thirteen.
3. **The §L.6 record's file name** [checked, by a search of the L3 application dispatch]:
   `records/cowork/rulings/cowork_rulings_2026_11_03_l3_cadence_type_sitting.md`. The comparison uses it to find §L.6's
   line.
4. **Every path act 1 lands exists** [checked, by staging or at the folder listings]: entries 1286 to 1291, the four
   ruling records, the two surfaces, and the edit list (14,765 bytes).
5. **Choices this sitting made in the dispatch, each declared there, for the checker to judge** [reading]:
   - **`rebuild.py` is kept, as a declared transition (#23).** Ruling 1 (b) says the applier absorbs `rebuild.py`
     *"rather than standing beside it (#6)"*. Removing it before the applier is established would rely on a tool not
     yet established (#19). So the README says that `rebuild.py` is removed in the first applier run after
     establishment. **The checker should judge whether this needs the user's ruling**, because it reads the ruling's
     words *"rather than standing beside it"* as allowing a bounded period side by side.
   - **The standing applier-run instruction and the final edit-list header form are left out**, to be written after
     the pilot is verified, because each must rest on the established applier. This departs from entry 1290 §3 step 1's
     fifth bullet, which is the Cowork side's own plan, not a ruling.
   - **The applier reads no header.** It takes each edit's file from its `**File:**` line, with `as Edit <m>`
     resolved. So the checked edit list needs no change.
   - **Task 1's creation step is repeated in the scratchpad**, with the placeholder `<the set the file carries>` left
     unfilled. Claude Code reads the L3 application dispatch at lines 6125–6178 only. This departs from the
     reading-list surface §2.1 item 9.
   - **The comparison is a one-off scratchpad script** that prints both texts in full, so that every verdict can be
     checked at the objects. It is not committed.
   - **Act 3 names six tools** that the landing may turn red, taken from session 41's experience. That only these six
     can turn red is not established; act 11's full guard run catches any other.
6. **Predictions in the dispatch, not measured** [reading, from the edit list's blocks]:
   - line counts of 1 → 3 for Edit 1 and 3 → 5 for each of Edits 2 to 6;
   - line feeds up by 10 in the reading file and by 2 in the successor;
   - a folder diff of exactly twelve added lines and no removed line. That last one depends on how `git diff` aligns
     the blank lines, and the checker should weigh it.

## 3. The plan

Unchanged from entry 1290 §3, with §2 item 5 above. **Next: a NEW Cowork sitting CHECKS the pilot dispatch** for
coherence, completeness, correctness and words that claim too much. It checks every fact at its object, corrects what
is wrong, and records its check in the dispatch's banner. Then it gives the user the line to hand the dispatch to
Claude Code. After the pilot runs, a Cowork sitting verifies it at the objects (the reading-list surface §2.4). Then
the standing applier-run instruction is written, then ruling 3's standing file, then the `CLAUDE.md` split (Ruling 2 of
the reading-list record).

## 4. Who does what, in this order

1. **Claude Code: nothing now.** The dispatch is not checked. Its §1 check 0 stops it if it is handed over unchecked.
2. **THE USER opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and gives it
   exactly this:
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_two_hundred_and_ninety_two.md. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, writing only in the container; nothing else in any shell, not even to read that file or to prove a landing: stage it and use the file tools.

   That session:
   - checks by staging that entry 1293 does not exist (if it does, it reports and asks);
   - reads this entry whole, then:
     - the pilot dispatch, whole;
     - the edit list, whole;
     - the reading-list surface §2;
     - the application-approach and pilot-source ruling records, whole (both short);
     - `tools/audit/stretch_verify/README.md`, `rebuild.py`, `gitobj.py` and `blobout.py`;
     - the L3 application dispatch at lines 353–360 and 6100–6192;
     - the session 41 instruction only where a form point needs it;
   - makes the session-start read by ruling 2 against §1's values;
   - reads the three git reference files with the file tools (they should still read `249fa4da…`);
   - judges capacity out loud;
   - checks the dispatch as §3 says, including:
     - the hashes it states, at the objects with `gitobj.py`: commits `9987d3c9…` and `402ed789…` with their trees, the
       start commit's blobs, and the L3 application dispatch's blob `b5274c2c…`, if its object is loose;
     - §2 item 5's six choices;
     - §2 item 6's predictions;
   - puts to the user any point the record does not settle, as a decision surface (the `rebuild.py` transition is the
     likeliest);
   - corrects the rest under the rule of 2026-09-22, then records its check in the banner, naming its own entry;
   - writes its handoff entry, and only then gives the user the line to hand the dispatch to Claude Code (the opening
     line of 2026-10-26).
3. **The instruction to hand anything to Claude Code comes only from the session that checks the dispatch.** This
   sitting gives none (the user's rule of 2026-10-26).
4. **This sitting is READ ONLY from now on** (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**

## 5. Departures, declared

- **Container shell, within the opening line:**
  - read-only searches over staged copies with `grep`, `sed -n`, `sort`, `cut` and `head`.
  - **One `python3 -I -c` read of the staged guard artifact was blocked by the tool's classifier and did not run.**
    Entry 1291 counted the same kind of command as within the line. This sitting counts the attempt as **one
    degradation tell** all the same, and read the artifact with `grep` and `sed -n` instead.
  - `gitobj.py` and `blobout.py` were not run.
  - Nothing was written to the device by any shell.
- **Proof of landing:** the dispatch was re-staged and read whole with the file tools after its landing. This entry is
  proven as §6 says. No byte-for-byte comparison was made by any shell.
- **Written** with the Write and Edit tools in the outputs folder, and landed with the commit tool, each landing in a
  step of its own. No git, widget, task list, subagent or memory write.
- **Capacity.** One tell (above). The dispatch was written whole and landed. The check must be done by a different
  sitting, so this sitting hands over here. **On the model (2026-11-12):** nothing suggests Opus was insufficient.

## 6. How this entry was proven

Landed with the commit tool, in a step separate from its writing, then staged back and read whole with the file tools.

*Provenance: Cowork, 2026-11-28 (Stockholm), the sitting booted on entry 1291. The user's words as §0 gives them.*
