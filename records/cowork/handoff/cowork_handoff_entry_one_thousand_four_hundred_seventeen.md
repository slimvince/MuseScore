# Cowork handoff entry 1417 — 2026-12-02 — THE REPAIR DISPATCH AND THE LANDING INSTRUCTION'S CORRECTION ARE CHECKED, NO CORRECTION; THE REPAIR DISPATCH ALONE GOES TO CLAUDE CODE

**The current entry point.** Entry 1416 stands as written; this entry takes over from it. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, changed by this sitting by one progress note in
its §6, marked entry 1417. The user's words, the files staged and the shell use are in the log beside this entry.
**[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]** means this sitting's
inference.

## 1. State

- **Session-start values** [checked at the staging result; equal to entry 1416 §1, so none was read in full]:
  `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207;
  `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416.
- **The connected folder:** `C:\s\MS` was among the connected folders at the device-info call.
- **Git** [checked at the ref files and at the loose objects with `gitobj.py`, each hash recomputed]: `.git/HEAD` names
  `master`; `master` and `origin/master` both read `d27afe341db820506c7dea83b74f3e7157b71cb0` (subject
  `report: the landing run of 8f7482a55f`), as entry 1416 found. In its tree: `tools/audit/gen_derivation_boot_pack.py`
  `578805e7ab…`, `tools/audit/derivation_boot_pack.json` `24bcb81e51…`, `tools/audit/guard_state.json` `8818a3d628…`,
  the McLeod–Rohrmeier extract `eba0aa007f…`; the working-tree tool, manifest and extract hash to the same blobs.
- **Written by this sitting**, each landing proved by staging back and comparing byte for byte: one check line in the
  banner of `records/cc/instructions/cc_instruction_frozen_extra_append_repair_2026_12_02.md`; one in the banner of
  `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`; the standing file's §6 note; this entry and its
  log.
- **No Claude Code run is in progress** at the time of writing. **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The repair dispatch holds; no correction** [checked at the objects]. The nine edits, parsed out of the dispatch's
   code blocks and applied in order to a copy of blob `578805e7ab…`, each found their old text exactly once, and the
   result compiles. Traced in the edited copy:
   - `_cut_spans` raises as before when no frozen subject is passed; for a frozen subject it prints one line and sets
     the end of the cut to the end of the text, so both directions of `filter_part`'s verification still hold.
   - `build_subject` passes the subject only when it is in `FROZEN`, and all five subjects are in `FROZEN`. The
     McLeod–Rohrmeier extract is one part in `l2`'s extras and one in `l3`'s, each with a `Verification targets
     touched` cut declaring `runs_to_end`; the build loop calls `build_subject` once per subject. So act 2's expectation
     of exactly two such printed lines, `l2` and `l3`, follows. The other printed `FROZEN SOURCES:` lines (the withheld
     passages, the file-length summary) do not contain `runs_to_end`.
   - Neither axis heading contains any cut's heading text, so no "not exactly one heading" STOP replaces the old one.
     The AnalysisGNN extract's part declares no `runs_to_end`.
   - Extras records join `the_members_as_rendered`, so `frozen_from_disk` drops their removed text, heading and
     closing heading; the one manifest line that moves is the `the_STOPS` sentence, which occurs once in the manifest.
     `--check` therefore gives exit 1 before the writing form and 0 after; `write_all` writes nothing into a frozen
     subject's directory.
   - The tool calls `use_utf8_output()`, so the printed `★` survives a redirected stdout.
   - Of the seven other tools staged, the two that import the module (`gen_l2_outgoing_population.py`,
     `gen_l2_withheld_documents.py`) use its tables (`L2_KEYWORDS`, `VERDICTS`), not the changed functions; the
     remaining tools were not searched.
   **Not established:** the tool was not run here (outside the opening line); act 2 is the proof. Relayed from the
   dispatch, not read: Ruling 17(a) of 2026-08-31 and D-646.
2. **The landing instruction's correction holds; no correction** [checked at Ruling 1 (c) of
   `records/cowork/rulings/cowork_rulings_2026_11_30_lighter_applier_route_sitting.md` and its list of alternatives,
   lines 23 to 46]. (c) names handoff entries, their logs and the standing file for the landing run; C is *"as B"* and B
   lands *"all writing-side files"* [reading, as entries 1413 to 1416 took it]. The correction agrees with §0's *"does
   NOT do"* paragraph, §1 check 4, act 2 and §5. At the tip, `cowork_derived_specification_l3_2026_11_08.md` (a root
   `cowork_*.md` file the next applier run edits) and `FRAMEWORK.md` hash to their committed blobs, which are also the
   start blobs in that edit list's H4, so the new clause does not take them; `cowork_axis_slice_derivation_2026_12_01.md`
   is not in the tip's tree.
3. **The order of the runs fits** [checked at the two instructions and the lighter applier instruction]: the repair
   commits its dispatch in act 3, so the landing run's §1 check 4 finds no stray file under `records/cc/instructions/`;
   the landing run takes the corrected landing instruction, this entry, its log and the standing file; the lighter
   applier run then finds no untracked handoff file and reads its own start commit.
4. **Capacity and degradation:** within; none of the tells seen.
5. **Shell use, declared:** container only — read-only searches, `gitobj.py` on staged loose objects, and `python3 -I`
   on staged copies, both to read (hashing as git blobs, parsing `guard_state.json`, parsing the dispatch's code blocks,
   compiling the edited copy) and to edit copies; all within the opening line. Device: listing tool calls and staging
   only. No device-shell call.

## 3. The next step

1. **The user runs the repair dispatch** in Claude Code (§4). Its act 5 runs the landing run in the same session.
2. **When the user brings this session the run's closing message**, this session compares only its last sentence with
   the landing instruction's §4 item 7 and, if it matches, gives the lighter applier-run instruction, alone. It writes
   nothing then.
3. **The next writing sitting after the applier run** verifies the repair run, the landing run and the applier run as
   its first act (the standing file §3 item 8).

**Carried, for the user, not acted on:** as entry 1412.

## 4. Who does what

1. **THE USER opens ONE NEW Claude Code session** in `C:\s\MS` and gives it exactly this text:
   > Read and execute `records/cc/instructions/cc_instruction_frozen_extra_append_repair_2026_12_02.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
2. **Wait** for its closing message, and bring it to THIS Cowork session (not a new one).

**What not to do:** do not start the applier run until this session has compared the closing message's last sentence;
do not let any Cowork session write under `records/cowork/handoff/` or `records/cowork/rulings/` while the run is going
(the standing file §2 item 12), nor between it and the applier run. The model for the Claude Code run is yours to choose.

**This session is read only** once this entry is landed.

**If the user overrules any of this or changes the order, the session follows him.**
