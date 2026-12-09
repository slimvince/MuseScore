# The question queue for Academia

> **What this file is.** The queue of Ruling 1 item 4 of
> `records/cowork/rulings/cowork_rulings_2026_12_06_academia_procedure_sitting.md` (the standing file §2 item 30),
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
  written before its surface is ratified could ask about a gap the ratification changes].

## Waiting to be sent


---


## Sent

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
