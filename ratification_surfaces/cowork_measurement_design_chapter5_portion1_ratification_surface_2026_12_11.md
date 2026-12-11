# Ratification surface — chapter 5 of the measurement-design specification, its first portion and the elaborations (the bass note, the quality, the figured bass, and the tones a label marks beyond its chord), 2026-12-11

> **STATUS: RATIFICATION SURFACE; RULED: QUESTION 1 "A" (2026-12-11, 17:38), QUESTION 2 "B" (17:39),
> QUESTION 3 "A" (17:40), ALL IN THE RULINGS LOG.** Cowork, 2026-12-11 (Stockholm), model `claude-opus-5-5`, the sitting
> started 17:03 on `records/cowork/progress.md` ("Next", item 1). What is ruled on is §C5.1 to §C5.12 of
> `cowork_derived_specification_measurement_design_2026_12_09.md`, on disk at blob `5fdd4507d5…` and not yet in git:
> the first portion (§C5.1 to §C5.6) checked by one fresh reader, the elaborations (§C5.7 to §C5.12) by three in turn,
> every finding answered at its object (§C5.6, §C5.12). Chapter 5's second and third portions (phrase ends, cadences and
> sections; the harmonic rhythm and the calibration of the published uncertainty) are not written and not ruled here.
> This surface was checked by a fresh reader (21 findings) and corrected on each. The sitting started 17:31 the same
> day (`claude-opus-5-5`) checked those corrections at the surface, chapter 5 and their objects: 15 held, 6 held only
> in part (findings 10, 12, 13, 15, 19 and 20), and the check found 5 further defects; all 11 were fixed in place, in
> 12 edits (recorded at the end of `records/cowork/measurement_design_ch5/surface_reader_findings_2026_12_11.md`).
>
> **The form.** All three questions bear on the algorithm as the specification defines it, and only through which
> fitted weights are adopted (part 0 below, "Second"), so all three get the full form. The questions come in later
> turns, one per turn.
>
> **Labels**, only on claims that carry a decision: [checked] read at the object by this sitting; [relayed] taken from a
> record this sitting did not re-read at its own home; [reading] this sitting's inference, yours to overrule.
>
> **Numbered principles used below** (`CLAUDE.md`): #4, the ultimate (prime) objective, maximum-precision inference;
> #12, no information loss (keep information visible rather than drop it); #15, verify on the full output surface, not
> one figure; #20, no value is graded on data that helped fit it (so a rule is fixed before the values it produces are
> seen).

## 0. What is being decided, from the beginning

**The phase and the chapter.** The measurement-design phase writes down, one chapter at a time, how the output of the
harmonic analysis is compared with human analyses; each chapter is ratified before the next rests on it. Chapters 1 to
4 are ratified: what counts as ground truth (only human annotations; a program's output never), the rules every
measurement shares (agreement counted over notated duration; a strict share against the annotation's main reading, and
an acceptable share that also credits any other reading the annotation records), how the chord root, the Roman numeral
and the key are graded, and the ceiling (how far two human annotations agree). Chapter 5 grades the other facts the
analysis publishes. It is cut into three portions; this surface covers the first portion and the part on elaborations.

**What the first portion says, in four plain sentences** (statements M-S40 to M-S43):
1. *The bass note* (M-S40) is graded as a fact of its own: the spelled pitch of the chord member the label puts in the
   bass, compared with the bass note our analysis publishes, over duration, with the pitch-class comparison beside it.
   It stands beside the chord share and never in its place. Augmented sixths and changed chord tones are read the way
   the annotation's standard defines them; moments under a pedal point are also published as a class of their own.
2. *The quality* (M-S41) keeps chapter 3's strict comparison (a dominant seventh against a major triad disagrees). Beside
   it, a second share reduces every seventh chord to its triad, so you can see how much of the disagreement is only about
   the seventh; it credits nothing. Three DCML qualities our analysis cannot write (minor-major seventh, augmented minor
   seventh, augmented major seventh; 436 label rows in the held DCML corpora) are left out of the strict quality share,
   the chord share and the whole label, their duration published, as chapter 2 rules for a label that cannot be read
   (for the chord share and the whole label, a reading; question 3 names it); they are graded on the reduced share. A ninth is not part of the quality.
3. *The figured bass's reference* (M-S42) is the figures written in the score by the composer or a named editor, held
   to chapter 1's provenance rules and never read by the analysis. Held and usable now: the Bach Chorales Figured Bass
   set (143 MusicXML files), Corelli's trio sonatas (149 files), and 24 files of Couperin's *Concerts* with their print
   not stated. Peri's *Euridice* and Couperin's other 58 figured files have no named writer, so they are not a reference
   until that is found (OQ-M11).
4. *How figures are compared* (M-S43): over the stretch each written figure holds, after its customary omissions (a 3,
   a 5, an 8 left unwritten) are restored by rules fixed before any result is seen, as spelled intervals above the bass,
   with a numbers-only comparison beside it. Our analysis's two figured basses (the one per harmonic span, and the one
   under every bass note) are graded apart. **What to do with bass notes that carry no figure is question 1.**

**What the elaborations say, in three plain sentences** (statements M-S44 to M-S46). An *elaboration* is a sounding
note our analysis holds outside the chord, with one of eight relations (passing, neighbor, suspension, anticipation,
appoggiatura, escape tone, pedal point, unclassified).
5. *What the held annotations record* (M-S44). No held annotation names these relations note by note. The DCML labels
   mark tones that replace a chord member from above or below, or are added (`V(64)`, `V7(+9)`), and mark a pedal point
   in the bass (`[ ]`); RomanText labels can add notes in brackets (`[add4]`) and write `V54`; the held files also write `V9`, a form the
   *When in Rome* guide does not define; and a RomanText
   file can also set a pedal on a line of its own, outside the labels (`Pedal: Ab m1 b1 m2 b1`). Only the pedal point
   has a mark of its own. So no relation other than the pedal point is graded on its own; for each relation, the
   duration over which our analysis assigns it is published as a fact about our output, never as agreement. The two
   known corpora labeled note by note are not held (OQ-M12).
6. *The marked tones* (M-S45): the tones a label marks beyond its chord (other than a DCML pedal in the bass, and other
   than marks the measurement cannot read) are compared with our analysis's elaborated tones as spelled pitches over
   duration. Recall: how much of the annotator's marked tones our analysis also holds outside the chord, whatever
   relation it gives them. Precision: how much of our analysis's suspensions, appoggiaturas and pedals outside the bass
   the annotator also marked, computed against DCML only. The DCML standard says it annotates suspensions, retardations
   and added tones, read here as also covering appoggiaturas and pedals outside the bass, and as asserting none where it
   writes none [reading]; the RomanText guide only permits its marks. At a cadential six-four the acceptable values also
   credit the reading that matches our chord, as chapter 3 ruled for the chord itself.
7. *The pedal point* (M-S46) is compared the same way against the DCML `[ ]` marks in the bass (recall and precision)
   and against RomanText pedal lines (recall only, our pedal points taken in any voice). Against a DCML corpus, each
   pedal point of ours is counted in at most one of M-S45 and M-S46.

**What the checks changed.** The first portion's reader returned 23 findings, all answered (§C5.6). The elaborations
went through three readers. The first found four design errors (among them a pedal point counted twice); the rework
then found that the census had lost 205 of the 1,663 *When in Rome* files, and corrected it. The second reader returned
12 findings on the rework. The third, today, judged six of the rework's 12 answers incomplete and returned 23 findings,
all checked at their objects and fixed (§C5.12, its last bullet). Two of those fixes are rule wordings written by this
sitting and named in question 3: the cadential six-four's added reading now adds to the readings the annotation records
instead of replacing them, and a rule now says which reading is taken where several are fully met.

### First: the part that is documentation only

The seven statements as definitions of what is measured (each agreement value they define can stop the adoption of
fitted weights through the widening below, which is the part that bears on the algorithm); the new terms of §C5.1 and
§C5.7, to be moved to the specification file's term list (its §0) when applied; three open questions handed on by the
first portion (OQ-M9: which pairs of figurings could give the figured bass's ceiling; OQ-M10: how a continuation line
over a changed bass note is graded; OQ-M11: who wrote the figures held without a named writer) and one by the
elaborations (OQ-M12: whether to hold the two corpora labeled note by note); the comparisons with today's measurement
design (§C5.4, §C5.10) and two audit questions (§C5.5: whether today's `rn_agree`, which counts a seventh-only
difference as agreement, may stand; §C5.11: whether today's chord-tone harness, which grades against roles a program
derives from RomanText labels, may stand as a diagnostic); the census scripts and outputs in
`records/cowork/measurement_design_ch5/`; and the record of the four checks. None of it changes a running measurement
tool, gate or committed reference now.

### Second: what bears on the algorithm

**The currently decided method** is the one the standing file `records/cowork/handoff/cowork_rules_and_plan_in_force.md`
§3 states [checked]: the five specification files at the blobs of commit `f1787735cb…`. Through chapter 2's M-S20 (a),
L2's combination weights are fitted to the acceptable share of the whole label (local key, applied target, degree,
quality, inversion); your rulings on M-S26 (the cadential six-four) and on M-S28 (f) as amended (pivot chords) bear on
the method through that fit. M-S20 (b), ratified, reports the values it lists for a fitted model (each part of the
label, the strict share, both segmentation values, the classes of M-S16 (spans marked as having no harmony, duration
the annotation does not cover, labels that cannot be read), and modulation correctness), and a
fall of any of them beyond its uncertainty stops the adoption of the fitted weights. For elaborations, the decided
method has L2 assign each sounding event in each span either chord tone or one of the eight relations (L2-S8, L2-S9),
and OQ-L2-13's interim, which you ruled on 2026-10-05, says these assignments are *"learned and graded only through the
chord labels"* until a collection labeled note by note, independently of the chord labels, is found or commissioned
[checked: the L2 specification].

**No ratified statement of the analysis's algorithm changes.** What reaches the algorithm as the specification defines
it does so only through the adoption of fitted weights:
- *The widening of M-S20 (b)* (the chapter's banner): every agreement value chapter 5 defines is added to the values
  that can stop the adoption of fitted weights. It adds nothing to what the fit aims at, but it can block a set of
  weights that raises the whole-label share while, say, the bass-note share or marked-tone recall falls beyond its
  uncertainty. So it can change which weights are adopted [reading]. This is in question 3.
- *Question 2* decides whether the marked-tone and pedal values exist at all under your interim, and so whether they are
  among the values that can stop adoption.
- *Question 1* decides which stretches the figured-bass shares cover, and so what those shares, which can stop adoption
  through the widening, are taken over.

## 1. Question 1: bass notes with no written figure (M-S43 (b))

**The passage ruled on:** *"A bass note with no written figure is outside the graded duration (M-S16 (c)), and its
duration is published per piece and per corpus. **Proposed [reading]; a choice for the user at ratification.** The
alternative is to read every unfigured bass note as 5/3, which is how players take one, except a note understood as
passing."*

**Documentation or algorithm.** It decides what the figured-bass shares are taken over; our analysis's figures are
unchanged. Through the widening of M-S20 (b) those shares can stop the adoption of fitted weights, so it bears on the
algorithm through adoption, as question 2 does.

**The facts.**
- Players read an unfigured bass note as 5/3, except a note understood as passing [relayed: checked by the sitting that
  derived M-S43 at Gerhardt and others 2026, p. 6]. Which notes are passing is not written in the figures.
- Chapter 2's M-S16 (c), ratified, leaves duration that the annotation does not cover out of the grading and supplies
  no label there by any rule of ours [checked: the statement]. Reading an unfigured note inside a figured bass line as
  such duration is the specification's reading [reading].
- How much is at stake: the unfigured share of the bass line's duration is 50.1 % in the Bach chorales set, 35.7 % in
  Corelli, 52.9 % in Couperin's *Concerts* and 56.4 % in Peri; in Couperin, 1,752.7 of the unfigured quarter notes lie
  inside the duration an encoded figure is given, which may or may not be its writer's (M-S43 (a)) [checked:
  `size_unfigured_bass_2026_12_11.tsv`, a sizing, not a measurement; the sizing takes in only the bass of files holding
  figures, by its script's description]. Peri and most of Couperin are not a reference yet (OQ-M11).

### A — leave unfigured bass notes out of the graded duration, their duration published (as derived)
- *Towards the ultimate objective (#4):* every graded moment is one where the writer of the figures wrote one, so a
  disagreement there is evidence about our analysis; about a third to about a half of the bass line (35.7 % to 52.9 % in
  the three corpora that hold references now, Couperin's share taken over all 82 of its figured files and not over the 24
  that are a reference) goes ungraded against figures.
- *Towards the guiding principles:* reads M-S16 (c) as reaching unfigured notes [reading]; #12 (the left-out duration
  is published).
- *Meta level:* acts on the measurement only.
- *Cost:* that share of the bass line is not graded against figures; where a Roman-numeral annotation of the piece is
  held, the chord there is still graded by chapters 3 and 5.

### B — read every unfigured bass note as 5/3
- *Towards the ultimate objective (#4):* grades about 1.6 times the duration in Corelli and about twice in the Bach
  chorales set, but every passing bass note among the added stretches is graded against a 5/3 no player would take
  there, so part of the added disagreement is the rule's, not our analysis's.
- *Towards the guiding principles:* supplies a figure the writer did not write, by a rule of ours, against chapter 1's
  ground truth being what a human wrote; under the specification's reading of M-S16 (c) it needs that statement
  amended for figures.
- *Meta level:* acts on the measurement only.
- *Cost:* an amendment, or a narrower reading, of a ratified rule.

### C — leave them out, as A, and publish beside the figure shares a share over unfigured bass notes read as 5/3, marked as resting on our rule
- *Towards the ultimate objective (#4):* as A for the graded shares; the side share shows how far our figures differ
  from the players' default where nothing is written.
- *Towards the guiding principles:* the figure shares stay as A's; the side share is a value built on a rule of ours,
  named as such.
- *Meta level:* acts on the measurement only.
- *Cost:* one more share to define and publish; a reader may read it as agreement.

### Recommendation: A
A and C both grade the figure shares only where a writer wrote a figure; A adds nothing built on a rule of ours, and
C's side share can be added later without changing A. B adds duration whose disagreement is partly the rule's own.

## 2. Question 2: does grading against the label's marks stand under your interim on OQ-L2-13? (M-S44 (f))

**The passage ruled on** (M-S44 (f)): *"It has the assignments 'learned and graded only through the chord labels' until
a collection marking chord tones and elaborations note by note, independently of the chord labels, is found or
commissioned […]. Its words admit two readings here [reading: this portion's], and the record does not choose between
them [checked: OQ-L2-13 and the cost carried beside L2-S25]. Read by its words, the DCML changes and pedal marks and
RomanText's bracketed notes, `V54` and `9` figures are written in the chord labels, so grading the analysis's
assignments against them is grading through the chord labels, and M-S45 and M-S46's grading against a DCML corpus stand
inside the interim. RomanText's `Pedal:` line stands on a line of its own and not in a chord label […], so M-S46's
grading against it stands under neither reading unless the user widens the interim to it [reading]. Read by the cost it
takes over, 'fitted and graded only through the chord' (beside L2-S25), and by its rule for the fit, that 'any counted
table touching chord tones and elaborations is counted from roles derived from the chord labels', read here as reaching
the grading too, the assignments are graded only by what they do to the chord, and grading them against the marks goes
beyond the interim."*

**Documentation or algorithm.** The fit's objective does not change under any alternative: the interim's rule for the
fit stands as ruled. What changes is whether M-S45 and M-S46 exist, and with them whether marked-tone and pedal values
can stop the adoption of fitted weights (question 3's widening). So it **bears on the algorithm as the specification
defines it**, through adoption. Where it is recorded: under A or C, in the rulings log and in M-S44 (f); under B, also
as a sentence beneath OQ-L2-13 in the L2 specification saying the interim's grading half is widened to RomanText pedal
lines, its rule for the fit unchanged [reading: where the interim is recorded, the widening is recorded beside it].

**The facts.**
- The interim was ruled because no corpus then known carried per-note chord-tone and elaboration labels made
  independently of the chord labels [checked: OQ-L2-13, "No annotated corpus this session knows of"]. Two corpora
  labeled note by note by people are now known, one published for download; neither is held, and whether their labels
  count as made independently of the chord labels is left to OQ-L2-13 itself (OQ-M12). The marks are written by the annotators,
  inside the chord labels or, for a RomanText pedal, in the same file; they are not roles a program derives from labels.
- Every held DCML corpus with harmony tables writes changes, and all but one write pedal points; in the *When in Rome*
  clone, 182 files carry a pedal line, one of them a test resource [checked: the census, corrected].
- Under every alternative, the relation durations of M-S44 (e) are published as facts about our output, crediting
  nothing.

### A — the first reading: grading against marks written in the chord labels stands; RomanText pedal lines are not graded
- *Towards the ultimate objective (#4):* our elaborations get measured against what annotators wrote, so a fit that
  loses the suspensions the annotators marked is seen and can be stopped.
- *Towards the guiding principles:* grades only against human marks (chapter 1); keeps your interim's words as written.
- *Meta level:* reads your own ruling.
- *Cost:* the pedal lines of the *When in Rome* clone go ungraded.

### B — the first reading, and you widen the interim to RomanText pedal lines
- *Towards the ultimate objective (#4):* as A, and pedal points are also measured on *When in Rome* (recall only).
- *Towards the guiding principles:* as A; the pedal line is written in the same annotation file as the labels, so the
  widening admits no new kind of source [reading].
- *Meta level:* reads your ruling and widens it by one named mark.
- *Cost:* one sentence in M-S44 (f) and one beneath OQ-L2-13 in the L2 specification.

### C — the second reading: the assignments are graded only by what they do to the chord; M-S45 and M-S46 do not stand
- *Towards the ultimate objective (#4):* our elaboration decisions go unmeasured except as they move the chord, so a
  change that loses marked suspensions while keeping the chord is not seen.
- *Towards the guiding principles:* the strictest reading of the interim and its carried cost.
- *Meta level:* reads your ruling.
- *Cost:* M-S45 and M-S46 are struck or held; M-S44 stays.

(Under the second reading you could also widen the interim to M-S45 and M-S46. The measurement would then be B's, but
the record would say that the second reading holds and the interim was widened, not that the first reading holds.)

### Recommendation: B
The interim guards against grading our assignments against roles a rule of ours derives from chord labels; the marks
are the annotators' own, which is what chapter 1 asks of ground truth. A and B both keep that guard; B adds the one
human mark A leaves out for a reason of layout only, at the cost of two sentences. C measures nothing of the
elaborations until a corpus labeled note by note is held and judged independent of the chord labels (OQ-M12,
OQ-L2-13), and that gives no reason to expect better inference meanwhile.

## 3. Question 3: ratify chapter 5's first portion and the elaborations

**What is ratified.** §C5.1 to §C5.12 as checked and corrected, with questions 1 and 2 as you rule them, and these
named rules, which are ratified with the chapter and not asked apart:
- *The widening of M-S20 (b)* (the banner): every agreement value of chapter 5 that carries an uncertainty range joins
  the values reported for a fitted model, and a fall beyond its uncertainty stops the adoption of fitted weights;
  durations, classes and tables are reported and stop nothing. It adds no term to the fit's objective.
- *The widening of M-S15 (b) at a cadential six-four* (M-S45 (f)). M-S15 (b) is chapter 2's rule that the acceptable
  share credits any reading the annotation records. At a cadential six-four the acceptable values also credit the
  marked tones of the reading of L2-S29 that our chord takes (L2-S29 is the analysis's rule admitting both the tonic
  six-four and the dominant-with-suspensions reading): none for a tonic six-four, the sixth and fourth above the bass
  for a dominant. It adds to the readings the annotation records and takes none away, as chapter 3's M-S26 (d), which
  you ruled "A", does for the chord.
- *The choice among readings* (M-S45 (f)), worded by this sitting on the third reader's finding [reading]: for each
  value apart, at a contested moment or a cadential six-four, the main reading is taken if that value fully meets it;
  otherwise, of the other credited readings the value fully meets, the one with the most marked-tone duration, ties going
  to the annotation's order with the added reading of L2-S29 last; otherwise the main reading. Recall fully meets a reading when every tone that reading marks is matched by a tone our
  analysis holds outside the chord; precision, when the reading marks every marked tone of our analysis; a reading met
  in only some of its tones is not taken. It is fixed before any value is computed (#20).
- *The refinement of M-S11* (M-S45 (c)). M-S11 is chapter 2's rule that agreement is counted over notated duration. For
  marked tones and pedal points, the value at a moment is a set of tones, the denominator is one side's summed tone
  duration, and a moment with several tones weighs once per tone.

**Also ratified with the chapter, as readings the specification marks [reading] that carry a decision:**
- An unwritable DCML quality is left out of the chord share and the whole label too, not only the quality share; the
  whole label is the share the fit aims at (M-S41 (c)); its duration is published with its cause.
- Which of our relations count in precision: suspensions, appoggiaturas and pedals outside the bass; not passing,
  neighbor, escape tone, anticipation or unclassified (M-S45 (b)).
- A DCML label without a change, and a DCML stretch without a pedal mark, are read as asserting none at the annotator's
  pace; this is why precision is computed against DCML only (M-S45 (c), M-S46 (c)).
- A RomanText `V9`, and a `9` figure on another numeral, are read as a seventh chord with an added ninth (M-S41 (d),
  M-S45 (a)).
- A future corpus labeled note by note would be graded relation by relation, all or nothing per relation (M-S44 (d)).
- Neither of our two figured basses is named the headline (M-S43 (d)).
- Which held figures are a reference: Corelli's, added by a transcription service the corpus names after the music was
  converted, so the rule that a held original replaces its conversion does not reach them; and Couperin's concerts 1
  to 4, read as the *Concerts Royaux*, whose figures the corpus credits to a named person (M-S42 (c)).
- A chord member a label marks as missing gets no value of its own, our analysis publishing no counterpart (M-S45 (h)).
- A RomanText pedal line is read as permitted, not required, so RomanText pedal points are graded for recall only
  (M-S46 (c)).

**Carried, not decided here:** OQ-M9 to OQ-M12; the audit questions of §C5.5 and §C5.11; the readings left to be fixed
with each corpus's reader before any measurement (among them how an added tone over an augmented sixth is counted, and
how a DCML altered chord member enters the quality); and two wording matters: words the project reserves for their
musical sense used in another sense in chapters 1 to 4, and the phrase *reconciliation notes* in §C5.7's banner.

**Documentation or algorithm.** It files the chapter as documentation (part 0, "First") and adopts the widening of
M-S20 (b), which can change which fitted weights are adopted; no ratified statement of the analysis's algorithm changes.

### A — ratify as corrected, with the named rules and readings
- *Towards the ultimate objective (#4):* every fact of one chord that the analysis publishes and a held reference
  records is graded before any fit is adopted, and a fit that gains the whole label by losing the bass, the quality, the
  figures or the marked tones is stopped.
- *Towards the guiding principles:* #15 (the whole output watched); #12 (every left-out duration published); four
  reader checks recorded.
- *Meta level:* closes a design step.
- *Cost:* more values to compute for each fitted model; a fitted model can be stopped more often.

### B — ratify without the widening of M-S20 (b)
- *Towards the ultimate objective (#4):* chapter 5's values are published but cannot stop a fit; a fit that degrades
  them while raising the whole label would be adopted.
- *Towards the guiding principles:* falls short of #15's demand that the whole output be watched.
- *Meta level:* closes the step with a narrower adoption check.
- *Cost:* none now.

### C — ratify the first portion only; hold the elaborations for another check
- *Towards the ultimate objective (#4):* delays the elaborations' design; nothing measured is lost now.
- *Towards the guiding principles:* the third reader's fixes, two of them rule wordings, were not read by a fourth
  reader; holding them would get them read first.
- *Meta level:* reopens part of the step.
- *Cost:* at least one more sitting.

### D — do not ratify
- *Towards the ultimate objective (#4):* delays chapter 5's second and third portions.
- *Towards the guiding principles:* only if a statement is found unsound.
- *Meta level:* reopens the step.
- *Cost:* at least one sitting.

### Recommendation: A
The checks are done and every finding was settled at its object; the two rule wordings written today are shown above
for you to rule on with the rest. The widening is what makes chapter 5 bear on which fitted model is adopted rather
than only describe it.

## 4. What this surface does NOT do

It changes no running measurement tool, gate or committed reference. It changes no ruling of chapters 1 to 4 except as
named here: through question 3 it widens M-S20 (b) and M-S15 (b) and refines M-S11 for chapter 5's values, and question 1's option B would
amend M-S16 (c). It changes no ratified statement of the analysis's algorithm; question 2's option B adds a sentence
beneath OQ-L2-13 in the L2 specification widening the interim's grading half. Nothing here is landed in git; the
chapter's files land with the next Claude Code run, after the rulings are applied.
