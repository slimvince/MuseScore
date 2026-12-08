# Progress — the one current-state file (replaces the numbered handoff entries; overwritten each time)

Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md` (B, 12:00): stage 1
of the working-method redesign is R1 to R3 of `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md`.
Handoff entry 1591 was the last numbered entry. The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`
(and, once the swap lands, its rewrite). History is in git and in the files named here.

## State (2026-12-08, written by the fifth Cowork sitting of the redesign)

- Current commit `44303d1e0f7341a8538f11100f3e207247115f40`, `origin/master` the same.
- **The resumed run** landed R1 `ec5b65e449`, R2 `029785a689` (the evidence-pin artifact brought up to date), the
  guard state `31ee8f7449` and its report `44303d1e0f`
  (`records/cc/reports/cc_report_working_method_stage1_landing_2026_12_08.md`). Verified by this sitting at the git
  objects: each SHA-1 recomputed, each tree changing only the files the report names. **The swap was not committed:**
  twelve checks change their result and could not be pointed at `docs/rules` by a one-line path change (report §6).
- **Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_08_check_sort_sitting.md` (14:28): alternative 1** —
  sort the twelve under the 2026-08-04 rule (live checks stay and are pointed; point-in-time ones move to the
  historical list). **At the object, all twelve already carry the verdict "live"** in
  `tools/audit/gen_guard_classification.py` → `VERDICTS`, so all twelve are to be pointed; reported to the user, who
  said "continue".
- **Established in the container:** 87 register entries have `CLAUDE.md` as home. 83 have their quoted words in exactly
  one `docs/rules` file (the 24 principles in `guiding_principles.md`; the core draft also repeats the principles and
  is excluded); 4 (D-195, D-249, D-546, D-639) are found nowhere, as at the start. The re-homing script in the probe
  dispatch gives backbone blob `c0b0c984…` with only those 83 `home` fields changed.
- **Written and checked:** `records/cc/instructions/cc_instruction_working_method_stage1_check_probe_2026_12_08.md` — a
  read-only probe: lands three Cowork files, measures a baseline, the re-home alone, and the re-home with the swap, and
  records for each affected check exactly where and how it reaches `CLAUDE.md`. It commits nothing else.
- **Known, fixed by the next run:** the evidence-pin artifact is stale again (this sitting wrote a ruling record).
  Every new ruling record does this until R4 changes how rulings are recorded.

## The step in hand and its progress

Redesign stage 1: R1, R2, R3 drafted; landed in git; the swap not yet done (twelve checks to point first). Five
sittings so far.

## Next

1. **Claude Code runs the probe dispatch** (who does what, below).
2. **Then a new Cowork sitting, model `claude-opus-5-5`,** verifies the run at the git objects, reads its report
   (`records/cc/reports/cc_report_working_method_stage1_check_probe_2026_12_08.md`), and writes the repair dispatch:
   the re-home of the 83 entries and the register regenerated; the exact edit for each check still differing; the
   evidence-pin artifact regenerated; then the swap of `CLAUDE.md` and the standing file. No decision is owed unless
   the report shows a check whose subject the new layout removes (then that one goes to the user).
3. **After the swap is in git:** measure work per sitting on the next real step against 6 to 9 edits per sitting.
   Then R4 to R10.
4. **Carried:** the Owed list and the measurement-design inputs are in the rewritten standing file's §4. The
   retrospective's P-2 to P-6 stay held until the redesign is done. Noted for later, not acted on: the moved
   session-start rules (rule (a) in `docs/rules/open_items_register.md`, the six-span membership in
   `docs/rules/build_and_test.md`) still speak of reading spans of `CLAUDE.md`, which the core no longer has.

## Who does what

Now, in this order:

1. Open ONE NEW Claude Code session in `C:\s\MS`, model `claude-opus-5-5`, and paste exactly:

   ```
   Read and execute `records/cc/instructions/cc_instruction_working_method_stage1_check_probe_2026_12_08.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

2. Wait for its closing message. Do not start a Cowork session while it runs.
3. Then connect `C:\s\MS` to ONE NEW Cowork session and paste:

   ```
   Read and follow C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section. Claude Code's closing message follows below this paragraph. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, reading_pass\tools\replay_edit_list.py, reading_pass\tools\interface_check.py, reading_pass\tools\per_file_list.py, reading_pass\tools\rival_chains.py, tools\audit\stretch_verify\apply_edit_list.py and tools\audit\stretch_verify\test_apply_edit_list.py on container copies, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

   followed by Claude Code's closing message.

This session is read only once this file is landed.
