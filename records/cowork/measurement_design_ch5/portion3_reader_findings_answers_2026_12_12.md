# Answers to the fresh reader's findings on chapter 5's third portion, 2026-12-12

> Written by the Cowork session started 20:42 on 2026-12-12 (`claude-opus-5-5`), on `records/cowork/progress.md`
> ("Next", item 1). The findings are in `portion3_reader_findings_2026_12_12.md` beside this file (blob `aa6e4dd8a8…`).
> Line numbers are those of `cowork_derived_specification_measurement_design_2026_12_09.md` at blob `fb0e784a48…`
> (commit `080e212571`), which the file on disk still hashed to when this sitting began [checked: `git hash-object`].
> No line of the specification was edited by this sitting.
>
> Findings 8 to 27 were answered by the Cowork session started 20:48 on 2026-12-12 (`claude-opus-5-5`), on the same
> blob [checked: `git hash-object` on the staged copy].
>
> **Which findings are answered here:** see the last section. Each answer gives the verdict (upheld, partly upheld, not
> upheld), the object it was checked at, and the correction to make. The corrections are not yet made in the text.
>
> **Labels:** [checked] read at the object named by this sitting; [relayed] taken from a record not re-read at its home;
> [reading] this sitting's inference, the user's to correct.

---

## Finding 1. Which of this portion's values can stop the adoption of fitted weights

**Verdict: partly upheld.**

**Checked at:** the chapter's banner, lines 2261 to 2264 [checked]: the ratified widening adds *"every agreement value
the chapter defines, each of which carries an uncertainty range"*, and *"the durations, classes and tables the chapter
publishes are reported beside them and stop nothing"*. M-S51 (b), lines 3839 to 3843 [checked]: the second portion
applied it to *"each value of M-S47 to M-S50 that carries an uncertainty range"*, and left out *"positions per bar,
offsets, classes and counts"*. M-S57 (a) and (e), lines 4343 to 4345 and 4357 [checked].

**What holds.** Agreement at coverage (M-S57 (a)) is, at each declared coverage, an agreement share in M-S11's unit
over part of the graded duration, and M-S57 (e) gives it an uncertainty range. By the ratified words it is an agreement
value with a range. M-S59 (b) puts it among "the curves" that stop nothing, and nothing in the portion says why. OQ-M23
asks only about calibration values and overlaps, so this case is placed nowhere.

**What does not hold.** The reader also names rival recall and the matched share of M-S58's table. Rival recall
(M-S57 (d)) measures whether some published rival gives the annotation's value a mass above zero, not whether the
analysis's published value agrees with the annotation; it is not an agreement value in M-S11's sense [reading]. The
matched share of M-S58 is a cell of a table, per mass bin, and the banner says tables stop nothing [checked: line 2264].
So these two stay outside the widening, but the text must say why.

**Correction.** M-S59 (b) and §C5.19 point (1): the bar-count share and the agreement at each declared coverage are
agreement values with a range, so both fall under the widening [reading: the ratified words reach them; whether the
user wants a curve's points to stop a fit is put on the ratification surface]. State that rival recall is not an
agreement value (what it measures) and that M-S58's matched shares are cells of a table. Widen OQ-M23 to rival recall.
Change M-S59's heading ("the bar-count share alone") to match.

**Bears on:** which fitted weights are adopted (through M-S20 (b) as widened). No algorithm of the analysis changes; it
goes on the third portion's ratification surface as part of the point on the stop.

---

## Finding 2. Whether chapter 4's rules for reading against the ceiling carry over to the harmonic-rhythm values

**Verdict: upheld.**

**Checked at:** M-S33 (b) and (c), lines 1797 to 1806; M-S38 (a) to (c), lines 1920 to 1932; M-S53 (a), lines 4130 to
4134, and its falsifier, line 4181 [all checked].

**What holds.** M-S38 (b) and (c) are written for values where higher means better: the analysis *"agrees with the
reference less than the compared side does"*. The boundary ratio (M-S53 (a)) is best at one, not at its highest, and
M-S53 itself says it *"is not an agreement value"*. M-S33 (b)'s strict and acceptable crediting has nothing to act on in
values that count boundaries read off labels. Under M-S33 (c)'s two orientations the ratio becomes its reciprocal, while
the two overlaps and the bar-count share do not change (each is symmetric in the two sides) [reading: from the
definitions in M-S53 (b) to (d)]. So the premise of M-S59 (*"without change"*) does not hold. M-S38 (a)'s paired
per-piece difference does carry over to any per-piece value.

**One further point the reader did not raise** [reading]: M-S52 does not say whether the ground truth's boundaries are
read off the main reading only, or whether a recorded alternative enters them. This decides whether "strict" and
"acceptable" mean anything for these values at all. The correction states it: the boundaries are read off the main
reading.

**Correction.** In M-S59 (c): for the boundary ratio, the quantity compared with the ceiling is its distance from one,
taken as the absolute value of the ratio's logarithm, which is the same in both orientations [reading: the choice of
the logarithm is derived so that M-S33 (c)'s two orientations give one figure]; M-S38 (b) and (c) are read with "closer
to one" in place of "agrees more". The overlaps and the bar-count share are read as M-S38 sets, higher being closer.
M-S33 (b)'s crediting does not apply to these values, and M-S33 (c)'s two orientations give one figure for all four
(the ratio through the logarithm). Drop "without change" from the premise and say which rule carries over to which
value. In M-S52 (a), state that boundaries are read off the main reading.

**Bears on:** how a figure is read against the ceiling; no algorithm, no ruled value.

---

## Finding 3. The chorale pairs are missing from the harmonic rhythm's ceiling

**Verdict: upheld.**

**Checked at:** M-S34, line 1831 [checked]: *"The chorale pairs give the ceiling for the chorales"*, role (1) of the
ruled alternative C. M-S35 (c) and (d), lines 1860 to 1867 [checked]: the reduction's differences are expected mainly in
quality and in segmentation, and BCMH's spines are read under a reading pinned for them. M-S38 (e), lines 1936 to 1940
[checked]: on a between-tradition pair (M-S32 (d) 2 to 4) no verdict is drawn until the proxy premise is validated.
M-S59 (c), lines 4450 to 4455 [checked]: TAVERN and the sonata pairs only.

**What holds.** Role (1) is not treated. The chorale pair is between traditions, its two sides are written under
different standards (RomanText and BCMH's `**harm` spines under M-S35 (d)'s pinned reading), and BCMH sits on a
reduction, which M-S35 (c) expects to show in segmentation, so in the harmonic rhythm.

**Correction.** Add the chorale pairs to M-S59 (c): their values are formed with BCMH in the analysis's place against
the native file (M-S33 (a)), declared as between two standards and on a reduction (M-S37), and, like the sonata pairs,
they carry no verdict until the proxy premise is validated (M-S38 (e)). Name M-S52 (g)'s rule on standards there.

**Bears on:** how a figure is read; no algorithm.

---

## Finding 4. Who computes the metric strength class of the ground truth's boundaries

**Verdict: upheld.**

**Checked at:** S-35 of the L0/L1 specification, lines 1019 to 1023 [checked]: the class is defined for *"a change
point"*. The entry beside S-35, lines 1047 to 1053 [checked]: *"L1 the metric strength class per change point
(S-35)"*. Convention 1 (iii) of `docs/rules/gate_and_preset_policy.md`, lines 187 to 189 [checked]: *"no
self-annotation ever enters a measurement — our own outputs … never a standard of correctness"*. M-S52 (e), lines 4085
to 4089, and its premise, lines 4118 to 4119 [checked].

**What holds.** M-S52 (e) has the analysis's L1 compute the class at the ground truth's label starts. L1 publishes the
class per change point only, so at a label start that is no change point this needs either a new L1 publication (an L1
change) or a second implementation of S-35's rule. Even where the position is a change point, the reference side's
class would be our output. The portion's own premise shows the cost: an error in L1's reading of the meter enters both
sides alike and is invisible to M-S53 (d). That is the case convention 1 (iii) exists to prevent: a system graded
against its own output measures only that it has not changed.

**Not checked:** how often a held label start is no change point of L1 [reading: likely rare, since a label usually
starts on a note onset; L1's definition of a change point was not read here].

**Correction, with the choice it leaves.** The ground truth's class is computed by the measurement, from the score's
notated time signature and bar lines, by S-35's rule, with a measurement tool established before it carries load
(#19); the analysis's class is the one L1 publishes with each boundary, which L3-S30 carries. An error in L1's meter
then shows as a difference in M-S53 (d) instead of being hidden, and the premise's sentence on (e) is rewritten. Two
other ways exist and the correction names them: L1 publishes the class at any position the measurement asks for (an
L1 change, which the measurement cannot decide); or the measurement recomputes both sides (which grades its own
reading instead of what L3-S30 publishes, against #15). The first way is derived as best [reading]; since a second way
exists that would change L1, the choice goes on the ratification surface in short form.

**Bears on:** convention 1; and, in the alternative not recommended, L1's algorithm.

---

## Finding 5. What "contested" means in M-S56, and "at most two readings"

**Verdict: partly upheld.**

**Checked at:** M-S15 (a), lines 756 to 758 [checked]: a moment is also contested *"where another human annotation of
the same piece that meets M-S9 gives a different value there"*. M-S31, lines 1702 to 1704, and M-S33 (b) and (d),
lines 1800 to 1801 and 1807 to 1809 [checked]: the exception applies inside a pair's ceiling only; when the analysis is
graded on the chorales, M-S15 (a) applies as ratified, crediting either annotator's reading. M-S56 (b), (d) and premise;
M-S57 (c) [checked]. The DCML tutorial page, *Level of detail* and *Solution 2* [checked:
`ch5-q5\sources\q5-dcml-standards-7b85a06-tutorial-detail.html`].

**What holds.** M-S56 (b) defines its sets by citing M-S15 (a), so the definition itself is not narrowed. But (d)'s
*"at most two readings of a moment"* does not follow: where a second annotation of the piece is held (the chorales,
TAVERN, the sonata pairs), a moment can carry the main reading, the alternative of one annotation, and the other
annotation's reading. The premise is written as if contested meant only an alternative inside one annotation. M-S57
(c)'s second sentence overlaps the contested set: the moments where a pair's two annotations differ are part of it.

**What does not hold.** M-S57 (c)'s pair comparison is not a mere repetition: it cuts the pair's corpus into the
moments where the two annotations differ and where they agree, a different cut from contested against uncontested, and
on one corpus. The tutorial's *"please create an alternative set of annotations in a separate file for comparison"* is
an exercise given to an annotator in training [checked: it stands inside the assignment box at the top of *Level of
detail*]; it does not show that the held corpora contain such files, so it changes nothing in §C5.19.

**Correction.** M-S56 (d): no held annotation gives a share for any reading; a moment has the readings its annotation
records (in a DCML label at most two, §C5.19) and, where a second annotation of the piece is held, that annotation's
reading too. Premise: an uncontested moment is one where every held annotation of the piece gives one and the same
reading; its false-negative path stands for corpora with one annotation. M-S57 (c): say that the pair's
differing moments are the part of the contested set that comes from a second annotation, and why they are also shown
apart.

**Bears on:** OQ-M20 only in wording; the choice it puts to the user is unchanged.

---

## Finding 6. The reliability map's fit: what the portion rules and what it calls open

**Verdict: partly upheld.**

**Checked at:** M-S59 (a), lines 4439 to 4443; OQ-M21, lines 4480 to 4482; §C5.19 point (3), lines 4012 to 4013 [all
checked]. The entry beside L2-S40, lines 1861 to 1866 [checked]: mass is *"turned into a calibrated probability only
through a fitted reliability map"*. The entry beside L2-S38, lines 1773 to 1778 [checked]: the divisor's order and
pieces are ruled; nothing is said of the map. M-S19 (a) and (b), lines 895 to 902 [checked]: the map is named as a
fitted value, and every fitting stage declares its pieces.

**What holds.** OQ-M21 lists *"in what order after the divisor"* as open, while M-S59 (a) states the order (*"fitted
after the weights and the divisor are frozen"*). The two contradict each other. And M-S59 (a) and M-S56 (f) are
statements about how L2's map is fitted, which L2-S40 places in L2; §C5.19's paragraph on documentation and algorithm
does not name them as bearing on L2's fit.

**What does not hold.** Moving the order into the open question, as the reader proposes, would make a choice of
something that is not one: a map from masses to frequencies is fitted on the masses it will map, so it follows
everything that sets them, the weights and the divisor included [reading: elementary; a map fitted before a later fit
changes the masses maps masses that are no longer published]. And *"on pieces declared before the fit"* is M-S19 (b),
already ratified.

**Correction.** M-S59 (a): state the order as following from what a map is, with that ground, and cite M-S19 (b) for
the declared pieces. OQ-M21: drop *"in what order after the divisor"*; keep on which pieces (in particular whether the
map's pieces are kept apart from the divisor's, as the divisor's are kept apart from the weights') and what form it has.
§C5.19 point (3): name M-S59 (a) and M-S56 (f) as bearing on L2's fit of a map once one is fitted, through L2-S40;
no L2 text is changed, and both reach the user as OQ-M20 and OQ-M21.

**Bears on:** L2's fit of a reliability map, which does not exist yet; no algorithm changes now.

---

## Finding 7. Duc's window form, rejected for a reason that does not apply to it

**Verdict: upheld.**

**Checked at:** Duc, Saito and Seko 2013 [checked: `ch5-q5\sources\q5-duc-saito-seko-2013-spatial-temporal-fss.pdf`],
§4.1, eqs. (2), (3) and (6) on PDF pp. 5 and 6: the forecast fraction is the mean, over the grid points of a space-time
box and over the ensemble's members, of each member's yes-or-no at each point; and §5.2 on PDF p. 14: in the
reliability diagrams *"forecast probabilities … were identified with forecast fractions in subsection 4.1"*, set against
observation fractions. M-S58, *The alternative not taken*, lines 4416 to 4422 [checked].

**What holds.** The portion rejects the window form because it would need *"the mass that some event lies within the
window"*, which is not a sum of the events' masses. That describes Academia's at-least-one design (MD5-Q5-C54 (b)), not
Duc's. Duc's forecast value is a fraction: carried over to events, the mean over the window's positions of the mass that
an event stands at each position, set against the share of the window's positions at which the ground truth has an
event. By linearity that mean is a sum of the per-position event masses, the same argument L3-S31 makes for an expected
count [reading], so the exclusivity argument does not reach it. What a "position" is (a beat, a change point) would
have to be declared, as Duc declares a grid.

**Correction.** Restate the alternative as two forms: Duc's fraction against fraction, which can be formed from the
published masses once a per-position event mass is formed (finding 9 bears on how), and C54 (b)'s at-least-one form,
which needs whole readings. OQ-M25 then asks whether to publish Duc's form beside M-S58's matched-event table. The
matched table stays the main form because it uses M-S47's matching, one procedure for the agreement values and the
reliability table (#6) [reading]. This is a choice that changes no algorithm; it goes on the ratification surface in
short form.

**Bears on:** OQ-M25; no algorithm.

---

## Finding 8. M-S54's premise: which rivals give no value on an axis

**Verdict: upheld.**

**Checked at:** L2-S40, lines 1828 to 1860, and the entries beside it to line 1877; L2-S41, lines 1881 to 1912; L2-S42,
lines 1916 to 1972 (the L2 specification, read whole at these ranges by this sitting). M-S16 (a) and (b), lines 793 to
800; M-S24 (a), lines 1231 to 1247; M-S25 (c), lines 1291 to 1299 [all checked].

**What holds.** The path the premise names cannot arise. Every span of every whole reading has a marginal (L2-S40: *"the
total mass of all whole readings that contain that span"*); L2-S41's rival objects are published *"beside the per-span
marginals"*, and its falsifier is *"Not falsified by: the per-span marginals also listing its spans"*; L2-S42 withholds
nothing at the top setting and, below it, publishes *"the cut-off and the withheld total mass per span"*. So a rival
object's spans are published as span-rivals, or their mass is counted as withheld. The premise fails instead where a
reading has no value on an axis: a span published with the chord field "silent" (M-S16 (b)) has no root, quality or
inversion; an augmented sixth has no root (M-S25 (c)), and its degree and inversion are replaced by one component (M-S24
(a)). Nothing says where the mass of such a rival goes in (a)'s sum.

**Correction.** M-S54 (a): a rival with no value on an axis gives its mass on that axis to a value of its own, *no value
on this axis*, published as such. It agrees with no ground-truth value, except that over a no-harmony label a silent
rival agrees on the chord axes as M-S16 (a) counts it. On the root axis, the moments M-S25 (c) leaves out of the root
share are left out of the root tables too. For an augmented sixth, the component M-S24 (a) puts in place of the degree
and the inversion is an axis of its own here, as in M-S24 [reading: M-S16, M-S24 and M-S25 applied to masses]. Premise:
drop the rival-object path and name the rivals with no value as the false-negative path. Say that it is answered at
L2-S40 to L2-S42, read in full.

**Bears on:** how a value mass is formed; no algorithm.

---

## Finding 9. How the mass of one phrase end or phrase beginning is formed

**Verdict: upheld.**

**Checked at:** L3-S34, lines 1418 to 1428 and its defense, lines 1429 to 1437; L3-S35, lines 1456 to 1483 [checked].

**What holds.** L3-S35 gives masses to whole L3 readings d (*"The marginal mass of d is the sum over L2's published
readings of r's mass times d's mass given r"*), and both masses for each L3 rival. It states no mass for a single phrase
end or beginning. L3-S34's two masses are for *"a view read at a position an L3 decision fixes (the cadence, a phrase
unit's harmonic-rhythm record)"*, so it is the right citation for cadences, not for phrase events. The mass of a phrase
event follows by the argument L3-S34's defense makes for a view: *"its probability is the sum of the probabilities of
the readings mapping to it"* [reading: applied to a phrase event, which is a function of the phrase reading].

**Correction.** M-S58 (a): the mass of a phrase end or beginning is formed by the measurement as the sum of the masses
of L3's published phrase rivals that place it, once from the masses given L2's principal reading and once from the
marginal masses (L3-S35), with L3-S35's unaccounted remainder published beside it. This needs no new L3 publication
[reading]. The cadence's two masses are L3-S34's. M-S58 (c): cite L3-S35 for phrase events and L3-S34 for cadences.

**Bears on:** how an event mass is formed; no algorithm.

---

## Finding 10. The calibration gap bins by the principal value mass, not by the highest mass

**Verdict: upheld.**

**Checked at:** Baan and others 2022, PDF p. 2 [checked]: each prediction is *"assigned to a bin B_m based on its
highest probability"*. L3-S35's *Not falsified by*, line 1479 [checked]: *"a rival's marginal mass exceeding the
principal's"*. M-S55 (b) to (d), lines 4234 to 4240; M-S57 (d), lines 4353 to 4356 [checked].

**What holds.** The principal reading is fixed as a whole. Summed on one axis over the readings, another value can
carry more mass than the principal reading's value. So M-S55 departs from ECE in a second way, and the defense names
only the duration weighting. M-S57 (d)'s *"the second highest value mass"* is then ambiguous: where the principal value
is not the highest, the annotation's value can be the highest.

**Correction.** M-S55 defense: name the second difference. The bin and the confidence are the principal value's mass,
which can be below the highest value mass on the axis, because the decided method publishes the principal reading's
value. The highest value mass is published beside it as the share of the graded duration on which it exceeds the
principal value mass [reading]. M-S57 (d): *"the share on which it is the highest value mass other than the principal
value's"*.

**Bears on:** wording of a value's definition; no algorithm.

---

## Finding 11. The log score is not "that same quantity", and the audio practice scores duration models

**Verdict: upheld.**

**Checked at:** the entry beside L2-S38, lines 1773 to 1778 [relayed: checked by the sitting started 20:42]: the
divisor is fitted to *"make the recorded readings as likely as possible"*. Korzeniowski and Widmer 2018, PDF p. 5
[checked]: *"To measure the quality of a duration model, we consider the average log-probability it assigns to a chord
duration"*, under §4.3 *Duration Models*.

**What holds.** The divisor's fit is a likelihood of whole recorded readings. The log score is a duration-weighted mean
of the logarithm of a per-axis value mass at moments. They are related, not the same. The audio source scores duration
models, not the annotated label.

**Correction.** M-S55 defense (e): *"the log score on test pieces is a related quantity, per axis and per moment and
not per whole reading, on music that helped fit nothing"*, and *"Scoring a duration model by the average
log-probability it gives the annotated chord durations is published practice in audio (…); the log score carries that
form over to the label's values"*.

**Bears on:** wording; no algorithm.

---

## Finding 12. What the census establishes

**Verdict: partly upheld.**

**Checked at:** the census table, its TOTAL line and every corpus line [checked]; `census_alternatives.py`, lines 46
to 47 and 58 [checked]. On the device, by two read-only scripts over every `harmonies/*.tsv` under `tools/dcml/` run
by this sitting [checked]: no file of the 1,308 has a column whose name contains *alt* other than `alt_label`, and the
ABC's held tables have no `altchord` column; in the 674 files without `alt_label`, no label holds a dash outside
parentheses.

**What holds.** The text does not say that 674 files have no `alt_label` column, nor what *"none"* for Pergolesi rests
on. *"An upper limit of the contested duration"* is wider than the census: the 642 rows with no readable duration
count as zero, and moments contested by a second annotation (M-S15 (a)) are outside it.

**What does not hold.** The 674 files are not unread. On every corpus line the files with an alternative and the files
without the column add up to the corpus's files, and the check above found no other place an alternative is written in
them. So *"none"* holds as far as the held tables write alternatives. The ABC's `altchord` column of M-S3 (d) is the
2018 paper's, and the held ABC carries its alternatives in `alt_label` (16 files).

**Correction.** §C5.19: state the 674 files and the check that found no alternative written in them in another way.
State that the held ABC tables have no `altchord` column. Narrow the last sentence to *"an upper limit of the duration
contested by alternatives inside DCML labels whose duration is readable"*, and name the two things outside it.

**Bears on:** wording; no algorithm.

---

## Finding 13. Which facts the calibration reaches

**Verdict: upheld.**

**Checked at:** the chapter's banner, lines 2250 to 2252 [checked]; M-S54 (d) and M-S58 (a) [checked]; L3-S34, line
1420 [checked]: *"per-span marginals for a fact read off one span (the chord symbol, the span figure)"*.

**What holds.** The banner orders the portions *"since the calibration reaches every fact the other portions define"*.
The portion places the label's components, the bass note, the quality, phrase events and cadences. Nothing places the
figures (M-S42, M-S43), the elaborations (M-S44 to M-S46), the section beginnings (M-S50), or the triad-reduced and
pitch-class shares.

**Correction.** M-S54 (d), widened. Every L3 fact graded in the first portion takes its value mass from the mass L3
publishes for it (L3-S34 [checked]; L3-S32 [relayed]): the bass note, the quality, and the span and continuo-grain figures. The elaborations
of M-S44 to M-S46 are L2's assignments within a span, so (a)'s sum applies with the relation as the value. The
triad-reduced and pitch-class values take the sum of the masses of the values that reduce to them [reading: (a)
applied]. The section beginnings of M-S50 are graded by recall only, so no table is formed for them, by M-S58 (d)'s
rule.

**Bears on:** completeness; no algorithm.

---

## Finding 14. Cases M-S52 (a) and M-S53 leave open

**Verdict: upheld.**

**Checked at:** M-S16 (a), lines 793 to 798 [checked]: a no-harmony span is in the graded duration, and the analysis
publishes a chord over sounding music. M-S52 (a) and (d); M-S53 (a) and (c) [checked].

**What holds.** All four cases are open. (1) Dropping the label start after a no-harmony stretch leaves the analysis's
boundaries inside that stretch counted against none on the annotation's side. (2) The start of an `@none` or `NC`
label has no values to compare. (3) M-S53 (c) does not say how a stretch between boundaries is cut where it meets a
stretch that is not counted, or the piece's edges. (4) M-S53 (a)'s per-piece ratio has no value where the ground truth
has no boundary.

**Correction.** M-S52 (d): a stretch the annotation marks as having no harmony (M-S16 (a)) is left out of the duration
over which boundaries are counted, on both sides. The label starts at its edges are not boundaries, the analysis's
boundaries inside it are not counted, and its duration is published beside the values [reading: the harmonic rhythm is
a rate of change between harmonies, and the annotation writes none there]. M-S52 (a): replace the clause on no-harmony
stretches by a reference to (d). M-S53 (c): within each stretch of counted duration, the stretch from its start to the
first boundary and from the last boundary to its end count as stretches between boundaries. One that is cut by a left-out
stretch, rather than by a piece's start or end, is counted apart, as a stretch in which the meter changes is. M-S53
(a): a piece where the ground truth has no boundary forms no per-piece ratio; it is counted, and it still enters the
corpus's summed ratio.

**Bears on:** the definition of the values; no algorithm.

---

## Finding 15. Augmented sixths in M-S52's classes

**Verdict: upheld.**

**Checked at:** M-S24 (a), lines 1245 to 1247; M-S25 (c), lines 1291 to 1299 [checked].

**What holds.** The decided method publishes no root for an augmented sixth. DCML gives it a root by convention, and
RomanText gives none. M-S24 replaces its degree and inversion by one component. So the *root* and *figure* classes
across such a label are not readable on one side or both.

**Correction.** M-S52 (b): at a label start where the label on either side of it is an augmented sixth, the *root* and
*figure* classes are not read, on either side. Such boundaries are counted by their other classes; between an augmented
sixth and any other chord the quality differs (M-S24 (a) item 4). Their number is published. The same holds on the
analysis's side at its augmented sixths, as M-S25 (c) treats the root share [reading].

**Bears on:** the definition of the classes; no algorithm.

---

## Finding 16. The analysis's side of the no-change rule

**Verdict: upheld.**

**Checked at:** M-S30 (a), lines 1508 to 1511 [checked]: *"on the annotation's side and on the analysis's alike"*.

**Correction.** M-S52 (c): an L2 boundary at which L3-S30 publishes none of the five classes is not counted as a
boundary either, and its number is published apart [reading: whether L2 can publish such a boundary is not
established here].

**Bears on:** wording; no algorithm.

---

## Finding 17. Where M-S58's table is formed

**Verdict: upheld.**

**Checked at:** M-S47 (c) and (f), lines 3534 to 3540 and 3559 to 3563; M-S48 (c), lines 3652 to 3659 [checked]. M-S50
recall only [relayed: the reader's check of M-S50].

**Correction.** M-S58 (d): *"so it is formed against the DCML files that enter precision by M-S47 (c) and M-S48 (c)
only"*. The mark changes from [reading] to [checked: M-S47 (f), M-S48 (c)] and [relayed] for M-S50.

**Bears on:** wording; no algorithm.

---

## Finding 18. L3-S33 relayed in part

**Verdict: upheld.**

**Checked at:** L3-S33, lines 1396 to 1400 [checked].

**Correction.** M-S58 (g) and §C5.19 line 4030: quote the last sentence in full, *"Until L3-S14's fit exists, every L3
decision, and every fact read at a position an L3 decision fixes, is provisional"*. In (g), add that *decided* needs a
model *"fitted and established on held-out music"*.

**Bears on:** wording; no algorithm.

---

## Finding 19. The mass on the recorded set counts a shared value twice

**Verdict: upheld.**

**Checked at:** M-S56 (c), lines 4286 to 4288 [checked]; §C5.19, lines 4050 to 4051 [checked]: an alternative may
differ on some components only.

**Correction.** M-S56 (c): *"the sum of the value masses of the distinct values the recorded readings give on that
axis"*. State that a moment is contested on an axis only where the recorded readings give more than one value on that
axis [reading: M-S15 (a) read per axis, as §0's *contested moment* is].

**Bears on:** wording; no algorithm.

---

## Finding 20. "Sum to less than one"

**Verdict: upheld.** L2-S42 says a span-rival below the cut-off *"may be withheld"* [checked: lines 1917 to 1918].
**Correction.** M-S54 (c): *"may sum to less than one"*.

---

## Finding 21. M-S52's defense on AugmentedNet

**Verdict: upheld.**

**Checked at:** Nápoles López 2022, PDF p. 172 [checked]: the seven-class encoding only. PDF p. 194, Table 6.8
[checked]: the accuracy of *HarmonicRhythm7* on each dataset's test set. MD5-Q5-C7 and C9 [checked: the claims file].
M-S13, lines 701 to 706 [checked]: grading by segment overlap, the directional Hamming distance.

**Correction.** Cite p. 172 for the encoding and p. 194, Table 6.8, for the scoring. Replace *"and so repeats what M-S13
grades"* by: Academia reads a per-position accuracy as a placement score (MD5-Q5-C9, its inference), which is close to
what M-S13 grades by the overlap of segments. Add that the elapsed-time classes also carry some information about
duration (MD5-Q5-C7).

**Bears on:** wording; no algorithm.

---

## Finding 22. Research the portion does not place

**Verdict: upheld.**

**Checked at:** the claims file, C11, C20, C30, C36, C38, C47 to C51 [checked: read whole by this sitting; the quoted
sentences as Batch 32 established them, relayed]. Tao and others 2026, PDF p. 1, and Hentschel and others 2026, PDF
p. 4 [both checked].

**Placement**, each to be written where named:
- C11 (*When in Rome*'s piece-level chord count) and C20 (an audio reference rate of 0.46 chord changes per second):
  descriptions of a rate, added to M-S53's defense beside the TAVERN figure.
- C30 (audio systems exceed the annotators' agreement by about 10 % when scored against one reference): bears on
  M-S59 (c) through chapter 4's reading of a value above the ceiling (M-S38 (c) [relayed: read by the sitting started
  20:42]); recorded in M-S59's research line and adds no rule.
- C36 (in a synthetic example, temperature scaling lowers the voted-label error and raises the true-label error):
  added to M-S56 (f)'s defense, as synthetic.
- C38 (the audio tempo metric's *one_correct* counts a hit on either of two references, for point estimates): the
  sentence *"Crediting any recorded reading is not among the published targets"* is narrowed to *calibration* targets,
  with C38 named as the point-estimate policy of that kind.
- C47 (target smearing): L3 publishes extracted events with masses, not activations per frame, so it does not bear;
  recorded as set aside.
- C48 (graded credit by distance): bears on how a position is matched, which M-S47 rules; set aside.
- C50 (location-aware calibration error): recorded in M-S58 as an alternative not taken. The signed offsets are
  published apart (M-S47 (e)), so position stays out of the calibration target [reading].
- C51 (calibrating against several annotators' agreement): needs more than one annotation of a piece, held only for
  M-S34's pairs. It is recorded with OQ-M25 and not taken.
- Tao and others, PDF p. 1: calibrators fitted with *"a single annotation per example (MCTS S=1)"* or with
  *"voted labels alone"* (LS-TS). These are forms a reliability map could take with the held annotations. Recorded
  under OQ-M21.
- Hentschel and others, PDF p. 4: a homogeneous harmonic rhythm *"when removing immediate duplicates"*, the published
  counterpart of M-S52 (c), added to its defense.

**Bears on:** completeness; no algorithm.

---

## Finding 23. Convention 3 and the key axis of the calibration

**Verdict: upheld.**

**Checked at:** convention 3, `docs/rules/gate_and_preset_policy.md` lines 203 to 207 [checked]: *"Both columns are
carried everywhere the key column appears"*. M-S54 (a), lines 4190 to 4191 [checked].

**Correction.** M-S54 (a): the axes include the global key beside the local key (convention 3), its value mass formed
as in (a) from the readings' global key. Whether L2's published readings can differ in their global key is not read
here, and is checked at L2 before that table is formed [reading]. M-S59 (f): the conventions check names convention 3
as applied here.

**Bears on:** completeness; no algorithm.

---

## Finding 24. Wording

**Verdict: upheld, except the fourth point, partly.**
- *Span.* Write the stretch between boundaries in M-S53 (c) as a *stretch between boundaries*, and state in the terms
  paragraph that *span* in *span-rival* and *L2's spans* is L2's term (L2-S40), not §0's.
- *Coverage.* M-S57 (a): name it *a share of the graded duration*, distinct from convention 5's count of pieces.
- *Five values of M-S24.* Partly: M-S52 (a) names five of M-S24's six components, leaving out the degree by (b). The
  premise is to say *"the five of M-S24's components that (a) names"*.
- *Heading of M-S52.* *"neither standard's label writes it as a fact of its own"*, matching §C5.19's reading.
- *M-S57's defense.* *"so Academia found no published practice to follow (its bounded search)"*.
- *"Resampling works".* M-S53 (f), M-S55 (f) and M-S57 (e): *"from resampling as M-S18 (a) sets the unit"* [checked:
  M-S18 (a), lines 860 to 861].
- *Terms used without entries.* *mass*, *span-rival*, *principal reading*, *effort setting* and *withheld mass* are
  the L2 and L3 specifications' terms. They are listed in the terms paragraph for §0's row of terms used in another
  specification's sense (§0, line 169).

---

## Finding 25. The portion's account of its own reading

**Verdict: upheld.** Both points are corrected by the corrections of findings 8 and 9. M-S58 (a) no longer says the
formation was not read, and M-S54's premise no longer says L2-S40 to L2-S42 were read at their statements only. The
derivation record in §C5.19 says what the deriving sitting read, and stays.

---

## Finding 26. A report named in the conventions passage, missing from §C5.23 (2)

**Verdict: upheld.** Line 300 names `records/cc/reports/cc_tonicization_modulation_metric_dossier.md` [checked].
**Correction.** §C5.23 (2): *"the reports named at its lines 198, 201 and 300"*.

---

## Finding 27. Metric classes with no period

**Verdict: upheld.**

**Checked at:** S-35, lines 1022 to 1023, and the entry beside it, lines 1056 to 1058, of the L0/L1 specification
[checked]: *off-grid* and *unmetered* are classes ranked below every level, and they have no period.

**Correction.** M-S53 (d): the distribution is over the pairs of class and period, with *off-grid* and *unmetered*
each one value with no period.

---

## Where the answering stands

All 27 findings are answered: 1 to 7 by the sitting started 20:42, and 8 to 27 by the sitting started 20:48
(`claude-opus-5-5`), on the same blob of the specification. **Choices the answers leave for the ratification surface**
(short form; none changes an algorithm of the analysis): whether agreement at coverage stops a fit (finding 1, with
OQ-M23); who computes the ground truth's metric class (finding 4); whether Duc's fraction form is published beside the
matched-event table (finding 7, OQ-M25). Finding 4's alternative, that L1 publishes the class at any position, would
change L1 and is not recommended. Findings 8 to 27 leave no further choice. Each settles a wording or a rule of the
measurement that the ratified text and the sources fix. The rules this sitting derived are marked [reading] at their
answers (8, 9, 13, 14, 15, 16, 19, 23) and are read by the next reader with the corrected text.
