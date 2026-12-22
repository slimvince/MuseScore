# When the analysis's tables are rebuilt with correct bars: a decision for you

Phase 5 of 5 (the fix plan). Short form: this is about when a planned event happens; the event itself, its measured
effect and its re-baseline come to you to ratify when it is built. This surface needs no check after you read it; the
question is at the end.

**Words used below.**
- A **split bar** is one bar the score writes as two pieces (common at a chorale's phrase ends). The correct reading
  is not in doubt: the two pieces are one bar, and its beats count from the start of the first piece.
- **Our analysis** is the production analysis (the joint estimator). It reads the score as a series of **events** (the
  moments where the sounding notes change) and gives each a **metric position** (downbeat, strong beat, other beat,
  between beats). Its **fact layer** is the part that reads the score and produces these facts.
- It weighs its readings with **tables** of probabilities, counted in 2026-07 from the Bach chorales by our own
  extraction scripts (in `tools/joint_estimator/`, reading the scores through the music21 software, a second score
  reader beside the fact layer); the **weights** that balance the tables were then fitted on top. Counting again and
  fitting again is a **re-fit**.
- The **gate** is the regression check on the 326 Bach chorales graded against the When in Rome analyses. Its
  **repair**, ruled tonight at 00:22, puts the human labels where they belong (split bars, beat units, pickups) by
  reading bar starts from the score.
- The **reader unification** is the event you ruled on 2026-07-20 (`open_items/OI-184.md`): the fact layer becomes the
  single source of the events, the note-side tables are counted again from it, the weights are fitted again, and the
  2026-07 extraction scripts are retired.
- The fix plan has five **groups** in order (`records/cowork/fix_plan/fix_plan_opening_2026_12_21.md`): 1 measurement,
  2 performance, 3 live code against its specification layer by layer, 4 the **builds** (each layer's missing
  published parts, the largest group), 5 comments.
- **#n** is a guiding principle in `CLAUDE.md`.

## What the record already settles

- **Where the fix belongs:** in the reader unification (tonight's protocol ruling, its Part B item 8).
- **That the unification gets a place in the fix plan:** the ruled phase definition requires "ONE prioritized fix
  plan … ordered, refits named", under #8's gate (`ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md`,
  §3.7), and OI-184 says the row comes up at every planning checkpoint until the repair is done. Today the plan's five
  groups do not include it. So leaving it unplaced is not open; the question is only where it goes.

## Why it matters [checked at the code by reading; not measured]

- **Positions.** The 2026-07 script finds a bar's start by its number and keeps only the later piece of a split bar;
  our analysis copies it on purpose to match the tables (`jointfactadapter.cpp:226-253`). So in a split bar the real
  downbeat is read as a weak beat and the second piece's start as a downbeat. This feeds the chord-change table and its
  fermata addendum, and the rule for a cadence displaced before a fermata (`jointdecoder.cpp:332, 381-382`): 342 split
  bars in 208 of the 326 graded chorales.
- **Labels.** The note-side tables, the chord-tone presence table and the fermata addendum were counted against the
  human labels placed by the old grader method, the one tonight's repair replaces (`gen_note_tables.py:252-262`). That
  is why 332 misaligned spans are left out of their counts under your interim rule of 2026-07-19, which ends when they
  are counted again.
- **Scale.** The same misplacement hid about 6 root points in the gate's grading (run 1's M4). What it costs the
  analysis through its tables is not known.
- **Size of the event.** Besides the scripts, the tracked reference files they feed (`note_events.json` and the parity
  checks built from it, which tie the analysis to the scripts' output) are regenerated, and their change ratified.

## The choice

The record treats counting the tables and fitting the weights as part of algorithmic completion, not as tuning after
it (`gen_fermata_boundary.py` calls the counting "algorithm-completion step 1" and the fit step 2; the phase definition
names refits inside the fix plan; OI-184 calls the event a "substrate repair"). So #8 does not by itself push the event
to the end. The practical question is which fact layer the tables are counted from: group 3 checks the code against
its specification layer by layer, starting with L1, the layer the fact layer belongs to, and a fix there can change
the facts (the concert-spelling fix in run 1 was one).

- **(a) Right after the gate repair (in group 1).**
  - *Objective (#4), inference precision:* the analysis gains whatever the corrected tables give soonest, and every
    later fix is measured on them. Final precision is the same as (b) and (c) only if an L1 fix in group 3 is
    followed by a second count and fit; without one, it is lower. The gain itself is not measured.
  - *Principles:* stops building on facts known to be wrong soonest (#1); retires the second score reader soonest (#6,
    one path per concern) and ends the interim rule (#23). But the fact layer has not yet been checked against its
    specification, so an L1 fix in group 3 could force a second count and fit (a reading).
  - *Meta level:* the analysis, its extraction and its fit.
- **(b) In group 3, right after the L1 layer has been checked against its specification.**
  - *Objective, inference precision:* the gain comes a little later than (a), and the count reads a fact layer
    already fixed to its specification, so final precision is reached with one count unless group 4 changes L1's
    facts. The gain itself is not measured.
  - *Principles:* the same #1, #6 and #23 gains a little later; counted from code checked against its specification
    first, as #8's order of build-it-right asks. Group 4's builds may still add to L1's published facts and force a
    second count (a reading; not known).
  - *Meta level:* the analysis, its extraction and its fit, placed in group 3.
- **(c) After the builds (group 4), at the end of the fix plan.**
  - *Objective, inference precision:* the same final precision with one certain count, but the analysis runs on
    tables with known errors longest, and every fix in groups 3 and 4 is tuned and measured on them.
  - *Principles:* the most certain single count. But the analysis rests on known-wrong facts longest (#1), with the
    second reader and the interim rule kept longest (#6, #23). The decision-surface order (step 4) says that where
    there is reason to suspect a rule's order costs precision, the departure is investigated and measured, not waited
    out; here there is such reason (342 split bars in 208 chorales, 332 spans left out).
  - *Meta level:* the analysis, its extraction and its fit, at the end of the plan.

**Recommendation: (b).**
- *Objective, inference precision:* (a) and (b) are close: (a) gains sooner, (b) is likelier to reach final
  precision with one count. (c) is clearly last along the way. The margin for (b) over (a) is small, and the effect
  of the fix is unmeasured.
- *Principles:* it serves #1, #6 and #23 well before the end of the plan, and follows build-it-right order (#8) for
  the layer the count reads. Its risk is a second count if group 4 changes L1's facts.
- *Meta level:* it places a planned event; nothing is built until its own surface, with its measured effect.

## The question

**Where should the reader unification (with the split-bar fix) go in the fix plan:** (a) right after the gate
repair, (b) in group 3, right after the L1 layer is checked against its specification, or (c) after the builds, at the
end? *Recommended: (b).*
