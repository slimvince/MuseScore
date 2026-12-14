# The question queue for Academia

> **What this file is.** The queue of Ruling 1 item 4 of
> `records/cowork/rulings/cowork_rulings_2026_12_06_academia_procedure_sitting.md` (the standing file §1 item 18),
> created by Batch 27 of `reading_pass/research_sorting.md` on 2026-12-06. **Procedure only: nothing here changes a
> specification text or an algorithm.**
>
> **How it is used.** A Cowork sitting that meets a point where facts are scarce (principle #5) adds a question here,
> naming the statement or open item it serves. The user sends questions from here when it suits him, and marks each
> one sent with its date. Each question asks for the fixed answer format: an answer in brief, then one row per claim
> with the claim, the paper, the page, the exact sentence quoted (at most 40 words, or else the shortest exact passage
> with its word count, or a table or figure number), and the file name of the held PDF. Each answer enters by the
> routing step of Ruling 1 item 1, as a batch of `reading_pass/research_sorting.md`.

## Waiting to be written

- **Academia's task 3** (Ruling 2 item 4): questions on the voice-leading axis's bounded gaps, namely part-writing,
  chord voicing, and the search half of the protovoice method. Not written yet. The sitting that reaches the axis
  ratification act's surface on part-writing (the axis file §9) or chord voicing (§10) writes the question for that
  gap here, naming the statement it serves, once that surface has confirmed what the gap is [reading: a question
  written before its surface is ratified could ask about a gap the ratification changes]. Question 1 of the chapter 6
  voice-leading entry below (2026-12-13) asks how part-writing checks and voicing positions are measured and what
  Benjamin, Quick and Hudak, and Harrison and Pearce measured; a task-3 question is not to repeat it.

## Waiting to be sent

## Sent

### The measurement-design phase, chapter 6's voice-leading portion, five questions, written 2026-12-13

**Sent 2026-12-13 [reading: the user recorded no date; Academia's reports say their sources were read on 2026-12-13, two of them also on 2026-12-14]; answered by 2026-12-14; routed in Batch 37 of `reading_pass/research_sorting.md`.** *(Moved here 2026-12-14 by the Cowork sitting that routed the answers, as a staleness fix under the user's rule of 2026-09-22. Former wording of this line: "Written 2026-12-13 by the Cowork session started 22:13 (`claude-opus-5-5`), not yet sent.")*

**How it was sent [reading, his to correct].** No account was recorded. The answers stand in `C:\s\ms-antigravity\academia chats 2026 12 13\`, five folders named by the Academia chats' titles, each holding `ch6-qN` with `md-ch6-question-N-claims.md` and `sources/`, each answer ending `COMPLETE` or `INCOMPLETE:`: the shape of chapter 5's sending as the user recorded it below, so the same changes to the text are taken to have been made. Questions 2 and 3 end `COMPLETE`, questions 1, 4 and 5 `INCOMPLETE:` with sources not reached [checked at the files; Batch 37 lists them].

**What they serve.** The voice-leading portion of chapter 6 of
`cowork_derived_specification_measurement_design_2026_12_09.md` (its §C6.1, third bullet), whose literature questions go
to Academia first (the rulings log, 2026-12-09, 09:53, the ruling "B" on the phase's cut, with §1 of
`ratification_surfaces/cowork_measurement_design_granularity_surface_2026_12_09.md`). Question 1 serves the adoption of
Aldwell, Schachter and Cadwallader's four-part rules and voicing types, to be measured on the part-writing validation
data of the user's ruling of 2026-07-04 (Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_d_item_11_sitting.md`; PW-3 (b) and VC-2 (b)
of the axis file), and the voicing among the axis's six unread facts. Question 2 serves the per-moment coupling (Ruling 2
of `records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_a_sitting.md`), and through it the relative
motion and vertical intervals among the six facts. Question 3 serves stream inference, aimed at L2-S24's declared loss
(Ruling 3 of the same record, where the user named this as an area for Academia). Question 4 serves VL-C's texture
classifier and row 13's layer taxonomy (Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_group_b_sitting.md`). Question 5 serves the
stock-pattern instances among the six facts (Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_12_07_coherence_review_joint_ratification_sitting.md`). **Not asked:** the
melodic-phrase boundaries (chapter 5's question 3 asked how phrase boundaries are graded, folk-song phrase marks
included; routed in Batch 32); the stand-in (a status, *not analysed*, with nothing to grade); harmonic analysis of
keyboard music and dense textures (question 5 of 2026-12-04, routed in Batch 27). **What the project holds, named in the
text so that it is not searched again** [checked: listing of `corpora\annot\` and `corpora\gt\` on the user's computer,
2026-12-13]: `symbolic-texture-dataset`, `schema_annotation_data`, `essen-folksong-collection`, `piano_svsep`, `mcma`,
`vocsep_ijcai2023`, `protovoice-annotations`; that the first is a per-bar texture annotation of the Mozart piano
sonatas published at ISMIR 2022, and that the implied-polyphony data of VoiSe (Gray and Bunescu) was never released,
are [relayed: `cowork_voiceleading_axis_design.md` lines 671 to 681, the union search of 2026-07-04]. Each answer is
checked at its source when a statement of the portion first rests on it. **Procedure only: nothing here changes a
specification text or an algorithm.**

**The text to send, below the line, unchanged.**

---

Five questions for the design of how we measure the accuracy of a program. The program analyses symbolic scores
(MusicXML) and is graded against published human annotations, chiefly the DCML corpora (the Annotated Beethoven
Corpus, the Annotated Mozart Sonatas, the Distant Listening Corpus) and the *When in Rome* corpus in RomanText. Besides
the harmony, it is specified to publish facts about the voices as they are notated: the relative motion and the
intervals between each pair of notated voices, the distribution, doubling, omission and spacing of each chord's tones
among the voices, and stock patterns found in the voices. As specified, it does not infer lines that the notation does
not write as voices, and it does not classify texture. We must now decide how the candidate methods named in the
questions below would be measured, on what ground truth, and whether facts about the voices help the harmony. Please answer each question in its own Markdown file,
`md-ch6-question-1-claims.md` to `md-ch6-question-5-claims.md`, in this fixed format: **the answer in brief**, then
**one table row per claim**, with the columns id (`MD6-Q1-C1`, `MD6-Q1-C2`, … for question 1, `MD6-Q2-C1`, … for
question 2, and so on), report section, claim (one sentence, in your words), paper or document (authors, year, title;
for a web page or repository document, its title, its URL and the date you read it), file (the file name of your saved
copy, or `not saved`), page (PDF page counting the first page of the file as 1, and the printed page if it differs; for
a web page, the section heading), quoted sentence (copied exactly, at most 40 words; if no sentence of at most 40 words
supports the claim, the shortest exact passage that does, with its word count; or a table or figure number), and
support (`stated`, `partly` or `inferred`; for `inferred`, write `none` as the quoted sentence). List claims that rest
on no source as rows with `none` as the source and `none` in the file, page and quoted-sentence columns. **Please save a
copy of each source you cite that you can reach, web pages, repository documents and evaluation code included** (a PDF
of the page is enough), so that we can check each quotation; mark the others `not saved`. Where a documentation page,
repository file or evaluation script has changed over time, give the date, release or commit of the version you read.
Where a study gives a number, give it with what it was computed over (which corpus, how many pieces, which split). We
already have answers on: the unit of agreement and how chord boundaries are graded; splitting a label into components;
calibrating probabilities; uncertainty intervals and paired comparisons; the chord root and the cadential six-four;
non-chord tones, simultaneous non-chord tones that spell another chord included; cadences; phrase ends and sections,
folk-song phrase marks included; the bass note, the quality and the figured bass; the harmonic rhythm; and harmonic
analysis of keyboard music and dense textures. These are not to be repeated. We already hold these datasets and need
no description of them beyond what a question asks: a per-bar texture annotation of the Mozart piano sonatas published
at ISMIR 2022; the DCML schema annotations of the Mozart piano sonatas; the Essen folksong collection; piano_svsep;
MCMA; vocsep_ijcai2023; and the protovoice annotations. We have read Aldwell, Schachter and Cadwallader, *Harmony and
Voice Leading* (2011), pp. 93 to 110, Sears and Widmer (2021) on voice-leading patterns found with skip-grams, and
Kim and Park (2023). For
each question, where you find no study on symbolic scores, please say so and give the nearest practice, and say where
it comes from.

**Question 1 — four-part writing rules and voicing positions.** (1) Where a program checks four-part writing against
textbook rules (parallel fifths and octaves, voice crossing and overlap, spacing between upper voices, doubling, the
resolution of leading tone and chordal seventh), how has it been evaluated: against what ground truth (errors marked by
teachers in student exercises, errors injected into correct writing, or instances in composed music such as Bach's
chorales), counted in what unit, and with what reported figures? (2) What counts of departures from such rules in Bach's
four-part chorales have been published (for example consecutive fifths and octaves), how was each instance classified
(at a fermata, caused by a non-chord tone, between chord tones), and has any such list been released in a form a program
can read? (3) Has the frequency of the textbook voicing positions (close, open and keyboard position, as Aldwell,
Schachter and Cadwallader define them) been measured on composed four-part music, has a program that labels them been
graded, and does any corpus annotate them? (4) For Benjamin, *The Craft of Modal Counterpoint* (1979), Quick and Hudak
(2012), and Harrison and Pearce (2020): what each one's rules or model are, what each measured, on what data, and with
what result.

**Question 2 — whether facts about the voices help a harmonic analysis.** (1) Which published studies of harmonic
analysis of symbolic scores measured, on data held out from fitting, the change in accuracy of the chord root, the Roman
numeral, the local key or the identification of non-chord tones when facts about the voices were added to, or removed
from, a model that otherwise reads the same notes: for example which notated voice each note is in, each voice's
melodic interval to its next note, the relative motion of each pair of voices (parallel, similar, contrary, oblique),
or the intervals between voices? Give each change with its size, the corpus, the number of pieces and the split.
(2) Report comparisons that found no gain or a loss in the same way. (3) Where the voices were inferred by a program
rather than read from the notation, was the change measured separately for notated and for inferred voices, and what
was found?

**Question 3 — several heard lines inside one notated voice.** (1) Which published methods infer, within one notated
voice or one staff, several lines that a listener hears (implied polyphony or compound melody, as in solo string or
keyboard writing by Bach; arpeggiated and broken-chord accompaniment), and how were they evaluated: what ground truth,
what unit (each note assigned to a line, or each link from a note to the next note of its line), what measures, and
what figures? Methods that only separate voices the notation already writes are wanted only where they also split a
notated voice. (2) Does any corpus annotate such lines note by note, whether released or only described in a paper,
and what agreement between annotators on such lines has been measured, on which repertoire? We found in July 2026 that
the data of VoiSe (Gray and Bunescu) was never released; please say whether that has changed and name any other.
(3) Has any study used lines inferred in this way as input to a harmonic analysis or to the identification of
non-chord tones, and measured the change on held-out data?

**Question 4 — texture.** (1) How have programs that classify the texture of symbolic scores (for example melody with
accompaniment, homorhythm, polyphony, or the role of each voice or staff) been evaluated against annotations: in what
unit (bar, beat, voice or staff), with what set of labels, what measures, and what figures? (2) What agreement between
annotators on texture labels has been measured, on which repertoire, and how was it computed? (3) Has any study used
texture labels or texture classes to condition or improve a harmonic analysis (chord root, Roman numeral, key or
non-chord tones), and what change was measured on held-out data?

**Question 5 — stock patterns in the voices.** (1) How have programs that find voice-leading schemata or other stock
patterns in symbolic scores (the galant schemata after Gjerdingen, cadential formulae, sequences) been evaluated against
annotated instances: what counts as a found instance matching an annotated one (the same span, an overlapping span, the
same stages in the same voices), with what tolerance in time, what measures, and what figures? (2) What agreement
between annotators on schema instances has been measured, and how? (3) For the DCML schema annotations of the Mozart
piano sonatas: what does their documentation or paper say an annotated instance marks (which notes, which voices, which
stages, and how incomplete or varied instances are written), and has any study used them as the ground truth for a
program, and how?

---

### The measurement-design phase, chapter 5 (the elaborations and the other published facts), five questions, written 2026-12-11

**Sent 2026-12-11; answered the same day; routed in Batch 32 of `reading_pass/research_sorting.md`.** *(Moved here
2026-12-11 by the Cowork sitting that routed the answers, as a staleness fix under the user's rule of 2026-09-22. Former
wording of this line: "Written 2026-12-11 by the Cowork session started 13:52 (`claude-opus-5-5`), not yet sent.")*

**How it was sent (the user's account of 2026-12-11, recorded at his request when the entry was moved; not in the text
below) [relayed].** Not as the single text below the line. The five questions went out on 2026-12-11 as five
standalone texts, one per new Academia chat, run in parallel, because each Academia chat starts with no context and
cannot spawn subagents. Each text carried this entry's context paragraph and fixed answer format, with these changes:
(a) the opening sentence "Five questions for our measurement design, continuing the earlier ones." became "A question
for the design of how we measure the accuracy of a program."; (b) the sentence beginning "Your earlier answers on the
unit of agreement…" was replaced by a list of what we already have answers on (the unit of agreement and how chord
boundaries are graded; splitting a label into components; calibrating chord-root and key probabilities; uncertainty
intervals and paired comparisons; the chord root and the cadential six-four), stated without reference to any earlier
chat; (c) each chat was told to put everything in its own folder `ch5-qN`, the answer as
`ch5-qN/md-ch5-question-N-claims.md`, saved sources under `ch5-qN/sources/` with names beginning `qN-`, or one archive
`ch5-qN.zip`; (d) each answer had to end with a last line `COMPLETE`, or `INCOMPLETE:` followed by what was left out and
why. The question paragraphs themselves were unchanged. The answers are in
`C:\s\ms-antigravity\academia_chat_2026-12-11\ch5-q1\` to `ch5-q5\`, as folders (no archive), and each ends with the
line `COMPLETE` [checked at the files].

**What they serve.** Chapter 5 of `cowork_derived_specification_measurement_design_2026_12_09.md`, next in the order
ruled "B" on 2026-12-09, 09:53 (the rulings log; surface
`ratification_surfaces/cowork_measurement_design_granularity_surface_2026_12_09.md` §1 item 2, whose item 5 sends each
chapter's literature questions to Academia first). Its scope: the elaborations (the suspensions and other non-chord
tones the analysis holds as assignments; ratified §C3.1 and §C4.1 of that file), the chord's quality and bass note,
phrase ends, the cadence and its type, the grouping into sections, the figured bass, the harmonic rhythm, and the
calibration of the published uncertainty; for each, whether any held corpus annotates it. Question 1 serves the
elaborations; question 2 the cadence and its type; question 3 phrase ends and sections; question 4 the bass note, the
quality and the figured bass; question 5 the harmonic rhythm and the calibration. Which held corpora carry each mark is
established at the files, not asked (`records/cowork/measurement_design_ch5/census_chapter5_marks_2026_12_11.tsv` and
its script). Not asked again, because earlier answers hold them: the unit of agreement, the grading of chord boundaries, and
over- and under-segmentation (MD2-Q1); how a label is split into components, quality and inversion among them (MD2-Q2);
calibration methods for chord-root and key probabilities, reliability diagrams and expected calibration error (question
7 of 2026-12-04); uncertainty and paired comparisons (MD2-Q4); the chord root and the cadential six-four (MD3-Q1). Each
answer is checked at its source when a chapter 5 statement first rests on it. **Procedure only: nothing here changes a
specification text or an algorithm.**

**The text to send, below the line, unchanged.**

---

Five questions for our measurement design, continuing the earlier ones. We grade a harmonic-analysis program for
symbolic scores against published human annotations, chiefly the DCML corpora (the Annotated Beethoven Corpus, the
Annotated Mozart Sonatas, the Distant Listening Corpus) and the *When in Rome* corpus in RomanText. Besides the Roman
numeral, the local key and the chord root, which we have defined, the program publishes the non-chord tones it
identifies (suspensions, retardations, passing and neighbor tones, appoggiaturas, pedal points), the chord's quality and
bass note, phrase ends, cadences with their type, the grouping into sections, a continuo figure under a held bass, the
harmonic rhythm, and a probability for each reading it retains. We must now define how each of these is compared with
an annotation. Please answer each question in its own Markdown file, `md-ch5-question-1-claims.md` to
`md-ch5-question-5-claims.md`, in this fixed format: **the answer in brief**, then **one table row per claim**, with the
columns id (`MD5-Q1-C1`, `MD5-Q1-C2`, … for question 1, `MD5-Q2-C1`, … for question 2, and so on), report section, claim
(one sentence, in your words), paper or document (authors, year, title; for a web page or repository document, its
title, its URL and the date you read it), file (the file name of your saved copy, or `not saved`), page (PDF page
counting the first page of the file as 1, and the printed page if it differs; for a web page, the section heading),
quoted sentence (copied exactly, at most 40 words; if no sentence of at most 40 words supports the claim, the shortest
exact passage that does, with its word count; or a table or figure number), and support (`stated`, `partly` or
`inferred`; for `inferred`, write `none` as the quoted sentence). List claims that rest on no source as rows with
`none` as the source and `none` in the file, page and quoted-sentence columns. **Please save a copy of each source you
cite that you can reach, web pages, repository documents and evaluation code included** (a PDF of the page is enough),
so that we can check each quotation; mark the others `not saved`. Where a documentation page, repository file or
evaluation script has changed over time, give the date, release or commit of the version you read. Where a study gives
a number, give it with what it was computed over (which corpus, how many pieces). Your earlier answers on the unit of
agreement and the grading of chord boundaries, on splitting a label into components, on calibrating chord-root and key
probabilities, on uncertainty and paired comparisons, and on the chord root and the cadential six-four, are not to be
repeated. For each question, where you find no study on symbolic scores, please say so and give the nearest practice,
for example from audio, and say that it is from audio.

**Question 1 — non-chord tones.** (1) Where published studies grade a program's identification of non-chord tones in
symbolic scores against a human annotation, what is counted (each note, each onset, or duration), and what is reported
(accuracy, precision and recall, per type or pooled), and how is a correct note given the wrong type (a suspension
called an appoggiatura, a passing tone called a neighbor tone) counted? (2) Which published corpora annotate non-chord
tones note by note, under what definitions of the types, and with what reported agreement between annotators? (3) The
DCML harmony files carry a field of changes to the chord written with the numeral, and a field for pedal points: what
does the DCML standard's documentation say each such mark means and how it is written, and has any study used these marks as a
ground truth for non-chord tones or pedal points, and how?

**Question 2 — cadences.** (1) How do published studies grade where a program places cadences in symbolic scores: as
events matched to annotated cadences, with what tolerance in time (exact onset, beat, bar), and what is reported? Which
moment is the cadence's place in the annotation standards and in the evaluations: the onset of the arrival chord, the
end of the cadential progression, or a span? (2) How is the cadence type graded once the place matches (perfect and
imperfect authentic, half, deceptive, evaded and plagal cadences, and finer kinds such as the DCML standard's half-cadence
subtypes): exact type, a confusion table, or partial credit between related types? (3) What agreement between
annotators on the place and the type of cadences has been measured, on which repertoire, and how was it computed?
(4) What do the DCML standard and RomanText each say about where and how a cadence is written?

**Question 3 — phrase ends and sections.** (1) How do published studies grade phrase boundaries found by a program in
symbolic scores: boundary precision and recall with what tolerance (in notes, beats or bars), or segment-level
comparison; how are phrases that overlap or elide (one phrase's end being the next one's beginning) and nested phrases
handled? (2) The same for the boundaries and labels of larger sections (for example the exposition, development and
recapitulation of a sonata form, or the sections of a fugue): how are boundary placement and section labels graded, and how is a hierarchy of sections compared?
(3) What agreement between annotators on phrase boundaries and on section boundaries has been measured in scores (for
example on folk-song phrase marks, on grouping analyses after Lerdahl and Jackendoff, or on form annotations), on which
repertoire, and how was it computed? (4) What do the DCML standard (its phrase marks, the older single mark and the
newer opening, closing and elided marks) and RomanText (its double bar line within a line) each say a phrase mark
denotes, and where in time it is placed? Audio structural segmentation practice, with its fixed tolerances in seconds,
is wanted only as the nearest practice and marked as from audio.

**Question 4 — the bass note, the quality, and the figured bass.** (1) Where studies on symbolic scores grade the chord's
bass note and its quality as facts of their own, apart from the Roman numeral: is the bass compared as a pitch class, a
spelled note name, or an inversion figure relative to the root; how is a chord whose annotated quality differs only by an
added seventh or by an extension counted; and which vocabularies of qualities are used, with what reasons (the audio
practice of reduced vocabularies, such as major and minor only, sevenths, or inversions, is wanted only as the nearest
practice)? (2) How have programs that identify or realize figured bass been evaluated against a composer's or an
editor's figures (for example the Bach chorales with figured bass): what is the unit, what counts as two figures
agreeing (figures left implicit, such as an omitted 5 or 3; the order and the accidentals of the numerals; figures that
change over a held bass), and what results do the studies report? (3) Has any study compared figured-bass figures with
Roman-numeral annotations of the same music, and what did it find?

**Question 5 — the harmonic rhythm and calibrated readings.** (1) Has any study on symbolic scores graded a program's
harmonic rhythm as a fact in itself (for example the rate of chord change, or the distribution of chord durations,
compared with an annotation's), rather than through boundary precision and recall, and how? (2) Where the ground truth records more
than one acceptable reading at a moment (an annotation with alternative readings, or several annotators), how have
studies checked the calibration of a program's probabilities over readings: against the main reading only, against any
recorded reading, or against the share of annotators; and how is a probability spread over several readings, each
holding for a stretch of the piece, weighted by duration in such a check? (3) How is the calibration of probabilities
for events, such as a cadence or a phrase boundary at a given place, checked when the place itself may be off by a
small distance?

---

### The measurement-design phase, chapter 3 (chord root, Roman numeral, local key and its mode), four questions, written 2026-12-09

**Sent 2026-12-09; answered the same day; routed in Batch 31 of `reading_pass/research_sorting.md`.** *(Moved here
2026-12-09 by the Cowork sitting that routed the answers, as a staleness fix under the user's rule of 2026-09-22.)*

**What they serve.** Chapter 3 of `cowork_derived_specification_measurement_design_2026_12_09.md`, next in the order
ruled "B" on 2026-12-09, 09:53 (the rulings log; surface
`ratification_surfaces/cowork_measurement_design_granularity_surface_2026_12_09.md` §1 item 2). That chapter defines the
components a Roman-numeral label is graded on and how each is compared (handed on by chapter 2's M-S14); the chord root
and the local key with its mode, the axes open item OI-179 names for the ceiling; and the ruled grading conventions 3
(home key and local key both reported), 9 (a modulation finder judged on modulation correctness) and 10 (a tonicization
label not credited as the annotator's modulated numeral) of `docs/rules/gate_and_preset_policy.md`, lines 203 to 207 and
272 to 313. Question 1 serves the root component; question 2 the local-key component and convention 3; question 3
convention 9; question 4 convention 10 and chapter 1's M-S6 (the choice between a key change and an applied chord is the
annotator's). Question 1 (3) also bears on the standing file's Owed item 7 (how the grading tool roots a sharpened vi
or vii in minor), which keeps its own dispatch. Not asked again, because earlier answers hold them: what the DCML
standard and RomanText say about tonicization against modulation (MD1-Q1-C17 to C22, C40 to C42); the MIREX rule of
partial credit between keys (MD1-Q4-C14); mapping a modal reading onto a major/minor key (MD1-Q4); how a label is split
into components and counted correct as a whole (MD2-Q2). Each answer is checked at its source when a chapter 3 statement
first rests on it. **Procedure only: nothing here changes a specification text or an algorithm.**

**The text to send, below the line, unchanged.**

---

Four questions for our measurement design, continuing the earlier ones. We grade a harmonic-analysis program for
symbolic scores against published human Roman-numeral annotations, chiefly the DCML corpora (the Annotated Beethoven
Corpus, the Annotated Mozart Sonatas, the Distant Listening Corpus) and the *When in Rome* corpus in RomanText. We must
now define how the chord root, the Roman numeral and the local key with its mode are compared. Please answer each
question in its own Markdown file, `md-ch3-question-1-claims.md` to `md-ch3-question-4-claims.md`, in this fixed
format: **the answer in brief**, then **one table row per claim**, with the columns id (`MD3-Q1-C1`, `MD3-Q1-C2`, …
for question 1, `MD3-Q2-C1`, … for question 2, and so on), report section, claim (one sentence, in your words), paper
or document (authors, year, title; for a web page or repository document, its title, its URL and the date you read
it), file (the file name of your saved copy, or `not saved`), page (PDF page counting the first page of the file as
1, and the printed page if it differs; for a web page, the section heading), quoted sentence (copied exactly, at most
40 words; if no sentence of at most 40 words supports the claim, the shortest exact passage that does, with its word
count; or a table or figure number), and support (`stated`, `partly` or `inferred`; for `inferred`, write `none` as
the quoted sentence). List claims that rest on no source as rows with `none` as the source and `none` in the file,
page and quoted-sentence columns. **Please save a copy of each source you cite that you can reach, web pages,
repository documents and evaluation code included** (a PDF of the page is enough), so that we can check each
quotation; mark the others `not saved`. Where a documentation page, repository file or evaluation script has changed
over time, give the date, release or commit of the version you read. Where a study gives a figure, give it with what it
was computed over (which corpus, how many pieces). Your earlier answers on what the DCML standard and RomanText say
about tonicization against modulation, on the MIREX rule of partial credit between keys, on mapping a modal reading
onto a major or minor key, and on how a Roman-numeral label is split into components and counted correct as a whole,
are not to be repeated. For each question, where you find no study on symbolic scores, please say so and give the
nearest practice, for example from key or chord estimation on audio, and say that it is from audio.

**Question 1 — the chord root.** Where published evaluations of Roman-numeral analysis or chord labelling of symbolic
scores report agreement on the chord root: (1) how is the root obtained from a Roman-numeral label and its key (by which
rule or code), and is it compared as a pitch class, so that enharmonically equivalent roots such as F♯ and G♭ agree, or
as a spelled note name? (2) How are chords whose root is disputed or not defined treated, in the annotation standards
and in the evaluations: the cadential six-four (written in one tradition as a tonic chord in second inversion and in
another as a dominant with suspended sixth and fourth), the augmented-sixth chords (Italian, French, German), the
Neapolitan sixth, the fully diminished seventh chord (whose four tones can each be read as its root), and a chord whose
root tone is absent? (3) In minor keys, relative to which form of the minor scale do the DCML standard and RomanText
(as music21 parses it) number the sixth and seventh degrees, and what does each write for a chord on the raised or the
lowered sixth or seventh degree; which settings does music21 offer for this; and do evaluation scripts that compare the
two kinds of annotation convert such numerals to roots consistently, or has an error from mismatched conventions been
reported?

**Question 2 — the local key and its mode.** (1) When studies on symbolic scores grade a program's local key against an
annotated local key that changes within a piece, how do they count agreement: exact agreement of tonic and mode, the
tonic alone, partial credit between related keys applied moment by moment, or otherwise; are enharmonically equivalent
keys such as F♯ major and G♭ major counted as agreeing; and what figures and reasons do they give? (2) Do any studies
report key agreement against both the key of the whole piece and the local key in force, and what difference between
the two do they find? (3) Where an annotation allows key labels in modes other than major and minor, how do studies
grade the mode, separately from the tonic or together with it?

**Question 3 — where the key changes.** How do published studies grade where an analysis places changes of key
(modulations), as distinct from moment-by-moment key agreement: (1) by counting detected key changes against annotated
ones, as precision and recall, with what tolerance in time (in beats, bars or seconds), or by comparing the key segments
as wholes (for example segment overlap, or over-segmentation and under-segmentation figures), or otherwise? (2) How is a
detected change to the right key at the wrong place counted, and a change at the right place to the wrong key? (3) How
are the annotation's tonicizations treated when key changes are graded: left out, counted as key changes, or reported
separately? (4) What reasons do the studies give for preferring such a grading to moment-by-moment key agreement, and
what figures do they report?

**Question 4 — a tonicization written against a modulation.** Where an analysis writes an applied chord within the
current key (for example V/V in C major) and the annotation has changed key and writes the same chord as a chord of the
new key (V in G major), or the reverse: (1) how do published evaluations count the case: as an error on the Roman
numeral, with partial credit, as agreement, or reported separately? (2) Do any report, beside the key-relative Roman
numeral, a figure that does not depend on the key, such as the chord's root and quality as pitch classes, so that a key
error and a chord error can be told apart; and what do the two figures show when set side by side? (3) Has the share of
disagreements arising from this case been measured, between a program and an annotation or between two annotators, and
on what corpus? (4) Has any study compared the key that an applied chord points to (G major in V/V in C major) with the
annotator's local key at that moment, as a grading of the key reading itself?

---

### The measurement-design phase, chapter 2 (the common rules of every measurement), five questions, written 2026-12-09

**Sent 2026-12-09; answered the same day; routed in Batch 30 of `reading_pass/research_sorting.md`.** *(Moved here
2026-12-09 by the Cowork sitting that routed the answers, as a staleness fix under the user's rule of 2026-09-22.)*

**What they serve.** Chapter 2 of `cowork_derived_specification_measurement_design_2026_12_09.md`, the next chapter in
the order ruled "B" on 2026-12-09, 09:53 (the rulings log). As `records/cowork/progress.md` (*The step in hand*) lists
it, that chapter states the unit of a measurement; declined cases and denominators (the ruled grading conventions 4 to
6 of `docs/rules/gate_and_preset_policy.md`, lines 208 to 242); grading by direction (convention 7, lines 243 to
253); uncertainty
(#24); held-out data (#20); what L2's score weights are fitted to (`FRAMEWORK.md` DP-P, lines 1267 to 1271); the
observables of B1 to B9 (`FRAMEWORK.md` §10.2); and OQ-M1, how agreement is credited against an annotation that
carries an alternative reading (chapter 1, M-S3 (d)). Question 1 serves the unit, with what chapter 1's M-S2 hands on
(the annotator's harmonic pace differs from piece to piece); question 2 serves OQ-M1 and the per-part grading;
question 3 serves declined cases and denominators; question 4 serves #24; question 5 serves #20 and DP-P. Grading by
direction and the observables of B1 to B9 rest on this project's own record and ask nothing of Academia. Academia's
earlier reports on agreement between annotators (question 1 of 2026-12-06) and on calibrated probabilities (question
7) are not asked again. Each answer is checked at its source when a chapter 2 statement first rests on it. **Procedure
only: nothing here changes a specification text or an algorithm.**

**The text to send, below the line, unchanged.**

---

Five questions for our measurement design. We grade a harmonic-analysis program for symbolic scores (MusicXML) against
published human Roman-numeral annotations, chiefly those of the DCML corpora (the Annotated Beethoven Corpus, the
Annotated Mozart Sonatas, the Distant Listening Corpus) and the *When in Rome* corpus in RomanText. Your earlier
answers told us what those annotations are. We must now state how agreement with them is counted. The program can
decline to give a reading at a moment, and a few of its weights are fitted to annotated data. Please answer each
question in its own Markdown file, `md-ch2-question-1-claims.md` to `md-ch2-question-5-claims.md`, in this fixed
format: **the answer in brief**, then **one table row per claim**, with the columns id (`MD2-Q1-C1`, `MD2-Q1-C2`, …
for question 1, `MD2-Q2-C1`, … for question 2, and so on), report section, claim (one sentence, in your words), paper
or document (authors, year, title; for a web page or repository document, its title, its URL and the date you read
it), file (the file name of your saved copy, or `not saved`), page (PDF page counting the first page of the file as
1, and the printed page if it differs; for a web page, the section heading), quoted sentence (copied exactly, at most
40 words; if no sentence of at most 40 words supports the claim, the shortest exact passage that does, with its word
count; or a table or figure number), and support (`stated`, `partly` or `inferred`; for `inferred`, write `none` as
the quoted sentence). List claims that rest on no source as rows with `none` as the source and `none` in the file,
page and quoted-sentence columns. **Please save a copy of each source you cite that you can reach, web pages and
repository documents included** (a PDF of the page is enough), so that we can check each quotation; mark the others
`not saved`. Where a documentation page, repository file or evaluation script has changed over time, give the date,
release or commit of the version you read. Where a study gives a figure, give the figure with what it was computed
over (which corpus, how many pieces). Your earlier reports on agreement between annotators and on calibrated
probabilities are not to be repeated. For each question, where you find no study on symbolic scores, please say so and
give the nearest practice, for example from chord estimation on audio (MIREX), and say that it is from audio.

**Question 1 — the unit in which agreement is counted.** When published studies evaluate automatic Roman-numeral
analysis, functional-harmony recognition or chord labelling of symbolic scores against human annotations, (1) in what
unit do they count agreement: by duration (in beats, quarter notes, seconds, or fixed frames, and of what frame size),
per annotated label or segment, per note onset or score event, or otherwise; and what reasons or results do they give
for that choice? (2) How do they measure where the analysis places its harmonic boundaries, separately from which
labels it gives: for example boundary precision and recall with a tolerance, directional Hamming distance, or
over-segmentation and under-segmentation measures, with what tolerance? (3) What do they say about how agreement is
affected when the analysis and the annotation label at different harmonic rhythms (for example one label per bar
against one per beat), and about how that should be handled?

**Question 2 — grading the parts of a Roman numeral, and annotations that give more than one reading.** (1) How do
these studies split a Roman-numeral label into parts for grading (for example local key, scale degree, chord quality,
inversion, chord root) and report each part, and how is a label counted correct as a whole? (2) How do they credit a
prediction against an annotation that records an alternative reading for a label (for example a DCML alternative label
written with a dash, the `altchord` column of the Annotated Beethoven Corpus, or an optional key in RomanText): is the
prediction counted correct if it matches either reading, are the two readings weighted, is the alternative ignored, or
otherwise? (3) Where several annotations of the same piece by different annotators exist, how is a prediction graded
against them (best match, average, majority, or otherwise), and what reasons or results are given?

**Question 3 — passages with no harmony, unlabelled passages, and a program that declines to answer.** (1) How do these
evaluations treat a passage the annotation marks as having no harmony (for example `N`, `NC` or the DCML `@none`), and
a passage of the score that the annotation leaves without a label: are such passages counted, left out of the
denominator, or reported separately? (2) How do they treat moments where the evaluated system gives no label (declines,
abstains, or uses a reject option): counted as errors, left out of the denominator with the declined share reported,
or otherwise? (3) Is there published practice for evaluating a system that may decline to answer, such as accuracy at
a stated coverage or a curve of error against coverage (selective classification), in music analysis or music
information retrieval; and which general machine-learning sources define that practice?

**Question 4 — how uncertain an agreement figure is.** When an agreement figure is computed over a corpus of pieces,
the frames or labels within one piece are not independent. (1) How do published evaluations in harmonic analysis or
music information retrieval report the uncertainty of such a figure: for example bootstrap resampling by piece, by
movement or by composer, confidence intervals, or none? (2) How do they test whether two systems, or two versions of
one system, differ on the same pieces (for example paired tests, permutation tests, or the statistical procedures of
MIREX), and what do methodological papers on statistical testing in music information retrieval evaluation recommend
(for example the work of Flexer, or of Urbano, Schedl and Serra)? (3) Where a source reports it, how large must a
difference in agreement be, on a corpus of tens to a few hundred pieces, before it is distinguishable from sampling
noise?

**Question 5 — keeping fitted values apart from the data they are graded on.** For harmonic-analysis, Roman-numeral or
chord-labelling models fitted to annotated corpora: (1) how are training, validation and test sets split (by piece, by
movement, by work, by composer, by corpus), and with what reasons? (2) What leakage between training and test data has
been reported or warned against: for example movements of one work on both sides, transposed copies made for data
augmentation, or the same piece present in two corpora (for example a Bach chorale in a native and in a converted
annotation)? (3) Does any such study fit a small number of combination weights (for example the weights of a few
scoring terms) directly to the evaluation measure rather than by likelihood, and report the difference on held-out
data? (4) What do these studies or general statistical sources say about how many fitted parameters a corpus of a
given size supports, and how was that judged?

---

### The measurement-design phase, chapter 1 (the ground truth), four questions, written 2026-12-09

**Sent 2026-12-09; answered the same day; routed in Batch 29 of `reading_pass/research_sorting.md`.** *(Added
2026-12-09 by the Cowork sitting that routed the answers, as a staleness fix under the user's rule of 2026-09-22: the
user moved this section under* Sent *without a date. The date is taken from the answers' folder,
`C:\s\ms-antigravity\academia_chat_2026_12_09\`, whose files were written on 2026-12-09.)*

**What they serve.** Chapter 1 of the measurement-design specification, ruled "B" on 2026-12-09, 09:53 (the rulings
log; surface `ratification_surfaces/cowork_measurement_design_granularity_surface_2026_12_09.md` §1 item 2). That
chapter states: what counts as the standard; how an annotation's labels are reconciled with ours (the ruled grading
conventions 2 and 8 of `docs/rules/gate_and_preset_policy.md`, lines 193 to 202 and 258 to 271); and which corpora
qualify (principle #9). It rests on what the annotation standards of the corpora say. Those are external sources, and
literature questions go to Academia first (the ratified retrospective's §3 item 1; this queue is Ruling 1 item 4 of the
Academia procedure record). Each answer is checked at its source when a chapter 1 statement first rests on it. **Procedure only: nothing here
changes a specification text or an algorithm.** Agreement between human annotators (principle #21) is not asked again:
Academia's question 1 answered it, routed in Batch 27, and it serves chapter 4.

**The text to send, below the line, unchanged.**

---

Four questions for our measurement design. We grade a harmonic-analysis program, whose key readings can name modes
other than major and minor, against published human Roman-numeral annotations, and we must now state which
annotations count as the standard and how their labels are compared with ours. Please answer each question in its own
Markdown file, `md-ch1-question-1-claims.md` to `md-ch1-question-4-claims.md`, in this fixed format: **the answer in brief**, then **one table row per claim**, with the columns id
(`MD1-Q1-C1`, `MD1-Q1-C2`, … for question 1, `MD1-Q2-C1`, … for question 2, and so on), report section, claim (one sentence, in your words), paper or document (authors, year, title; for a
web page or repository document, its title, its URL and the date you read it), file (the file name of your saved copy,
or `not saved`), page (PDF page counting the first page of the file as 1, and the printed page if it differs; for a
web page, the section heading), quoted sentence (copied exactly, at most 40 words; if no sentence of at most 40 words
supports the claim, the shortest exact passage that does, with its word count; or a table or figure number), and
support (`stated`, `partly` or `inferred`; for `inferred`, write `none` as the quoted sentence). List claims that rest
on no source as rows with `none` as the source and `none` in the file, page and quoted-sentence columns. Sources
include papers, documentation pages, and README or guideline files in the corpora's repositories. **Please save a copy
of each source you cite that you can reach, web pages and repository documents included** (a PDF of the page is
enough), so that we can check each quotation; mark the others `not saved`. Where a documentation page or repository
file has changed over time, give the date, release or commit of the version you read. Your earlier evidence report on
agreement between annotators (`question-1-evidence.md`) is not to be repeated; the four questions below are about
what the annotations are, not how far annotators agree.

**Question 1 — what the annotation standards say they label.** For (a) the DCML harmony annotation standard, as used
in the Annotated Beethoven Corpus (ABC), the Annotated Mozart Sonatas and the Distant Listening Corpus (if these
follow different versions of the standard, please say which version each follows); and (b) the RomanText format as
used in the *When in Rome* corpus of Roman-numeral analyses: what does each standard's own documentation or paper say
about (1) where a label's span ends (for example at the next label, at a barline, or elsewhere); (2) the global key
and the local key: how each is written, and which modes the format allows a key label to name; (3) what the standard
instructs an annotator to do when deciding between a change of local key and an applied chord that tonicizes a degree
without a change of key (we ask what the standard says, not what music theory in general says); and (4) what the
standard says is not annotated, or is optional?

**Question 2 — where the *When in Rome* analyses come from.** For the *When in Rome* corpus: which of its analyses were
written in RomanText from the start, and which were converted from other corpora (the sources may name, for example, DCML corpora or other
published datasets), by what process and by whom; and what, if anything, do the corpus's papers or documentation
report about errors or losses introduced by conversion, and about how the converted analyses were checked? Please answer separately for its Bach chorale analyses if the sources treat them separately.

**Question 3 — how the annotations were checked and corrected.** For the DCML corpora named in question 1 and for
*When in Rome*: what, if anything, do their papers or documentation report about how the annotations were reviewed (for
example by a second person, by automatic checks, or by a published correction process), whether any review is recorded
per piece, and whether corrections have been released as new versions? Please give any reported count or rate of corrected
errors, with what it was counted over. Agreement figures between independent annotators are not asked here.

**Question 4 — grading a modal reading against a major/minor annotation.** When published studies evaluate an
automatic analysis that can name modes other than major and minor (for example Dorian, Mixolydian, Phrygian dominant)
against a ground truth whose key labels are major or minor, how do they map the modal reading onto the ground
truth's key (for example to the parallel major or minor, to the relative major or minor, to the major or minor key
from whose scale the mode is formed, or by some other mapping), and what reasons or results do they give for that
choice? If no study does this, please say so and give the nearest practice you find.
