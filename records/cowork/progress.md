# Progress — the one current-state file (replaces the numbered handoff entries; overwritten each time)

Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md` (B, 12:00): stage 1
of the working-method redesign is R1 to R3 of `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md`.
Handoff entry 1591 was the last numbered entry. The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`
(and, once the swap lands, its rewrite). History is in git and in the files named here.

## State (2026-12-08, written by the sixth Cowork sitting of the redesign)

- Current commit `b1403bcadb41b620920faeccfea15a45fe736355`, `origin/master` the same.
- **The probe run** landed P1 `0535465402` and its report `b1403bcadb`
  (`records/cc/reports/cc_report_working_method_stage1_check_probe_2026_12_08.md`). Verified by this sitting at the git
  objects: both SHA-1s recomputed, parents in order, each tree changing only the files the report names, and the three
  landed files equal to their blobs. The report was read in full. Nothing uncommitted was left behind (report §8).
- **What the probe established:** the trial re-home of the 83 register entries gives backbone blob `c0b0c984…`
  (reproduced by this sitting in the container); it alone fixes `gen_cluster_dispositions.py --verify` and
  `reaim_home_anchors.py`, and breaks four passing checks that record homes (`claude_md_rule_triage.py`,
  `gen_rulings_sort.py`, `gen_retired_subject_moves.py`, `gen_decisions_register.py`). With the swap, 19 runs differ.
- **Written and checked by this sitting:** the repair, part 1 —
  `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_2026_12_08.md` and its edit list
  `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_edit_list_2026_12_08.md` (13 edits to 6
  tools, applied by the established applier to container copies, each resulting blob stated). It re-homes the 83
  entries, regenerates the register, points six checks at `docs/rules` and regenerates the artifacts that record homes,
  brings the evidence-pin artifact up to date, and commits the guard state. **It does not swap.**
- **Why the repair is in two parts (this sitting's judgment):** part 1 holds everything that is independent of the
  swap and could be fixed to exact edits from what was read here. The six checks left (below) each need their own
  reading — `gen_derivation_boot_pack.py` alone is about 700 KB — and two of them may have lost their subject. Writing
  their edits here as well would have risked the degradation the standing rule warns about.

## The step in hand and its progress

Redesign stage 1: R1, R2, R3 drafted and landed; the swap not yet done. Repair part 1 written; part 2 and the swap to
follow. Six sittings so far.

## Next

1. **Claude Code runs the repair part-1 dispatch** (who does what, below).
2. **Then a new Cowork sitting, model `claude-opus-5-5`,** verifies the run at the git objects, reads its report
   (`records/cc/reports/cc_report_working_method_stage1_repair_part1_2026_12_08.md`), and writes **repair part 2**: the
   exact edit for each check still to be pointed — `gen_session_start_read_size.py`, `gen_defense_share.py`,
   `gen_derivation_boot_pack.py`, `decisions/gen_phase1p_delegation_bar.py` (with `gen_home_classification.py` and
   `gen_retired_subject_moves.py`, which import it), `decisions/gen_reads5_repack.py` and `prune_at_amendment_lint.py`
   (probe report §7 has, for each, where and how it reaches `CLAUDE.md`); the evidence-pin artifact; then the swap of
   `CLAUDE.md` and the standing file. **A decision goes to the user only for a check whose subject the new layout
   removes.** The likeliest are `gen_session_start_read_size.py` and `gen_defense_share.py`: they measure the six
   session-start spans of `CLAUDE.md`, a membership the core no longer has (the membership block now in
   `docs/rules/build_and_test.md` still names those spans). Establish that at the tools before putting anything to
   the user.
3. **After the swap is in git:** measure work per sitting on the next real step against 6 to 9 edits per sitting.
   Then R4 to R10.
4. **Carried:** the Owed list and the measurement-design inputs are in the rewritten standing file's §4. The
   retrospective's P-2 to P-6 stay held until the redesign is done. Noted for later, not acted on: the moved
   session-start rules (rule (a) in `docs/rules/open_items_register.md`, the six-span membership in
   `docs/rules/build_and_test.md`) still speak of reading spans of `CLAUDE.md`, which the core no longer has; and
   `specification_document_set.json` keeps its key `the_deciding_clauses_located_in_CLAUDE.md` after part 1 points the
   clauses at `docs/rules/decisions_register.md` (renaming a key is a change to the artifact's shape, left out of part 1).

## Who does what

Now, in this order:

1. Open ONE NEW Claude Code session in `C:\s\MS`, model `claude-opus-5-5`, and paste exactly:

   ```
   Read and execute `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_2026_12_08.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

2. Wait for its closing message. Do not start a Cowork session while it runs.
3. Then connect `C:\s\MS` to ONE NEW Cowork session and paste:

   ```
   Read and follow C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section. Claude Code's closing message follows below this paragraph. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, reading_pass\tools\replay_edit_list.py, reading_pass\tools\interface_check.py, reading_pass\tools\per_file_list.py, reading_pass\tools\rival_chains.py, tools\audit\stretch_verify\apply_edit_list.py and tools\audit\stretch_verify\test_apply_edit_list.py on container copies, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

   followed by Claude Code's closing message.

This session is read only once this file is landed.
