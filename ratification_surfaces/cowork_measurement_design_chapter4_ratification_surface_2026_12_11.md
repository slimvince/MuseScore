# Ratification surface — chapter 4 of the measurement-design specification (the ceiling: how far two human annotations of the same music agree), 2026-12-11

> **STATUS: RATIFICATION SURFACE; RULED by the user on 2026-12-11: question 1 "A" (12:31), question 2 "B" (12:33),
> question 3 "A" (12:38), question 4 "A" (12:39) (`records/cowork/rulings/cowork_rulings_log.md`); chapter 4 is ratified.**
> Cowork, 2026-12-11 (Stockholm), model `claude-opus-5-5`, the sitting started 12:00 on `records/cowork/progress.md`
> ("Next", item 1 (b)). The chapter ruled on is chapter 4 of
> `cowork_derived_specification_measurement_design_2026_12_09.md`, as corrected after two fresh-reader checks (its
> §C4.6), on disk and not yet in git. M-S34 (what the ceiling is measured on) is already ruled "C" (2026-12-11, 11:30)
> and is not asked again.
>
> **The form.** Question 2 bears on what L2's combination weights will be fitted towards at pivot chords, so it gets
> the full form, and questions 1 and 4 get it too, for one surface in one form. Question 3 changes no algorithm and is
> a choice you have not named, so it gets the short form (the standing file §1 item 22). The questions come in later
> turns, one per turn.
>
> **Labels**, only on claims that carry a decision: [checked] read at the object by this sitting; [relayed] taken from a
> record this sitting did not re-read at its own home; [reading] this sitting's inference, yours to overrule.

## 0. What is being decided, from the beginning

**The phase and the chapter.** The measurement-design phase writes down how the output of the harmonic analysis is
compared with human analyses, one chapter at a time, each ratified before the next rests on it. Chapters 1 to 3 are
ratified. Principle #21 says that the accuracy of a human annotation is itself a measured quantity: how far two people
annotating the same music agree. Every precision target, and every claim that a remaining error cannot be removed, is to
be read against that agreement, called the ceiling. Chapter 4 says how the ceiling is measured and how our analysis's
results are read against it.

**What chapter 4 says, in nine plain sentences** (statements M-S31 to M-S39):
1. The ceiling is measured with exactly the measurement that grades our analysis: one human annotation is graded
   against the other as if it were the analysis, on every axis. There is one exception: inside a pair, another human's
   differing reading does not make a moment "contested" (otherwise each side would be credited with its own reading
   everywhere).
2. A pair counts only if both annotations are human, and every pair is recorded as independent (two annotators who
   worked apart under one standard), unknown, or not independent. The pairs held are: TAVERN (27 Mozart and Beethoven
   variation sets, two independent annotators each, trained in one textbook method); the 100 Bach chorales (*When in
   Rome*'s own analysis against the Bach Chorales Melody-Harmony corpus, BCMH); 17 Mozart sonatas (DCML against
   Tymoczko); 21 Beethoven sonata movements (BPS against DCML). Where the original of a converted file is held, the
   original is graded: BCMH from its own files, the DCML side from the DCML originals.
3. In each pair one side is named in advance as the reference. For the chorales it is *When in Rome*'s own analysis,
   which is also what our analysis is graded against there. The other side is credited only with readings the reference
   records. Every result is published both ways round, because the shares are not symmetric.
4. (Ruled "C".) Each pair has a fixed role: the chorale pair gives the ceiling for the chorales; TAVERN gives true
   annotator agreement on piano music, published on its own; the sonata pairs, set beside TAVERN, size how much lower
   agreement between two traditions is than agreement between two annotators. No result stands in for another.
5. BCMH sits on a simplified, chord-by-chord version of each chorale. Its labels are placed at the same bar and beat in
   the full score, nothing moved; that every label lands on a note of the score is counted on all 100 before any result
   carries weight. How BCMH's own label symbols are read is fixed and stated in advance.
6. Every ceiling result is formed over many pieces, with its uncertainty from resampling whole works and with the spread
   over pieces; it is never taken from one piece. No rule of ours flags or discounts a passage; only an error known for
   certain is corrected in our copy of the corpus file, as you ruled at 10:40 and 10:41.
7. Each result states its conditions beside it: independence, repertoire, conversion, the reduction, the readings fixed.
8. Our analysis is compared with the ceiling piece by piece on the same pieces and credited the same way. Worse than
   the second human, beyond the uncertainty: evidence of our error. Not worse: "not distinguishable from annotator
   disagreement", never "irreducible" (question 3). A ceiling from two traditions supports neither conclusion until the
   stand-in premise recorded in OI-179 is validated.
9. How far two annotators differ in placing a key change, and how often one writes a tonicization where the other
   writes a modulation (handed on by chapter 3), are measured on each pair by chapter 3's own key-change measurement.

**What the two checks changed.** A first fresh reader found 27 points; all were checked at their objects and
corrected (§C4.6). The larger ones: our analysis is now credited exactly as the second human is in the comparison (it
had been credited with either annotator's reading, so an analysis copying BCMH would have scored 100 %); a ceiling from
two traditions supports no verdict until its stand-in premise is validated, as OI-179 already records [checked:
`open_items/OI-179.md` lines 228 to 234]; the TAVERN conversion is recorded as having changed labels and, in four places,
turned an applied chord into a key change, which falls exactly on what sentence 9 measures. A second fresh reader checked
the rewritten passages; its findings were checked and corrected, one not adopted (§C4.6).

### First: what ratifying chapter 4 files as documentation only

Ratifying chapter 4 adds rules for the **measurement**, not for the analysis. As documentation it files the nine
statements; six new rows of terms (one row holds two: "reference side, compared side"); three open questions (OQ-M6: whether, in each two-tradition pair, one annotation was made
with the other in view, one route for the chorales being to ask the PeARL laboratory; OQ-M7: how far *When in Rome*'s
TAVERN conversion departs from the originals; OQ-M8: whether the files headed "Dmitri Tymoczko and his computer" are
human annotations); ten comparison findings against today's measurement and the 2026-08-08 draft (§C4.5), with one new
audit question (A12: whether chapter 2 should name the tests that establish the comparison tool); and the record of the
two checks. None of it changes a running measurement tool, gate or committed reference now.

### Second: what bears on the algorithm

**The currently decided method** is the one the standing file `records/cowork/handoff/cowork_rules_and_plan_in_force.md`
§3 states [checked]: the five specification files (`FRAMEWORK.md`, the L0/L1, L2 and L3 specifications and the
voice-leading axis file) at the blobs of commit `f1787735cb…`. For pivot chords it says: a chord an analyst reads in two
keys at once is published as one span with one key, the other key's reading as a rival with its weight (L2-S19, ruled
2026-10-05) [checked]. Chapter 2 fits L2's combination weights to the acceptable share of the whole label (M-S20 (a),
ratified) [checked].

**Nothing in chapter 4 changes a ratified statement of the analysis's algorithm.** One question reaches the algorithm as
the specification defines it, through the fit: question 2, how a human pivot chord is credited. Question 1 decides which
human marks are pivots, so it carries question 2's effect with it. Questions 3 and 4 change no algorithm.

## 1. Question 1: how RomanText's `||` mark is read (amended M-S3 (e))

**The passage ruled on** (the amended M-S3 (e), its added sentences): *"A RomanText annotation's reading of the sixth and
seventh degrees in minor, and of the `||` mark, is pinned the same way, and where a corpus holds annotations from
several sources (When in Rome does), it is pinned per source, the source being the one M-S9 (d)'s provenance record
names, and checked at that source's files before any measurement. Unless a source's pinned rule says otherwise, `||` is
read by its place in the line: between two numerals with no beat token between them, the second preceded by the new
key's token, it belongs to a pivot (M-S28 (f)); before a beat token, or at the end of a measure's line, it marks a phrase
boundary and changes no label, span or key. At any other place (between two numerals with no key token, or opening a
line before a key token or a numeral), the source's pinned rule states the reading."*

**Documentation or algorithm.** It changes how the human annotation is read; the analysis is unchanged. Because it
decides which human marks are pivots, whatever you rule in question 2 applies at the places it picks out.

**The facts.**
- The RomanText paper of 2019 uses `||` only as a phrase boundary, written before a beat (`m33 V || b2 IV`), also in its
  own chorale example [relayed: checked by the deriving sitting at the paper]. The *When in Rome* guide uses it only for
  pivot chords, in its one example (`m2 I || f: III`) [checked: guide lines 95 and 96]. So the two documents differ.
- *When in Rome* mixes sources inside one corpus, and its chorale files use `||` as a phrase mark at fermatas and write
  pivots as two numerals side by side (`b3 I A: V`), once with `||` between them [relayed: desk simulation §2].
- Across the 1,457 *When in Rome* analysis files: `||` before a beat 1,383 times; at the end of a line 3,230; between two
  numerals with a new key after it 75; between two numerals with no key 3; opening a line before a key or numeral 3;
  before a repeat sign once [checked: `records/cowork/measurement_design_ch4/bar_mark_places_count.py` and its output].
  Neither document shows `||` at the end of a line; reading it there as a phrase end is ours [reading].

### A — amend as derived: pinned per source, with the place rule as the default
- *Towards the ultimate objective (#4):* every chorale `||` gets one meaning, so phrase marks are not read as broken
  pivots and real pivots are found; the measurement of key changes on the chorales is not distorted by notation.
- *Towards the guiding principles:* #16 and #19 (the reading is fixed and checked before any measurement); the default
  covers 4,688 of the 4,695 places, and the 7 left over go to each source's own rule rather than to a guess.
- *Meta level:* acts on the measurement's reading of the ground truth.
- *Cost:* each source's rule is checked at its files once, before the first measurement.

### B — keep the ratified wording: pinned per corpus
- *Towards the ultimate objective (#4):* cannot be applied to *When in Rome*, which holds sources that use `||` in
  different senses; whichever single reading is pinned misreads the other sources' marks.
- *Towards the guiding principles:* breaks #16's demand that the reading be the one actually used, for one source or the
  other.
- *Meta level:* acts on the measurement's reading.
- *Cost:* none now; a misreading inside the main chorale corpus later.

### C — pinned per source, with no default rule in the specification
- *Towards the ultimate objective (#4):* the same result as A once every source's rule is written; nothing is gained in
  accuracy.
- *Towards the guiding principles:* also meets #16 and #19; but the rule that the counts above support is left unstated,
  to be written again per source.
- *Meta level:* acts on the measurement's reading.
- *Cost:* the same rule written out several times.

### Recommendation: A
It is the only option that both works on *When in Rome* and states the rule once. Towards the objective it equals C; it
is better than B, which cannot be applied correctly to the corpus our chorale results come from.

## 2. Question 2: how a human pivot chord is credited (amended M-S28 (f), and how far its widening reaches)

**The passage ruled on** (the amended M-S28 (f)): *"A pivot is one chord written in two keys at once: two numerals with
no beat token between them, the second preceded by the new key's token (`b4 vi C: ii`), with or without `||` between the
two numerals (`I || f: III`) (M-S3 (e)). Both numerals hold the one span of that chord; the second has no onset or
duration of its own. The first is read in the prevailing key and the second in the new key, which holds from the
pivot's span on. The ground-truth change is taken to lie at the pivot's span: a change of the analysis at either edge of
that span, within the tolerance, matches it. On the local-key share (M-S27) the pivot's span is added to the contested
moments of M-S15 (a), a named widening of that list: the acceptable share credits either key. Neither the RomanText
paper nor the When in Rome guide says which key is main, so under M-S15 (d) the measurement names the new key in
advance […]."*

**The open point inside it.** The widening is stated "on the local-key share". Neither the ratified nor the amended
wording says whether it also reaches the **whole label** (key and numeral together), which is what the fit is aimed at.
Example: a human writes a chord as `I` in D major and `V` in G major. Say our analysis keeps D major on that chord and
publishes G major's reading as a rival (L2-S19 lets it publish either key as the principal one). With the widening on the local key only, the key gets credit, but the
whole label is credited only if it matches the main reading, `V` in G; our `I` in D is then a whole-label
disagreement [reading: M-S15 (d) makes the new key main; M-S24 makes the whole label need key and numeral together].

**Documentation or algorithm.** No ratified wording of the analysis changes. Through M-S20 (a), the choice decides what
the fitted weights are pushed towards at pivot chords, so it **bears on the algorithm as the specification defines it**.

### A — amend as derived; the widening stays on the local-key share
- *Towards the ultimate objective (#4):* the fit is pushed to change key on the pivot chord itself, because the
  measurement chose the new key as main. Neither document says which key is main, so the push comes from our choice,
  not from the music or the annotator.
- *Towards the guiding principles:* the narrowest widening of M-S15; but it leaves L2-S19's two rival readings unequally
  credited at the very place L2-S19 was ruled to carry both.
- *Meta level:* acts on the measurement and, through M-S20, on the fit.
- *Cost:* none beyond A of question 1.

### B — amend, and the widening reaches the whole label: either of the two written readings is credited
- *Towards the ultimate objective (#4):* the fit is not pushed towards either key at a pivot; the analysis's choice
  between its two rivals stays a matter of the music's evidence, as L2-S19 intends. The strict share still grades
  against the main reading, so how often our choice matches it stays visible.
- *Towards the guiding principles:* credits only readings the human wrote (both numerals are in the annotation); #12
  (strict and acceptable published side by side); the same kind of crediting you ruled for the cadential six-four in
  chapter 3's question 1 ("A") [reading: the cases are alike in that the annotation or its theory holds two readings of
  one chord].
- *Meta level:* acts on the measurement and, through M-S20, on the fit.
- *Cost:* one sentence in M-S28 (f) saying the widening applies on every share the two readings differ on, the whole
  label included.

### C — keep the ratified wording; side-by-side pivots are not recognised
- *Towards the ultimate objective (#4):* the chorale files' side-by-side pivots would be read the way music21 reads them,
  with the key change one chord later and no credit for either key at the pivot; the fit would be pushed to change key
  after the pivot, against what the analyst wrote [reading: the ratified wording does not say how the side-by-side form
  is read; music21 is the reader the deriving sitting checked].
- *Towards the guiding principles:* breaks #16 (the reading would not be the one the annotation uses).
- *Meta level:* acts on the measurement and the fit.
- *Cost:* none now.

### Recommendation: B
It is the only alternative under which the fit is not pushed by a convention that neither document fixes. It credits
nothing the annotator did not write, it keeps L2-S19's two rivals on equal terms where the human wrote both, and it
matches your earlier ruling on the cadential six-four.

## 3. Question 3: whether a residual can ever be called "irreducible" (M-S38 (c)), short form

**What is asked.** Principle #21 and M-S10 expect "irreducible residual" verdicts to be read against the measured
ceiling. M-S38 (c) never draws that verdict from agreement with one annotator: a residual inside the ceiling is called
"not distinguishable from annotator disagreement", because a second human's agreement does not show what is right
(M-S2). That narrows what #21 expects. No algorithm changes. In practice nothing differs now: under ruling "C" the only
true annotator ceiling is TAVERN, on other music, and two-tradition ceilings support no verdict until validated
(sentence 8).

- **A — narrow as derived.** Objective: no error of ours is set aside as unremovable on the strength of one other
  reader, the risk OI-179 records [relayed]. Principles: M-S2; declared openly as a narrowing. Meta level: wording of
  how results are read.
- **B — allow "irreducible" against a true annotator ceiling on the same music.** Objective: allows work on a residual
  to stop once it is inside two independent annotators' disagreement, which can stop work on error that is ours.
  Principles: the closest to #21's text. Meta level: wording of how results are read.

**Recommendation: A.** It keeps every residual open to improvement, which is what the prime objective asks, and loses
nothing now, since no ceiling held could support B's verdict on the chorales.

## 4. Question 4: ratify chapter 4

**What is ratified.** Chapter 4 as corrected (its §C4.6), with questions 1 to 3 as you rule them, and the two wordings
that follow from questions 1 and 2: §0's row *pivot* ("A chord the annotation writes in two keys at once: in RomanText
two numerals with no beat token between them (statement M-S28 (f))") and the last sentence of M-S30 (a) ("…follows the
same rule once `||` is read as M-S3 (e) pins it"). Neither of the two changes an algorithm.

**No choice is put on these, because the record settles them** [reading, yours to overrule]: the chorales' reference
side is *When in Rome*'s own analysis (M-S33 (a)), since it sits on the full score our analysis is graded on, while BCMH
sits on a reduction that needs alignment; and a two-tradition ceiling supports no verdict before validation (M-S38 (e)),
which is OI-179's recorded premise, not a new rule.

**Carried, not decided here:** the words *figure* and *interval* in their non-musical sense, which chapters 1 to 4 share
(the whole-file reserved-word finding); the audit questions A9 to A12; OQ-M6 to OQ-M8.

### A — ratify chapter 4 as corrected, with questions 1 to 3 as ruled
- *Towards the ultimate objective (#4):* chapter 5 (elaborations, cadences, phrases) can be derived on a fixed ceiling
  design; no measurement runs until the phase is done.
- *Towards the guiding principles:* #21 gets a design; the two readers' checks are recorded (#19).
- *Meta level:* closes a design step.
- *Cost:* none now.

### B — ratify with named statements held back
- *Towards the ultimate objective (#4):* chapter 5 can still start; whatever is held back stays open.
- *Towards the guiding principles:* as A for the rest.
- *Meta level:* closes most of the step.
- *Cost:* a later sitting for what is held back.

### C — do not ratify; chapter 4 goes back for re-derivation
- *Towards the ultimate objective (#4):* delays chapter 5.
- *Towards the guiding principles:* only if a statement is found unsound.
- *Meta level:* reopens the step.
- *Cost:* at least one sitting.

### Recommendation: A
Both checks are done and their findings dealt with at the objects; nothing found calls for holding a statement back.

## 5. What this surface does NOT do

It changes no specification of the analysis, no running measurement tool, gate or committed reference. It does not
reopen M-S34 or the rulings of 10:40 and 10:41. Nothing here is landed in git; chapter 4's files land with the landing
at the end of chapter 4.
