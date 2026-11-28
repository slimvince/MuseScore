# Cowork handoff entry 1293 — 2026-11-29 — THE PILOT DISPATCH CHECKED AND CORRECTED; THE `rebuild.py` TRANSITION RATIFIED ("A"); THE DISPATCH IS READY FOR CLAUDE CODE

**The current entry point.** Entry 1292 is superseded as entry point. It stands otherwise. **[checked]** means read at
the object by this sitting; **[relayed]** means not; **[reading]** means this sitting's inference.

## 0. The user's rules in force, and his words to this sitting

**Carried unchanged:** entry 1292 §0, and through it entries 1291 to 1259 §0. The leave to run scripts is as entry 1290
§0 gives it.

**New, in this sitting:** Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_29_rebuild_transition_sitting.md`
(his word *"A"*). That record is its home. In short: `rebuild.py` stands beside the applier until the applier is
established, and is removed in the first applier run after that; this is the advance ratification #23 requires.
Documentation and working procedure only. **No algorithm is changed.** The currently decided L3 method stands as the
ruling record of 2026-11-28 (application approach) §1 gives it.

**His words to this sitting:** the opening instruction (entry 1292 §4 step 2's line, verbatim); "continue" (the
question turn); "A".

## 1. State

- **Boot [checked]:**
  - The device-info call came first, with `C:\s\MS` connected.
  - Entry 1293 was confirmed free by staging.
  - Read whole: entry 1292, the pilot dispatch, the edit list, the two 2026-11-28 ruling records it names (application
    approach, pilot source), the stretch-verify README, `rebuild.py`, `gitobj.py`, `blobout.py`, the reading-list
    surface (all of it, §2 included), and entry 1290.
  - Read in part: the L3 application dispatch at lines 350–361 and 6100–6192; entry 1291, by search only.
- **The session-start read by ruling 2 [checked, at the listings of the top folder and `tools/audit/`]:**
  `DECISIONS.md` 120,603 / 1794081137207, `STATUS.md` 12,041 / 1795856653795,
  `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416. All three equal entry 1292 §1, so none was read.
  `tools/audit/guard_state.json` is 137,917 / 1795859426343, as entry 1292 §2 item 2 gives.
- **Git [checked, at the reference files with the Read tool]:** `.git/HEAD` *"ref: refs/heads/master"*;
  `refs/heads/master` and `refs/remotes/origin/master` both `249fa4da9bb4b2158b8cc3f2d39e04019a28b909`. That commit's
  subject, by `gitobj.py`: *"close: end-state guard run after the L3 application act"*.
- **Untracked files the pilot's §4 act 1 must land:** entry 1292 §1's list, plus this entry and
  `records/cowork/rulings/cowork_rulings_2026_11_29_rebuild_transition_sitting.md` (3,619 bytes). Act 1 now names both.
  **No Cowork sitting may write into `records/cowork/handoff/`, `records/cowork/rulings/` or
  `records/cowork/edit_lists/` while Claude Code runs the pilot.**
- **The dispatch as landed:** 46,418 bytes, modification time 1795909075980 [checked at re-staging].
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The hashes the dispatch states [checked by `gitobj.py`, each SHA-1 recomputed; blobs written out by
   `blobout.py`]:**
   - Commit `9987d3c9…` has tree `4290db8b…` and parent `95286f78…`; its subject begins
     *"application L3, Task 1 stretch 1 of 4 (§L.1 to §L.15):"*.
   - Commit `402ed789…` has tree `d7e65e4f…` and parent `b01263c5…`; its subject begins
     *"application L3, Task 3 stretch 2 (§L.5 to §L.12):"*.
   - Commit `e855ff2a…` has root tree `51c90b3f…`. That tree holds the derivation as `c01793f9…` (127,533 bytes) and
     `ratification_surfaces` as `336a19da…`, and holds no successor file. `336a19da…` holds the reading file as
     `48e24b2f…` (5,135,614 bytes).
   - `b5274c2c…` is loose. It is 941,330 bytes, the same size as the working-tree dispatch; the bytes were not compared.
     Its lines 6125 and 6178 are the first line of Task 1 (a) and the last line of (b)'s banner.
   - Not checked: that `e855ff2a…` is an ancestor of either comparison commit. The dispatch's §1 check 4 has Claude Code
     check it.
2. **The predictions [checked at the start-commit texts and the edit list's blocks]:**
   - The line counts are 1 → 3 and 3 → 5.
   - The line feeds go up by 10 and by 2.
   - The edited rows' headings are at least 15 lines apart (lines 1337, 1354 and 4953 to 7091), so the folder diff
     shows six separate places.
   - The diff can show no removed line, because each new text keeps its current text whole.
   - None of the three texts contains a carriage return.
3. **Four errors corrected in the dispatch, each with its former wording kept (#12):**
   - **§3 C2 would have refused every correct edit [reading, from how `difflib` aligns repeated lines].** Edits 2 to 6
     put a line and a blank line before a blank line and a `---` rule. So a line comparison can mark the blank line
     outside the new text as inserted. C2 is now a reverse check: put each current text back in place of its new text,
     and the result must equal the file before any edit.
   - **§4 act 8 (b) could have left out text [checked].** At `9987d3c9…`, blob `e5c7ef48…`, the L3 application writes
     each sub-item's quotation on a following line that begins `  >`. "Lines that begin `- *`" would skip it. (b) now
     compares every line up to the first blank line. (a2) is widened the same way.
   - **§4 act 5 [checked at `c01793f9…`]:** the derivation ends with a line `*End of file.*` after its §7, and Task 1 (a)
     does not name it. The dispatch now says it goes with §5 to §7. That line is outside every comparison site.
   - **§4 act 9:** a paragraph was added to the README text. Without it, the README would still say that its scripts
     write nothing and that Claude Code does not use them.
   - **One claim narrowed:** §1 check 5's line-endings claim is now marked as relayed from earlier sessions. The blob
     `1df4f207…` is loose and 16,428 bytes, against 16,550 on disk; that fits a difference of line endings only.
4. **Entry 1292 §2 item 5's six choices:**
   - The `rebuild.py` transition went to the user and was ruled "A" (§0).
   - The other five stand:
     - the standing applier-run instruction and the final header form are left out;
     - the applier reads no header;
     - Task 1's creation step is repeated in the scratchpad, its placeholder unfilled;
     - the comparison is a one-off script;
     - act 3 names six tools, and act 11 catches any other.
5. **Also added:** the 2026-11-29 ruling record is in act 1's list, and act 1's subject now reads
   *"the 2026-11-28 and 2026-11-29 ruling records, the 2026-11-28 surfaces"*. The banner records this check, naming this
   entry.

## 3. The plan

Unchanged from entry 1292 §3, with the transition as ruled. **Next: Claude Code runs the pilot.** After it runs, a NEW
Cowork sitting verifies it at the objects (the reading-list surface §2.4), reads Claude Code's report and closing message
in full, and treats them as unverified until checked. Then the standing applier-run instruction, which removes
`rebuild.py` in the first applier run (the 2026-11-29 ruling); then ruling 3's standing file; then the `CLAUDE.md`
split.

## 4. Who does what, in this order

1. **Claude Code, now: the pilot.** The user opens a NEW Claude Code session in `C:\s\MS` and gives it exactly this:
   > Read and execute `records/cc/instructions/cc_instruction_pilot_applier_l3_cadence_mass_2026_11_28.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.

   Wait for its closing message. Its last sentence should begin *"The pilot of the edit-list applier ends here"* or
   say that the pilot stopped. **While it runs, no Cowork sitting writes into `records/cowork/handoff/`,
   `records/cowork/rulings/` or `records/cowork/edit_lists/`.** Do not hand it anything else.
2. **Then THE USER opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and
   gives it exactly this:
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_two_hundred_and_ninety_three.md. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, writing only in the container; nothing else in any shell, not even to read that file or to prove a landing: stage it and use the file tools.

   That session:
   - checks by staging that entry 1294 does not exist (if it does, it reports and asks);
   - reads this entry whole, then:
     - Claude Code's closing message, as the user pastes it;
     - the report `records/cc/reports/cc_report_pilot_applier_l3_cadence_mass_2026_11_28.md`, whole;
     - the pilot dispatch, whole;
   - reads the three git reference files with the file tools;
   - verifies each commit the report names at the objects with `gitobj.py`;
   - stages `apply_edit_list.py` and reads it whole;
   - judges capacity out loud;
   - puts the comparison's DIFFERS findings to the user as the record requires.
3. **This sitting is READ ONLY from now on** (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**

## 5. Departures, declared

- **Container shell, within the opening line:**
  - `gitobj.py` and `blobout.py` were run with `python3 -I` over staged copies; `blobout.py` wrote only into the
    container.
  - Read-only searches over staged copies and the container's blob copies used `grep`, `sed -n`, `cut`, `tail`, `wc`
    and `diff`.
  - Nothing was written to the device by any shell.
- **One barred command was attempted, and the tool blocked it; it did not run:** `cat` of the three git reference
  files. They were then read with the Read tool. **One degradation tell: ignoring an agreed rule.**
- **Rewriting and proof of landing:**
  - The dispatch was rewritten whole with the Write tool, which retypes the file. `diff` against the staged copy
    showed only the intended passages changed, before each of its two landings.
  - Each landing used the modification-time guard. Each landed file was re-staged and read with the file tools: the
    ruling record whole, and the dispatch at its banner.
  - The dispatch's other changed passages were confirmed after its first landing by `grep` of the re-staged copy.
  - This entry is proven as §6 says.
- **Written** with the Write and Edit tools in the outputs folder, and landed with the commit tool, each landing in a
  step of its own. No git, widget, task list, subagent or memory write.
- **Capacity.** One tell. The check, the ruling and this entry are done, so this sitting stops here. **On the model
  (2026-11-12):** nothing suggests Opus was insufficient.

## 6. How this entry was proven

Landed with the commit tool, in a step separate from its writing, then staged back and read whole with the file tools.

*Provenance: Cowork, 2026-11-29 (Stockholm), the sitting booted on entry 1292. The user's words as §0 gives them.*
