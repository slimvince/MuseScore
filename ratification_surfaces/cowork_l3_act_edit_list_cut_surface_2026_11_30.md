# Decision surface — how the L3 ratification act's amendments are cut into edit lists, 2026-11-30

> **STATUS: CHECKED; RULED "D".** Cowork, 2026-11-30 (Stockholm), the sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_twenty_eight.md`, doing its §3 step 2.
> **The user ruled "D" (10:06) on the summary in the turn that reported this surface written, before the check and
> before the whole surface was delivered; the session followed him (entry 1328 §4, last line).** The check was then made
> (coherence, completeness, correctness, words that claim too much): two corrections, marked ★ in place; neither
> touches the alternatives, their weighing or the recommendation. The ruling is recorded in
> `records/cowork/rulings/cowork_rulings_2026_11_30_l3_act_edit_list_cut_sitting.md`.
> *Former first line, kept: "**STATUS: WRITTEN, NOT YET CHECKED.** … The check for coherence, completeness, correctness
> and words that claim too much follows in a turn of its own, marked in place."*
> **[checked]** means read at the object by this sitting; **[relayed]** means taken from a record this sitting did not
> re-read at its home; **[reading]** means this sitting's inference.

## 0. What kind of question this is

**Working procedure only. It changes no algorithm and no documentation content.** Every amendment in question has
already been ruled in the ruling records of the L3 ratification act (twelve, by entry 1328's count [relayed]), mostly
with exact wordings; where a ruling adopted no exact wording, the edit-list writer flags it and authors no words (the
standing file §3 item 7). *(★ Corrected at the check, 2026-11-30. Former wording, kept: "Every amendment in question
has already been ruled, word for word, in the twelve ruling records of the L3 ratification act." "Word for word"
claimed more than the record holds, and the count was unlabelled.)* This question decides only
how those already-ruled amendments are packaged for Claude Code to write into the files: in how many edit lists, and so
in how many Claude Code runs and verifying sittings.

**The method as currently decided** (the standing file `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §4,
quoted) [checked]: *"The L3 method is `FRAMEWORK.md` §5's L3 block, with cadence cues at L1 and cadence type at L3, as
amended by the 55 L3 family ruling records of 2026-11-02 to 2026-11-08; those amendments are written into
`cowork_derived_specification_l3_2026_11_08.md`, not yet ratified."* Beside that, the act's own rulings of 2026-11-29
have decided further changes (for example face (d) Ruling 3 on how sections tile, face (f) Ruling 2 on span durations
cut at a phrase unit's edge, surface 10 Ruling 1 on modal counts for rival readings). Those decisions stand whatever is
chosen here; this question only decides when and in what bundles their words reach the files.

## 1. The terms, explained from scratch

- **The L3 ratification act.** The series of eleven surfaces, put and closed on 2026-11-29 (surface 9 with no question
  put), by which the user ratified the
  derived L3 specification (`cowork_derived_specification_l3_2026_11_08.md`) as a whole. Its sources of amendments are
  faces (a) to (h), surface 9 (two staleness fixes), surface 10, and surface 11 parts 1 and 2 [relayed: the standing file
  §6 item 2, corrected by entry 1328]. *(★ Corrected at the check, 2026-11-30. Former wording, kept: "The series of
  eleven surfaces, ruled on 2026-11-29, by which …"; surface 9 carried no question, so "ruled" claimed too much.)*
- **An amendment.** One change to a file that a ruling ordered: a new or changed sentence in the L3 file, in
  `FRAMEWORK.md`, or in the interface contract IC-L1.
- **An edit list.** A file under `records/cowork/edit_lists/` that gives, per edit: the file, the exact current text
  (found exactly once), the new text, and the ruling it comes from (Ruling 1 (a) of
  `records/cowork/rulings/cowork_rulings_2026_11_28_application_approach_sitting.md`) [checked].
- **The applier.** `tools/audit/stretch_verify/apply_edit_list.py`, the script Claude Code runs to make the edits. It was
  established by the pilot of 2026-11-28, within one declared bound (entry 1295) [relayed].
- **An applier run.** One short Claude Code run with a fixed opening line: first checks, land the ruling records, run the
  applier and the guards, commit and push (Ruling 1 (c)) [checked].
- **The standing applier-run instruction.** The one instruction every applier run follows, not yet written; it is
  written together with the first edit list (the standing file §6 item 2) [checked].

## 2. The facts the choice rests on

1. **What the ruling allows** [checked, Ruling 1 (c)]: *"The rulings are applied family by family, or a few at a time,
   each by a short Claude Code run"*, and *"Each run's commit is verified at the objects before the next family's edit
   list is written against the amended text."* So every extra edit list adds one Claude Code run and one verifying
   sitting, **in series**: the next list cannot be written until the previous run is verified. The act has no families,
   so the ruling's words do not settle the cut for it [relayed: entry 1328 §2 item 5].
2. **What the applier can carry in one list** [checked at its docstring and code]:
   - one list may change several files; it checks afterwards that exactly the named files changed (check C4);
   - edits are applied in number order, each to the text as the earlier edits left it, so several edits may fall in one
     file and in one statement;
   - it refuses an edit whose current text overlaps the new text an earlier edit placed (*"one edit rewriting another's
     text is outside what this script can check"*). So the three face (g) rulings that all amend L3-S34 can be three
     edits in one list only where their sites do not overlap; where they do, they are written as one combined edit;
   - a refusal is total: no file is written, only the report. So a single wrong current text stops the whole list, and
     the cost is a corrected list and a re-run, not a half-applied file.
3. **Its known limits** [checked at the code; first relayed by entry 1295]: it does not refuse a Windows drive prefix in a
   path; and "refusal is total" fails in two places, an error while moving changed files into place after the first has
   moved (line 269), and a failure writing the report after files have changed (lines 304–311). The first applier run
   must close these or state them, with a negative test for the drive prefix (the standing file §6 item 2) [checked].
4. **What the first applier run carries besides the edits** [checked, the standing file §6 item 2 and §3 item 3]: the
   standing instruction itself (new, never run); the removal of `tools/audit/stretch_verify/rebuild.py` with the README's
   update in the same commit; the drive-prefix negative test.
5. **The size of the work** [reading, entry 1328 §2 item 5, from the ruling records' headings, **not counted edit by
   edit**]: about 38 amendments, about 30 in the L3 file, 7 in `FRAMEWORK.md`, 1 in IC-L1. The pilot, by comparison, was
   6 edits in 2 files, written by one sitting and checked by another (the pilot list's banner) [checked]. Nothing below
   flips anywhere between 30 and 50 amendments.
6. **Two documents still call the applier "not yet established"** [checked]: the README's applier section and the
   applier's own docstring. The first run updates the README (fact 4); the docstring is not named there [reading: a
   staleness point for the instruction's writer, not part of this choice].

## 3. The alternatives

### A — one edit list for the whole act, in the first applier run

All the act's amendments in one list, applied by the first applier run, which also carries everything in fact 4.

- **Towards the ultimate objective (maximum-precision inference, #4):** neutral on content; the same ruled words reach
  the files. The amended L3 file appears in one commit, so the verifying sitting compares one before-and-after pair
  against the whole act.
- **Towards the guiding principles:** one revertible commit for the act (#14). But if the first run changes the applier's
  code to close the limits in fact 3, the bulk of the act would be applied by a tool changed in that same run and not
  yet verified after the change, which #19 forbids resting on.
- **Meta level:** working procedure (the governance apparatus). Cheapest in runs: one Claude Code run, one verifying
  sitting. The writing and checking of a list several times the pilot's size may need more than one Cowork sitting each,
  but a list can be written and checked across sittings and still be applied once.

### B — a few at a time, one list per ruling record that carries amendments

Roughly ten to twelve lists, each applied, committed and verified before the next is written.

- **Towards the ultimate objective:** neutral on content. Each list is small, like the pilot, so each check is close.
- **Towards the guiding principles:** finest reversion (#14), each tool change verified before the next list rests on
  it (#19). But it repeats the same machinery ten or more times.
- **Meta level:** governance apparatus, and the costliest by far: ten or more Claude Code runs and as many verifying
  sittings, strictly in series (fact 1), for amendments the user has already ruled. This runs against the user's bar on
  work at too high a meta level.

### C — one list per target file

Two lists: the L3 file; then `FRAMEWORK.md` and IC-L1 together.

- **Towards the ultimate objective:** neutral on content.
- **Towards the guiding principles:** no gain over A that the applier's own check C4 does not already give; the cut
  follows the files, not any ruled unit. It still carries A's #19 problem in its first run.
- **Meta level:** apparatus; one run more than A for no stated gain.

### D — a small first list, then one list for the rest

The first applier run carries the standing instruction, the `rebuild.py` removal, the limits work with its negative
test, and **a small edit list**: surface 9's two staleness fixes (two notes added beside text already in the L3 file;
no ruled algorithmic content) [relayed: the standing file §6, surface 9 item]. Once that commit is verified, **one second
list** carries all the act's other amendments.

- **Towards the ultimate objective:** neutral on content. The new standing instruction and any changed applier are
  tried first on the two least consequential edits, so a fault in the new machinery cannot touch the ruled algorithmic
  text.
- **Towards the guiding principles:** whatever the first run does to the applier is verified before the bulk rests on it
  (#19), which holds whether the limits are closed in code or only stated. Two revertible commits (#14).
- **Meta level:** apparatus; one Claude Code run and one verifying sitting more than A, far fewer than B.

## 4. Recommendation: D

**Towards the ultimate objective:** like every alternative, it changes no content; it is the alternative that best
protects the ruled algorithmic text from a fault in machinery that has never run (the standing instruction) or has just
been changed (the applier). **Towards the guiding principles:** it is the only alternative short of B that keeps #19
intact in every case, since nothing yet decides whether the first run changes the applier's code. **Meta level:** its
cost is one extra run and one extra verifying sitting over A, which is small beside B and buys that protection.

**What would change it:** if the user rules that the first run only *states* the applier's limits and does not change
its code, the #19 point falls away and A becomes as sound as D and one run cheaper.

## 5. What this surface does NOT decide

It decides no amendment's words (each ruling's words govern). It does not decide whether the first run closes the
applier's limits or only states them, nor whether the act writes a line in the reading file's §15 (left open at the
standing file §3 item 5). It writes no edit list and no dispatch. It allocates no decisions-register identity (rule (c)
of the register is suspended; `cowork_register_rule_c_suspension_2026_08_28.md` is the route).

*Provenance: Cowork, 2026-11-30 (Stockholm), the sitting booted on entry 1328. Objects read: the standing file; the
application-approach ruling record; the applier and its README; the pilot edit list; the surface 10 ruling record.*
