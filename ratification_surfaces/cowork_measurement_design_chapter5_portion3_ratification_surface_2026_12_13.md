# Ratification surface — chapter 5 of the measurement-design specification, its third portion (the harmonic rhythm, and the calibration of the published uncertainty), with the flag on how positions are matched, 2026-12-13

> **STATUS: RATIFICATION SURFACE; RULED 2026-12-13, 13:15 (THE RULINGS LOG): QUESTION 1 "A2", QUESTIONS 2 TO 5 "B",
> QUESTION 6 "A", THE PORTION RATIFIED; THE USER ANSWERED ALL SIX IN ONE MESSAGE.** *Former wording, kept:* "NOTHING
> RULED." Cowork, 2026-12-13 (Stockholm), model `claude-opus-5-5`, the
> session started 12:49 on `records/cowork/progress.md` ("Next", item 1). What is ruled on is §C5.19 to §C5.24 of
> `cowork_derived_specification_measurement_design_2026_12_09.md` as it stands on disk at blob `12ca5bf4bb…` (a *blob*
> is git's fingerprint of a file's exact content), not yet in git [checked: `git hash-object` on the device]. This
> session changed nothing in that file. The L3 text quoted is `cowork_derived_specification_l3_2026_11_08.md` at blob
> `6b1d31e333…`, the same on disk and at commit `38b4829e8b` [checked: git object query]. A fresh reader checked the
> first draft; its 35 findings are recorded word for word, each with what was done, in
> `records/cowork/measurement_design_ch5/portion3_surface_reader_findings_2026_12_13.md`.
>
> **Three kinds of change, named so that no word carries two senses.** *Documentation only*: wording that changes no
> rule. *A rule of the measurement*: a change to how the analysis's output is graded. *An algorithm of the analysis*: a
> change to what the analysis computes or publishes, as its specification defines it.
>
> **The form.** Six questions. None changes an algorithm of the analysis. Questions 1 to 5 change rules of the
> measurement (question 5 in one of its alternatives only); questions 1, 2 and 4 bear on which fitted weights the
> analysis adopts, through values that can stop a fit. They come in later turns, one per turn, after you have read
> this. Each gives every alternative with its weight towards the ultimate objective (maximum-precision inference, #4),
> towards the guiding principles, and its meta level, and a recommendation.
>
> **Labels**, only on claims that carry a decision: [checked] read at the object by this session; [relayed] taken from
> a record this session did not re-read at its own home; [reading] this session's inference, yours to overrule.
>
> **Principles named below** (`CLAUDE.md`): #1 build only on established fact and published theory; #5 gather facts
> when unsure whether they are scarce; #6 one implementation per concern, no duplication; #10 (b) keep the specification
> correct and complete enough that code can be compared against it; #12 no information loss; #14 every change ratified
> as one step; #15 verify the full output, not one figure; #16 every measurement pinned and reproducible; #18 to #20 no
> unchecked premise, no unestablished measuring tool or gate, no value graded on data that helped fit it; #24 every
> figure with its uncertainty.

## 0. What is being decided, from the beginning

**The phase and the chapter.** The measurement-design phase writes down how the analysis's output is compared with human
analyses, one chapter at a time, each ratified before the next rests on it. Chapters 1 to 4 are ratified: what counts as
ground truth, the common rules, chord root, Roman numeral and key, and the ceiling (how far two human annotations of the
same music agree). Chapter 5 grades the other facts the analysis publishes, in three portions. You ratified the first
two on 2026-12-11. This surface covers the third. Six fresh readers checked it in turn, and at 09:21 today you ruled
that no seventh is needed.

**The decided method this portion grades, unchanged by anything below** (the standing file
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` §3 [checked]): the five specification files at the blobs of
commit `f1787735cb…`, the L3 file since at blob `6b1d31e333…` (your rulings of 2026-12-11 on the phrase end and of
2026-12-12, 17:45 on the DCML cadence vocabulary entered), read with the measurement rulings named there. For this
portion's two facts, L3 publishes the harmonic rhythm per bar and per phrase unit (a phrase or a stretch between
phrases, as L3 divides the music) as a list of L2's changes of chord or key. Each change carries the kinds of change
across it and how strong a beat it falls on (L3-S30), and the expected number of changes per bar is published as its
uncertainty (L3-S31). Every published fact carries a *mass*, the model's own weight for it. A mass is not calibrated,
may be compared only within one working span's publication, and is never read as a frequency of being right (L2-S40,
L3-S32).

**Words used below, in plain terms.**
- *L1, L2, L3.* Layers of the analysis. L1 reads the notes and the notated meter; L2 decides the harmonic spans
  (stretches of one chord in one key) with their keys and chords; L3 decides phrases, cadences and sections, and
  publishes the harmonic rhythm read off L2.
- *Working span.* The stretch of music the analysis reads at once.
- *Rival, mass, marginal mass.* Beside its main (principal) reading the analysis publishes alternative readings, each
  with a mass. A *span-rival* is one reading of one span. An L3 reading has two masses: one assuming L2's main reading,
  and its *marginal mass*, averaged over L2's published readings. The *unaccounted remainder* is the mass the published
  readings do not cover. A *value mass* is formed by the measurement, not published by L2: at one moment, on one axis
  (the root, say), the summed mass of the span-rivals there that give that value.
- *Ground truth.* The human annotation. *DCML* is a published annotation standard, with phrase marks (`{` begins a
  phrase, `}` ends one) and cadence labels; *RomanText* is a plain-text format whose files mark phrase boundaries with
  `||`. A *no-harmony label* is the annotator saying there is no chord here (DCML `@none`, RomanText `NC`). A *silent
  span* is a span of L2's marked as having no chord (L2-S44).
- *Strict and acceptable crediting; contested music.* Where an annotator records an alternative reading, *strict*
  credits only the main reading and *acceptable* credits either (ratified M-S15). Music where the recorded readings give
  more than one value is *contested*; the rest *uncontested*.
- *Harmonic-rhythm boundary.* A point where the chord or key changes. Each carries its *kinds of change*: which of key,
  applied target, root, quality and inversion changed across it.
- *The four harmonic-rhythm values* (M-S53): the *boundary ratio* (the analysis's number of boundaries over the
  annotation's); the *bar-count share* (the share of the music, by notated duration, in bars where both have the same
  number of boundaries); and two *overlaps*, comparing how long the stretches between boundaries are and how strong a
  beat the boundaries fall on.
- *Calibration values* (M-S54 to M-S58): whether masses behave like frequencies of being right. A *reliability table*
  sorts the music by mass into bins and sets each bin's mean mass against how often it agrees with the annotation; the
  *calibration gap* sums the differences; the *log score* averages the logarithm of the mass given to the annotation's
  value. The *coverage curve* (M-S57 (a), there called *agreement at coverage*) sorts the music by mass, highest first,
  and gives the agreement over the top 10 %, 20 % and so on: it grades whether masses rank right moments above wrong
  ones. *Rival recall* grades whether the rivals hold the annotator's reading where the main reading misses it.
- *Stopping a fit.* When L2's weights are fitted, a fit that raises its own objective while another graded value falls
  by more than its uncertainty is a stop, and the fitted values are not adopted (ratified M-S20 (b), which names the
  chapter 2 values and modulation correctness). Chapter 5's banner (its status note at the head of the chapter)
  widened this, with the first portion, to every *agreement value* of chapter 5 that carries an uncertainty range; the
  second portion read the widening as reaching L2's fitted weights (M-S51 (b)).
- *The divisor.* One fitted number in L2's rule that turns scores into masses.
- *Ceiling pairs.* Pieces held with two human annotations; one is set in the analysis's place to measure how far humans
  differ (chapter 4).
- *Matching within a tolerance.* For phrase ends, cadences and key changes, each of the analysis's positions is paired
  with at most one of the annotator's if it lies close enough (exactly, within a beat, within a bar); for section starts
  the tolerances are inside the bar named, within one bar and within three bars, counted in bar lines (M-S50 (c)).
  Pairs are hits; the rest are missed or false positions.
- *Academia, Batch 35.* Academia is the outside research assistant whose deliveries are routed into
  `reading_pass/research_sorting.md` in numbered batches; Batch 35 routed today's first part.

**What the third portion says, in six plain sentences** (statements M-S52 to M-S59):
1. The annotation's harmonic rhythm is read off its labels by the same definitions L3 uses for the analysis (M-S52).
2. The two are compared by the four values above, always published beside chapter 2's measures of where boundaries are
   placed and never instead of them (M-S53).
3. The calibration check works on value masses at each moment and axis, without filling in or rescaling anything the
   analysis withheld (M-S54), in a published reliability table with a calibration gap and a log score (M-S55).
4. Where the annotation records two readings, every calibration value is formed under strict and acceptable crediting,
   and on contested and uncontested music apart (M-S56); masses are also graded as a ranking (the coverage curve), and
   rivals by rival recall (M-S57).
5. Phrase ends and cadences are checked by the second portion's matching, binned by their mass (the *matched-event
   table*); and L3's expected counts of boundaries are set against the annotation's counts (M-S58).
6. All of it is graded on test pieces only; a future *reliability map* (a fitted function turning masses into
   probabilities, which L2-S40 provides for) is itself a fitted value; the harmonic rhythm has a measurable ceiling on
   the pairs; no ceiling for the calibration values is formed from the annotations searched so far (M-S59).

**What is documentation and what is a rule.** The portion's statements are rules of the measurement; they change no
algorithm of the analysis and no ratified statement of it. They reach the method in one way: some of their values can
stop the adoption of fitted weights (questions 1, 2 and 4). A reliability map, if one is ever fitted, would be fitted
only by an L2 ruling, not here. Nothing changes a running measurement tool, gate or committed reference now.

**Points that need no question now: answered by the record or the principles, or carried with the reason given.**
§C5.24 and the progress file send these to this surface. For each I give my judgment and its basis. Question 6 names
every one, so you can overrule any of them there or before.
- **Choice (2): who computes how strong a beat each of the annotation's boundaries falls on** (its metric strength
  class). The derived way: the measurement computes it from the score's notated time signatures and bar lines, by the
  one rule the specification defines (S-35), with a measurement tool established before it is trusted (#19), by a
  check against positions read by hand or by a derivation. M-S52 (e) names two other ways [checked: lines 4304 to
  4307]. (i) L1 publishes the class at any position the measurement asks for. That would change what L1 publishes, an
  algorithm change, and it would put the analysis's own output on the annotation's side. Convention 1 (iii) bars that:
  *"no self-annotation ever enters a measurement — our own outputs … are regression pins … never a standard of
  correctness"* [checked: `docs/rules/gate_and_preset_policy.md` lines 187 to 189]. An error in L1's reading of the
  meter would then stand on both sides and cancel out, unseen; the same holds if the measurement called L1's code as a
  library [reading]. (ii) The measurement recomputes both sides. That grades its own reading instead of what L3
  publishes (#15). Narrowing the convention would gain one fewer implementation and nothing for inference [reading], so
  under your ruling of 2026-10-07 the convention holds. The derived way's cost is a named departure from #6: one rule,
  implemented twice (in L1 and in the measurement tool), with a direct check of the two at the analysis's boundary
  positions (M-S52 (e)). Ratifying the portion ratifies that departure, bounded to this rule.
- **OQ-M20: which crediting a reliability map would be fitted to, and where the claim that masses are frequencies is
  read.** The specification marks it yours to rule (M-S56 (e), (f); OQ-M20) [checked: lines 4605 to 4610 and 4903 to
  4906]. The derived answer is the acceptable crediting, with the claim read on uncontested music first, and the
  principles point the same way [reading]. Acceptable crediting is ratified (M-S15), and L2's weights and divisor are
  fitted crediting every recorded reading (M-S20 (a); the entry beside L2-S38) [relayed: that entry through M-S55's
  defense]. So a map fitted to strict crediting would pull against them. Fitting to a spread of annotators' readings is
  not available: the DCML standard, as read, lets no annotator write shares, and the other held formats were not
  searched (M-S56 (d)). Reading the claim on uncontested music first follows by arithmetic: on contested music, a mass
  divided between two recorded readings looks too low under either crediting (M-S56 (e)). No algorithm changes until a
  map is fitted. Ratified as derived unless you say otherwise.
- **Choice (3), OQ-M25: whether a second form of event reliability is published beside the matched-event table.**
  Duc's fraction form comes from weather forecasting. It sets the average mass of an event over a window of positions
  against the share of those positions where the annotation has one. I recommend not taking it now and keeping the
  question open [reading]. The table it would stand beside is provisional until L3's fit exists (M-S58 (g)). The
  matched table already uses the one matching procedure (#6). The fraction form can be formed later from the same
  published masses, so waiting loses nothing.
- **OQ-M21: on which pieces, in which form, and on which quantity a reliability map is fitted.** The specification
  calls it *"An L2 question for the user"* [checked: line 4915]. I judge it not ripe [reading]. No map is fitted in this
  phase, the form is a measured question (#18 to #20), and the quantity (a span-rival's mass, which L2 publishes, or a
  value mass, which only the measurement forms) is an L2 design question. Carried open. No statement of this portion
  waits on its answer [reading: M-S59 (a) leaves all three points unruled and builds nothing on them].
- **OQ-M26 and OQ-M27: three gaps in L3's text.** (1) Whether L3 publishes an unaccounted remainder for a rival's mass
  assuming L2's main reading, or only for its marginal mass. L3-S35's statement names the remainder with the marginal;
  the ruling beside it can be read as covering both [checked: L3 file lines 1456 to 1461 and 1483]. (2) Which mass the
  *continuo-grain figure* carries (L3's second figured bass, read note by note off L1 rather than off a span). L3-S32
  requires one, and neither L3-S28 nor L3-S34 states it. (3) Which kinds of change L3 publishes at a boundary where a
  silent span begins or ends. Each may need an L3 act (a change to what L3 publishes, with its own wordings); one
  answer to (1), that the ruling beside L3-S35 already covers both masses, would be documentation only. The measurement
  copes with each gap now: it forms both masses and says which reading it used (M-S58 (a)), forms no table for the
  continuo-grain figure (M-S54 (d)), and reads no kind of change at a silent span's edge (M-S52 (b)). Each is a gap in
  a ratified specification, so each is worth fixing (#10 (b)). I recommend carrying them as owed, to be taken together
  with their own surface, rather than deciding them here [reading]. You did decide an L3 question on the second
  portion's surface (OQ-M13), so deciding them now is possible. Their wordings would have to be derived and checked
  first.

## 1. Question 1: how positions are matched within a tolerance (weighed first)

**Which kind of change?** A rule of the measurement. It amends chapter 3's M-S28 (b), ratified with chapter 3 on
2026-12-09, 21:59 [checked: the rulings log's entry of that time]. Through M-S28 (b), it reaches the matching of
phrase ends and beginnings (M-S47 (c)), cadences (M-S48 (c)), section starts (M-S50 (c)) and this portion's
matched-event table (M-S58). No algorithm of the analysis changes. The matched key-change values can stop a fit through
ratified M-S20 (b) itself (modulation correctness), and the matched phrase, cadence and section values through the
widening (M-S51 (b)). M-S58's matched shares are cells of a table and stop nothing (M-S59 (b)). The rule adds nothing
to what the fit aims at. No figure changes, since no measurement has yet run under this rule [reading: the measuring
tools this specification defines are not yet built; today's tools grade the earlier pipeline by rules of their own
(§C5.22)].

**The facts.** M-S28 (b) matches each change of either side to at most one of the other, *"nearest first in notated
time, within the tolerance"* [checked: line 1402]. The words name an order of taking pairs, but they do not say whether
the number of pairs is made as large as it can be. Academia's constructed cadence fixtures contain a case built on that
difference [relayed: Batch 35's cadence row, point (a), whose reading it is]: reference events at quarter notes 8 and
9, predicted events at 7.5 and 8.25, tolerance one quarter note. Taking the nearest pair first pairs 8 with 8.25 (0.25
apart). Then 9 has nothing within reach (7.5 is 1.5 away), so there is one hit, with precision and recall one half.
Pairing so that as many pairs as possible are made pairs 8 with 7.5 and 9 with 8.25 (0.5 and 0.75 apart). That gives
two hits, with precision and recall one [checked: the arithmetic]. How often such passages occur in the held corpora
was not counted. They need two marks of one kind closer than twice the tolerance, so they are likelier at one bar than
at one beat [relayed: Batch 35].

A second effect, for key changes, which the reader of this surface found. M-S28 (b) counts a pair as a hit only if both
sides arrive at the same key; a pair at different keys is *right place, wrong key*. Take references at 8 (to C) and 9
(to G), and the analysis's changes at 8.4 (to G) and 8.6 (to C), tolerance 1. Both pairings make two pairs. The smaller
summed distance pairs 8 with 8.4 and 9 with 8.6 (0.4 and 0.4), giving no hits. The other pairs 8 with 8.6 and 9 with
8.4 (0.6 and 0.6), giving two hits [checked: the arithmetic]. Nearest-first gives the first pairing too.

The published practice. `mir_eval` is the music-information-retrieval evaluation library Academia's package cites.
It documents its event matching as seeking *"the largest set of correspondences"* within the window, for precision and
recall of beats, onsets and segment boundaries. The saved copy of its segment module that Batch 35 read says each
boundary is matched once *"by computing the size of a maximal matching"* [relayed: Batch 35, at
`q3-mir_eval-8622613-segment.py` lines 168 to 171]. Its notes on music transcription say it *"uses bipartite graph
matching to find the optimal pairing"* of notes, while the MIREX evaluation scripts (the yearly evaluation campaign of
that field) use a greedy matching that *"can produce sub-optimal note matching"*; there, a note pair counts only if the
pitches also match [checked: the current online documentation of `mir_eval.util.match_events` and of
`mir_eval.transcription`, as returned by this session's web tools; revision not stated there; the routine itself was
not read at the revision Academia cites].

### A — make the number of pairs as large as possible, by place

The new first sentence of M-S28 (b), its former wording kept in the file's usual form:

> *"Each change of either side is matched to at most one change of the other, within the tolerance. Of all the
> matchings that meet this, the one taken has the largest number of matched pairs; among those, the smallest sum of the
> distances between the two changes of each pair, each distance as the statement that uses this matching defines it;
> and a tie that remains is broken by an order fixed in advance and pinned with the measurement tool (#16)."*

The rest of M-S28 (b) stays: keys are judged on the pairs the matching makes. Follow-on rewordings: M-S47 (c) and
M-S50 (c) say *"by M-S28 (b)'s matching"* where they now say *"nearest first"*. In M-S47 (b), a RomanText `||` is one
annotated position in that matching. Its distance is measured to the analysis's phrase end at the last chord before it
or to the phrase beginning at the first chord after it. Where the matching leaves a tie between the two, the phrase end
is taken, as now. Any other place that describes this matching as *"nearest first"* is reworded the same way.
- *Towards the objective:* the number of matched pairs no longer depends on the order in which pairs are taken. In the
  key-change example it still gives no hits where two are possible.
- *Towards the principles:* #1 (the published practice above); #10 (b) (one reading of the words); #16 (the remaining
  tie pinned); #6 (one procedure for every matched value and M-S58's table).
- *Meta level:* a rule of the measurement; amends one ratified statement, with follow-on rewordings.

### A2 — as A, and for key changes the most hits before the smallest distance (proposed)

As A, with one more step for M-S28's own key changes only. Among the matchings with the largest number of pairs, the
one taken has the largest number of hits (pairs arriving at the same key), and only then the smallest summed distance.
For phrases, section starts and cadence places nothing changes from A: M-S48 grades the cadence's place whatever its
type, and the type only over the pairs the place makes. The new text of M-S28 (b)'s first sentence is A's, with
*"among those, the largest number of hits; among those, the smallest sum …"*.
- *Towards the objective:* the analysis is credited with every correct key change that some one-to-one pairing within
  the tolerance allows. Neither the order of taking pairs nor an accident of distance can hide a hit. This is how the
  transcription practice above treats pitch.
- *Towards the principles:* #1, #10 (b), #16 and #6 as A; the extra step is stated in the one statement whose values it
  affects. *Right place, wrong key* is still counted apart, so nothing is hidden (#12).
- *Meta level:* a rule of the measurement; as A.

### B — keep nearest-first, and say so exactly

M-S28 (b) reworded so that the closest remaining pair within the tolerance is taken first, repeatedly, with ties broken
by a pinned order.
- *Towards the objective:* in the first example it counts one hit where a one-to-one pairing allows two, so the matched
  values partly reflect the procedure. It is a greedy form of the kind the `mir_eval` notes contrast with their own.
- *Towards the principles:* meets #10 (b) and #16, and keeps the ratified words most literally; it conflicts with #1,
  since the published practice is the other.
- *Meta level:* a rule of the measurement; a rewording of one ratified statement.

### C — count first how often the two differ, and decide afterwards

A script over the held annotations counts marks of one kind closer than twice each tolerance.
- *Towards the objective:* it sizes the stake, but the wording must be fixed either way (#10 (b)). The analysis's own
  positions, the other half of each pair, do not exist yet, so the count would be an upper bound only.
- *Towards the principles:* #5; but the direction is already set by the published practice.
- *Meta level:* a Claude Code run for a fact that does not change the decision.

### D — publish the values under two matchings

- *Towards the objective:* shows the difference, but one of the two must still be named as the one that can stop a
  fit.
- *Towards the principles:* conflicts with #6 (two procedures for one value).
- *Meta level:* a rule of the measurement; doubles every matched value.

### Recommendation: A2

A2 makes the matched values depend on where and what the analysis decided, not on the order of pairing or on
distances that do not matter once both pairs are within the tolerance. It follows the published practice and fixes
the ambiguity at one rule, with its follow-on rewordings. My confidence in A2 over A is moderate. A's case is that the
matching stays the same procedure everywhere, by place alone. A2's step is confined to one statement and changes no
other statement's values.

## 2. Question 2: no-harmony stretches in the harmonic rhythm (choice (4), M-S52 (d))

**Which kind of change?** A rule of the measurement, for M-S53's four values and M-S58 (h)'s expected counts; one way
departs from a ratified rule (M-S16 (a)). No algorithm of the analysis changes. It bears on a value that can stop a
fit, the bar-count share.

**The facts.** Ratified M-S16 (a) keeps a span the annotation marks as having no harmony in the graded duration; the
analysis agrees there only where it publishes no chord. It adds: *"Under the decided method a chord is always published
over sounding music … so over a sounding no-harmony span the analysis disagrees by construction; that is reported, not
removed"*. The duration and the agreement over such spans are published as a class of their own, and its falsifier is
*"A no-harmony span left out of the graded duration"* [checked: lines 795 to 800 and 826]. M-S52 (d) gives the harmonic
rhythm two ways [checked: lines 4240 to 4277]. How much music the held annotations mark as no-harmony was not counted
here.

### A — keep M-S16 (a)'s treatment (way (A))

The stretch stays in the counted duration. At a stretch's edges the annotation has a sixth kind of change, *no
harmony*, and its other five kinds are not read there; the analysis's boundaries at those edges keep theirs, except at
a silent span's edge. The analysis's changes of harmony inside the stretch count as extra boundaries, and a chord
carried through counts as missing boundaries at the edges. What it gives up, by M-S52 (d)'s own account [checked: lines
4258 to 4259]: a change of key or chord across a no-harmony stretch is counted per kind on the analysis's side only,
and a change across a silent span on the annotation's side only.
- *Towards the objective:* the harmonic-rhythm values then mix two things. One is how often the analysis changes
  harmony where the annotator writes harmonies. The other is how it behaves over music the annotator says has none,
  part of which is a disagreement by construction. The boundary ratio, meant to say "the analysis changes harmony more
  often than the annotator", would carry the second as well.
- *Towards the principles:* keeps ratified M-S16 (a), with no departure. It conflicts with #10 in this way: it needs
  edge rules of its own (the sixth kind, the withholding at a stretch's edges). Four of the later readers' findings
  against rules the corrections had derived stood in those rules, among them the two the record says carried real
  weight (the fourth reader's finding 2, the fifth's 1, the sixth's 1 and 2) [relayed: §C5.24]. Their last correction
  was checked by the correcting sitting only.
- *Meta level:* a rule of the measurement.

### B — leave the stretch out of the harmonic-rhythm values (way (B))

On both sides, the stretch is out of every value of M-S53 and of M-S58 (h). Its edges are not boundaries, the
analysis's boundaries inside it and at its edges are not counted, and a bar holding any part of it is not a counted bar.
Its duration is published beside the values.
- *Towards the objective:* each value measures one thing: the rate and placement of change between harmonies the
  annotator writes. The analysis's behaviour over no-harmony music is still graded elsewhere: on the chord axes, as
  M-S16 (a)'s own class, and in chapter 2's measures of where boundaries are placed [reading].
- *Towards the principles:* a named departure from ratified M-S16 (a), for these values only, with its reason (the
  harmonic rhythm is a rate of change between harmonies, and the annotation writes none there). Nothing is lost from
  view (#12), since M-S16 (a)'s class is published. It removes way (A)'s own edge rules (#10).
- *Meta level:* a rule of the measurement; the departure is recorded at M-S52 (d).

On either way, the rule for the analysis's own silent spans stands (M-S52 (b)): at their edges no kind of change is
read on the analysis's side until OQ-M27 is answered.

### Recommendation: B

It keeps the harmonic-rhythm values about harmonic rhythm. It takes the no-harmony behaviour out of values where it
would be one more grading of what the chord axes and chapter 2 already grade. It drops the edge rules at which four of
the later findings stood. The departure is narrow and named. My confidence is moderate: A's case is that it needs no
departure from a ratified rule. If you choose B, its words are already in the file. Way (A)'s text and the clauses that
apply only under it are removed, former wordings kept.

## 3. Question 3: unreadable labels on the ceiling pairs (choice (5), M-S59 (c))

**Which kind of change?** A rule of the measurement, for the harmonic-rhythm values formed on the ceiling pairs. Two of
the ways depart from ratified M-S33 (c). No algorithm of the analysis changes. None of these values can stop a fit: the
ceiling is read against the analysis's figure and gates nothing (M-S38).

**The facts.** On a pair, one human annotation stands in the analysis's place. Ratified M-S33 (c) is asymmetric there:
a label the measurement cannot read is left out on the reference side and counted as a disagreement on the compared
side. That is M-S16 (d)'s rule, whose reason is that an analysis could otherwise raise its figure by emitting
unreadable labels [checked: lines 1806 to 1807, 807 to 810 and 821 to 822]. For the bar-count share there is a counting
form of "disagreement": a bar holding such a label counts as a bar where the numbers differ. For the boundary ratio
and the two overlaps none is stated. Ratified M-S38 (a) reads the analysis's figure and the ceiling's on the same
pieces, with the same reference side and the same crediting [checked: lines 1922 to 1924]. How many unreadable labels
the pairs hold was not counted here.

### A — keep M-S33 (c)'s asymmetry

- *Towards the objective:* the analysis's figure and the ceiling's stand on one counted duration.
- *Towards the principles:* no departure. But for three of the four values a form of "disagreement" would still have to
  be invented, with no published basis (#1), and M-S16 (d)'s reason does not reach a human annotation [reading].
- *Meta level:* a rule of the measurement; incomplete as it stands.

### B — the symmetric rule, as derived

On the pairs, a label of either side that the measurement cannot read is treated by M-S52 (a)'s rule. It is left out
where it can be read on no value, and read on its readable kinds of change where it can be read on some. The cost,
named in M-S59 (c): on a paired piece the ceiling's figure then leaves out music, or kinds of change, that the
analysis's figure on the same piece keeps, so the paired difference of M-S38 (a) partly reflects that. M-S52 (a)
publishes the number of such label starts left out, the bars that hold their edges, and their duration with its cause,
so the size of the cost is visible.
- *Towards the objective:* nothing invented; the cost is published, and on human annotations probably small [reading:
  not counted].
- *Towards the principles:* a named departure from ratified M-S33 (c), for these values on the pairs only. It was
  written by the fourth correction and checked by the fifth and sixth readers; the sixth correction's change to its
  cost was checked by the correcting sitting only.
- *Meta level:* a rule of the measurement.

### C — the symmetric rule, and the analysis's figure on a paired piece formed on the ceiling's basis

As B, and on a paired piece the analysis's figure set against the ceiling leaves out the same music and the same kinds
of change, in the same bars (the remedy M-S59 (c) names and does not adopt).
- *Towards the objective:* would remove the cost as M-S59 (c) describes it.
- *Towards the principles:* departs from M-S33 (c) as B does, and adds a rule on the analysis's figure of the kind the
  readers found hardest to word. Its exact words are not written; they would be written and checked before an edit
  list.
- *Meta level:* a rule of the measurement; one more derived rule.

### Recommendation: B

It needs no invented form of disagreement. It was checked by readers, except for the sixth correction's change, and
its cost shows in published counts. If those counts show the cost to be material, C can be taken up then, on the
evidence (#5).

## 4. Question 4: which of this portion's values can stop the adoption of fitted values (choice (1), with OQ-M23)

**Which kind of change?** A rule of the measurement. No algorithm of the analysis changes, and nothing is added to what
L2's fit aims at. The answer decides which values can stop the adoption of a fitted set of weights (and, in one
alternative, of the divisor). So it bears on which weights the decided method adopts.

**The facts.** As derived (M-S59 (b)) [reading, there], two values of this portion pass the widening's test,
*agreement value*: the bar-count share, and the coverage curve at each declared coverage. Both carry an uncertainty
range, so both would stop the adoption of L2's fitted weights if they fell beyond it. Everything else is reported and
stops nothing: the boundary ratio, the overlaps, the calibration gaps, log scores, rival recall and the tables. OQ-M23
asks whether some of those should stop a fit too. Three facts bear on the curve:
- It sorts moments from many working spans and pieces by their masses. The decided method does not claim that masses
  can be compared across working spans: they may be compared *"within one working span's publication"* only (L2-S40)
  [relayed: as quoted at §C5.19]. The portion itself marks that comparison untested (M-S57's premise; OQ-M22).
- Each declared coverage, axis, corpus and class becomes a separate value that can stop a fit, so with many of them
  one can fall by chance.
- The divisor changes masses but never which reading is principal, so it can move the curve but not the bar-count
  share [reading: the principal reading is the best-scored one, and dividing scores by one positive number keeps their
  order]. The banner says a fall *"stops the adoption of fitted values"*, while M-S51 (b) read the same widening as
  reaching *"L2's fitted weights"* [checked: lines 2267 and 3843 to 3844].

### A — as derived: the bar-count share and every point of the curve stop the adoption of L2's fitted weights

OQ-M23 answered "no": no value that is not an agreement value stops a fit.
- *Towards the objective:* a fit that worsens how masses rank right moments above wrong ones would be stopped.
- *Towards the principles:* follows the ratified words of the widening. It conflicts with #19: a gate is trusted only
  once established, and this one rests on comparing masses across working spans, which is untested and which L2-S40
  does not license. Many stop values invite stops by chance, which conflicts with #24's rule that a difference within
  the noise is no finding.
- *Meta level:* bears on adoption of fitted weights.

### A2 — as A, and the curve also stops the adoption of a fitted divisor

OQ-M23 answered "no", as in A.
- *Towards the objective:* covers the one fitted value that can move the curve without moving any principal reading.
- *Towards the principles:* reads the banner's *"fitted values"* literally; the same conflict with #19 as A, applied to
  one more fit.
- *Meta level:* bears on adoption of the divisor as well.

### B — only the bar-count share stops a fit; the curve and every calibration value are reported (proposed)

The curve's points join the values that are reported and stop nothing. OQ-M23 answered "not now". M-S59 (b) says a
fit after which a calibration gap rises beyond its range is reported as a finding (#15). B adopts a widening of that
sentence: the same holds for every calibration value and for the curve. The curve can be made a stop value later, by a
ruling, once comparing masses across working spans is established (OQ-M22).
- *Towards the objective:* nothing that grades the published chord or harmonic rhythm is taken out of the stop. What
  is not gated is a property the decided method does not claim.
- *Towards the principles:* #19 (no gate on an unestablished premise); L2-S40 (masses not claimed comparable across
  working spans); #15 (still reported in full). It narrows the ratified widening for these values, by name.
- *Meta level:* bears on adoption of fitted weights; the narrowest stop.

### C — the bar-count share and one pre-declared point of the curve

OQ-M23 answered "no".
- *Towards the objective:* keeps one guard on the ranking while limiting chance stops.
- *Towards the principles:* still a gate on the untested cross-span comparison (#19), and which point to declare has
  no published basis.
- *Meta level:* bears on adoption of fitted weights.

### D — as A, and some calibration values too (OQ-M23 answered "yes")

- *Towards the objective:* would stop a fit that makes masses less frequency-like.
- *Towards the principles:* gates a property the decided method expressly disclaims (masses are *"not calibrated"*,
  L2-S40, L3-S32); the same conflict with #19, more strongly.
- *Meta level:* bears on adoption of fitted weights; the widest stop.

### Recommendation: B

The stop exists to catch a fit that improves its target while damaging something the analysis publishes and stands
behind. The ranking of masses across working spans is not yet something it stands behind. B keeps the stop on what is
established and reports the rest in full. The question of the divisor does not arise under B.

## 5. Question 5: the M-S47 (c) clause that DCML phrase marks *"carry no alternative"*

**Which kind of change?** Documentation only under A; a small rule of the measurement under B and C. No algorithm of
the analysis changes. The matched phrase values can stop a fit (M-S51 (b)); C would change them, A and B would not.

**The facts.** Ratified M-S47 (c) grades phrase positions strictly against the named annotation's main reading. It
gives the reason after a colon: *"the DCML reference's phrase marks carry no alternative [checked: lines 683 to 699],
and RomanText's `||` is not read here as carrying one"* [checked: lines 3552 to 3553]. In the held DCML tables, 4,353
labels carry an alternative, and 299 of them write a phrase mark in the alternative. In 278 of those the main reading
writes the same marks, as the DCML tutorial asks; in 21 only the alternative writes one. Separately, among the
alternatives that write no mark, 2 leave out a mark the main reading writes [relayed: `census_alternatives_checks.py`,
item C of its output, as §C5.19 and §C5.24 (iii) report it; not re-run here]. So the clause is wider than the held
files. How many phrase marks the held DCML files write in all was not counted here, so how large 23 cases are against
the whole is not established.

### A — reword the clause only

The reason is reworded to what the reference and the tables show; the strict grading stands; the 23 cases go
uncredited and uncounted.
- *Towards the objective:* no change to any value.
- *Towards the principles:* #10 (b) (the reason made true); conflicts with #12, since the cases where an annotator
  recorded an alternative phrase position are not kept visible.
- *Meta level:* documentation only.

### B — reword the clause, and publish the number of such cases per corpus (proposed)

As A, and the number of alternatives that write or leave out a phrase mark the main reading does not is published per
corpus beside the phrase values.
- *Towards the objective:* no change to any graded value; shows how much an acceptable crediting of positions could
  matter.
- *Towards the principles:* #10 (b) and #12.
- *Meta level:* a small rule of the measurement (one published count).

### C — extend the acceptable crediting to these positions

A phrase position recorded only in an alternative is credited under acceptable crediting, with a second set of phrase
values beside the strict ones.
- *Towards the objective:* would credit the analysis where an annotator recorded the alternative phrasing; its size is
  unknown until the total is counted.
- *Towards the principles:* consistent with M-S15's crediting of recorded readings; reverses the ratified *"not
  extended here to positions"*, and doubles the phrase values (#6).
- *Meta level:* a rule of the measurement; amends a ratified statement.

### Recommendation: B

The ratified strict grading has a further reason that does not depend on the clause. M-S15's acceptable crediting is
defined over moments, not positions, and M-S47 (c) says so. Whether that reason would carry the decision alone is my
reading. B makes the text true and keeps the cases visible. If the published count proves large, C can be weighed then,
on the evidence (#5).

## 6. Question 6: ratify chapter 5's third portion

**Which kind of change?** No ratified statement of the analysis's algorithm changes. Through the widening, the values
that questions 1, 2 and 4 leave as stop values bear on which fitted weights are adopted. No running measurement tool,
gate, committed reference or ruled convention changes now.

### A — ratify §C5.19 to §C5.24 as checked and corrected, with the rulings on questions 1 to 5

With it, named:
- statements M-S52 to M-S59 as worded after your rulings;
- the new terms of §C5.19, moved to §0, and a new §0 row for the terms of the L2 and L3 specifications used here
  (*mass*, *span-rival*, *principal reading*, *effort setting*, *withheld total mass per span*);
- OQ-M22, OQ-M24 to OQ-M27 and OQ-M21 as open questions; OQ-M20 answered as derived; OQ-M23 as question 4 answers it;
- the comparison of §C5.22, and the three audit questions of §C5.23 for the audit phase;
- the census scripts and outputs and the readers' records in `records/cowork/measurement_design_ch5/`;
- the points of part 0: choice (2) as derived, with its named departure from #6; OQ-M20 as derived; OQ-M25 kept open;
  OQ-M21 carried as an L2 question; OQ-M26 (1), OQ-M26 (2) and OQ-M27 carried as owed;
- the rules marked [reading] in the portion, as written. The main ones are M-S52 (a)'s treatment of labels the
  measurement cannot read, M-S52 (e)'s direct check, M-S54 (a)'s value mass with its premise that a reading's spans
  cover the music once, M-S54 (c)'s withheld mass at a moment, M-S56 (c)'s reading of contested moments per axis, and
  M-S58 (a)'s phrase-event mass.

The rules the sixth correction wrote were checked by the correcting sitting only, as you ruled at 09:21.
- *Towards the objective:* chapter 6 and the measuring tools can rest on a checked text, so the analysis can be graded
  on everything it publishes.
- *Towards the principles:* #14 (one ratified step); #10 (b) (the L3 gaps recorded as owed, not dropped); #15 (every
  published fact of the portion has its grading).
- *Meta level:* a ratification of measurement specification; it acts on the measurement, not on the analysis or the
  governance.

### C — ratify all but the rules the sixth correction wrote

Those rules stay derived until a fresh reader has read them: M-S52 (a)'s rule for a label readable on some values
only, M-S52 (b) and (d) (A) as the sixth correction changed them, M-S58 (h), and M-S59 (c)'s cost.
- *Towards the objective:* the held rules cannot carry a measurement until checked; under question 2's B, way (A)'s
  part of them falls away anyway.
- *Towards the principles:* adds a check where you ruled at 09:21 that none is needed; it reopens that ruling in part.
- *Meta level:* a step about the checking process more than about the measurement.

### D — do not ratify

- *Towards the objective:* chapter 6 waits, and nothing is gained unless a defect is named that the checks missed.
- *Towards the principles:* right only if a statement is shown to break a principle; none is named here.
- *Meta level:* acts on the governance of the work, not on the measurement.

### Recommendation: A

The portion has been through six readers and every finding was answered. The points still open are named and carried,
not hidden. Your ruling at 09:21 already weighed the checking that C would add. Ratifying lets the edit list and
chapter 6 go ahead on a text whose remaining choices you have made.

## 7. What follows the rulings, and what this surface does not do

After the rulings comes the edit list (*Next*, item 2 of the progress file), written from the adopted wordings and the
settled points. Claude Code applies it with its dispatch, which also lands the census files, scripts, readers' records,
the corrections' diffs, Batches 35 and 36, and this surface with its reader's record. Then chapter 6. The three L3 gaps
of OQ-M26 and OQ-M27 are owed as an L3 act with its own surface; when to take it is yours to place. This surface changes
no file and writes no specification text beyond what the questions adopt.
