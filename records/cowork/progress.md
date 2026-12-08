# Progress — the one current-state file (replaces the numbered handoff entries; overwritten each time)

Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md` (B, 12:00): stage 1
of the working-method redesign is R1 to R3 of `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md`.
Handoff entry 1591 was the last numbered entry. The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`
(and, once the swap lands, its rewrite). History is in git and in the files named here.

## State (2026-12-08, written by the fourteenth Cowork sitting of the redesign)

- Current commit `6e03268cd8dcadcf59744ff57741518fbd48bdc6`, `origin/master` the same.
- **Session-start comparison values** (as the 2b report §1 measured them; size plus lines ending in a carriage
  return): `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- **Repair part 2b landed and is verified** at the loose git objects: commits X1 `4d1471281e`, X2 `2beb4c5f67`, X3
  `069572cc0a` and the report `6e03268cd8`, each SHA-1 recomputed, parents in order from `09214b695a`, every tree
  compared down each changed path and changing only the files the report names. Every landed blob equals its
  prediction (the four tools `f4ca68d6…`, `d4d8e6cd…`, `644ba1fe…`, `9d944b45…`; `reads5_repack.json` `a7601444…`;
  guard state `ca113187…`; the dispatch at its pin `39502507…`, the edit list `d68d1a27…`), and the files on disk equal
  them (`reads5_repack.json` after its carriage returns are removed, which is its standing state on disk). `cmp_2b.py`,
  rerun here on the 2a guard state `0aef6ed0…` and the landed `ca113187…`, passes. The report was read in full.
- **The 2b report's two points**, judged no act: `prune_at_amendment_lint.json` describes the tool before X2, and no
  check reads it; `governing_rules_files()` enrolls a later `docs/rules/` file with no other edit, which is the one-home
  design (#6), and part 2c adds no file there.
- **Repair part 2c — written and checked, not yet run:**
  `records/cc/instructions/cc_instruction_working_method_stage1_repair_part2c_2026_12_08.md` with its edit list
  `…_part2c_edit_list_2026_12_08.md` (3 edits). It adds the three one-line notes (rule (a) in
  `docs/rules/open_items_register.md` line 29; the "Always read these two files" line 8 and the six-span line 28 in
  `docs/rules/build_and_test.md`), each appended to an existing line so that no line moves; then swaps `CLAUDE.md`
  (`492f5d86…`) and the standing file (`b50c2d9f…`) in by `git mv -f`, as the probe did. Expected: every guard run
  equal to the baseline except the prune check, whose `CLAUDE.md` line becomes `hits 0 (backlog 0, breach 0), near
  misses 1, pointers 0`; the evidence pin does not move (no ruling record lands, and it reads no file the run changes).
- **Checked by this sitting for 2c, on container copies:** the edit list applies (C1 to C4, blobs `37746e6c…` and
  `7102cf55…`); the notes name no file and match none of the prune check's, its recognizer's or the surface cut's
  patterns, nor any document name the delegation bar grades; the home classification's population has no entry
  homed in `CLAUDE.md` or `docs/rules/`; the boot pack's withheld-passage records use their `"file"` only to look in
  `CLAUDE_ARCHIVE.md`, which the swap does not touch; `cmp_2c.py` passes on a simulated trial and fails on five altered
  copies. The 67 tools the guard runner runs were searched by name for the standing file (none names it).
- **Found, not acted on:** rule (a) of `docs/rules/decisions_register.md` (line 11) also asks for a read at session
  start, and the plan named only three notes. Whether its paragraph lies inside the quoted home text of D-230 (homed in
  that file with no line) was not established, so a note there could break the register's quote check; it is left for
  a later step to judge.
- Container-side note: besides the listed tools, this sitting ran read-only `python3 -I` scripts of its own in the
  container (pattern searches over staged tools, the simulated trials of `cmp_2c.py`). Nothing on the device was
  touched except through the commit tool.

## The step in hand and its progress

Redesign stage 1: R1, R2, R3 drafted and landed; the swap not yet done. Repair part 1, part 2a and part 2b landed;
part 2c written. Fourteen sittings so far.

## Next

1. **Claude Code runs repair part 2c** (see "Who does what"). Then a new Cowork sitting, model `claude-opus-5-5`,
   verifies its commits at the loose git objects, reads its report in full, and checks that `CLAUDE.md` and the
   standing file on disk are the two swapped-in blobs. If 2c stops, its report decides the next act.
2. **After the swap is in git:** measure work per sitting on the next real step against 6 to 9 edits per sitting.
   Then R4 to R10 (R10, the size-cap check, now also stands in for the two retired measurements).
3. **Carried:** the Owed list and the measurement-design inputs are in the rewritten standing file's §4. The
   retrospective's P-2 to P-6 stay held until the redesign is done. Noted for later, not acted on: the rule (a) point
   above; `specification_document_set.json` keeps its key `the_deciding_clauses_located_in_CLAUDE.md`; the variable
   names `CLAUDE_MD` / `CLAUDE` in `local_patches_check.py`, `gen_true_half_reach.py` and
   `gen_specification_document_set.py` now name `docs/rules/` files; the boot pack's withheld passages keep
   `"file": "CLAUDE.md"` (true of where each was ruled; they are matched inside member (2)'s text); the prune check's
   authored description in `gen_guard_state.py` → `AUTHORED` still says "no span of `CLAUDE.md`", which stays true read
   as `CLAUDE.md`'s ruled text; a `.gitattributes` line giving the generated JSON under `tools/audit/` `eol=lf`; and
   `tools/audit/claude_md_finer_archive.json`, the long-standing permitted exception, may be a stale index size — not
   established.

## Who does what

Now, in this order:

1. Start ONE NEW Claude Code session in `C:\s\MS` and paste exactly:

   ```
   Read and execute `records/cc/instructions/cc_instruction_working_method_stage1_repair_part2c_2026_12_08.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

2. Wait for its closing message. Do not start another Cowork or Claude Code session on this work before it ends.
3. Then connect `C:\s\MS` to ONE NEW Cowork session, model `claude-opus-5-5`, and paste:

   ```
   Read and follow C:\s\MS\records\cowork\progress.md: do item 1 of its "Next" section. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, reading_pass\tools\replay_edit_list.py, reading_pass\tools\interface_check.py, reading_pass\tools\per_file_list.py, reading_pass\tools\rival_chains.py, tools\audit\stretch_verify\apply_edit_list.py and tools\audit\stretch_verify\test_apply_edit_list.py on container copies, and gitobj.py, blobout.py and blobhash.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

This file, the 2c dispatch and its edit list are not in git until 2c's first commit lands them.
This Cowork session is read only from now on.
