# The coherence review, group C, item 10, finding 2 — how L2 turns candidate scores into masses, 2026-12-07

> **STATUS: RULED 2026-12-07** — Part 1 by Ruling 1 (ratified), Part 2 by Ruling 2 ("A"), Part 3 by Ruling 3
> (ratified), all of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_10_finding_2_sitting.md`;
> the record's words govern.
> *Former status line, kept:* **STATUS: DECISION SURFACE, nothing ruled.** Written by the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_forty_four.md`, model `claude-opus-5-5`.
> Asked for by that entry's §3 item 1 and the standing file's *Next* line
> (`records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6): procedure A of the coherence review's opening surface
> (`ratification_surfaces/cowork_coherence_review_opening_surface_2026_12_06.md` §5) takes item 10 on one surface or
> split by finding. **This surface takes finding 2 only.** Capacity was judged out loud before writing: finding 2 is the
> heaviest of item 10, and B6 as ruled on 2026-12-07 depends on it. Findings 4 and 13 go to later sittings (§9).
>
> **Labels.** **[checked]** read at the object by this sitting; **[relayed]** taken from a record this sitting did not
> re-read at its home; **[reading]** this sitting's inference, yours to overrule.
>
> **Documentation and algorithm.** Every part of this surface **adds to the algorithm as L2's specification defines
> it**: L2 today states that masses sum to one over whole readings, but not how a candidate score becomes a mass, how
> that rule's scale is set, or what a shortcut must keep. §6 separates, part by part, what is documentation and what is
> algorithm. **No part changes which reading L2 commits to**; each concerns the masses only. **The currently decided
> method:** `FRAMEWORK.md` §5 with the derived L0/L1, L2, L3 and voice-leading axis specifications as ratified, L3-S30's
> one Defense sentence on `V6 V65` held out (the standing file §4) [relayed], and the eleven rulings on groups A, B and
> item 9 of today, all documentation only apart from item 9's part 1, which fixes what L2's figure field holds
> [relayed from the item 9 surface's banner and its ruling record, for groups A and B; checked for item 9]. In that
> method L2 scores each whole reading by a candidate score that is a sum of span terms and pair terms (L2-S31), commits
> the reading with the highest score, and publishes masses that sum to one over whole readings (L2-S35, L2-S40).

---

## 1. The words used, explained once

- **Whole reading**: one complete answer for the music L2 has loaded: where the spans fall, and each span's tonality,
  chord and note roles.
- **Candidate score**: the number L2 gives a whole reading, a sum of span terms and pair terms with fitted weights
  (L2-S31, L2-S38). The reading with the highest candidate score is the one L2 commits to.
- **Mass**: L2's share for a whole reading, a number between 0 and 1; the masses of all whole readings sum to one
  (L2-S35). It is the model's own distribution and not a calibrated probability (L2-S40).
- **Marginal**: the mass of one span-rival, which is the total mass of all whole readings that contain that span with
  that start, end and reading (L2-S40).
- **Score-to-mass rule**: the rule that turns candidate scores into masses. This surface is about that rule.
- **Scale**: a single positive number by which every candidate score is divided before the rule is applied. Dividing
  every score by the same number never changes which reading has the highest score, but it changes the masses.
- **Graded measure**: the measure the combination weights are fitted to (L2-S38). What exactly it is has not been
  decided (beside L2-S38, carried as UNSETTLED).
- **Shortcut**: any way of computing less than every admitted whole reading, for speed.
- **Top effort setting**: the setting at which L2 is exact (L2-S36, L2-S42).
- **The audit**: the external audit of 2026-11-27, `ratification_surfaces/external_audit_report_2026_11_27.md`.

## 2. What the record holds

1. **The audit's finding 2** (report lines 23 to 28) [checked]. It says that L2-S31 defines an additive candidate score
   and L2-S35 says it is *"normalised over whole readings"*, but *"A sum of probabilities equal to one does not specify
   how to turn an arbitrary additive score into those probabilities."* It adds that, even if mass is taken as
   proportional to the exponential of the score, multiplying every score by a positive number keeps the winner and
   changes the masses, and a fit that rewards only the winning label cannot tell such scales apart. It asks: *"Specify
   the score-to-mass rule, how its scale is fixed, and what a shortcut must preserve for **each** published quantity."*
   It also asks for *"A short example with a known winner and known masses"*, and leaves the runtime question, OQ-L2-8,
   as a build measurement.
2. **Entry 1254's check** (§2 item 2, the table's row 2) [checked]: *"Holds: no score-to-mass rule or scale stated"*,
   kind *Alg*. Item 3 of the same section routed finding 2 to this review.
3. **L2-S35** (L2 file lines 1470 to 1471) [checked]: *"The candidate score is normalised over whole readings: the
   masses of all readings of the working span sum to one. No span's alternatives are normalised against each other
   alone."* Its Defense gives why per-span normalisation is excluded; it does not state a rule for the normalisation
   itself (lines 1472 to 1478) [checked].
4. **L2-S31** (lines 1282 to 1286) [checked]: the candidate score is *"a sum over its spans of span terms, plus a sum
   over adjacent span pairs of pair terms."* Its Defense cites the semi-Markov systems for this decomposition,
   *"a segment-label score plus a label-transition score"* (lines 1291 to 1293).
5. **L2-S38** (lines 1590 to 1594, as amended at lines 1619 to 1626) [checked]: the tables are counted and frozen, and
   *"the short list of combination weights is fitted discriminatively, to the graded measure."* The amending ruling
   says *"a likelihood fit may still serve as its starting point"* and keeps *"the combination-weight list within
   D-271's budget"* (lines 1622 to 1624). Beside it, carried as UNSETTLED: *"what exactly the graded measure is"*
   (lines 1631 to 1634).
6. **L2-S40** (lines 1693 to 1697) [checked]: mass is *"the probability the fitted, whole-reading-normalised model
   (L2-S35) assigns"*; a span-rival's mass is the marginal; *"Until a reliability map is fitted, mass is a model
   quantity and not a calibrated probability."* Its *Premise* (lines 1718 to 1719): *"The model is a proper
   distribution over readings. **False-negative path:** a candidate score used with no normaliser (a pure maximum).
   Mass would then be undefined, and L2-S35 forbids that."*
7. **L2-S36 and its recorded limit** (lines 1495 to 1498, and 1557 to 1562) [checked]. The search is exact or prunes
   only by a bound that cannot discard a reading that could win. Recorded as UNSETTLED beside it, *Limit 1 — masses*:
   *"A safe bound protects the principal reading, not the masses: a reading dropped because it cannot win still
   carried some mass."* It *"bears on OQ-L2-8 and L2-S35; it is recorded, not decided."* L2-S36's ruling adds:
   *"An effort setting may not quietly reduce how many readings the search keeps"* (lines 1533 to 1534).
8. **Where masses are used inside L2** [checked]. L2-S22: below the top setting, *"the effort setting sets a tolerance
   on the change in mass"* (lines 927 to 928), which decides whether L2 reads more music. L2-S42: a span-rival below
   the effort setting's cut-off may be withheld, with *"the cut-off and the withheld total mass per span"* published
   (lines 1778 to 1780). L2-S43: two readings with equal candidate scores *"are published with equal mass"*
   (lines 1836 to 1837).
9. **The forms rule** (beside L2-S39, lines 1668 to 1669) [checked]: *"Every term's form is taken from established music
   theory or published research and fixed before any value is attached to it"*.
10. **The published rule, read at the papers** [checked at the PDFs, `C:\s\ms-antigravity\external_documents`]:
    - Masada and Bunescu (arXiv 1810.10002v2), PDF page 2, Equations 1 and 2: the semi-Markov model's probability of a
      labelled segmentation is *e* raised to the weighted feature sum, divided by *Z(x)*, the same quantity summed over
      every segmentation and labelling. PDF page 3: the weights are fitted by minimising the negative log-likelihood
      with an L2 penalty. PDF page 4: the normaliser *Z(x)* is computed by a dynamic programme *"similar to the forward-backward
      procedure"*, citing Sarawagi and Cohen.
    - Sarawagi and Cohen (NIPS 2004), page 2, Equation 3: the same estimator; page 4: the normaliser computed by a
      forward recursion over segment ends and labels.
    - Guo, Pleiss, Sun and Weinberger (2017), PDF page 6, Equation 9: *"Temperature scaling, the simplest extension of
      Platt scaling, uses a single scalar parameter T > 0 for all classes."* *"T is optimized with respect to NLL on
      the validation set."* T *"does not change the maximum of the softmax function"*, so the predicted class is
      unchanged. This is for a classifier with a fixed set of classes, not for whole readings.
11. **What the L3 ratification act touched of finding 2** [checked by a search of the twelve ruling records of that act,
    faces (a) to (h) and surfaces 9, 10 and 11, for the terms of finding 2]: nothing. Face (d) concerns the set over
    which L3-S35 normalises section readings, which is the audit's finding 5, not finding 2.
12. **What depends on it**: B6 as ruled today (Ruling 3 of
    `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_c_item_9_sitting.md`) holds if the rule
    keeps the order of candidate scores [checked at the item 9 surface §4.2].

## 3. Part 1 — the score-to-mass rule

### 3.1 What follows from the record

**No real choice remains; the wording is put to you to ratify or overrule (D-599)** [reading]. L2-S40's *Premise* asks
for a proper distribution over whole readings. The forms rule asks that every form be taken from published research.
L2-S31 already rests its decomposition on the semi-Markov models, and those models turn their additive score into a
probability in one published way: the exponential of the score, divided by the sum of the same over all labelled
segmentations (§2 item 10). So the form is the published one. The proposed sentence, added to L2-S35:

> *The mass of a whole reading is the exponential of its candidate score divided by the scale (Part 2), divided by the
> sum of the same quantity over every whole reading of the working span that the admission rule admits [FACT at the papers
> — Masada and Bunescu, PDF p. 2, Eqs. 1–2; Sarawagi and Cohen, p. 2, Eq. 3]. A span-rival's mass is the sum of the
> masses of the whole readings that contain it (L2-S40).*

**What it settles beyond the audit's question** [reading, each checked by arithmetic]:
- The exponential always increases with the score, so the reading with the highest candidate score has the highest
  mass, at any scale. **B6 as ruled holds.**
- Equal candidate scores give equal masses, as L2-S43 already says.
- No mass is zero, so a reading the admission rule admits is never excluded by the rule itself. L2-S36's *"readings
  of zero mass"* are then only those the admission rule never generates (L2-S36's ruling, part (iii)).

**Declined in the derivation:** a rule that divides each score by the sum of the scores. It is not a published form
for these models, and a candidate score can be negative, which would give negative masses [reading].

### 3.2 A worked example, with a known winner and known masses

Three whole readings R1, R2, R3 with candidate scores 2.0, 1.5 and 1.0. These are hand-declared values for the example
only, never a fitted value (principle #17's desk-simulation rule). Computed by a container script, rounded to three
places:

| Scale | Mass of R1 | Mass of R2 | Mass of R3 | Marginal of a span found in R2 and R3 only |
|---|---|---|---|---|
| 1 | .506 | .307 | .186 | .494 |
| ½ (every score doubled) | .665 | .245 | .090 | .335 |

R1 wins at both scales. The masses differ, and so does the marginal: with a cut-off at .40 under L2-S42, the span in
R2 and R3 is kept at the first scale and could be withheld at the second. That is the audit's point, and the reason
Part 2 is needed.

- *Towards the ultimate objective:* masses become reproducible numbers. L2-S22's stopping test and L2-S42's cut-off act
  on defined quantities.
- *Towards the principles:* the forms rule and #1 (a published form); #19 (a quantity that cannot be computed cannot
  be established).
- *Meta level:* acts on the analysis's own specification.
- *Algorithm:* adds the rule to L2's specification. Which reading is committed does not change.

## 4. Part 2 — how the scale is fixed

### 4.1 What the record leaves open

The combination weights are fitted to the graded measure (§2 item 5), and the audit's point is that such a fit fixes
the winner and not the masses when it rewards only the winning label. What exactly the graded measure is, is not yet
decided. So the scale is not fixed by anything in the record [reading]. This is a real choice.

### 4.2 The alternatives

**A — One scale, fitted after the weights, on held-out music, by the likelihood of the recorded readings.** After the
combination weights are fitted (L2-S38), they are frozen, and one positive number, the scale, is fitted on held-out
music that took no part in fitting the weights or in evaluation. It is chosen to make the recorded readings as likely
as possible; where analysts recorded several acceptable readings, their masses count together, as L2-S38 already
treats every recorded variant as acceptable. Its value is not given here; it is fitted with the weights, by the
measurement-design stage and the later fit.
- *Towards the ultimate objective:* masses become as informative as the data allow while the committed reading is
  untouched. The stopping test and the cut-off then act on masses whose spread was set by music, not by an accident of
  the weight fit.
- *Towards the principles:* #20 (fitted on held-out music, with one parameter declared in advance); L2-S38 (the
  weights are still fitted to the graded measure; the likelihood fit it already admits as a starting point is used
  here only for the scale); D-271's budget gains one parameter [reading]. The method is published for classifiers
  (Guo et al., PDF p. 6) [FACT at the paper]; its use for whole readings is this surface's reading.
- *Meta level:* acts on the analysis's own specification.
- *Algorithm:* adds one fitted parameter and its fitting rule to L2. Which reading is committed does not change.
- **Bound** [reading]: the scale gives the masses a sensible spread; it does not make them calibrated. L2-S40's
  reliability map is still needed before a mass is read as a frequency of being right.

**B — The form is fixed now and the scale is left open, as an open question for the measurement-design stage.** L2
states that the scale is a positive number fixed before any mass is published, and records how the scale is fixed
as an open question in L2's §4, beside *"what exactly the graded measure is"*, which is carried UNSETTLED.
- *Towards the ultimate objective:* no loss now; the choice waits until the graded measure is known, which might
  itself fix the scale if it rewards masses and not only winners.
- *Towards the principles:* #5 (gather more facts where they may be scarce). It leaves the audit's *"how its scale is
  fixed"* unanswered in the specification for now.
- *Meta level:* acts on the analysis's own specification.
- *Algorithm:* adds only the requirement that the scale is fixed and declared. The rule for fixing it is still missing.

### 4.3 Recommendation: A

Towards the objective, A gives defined masses now, and B leaves L2-S22's stopping test and L2-S42's cut-off acting on a
number that the build would have to choose. Towards the principles, A uses a published method with one parameter, fitted
apart from the evaluation (#20), and keeps L2-S38's fit unchanged; B is a bounded gap, which the present ambition allows
(the standing file §2 item 19), but here a method is at hand. On the meta level both change one statement. If the
graded measure, once decided, already rewards masses, A's separate fit can be dropped then without changing anything
else [reading].

## 5. Part 3 — what a shortcut must keep, for each published quantity

### 5.1 What follows from the record

**No real choice remains; the wording is put to you to ratify or overrule (D-599)** [reading]. L2 publishes three kinds
of quantity: the committed reading, the masses of whole readings, and the marginals of span-rivals. Part 1 makes the
first a maximum and the other two sums. L2-S36's bound is safe for a maximum and not for a sum, as its own recorded
limit says (§2 item 7). L2-S36's ruling forbids an effort setting from *"quietly"* reducing the readings kept, and
L2-S42 already requires withheld mass to be published. Together these settle Limit 1. The proposed sentence, added
beside L2-S36 in place of the UNSETTLED *Limit 1 — masses*, whose former wording is kept (#12):

> *At the top effort setting, the committed reading is found by the maximum, where a bound that provably cannot discard
> a reading that could win may prune (this statement); the masses and the marginals are found by the sum over every
> admitted whole reading, and no such bound prunes that sum. Below the top setting, a shortcut that leaves readings out
> of the sum is an effort setting (D-035), never a quiet one; the mass it leaves out, or a bound on it, is published
> beside the masses, as L2-S42 publishes withheld mass.*

- *Towards the ultimate objective:* the bound that speeds up finding the winner cannot silently change a published mass.
- *Towards the principles:* #12 (no information loss: a left-out mass is visible); L2-S36's ruling, part (iv); L2-S42.
- *Meta level:* acts on the analysis's own specification.
- *Algorithm:* adds a rule to L2. At the top setting it makes the sum exact, which can cost more than the maximum alone;
  whether that is affordable is OQ-L2-8, which stays a build measurement as the audit says.

## 6. What a ruling here would change, and where

By an edit list at the joint ratification, as for groups A and B and item 9:
- **Part 1:** one sentence added to L2-S35 (with the example of §3.2 in its Defense, marked as hand-declared). **Algorithm:**
  adds the score-to-mass rule. **Documentation:** nothing else.
- **Part 2 (A):** one sentence added to L2-S38 naming the scale and its fit; one sentence added to L2-S35 naming the scale
  as part of the rule. **Algorithm:** adds one fitted parameter. **(B):** one sentence added to L2-S35 requiring the scale
  to be fixed and declared, and one open question added to L2's §4. **Algorithm:** adds the requirement only.
- **Part 3:** the sentence of §5.1 beside L2-S36, replacing *Limit 1 — masses*, the former wording kept. **Algorithm:**
  adds the rule for shortcuts.
- **No reading changes:** no part changes which reading L2 commits to.

## 7. The questions, one per later turn

1. Part 1: ratify the derivation of §3.1 (the score-to-mass rule), or overrule it.
2. Part 2: A or B (§4.2).
3. Part 3: ratify the derivation of §5.1 (what a shortcut must keep), or overrule it.

## 8. What this surface does not do

It decides nothing. It edits no specification, writes no edit list or dispatch, measures nothing, sets no value, and
allocates no decisions-register identity. It does not touch OQ-L2-8, the graded measure, or L2-S40's reliability map.
It did not search the research ledger or the sorting file for rows on this subject; the three papers were read at their
PDFs.

## 9. Item 10's other findings, not taken here

- **Finding 4** (VI and VII in minor, OQ-L3-1; the declared cadence vocabularies, OQ-L3-2; the repeat-junction rule
  beside L2-S46; and the held bass note of L3-S28). What the L3 act touched [checked at the records]: face (e)
  closed point 2 of the Ruling 17 record's list and left point 1, the held bass note, with this review (face (e) record
  lines 50 to 51); surface 11's second part kept OQ-L3-1 open (its record lines 19 and 54). Its homes: L2-S21, L2-S46,
  L3-S2, L3-S17, L3-S28, OQ-L3-1 and OQ-L3-2.
- **Finding 13** (*"A real harmony change can never be missed"*). Its homes: `FRAMEWORK.md`'s L1 charter, IC-L1 S-26
  and L2-S2. Entry 1254 §2 item 2 checked it as a proposal for measurement design, not an error.
- Left to later sittings, on one surface or split by finding.

## 10. The check of this surface, run after writing as a pass of its own

Run after writing, as a pass of its own, for coherence, completeness, correctness and words wider than their ground.
Every passage quoted from a file was matched by a container script against the files cited (the L2 file, the audit
report, entry 1254, the item 9 surface, and the text extracted from the three PDFs); all were found after the
corrections below. Every line range was opened at its file, and every PDF page at the PDF. The example's numbers were
computed by a container script. The wordings this surface proposes are its own and are in no file. Found and corrected
before landing:
- Two quotations from the PDFs carried text-extraction artifacts (a spaced *"Z (x)"*, and a garbled symbol for the
  predicted class). Both are now shortened to the words the extraction gives cleanly, the rest paraphrased.
- The negative log-likelihood fit was placed on Masada and Bunescu's PDF page 4; it is on page 3. Corrected.
- *"how the scale is fixed"* was set as a quotation although it is this surface's own proposed wording. The quotation
  marks are removed.
- Part 1's proposed sentence summed over every reading *"for the loaded music"*, wider than L2-S35's own *"readings of
  the working span"*; now uses L2-S35's words.
None of these is a degradation tell as the ruling of 2026-08-15 lists them. Each is a wording slip, a page slip or an
overstatement caught by the check; none is a summary cited in place of a source, a count never derived, or a claim
revised across messages.
