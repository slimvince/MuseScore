# Cowork handoff entry 1416 — 2026-12-02 — THE LANDING RUN IS VERIFIED; ITS END-STATE FAILURE IS TRACED TO A SECTION APPENDED TO A FROZEN SUBJECT'S EXTRACT; A REPAIR DISPATCH THAT ALSO RUNS THE LANDING RUN IS WRITTEN; THE LANDING INSTRUCTION IS CORRECTED; THE APPLIER RUN WAITS

**The current entry point.** Entry 1415 stands as written, except its §4 steps 3 to 5, which the user withdrew in this
sitting's opening instruction (*"only the landing run has run; the applier run has NOT run and must not be handed over
yet"*); this entry takes over. The rules and the plan in force are in
`records/cowork/handoff/cowork_rules_and_plan_in_force.md`, changed by this sitting by one progress note in its §6,
marked entry 1416. The user's words, the files staged and the shell use are in the log beside this entry.
**[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]** means this sitting's
inference.

## 1. State

- **Session-start values** [checked at the staging result; equal to entry 1415 §1, so none was read in full]:
  `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207;
  `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416.
- **The connected folder:** `C:\s\MS` was among the connected folders at the device-info call.
- **Git** [checked at the ref files and at the loose objects with `gitobj.py`, each hash recomputed]: `.git/HEAD` names
  `master`; `master` and `origin/master` both read `d27afe341db820506c7dea83b74f3e7157b71cb0`, the landing run's report
  commit. Its chain: `d27afe341d` ← `fb591a1786` (artifacts regenerated) ← `8f7482a55f` (the landing commit) ←
  `a0aa2d0ac9` (the start commit), each subject as the landing instruction gives it. No end-state commit.
- **Written by this sitting**, each landing proved by staging back and comparing byte for byte:
  `records/cc/instructions/cc_instruction_frozen_extra_append_repair_2026_12_02.md` (new); a correction of
  `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`; the standing file's §6 note; this entry and its
  log.
- **No Claude Code run is in progress** at the time of writing. **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **The landing run, verified** [checked at its report and at the objects]. The report
   (`records/cc/reports/cc_report_landing_run_8f7482a55f.md`) carries §4 items 1 to 6; its commits exist with the
   subjects and parents above; the two extracts it landed as modified hash to the blobs in the landing commit's tree
   (`eba0aa007f…` the McLeod–Rohrmeier extract, `dce6e738c8…` the AnalysisGNN extract). **Not seen:** Claude Code's
   closing message, which carries act 4's result; it did not reach this sitting (the user's message ended before it).
   What stands for act 4 [checked]: no end-state commit, and `tools/audit/guard_state.json` on disk equals the tip's blob
   `8818a3d628…` once its line endings are made LF (all 1,876 are CRLF, as `git restore` writes them under autocrlf), so
   the restore was done. That the end state differed at `tools/audit/gen_derivation_boot_pack.py` is the user's word
   [relayed]; the cause below is consistent with it [reading].
2. **The cause** [checked at the tool and the extract]. The McLeod–Rohrmeier extract gained, on 2026-12-02, a last
   section `## ★ The voice-leading axis's slice, row 186 — …` after `## Verification targets touched`. The boot-pack tool
   cuts that section with `"runs_to_end": True` in the extras of subjects `l2` and `l3`, and `_cut_spans` STOPs when a
   further heading at the level follows such a cut. All five subjects the tool builds are FROZEN; a frozen subject is
   still built so that its STOPs run, but its pack is pinned by digest and its source drift is printed and never
   compared (Ruling 2 of the sitting at entry 220 §3). **The AnalysisGNN extract's new last section sets off no STOP and
   reaches no pack:** its cuts declare no `runs_to_end`, its subject `l2` is frozen, and a frozen subject's leak list is
   taken from the frozen file.
3. **The fix, and why there is no choice to put to the user** [reading, his to overrule]. In the tool, for a FROZEN
   subject only: print the drift and take the cut to the end as declared; for every other subject the STOP stays.
   The same class was repaired on 2026-11-30 (E2.1 and E2.2 of the split-staleness repair) under the user's rule of
   2026-09-22 that staleness is fixed without asking. Moving the axis section inside the extract instead would bend a
   research record to a spent pack and would recur at every later axis section appended to one of the tool's 45 cuts
   declared to run to the end (the one-fix-per-family rule). The nine edits were applied to a container copy of blob
   `578805e7ab…`, each old text found once; the dispatch's code blocks, parsed back out and applied to that blob,
   reproduce the copy byte for byte. Running the tool is outside this sitting's opening line, so the effect is proved by
   the dispatch's act 2, not here.
4. **`cowork_axis_slice_derivation_2026_12_01.md` should have been landed** [checked at the ruling record]. Ruling 1 (c)
   of `records/cowork/rulings/cowork_rulings_2026_11_30_lighter_applier_route_sitting.md` adopts route C, which is
   *"as B"*, and B lands *all writing-side files*. The landing instruction, as corrected by entry 1413, named only the
   axis draft at the root, so the run did right to leave it. **The same holds for `docs/research_papers/BIBLIOGRAPHY.md`
   and its README**, written by the axis sittings (the standing file's §6 notes of entries 1364 and 1365) [relayed
   there; that no other hand edited them is not established]. The landing instruction is corrected to take every
   untracked or modified `cowork_*.md` at the root and those two files when modified, each change marked with its former
   wording; the banner waits for a check.
5. **How the guard record comes back in line, and why it is one Claude Code run** [reading]. The applier run STOPs on any
   untracked handoff file, and every Cowork sitting writes one; and under the user's rule given in this sitting (one
   instruction at a time) no two runs are handed together. So the repair dispatch, after its own commit and report, runs
   the corrected landing run in the same Claude Code session (its act 5). That lands this entry, the checking sitting's
   entry, the derivation and the two bibliography files, and the landing run's own act 4 then compares the guard record
   with its start, the record committed at `a0aa2d0ac9`, in which the boot-pack tool passes. If they match it commits the
   end-state record. After that run the checking sitting, which writes nothing more, hands over the applier run.
6. **Capacity and degradation:** within; none of the tells seen. **Shell use** is declared in the log, with one
   departure: `python3 -I` was also used read-only on staged copies (hashing, parsing `guard_state.json`, the
   round-trip proof), which the opening line names only for editing.

## 3. The next step

1. **A NEW Cowork sitting checks** the repair dispatch and the landing instruction's correction, records each check in
   its banner, writes its own entry, and only then hands the repair dispatch to the user for Claude Code (the user's
   rule of 2026-10-26). One instruction, nothing else.
2. **When the user brings that sitting the run's closing message**, it compares only the last sentence with the landing
   instruction's §4 item 7 and, if it matches, hands over the lighter applier run, again alone. It writes nothing.
3. **The next writing sitting after the applier run** verifies the repair run, the landing run and the applier run as
   its first act (the standing file §3 item 8).

**Carried, for the user, not acted on:** as entry 1412.

## 4. Who does what

1. **THE USER opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and gives it
   exactly this text:
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_four_hundred_sixteen.md: check records\cc\instructions\cc_instruction_frozen_extra_append_repair_2026_12_02.md and the 2026-12-02 correction by entry 1416 of records\cc\instructions\cc_instruction_landing_run_2026_11_30.md, record each check in its banner, write your handoff entry, and then give me the one instruction for Claude Code. When I come back with that run's closing message, compare its last sentence only and, if it matches, give me the applier-run instruction; write nothing then. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; python3 -I reading or editing copies in the container; cp into the container's own folders; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.

**What not to do:** do not give the repair dispatch to Claude Code before its banner records the check; do not start
the applier run before the repair run's closing message ends as the landing instruction's §4 item 7 gives it; do not
let any Cowork session write under `records/cowork/handoff/` or `records/cowork/rulings/` while a run is going (the
standing file §2 item 12), nor between the repair run and the applier run.

**This session is read only** once this entry is landed.

**If the user overrules any of this or changes the order, the session follows him.**
