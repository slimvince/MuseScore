# Progress — the one current-state file (replaces the numbered handoff entries; overwritten each time)

Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md` (B, 12:00): stage 1
of the working-method redesign is R1 to R3 of `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md`,
then work per sitting is measured on the next real step against 6 to 9 edits per sitting, then R4 to R10. The rules and
the plan: `records/cowork/handoff/cowork_rules_and_plan_in_force.md`. History is in git.

## State (2026-12-08, written by the sixteenth Cowork sitting of the redesign)

- Current commit `eaa57030ce9e89f8f398d3c6b6f56c5bad8c26da`, `origin/master` the same (both refs read at the files).
- **Session-start comparison values** (unchanged; sizes read at the folder listing and the staged file):
  `STATUS.md` 12,041; `DECISIONS.md` 122,453; `tools/audit/nongating_apparatus_rows.json` 178,409.
- **Written, checked by tool, not yet run:** the dispatch
  `records/cc/instructions/cc_instruction_documentation_fixes_2026_12_08.md` and its edit list
  `records/cc/instructions/cc_instruction_documentation_fixes_edit_list_2026_12_08.md` (blob `936cf458…`). 18 edits,
  documentation only, no algorithm, no line added or removed:
  - Edits 1 to 3: *Note* → *Remark* in the three remarks 2c added to `docs/rules/` (the point carried here last time).
  - Edits 4 to 18: Owed item 3 of the standing file §4, at the sites the coherence-review application run's report
    names (`records/cc/reports/cc_report_coherence_review_application_run_resumed_2026_12_08.md` §7 (2)), with L3-S37's
    *summarises* (entry 1354 §2 item 6; the same word in its premise is inside a quotation and stays). *labelled*,
    *analysed*, *neighbouring*, *summarises* → American; bare *tie* → *equality*; bare *part* → *a portion*, *a
    component*, *belongs to*, or reworded; the score-to-mass rule's bare *scale* (L2-S35's worked example and the
    entries beside L2-S35 and L2-S38) → *divisor*; FRAMEWORK's *"this note is added"* → *remark*. One site beyond the
    report was found in the same added entry beside L2-S38 (*"took no part in fitting"*) and is fixed in Edit 15.
  - Applied by the applier to container copies of the seven files (each equal to its blob at the current commit): exit
    0, C1 to C4 true, the seven after-blobs the dispatch states. A word diff of each file showed only the intended words.
- **Measurement (redesign step 2), first data point:** this sitting wrote and checked by tool 18 edits and one
  dispatch, against the 6 to 9 edits per sitting of the two coherence-review lists. *Not like for like* [reading]: these
  are one-word fixes at sites the record had already located, while the earlier lists carried ratified multi-line
  wordings; about half of this sitting went to finding which records the progress file's pointers meant (see the two
  stale pointers below). The figure is final only once the run is verified at the objects.
- **Stale pointers found, to be fixed without asking (the user's rule of 2026-09-22):** in the standing file §4, Owed
  item 5 points at `cowork_next_work_after_l3_cycle_surface_rewrite_2026_11_30.md` *"§2 items 3 and 4"*; the four
  corrections are at that surface's **§4 item 3** (its §4 item 4 went to the coherence review). The standing file §3
  still says *"with one fitted scale"*; after Z2 it should read *divisor*. The standing file carries a carriage return
  before every line feed on disk, which the applier refuses, so both go into the next rewrite of that file, not an edit
  list. Owed item 3 is removed from §4 in the same rewrite, once Z2 is verified.
- **Noted, not acted on:** `FRAMEWORK.md`'s amendment line after the second-axis note goes on *"The question the note
  above leaves open"*; *note* there names the file's existing *★ note* label, so it was left. Older British spellings and
  older bare uses in the five files stay with OI-229.
- Container-side remark: besides the listed tools, this sitting ran read-only `python3 -I` scripts of its own in the
  container (building the edit list from fixed strings, a word diff, the comparison script and its three negative
  tests). Nothing on the device was touched except this file, the dispatch and the edit list, through the commit tool.

## The step in hand and its progress

Redesign step 2: measuring work per sitting on the next real step, the gathered documentation edit list. Part 1 (the
three remarks and Owed item 3) is written and checked; Claude Code runs it next.

## Next

1. **Claude Code runs the dispatch** (see "Who does what").
2. **Then a new Cowork sitting, model `claude-opus-5-5`:** verifies commits Z1, Z2 and (if made) Z3 and the report at
   the git objects; records the measurement's first data point as final or corrected; then takes Owed item 5 (the
   three wordings of audit findings 10, 11 and the L2 half of 16, at
   `ratification_surfaces/external_audit_report_2026_11_27.md` lines 76 to 88 and 116 to 121, and the reading file's
   missing §10 entry for Row 3.5 (iii)'s remainder) as part 2, a second data point, carrying the two standing-file
   fixes above in its dispatch. Owed item 4 (six wordings against papers) needs the papers read and is a step of its
   own. After part 2, the sitting judges out loud whether the measurement is enough to start R4 to R10.
3. **Carried:** as in the standing file's §4 and the former version of this file (in git at `eaa57030ce`, "Next" item
   2), unchanged.

## Who does what

Now, in this order:

1. Start ONE NEW Claude Code session in `C:\s\MS` (the same model you used for repair part 2c) and paste:

   ```
   Read and execute `records/cc/instructions/cc_instruction_documentation_fixes_2026_12_08.md`. Your first tool call must be one read of that file and nothing else: no other file in that call, and nothing read in parallel with it. Then follow the order it gives.
   ```

2. Wait for its closing message. Do not start a Cowork session until it has finished.
3. Then connect `C:\s\MS` to ONE NEW Cowork session, model `claude-opus-5-5`, and paste:

   ```
   Read and follow C:\s\MS\records\cowork\progress.md: do item 2 of its "Next" section. Make the device-info call first. Allowed in the container on staged copies: read-only searches; reading_pass\tools\paper_digest.py, reading_pass\tools\gen_research_ledger.py, reading_pass\tools\gen_spec_index.py, reading_pass\tools\part_check.py, reading_pass\tools\replay_edit_list.py, reading_pass\tools\interface_check.py, reading_pass\tools\per_file_list.py, reading_pass\tools\rival_chains.py, tools\audit\stretch_verify\apply_edit_list.py and tools\audit\stretch_verify\test_apply_edit_list.py on container copies, and gitobj.py, blobout.py and blobhash.py of tools\audit\stretch_verify, run with python3 -I; pdfinfo, pdftotext and page rendering on staged papers; cp into the container's own folders; a python3 -I editing copies in the container; writing only in the container. Nothing in the device shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
   ```

This file lands with the dispatch's first commit (Z1). This Cowork session is read only from now on.
