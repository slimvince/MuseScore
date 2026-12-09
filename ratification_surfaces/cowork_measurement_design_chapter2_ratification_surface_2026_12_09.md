# Ratification surface — chapter 2 of the measurement-design specification (the common rules of every measurement), 2026-12-09

> **STATUS: RATIFICATION SURFACE; RULED "A" on all three questions by the user, 2026-12-09, 17:20, 17:24 and 17:25
> (`records/cowork/rulings/cowork_rulings_log.md`, the entries of those times); chapter 2 is ratified.**
> *Former wording, kept:* "RATIFICATION SURFACE, delivered for reading. Nothing is asked in the turn that delivers it;
> NOT RULED."
> Cowork, 2026-12-09 (Stockholm), model `claude-opus-5-5`, the deriving sitting started on `records/cowork/progress.md`
> ("Next", item 1). The chapter ruled on is chapter 2 of
> `cowork_derived_specification_measurement_design_2026_12_09.md`, as corrected after its fresh-reader check (its
> §C2.6), on disk and not yet in git.
>
> **The form.** Question 2 bears on how L2's combination weights are fitted, which the L2 specification left open, so
> it gets the full form; questions 1 and 3 get it too, for one surface in one form [reading: you may say the short form
> would have done for question 1]. The questions come in later turns, one per turn.
>
> **Labels**, only on claims that carry a decision: [checked] read at the object by this sitting; [relayed] taken from a
> record this sitting did not re-read at its own home; [reading] this sitting's inference, yours to overrule.

## 0. What is being decided, from the beginning

**The phase and the chapter.** The measurement-design phase writes down how the output of the harmonic analysis is
compared with human analyses. You ruled on 2026-12-09, 09:53 that it is one file in six chapters, each ratified before
the chapters resting on it are derived. Chapter 1 (the ground truth) was ratified at 15:37. Chapter 2 states the rules
every measurement follows, whatever it grades.

**What chapter 2 says, in twelve plain sentences** (its statements M-S11 to M-S22):
1. Agreement is counted as a share of the music's notated length (in quarter notes), compared at the exact places
   where either the human analysis or ours starts a new label, with no fixed grid.
2. A corpus figure is the total agreeing length divided by the total graded length, published per corpus, with the
   average over pieces beside it (question 1 below).
3. Where our analysis places its chord boundaries is graded apart from which chords it names: how much it splits the
   human analysis's chords into pieces, and how much it merges them, each as a share of the length.
4. Each part of a label (root, key, degree, quality, inversion, and so on) is graded separately; a whole label agrees
   only where every part agrees. Chapter 3 defines the parts.
5. Where the human analysis records more than one reading, agreement with any of them is credited, and agreement with
   its main reading is published beside it. This answers chapter 1's open question OQ-M1.
6. A passage the human analysis marks as having no harmony stays in the count; a passage it does not cover is left
   out, with its length published; a label the measurement cannot read is left out if it is the human's, and counted
   wrong if it is ours.
7. What an analysis declines to answer is graded as your conventions 4 and 6 say, and the measurement never fills it
   in. Our decided method declines nothing over sounding music.
8. Every figure carries an uncertainty range from resampling whole pieces (whole works where a work has several
   movements), and two versions are compared on the same pieces; a difference inside the range is not a finding.
9. Every fitted value is graded only on pieces that helped fit nothing. The split is made by work, after the same music
   has been found in every corpus held, so that no piece is on both sides under another name.
10. L2's few combination weights are fitted to the measure this chapter defines, and compared with weights fitted by
    likelihood and with every weight set to one: the choice on development pieces, the published comparison on
    held-out test pieces, where it decides nothing (question 2 below).
11. During the rebuild an increment is judged by the direction it moves the defects it named before it was measured,
    and only a move larger than the uncertainty counts.
12. The nine behavioral statements B1 to B9 of `FRAMEWORK.md` are checked on every piece our analysis runs on, as counts
    of violations with the pieces named.

### Part 1: what ratifying chapter 2 files as documentation only

Ratifying chapter 2 adds rules for the **measurement**, not for the analysis. As documentation it:
- files the twelve statements, the answer to OQ-M1, one new open question (OQ-M4: what shows that a moment ought to have
  been declined, beyond the two cases the ground truth can show) and twelve new terms into the file;
- files nine findings comparing chapter 2 with today's measurement (§C2.4) and five audit questions (A4 to A8). Each
  finding is for the audit phase, and none changes a running measurement tool, gate or committed reference now (the
  phase's own constraint, §3.5 of `ratification_surfaces/cowork_phase_definition_surface_2026_08_15.md`);
- files the record of the fresh-reader check (§C2.6).

**A finding made while deriving, filed as documentation:** `FRAMEWORK.md` DP-P cites a fit by likelihood measured at
*"12.2 against 19.6"* on the wanted metric [checked: lines 1267 to 1271]. In Och (2003) those are BLEU figures on the
development corpus, the data the weights were fitted on (Table 2); on the test corpus the same two criteria give 11.3
and 17.2 (Table 3) [checked: `och-2003-mert.pdf` pp. 6 and 7]. The direction holds; the figures DP-P quotes are not
held-out ones. This is already the standing file's Owed item 4, which gathers the wording fix for the next
specification-edit run; the chapter records the check (M-S20) and changes no `FRAMEWORK.md` text.

### Part 2: what bears on the algorithm

**Nothing in chapter 2 changes a ratified statement of the analysis's algorithm.** The currently decided method is the
one the standing file `records/cowork/handoff/cowork_rules_and_plan_in_force.md` §3 states [checked]: the five
specification files (`FRAMEWORK.md`, the L0/L1, L2 and L3 specifications, and the voice-leading axis file) at the blobs
of the second coherence-review edit list, commit `f1787735cb…`. On fitting, that method is L2-S38: every weight of L2's
candidate score is fitted from annotated music; the tables are counted once and frozen; the short list of combination
weights is fitted *"discriminatively, to the graded measure"*; every recorded analyst variant counts as an acceptable
answer; no value is graded on data that helped fit it [checked at L2-S38].

**One part of chapter 2 fills in what that method left open.** L2-S38 carries two points as unsettled: *"what exactly
the graded measure is"*, and *"whether the plain counted model (all weights one) remains a mandatory comparison arm"*
[checked]. M-S20 answers both. Its answers change no wording of L2-S38; they decide what the weights will be fitted to
and against what they must be shown to gain. Question 2 puts the first. The second is not put as a question: the
advantage of fitting to the measure over the alternatives has been measured nowhere on harmonic analysis (MD2-Q5-C43),
so under #18 it is an assumption that needs the comparison, and the comparison needs the arm; decisions-register entry
D-525 also names an all-weights-equal arm *"that must be beaten"* [relayed: its register row]. It is a reading of
M-S20 that you may overrule (question 3).

## 1. Question 1: which corpus figure leads (M-S12)

**The passage ruled on**, M-S12's headline: *"A corpus figure is the pooled duration share over its pieces, published
with the mean over pieces beside it, per corpus."*

**The facts.**
- Both forms are published practice: audio chord estimation weights each song by its length when it averages a corpus
  (MD2-Q1-C20, C21); symbolic studies give each piece one weight (MD2-Q1-C7, C12), and AugmentedNet's comparison script
  takes a plain mean over files [checked: its lines 77 to 83]. No source compares the two for harmonic analysis
  (MD2-Q1-C22).
- Your convention 5 requires a per-corpus breakdown and the coverage count, and says nothing on which average to use
  [checked: lines 225 to 233].
- Both forms are published under M-S12 whichever leads; the question is only which one is the headline that decisions
  are read from.

### A — the pooled share leads, the mean over pieces beside it (as derived)
- *Towards the ultimate objective (#4):* the headline is the share of the music's length that is analysed right; one
  quarter note counts the same everywhere.
- *Towards the guiding principles:* keeps M-S11's unit through to the corpus (#6: one unit); the mean beside it keeps
  the information (#12).
- *Meta level:* acts on the analysis's measurement.
- *Cost:* a few long pieces can carry the headline; the mean beside it shows when they do.

### B — the mean over pieces leads, the pooled share beside it
- *Towards the ultimate objective (#4):* the headline is how well a typical piece is analysed, whatever its length.
- *Towards the guiding principles:* as A for #12; it changes the unit between the piece and the corpus.
- *Meta level:* acts on the analysis's measurement.
- *Cost:* a short piece weighs as much as a long movement.

### C — no headline: both are always given together and every decision states which it rests on
- *Towards the ultimate objective (#4):* nothing hidden; but a gate or a fit needs one number (M-S20's objective is one).
- *Towards the guiding principles:* #12 fully; leaves the choice to each later decision.
- *Meta level:* acts on the analysis's measurement; the choice comes back at every later decision.
- *Cost:* repeated choices later.

### Recommendation: A

## 2. Question 2: what L2's combination weights are fitted to (M-S20 (a))

**The passage ruled on**, M-S20 (a): *"The objective is the duration-weighted acceptable agreement of the whole label
(M-S11, M-S14, M-S15), on the development pieces, computed by the measurement this file specifies and by no second
implementation of it. Which parts make up the whole label is chapter 3's."*

**Documentation or algorithm.** This fills in L2-S38's unsettled *"what exactly the graded measure is"*. It changes no
ratified wording, but it decides what the fitted weights will be, so it bears on the algorithm as the specification
defines it.

**The facts.**
- L2-S38 fits the combination weights to the graded measure and treats every recorded variant as acceptable (ruled,
  2026-10-05, with minimum-error-rate training as the main route) [checked].
- Published Roman-numeral evaluations count a label correct only when all its parts agree (MD2-Q2-C1, C4, C11), and
  report the parts beside it.
- Och, who introduced fitting to the measure, warns that a measure's weaknesses can be exploited; in his own test
  results, weights fitted to one measure (BLEU) gave the best BLEU and the worst word error rate (17.2 BLEU and 76.1 %
  word error rate, against 11.3 and 68.0 for the likelihood fit) [checked: `och-2003-mert.pdf` p. 8 and Table 3, p. 7].
  M-S20 (b) therefore publishes every axis for the fitted model and makes a fall in another axis beyond its uncertainty
  a STOP.
- No harmony or chord study compares objectives (MD2-Q5-C43).

### A — the whole label's acceptable agreement (as derived)
- *Towards the ultimate objective (#4):* a weight change that gains one part by losing another is not rewarded, so the
  fit cannot trade the key for the root unseen. A whole label agrees less often than its parts (published figures sit
  25 to 40 points lower, MD2-Q2-C3, C4), so the objective is coarser.
- *Towards the guiding principles:* one measure for the fit and the grading (#6); M-S20 (b) watches the parts (#15).
- *Meta level:* acts on the analysis (its fit) through the measurement.
- *Cost:* none beyond the fit itself.

### B — a weighted sum of the parts' acceptable agreements, the weights of the sum ruled by you
- *Towards the ultimate objective (#4):* a smoother objective, and a lever to say which part matters most. A fit can
  gain on a heavily weighted part while losing on a lightly weighted one.
- *Towards the guiding principles:* the weights of the sum are set by hand, which L2-S38's *"not set by hand"* governs
  for the score's weights but not for the measure's [reading]; each would need its own defense.
- *Meta level:* acts on the analysis through the measurement; adds a set of ruled numbers.
- *Cost:* a ruling on the sum's weights, before chapter 3 has defined the parts.

### C — leave it open until chapter 3 has defined the parts
- *Towards the ultimate objective (#4):* none now; no fit runs before chapter 3 in any case.
- *Towards the guiding principles:* nothing decided ahead of the parts.
- *Meta level:* the question returns with chapter 3.
- *Cost:* one open question carried.

### Recommendation: A

A keeps the fit and the published figure on one footing, and M-S20 (b) catches what a single objective can hide. C is
reasonable if you would rather see chapter 3's parts first; nothing is fitted before then.

## 3. Question 3: ratify chapter 2

**What is ratified:** statements M-S11 to M-S22, with the results of questions 1 and 2; the answer to OQ-M1 (M-S15);
the new open question OQ-M4; the nine findings of §C2.4 and audit questions A4 to A8, for the audit; and the check
record of §C2.6.

**Readings inside the statements that are yours to correct, and are ratified with them unless you say otherwise:**
- M-S15: that the ruling crediting any recorded reading (decisions-register entry D-352, a bar for the key and mode)
  applies to every axis, as L2-S38 applies it.
- M-S18 (a): that several movements of one work are resampled together, as one unit, though no source tests that.
- M-S20 (c): that the all-weights-one arm stays mandatory (Part 2 above).
- M-S17: that convention 6's *correct abstention* is graded only on no-harmony passages until OQ-M4 is answered; a
  decline where the human analysis records two readings is counted apart and not graded as right.
- M-S19 (c): that the held-out split is made by work, a stricter form of the split by piece that L2-S38 names among
  what its fit needs; no L2 wording changes.
- M-S16 (a): that a span our analysis publishes as "silent" agrees with a human "no harmony" label over it.

### A — ratify chapter 2 as corrected, with questions 1 and 2 as ruled
- *Towards the ultimate objective (#4):* chapter 3 (root, Roman numeral, local key) can be derived on fixed common
  rules.
- *Towards the guiding principles:* #18 (each chapter ratified before the next rests on it), as your ruling of 09:53
  set.
- *Meta level:* acts on the analysis's measurement.
- *Cost:* none beyond the landing run.

### B — ratify with named statements held back
- *Towards the ultimate objective (#4):* chapter 3 can be derived only where it does not rest on a held statement
  [reading: M-S11, M-S14 and M-S15 are the ones chapter 3 rests on most].
- *Towards the guiding principles:* as A, for the part ratified.
- *Meta level:* acts on the analysis's measurement.
- *Cost:* a further sitting for the held statements.

### C — do not ratify; chapter 2 goes back for re-derivation
- *Towards the ultimate objective (#4):* delays chapters 3 to 6.
- *Towards the guiding principles:* right only if a statement is wrong in substance.
- *Meta level:* acts on the analysis's measurement.
- *Cost:* a deriving sitting.

### Recommendation: A

## 4. What this surface does NOT do

It changes no algorithm text, no running measurement tool, gate or committed reference, and no ruled convention. It
writes no dispatch and allocates no decisions-register identity. The landing of chapter 2, this surface and the
progress file is the standing landing run's, by Claude Code, after the ruling.

*Provenance: Cowork, 2026-12-09 (Stockholm), from the objects named at each label, read through the file tools on staged
copies. No device-shell call was made.*
