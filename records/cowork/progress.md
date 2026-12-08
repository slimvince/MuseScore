# Progress — the one current-state file (replaces the numbered handoff entries; overwritten each time)

Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md` (B, 12:00): stage 1
of the working-method redesign is R1 to R3 of `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md`.
Handoff entry 1591 was the last numbered entry. The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`
(and, once the swap lands, its rewrite). History is in git and in the files named here.

## State (2026-12-08, written by the twelfth Cowork sitting of the redesign)

- Current commit `e3914ee356de854d390450ec41f5e066a4be2838`, `origin/master` the same. Repair part 1 landed (fifth run;
  V1 to V5 and its report). The user's ruling of 18:47 (alternative 1) is recorded in
  `records/cowork/rulings/cowork_rulings_2026_12_08_session_start_tools_sitting.md`, not yet in git.
- **Repair part 2 is split in three** (this sitting's judgment: each part needs its own trial run of every guard, and
  part 1 took five runs):
  - **2a — written and checked, not yet run:**
    `records/cc/instructions/cc_instruction_working_method_stage1_repair_part2a_2026_12_08.md` with its edit list
    `…_part2a_edit_list_2026_12_08.md`. It lands this file, the ruling record, the dispatch and the edit list (W1);
    brings the evidence pin up to date, which the ruling record makes stale (W2); retires
    `gen_session_start_read_size.py` and `gen_defense_share.py` (verdict to point-in-time in
    `gen_guard_classification.py` → `VERDICTS`, entry in `gen_guard_state.py` → `HISTORICAL`; established at the tools
    that this is how a tool is retired), and points the boot pack's member (2) at three `docs/rules/` spans (W3); then
    records the guard state and the regenerated classification (W4).
  - **2b — to write:** `decisions/gen_phase1p_delegation_bar.py` (with `gen_home_classification.py` and
    `gen_retired_subject_moves.py`, which import it), `decisions/gen_reads5_repack.py`, `prune_at_amendment_lint.py`.
  - **2c — to write:** the three one-line notes at the moved session-start clauses (rule (a) in
    `docs/rules/open_items_register.md`; the "Always read these two files" list and the six-span block in
    `docs/rules/build_and_test.md`), then the swap of `CLAUDE.md` and the standing file, and the evidence pin if the
    swap moves it. The notes go with the swap because before it they would be false.
- **Checked by this sitting for 2a, on container copies:** the edit list applies (5 edits, C1 to C4) and the three
  tools compile; member (2) from the three `docs/rules/` spans equals member (2) from the two `CLAUDE.md` spans,
  character for character; the predicted blobs (evidence pin `b6d7bb2b…`, boot-pack manifest `cd7cef28…`, guard
  classification `83b849c0…`); `cmp_qb.py` passes on a simulated trial and fails on four altered copies. Readers of
  every changed file were searched in every tool under `tools/`: none is a guard that the change moves.
- **Found for 2c (not acted on):** a new line in `docs/rules/open_items_register.md` before its line 47 shifts the
  start lines of D-438, D-676, D-662 and D-677, which `gen_cluster_dispositions.py --verify` and
  `reaim_home_anchors.py --check` check, and re-aiming them would regenerate the register and the artifacts that record
  homes. So the rule (a) note there is best added to the end of an existing line (the M2-2 pointer line is one
  candidate), or after line 158. `docs/rules/build_and_test.md` holds no register home. The note must not use the
  wording `prune_at_amendment_lint.py` flags (former wording, superseded, preserved) if 2b points that lint at
  `docs/rules/`.
- Container-side note: besides the listed tools, this sitting ran read-only `python3 -I` scripts of its own in the
  container (blob hashes, a re-implementation of the boot pack's span cut to compare member (2), AST reads of the
  verdict and invocation tables, and the prediction and comparison scripts given in the dispatch). Nothing on the device
  was touched except through the commit tool.

## The step in hand and its progress

Redesign stage 1: R1, R2, R3 drafted and landed; the swap not yet done. Repair part 1 landed; part 2a written. Twelve
sittings so far.

## Next

1. **Claude Code runs repair part 2a** (see "Who does what"). Then a new Cowork sitting, model `claude-opus-5-5`,
   verifies its commits at the loose git objects and reads its report in full.
2. **The same or a new Cowork sitting writes repair part 2b**, in the form of the 2a dispatch: for each of the three
   tools, read at the tool where and how it reaches `CLAUDE.md` (the probe report
   `records/cc/reports/cc_report_working_method_stage1_check_probe_2026_12_08.md` §7 has the starting points), list
   the guarded checks that read each artifact it regenerates, read the code for everything printed before each expected
   line, and predict every regenerated artifact's blob. Then part 2c. If 2a stops, its report decides the next act.
3. **After the swap is in git:** measure work per sitting on the next real step against 6 to 9 edits per sitting.
   Then R4 to R10 (R10, the size-cap check, now also stands in for the two retired measurements).
4. **Carried:** the Owed list and the measurement-design inputs are in the rewritten standing file's §4. The
   retrospective's P-2 to P-6 stay held until the redesign is done. Noted for later, not acted on:
   `specification_document_set.json` keeps its key `the_deciding_clauses_located_in_CLAUDE.md`; the variable names
   `CLAUDE_MD` / `CLAUDE` in `local_patches_check.py`, `gen_true_half_reach.py` and `gen_specification_document_set.py`
   now name `docs/rules/` files; the boot pack's withheld passages keep `"file": "CLAUDE.md"` (true of where each was
   ruled; they are matched inside member (2)'s text, which is unchanged); a `.gitattributes` line giving the generated
   JSON under `tools/audit/` `eol=lf` (not every JSON there is LF today); and `tools/audit/claude_md_finer_archive.json`,
   the long-standing permitted exception, may be a stale index size — not established.

## Who does what

Now, in this order:

1. Start ONE NEW Claude Code session in `C:\s\MS` and paste exactly:

   ```
   Read and execute `records/cc/instructions/cc_instruction_working_method_stage1_repair_part2a_2026_12_08.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

2. Wait for its closing message. Do not start another Cowork or Claude Code session on this work before it ends.
3. Then connect `C:\s\MS` to ONE NEW Cowork session, model `claude-opus-5-5`, and paste:

   ```
   Read and follow C:\s\MS\records\cowork\progress.md: do items 1 and 2 of its "Next" section. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, reading_pass\tools\replay_edit_list.py, reading_pass\tools\interface_check.py, reading_pass\tools\per_file_list.py, reading_pass\tools\rival_chains.py, tools\audit\stretch_verify\apply_edit_list.py and tools\audit\stretch_verify\test_apply_edit_list.py on container copies, and gitobj.py, blobout.py and blobhash.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

This file, the ruling record, the 2a dispatch and its edit list are not in git until 2a's first commit lands them.
This Cowork session is read only from now on.
