# Progress — the one current-state file (replaces the numbered handoff entries; overwritten each time)

Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md` (B, 12:00): stage 1
of the working-method redesign is R1 to R3 of `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md`.
Handoff entry 1591 was the last numbered entry. The rules and the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`
(and, once landed, its rewrite). History is in git and in the files named here.

## State (2026-12-08, written by the third Cowork sitting of the redesign)

- Current commit `19aa3b9897356ded8b822171537350ffd760f228`, `origin/master` the same; no Claude Code run since.
- `STATUS.md` 12,041 bytes and `DECISIONS.md` 120,603, unchanged, so not read.
- **On disk, not in git:** the 27 files the dispatch below lists with their blobs (entries 1590 and 1591 with their
  logs and the files they landed; the standing file at SHA-256 `8d2fb529…`; the redesign surface and its ruling record;
  `docs/rules/*.md`; `CLAUDE_core_draft_2026_12_08.md`; the standing file's rewrite), this file, and the dispatch.
- **The dispatch for stage 1 is written and checked at the objects:**
  `records/cc/instructions/cc_instruction_working_method_stage1_landing_2026_12_08.md`. Established for it:
  - the two frozen records' blobs: `tools/audit/l3_outgoing_population.json` `ff862cb0fe…`,
    `tools/audit/per_session_reading.json` `df2b361b18…`, equal in the tree of `f163efee3e…` (the parent of
    `9e26a33a3c…`) and in `110383e4b0…`, whose guard state lists both tools as historical; every object was loose;
  - no live check reads either record;
  - the 13 `docs/rules` files, each without its 4-line preamble, rebuild `CLAUDE.md` byte for byte after its title;
  - 25 of the 69 live check tools carry `CLAUDE.md` as a string literal; none carries the standing file's name; no
    hook and no Cowork-side tool reads either.
- **Expected:** the run will probably stop at its act 5, because some live checks measure `CLAUDE.md` itself and cannot
  be pointed at `docs/rules` by a path change. Its acts 1 and 2 (landing, the two restored records) stand either way.

## The step in hand and its progress

Redesign stage 1: R1, R2, R3 drafted; the landing dispatch written. Three sittings so far.

## Next

1. **Claude Code runs the dispatch** (who does what, below).
2. **Then a new Cowork sitting, model `claude-opus-5-5`,** verifies the run at the git objects and reads its report.
   - If the swap was committed: overwrite this file; then item 3.
   - If the run stopped with a list of checks that could not be pointed: put to the user, as plain text, what to do
     with those checks (each one's subject and what it measures, from the report), with the alternatives and a
     recommendation; the question in a later turn. Then a short dispatch that does the swap.
3. **After the swap is in git:** measure work per sitting on the next real step against 6 to 9 edits per sitting.
   Then R4 to R10.
4. **Carried:** the Owed list and the measurement-design inputs are in the rewritten standing file's §4. The
   retrospective's P-2 to P-6 stay held until the redesign is done.

## Who does what

Now, in this order:

1. Open ONE NEW Claude Code session in `C:\s\MS`, model `claude-opus-5-5`, and paste exactly:

   ```
   Read and execute `records/cc/instructions/cc_instruction_working_method_stage1_landing_2026_12_08.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

2. Wait for its closing message. Do not start a Cowork session while it runs.
3. Then connect `C:\s\MS` to ONE NEW Cowork session and paste:

   ```
   Read and follow C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section, and paste Claude Code's closing message below. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, reading_pass\tools\replay_edit_list.py, reading_pass\tools\interface_check.py, reading_pass\tools\per_file_list.py, reading_pass\tools\rival_chains.py, tools\audit\stretch_verify\apply_edit_list.py and tools\audit\stretch_verify\test_apply_edit_list.py on container copies, and gitobj.py and blobout.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

   followed by Claude Code's closing message.

This session is read only once this file is landed.
