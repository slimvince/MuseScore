# Cowork handoff entry 1333 — 2026-11-30 — THE SPLIT'S STALENESS IS WIDER THAN TWO TOOLS; A READ-ONLY PROBE IS WRITTEN TO MEASURE IT BEFORE THE REPAIR IS WRITTEN

**The current entry point.** Entry 1332 is superseded as entry point and stands otherwise. The rules and the plan in
force are in `records/cowork/handoff/cowork_rules_and_plan_in_force.md`; this sitting added one paragraph to its §6
item 2 and removed nothing. The user's words, the files staged and the shell use are in the log beside this entry.
**[checked]** means read at the object by this sitting; **[relayed]** means not; **[reading]** means this sitting's
inference.

## 1. State

- **Git** [relayed from entry 1332 §1; this sitting checked the commit objects `105b1839…` and `500e20b1…` and their root
  trees with `gitobj.py`, not the reference files]: tip `105b1839e826ca927f3b19b0da82845b0ccd34ef`.
- **`CLAUDE.md`** 162,011 bytes, 1795952985242; **`CLAUDE_ARCHIVE.md`** 34,353 bytes, 1795952985242 [checked at the
  listing]. The working-tree `CLAUDE.md` hashes to `14d07eb4…`, the blob both the split commit's tree and the tip's tree
  carry; the `tools` tree is `1199e0af…` in both [checked].
- **Session-start read values** [checked at the listing; equal to entry 1332 §1, so nothing was read in full]:
  `STATUS.md` 12,041 / 1795856653795; `DECISIONS.md` 120,603 / 1794081137207;
  `tools/audit/nongating_apparatus_rows.json` 178,066 / 1788814584416.
- **Unamended:** the L3 file, 220,485 bytes, 1795385040971 [checked at the listing].
- **New, untracked, written by this sitting:** `records/cc/instructions/cc_instruction_split_staleness_probe_2026_11_30.md`
  (written, NOT checked), this entry and its log; the standing file updated in place.
- **No Claude Code run is in progress.**
- **The model:** `claude-opus-5-5`.

## 2. What this sitting established

1. **`session_start_read_size.json` moves only because of the split** [checked: a read-only re-measurement of the
   tool's `measure` at the working tree, over container copies of the staged files]: every moved field is a `CLAUDE.md`
   field (the six-span total 105,441 → 96,851, five spans' characters and lines, the conditional span shared with
   *This block*, the whole-file figure 169,182 → 160,592), and the total 238,325 → 229,735, equal to the two numbers
   Claude Code's report printed. `STATUS.md`, `DECISIONS.md` and the gating answer did not move.
2. **`gen_defense_share.py` needs three authored parts redone, not one** [checked: the tool's own `clauses_in` and
   `build`, imported from container copies, run over the staged `CLAUDE.md`; nothing written]:
   - **(a) The end-anchor table.** The split leaves 23 marked clauses, all opening `Why`. 22 of the 34 old anchors
     still end their clauses; drop the old rows 1, 6, 11, 12, 14, 15, 17, 23, 25, 29, 31 and 34 (counted from 1 in
     the table's order); the clause at the decision-surface bullet in *Conventions* (*"A decision answered blind is
     voidable … *Why:* the mechanism is stated with the rule …"*) lost its old anchor (row 31) to `CLAUDE_ARCHIVE.md`
     M5-8 and takes the new row `("Conventions", "and the question arrives blind.")`, placed after old row 30. That
     phrase occurs once in the whole file. With that table the anchor checks pass.
   - **(b) The marker table.** The `Evidence:` row and the `Founding instance` row now match nothing (every match is
     the `Why` row), and a row matching nothing is a STOP in the tool.
   - **(c) The known miss.** *"Founding instances of the gap:"* no longer occurs in `CLAUDE.md` (moved with M5-2), and
     the tool STOPs unless it occurs exactly once. Removing it is a change to the code and to the artifact's shape, not
     to a table.
   - The judgment the anchors carry is published in `cowork_defense_clause_ends_2026_09_08.md`, which the tool names
     as the place each anchor is challenged; it will owe a dated note [reading].
3. **The last guard run was before the split** [checked at the commit objects]: `tools/audit/guard_state.json` was
   written by `d7b7756b…` (*close: end-state guard run after the pilot of the edit-list applier*). After it came
   `32579802…` (the split's writing-side records and script), `500e20b1…` (the split), `7184dbed…` (the landing) and
   `105b1839…` (the report). So any artifact moved since then can have its cause in any of those four commits, and act
   3's rule admits only the landing's [reading].
4. **The staleness is probably wider than the six act-3 tools** [checked that the files carry these references;
   [reading] for what follows]: the guard runner's last run passed 61 distinct tools; of the 60 staged
   (`gen_derivation_boot_pack.py` was not), 43 mention `CLAUDE.md` or `CLAUDE_ARCHIVE.md`, many only in comments. Three
   read `CLAUDE.md` at the tree (checked at their code: the two act-3 stops and `gen_session_start_read_size.py`); how
   many others do was not established. Two carry authored `CLAUDE.md` → `CLAUDE_ARCHIVE.md` maps
   (`gen_governing_surface_split.py`, which also carries authored line ranges; `gen_retirement_census_movement.py`).
   Which tools the split turned red, and whether each needs a writing run or authored work, cannot be settled at the
   desk without git.
5. **How it goes to Claude Code (entry 1332 §3 (c)), settled from the record:** first a **read-only probe**, then the
   repair. Ground: the standing rule to investigate before committing to a step (`CLAUDE.md`, *Conventions*, *INVESTIGATE
   BY DEFAULT*); a repair written now would rest on guesses about tools not yet measured and could stop again, as the
   first run did. The probe is written: it lands the writing side's files, runs the guard runner in its checking form,
   runs alone every guard that fails now and did not fail at `d7b7756b…`, proves nothing moved, and reports what each
   prints. The repair after it is a separate one-off run, not a change to the standing instruction, whose act 3 is meant
   to be the same every run [reading].
6. **For the rerun's header (entry 1332 §3 (d))** [reading, for the repair's writer]: H2 names the commit the repair run
   ends at; H6 no longer lands entries 1308 to 1331, already landed by `7184dbed…`, and lands only what is untracked at
   the rerun's start, with act 1's subject changed to match; H4 and H5 stand if the L3 file has not moved. Each change
   keeps its former wording beside it.
7. **Capacity and degradation, judged out loud:** writing the repair here would have meant designing authored work for
   tools not yet measured, so this sitting stops at the probe. **One degradation tell appeared and was corrected before
   landing:** a draft of item 4 and of the probe's §0 said *"some twenty"* tools name `CLAUDE.md`, a count never
   derived; counted, it is 43 of 60 staged. One tell, not two, so no forced handover; the stop is on capacity.

## 3. The next step

**The standing file §6 item 2, continued:** a sitting that did not write the probe checks it; the user hands it to Claude
Code; a sitting verifies the probe's commits at the objects and, from its report together with §2 above, writes the
repair (the authored parts of every tool that stops, the writing runs, and the rule admitting movement whose cause is a
path changed since `d7b7756b…`); a sitting that did not write the repair checks it; then the repair runs; then the
applier run goes again.

**Carried, for the user, not acted on:** as entry 1327 §3. And, under his standing instruction of 2026-09-26: this
sitting suspects the correction apparatus has become costly relative to the work here. One documentation split has
turned at least two audit tools red with authored tables to redo, and probably more, and repairing them now stands
between the L3 ratification act and its application. This is a suspicion with its evidence (§2 items 2 and 4), not a
proposal.

## 4. Who does what, in this order

1. **Nothing goes to Claude Code now.** The probe is NOT checked.
2. **THE USER opens ONE NEW Cowork session** in the Project `C:\s\MS`, with the folder `C:\s\MS` connected, and gives it
   exactly this text. Nothing needs attaching.
   > Read and follow C:\s\MS\records\cowork\handoff\cowork_handoff_entry_one_thousand_three_hundred_thirty_three.md. Make the device-info call first. Read-only searches with the container shell on staged copies are allowed, and so are the established scripts gitobj.py and blobout.py of tools\audit\stretch_verify run with python3 -I on staged copies, cp into the container's own folders, and a read-only python3 -I reading staged copies; writing only in the container; nothing else in any shell, and nothing on the device's disk except through the commit tool: stage files and use the file tools.
3. **That session** checks `records/cc/instructions/cc_instruction_split_staleness_probe_2026_11_30.md` (it wrote no
   part of it), records its check in the banner naming its own handoff entry, lands its own handoff entry and log, and
   only then tells the user to hand the probe to Claude Code with the long opening line of 2026-10-26. Nothing is
   written under `records/cowork/handoff/` or `records/cowork/rulings/` while the probe runs (the standing file §2 item
   12).
4. **This session is read only** once this entry is landed (the user's rule of 2026-10-14).

**If the user overrules any of this or changes the order, the session follows him.**
