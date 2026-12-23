# After run 7: one question, and what follows from your earlier decisions

Phase 5 of 5, the fix plan, after run 7 (report `records/cc/reports/cc_report_fix_plan_run7_2026_12_22.md`, commit
`1778418a7d`). Written 2026-12-23 by Cowork. The standing method (D-599, and step 2 of the decision-surface rule in
`docs/rules/conventions.md`) was applied first: what your decisions and the principles already settle is reported in
Part B for you to confirm, and two real choices are left.

## Where run 7 ended

- **The first re-baseline landed** on exactly the figures you approved at 17:28 yesterday (root 86.61 %, Roman
  numerals 72.55 %, home key 56.44 %, local key 82.56 %), checked against the commits.
- **50 fixes committed**, each proved on the state it landed on. Our analysis's results never changed. The gate's
  figures moved only by the re-baseline you approved, and three side tools' printed figures by fixes declared in
  advance. Nothing was reverted.
- **Held:** the background-analysis trial, as run 7's instruction required and as you answered at 18:21 yesterday:
  evidence only, not a question now. And one fix to a diagnostic's counts and to which staves another diagnostic leaves out, whose test was overtaken by another fix of the same night (Part B, item 3).
- **A surprise:** the two speed changes made the analysis of Brandenburg 4 III no measurably faster (106 s before,
  101 s after, one timing each, so no uncertainty can be given). Where the time actually goes has never been
  measured. Run 8 measures it.

## Q1. Sharpening the rule against asking decided questions again

You asked yesterday why the question of how much a click analyzes kept coming back. The rule that should have stopped
it exists: the decision-surface rule says to apply the standing principles first (D-599) and, if no real choice
remains, to present no decision surface, after checking whether the record already answers the question. It was not
applied, partly because nothing made the writer look the decisions up and quote them. Proposed sharpening of that
rule's step 2, in place, so that the rule keeps one home:

> **Before a question about how the system behaves is put to the user, and in every Claude Code instruction that
> changes a behavior, the live entries of `DECISIONS.md` and the rulings in `records/cowork/rulings/` that bear on it
> are named and quoted. A question that one of them already decides is not asked again: it is reported as decided, and
> the code is treated as conforming to it or not. It is reopened only on new measured evidence against it, presented
> as "reopen D-xxx (or the ruling of <date>) on this evidence?". Where two live entries or rulings conflict, the
> conflict itself is put to the user.**

Meta for every option: how Cowork writes decision surfaces and instructions. No option changes the analysis.

- **(a) Add it to step 2 of the existing rule, as worded (recommended).**
  - *Objective (precision):* none directly; it keeps the code from drifting away from what you decided, which is how
    the whole-score analysis went in unnoticed.
  - *Principles:* one home for the rule (#6); code compared against its ratified documentation (#10); a decided
    behavior changes only by your ruling (#14).
- **(b) Add it with your own changes to the wording.**
  - *Objective and principles:* as (a), with your wording.
- **(c) Add it as a separate new rule.**
  - *Objective (precision):* as (a).
  - *Principles:* two places saying overlapping things (against #6).
- **(d) No change; apply the existing rule better.**
  - *Objective (precision):* none.
    - *Principles:* the existing rule (steps 1 and 2: D-599 and your ruling of 2026-09-21) did not prevent the July drift or yesterday's surface.

## Q2. Scoring in parallel: how many processors until it is shown to help?

The parallel scoring change lets one analysis use up to 23 extra processors on your computer, in MuseScore too, with
exactly the same result (tested bit for bit), and no measured gain. It is not the background analysis. Run 7's report
leaves keeping it to you; run 8 measures it at one processor against all either way. Whether to keep both speed changes
comes back to you with that measurement, with its uncertainty (#24). None of the options changes the precision of the
inference. Meta for every option: every program that runs the joint analysis (MuseScore, the batch tool, the tests).

- **(a) One processor by default from run 8 until a gain is shown (recommended; superseded at 10:22 by (b), see the Answered note).** A behavior change in speed only;
  confirming this ratifies it (#14).
  - *Objective (precision):* none.
  - *Principles:* nothing runs on a premise the only measurement did not bear out (#18); revertible in one commit.
- **(b) Leave all processors on until run 8's measurement.**
  - *Objective (precision):* none.
  - *Principles:* no change before the facts (#5); [the rest withdrawn under the user's rule of 10:22: test load is
    not a ground for what MuseScore does for an end user].
- **(c) Remove the change now.**
  - *Objective (precision):* none.
  - *Principles:* removes code with no shown gain (#18), but before the measurement that would show whether this is
    where the time goes (#5).

## Part B: settled by your decisions and the standing rules, done unless you object

1. **The joint analysis is measured once, not three times.** Run 7's report listed this as needing your decision; it is settled by your own decision D-003, quoted here. D-003 (live): *"Inference is preset-independent;
   presets are presentation concerns."* Accordingly the batch tool ignores the preset (Baroque, Jazz, Default) for the
   joint analysis, and I checked the outputs on your computer: the 352 analyses in each of the three folders are identical
   except the line naming the preset. So the joint analysis's corpus runs and the gate's grading are done three times
   for one result. D-293 (live) keeps presets as test surfaces; my reading is that for the joint analysis that is one surface. The
   older analysis keeps its three. *Settled by:* D-003 and one path, no duplication (#6). It changes the gate's report,
   so it is done together with the already-planned rewrite of the gate's rules for the second re-baseline (#22), and
   you approve the new reference then (#14). D-503 (live) says the style mixture is seeded by the preset; it is built but not yet switched on in the analysis, and when it is, the joint analysis's folders split again.
2. **Run 8 measures where the analysis's time goes**, read-only: each stage timed on a chorale, a Mozart movement and
   Brandenburg 4 III, three runs each, and the parallel scoring at one processor against all. *Settled by:* the
   convention "investigate by default; do not ask whether to investigate".
3. **The held diagnostic fix is re-made in run 8** with its test brought in line with the staff rule another fix committed; it changes one diagnostic's counts and which staves another diagnostic leaves out, and no analysis. One of its three findings is checked
   again first, since the other fix may have resolved it. *Settled by:* tests kept in sync with the code (#11).
4. **Which mode a diagnostic tool assumes for a bare key signature stays held, unchanged.** Run 7's report listed it as needing your decision. Nothing changes while it is held; I propose bringing it to you with group 3's check of the score reader against its specification, which may already say what a key signature tells us about mode. If you would rather decide it now, say so.
5. **The open-items register gets the lines run 7 proposed** (the decode cost, the manifest names, the checker's
   causes, a test fixture, stale comments, the fit-time gap, and the new rows), landed with run 8. *Settled by:*
   documentation kept in sync with the code (#10).

If you object to item 2, 3 or 5 after run 8 has been pasted, that run's work on it is reverted in the next.

## Questions

1. The rule against asking decided questions again: (a) add it to the existing rule's step 2 as worded, (b) with your
   changes, (c) as a separate new rule, or (d) no change? *Recommended: (a).*
2. Scoring in parallel: (a) one processor by default until a gain is shown, (b) all processors until run 8's
   measurement, or (c) remove it now? *Recommended: (a); superseded at 10:22 by (b), see the Answered note.*
3. Any objection to Part B? *Recommended: none.*

## Answered 2026-12-23, 10:25 (correction note, Cowork)

The user answered "Q1-Q3 - as recommended" to the coordinator's post of 10:22, which re-weighed Q2 for the end user
only and recommended (b). So: Q1 (a), **Q2 (b)** (left on until run 8's measurement), Q3 no objection. Q2's grounds
above that cite the batch tool and the tests overloading the computer are withdrawn under the user's rule of 10:22: what
MuseScore does for an end user is weighed only on the end user's situation. The rulings log, 2026-12-23, 10:18 to 10:25.
