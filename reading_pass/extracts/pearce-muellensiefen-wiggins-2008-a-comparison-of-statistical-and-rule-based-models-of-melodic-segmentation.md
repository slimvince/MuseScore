# EXTRACT — Pearce, Müllensiefen & Wiggins, "A Comparison of Statistical and Rule-Based Models of Melodic Segmentation" — the voice-leading axis's slice, row 2, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ WHOLE AT THE OBJECT (2026-12-01).** Written under
> `cowork_reading_pass_commission_2026_08_30.md` §4, for the voice-leading axis's reading slice
> (`cowork_axis_slice_derivation_2026_12_01.md`, row 2), in the order of `reading_pass/axis_slice_reading_progress.md` §2.
>
> **The grade.** The PDF has 6 pages, established at the tool (`pdfinfo`: "Pages: 6"). All six were rendered as page
> images in the container and read; the six images were checked to be present (six files, `pg-1.png` to `pg-6.png`),
> not only the call's success. The text layer (`pdftotext`) was used only to check quotations and to search for words
> the paper does not use. **No relay, no web-fetch read.** Page numbers are the printed proceedings pages, 89 to 94.
>
> **Why this paper.** Row 2 of the axis's slice, ADMITTED as *"A new boundary model "based on information-dynamic
> analysis", compared with existing algorithms on annotated phrase boundaries."* (the derivation's row 2). The file was
> matched by name and size at the folder listing by the previous sitting; **page 1 confirms it**: title, authors and the
> running header *"ISMIR 2008 – Session 1b – Melody"*.
>
> **Independence.** No earlier extract of this paper exists in `reading_pass/extracts/` or
> `reading_pass/extracts_second_pass/` (both listings read in this sitting). This sitting had read the row 1 extract
> (Cambouropoulos, LBDM) before this paper, as the model of the form; LBDM is one of the models this paper compares, so
> this reading is **not independent of row 1's** where the two papers describe LBDM. `FRAMEWORK.md` §5 was read after the
> paper, at L0's *Given* list, the phrase-reading paragraph, the second-axis section and the boundary table.
>
> **This extract derives no specification statement, amends no document, opens no code and writes no open-items row or
> decisions-register entry.**

## Identity

M. T. Pearce, D. Müllensiefen and G. A. Wiggins, "A Comparison of Statistical and Rule-Based Models of Melodic
Segmentation". Centre for Computation, Cognition and Culture, Goldsmiths, University of London. Running header on every
page: *"ISMIR 2008 – Session 1b – Melody"*; pages 89–94.

**File:** `docs/research_papers/PearceMW08.pdf` (196,697 bytes at the staging result).

## Claims, labeled

### Purpose (abstract and §1, p. 89)

**[FACT, abstract]** *"We introduce a new model for melodic segmentation based on information-dynamic analysis of melodic
structure."* Its performance *"is compared to several existing algorithms in predicting the annotated phrase boundaries
in a large corpus of folk music."*

**[FACT, §1]** Two motivations: to see the performance differences between different types of model, and *"to build a
hybrid model that achieves superior performance by combining boundary predictions from different models."*

### Evaluation measures (§2.1, p. 89)

**[FACT]** Precision = TP / (TP + FP), recall = TP / (TP + FN), F1 = 2 · precision · recall / (precision + recall).

### The models described (§2.2, pp. 89–90)

**[FACT] GTTM's grouping preference rules**, as the paper summarises them: a boundary is perceived between two events
whose temporal proximity is less than that of their neighbours *"due to a slur, a rest (GPR 2a) or a relatively long
inter-onset interval or IOI (GPR 2b)"*, or where the transition involves a greater change in register (GPR 3a),
dynamics (3b), articulation (3c) or duration (3d). Some GPRs have been quantified (Frankland & Cohen 2004, the paper's
[14]).

**[FACT] LBDM**, as this paper describes it: a change rule and a proximity rule over independent profiles for pitch, IOI
and rest; *s_i = x_i × (r_{i−1,i} + r_{i,i+1})*, with *r_{i,i+1} = |x_i − x_{i+1}| / (x_i + x_{i+1})* if
*x_i + x_{i+1} ≠ 0 ∧ x_i, x_{i+1} ≥ 0*, and 0 if *x_i = x_{i+1} = 0*; each profile normalised to [0, 1]; weights
*"0.25 for pitch and rest, and 0.5 for ioi"*, *"derived by trial and error"*; and boundaries *"are predicted where the
combined profile exceeds a predefined threshold."* **[FACT, a difference between two papers, recorded and not
adjudicated]** Row 1's paper says local *peaks* in the overall profile indicate boundaries and prints no threshold
value; this paper's summary says the combined profile *exceeding a threshold*, and in its own experiment it processes
LBDM's profile through the peak picker described below (§3.2–3.3).

**[FACT] Grouper** (Temperley 2001): input is each note's onset time, off time, chromatic pitch and level in a metrical
hierarchy; output is *"a single, exhaustive partitioning of the melody into non-overlapping groups"*. Three phrase
structure preference rules: PSPR 1, gap rule (large IOIs and large offset-to-onset intervals, OOI; computed as the sum of
the IOI and OOI divided by the mean IOI of all previous notes); PSPR 2, phrase length (*"prefer phrases with about 10
notes"*, penalty *|(log₂ N) − 3|*); PSPR 3, metrical parallelism. Solved offline by dynamic programming; weights *"through
trial and error"*. Temperley's own evaluation: 65 EFSC melodies, recall 0.76, precision 0.74.

**[FACT] Other models, mentioned and not compared:** Tenney & Polansky; parallelism-based rules; Ferrand et al.'s
melodic density; Bod's supervised data-oriented parsing, F1 = 0.81 on unseen EFSC boundaries, with *"15% of the phrase
boundaries predicted by the Markov-DOP parser cannot be accounted for by Gestalt principles"*.

### IDyOM, the new model (§2.3, pp. 90–91)

**[FACT]** The model outputs conditional probabilities *p(e|c)* of an event given a preceding context. Information content
*h(e|c) = log₂ 1/p(e|c)*; entropy *H(c) = Σ_{e∈ℰ} p(e|c) h(e|c)*.

**[THEORY, the authors' hypothesis, grounded in Meyer 1957 and Narmour 1990 and in statistical-learning experiments]**
*"We propose that boundaries will occur before events for which unexpectedness (h) and uncertainty (H) are high."*

**[FACT] The machinery:** n-gram models; counts for all orders, blended by a weighted sum below a variable order bound
chosen by heuristics to minimise uncertainty, higher orders weighted more; a long-term model trained on a training set
and a short-term model trained incrementally on the melody being predicted, combined by an entropy-weighted
multiplicative scheme; several basic features predicted separately and multiplied, each possibly predicted through
derived features. Full details are deferred to other papers ([9, 23, 24, 26]).

**[FACT] What was used here:** *"we use the model to predict the pitch, IOI and OOI associated with melodic events,
multiplying the probabilities of these attributes together"*; *"we don't use any derived features"*; only *h* is used as
the boundary strength profile; *"The role of entropy (H) will be considered in future work."* **The hypothesis names
both h and H; the experiment tests h alone.**

**[FACT]** IDyOM differs from GPRs, LBDM and Grouper in being based on statistical learning, and from DOP in being
unsupervised.

**[FACT, not stated] How IDyOM's long-term model was trained for this evaluation is not stated on the six pages** — no
training corpus, split or cross-validation is named for the experiment (text-layer search for *cross-valid*, *fold* and
*held* finds nothing relevant; the two uses of *training set* describe the method in general).

### Earlier comparative studies (§2.4, pp. 91–92)

**[FACT]** Melucci & Orio: boundary indications of 17 music scholars on excerpts from 20 works by Bach, Mozart,
Beethoven and Chopin, combined into a ground truth; LBDM outperformed three baselines (fixed groups of 8 and 15 notes;
random groups of 10–20). Bruderer: six Western pop songs, 21 adults, summed indications; LBDM best, the summed GPRs
worst. Thom et al.: 10 melodies, 19 experts, parameters optimised per melody, Grouper tended to beat LBDM; on several
EFSC datasets with parameters optimised per dataset, Grouper mean F1 0.6–0.7, LBDM 0.49–0.56. The authors' judgement:
apart from Thom et al.'s Experiment D, *"there has been no thorough comparative evaluation over a large corpus of
melodies annotated with phrase boundaries."*

### Method (§3, p. 92)

**[FACT] Ground truth (§3.1):** the EFSC database *Erk*, *"1705 Germanic folk melodies encoded in symbolic form with
annotated phrase boundaries which were inserted during the encoding process by folk song experts"*; 78,995 sounding
events, about 46 per melody; about 12% of notes fall before boundaries. *"There is only one hierarchical level of
phrasing and the phrase structure exhaustively subsumes all the events in a melody."* **How many experts annotated each
melody, and whether any agreement was measured, is not stated.**

**[FACT] Simple Picker (§3.2):** to make all models comparable, the strength profile of every model other than Grouper
(which outputs binary boundaries already) is turned into binary boundaries by three principles: *S_n ≥ S_{n+1}*; *S_n > S_{n−1}*; and *S_n* greater than *k* times the weighted standard deviation
of all preceding values plus their weighted mean (the formula on p. 92). *"In practice, the optimal value of k varies
between algorithms."* All models were also made to predict a boundary on the last note of a melody.

**[FACT] The models compared (§3.3):** Grouper (as implemented by Temperley, adapted for Melconv 2 by Klaus Frieler,
footnote 1; outputs binary boundaries, no picker); LBDM as specified by Cambouropoulos with *k* = 0.5; IDyOM, *k* = 2;
GPR2a, 2b, 3a as quantified by Frankland & Cohen, *k* = 0.5; GPR3d, *k* = 2.5; *Always*; *Never*. For each pickered
model *k* *"was chosen from the set {0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4} so as to maximise F1 (and secondarily Recall)"*.
**The paper does not say that k was chosen on data other than the 1705 melodies it reports on**; as printed, the
selection and the evaluation use the same corpus (principle #20 applies to every pickered model's figure).

### Results and discussion (§4–§5, pp. 92–93)

**[FACT, Table 1]** Precision / recall / F1, in order of mean F1: Hybrid 0.87 / 0.56 / 0.66; Grouper 0.71 / 0.62 /
0.66; LBDM 0.70 / 0.60 / 0.63; GPR2a 0.99 / 0.45 / 0.58; IDyOM 0.76 / 0.50 / 0.58; GPR2b 0.47 / 0.42 / 0.39; GPR3a
0.29 / 0.46 / 0.35; GPR3d 0.66 / 0.22 / 0.31; Always 0.13 / 1.00 / 0.22; Never 0.00 / 0.00 / 0.00.

**[FACT]** Sign tests on per-melody F1 among Grouper, LBDM, GPR2a and IDyOM: *"all differences between these models are
significant at an alpha level of 0.01, with the exception of that between GPR2a and LBDM."*

**[FACT] The hybrid:** a logistic regression with Grouper, LBDM, IDyOM and GPR2a as predictors; backwards stepwise
elimination by BIC removed none; sign tests show it achieved better F1 *"on significantly more melodies than each of the
other models."* **How the hybrid was fitted and evaluated — on which melodies, with what held out — is not stated**
(principle #20). The authors attribute its small F1 margin over Grouper to logistic regression optimising log-likelihood,
which weighs positive and negative indications equally, unlike F1; they suggest re-weighting, raw profiles, or boosting.

**[FACT, the authors' reading]** GPR2a's strong performance *"points to the conclusion that rests, perhaps above all
other melodic parameters, have a large influence on boundaries in this melodic style"*; all the high-performing
rule-based models use a rest or gap rule, and IDyOM includes rests in its probability estimation.

**[FACT]** Grouper and LBDM perform comparably to their results in Thom et al.; Grouper lower than Temperley's own 65
melodies; all models lower than Bod's supervised model.

**[FACT, the authors' reading]** An unsupervised model with no music-theoretic rules about phrases performs *"as well as
it does"* against rule-based models; it needs no pre-segmented training corpus, which the authors note matters less for
folk song (large annotated corpora exist) than for styles such as pop.

**[CONJECTURE, the authors', stated as such]** *"the present results provide preliminary evidence that the notion of
expectedness is strongly related to boundary detection in melodies."*

## Measured results, as the paper states them

| What | Corpus | Metric | Value | Where |
|---|---|---|---|---|
| Hybrid (logistic regression over Grouper, LBDM, IDyOM, GPR2a) | EFSC *Erk*, 1705 folk melodies, one level of expert-encoded phrase boundaries | P / R / mean F1 | **0.87 / 0.56 / 0.66** | Table 1 |
| Grouper | same | P / R / mean F1 | **0.71 / 0.62 / 0.66** | Table 1 |
| LBDM, *k* = 0.5 | same | P / R / mean F1 | **0.70 / 0.60 / 0.63** | Table 1 |
| GPR2a, *k* = 0.5 | same | P / R / mean F1 | **0.99 / 0.45 / 0.58** | Table 1 |
| IDyOM (h only; pitch, IOI, OOI), *k* = 2 | same | P / R / mean F1 | **0.76 / 0.50 / 0.58** | Table 1 |
| GPR2b / GPR3a / GPR3d | same | mean F1 | **0.39 / 0.35 / 0.31** | Table 1 |
| Always / Never | same | mean F1 | **0.22 / 0.00** | Table 1 |
| Grouper (Temperley's own) | 65 EFSC melodies | R / P | **0.76 / 0.74** | §2.2 |
| Markov-DOP (Bod, supervised) | unseen EFSC boundaries | F1 | **0.81** | §2.2 |
| Grouper / LBDM (Thom et al., parameters optimised per dataset) | several EFSC datasets | mean F1 | **0.6–0.7 / 0.49–0.56** | §2.4 |

**[FACT, this sitting's arithmetic, recorded so the table is not misread]** The F1 column is the mean of per-melody F1
(the caption: *"in order of mean F1 scores"*), so it is not recomputable from the P and R columns: for the hybrid,
2 · 0.87 · 0.56 / (0.87 + 0.56) = 0.68, against the printed 0.66. Whether P and R are themselves per-melody means or
pooled counts is **not stated**.

## Coupling facts (mandatory)

*The commission's coupling paragraph speaks of "one layer"; the axis has no layers yet. Applied, as
`reading_pass/axis_slice_reading_progress.md` §1 (c) reads it, to the axis's own neighbour relations: what the method
needs from L0 and from the spine, and what it would hand on.*

**What it ASSUMES about its upstream.** **One melodic line** per piece: every model compared takes a monophonic sequence
of notes, and the corpus is monophonic folk melody. IDyOM as run here reads each note's pitch, IOI and OOI; Grouper reads
onset, off time, chromatic pitch and metrical level; LBDM reads interval profiles of pitch, IOI and rest; the quantified
GPRs read the parameters their rules name (rest, IOI, register, duration), as the paper summarises them. **The words
*harmony*, *chord*, *key*, *voice* and *polyphony* do not occur in the paper** (text-layer search); nothing is said about
a line inside a texture. IDyOM's long-term model assumes a training corpus in the target style; the one used here is not
named.

**What it HANDS downstream.** Per note, a boundary strength (LBDM, IDyOM, GPRs) or a binary boundary (Grouper); after
Simple Picker, binary boundaries for every model (Grouper's directly, the others through the picker); the hybrid outputs
binary boundaries from a regression. **One level of phrasing**, as the experiment uses the models and as the corpus is
annotated — no phrase hierarchy and no grouping above the phrase is evaluated.

**Its own STATED SCOPE and limits.** Folk melody; one level; IDyOM tested on *h* only, *H* deferred; derived features not
used; the hybrid's combination method acknowledged as mismatched to F1; rests' influence attributed to *"this melodic
style"*.

**Against the axis's neighbours, as `FRAMEWORK.md` states them** [checked at §5 after the paper]:
- **L0's *Given* list** includes *"voice membership, metric position and bar"* and *"fermatas, ties"*. So a per-voice line
  for any of these models is available without a separation stage, and Grouper's metrical-level input is given.
- **L3 decides where phrases end** across the texture, with *"the notated cues"* leading — fermata, rest, repeat, double
  bar, read at L1 — and cadential evidence weighed. The axis's object is the accepted melodic phrase, whose spans *"tile
  only within one voice"*. These models are per-line methods, so they are candidates for the axis's object; the relation
  between per-voice melodic boundaries and L3's published phrase ends is the one row 1's extract already routes to the
  axis's derivation (its finding 3), and this paper adds nothing that settles it. **This side's reading:** the paper's
  own result that rests dominate in folk melody bears on that relation, because rests are among L3's notated cues; a
  per-voice method that wins on rests would overlap most with what L3 already reads. Whether that holds in this
  project's repertoire is not measured here.

## What the voice-leading axis's detail specification could adopt, adapt, or must argue against

*(The charter: `FRAMEWORK.md` §5, "The second axis" — the accepted melodic phrase, chord voicing and arrangement,
part-writing, the stock eighteenth-century outer-voice patterns; the boundary row: published facts only across the axes,
neither re-deriving the other's.)*

- **Adopt, as a candidate cue for melodic-phrase boundaries — information content under a statistical model of the
  line.** It is unsupervised, reads one voice's notes, and gives a graded per-note value, which fits the project's rule
  that every published fact carries its own mass. Its definition is printed; its model's details are in other papers
  (rows 148 and 150 of the slice are by the same first author; whether they supply those details is for their readings).
- **Adopt, as a stated peak-picking rule — Simple Picker.** Row 1's extract records that LBDM's paper prints no peak rule
  or threshold; this paper prints one, with its parameter *k*. It is a candidate for turning any graded profile into
  decisions, and the axis's specification may equally keep the graded profile and decide nothing.
- **Adapt — the parameter choice.** *k* was chosen per model from a fixed set to maximise F1 on the reported corpus; a
  specification adopting the picker re-fits *k* under the fit gates with held-out data (#20).
- **Must argue against, or answer — the evaluation basis as a ceiling or target for this project.** The ground truth is
  one level of phrase boundaries inserted by encoders into monophonic Germanic folk melodies, with no stated annotator
  count or agreement. It is off-repertoire for the axis's object in contrapuntal writing, where phrase spans overlap
  across voices; its figures carry no weight as accuracies for the axis without a measurement on this project's
  material (#9, #21).
- **Must argue against — the hybrid's figure as a measured improvement.** Its fitting and evaluation data are not
  stated, and its mean F1 equals Grouper's at the printed precision.

## ★ Findings, routed and not applied

**(1) Every pickered model's figure, and the hybrid's, rests on parameters chosen or fitted on the same 1705 melodies as
far as the paper states** (k selected to maximise F1; the hybrid's fitting data not stated; IDyOM's training data not
stated). Any later citation of these figures carries that qualification. Routed to measurement design.

**(2) A phrase-annotated corpus is named: EFSC *Erk*, 1705 melodies, one level, expert-encoded.** Whether this project
holds it is **not checked**; it is off-repertoire and monophonic. Routed to measurement design, as a possible
off-repertoire bracket for the axis's melodic phrase, on the pattern principle #21's block already records for the
ceiling question — not as a gate corpus.

**(3) For row 1's second extraction, two facts this paper supplies about LBDM** — recorded here, not written into row 1's
extract, because they are relayed by citation and not read at row 1's object: (a) this paper's reference [6] gives LBDM's
venue as *Proceedings of the International Computer Music Conference*, pages 17–22, San Francisco, 2001, ICMA — the venue
row 1's extract records as not established; (b) this paper describes LBDM's decision step as a threshold on the combined
profile and runs it through Simple Picker with *k* = 0.5, where row 1's paper speaks of local peaks. Routed to row 1's
owed second extraction.

**(4) The model's hypothesis names entropy *H* as well as information content *h*; only *h* was tested.** Row 150 (the
same authors, 2010) is the slice's next place this may be settled; noted so that reading looks for it.

**(5) No falsifier.** Nothing read contradicts a CHOSEN design point: DP-J (phrase boundaries are not harmonic boundaries)
is not touched — the paper uses no harmony; and its one-line, exhaustive phrase tiling agrees with the second-axis
section's ground that melodic phrases tile within one voice. **No STOP fires** under the commission's §6.

## Centrality

**CENTRAL** for the axis's melodic phrase. It introduces a candidate method (information-content boundaries), prints a
peak-picking rule the slice's row 1 lacks, and is the slice's first comparison of several boundary models on one large
annotated corpus — the kind of figure the axis's measurement design would set a candidate against, with finding (1)'s
qualification. **A second independent extraction is owed** under the commission's §4 and is a separate later act; it has
not been performed.

## What this extract does NOT do

It derives no specification statement, amends no document (row 1's extract included), opens no code, touches no
measurement tool, corpus or golden, writes no open-items row and allocates no decisions-register identity. It does not
follow the paper's references, and it does not establish IDyOM's model details beyond what the six pages print.

## The read-back, recorded

After the sections above were written, the text was read back against the page images and the text layer; the quoted
strings were checked by a read-only script against the reading-order text layer (ligatures and line-end hyphens
normalised), and every one checked was found (the column-interleaved layout extraction had first reported false misses,
and was not relied on); the file was then swept for
absolutes (only, never, every, all, none, whole, complete, exhaustive, fully and the like), each hit read at its line.
**Kept, with their reach:** *"every model compared takes a monophonic sequence"* (the six models of §3.3 and the corpus;
Always and Never take nothing); *"all the high-performing rule-based models"* and *"all differences … significant"* are
the paper's own words; *"exhaustive"* and *"exhaustively"* are the paper's words about Grouper's output and the corpus;
*"the words … do not occur"* rests on the text-layer search, which covers the six pages. *"nothing is said about a line inside a texture"* and *"the paper uses no harmony"* rest
on the same search. **Changed at that check:** the coupling section's first draft said LBDM and the quantified GPRs both
read *"interval profiles"*; the paper describes only LBDM that way, so the GPRs now read *"the parameters their rules
name"*. Simple Picker's sentence said *"every strength profile"*; Grouper is not pickered, so it now excepts Grouper. The
hand-downstream paragraph said *"binary boundaries for every model"* and *"no hierarchy"*; it now says how Grouper differs
and that no hierarchy is *evaluated*, which is what the paper shows. The sentence relating rests to L3's cues was marked
as this side's reading when written.

---

*Provenance: written 2026-12-01 by the Cowork sitting booted on
`records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_seventy_six.md`. The paper was read as page images
rendered from a staged copy in the container. Every value above is the paper's own (#17f, D-431), except the hybrid F1
recomputation in the note under the results table, which is this sitting's arithmetic on the paper's printed P and R.*
