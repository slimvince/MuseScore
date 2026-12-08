# Progress — the one current-state file (replaces the numbered handoff entries; overwritten each time)

Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md` (B, 12:00): stage 1
of the working-method redesign is R1 to R3 of `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md`,
then work per sitting is measured on the next real step against 6 to 9 edits per sitting, then R4 to R10. The rules and
the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. History is in git.

## State (2026-12-08, written by the seventeenth Cowork sitting of the redesign)

- Current commit `d947e06242dd8db113e2f4bca3f95c5ff24565a4`, `origin/master` the same (both refs read at the files).
- **Session-start comparison values** were not re-read by this sitting; the last recorded values stand:
  `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- **Part 1 verified at the git objects** (each object's SHA-1 recomputed by `gitobj.py`; trees compared path by path):
  the chain `eaa57030ce` → Z1 `911be84d4f` → Z2 `bf49da3cc6` → Z3 `95f1d5fe8a` → report `d947e06242`. Z1 adds the
  dispatch (`be459fe0…`) and its edit list (`936cf458…`) and changes `progress.md` (to `6be91a51…`), nothing else. Z2
  changes exactly the seven files, each from its "before" to its "after" blob of the dispatch's act 2 table. Z3 changes
  only `tools/audit/guard_state.json`, `678e004f…` → `2e2b55c6…`; the two differ in exactly three stdout lines of the
  boot-pack check (62969 → 62970 for `07_the_charter_the_layers_and_the_decisions.md` in the three packs), and the
  summary at `2e2b55c6…` is `76 63 13 27`. The report commit adds only the report (`762bd025…`). The disk copies read
  (those four records files, and `FRAMEWORK.md` and the L0/L1 and L2 files) equal their committed blobs.
- **The report's CONJECTURE settled:** the charter member renders `FRAMEWORK.md` §5 (lines 344 to 838) and §9 (lines
  1042 to 1282) (`CHARTER_MEMBER_7` in `tools/audit/gen_derivation_boot_pack.py`). Of part 1's edits, edit 4 (−1) and
  edit 6 (+2) lie in §5, edit 5 (0) too; edits 7 and 8 (+5, +5) lie in §10. Hence +1. The dispatch's prediction named
  the wrong quantity (the file's growth, 11 bytes, instead of the render of §5 and §9); the allowance held. Part 2's
  dispatch predicts the render instead.
- **Measurement (redesign step 2), first data point, now final:** the sixteenth sitting wrote and checked 18 one-word
  edits and one dispatch, and the run landed them as written. Not like for like with the coherence-review lists, as
  recorded before.
- **Part 2, written and checked by tool, not yet run:** the dispatch
  `records/cc/instructions/cc_instruction_documentation_fixes_part2_2026_12_08.md` and its edit list
  `records/cc/instructions/cc_instruction_documentation_fixes_part2_edit_list_2026_12_08.md` (blob `be15e332…`), 8
  edits in three files, documentation only, no algorithm. Applied by the applier to container copies of the three
  files (each equal to its blob at the current commit): exit 0, C1 to C4 true, the three after-blobs the dispatch
  states.
  - Edit 1: audit finding 11, `FRAMEWORK.md`'s live cue list now states S-47's presence test. The three older copies of
    the list inside preserved former wordings stay as quoted.
  - Edit 2: audit finding 10, S-41's row only (the record took only that row): its falsifier read off S-41 as widened.
  - Edits 3 to 5: audit finding 16, L2 half: the banner no longer calls the file not ratified.
  - Edits 6 to 8: the two points of the part-1 report's self-check, with a twin found at `FRAMEWORK.md` line 1036. The
    sixteenth sitting's reason for leaving *"the note above"* (that it names a *★ note* label) does not hold: the file
    has no such label; *"the note"* there is the amendment block above it.
- **Second data point** [reading]: this sitting verified part 1 at the objects, then wrote and checked 8 specification
  edits, 5 changes to the standing file and one dispatch. Final once part 2's run is verified at the objects.
- **The standing file rewritten** (a staleness fix, the user's rule of 2026-09-22; written with LF, its committed form;
  the copy on disk carried a carriage return before every line feed, which git does not commit): §3 *scale* →
  *divisor*; §4 plan item 1 marked done, item 2 marked now; Owed item 3 marked done (numbering kept, so no pointer
  moves); Owed item 5 re-pointed to the surface's §4 item 3 and brought up to date.
- **Found, not acted on:** the reading file's §10 entry for Row 3.5 (iii)'s remainder is not a staleness fix. Ruling 2
  of `records/cowork/rulings/cowork_rulings_2026_11_11_l3_application_release_part2_sitting.md` (lines 76 to 77) left
  it open, *"not decided here"*; the 2026-11-30 surface relayed it as a correction without opening that record. It is
  in the standing file's Owed item 5. Also: `FRAMEWORK.md` line 1028 reuses §8.4's *"declared common scale"*, an
  existing term, left with OI-229; the older *"normalised"* at L2 line 1506 likewise.
- Container-side remark: besides the listed tools, this sitting ran read-only `python3 -I` scripts of its own in the
  container (a tree comparison and a path lookup over the staged git objects, a section-size count) and a
  `python3 -I` editing a container copy of the standing file. Nothing on the device was touched except the four files
  this sitting commits, through the commit tool.

## The step in hand and its progress

Redesign step 2: measuring work per sitting on the next real step. Part 1 is landed and verified; part 2 is written
and checked; Claude Code runs it next.

**Judged out loud: is the measurement enough to start R4 to R10?** Yes, once part 2's run is verified. Both data
points meet or exceed 6 to 9 edits per sitting (18 one-word edits; 8 edits with authored wording plus a full
verification). Both are documentation fixes at located sites, not ruled multi-line wordings, so they show what a
sitting can do on located, mechanical work, not on wording work; a third data point of the same kind would add little.
The next sitting therefore verifies part 2 and then opens R4.

## Next

1. **Claude Code runs the part-2 dispatch** (see "Who does what").
2. **Then a new Cowork sitting, model `claude-opus-5-5`:** verifies part 2's commits and report at the git objects
   (the method of this file's State: `gitobj.py` on staged loose objects, trees compared path by path); records the
   second data point as final or corrected; then reads R4 to R10 of
   `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md` and starts R4.
3. **Carried:** the standing file's §4, as rewritten here. Owed item 1 (P-1) was not re-checked by this sitting.

## Who does what

Now, in this order:

1. Start ONE NEW Claude Code session in `C:\s\MS` (the same model you used for part 1) and paste:

   ```
   Read and execute `records/cc/instructions/cc_instruction_documentation_fixes_part2_2026_12_08.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

2. Wait for its closing message. Do not start a Cowork session until it has finished.
3. Then connect `C:\s\MS` to ONE NEW Cowork session, model `claude-opus-5-5`, and paste:

   ```
   Read and follow C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, reading_pass\tools\replay_edit_list.py, reading_pass\tools\interface_check.py, reading_pass\tools\per_file_list.py, reading_pass\tools\rival_chains.py, tools\audit\stretch_verify\apply_edit_list.py and tools\audit\stretch_verify\test_apply_edit_list.py on container copies, and gitobj.py, blobout.py and blobhash.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

This file lands with the dispatch's first commit (Z1). This Cowork session is read only from now on.
