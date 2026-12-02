# EXTRACT — Rodríguez-López, Volk & Bountouridis, "Multi-Strategy Segmentation of Melodies" — the voice-leading axis's slice, row 3, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ WHOLE AT THE OBJECT (2026-12-01).** Written under
> `cowork_reading_pass_commission_2026_08_30.md` §4, for the voice-leading axis's reading slice
> (`cowork_axis_slice_derivation_2026_12_01.md`, row 3), in the order of `reading_pass/axis_slice_reading_progress.md` §2.
>
> **The grade.** The PDF has 6 pages, established at the tool (`pdfinfo`: "Pages: 6"). All six were rendered as page
> images in the container and read; the six images were checked to be present (six files, `pg-1.png` to `pg-6.png`),
> not only the call's success. Tables 1 and 2 were re-rendered at a higher resolution and read again, and Table 2 was
> also checked against the layout text layer. The text layer (`pdftotext`) was otherwise used only to check quotations
> and to search for words the paper does not use. **No relay, no web-fetch read.** Page numbers are the printed
> proceedings pages, 207 to 212.
>
> **Why this paper.** Row 3 of the axis's slice, ADMITTED as *"A system combining several single-cue boundary models and
> searching "for the most plausible segmentation of the melody"."* (the derivation's row 3). The derivation's
> duplicate-file note (its item (d)) says the top-level `docs/research_papers/000294.pdf` is this paper and the file of
> the same name in `docs/research_papers/reading_pass_2026_08/` is a different paper. **Page 1 confirms the top-level
> file**: title, the three authors and *"15th International Society for Music Information Retrieval Conference (ISMIR
> 2014)"* as the running header. The subfolder file was not opened.
>
> **Independence.** No earlier extract of this paper exists in `reading_pass/extracts/` or
> `reading_pass/extracts_second_pass/` (both listings read in this sitting). Before opening this paper, this sitting
> read the row 2 extract (Pearce, Müllensiefen & Wiggins 2008) as the model of the form. That extract describes LBDM,
> Grouper and IDyOM, which this paper uses or compares, so where the two papers touch those models this reading is
> **not independent of row 2's**. The row 1 extract was not read in this sitting. `FRAMEWORK.md` §5 was read after the
> paper, at L0's *Given* list, the phrase-reading paragraph, the second-axis section and DP-J and DP-K in §9.
>
> **This extract derives no specification statement, amends no document, opens no code and writes no open-items row or
> decisions-register entry.**

## Identity

M. Rodríguez-López, A. Volk and D. Bountouridis, "Multi-Strategy Segmentation of Melodies". Utrecht University.
*15th International Society for Music Information Retrieval Conference (ISMIR 2014)*, pages 207–212. Licensed CC BY 4.0
(p. 207 footnote).

**File:** `docs/research_papers/000294.pdf` (1,377,039 bytes at the staging result and at `pdfinfo`).

## Claims, labeled

### Purpose (abstract and §1, p. 207)

**[FACT, abstract]** *"At present most melody segmentation models rely on a 'single strategy'"*, meaning they model a
single perceptual segmentation cue; the paper proposes and evaluates a *"'multi-strategy' system"*. It first assesses
the perceptual relevance of a given boundary detection model for a given melody, then *"uses the boundaries predicted by
relevant detection models to search for the most plausible segmentation of the melody."*

**[FACT, §1]** The task addressed is identifying segments resembling the concept of *phrase* in symbolic encodings;
*"Currently automatic segmentation of music into phrases deals mainly with monophony."* Boundary pairing and labelling of
segments are not considered (footnote 1).

**[THEORY, cited by the authors to perception studies, the paper's [3, 6]]** Listeners identify multiple cues even in
short excerpts, and the role and relative importance of the cues *"seems to be contextual"*. The gap cue is thought to
signal the *end* of phrases, the repetition cue the *start*.

**[FACT, §1, the authors' stated contribution]** Combining single-strategy models not previously tested in combination,
and outperforming the state of the art on instrumental folk songs.

### Related work (§2, p. 208)

**[FACT]** Grouper (the paper's [11], Temperley) is described as the best-known multi-strategy model, using temporal
gaps, metrical parallelism and segment length, with dynamic programming over candidate boundaries; *"Grouper relies
entirely on temporal information"*, so it *"might have difficulties segmenting melodies with low rhythmic contrast or no
discernible metric."* ATTA (the paper's [7]) merges gap, metrical and self-similarity cues with manually assigned
importance, over 25 parameters, about 10 minutes per melody to tune, and parameters fixed at initialisation; it was not
included in the evaluation because of its manual tuning (footnote 2).

### The system (§3, pp. 208–209)

**[FACT] Input and output (§3.1).** The input is a melody as temporally ordered note events *e = e_1, …, e_n*, each
represented *"by its chromatic pitch and quantized duration (onset, offset) values"*, and a set of boundaries predicted by
cue models. The output is a set of boundary locations *b_opt* of length *m*, forming segments *S_opt = {s_i}* with
*s_i = [b_i, b_{i+1})*.

**[FACT] Cue models (§3.1.1).** Each cue model turns *e* into attribute sequences, processes them linearly one event at a
time, and outputs a *boundary strength profile*, *"a normalized vector of length n"*; boundaries are its local maxima,
found by peak selection.

**[FACT] Module 1 (§3.2).** *Cue relevance prediction* estimates *P(M | C_i, F_j)*, the performance under measure *M* of
cue model *C_i* given melodic features *F_j*; *M* is **precision**, *"assuming high recall can be achieved by the combined
set of candidate boundaries"*. The *voting scheme* adds the relevance values of candidate boundaries in close proximity
(±1 note event) — and keeps both when boundaries from different cues are ±1 apart, on the assumption that one may mark a
beginning and the other an end. Output: one list of boundary locations *b*, each with its own relevance value.

**[FACT] Module 2 (§3.3).** Takes *b*, *e* and length and contour priors *"computed from a melodic corpus"*, and seeks
the *"'most plausible' set of segments"* among candidate segmentations, under two empirical constraints: segments
deviate little from a typical length, and show a reduced set of prototypical contour shapes. Cost of a candidate
segmentation *S_c* from *t* candidate boundaries: *C(S_c) = Σ_{i=1}^{t−1} T(s_i)* (Eq. 1), with
*T(s_i) = Φ(s_i) + α(Υ(s_i) + Ψ(s_i))* (Eq. 2). Φ is the cost of each candidate boundary (*"the inverse of the relevance
value"*); Υ is −log of the probability of the segment's contour; Ψ is −log of the probability of its length; α is a
*"user defined parameter"* balancing boundary costs against segment costs. (As printed, Υ's definition says "the
deviation of s_k" while the equation indexes *s_i*; recorded, not adjudicated.) Contour is defined in footnote 3 as
*"an overall temporal development of pitch height"*.

### Implementation (§4, pp. 209–210)

**[FACT] Selection (§4.1).** Four cue models, chosen because they had shown relatively high performance and model cues
identified as important in music cognition studies:
- **CM1, gap detection**, *"based on [4]"* (Cambouropoulos's LBDM): a distance metric of local change, peaks at large
  distances. Footnote 4: *"The model employs both pitch and temporal information, but in our tests only temporal
  information is used"*. **[FACT, a difference inside the paper, recorded and not adjudicated]** Table 1 lists CM1's
  attribute set as {cpiv, ioi, ooi}, and cpiv is *"chromatic pitch interval"*.
- **CM2, contrast detection**, based on [9] (Rodríguez-López & Volk 2012, the Jensen-Shannon divergence paper): a
  probabilistic representation of attributes and an information-theoretic divergence between contiguous sections,
  boundaries found by *"recursively locating points of maximal divergence."*
- **CM3, repetition detection**, based on [5] (Cambouropoulos 2006, parallelism): exact-match string pattern search,
  repetitions scored by length, frequency and temporal overlap; peaks at the starting points of salient repetitions.
- **CM4, closure detection**, based on [8] (Pearce, Müllensiefen & Wiggins 2010, *Perception* — the slice's **row
  150**): unsupervised probabilistic learning and prediction of each note's unexpectedness given a finite context;
  *"Candidate boundaries are placed before surprising note events."* Footnote 5: this implementation is *"less
  sophisticated"* than [8]'s, needing a user-set upper limit on context length.

**[FACT] Tuning (§4.2) and Table 1.** The cue models were tuned *"to achieve maximal precision"*: choice of attribute
sequences, model-specific parameters, and peak selection. Peaks are selected by *"the algorithm proposed in [8]"*, which
*"has only one parameter k"*; footnote 7 says it worked better than the alternatives *"for all models but CM3, for which
its own peak selection heuristic worked best."* Table 1, as printed:

| Cue model | Attribute sequence set | Parameters |
|---|---|---|
| CM1 | {cpiv, ioi, ooi} | k = 2 |
| CM2 | {pcls, ioi} | – |
| CM3 | {cp, ioi} | F = 3, L = 3, O = 1, k = 3 |
| CM4 | {cp, pcls, cpiv} | PPM-C, with exclusion; STM: order 5; LTM: order 2; LTM: 400 EFSC melodies; k = 2.5 |

The abbreviations: cp chromatic pitch, ioi inter-onset interval, ooi onset-to-offset interval, cpiv chromatic pitch
interval, pcls pitch class. CM3's F, L and O are not explained in the paper, which refers the reader to the original
publications. **On which melodies the tuning was done is not stated.**

**[FACT] Module 1's predictors (§4.3).** A subset of **200 boundary-annotated melodies "from the melodic corpora used in
this paper"** is run through the cue models to get per-melody precision; precision is partitioned into two categories
(poor, good), the mapping *"selected manually for each cue model"* (footnote 8). Features from the *Fantastic* and
*jSymbolic* libraries, *"over 200"*, were reduced with Weka's *BestFirst* under 10-fold cross-validation to 17 kept
(among them melody length, pitch, interval and duration statistics, *"'tonal clarity'"* and m-type measures).
Classifiers tried: SMO with RBF kernel, K*, Bayesian network, each evaluated by 10-fold cross-validation. Best
performance-to-efficiency: SMO for CM2–CM4, average accuracy **72.21%**; K* for CM1, **66.37%**.

**[FACT] Module 2's priors and α (§4.4).** Eq. 1 is minimised by *"a formulation of the Viterbi algorithm based on [10]"*.
α was tuned manually: *"a value of 0.6 worked best in our experiments"*. The contour prior is a Gaussian mixture model,
one Gaussian per node of a four-node contour model (Fantastic's polynomial contour feature), fitted to **1000 phrases
"selected randomly from the boundary annotated corpora used in this paper"**; the length prior is a Gaussian fitted to
lengths from the same 1000 phrases. A prototype was written in Matlab, R and Python; *"Source files and test data are
available upon request."*

### Evaluation (§5, pp. 211–212)

**[FACT] Corpora (§5.1).** **100 instrumental folk songs** randomly sampled from the Liederenbank collection (LC) and
**100 vocal folk songs** randomly sampled from the German subset of the Essen Folk Song Collection (EFSC). EFSC: about
6000 songs, mostly German, in EsAC and **kern; *"The origin of phrase boundary markings in the EFSC has not been
explicitly documented"*, though they are commonly assumed to coincide with breath marks or lyric phrase boundaries. LC
instrumental subset: about 2500 songs, mainly fiddle, in MIDI and **kern, with two levels of boundary marking — *hard*
(section), from structural marks in the sources, and *soft* (phrase), from *"the musical intuition of two experts
annotators"*; the annotation instructions *"were related to performance practice"* (footnote 15). Whether the two
annotators' agreement was measured is **not stated**.

**[FACT] Measures (§5.2).** Predicted and annotated boundaries as binary vectors; tp, fp, fn; precision, recall, F1. The
first and last boundaries are treated as trivial and excluded; a tolerance of ±1 note event is allowed for tp (footnote
16). The authors note F1 assumes independence between boundaries (footnote 17).

**[FACT] Experiments (§5.3).** The system (COMPLETE) is compared with GROUPER and LBDM, both run *"with their default
settings"* (footnote 18), with each module alone (MOD1ON, MOD2ON), and with *always* and *never*. Significance: a
Friedman test (α = 0.05) on paired F1, then post-hoc Tukey HSD; *"All pair-wise differences among configurations were
found to be statistically significant, except those between MOD1ON and MOD2ON in the vocal set and between LBDM and
MOD2ON in the instrumental set."*

**[FACT, Table 2]** Mean recall / precision / F1, as printed:

| Model | Instrumental R / P / F1 | Vocal R / P / F1 |
|---|---|---|
| COMPLETE | 0.56 / 0.62 / **0.54** | 0.49 / 0.67 / 0.56 |
| GROUPER | 0.81 / 0.31 / 0.44 | 0.60 / 0.62 / **0.61** |
| LBDM | 0.57 / 0.49 / 0.45 | 0.56 / 0.55 / 0.52 |
| MOD2ON | 0.51 / 0.49 / 0.44 | 0.48 / 0.45 / 0.47 |
| MOD1ON | 0.52 / 0.47 / 0.42 | 0.63 / 0.42 / 0.46 |
| always | 0.06 / 1.00 / 0.09 | 0.08 / 1.00 / 0.12 |
| never | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 |

The caption: *"The results presented in this table were obtained comparing predictions to the 'soft' boundary markings
of the LC."* **[FACT, two printed inconsistencies, recorded and not adjudicated]** (a) The caption names only the LC's
soft markings, while the vocal columns are the EFSC set. (b) *always* predicts a boundary at every position (§5.3), which
by the paper's own formulas gives recall 1, but the printed row has recall 0.06 / 0.08 and precision 1.00; row 2's paper
prints *Always* as recall 1.00. The two columns of that row may be transposed; the paper does not say.

**[FACT, §5.3.1, the authors' reading]** F1 is consistently higher in the vocal set than in the instrumental set, which
might mean instrumental melodies are harder, or that relevant cues are not covered by the evaluated models. In the
instrumental set COMPLETE *"outperforms both LBDM and GROUPER by a relatively large margin (≥ 10%)"*; in the vocal set
GROUPER is best. **[FACT, this sitting's arithmetic on the printed values]** The instrumental F1 margins are 0.54 − 0.45
= 0.09 over LBDM and 0.54 − 0.44 = 0.10 over GROUPER; the conclusion calls it *"a considerable (10% F1) improvement"*. As
absolute F1 points, one of the two margins is below 0.10; as relative gains they are about 20% and 23%. Which reading
the paper means is not stated.

**[FACT, §5.3.2]** MOD1ON has much higher recall than precision; MOD2ON has smaller recall–precision differences and
higher F1 than MOD1ON in both sets (significant only in the instrumental set). Footnote 19: with module 1 bypassed,
candidate boundaries into module 2 often exceed the annotated ones by a factor of 2 or 3, and the number of possible
segmentations grows exponentially, *"leading to local minima issues"*.

**[CONJECTURE, the authors']** The large F1 differences between the modules and COMPLETE *"suggest that segmentation at
the phrase level is a perceptual process"* which, though happening in real time (module 1), *"might still require
repeated exposure and retrospective listening"* (module 2).

**[FACT, the authors' manual examination]** On the vocal set module 1 tends to overestimate the importance of cue models;
making it more conservative raises precision and lowers recall with *"no significant improvement"*, which the authors
read as a need to estimate cue relevance *"at a local level, i.e. on subsections of the melody rather than on the whole
melody."*

**[FACT, §6, future work]** Local relevance; a better model of prior segment structure, with Bod's model (the paper's
[2]) hypothesised as an alternative and *"'template' phrase structure forms"*; other genres, including a Jazz melody
corpus the authors are annotating.

**[FACT, not stated] The relation between the fitting data and the evaluation data is not stated on the six pages.** The
200 melodies that train module 1's classifiers and the 1000 phrases that fit module 2's priors are both drawn from *"the
… corpora used in this paper"*; CM4's long-term model is trained on 400 EFSC melodies; α was tuned manually *"in our
experiments"*; the *k* values are called *"optimal"*. Whether any of these overlap the 100 + 100 evaluation melodies is
not said. (Text-layer search: *held* has no hits; the two hits for *cross* are the 10-fold cross-validations inside
module 1's classifier selection and evaluation, not a split of the segmentation evaluation.)

## Measured results, as the paper states them

| What | Corpus | Metric | Value | Where |
|---|---|---|---|---|
| COMPLETE (the system) | 100 instrumental LC folk songs, soft (phrase) markings of two expert annotators | R / P / mean F1 | **0.56 / 0.62 / 0.54** | Table 2 |
| COMPLETE | 100 vocal EFSC German folk songs, EFSC phrase markings (origin undocumented) | R / P / mean F1 | **0.49 / 0.67 / 0.56** | Table 2 |
| GROUPER, default settings | instrumental / vocal, as above | mean F1 | **0.44 / 0.61** | Table 2 |
| LBDM, default settings | instrumental / vocal, as above | mean F1 | **0.45 / 0.52** | Table 2 |
| MOD2ON / MOD1ON | instrumental | mean F1 | **0.44 / 0.42** | Table 2 |
| MOD2ON / MOD1ON | vocal | mean F1 | **0.47 / 0.46** | Table 2 |
| always / never | instrumental; vocal | mean F1 | **0.09 / 0.00; 0.12 / 0.00** | Table 2 |
| Module 1 classifier, SMO (CM2–CM4) / K* (CM1) | 200 annotated melodies from the paper's corpora, 10-fold CV, two precision categories | average accuracy | **72.21% / 66.37%** | §4.3 |

**[FACT, this sitting's arithmetic, recorded so the table is not misread]** The caption says the models are sorted by
mean R, P and F1, and F1 is not recomputable from the printed R and P: for COMPLETE instrumental,
2 · 0.62 · 0.56 / (0.62 + 0.56) = 0.59, against the printed 0.54. So the F1 column is a per-melody mean, as row 2's paper
also prints it. The COMPLETE, MOD1ON and MOD2ON values and the classifier accuracies carry the qualification of the
*not stated* paragraph that closes the claims section (principle #20); GROUPER and LBDM ran at their default settings.

## Coupling facts (mandatory)

*The commission's coupling paragraph speaks of "one layer"; the axis has no layers yet. Applied, as
`reading_pass/axis_slice_reading_progress.md` §1 (c) reads it, to the axis's own neighbour relations: what the method
needs from L0 and from the spine, and what it would hand on.*

**What it ASSUMES about its upstream.** **One melodic line**, as chromatic pitch and quantized onset and offset per note
(§3.1); the attribute sequences of Table 1 (pitch class, chromatic pitch interval, IOI, OOI) are derived from those. Both
corpora are folk melodies, and the paper places phrase segmentation in monophony (§1). Beyond the line, it needs **a
phrase-annotated corpus in the target style** twice — to train module 1's relevance classifiers and to fit module 2's
length and contour priors — and **melodies in the style** to train CM4's long-term model (400 EFSC melodies).
Module 1 also reads **whole-melody global features** (Fantastic, jSymbolic), including one named *"tonal clarity"*. **The words *harmony*, *chord*, *key*, *voice* and *polyphony*
do not occur in the paper as words** (text-layer search, whole-word for *key*); *tonal*
appears only in *"Tonal closure"* (CM4, described by melodic expectation) and the feature name *"tonal clarity"*. Nothing
is said about a line inside a texture.

**What it HANDS downstream.** Module 1: a list of candidate boundary locations, **each with a graded relevance value**.
Module 2 and COMPLETE: **one segmentation** — *"set of segment start positions"* (Figure 1's label), segments
*[b_i, b_{i+1})* tiling the melody. **One level** of phrasing is evaluated, against one level of markings (the LC's soft markings; the
EFSC markings); the LC's hard (section) level is described but not evaluated.

**Its own STATED SCOPE and limits.** Folk melody, instrumental and vocal; 100 melodies per set; relevance estimated over
the whole melody, which the authors themselves name as the limitation to fix; CM1 run on temporal information only
(footnote 4); CM4 a simplified implementation; α hand-tuned; ATTA excluded.

**Against the axis's neighbours, as `FRAMEWORK.md` states them** [checked at §5 and §9 after the paper]:
- **L0's *Given* list** includes *"voice membership, metric position and bar"*. So a per-voice line is available without a
  separation stage, and quantized onset and offset are given. The system's stated input (§3.1) includes no metrical
  position; Grouper, its comparison model, reads metre.
- **The axis's object.** The second-axis section grounds the axis in the fact that melodic phrases tile only *within* one voice (its words, its emphasis).
  Module 2's output tiles one melody, so the method's output form agrees with a per-voice catalogue of spans.
- **L3's phrase ends.** `FRAMEWORK.md` says *"the notated cues lead among the evidence"* for where phrases end at L3.
  This paper's cues are gap, contrast, repetition and closure. The word *rest* is not among CM1's attributes (Table 1:
  cpiv, ioi, ooi); with ooi the onset-to-offset interval, a rest is recoverable as IOI minus OOI [reading — the paper does
  not say so]. The relation between per-voice melodic boundaries and L3's published phrase ends is the one row 1's
  extract routes to the axis's derivation [relayed from row 2's extract, which cites row 1's finding 3; row 1's extract
  was not read in this sitting]; this paper adds nothing that settles it.
- **DP-K (rivals in the same stream, each with its mass)** [reading]: module 2 publishes one minimum-cost segmentation and
  discards the others, while module 1's output is graded. A specification adopting the method would have to keep the
  rival segmentations and their costs as masses rather than take the Viterbi optimum alone; the paper does not discuss
  this, and nothing in it says the costs are calibrated as probabilities.

## What the voice-leading axis's detail specification could adopt, adapt, or must argue against

*(The charter: `FRAMEWORK.md` §5, "The second axis" — the accepted melodic phrase, chord voicing and arrangement,
part-writing, the stock eighteenth-century outer-voice patterns; the boundary row: published facts only across the axes,
neither re-deriving the other's.)*

- **Adopt, as a candidate architecture for the accepted melodic phrase — several single-cue boundary profiles combined,
  then a search over whole segmentations with segment-level priors.** It separates per-note evidence (the cue profiles)
  from per-segment evidence (length, contour), which is the distinction the axis's specification will have to draw
  whatever methods it chooses. Its four cues name four candidate per-line facts: gap (LBDM-type, row 1), contrast
  (divergence between neighbouring sections), repetition (row 1's author, 2006), and closure as unexpectedness (rows 2 and
  150).
- **Adopt, as candidate cues — the contrast and repetition models (CM2, CM3).** They are not in rows 1 and 2; their
  details are in the papers this one cites ([9], [5]), which this reading did not follow.
- **Adapt — the segment priors and α.** Length and contour priors are corpus-fitted, α is hand-set; a specification
  adopting them fits all three under the fit gates with declared held-out data (#20), on this project's material (#9).
- **Adapt — the per-melody cue relevance.** The authors' own finding is that relevance over the whole melody is too
  coarse; the axis's lines are voices in a texture, and the paper says nothing about a line inside a texture (the
  coupling section's search).
- **Must argue against — publishing only the optimum.** As in the coupling section's DP-K item [reading]: the axis's
  publication rule keeps rivals with their masses.
- **Must argue against, or answer — the evaluation basis as a ceiling or target for this project.** Monophonic folk song;
  EFSC markings of undocumented origin; LC soft markings by two annotators with no agreement stated; 100 melodies per set;
  fitting data not stated as disjoint from the evaluation data. Its figures carry no weight as accuracies for the axis
  without a measurement on this project's material (#9, #21).

## ★ Findings, routed and not applied

**(1) Every figure in Table 2 for COMPLETE, MOD1ON and MOD2ON rests on classifiers, priors, α and k fitted or tuned on
data whose relation to the evaluation melodies is not stated** (200 melodies and 1000 phrases drawn from the paper's own
corpora; CM4's 400 EFSC melodies; α and k tuned with no data named). GROUPER and LBDM ran at their default settings.
Any later citation of the system's margin carries that qualification. Routed to measurement design.

**(2) Two printed inconsistencies in Table 2, recorded at the object and not adjudicated:** the caption names only the
LC's soft markings for both sets, and the *always* row's recall and precision contradict the baseline's definition. And
the size of the claimed instrumental margin depends on whether "10%" means absolute F1 points (0.09 and 0.10) or a
relative gain. None of these is a load-bearing figure on a citation list, so no DIVERGES verdict arises; recorded so a
later citation does not repeat the table without them.

**(3) A second phrase-annotated corpus is named: the Liederenbank collection's instrumental subset**, about 2500 songs,
with two levels of markings — structural (hard) and phrase (soft, two expert annotators). Whether this project holds it
is **not checked**; it is off-repertoire and monophonic. Its two annotators might make inter-annotator agreement
computable on that material, but the paper reports no agreement between them (text-layer search: the one hit for
*agree* is about recall and precision). Routed to measurement design, as a
possible off-repertoire bracket on the pattern principle #21's block records — not as a gate corpus. (EFSC was already
named by row 2's finding 2.)

**(4) For row 1's owed second extraction — a third citation of LBDM's venue, which disagrees with row 2's on the
pages.** This paper's reference [4] gives *Proceedings of the International Computer Music Conference (ICMC01)*, pages
232–235, 2001; row 2's extract records that paper's reference [6] as ICMC 2001, pages 17–22. Both are citations, not
read at row 1's object; recorded here, not written into row 1's extract. Routed to row 1's second extraction.

**(5) For row 150's reading — this paper attributes two things to it:** CM4's unexpectedness model and the one-parameter
peak-selection algorithm. Row 2's paper (2008) prints Simple Picker as its own. Whether row 150's algorithm is the same
picker is not established here; noted so that reading looks for it.

**(6) No falsifier.** Nothing read contradicts a CHOSEN design point. DP-J (phrase boundaries are not harmonic
boundaries) is not touched, since the paper uses no harmony. Its one-melody tiling segmentation agrees with the
second-axis section's ground that melodic phrases tile within one voice. The DP-K item above is a requirement on how a
specification would adopt the method, not a contradiction of the design point. **No STOP fires** under the commission's
§6.

## Centrality

**CENTRAL** for the axis's melodic phrase. It is the slice's first method that combines several boundary cues and
chooses among whole segmentations with segment-level priors — the shape of choice the axis's detail specification faces
— and it ties together rows 1, 2 and 150 as components. **A second independent extraction is owed** under the
commission's §4 and is a separate later act; it has not been performed.

## What this extract does NOT do

It derives no specification statement, amends no document (row 1's and row 2's extracts included), opens no code,
touches no measurement tool, corpus or golden, writes no open-items row and allocates no decisions-register identity.
It does not follow the paper's references, and it does not establish the cue models' details beyond what the six pages
print.

## The read-back, recorded

After the sections above were written, the text was read back against the page images and the text layer; the quoted
strings were checked by a read-only script against the reading-order text layer (ligatures and line-end hyphens
normalised), and the file was swept for absolutes (only, never, every, all, none, whole, complete, exhaustive, entirely
and the like), each hit read at its line.

**The quotation check:** every quotation from the paper was found, except two that the script missed for reasons of form
and that were checked by hand: the running header (a line break inside the status block) and Figure 1's label, which is
graphic text and was read at the page image; and the elided *"the … corpora used in this paper"*, whose two parts were found at both of its places (§4.3 *"the melodic corpora used in this paper"*, §4.4 *"the boundary annotated corpora used in this paper"*). The first draft quoted that label as *"a set of segment start positions"*;
the figure has no *"a"*, and the quotation was corrected. The three quotations from `FRAMEWORK.md` were checked at that
file (its lines 321, 578 and the second-axis section). **Changed at the absolutes sweep:** the note under the results
table said *"every value above"* carries the fit qualification; GROUPER's and LBDM's do not, so it now names the
values that do. The coupling section said the method needs a phrase-annotated corpus *"three times over"*; CM4's
long-term model needs melodies, not annotations, so it now says twice plus melodies. *"The system reads no metrical
position of its own"* was narrowed to what §3.1 states as input. Two sentences saying the paper *"says nothing"* about
the melody inside a texture and about annotator agreement now rest on the text-layer searches that support them. At the
read-back of the coupling section, a draft clause that rests *"enter through CM1's IOI and OOI"* was marked as this
side's reading (the paper does not say it), and the clause about row 1's extract was marked as relayed through row 2's.
**Kept, with their reach:** *"All six"* (the six page images, checked present); *"the words … do not occur"* (the
text-layer search over the six pages); *"the paper uses no harmony"* (the same search); *"nothing in it says the costs
are calibrated as probabilities"* (the six pages as read); *"this paper adds nothing that settles it"* (the paper does not
discuss L3-like phrase ends or textures); the paper's own *"All pair-wise differences"* and *"only one parameter"*.

---

*Provenance: written 2026-12-01 by the Cowork sitting booted on
`records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_seventy_seven.md`. The paper was read as page
images rendered from a staged copy in the container. Every value above is the paper's own (#17f, D-431), except the F1
recomputation under the results table and the margin differences in the §5.3.1 note, which are this sitting's arithmetic
on the paper's printed values.*
