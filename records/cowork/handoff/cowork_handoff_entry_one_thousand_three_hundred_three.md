# Cowork handoff entry 1303 — 2026-11-29 — THE `CLAUDE.md` SPLIT'S CLASSIFICATION: SECTION 5 PART 1 CLASSIFIED, LANDED AND PROVED; NEXT: SECTION 5 PART 2

**The current entry point.** Entry 1302 is superseded as entry point and stands otherwise. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, not changed by this sitting. The user's words
to this sitting, the files staged and the declared shell use are in the log beside it,
`cowork_handoff_entry_one_thousand_three_hundred_three_log.md`. **[checked]** means read at the object by this sitting;
**[relayed]** means not; **[reading]** means this sitting's inference.

## 1. State

- **Entry 1303 did not exist before this sitting** [checked: staging it was refused as not existing].
- **Session-start read by ruling 2 [checked, at the size and modification time each file staged with]:** `STATUS.md`
  12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207; `tools/audit/nongating_apparatus_rows.json` 178,066 /
  1788814584416. All three equal entry 1302 §1, so none was read.
- **Git:** not read by this sitting. Entry 1294 §1 gives the tip as `d7b7756b66b6faaa063e503c84adab246610daef`
  [relayed]. Nothing was landed in git.
- **`CLAUDE.md` as classified:** 170,510 bytes, modification time 1793606402538 [checked at the staged copy; unchanged
  since entry 1300]. If either value differs when the next sitting stages it, the line numbers in the classification
  file are stale and the next sitting says so before going on.
- **The classification file** `ratification_surfaces/cowork_claude_md_split_classification_2026_11_29.md`: 52,010 bytes,
  modification time 1795949879051, 572 lines [checked: landed with the commit tool, guarded by the modification time
  1795949340179 it was staged with; proved by staging it back and comparing the staged-back copy with the written copy
  by a read-only `diff` in the container, which found no difference]. Before landing, the written copy was compared by
  a read-only `diff` with the staged original: the only differences are the section 5 text in place of its "NOT YET
  CLASSIFIED" heading and the provenance's last line [checked]. This entry and its log are untracked writing-side files
  added by this sitting.
- **No Claude Code run is in progress, and none is owed now.**
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **Section 5 is split into three runs of whole bullets** [checked by a read-only search of the staged copy for the
   bullet starts]: part 1, lines 1536–1653 (the heading through *"EVERY DESIGN DECISION CARRIES ITS DEFENSE AT ITS
   HOME"*); part 2, lines 1655–1805 (*"ISSUE-EXHAUSTION AND SPECIFICATION COMPLETION BEFORE ANY FIX DESIGN"* alone);
   part 3, lines 1806–1983 (*"MAKE IT WORK FIRST …"* through *"THE ORDINARY SESSION-START READ BINDS …"*). The file's §5
   heading records this.
2. **Part 1 is classified passage by passage** under the file's §0 definition [checked: lines 1534–1656 read whole at
   the staged copy]. Two passages move: M5-1, the founding instance of the never-work-from-memory rule (lines
   1553–1559), as reason; M5-2, the three founding instances of a missing derivation (lines 1651–1653), as reason.
   Three passages stay only by the doubt default (D5-1 to D5-3), each with its reason. Every run used as an end was
   searched and occurs once.
3. **Cross-check with `tools/audit/defense_share.json`** [checked]: its clauses with first lines in section 5 are 1553,
   1627, 1634, 1694, 1734, 1761, 1844, 1935, 1973 and 1982; the three in part 1 are taken by M5-1 (less its last
   sentence, D5-1) and by D5-2 and D5-3. M5-2 rests on this classification alone.
4. **The §2.4 shape was not found in part 1.** The §4.4 point recurs once: D5-1 refers back to the moving M5-1. Lines
   1612–1615 are classed STAY as scope although they carry examples; this is recorded in the file's §5.4 for the check
   sitting.
5. **Degradation:** one slip, caught by this sitting's own check before landing. The draft stated that M5-2 is not among
   `defense_share.json`'s clauses before a search had covered its first line (1651); a second read-only search
   confirmed it, so the sentence stands as written. That is one tell. **Part 2 was judged not to fit this sitting**
   because it is the densest bullet in the file, with several former wordings kept in place, and this sitting's context
   was already heavily loaded by its boot reads; so it hands over at this verified stop. **On the model (2026-11-12):**
   the slip was found by the sitting's own check, not by the user; nothing suggests Opus was insufficient [reading].

## 3. The next step

**A NEW Cowork sitting continues the classification** with **section 5 part 2, lines 1655–1805**, the issue-exhaustion
bullet alone. It is about 150 dense lines with several former wordings kept in place (the shape of the file's §2.4 is
likely there [reading]), so the sitting judges capacity out loud first and may hand over at a verified stop inside it,
after a run of whole paragraphs, with the part done marked in the file. It is written into the file's §5 as §5.5 onward
(or as the sitting finds clearer), under the file's §0, and cross-checked against `tools/audit/defense_share.json`,
whose clauses with first lines 1694, 1734 and 1761 fall in it [checked at that artifact]. The sitting stages `CLAUDE.md`
fresh and compares it with §1's values before using any line number. After part 2, part 3 (lines 1806–1983) follows,
then step b of the plan (a check sitting that wrote none of it).

## 4. Who does what, in this order

1. **Nothing goes to Claude Code now.** No dispatch is written or owed.
2. **THE USER opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and gives it
   exactly this:
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_three.md. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, writing only in the container; nothing else in any shell, not even to read that file or to prove a landing: stage it and use the file tools.

   That session:
   - checks by staging that entry 1304 does not exist (if it does, it reports and asks);
   - reads this entry whole, the standing file whole and the classification file whole; and, from the split surface,
     §2 and the 2026-11-29 ruling record only if the classification file's §0 leaves a point open; not this entry's log
     unless a point needs it;
   - makes the session-start read by ruling 2 against §1's values;
   - judges capacity out loud;
   - does §3's next step.
3. **This sitting is READ ONLY from now on** (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**
