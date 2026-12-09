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
