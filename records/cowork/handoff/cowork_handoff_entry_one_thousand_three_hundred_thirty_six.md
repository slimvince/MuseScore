# Cowork handoff entry 1336 — 2026-11-30 — THE SPLIT-STALENESS REPAIR IS WRITTEN, NOT CHECKED; THE BOOT-PACK QUESTION IS SETTLED FROM THE RECORD

**The current entry point.** Entry 1335 is superseded as entry point and stands otherwise. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`; this sitting added one paragraph to its §6
item 2 and a provenance sentence, and removed nothing. The user's words, the files staged and the shell use are in the
log beside this entry. **[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]**
means this sitting's inference.

## 1. State

- **Git** [relayed from entry 1335 §1; this sitting did not re-read the reference files]: master and origin/master at
  `c132e659a1e56c5f2a00b182803e8dd269a0c768`.
- **`CLAUDE.md`** 162,011 bytes, 1795952985242; **`CLAUDE_ARCHIVE.md`** 34,353 bytes, 1795952985242 [checked at
  staging; equal to entry 1335 §1].
- **Session-start read values** [checked at staging; equal to entry 1335 §1, so nothing was read in full]:
  `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207;
  `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416.
- **New, untracked, written by this sitting:** `records/cc/instructions/cc_instruction_split_staleness_repair_2026_11_30.md`
  (written, NOT checked), this entry and its log; the standing file updated in place. Entry 1335 and its log are still
  untracked too; the repair's act 1 lands them.
- **No Claude Code run is in progress.**
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **Entry 1335 §2 item 4 (b), the boot-pack tool, is settled from the record** [checked at the code and the staged
   files; [reading] for the settlement]:
   - **No member renders `CLAUDE_ARCHIVE.md`**: the tool does not name it anywhere.
   - **All five subjects the tool builds are frozen** (`FROZEN` and `WITHHELD` carry the same five keys, read by
     importing a container copy). For a frozen subject the manifest keeps each withheld passage's record
     (`THE_WITHHELD_FAMILY` → `passages`, and the count `withheld_passages`), so removing a passage from the authored
     list WOULD change that subject's record, and would make the manifest say the pack withheld fewer passages than its
     frozen directory did. That alternative is excluded (#10: a record that misdescribes what it records).
   - **Moving the tool to the historical class is excluded by D-646**: a frozen pack is enforced by this tool's hash
     STOP at `--check` (the module docstring, *"WHAT THE FREEZE DOES"*).
   - **The repair follows the ruled rule for frozen subjects**: the drift of a frozen subject's sources is printed and
     never compared (Rulings 1 and 2 of the sitting recorded at handoff entry 220 §3, in the module docstring). It is
     applied to a withheld passage only where its opening is found nowhere in its scope and exactly once in
     `CLAUDE_ARCHIVE.md`; every other case keeps the existing STOP. A passage's authored fields stay; its two measured
     fields are not carried. The comment above the subject loop, which names *"a withheld passage that no longer
     matches"* among the stops kept running for frozen subjects, is amended with its former wording kept; that comment
     was this project's own writing, not a user ruling [reading].
   - **Measured over the staged `CLAUDE.md` and `CLAUDE_ARCHIVE.md`**, the predicate is true for exactly the five
     passages entry 1335 named and false for the other three, which still cut as before [checked: a read-only run of
     the predicate over a container copy of the tool]. One finding beside it: the first passage's closing sentence
     (*"… which is the general case, not the exception."*) stayed in `CLAUDE.md`; the split moved only its start. This
     does not matter for a frozen subject, whose pack is not re-rendered.
2. **`gen_defense_share.py`'s three re-authored tables pass its own `build`** [checked: entry 1333 §2 item 2's edits,
   applied as one patch to a container copy, then `build()` imported and run over the staged `CLAUDE.md`; 23 marked
   clauses; nothing written outside the container]. The historical class is not an option for this tool on its own:
   `gen_per_session_reading.py` imports it and calls its `build()` [checked at that tool's imports and its `build`].
3. **Every one of the ten stale tools writes with no argument** [checked at each tool's argument handling], and so do
   the guard runner and its classification tool.
4. **The repair is written**: `records/cc/instructions/cc_instruction_split_staleness_repair_2026_11_30.md`. Four commits:
   the landing (entries 1335 to `<N>`, the instruction, the standing file); the authored edits E1 to E5 (the three
   tools, the runner's NOT RUN entry for the split's script, its classification verdict `NEITHER`, and a dated remark
   at the end of `cowork_defense_clause_ends_2026_09_08.md`); the ten writing runs with their checks, then the runner's
   checking and writing forms and the classification's writing form; and the report. Every "old" text in it occurs
   once in its staged file [checked by a read-only count]. It also checks first that no tool imports the boot-pack
   tool, since E2 adds printed lines to its `build`.
5. **How a writing run's change is reported** (entry 1335 §2 item 6's open point) [reading]: each artifact's blob before
   and after and its line counts; no cause is diagnosed. A writing run is the tool re-deriving the tree as it stands,
   which the user's rule of 2026-09-22 admits as a staleness fix; it is not a ruling on any value.
6. **For the applier rerun's header** [reading]: entry 1333 §2 item 6 stands, with H1 at the repair's report commit and
   H6 landing what is untracked at the rerun's start. `gen_per_session_reading.py` and `gen_session_start_read_size.py`
   will move again when the rerun lands handoff entries; the standing instruction's act 3 admits movement caused by its
   own landing (entry 1333 §2 item 3).
7. **Capacity and degradation, judged out loud:** the repair was written in one sitting; checking it is for another
   sitting by rule. No degradation tell appeared. One slip was caught before writing: the first draft of the dispatch
   used the bare words *note* and *figure* in their non-musical sense; they were replaced.

## 3. The next step

**The standing file §6 item 2, continued:** a sitting that wrote no part of the repair checks it, records its check in
the banner naming its own handoff entry (and its number as `<N>` for H3), lands its own handoff entry and log, and only
then tells the user to hand the repair to Claude Code with the long opening line of 2026-10-26. Then a sitting verifies
the repair's commits at the objects; then the applier run goes again, its header changed as §2 item 6 says.

**Carried, for the user, not acted on** (his standing instruction of 2026-09-26): entry 1335 §3's suspicion stands. This
sitting adds one point to it: of the four guards named there, two cannot simply go to the historical class —
`gen_derivation_boot_pack.py` enforces the D-646 freeze, and `gen_defense_share.py` feeds `gen_per_session_reading.py`.
The plan in force (repair the tools) stands unless he says otherwise.

## 4. Who does what, in this order

1. **Nothing goes to Claude Code now.** The repair is NOT checked.
2. **THE USER opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and gives it
   exactly this text. Nothing needs attaching.
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_thirty_six.md. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
3. **That session** checks `records/cc/instructions/cc_instruction_split_staleness_repair_2026_11_30.md` (it wrote no
   part of it): the "old" texts at the staged files, E2 against the boot-pack tool, the order of act 3, and the
   expected results. It records its check in the banner, lands its own handoff entry and log, and only then tells the
   user to hand the repair to Claude Code. Nothing is written under `records/cowork/handoff/` or
   `records/cowork/rulings/` while the repair runs (the standing file §2 item 12).
4. **This session is read only** once this entry is landed (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**
