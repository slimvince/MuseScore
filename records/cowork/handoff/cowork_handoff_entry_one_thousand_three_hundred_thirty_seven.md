# Cowork handoff entry 1337 — 2026-11-30 — THE SPLIT-STALENESS REPAIR IS CHECKED, WITH FIVE CORRECTIONS; IT GOES TO CLAUDE CODE

**The current entry point.** Entry 1336 is superseded as entry point and stands otherwise. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`; this sitting added one paragraph to its §6
item 2 and a provenance sentence, and removed nothing. The user's words, the files staged and the shell use are in the
log beside this entry. **[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]**
means this sitting's inference.

## 1. State

- **Git** [checked at `.git/HEAD`, `.git/refs/heads/master` and `.git/refs/remotes/origin/master`]: `HEAD` is
  `ref: refs/heads/master`; master and origin/master are both at `c132e659a1e56c5f2a00b182803e8dd269a0c768`.
- **`CLAUDE.md`** 162,011 bytes, 1795952985242; **`CLAUDE_ARCHIVE.md`** 34,353 bytes, 1795952985242 [checked at
  staging; equal to entry 1336 §1].
- **Session-start read values** [checked at staging; equal to entry 1336 §1, so nothing was read in full]:
  `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207;
  `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416.
- **Changed by this sitting:** the repair instruction
  `records/cc/instructions/cc_instruction_split_staleness_repair_2026_11_30.md` (checked, corrected in place, 51,151
  bytes, landed and proved by staging back), the standing file in place, and, new and untracked, this entry and its log.
  Untracked from earlier: entries 1335 and 1336 with their logs, and the instruction. The repair's act 1 lands all of
  them.
- **No Claude Code run is in progress.**
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The repair's "old" texts and edits hold** [checked on staged copies of the working tree at the start commit; the
   staged tools equalling their committed blobs is relayed from the probe's working-tree check]: every "old" text of
   E1 to E5 occurs once; all edits applied as one patch to container copies; the four edited tools parse;
   `gen_defense_share.build()` passes with 23 marked clauses; E2's predicate, run on member (2) as the boot-pack tool
   renders it, holds for exactly the five passages named, and the other three are still cut. `render_read_me` uses
   only the number of passages, so the record E2 writes without its two measured fields breaks nothing there.
2. **The classification tool already stops at the start commit** [checked by importing container copies of
   `gen_guard_state.py` and `gen_guard_classification.py`]: five live guards in the runner's authored list have no
   verdict (`gen_l0_l1_outgoing_population.py`, `gen_l2_withheld_documents.py`, `gen_l3_outgoing_population.py`,
   `gen_per_session_reading.py`, `gen_withheld_family_reading.py`), so its `build` stops at its first check, before
   and after E4. The repair as written would have stopped at act 2. It now expects that tool's own `STOP:` line exactly,
   and the tool's artifact is neither written nor staged. The five verdicts are R4 judgments and are not authored here
   [reading].
3. **Four further corrections in place, former wordings kept** [checked]: act 4 item 2 and §5 no longer contradict act
   4 item 1 when an H4 pair passes; E1.1's comment no longer says that "three of the anchors" described the tables
   before this date; **E1.5 is added**, because the tool says three of its anchors wrap across a line break where
   fourteen of the 23 do at the split's tree (counted over the patched copy), and the split did not reflow the lines
   that stayed (its own check 5 (c)), so the rebuilt artifact would have published a false count; act 3 names each
   tool's artifact, since two of the ten print no `wrote` line.
4. **Act 3's order holds** [checked at each tool's imports and the artifacts it reads]: the read-size tool before the
   per-session reading, which also calls the defense share; true-half-reach before its rows tool, which imports it; the
   specification document set before the L0/L1 population, which reads its artifact; the L0/L1 population before the
   L3 one, which imports it. Of `gen_per_session_reading.py`, its six-span partition and the defense-share denominator
   run without a STOP over the patched copies; the parts that need git were not run [reading for them]. It stops on any
   untracked `cowork_handoff_entry_*` file, which act 1 and §1 check 5 already exclude.
5. **Not changed, recorded in the banner:** `gen_defense_share.py`'s module docstring still names `KNOWN_MISS` as a
   live definition; after E1.4 it stands only in E1.4's comment.
6. **Capacity and degradation, judged out loud:** the check fitted this sitting. No degradation tell appeared. One
   slip was caught at its own output: the first landing of the instruction wrote an earlier copy; it was committed
   again, guarded by the new modification time, and the staged-back copy then matched (the standing file §2 item 15).

## 3. The next step

**The standing file §6 item 2, continued:** the user hands the repair to Claude Code with the long opening line of
2026-10-26; then a Cowork sitting verifies the repair's commits at the objects; then the applier run goes again, its
header changed as entry 1336 §2 item 6 says.

**Carried, for the user, not acted on** (his standing instruction of 2026-09-26): entry 1335 §3's suspicion stands,
with entry 1336 §3's point. This sitting adds one: the classification tool, which exists to keep the guard list and its
R4 verdicts in step, has been stopping since at least five guards were added without a verdict, and nothing ran it in
that time [reading]. Three of the five are tools the repair regenerates (`gen_per_session_reading.py` and the L0/L1
and L3 populations). Whether each is live or a point-in-time record
is his R4 question; the repair does not decide it. The plan in force stands unless he says otherwise.

## 4. Who does what, in this order

1. **THE USER hands the repair to Claude Code**, in a new Claude Code session in `C:\s\MS`, with exactly this text:
   > Read and execute `records/cc/instructions/cc_instruction_split_staleness_repair_2026_11_30.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
2. **While it runs, no Cowork sitting writes anything under `records/cowork/handoff/` or `records/cowork/rulings/`**
   (the standing file §2 item 12).
3. **When Claude Code has finished**, the user opens ONE NEW Cowork session in the Project `C:\s\MS`, with the folder
   `C:\s\MS` connected, and gives it exactly this text. Nothing needs attaching.
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_thirty_seven.md, and verify the split-staleness repair's commits at the objects. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
4. **That session** verifies the four commits (or the commits up to a STOP) at the objects, reads the report, and
   writes its handoff entry. If the repair stopped, it says where and why, and does not write a fix in the same turn.
5. **This session is read only** once this entry is landed (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**
