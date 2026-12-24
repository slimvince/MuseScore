# Run 9 of the fix plan: what to decide before the bounded-span build (phase 5 of 5), 2026-12-24

> Cowork, Opus. Checked against `DECISIONS.md` (D-011, D-020, D-030, D-031, D-035, D-260 to D-265, D-622), the
> bounded-context design `cowork_bounded_context_design.md` §3 and §4 (signed 2026-07-02; D-260 to D-265 ratified
> 2026-08-02), `OPEN_ITEMS.md` (OI-210, OI-215, OI-226, OI-408, OI-437) and the rulings log up to 2026-12-23 17:52.
> Sources: run 9's report `records/cc/reports/cc_report_fix_plan_run9_2026_12_23.md` (commit `c13a884268`) and its
> evidence in `records/cc/reports/run9/`. Fresh readers' check: at the end.
> **Not asked again (decided):** that a selection's analysis grows beyond the selection for evidence (D-030,
> D-260 to D-265; the user, 2026-12-22 22:28); that the growth is measured, then built (2026-12-22 18:21); that Tune
> selection and Chord track are greyed out without a passage or single note (2026-12-23 17:52 Q3 (a)).

## What run 9 established

**Committed** (no analysis result, gate figure or reference file moved): the span study's measuring tool, with its
test corrected (`bdf3cbe4eb`); two test-only savings, about 8 s and 7 s per test run; P5 removed (`4df1072099`), as
you ruled. **Held:** the D-011 register change, only because one generated file it needs was outside the run's
allowed files (Part B, item 1).

**The span study** (all five of its validation checks passed). Each selection was analyzed alone, then grown step by
step on both sides until its reading stopped changing once (rule A). Three groups of music: (i) the 316 chorales of
the gate, every bar; (ii) 295 of the 586 DCML movements (a random half of each corpus); (iii) the 23 large scores.
Steps were 1 bar for (i) and (ii), 2 bars for (iii).

| | (i) chorales | (ii) DCML | (iii) large scores |
|---|---|---|---|
| reading settled under rule A | 100 % | 99.3 % | 97.4 % |
| bars needed on each side: half of selections within / largest | 1 / 6 | 2 / 7 | 4 / 8 |
| grew all the way to the whole piece | 0.0 % | 0.8 % | 0.9 % |
| grown reading = whole-score reading (key, mode and chord) | 98.4 % | 96.8 % | 99.7 % |
| root agreement with the human analysis: grown / whole score | 87.2 / 87.2 % | 63.1 / 63.1 % * | no human analysis |
| Roman numerals against the human analysis: grown / whole | 73.0 / 73.0 % | 22.8 / 22.7 % * ** | — |
| selections where the whole score gives no analysis at all | 0 % | 9.3 % | 56.5 % |
| of those, the grown reading gives one | — | 97.3 % | 97.7 % |

\* on the selections where both readings exist. \*\* the absolute DCML numeral figures are disputed (the grader
cannot read three label spellings, `It`, `It/ii`, `N`); the grown-against-whole comparison is not affected, since both
use the same grader. The DCML root figures are not disputed. The DCML key figures are not yet established.

**Waiting time** (a sample: 7 scores, 5 selections each, the whole growth up to rule A against analyzing the whole
score): chorales 0.2–3.2 s against 2.9–4.3 s; Mozart K332 iii 0.3–1.1 s against 41 s; Brandenburg 4 III 1.5–3.3 s
against 100 s. On short pieces the gain is small; on long ones it is large. Growth never took longer than the whole
score under rule A; under three unchanged steps it did on short chorales (bwv438 up to 6.3 s against 3.6 s).

**What this means for the end user:** on every group with a human analysis, the grown reading scores the same as the
whole-score reading (differences of at most 0.2 points, inside the statistical uncertainty: no difference found). It
answers where the whole score gives nothing. On the large scores precision is measured only against the whole-score
reading, since there is no human analysis.

**What the build still has to fix, and the study cannot yet decide.** OI-210 records the bounded span as decided,
"Open only: the growth step, the stop test (D-622), the empty step and the cap's size". Run 9 found that two of the
design's assumptions do not quite hold. The design (§3 items 6 and 8; D-262) says that "unchanged once" means settled,
and that the step size changes only the cost, "never a different answer". Measured:
- After one unchanged step, a later step still changed the reading for **3.1 %, 8.2 % and 4.5 %** of selections
  ((i), (ii), (iii)).
- Growing by twice the step gave a different settled reading for **3.4 %, 6.6 % and 4.3 %** of the pairs tested.
- A step whose analysis comes back empty becomes common far out: on the large scores, 20 % of selections still
  growing got an empty analysis at growth step 4 and 50 % at step 5, all of them in scores whose whole analysis is
  empty (OI-215). The study used its own rule for these (a step counts only if it and the one before both
  gave an analysis).
- 0.8 % and 0.9 % of selections in (ii) and (iii) grew to the whole piece. A safety limit would cut those off and mark
  them (D-263). How many depends on its size.
- **Whether the later or the double-step readings are better or worse against the human analyses is not measured.**
  The study graded only the rule-A reading. The stored outputs hold the later readings, so they can be graded without
  new analysis if the run's scratch folder still exists; otherwise those selections are run again.

**Do the gaps in the study weaken this?** No, not materially.
- 15 DCML selections (of 7,177 drawn) never ran, because two long movements hit the study's 60-minute limit. Even if
  none of the 15 had settled, (ii)'s 99.3 % would fall no lower than about 99.05 %.
- Thinning (ii) to half followed the rule written before the run. The uncertainty figures reflect the smaller
  sample, and it still holds 295 movements and 7,162 selections.

**The 52 DCML movements with no analysis at all** (of 586). All 52 have one cause (OI-215). Somewhere, every short
stretch the analysis could start at has fewer than two pitch classes beginning in it, so no chord is proposed there,
and the whole analysis comes back empty. Unisons, octave passages, and one repeated note under held chords all do
this. In 17 of the 52 the pickup bar is such a stretch, because the analysis drops every note of bar 0
(`jointdecoder.cpp:111-112`, OI-184 (a)); in 14 of those 17 it is the only one. The other suspected cause (OI-227)
explains none. **What the end user sees today:** no chord and no key anywhere in such a piece. **After the bounded
build:** a selection gets an answer unless that stretch lies within its own growth (about 97 % of selections in those
pieces, in the study). **Where the fix belongs:** reading the pickup's notes is live code against its specification,
group 3 of 5 of the fix plan. My reading is that it goes with the split-bar fix you placed there (2026-12-22 00:33,
(b)), because both change what the note tables were counted from. That ruling also says the change and its measured
effect come to you before adoption. How chords are admitted (OI-215, OI-226, and OI-227 for the dense passages) is a
design question, not a repair. It comes to you as its own decision surface; when, is not yet placed in the plan (my
reading: with group 3, or with the specification questions). Nothing is decided here.

## Questions

### Q1. How should run 10 proceed with the bounded-span build? (the four growth settings: stop test, step, empty step, safety limit)

What the build contains, from your earlier rulings: the analysis can't be called without a stated passage; the whole
score only on an explicit request (the batch tool, the gate, select all); all 9 actions changed, with Tune selection
and Chord track greyed out; the fixed Roman-numeral look-ahead replaced by the same growth (OI-437); a safety limit
that marks a cut-off result (D-263); a test over every caller that fails if any analyzes the whole score without an
explicit request. The four settings are settings, not fixed numbers (D-035).

- **(a) Grade first, then build: run 10 grades every alternative of the four settings against the human analyses and
  the whole-score reading, and builds everything with the settings adjustable. Nothing that changes what a user sees
  is committed until you choose the settings from those figures. (recommended)**
  - *Objective:* the settings are chosen on measured precision, including step 1 on the large scores, which the
    study ran only at step 2. The end user gets the bounded analysis one run later than in (b).
  - *Principles:* new measured evidence against two design assumptions is measured before it is acted on (#17, #18);
    you ratify behavior changes (#14).
  - *Meta:* run 10 builds and grades; a short commit run follows your choice.
- **(b) Build and commit now with rule A (one unchanged step, the design's criterion as written, D-622), step 1 bar,
  the study's empty-step rule and a limit of 16 bars each side (my choice: twice the largest growth measured), and grade the alternatives alongside.**
  - *Objective:* the end user gets the bounded analysis one run sooner, with the measured precision of rule A at
    step 1 on chorales and DCML. Unmeasured: step 1 on the large scores, the Roman-numeral look-ahead's replacement,
    and whether the later readings would be better.
  - *Principles:* follows the design's criterion as written (#10), but acts on the settings before their evidence is
    in (against #17).
  - *Meta:* a later change of a setting is a small change plus a re-baseline you see.
- **(c) Run 10 only grades; the build starts in run 11.**
  - *Objective:* the same final precision as (a), but the end user keeps the whole-score analysis longer, and the
    build itself is untested until run 11.
  - *Principles:* one step at a time.
  - *Meta:* the build moves one run later.

### Q2. D-020 says the interactive path has no cache of its own. Your 2026-12-21 11:45 ruling approved the record cache. (short form)

Your 17:52 Q2 (a) retired D-011's no-caching half for this reason, but it did not name D-020, which says the same.
No option changes the analysis or its precision.

- **(a) Mark D-020's "no cache" part superseded by the 11:45 ruling, as for D-011 (recommended).** *Principles:* the
  decisions register matches your rulings (#10). *Meta:* the register only.
- **(b) Leave D-020 until the bounded build, then rewrite it with the build.** *Principles:* the register
  contradicts a ruling until then (against #10). *Meta:* none now.
- **(c) Reword D-020 now to describe the record cache as built.** *Principles:* as (a), but a new wording you
  haven't seen ratified. *Meta:* the register only.

### Q3. Should run 7's diagnostic changes get their before-and-after proof? (short form)

Run 7 changed code behind ten developer-only diagnostic flags of the batch tool (B2, and most of B5). Run 9 proved the
other run 7 changes unchanged, but these run only under those flags, so nothing compared old against new. They are
not end-user actions, and no option changes the analysis or its precision.

- **(a) Run the ten flags on the same 20 chorales, old build against current (recommended).** *Principles:* every fix
  names a test or measurement (the fix plan's opening, §3.1). *Meta:* time not measured; the five-flag comparison in
  run 9 took about 21 s per build.
- **(b) Don't run them; record them as unproven.** *Principles:* saves the runs, leaves nine committed changes partly
  unproven. *Meta:* one open-items line.

### Q4. Part B: done unless you object (each follows from a ruling or a standing rule)

1. **The D-011 register change lands as written**, with `tools/audit/decisions/retired_subject_moves.json`
   regenerated in the same commit (one command that writes only that file). It is your 17:52 Q2 (a); run 9 lacked
   only the file permission.
2. **D-030's note "directly contradicted by D-011" is removed** once that change lands, since it is then untrue.
   (Run 9's second reviewer left this to you; I put it here because it follows mechanically from item 1.)
3. **ARCHITECTURE.md's D-011 paragraph** gets this wording, as the record of what is built until the bounded build
   lands: *"As built, the producer decodes the WHOLE score once per call (the bounded working span of D-030 is not
   yet built, OI-212); the analysis is deterministic (D-681); the record store of the ruling of 2026-12-21 11:45 keeps
   a record between calls."*
4. **The DCML grader learns the three label spellings it can't read**, and its key column is established. These are
   measurement tools only, and the gate is not affected.
5. **The open-items register** gets run 9's lines: OI-426 done, OI-210 and OI-212 measured with the four settings
   still open, OI-215 diagnosed, OI-227 explains none, OI-432 re-proved on the legacy path with no difference, though the B2
   and B5 diagnostic lines still lack a before-and-after proof (Q3). It also gets new rows for the growth
   settings' evidence, the diagnostic-flag proof and the DCML grader's spellings.

**Your answers, please:**
- **Q1:** a, b or c? *Recommended: a.*
- **Q2:** a, b or c? *Recommended: a.*
- **Q3:** a or b? *Recommended: a.*
- **Q4:** any objection? *Recommended: none.*

## Fresh readers' check

Three fresh readers (figures against the sources; sorting against the rulings; plain language), then a corrections
reader. Changes they caused: the speed claim now gives the whole growth's waiting time from the sample; the step,
the empty step and the safety limit are no longer settled here but come to you with the stop test (Q1); the chord
admission fix is a future surface, not a statement; the split-bar ruling's date is corrected and its link to the
pickup marked as my reading; D-020 became its own question (Q2); the earlier "build or only measure" question merged
into Q1; principle numbers corrected; the diagnostic-flag proof became its own question (Q3).
