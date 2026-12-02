# EXTRACT — Pearce, Müllensiefen & Wiggins, "The role of expectation and probabilistic learning in auditory boundary perception: A model comparison" — the voice-leading axis's slice, row 150, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ WHOLE AT THE OBJECT (2026-12-01).** Written under
> `cowork_reading_pass_commission_2026_08_30.md` §4, for the voice-leading axis's reading slice
> (`cowork_axis_slice_derivation_2026_12_01.md`, row 150), in the order of `reading_pass/axis_slice_reading_progress.md` §2.
> The commission itself was not re-read in this sitting; the form follows the progress file's §1 (c) and the row 3
> extract, read at its *Coupling facts*, *What the voice-leading axis's detail specification could adopt* and
> *Findings* sections [relayed for the commission's wording].
>
> **The grade.** The PDF has 26 pages, established at the tool (`pdfinfo`: "Pages: 26"). Page 26 is the publisher's
> banner and conditions-of-use page; the paper is pages 1 to 25, printed 1367 to 1391 without a gap. All 26 pages were
> rendered as page images in the container and read; the 26 images were checked to be present (`pg-01.png` to
> `pg-26.png`), not only the call's success. Equation 8 and Table 3 were re-rendered at a higher resolution and read
> again, and Table 3 was also checked against the layout text layer. The text layer (`pdftotext`) was otherwise used only
> to check quotations and to search for words. **No relay, no web-fetch read.** Page numbers below are the printed
> journal pages.
>
> **Why this paper.** Row 150 of the axis's slice: Pearce, Müllensiefen & Wiggins, *Perception* 39, 2010 [relayed from
> entry 1383 §3 step 3, which checked it at the derivation's row 150; the derivation was not opened in this sitting].
> **Page 1 confirms the file**: title, the three authors, *"Perception, 2010, volume 39, pages 1367 – 1391"*, doi
> 10.1068/p6507.
>
> **Independence.** No earlier extract of this paper exists in `reading_pass/extracts/` or
> `reading_pass/extracts_second_pass/` (both listings read in this sitting). Before opening this paper, this sitting
> read the row 3 extract at the sections named above; that extract describes row 3's use of IDyOM-style closure and
> LBDM. After the paper was read, and before the cross-row sentences below were written, the extracts of rows 1, 2, 6, 7
> and 67 were **searched** (not read whole) for the points this extract sets beside them. Row 2's paper is by the same
> authors and describes the same model, so on IDyOM and its peak picker this reading is **not independent of row 2's
> extract**. `FRAMEWORK.md` was **not** opened in this sitting; every statement below about it is relayed from the row 3
> extract's coupling section and is marked so.
>
> **This extract derives no specification statement, amends no document, opens no code and writes no open-items row or
> decisions-register entry.**

## Identity

M. T. Pearce, D. Müllensiefen, G. A. Wiggins, "The role of expectation and probabilistic learning in auditory boundary
perception: A model comparison". Centre for Cognition, Computation and Culture, Goldsmiths, University of London.
*Perception*, 2010, volume 39, pages 1367–1391, doi 10.1068/p6507. Received 4 July 2009, revised 26 August 2010 (p. 1367).

**File:** `docs/research_papers/pearce_mullensiefen_wiggins_2010_perception_auditory_boundary_model_comparison.pdf`
(292,636 bytes at the staging result).

## Claims, labeled

### Purpose (abstract, §1, pp. 1367–1368)

**[FACT] Three stated contributions:** a hypothesis that grouping in auditory perception is determined by perceptual
expectations, tested with an information-theoretic segmentation model; a method for ambiguous stimuli, *"based on
clustering of participants prior to analysis"*; and what the authors call the first comparative analysis of
probabilistic-learning and rule-based models of perceptual grouping in music (abstract). The model is applied to melody but is claimed applicable *"in principle"* to
sequential grouping elsewhere (abstract).

**[FACT] Scope of grouping.** Grouping is distinguished from *fusion* of simultaneous elements and from segregation of
parallel *streams* (Bregman 1990); the groups meant are motifs, phrases, sections (p. 1367). Grouping is called
*"generally agreed to be logically independent from metrical structure"* (Lerdahl & Jackendoff), though the two are
*"often intimately related"* (p. 1368).

**[FACT] Relation to earlier work.** Pearce et al (2010a) evaluated the model against a musicologist's boundaries in 1705
German folk songs and nine existing models; this paper extends it to boundaries from 25 musically trained listeners on
15 melodies (p. 1368).

### Background (§2, pp. 1369–1374)

**[THEORY, cited] GTTM's GPRs** (Lerdahl & Jackendoff 1983): boundaries at slurs or rests (GPR 2a), long IOIs (2b),
greater change in register, dynamics, articulation or duration (3a–3d); GPR 4 intensification, GPR 6 parallelism
(p. 1369). **Narmour's implication–realisation theory**: closure ends melodic structure (p. 1369).

**[FACT, cited] Experimental paradigms** (§2.2): probe-recognition and explicit boundary marking. Frankland & Cohen
(2004) found GPR 2b strong, 2a in one case, no support for 3a and 3d, and proposed a revised 2b (p. 1370). Peretz (1989)
found 3d but not 3a (pp. 1370–1371).

**[FACT] Table 1 (p. 1370)** prints Frankland & Cohen's quantifications of GPR 2a (rest magnitude, semibreve = 1.0),
2b (attack-point), 3a (register change), 3d (length change). §2.3.1: their 2a reflects rests only, not slurs (p. 1371).

**[FACT, cited] LBDM** (§2.3.2, p. 1371): change and proximity rules over profiles for pitch, IOI and rest, Eqs. 1–2;
profiles normalised to [0, 1]; weights *"derived by trial and error (0.25 for pitch and rest, and 0.5 for IOI)"*;
boundaries where the combined profile exceeds *"a predefined threshold"*. Cambouropoulos (2001) is reported as reaching
a recall of 63%–74%, *"although precision was lower at 55%"*.

**[FACT, cited] Grouper** (§2.3.3, p. 1372): input onset, off time, chromatic pitch and metrical level; three PSPRs — gap
(IOI plus OOI over the mean IOI of all previous notes), phrase length (penalty |log₂N − log₂10|, *"chosen ad hoc"*),
metrical parallelism; best analysis by dynamic programming; binary output. Temperley's evaluation: 65 EFSC melodies,
recall 0.76, precision 0.74.

**[FACT, cited] DOP** (§2.3.4, p. 1372): Bod (2001) compared three supervised grammar-learning methods; *"The
best-performing method, data oriented parsing (DOP—Bod 1998), achieved an F1 score of 0.81."*

**[FACT] TP and PMI** (§2.3.5, p. 1373): digram transition probability (Eq. 3) and pointwise mutual information (Eq. 4)
from Brent (1999a); here turned into a boundary-strength profile by Eq. 5 (a local-peak ratio), not Brent's binary rule.

**[FACT, cited] Model comparisons** (§2.3.6, pp. 1373–1374): Melucci & Orio (2002), Bruderer (2008), Thom et al (2002) —
the last with 19 experts on 10 melodies, parameters optimised per melody, and on EFSC datasets Grouper mean F1 0.6–0.7
against LBDM 0.49–0.56 (p. 1374).

### The model (§2.4, pp. 1374–1376)

**[THEORY] The hypothesis:** boundaries are perceived before events whose unexpectedness *h* (information content, Eq. 6)
and whose prediction uncertainty *H* (entropy, Eq. 7) are high (p. 1375). **[FACT] Only *h* is used**: *"In the current
work, we focus on the information content (h), leaving the role of entropy (H) for future work."* (p. 1375).

**[FACT] The machinery:** IDyOM extends the TP model with longer contexts of varying length, combines a long-term model
(prior experience) with a short-term model learned while listening to the current piece, and can combine several
features (pp. 1375–1376). Here, *"the model predicts three basic features of notes: their pitch, IOI and OOI, and
multiplies the probabilities"*; no derived features are used; the boundary profile is the sequence of information
contents (p. 1376). **The model never sees boundaries** (p. 1376).

**[FACT] Training corpus (Table 2, p. 1378):** 152 Canadian folk songs/ballads, 185 Lutheran chorale melodies, 566 German
folk songs; 903 compositions, 50,867 events.

### Peak picking (§2.5, pp. 1376–1377)

**[FACT] Three principles**: *S_n ≥ S_{n+1}*; *S_n > S_{n−1}*; and *S_n* to *"exceed by k standard deviations the mean
boundary strength computed in a linearly weighted window measured in notes from the beginning of the piece to the
preceding event"* (p. 1376), printed as Eq. 8. The weights' form is not printed beyond *"linearly weighted"*. **[FACT]**
The same procedure is applied to every model except Grouper, *k* chosen per model to optimise its performance on the
behavioural data: *"This is the only way in which the output of any of the models is optimised to fit the behavioural
data"* (p. 1377). The paper gives the picker no name and cites no source for it.

**[FACT, this sitting's reading of the printed equation; not adjudicated]** As printed, Eq. 8 places *k* outside a
square root that contains both a weighted squared-deviation term and the weighted mean, i.e. *S_n > k·[variance + mean]^{1/2}*;
the sentence before it describes *mean + k·(standard deviation)*. The two are not the same expression. The deviation term
is also printed as *(w_i S_i − S̄)²*, not *w_i (S_i − S̄)²*.

### Method (§3, pp. 1377–1378)

**[FACT] Participants:** 25 adults, mean age 28.4, recruited at the Institute of Musicology, Hamburg; mean 16.4 years of
playing; all read notation fluently (p. 1377). Musically trained by design (footnote 2).

**[FACT] Stimuli:** fifteen monophonic vocal melodies from popular songs (folk or pop), 39 to 131 note events, mean 83
(p. 1377); chosen from 36 after a pilot in which three expert judges segmented them, *"Melodies with low agreement between
judges were chosen"* (p. 1377); one judge is a co-author (footnote 3). Played as MIDI without lyrics, expressive timing or
dynamics, piano timbre (p. 1377). Appendix Table A1: three melodies from EFSC (E0356, K0059, K0690); genres pop, folk,
hip-hop, rock, ballad; metres 4/4 and 2/4 (p. 1391).

**[FACT] Procedure:** participants marked strong and weak boundaries between notes on paper scores while each melody was
played twice, as a choir director marking phrase boundaries for amateurs; no definition of phrase given (p. 1377).

**[FACT] Implementations (§3.4, p. 1378):** *k* from {0.25, 0.5, 1.0, 1.5, 2.0}; GPR 2a *k* = 0.5, GPR 2b *k* = 1.0, the
other single GPRs and GPR 2b revised 0.25; summed GPRs 1.5; LBDM 0.5 *"implemented and weighted as described in
Cambouropoulos (2001)"*; Grouper via Temperley and Sleator's implementation; TP 0.25, PMI 2 (trained on Table 2's
corpus); IDyOM 1. **For all models, the last note of a melody was taken to be an implicit phrase boundary.** DOP was not
included, no implementation for MIDI being available.

### Results (§4, pp. 1379–1385)

**[FACT] Aggregation:** strong and weak boundaries were merged for all analyses (footnote 5). Inter-participant agreement
by Fleiss's κ, threshold 0.6: above threshold for seven of fifteen melodies; aggregating would have excluded *"eight out
of fifteen melodies, 622 out of 1250 notes"* (p. 1379). The authors read sub-threshold agreement as different valid
strategies, not noise (p. 1379), and argue that majority voting and per-participant averaging both mislead under genuine
ambiguity (pp. 1379, 1381).

**[FACT] Clustering (§4.2, pp. 1381–1382):** hierarchical agglomerative clustering, complete linkage, Kulczynski distance
between participants' segmentations; the dendrogram cut per melody under constraints (up to five clusters, at least three
participants per cluster, Kulczynski distance < 0.5, κ > 0.6). Of 78 clusters, 31 excluded as too small and 6 for κ < 0.6,
leaving 41 (p. 1382; Table 3). Each cluster's segmentation is made by summing its members' marks per note and *k*-means
with *k* = 2 (p. 1382).

**[FACT] Evaluation (§4.3):** *best-only* — for each melody, each model is scored against the cluster that matches it
best by F1; the only free parameter is the picker's *k*, optimised on the behavioural data (p. 1382). Four models above
F1 0.5: Grouper, LBDM, IDyOM, GPR 2a (Table 4). Two-tailed sign tests at α = 0.05: only Grouper against GPR 2a differs
(p. 1383). On melodies 1 and 12 alone (one cluster each), IDyOM outperforms LBDM and Grouper is perfect (Table 5, p. 1383).

**[FACT] Hybrid (§4.4, pp. 1383–1385):** logistic regression on the raw (unpicked) profiles of LBDM, IDyOM and GPR 2a and
Grouper's binary output, against two dependent variables per melody — the cluster with fewest boundaries (phrase level)
and the one with most (subphrase level) (p. 1384). All four predictors significant; BIC backward elimination removes none
(p. 1385). The hybrid against Grouper: phrase F1 0.74 against 0.66, subphrase 0.73 against 0.66 (Tables 8, 9);
*"(marginally) significantly better"* (p. 1385).

**[FACT] Not stated** (searched in the text layer and read at the pages): any matching tolerance (none is stated;
boundaries are described at note positions); how the hybrid's probabilities were turned into binary boundaries for Tables 8 and 9; whether the
implicit final boundary enters the F1 counts; whether the logistic regressions were evaluated on data other than they
were fitted on (the deviance lines give 1249 null degrees of freedom, consistent with one fit over all 1250 notes —
this sitting's reading); the form of the picker's linear weights.

### Discussion (§5, pp. 1385–1388)

**[FACT, the authors' reading]** IDyOM *"performed comparably with the best of the rule-based segmentation models"*
(p. 1386); results broadly comparable with Pearce et al (2010a), where all models did worse, perhaps because here models
were tested on their optimal cluster (p. 1386). Proposed future work: non-musicians, mouse-click marking, boundaries not
marked by rests, a metrically based rather than event-based representation of time, entropy and predictive information
(pp. 1387–1388). They prefer unsupervised to supervised segmentation such as Bod's, *"given the lack of evidence that
segmentation boundaries are explicitly marked in the environment"* (p. 1387).

## Measured results, as the paper states them

| What | Corpus | Metric | Value | Where |
|---|---|---|---|---|
| Grouper (best-only) | 15 melodies, the best-matching participant cluster per melody per model | mean P / R / F1, SD F1 | **0.86 / 0.82 / 0.83, 0.16** | Table 4 |
| LBDM, *k* = 0.5 | same | same | **0.79 / 0.81 / 0.78, 0.11** | Table 4 |
| IDyOM, *k* = 1 | same | same | **0.57 / 0.73 / 0.64, 0.31** | Table 4 |
| GPR 2a, *k* = 0.5 | same | same | **0.70 / 0.54 / 0.58, 0.41** | Table 4 |
| GPRs (summed) / GPR 2b revised / GPR 2b / PMI / TP / GPR 3a / GPR 3d | same | mean F1 | **0.47 / 0.43 / 0.40 / 0.31 / 0.31 / 0.30 / 0.11** | Table 4 |
| Always / Never | same | mean F1 | **0.23 / 0.00** | Table 4 |
| Grouper / IDyOM / LBDM / GPR 2a | melodies 1 and 12 only (one cluster each) | mean F1 | **1.0 / 0.82 / 0.69 / 0.57** | Table 5 |
| Hybrid / Grouper | 15 melodies, phrase-level cluster | mean P / R / F1 | **0.78 / 0.70 / 0.74; 0.60 / 0.77 / 0.66** | Table 8 |
| Hybrid / Grouper | 15 melodies, subphrase-level cluster | mean P / R / F1 | **0.88 / 0.66 / 0.73; 0.77 / 0.62 / 0.66** | Table 9 |
| Inter-participant agreement | 15 melodies, 22–25 participants each | Fleiss's κ ≥ 0.6 | **7 of 15 melodies** | p. 1379 |
| Clusters retained | 15 melodies | κ > 0.6, ≥ 3 participants | **41 of 78** (κ 0.60 to 0.90 per Table 3) | p. 1382, Table 3 |

**[FACT, this sitting's arithmetic, recorded so the tables are not misread]** Table A1's lengths sum to 1250 notes, mean
83.3, matching the text's *"mean length of 83"* and *"1250 notes"*. Table 3's cluster counts reproduce the text: 78 total,
47 with three or more participants, 41 retained and 6 not, provided melody 10's bold κ 0.55 is counted as not retained
(finding (5)). The six two-tailed sign tests of p. 1383 reproduce under a
binomial sign test with ties dropped (12 of 15, 10 of 15, 11 of 14, 10 of 14, 9 of 15, 8 of 13). Every model figure in Table 4
carries the qualification of principle #20 (the cluster chosen per model as the best match; for every model but Grouper
and the two baselines, also the *k* chosen on the same responses), and none carries an uncertainty other than the SD across melodies (#24).

## Coupling facts (mandatory)

*The commission's coupling paragraph speaks of "one layer"; the axis has no layers yet. Applied, as
`reading_pass/axis_slice_reading_progress.md` §1 (c) reads it, to the axis's own neighbour relations: what the method
needs from L0 and from the spine, and what it would hand on.*

**What it ASSUMES about its upstream.** **One monophonic line** of notes, each with pitch, IOI and OOI (IDyOM as run here;
p. 1376); Grouper additionally reads metrical level, LBDM pitch, IOI and rest (pp. 1371–1372, 1384). IDyOM needs **a
training corpus of melodies in the style**, not annotated (Table 2), and is otherwise unsupervised as to boundaries.
Time is event-based; a metrical representation is named as future work (p. 1388). **The words *chord*, *key*, *voice*,
*polyphony* and *metre* do not occur** (text-layer search, whole words); *harmony* and *harmonic* occur only in describing
cited work and the stimuli's lack of *"harmonic accompaniment"* (pp. 1370, 1378, 1385); *tonal* only in GTTM's title, a
reference title and the derived feature *"tonal scale degree"* that this paper does **not** use (p. 1376). Nothing is
said about a line inside a texture.

**What it HANDS downstream.** Per model, a graded boundary-strength profile per note, turned by the picker into **one
binary segmentation**; the hybrid, a per-note probability from logistic regression (its decision step not stated).
Two levels — phrase and subphrase — appear only as two dependent variables for the hybrid (p. 1384); the models
themselves publish one level.

**Its own STATED SCOPE and limits.** Fifteen unfamiliar monophonic melodies, mostly popular, without lyrics, harmony or
expression; 25 musically trained listeners; boundary marking on paper scores, which the authors say may have influenced
the segmentations (p. 1387); *h* only; IDyOM trained on a small corpus that may not match a trained adult's experience
(p. 1388).

**Against the axis's neighbours, as `FRAMEWORK.md` states them** [relayed from the row 3 extract's coupling section;
`FRAMEWORK.md` not opened in this sitting]:
- **L0's *Given* list** includes voice membership, metric position and bar, so a per-voice line is available without a
  separation stage. IDyOM as run here reads no metric position; Grouper, its strongest comparison model, does.
- **The axis's object** (melodic phrases tiling within one voice): each model's output tiles one melody, which agrees in
  form with a per-voice catalogue of spans.
- **L3's phrase ends.** The paper's strongest single rule is the rest rule (GPR 2a, F1 0.58, high SD 0.41, explained by
  melodies without rests; p. 1383), and the authors recommend future work on boundaries *"not indicated by rests, which
  seem to be the most reliable indicators of boundaries"* (p. 1387). This paper adds nothing that settles the relation
  between per-voice melodic boundaries and L3's published phrase ends.
- **DP-K (rivals in the same stream, each with its mass)** [reading]: the paper's own evidence is that for eight of
  fifteen melodies trained listeners split into distinct segmentation strategies, which it treats as equally valid
  (p. 1379). That supports keeping rival segmentations rather than one; the models themselves, through the
  picker, publish one binary segmentation, and IDyOM's *h* profile is graded but is not a probability over segmentations.

## What the voice-leading axis's detail specification could adopt, adapt, or must argue against

*(The charter: `FRAMEWORK.md` §5, "The second axis", relayed from the row 3 extract.)*

- **Adopt, as already recorded at row 2 — information content under a statistical model of the line as a per-note
  boundary cue.** This paper re-runs the same model on perceptual data; the cue's candidacy rests on row 2's extract, and
  this paper adds that it is competitive with rule-based models under the protocol here.
- **Adapt — the picker.** The three principles are stated; Eq. 8's printed form differs from its text (the claims
  section), and the weights are unstated. A specification adopting any picker fixes the form at the object of its
  source and fits *k* under the fit gates with held-out data (#20).
- **Adapt — the two-level hybrid.** Logistic regression over several cue profiles, fitted separately for a phrase level
  and a subphrase level, is a third combination shape beside row 3's and row 7's [relayed from the progress file's one-line accounts of rows 3
and 7: a Viterbi search over cue profiles, and a logistic-regression meta-classifier]; its fit and evaluation are not shown to
  be separate (#20).
- **Must argue against — publishing one segmentation.** As in the coupling section's DP-K item [reading].
- **Must argue against, or answer — the evaluation basis as a ceiling or target.** Fifteen popular and folk melodies
  chosen for low pilot agreement; best-only scoring; *k* fitted on the same responses. Its figures carry no weight as
  accuracies for the axis without a measurement on this project's material (#9, #21).

## ★ Findings, routed and not applied

**(1) The model figures of Tables 4 and 5, and the hybrid's in Tables 8 and 9, rest on choices made on the same responses
they are scored against:** in Tables 4 and 5, the best-matching cluster per model per melody, and for every pickered
model its *k*; in Tables 8 and 9, the hybrid's regression coefficients (one fit over 1250 notes by the deviance lines,
this sitting's reading). Grouper's figures in Tables 8 and 9 involve no fitted choice. The authors state the first two. Routed to measurement design (#20, #24).

**(2) For measurement design and principle #21 — a multi-listener melodic-phrase data set with measured agreement and a
method for ambiguous stimuli.** Fifteen melodies, 22 to 25 trained listeners each, Fleiss's κ per melody and per cluster
(Table 3), and a clustering procedure that keeps distinct strategies instead of voting them away. Whether this project
holds the responses is **not checked**; the paper states no public release (text read at pp. 1377–1391). It is
off-repertoire (popular and folk melody, piano timbre) and was **selected for low agreement** (p. 1377), so its κ values
are not a ceiling for any repertoire. Routed to measurement design, as a method and as a possible off-repertoire bracket
on the pattern principle #21's block records — not as a gate corpus.

**(3) For row 3's finding (5) — what row 150 prints.** Row 3's extract records row 3's paper attributing to row 150 its
closure-as-unexpectedness model and the one-parameter peak-selection algorithm. Row 150 prints an unexpectedness model
(IDyOM's *h*, pitch, IOI and OOI) and a one-parameter picker (§2.5), giving the picker no name and citing no source.
**Searched at row 2's extract:** Simple Picker is recorded there with the same three principles in words (*S_n ≥ S_{n+1}*,
*S_n > S_{n−1}*, and *k* times the weighted standard deviation of preceding values plus their weighted mean, *"the formula
on p. 92"*). So in words the two pickers agree; whether row 2's printed formula has the form of row 150's Eq. 8 is for
row 2's object (row 2's extract does not print the formula). Recorded, not written into row 3's or row 2's extract.

**(4) For row 2's finding (4) — entropy.** Row 2's extract notes that the hypothesis names *H* as well as *h* and that row
150 is the next place it may be settled. **It is not settled here**: row 150 also uses *h* only and leaves *H* for future
work (p. 1375).

**(5) Printed inconsistencies, recorded at the object and not adjudicated.**
- Eq. 8 against its own sentence (the claims section).
- Table 3, melody 4: 23 participants, retained clusters of 6, 5 and 4 (κ 0.74, 0.64, 0.60, all bold) give 8 excluded by
  arithmetic; the table prints 9 (checked against the layout text layer).
- Table 3, melody 10: the whole row is bold, including κ 0.55 (below the caption's 0.6 threshold) and the excluded count
  8; the text's count of 41 retained clusters reproduces only with 0.55 not retained.
- Table 3 bolds two values of exactly 0.60 (melodies 4 and 15) under a caption saying *"above the threshold of 0.6"*.
- Table 5 has a row *GTTM* where Table 4 has *GPRs*; Table 9's column is headed *"Mean FT"*.
- Thom et al is cited as *"(2001)"* on p. 1379 and as 2002 elsewhere; the reference list has 2002 only. The same sentence
  says *"phase judgments"* for phrase.
- The hybrid's sign tests: *g* = 0.3 with *p* = 0.05, and *g* = 0.32 with *p* = 0.03 (p. 1385). Under the two-tailed sign
  test that reproduces the six tests of p. 1383, no count of 15 or fewer melodies gives these pairs; they reproduce
  one-tailed (8 of 10, *p* = 0.055; 9 of 11, *p* = 0.033). The text does not state the tails for these two [this sitting's
  arithmetic]. None is a load-bearing figure on a citation list, so no DIVERGES verdict arises.

**(6) For row 1's owed second extraction — an eighth citation of LBDM, and a figure to check.** Reference: Cambouropoulos,
2001, *Proceedings of the International Computer Music Conference* (San Francisco, CA: ICMA) pp 17–22 (p. 1389). **Searched:**
row 2's extract records the same venue and pages; row 7's extract records ICMA 2001, San Francisco, pp. 17–22. LBDM's
weights here (0.25 pitch and rest, 0.5 IOI) agree with row 1's extract. This paper reports LBDM's recall as 63%–74% with
precision *"lower at 55%"*; row 1's extract records Found / Extra of 63% / 45% at default settings and 74% / 49% tuned.
Whether *Extra* is one minus precision, and so whether 55% holds for both, is for row 1's object. Recorded, not written
into row 1's extract.

**(7) For rows 2 and 67's second extractions, and the reading of Bod 2001 — the name of the 0.81 method.** This paper
calls the best of Bod's three methods *"data oriented parsing (DOP—Bod 1998)"*, F1 0.81 (p. 1372). **Searched:** row 2's
extract records *"Markov-DOP"*, F1 0.81; row 67's extract records Bod's (2001b/c) *hybrid DOP-Markov* parser at 80.7% F.
So this paper names plainly as DOP what rows 2 and 67's papers name a hybrid. Its reference is Bod 2001, *Journal of New
Music Research* 30, 27–37. Temperley's Grouper figures here (65 melodies, recall 0.76, precision 0.74) agree with row 2's
extract and are consistent with row 67's extract's 75.5% of boundaries on 65 songs [the recall reading is this sitting's].

**(8) For row 6 — two consistent citations.** The sentence on Thom et al's agreement (F1 0.14 to 0.82 for phrase, 0.35 to
0.8 for subphrase; p. 1379) agrees with row 6's extract's Exp A ranges (0.14 to 0.82 / 0.35 to 0.80). The reference gives
Thom, Spevak, Höthker, ICMC 2002, San Francisco, ICMA, pp 65–72 (p. 1391), the same venue and pages as row 7's extract
records. Recorded, not written into row 6's extract.

**(9) For the repertoire question — the training corpus includes 185 Lutheran chorale melodies** (Table 2). Which chorale
collection, and whether it overlaps this project's gate chorales, is **not stated** and not checked. Recorded because any
later use of a model trained on this corpus and measured on chorales would have to establish disjointness first (#20).

**(10) No falsifier.** Nothing read contradicts a CHOSEN design point. DP-J (phrase boundaries are not harmonic
boundaries) is not touched, since the paper uses no harmony. The paper's per-melody tiling agrees with the second-axis
section's ground that melodic phrases tile within one voice [relayed]. Its evidence of several valid segmentations per
melody agrees with DP-K. **No STOP fires** under the commission's §6.

## Centrality

**NOT CENTRAL** [reading, open to the user]. Its method for the axis — IDyOM's information content as a boundary cue and
the three-principle picker — is row 2's, by the same authors, already extracted and judged central there [checked at the progress file's §3 table]; what this
paper adds is an evaluation on perceptual data, a two-level logistic-regression hybrid, and a clustering method for
ambiguous annotations, all of which go to measurement design or stand as a combination shape beside rows 3 and 7 [relayed, as above].
**The doubt, stated:** the two-level hybrid and the evidence for distinct valid segmentation strategies bear directly on
how the axis publishes rivals (DP-K) and on phrase against subphrase levels, and a reader weighing those as method rather
than measurement could call it central. If the user overrules to CENTRAL, a second independent extraction becomes owed
under the commission's §4, as a separate later act.

## What this extract does NOT do

It derives no specification statement, amends no document (rows 1, 2, 3, 6, 7 and 67's extracts included), opens no
code, touches no measurement tool, corpus or golden, writes no open-items row and allocates no decisions-register
identity. It does not follow the paper's references, and it does not establish IDyOM's details beyond what these pages
print.

## The read-back, recorded

After the sections above were written, the text was read back against the page images and the text layer; the quoted
strings were checked by a read-only script against the reading-order text layer (ligatures and line-end hyphens
normalised), and the file was swept for absolutes (only, never, every, all, none, whole, complete, exhaustive, entirely
and the like), each hit read at its line.

**The quotation check:** every quotation from the paper was found, except two that the script missed for reasons of form
and that were checked by hand: the running header, whose dash the text layer renders as *^* (read at the page image),
and the entropy sentence, where the text layer spaces *"(H )"*. Two quoted strings are from row 2's extract, not the
paper (*"the formula on p. 92"*, *"Markov-DOP"*), and were found in that extract.

**Changed at the absolutes sweep:** the purpose paragraph called this *"the first comparison"* in this sitting's voice;
it is the authors' claim and now says so. The *not stated* paragraph said *"only exact note positions appear"*; that is
wider than a search for tolerance words can support, and it now says none is stated. The results note said Table 3 has
*"41 bold"*; with melody 10's bold 0.55 it has 42, so it now names the condition. The same note and finding (1) said
*"every"* model figure carries the *k* qualification; Grouper and the baselines have no *k*, and Grouper's Tables 8 and 9
figures involve no fitted choice, so both now name what carries what. *"direct support"* in the DP-K item was narrowed to
*"supports"*. At the read-back of the cross-row sentences, the two references to row 3's and row 7's combination shapes
rested on the progress file's one-line accounts rather than on those rows' extracts; they are now marked relayed and kept
to the accounts' own words. **Kept, with their reach:** *"All 26 pages"* (the 26 images, checked present); *"do not
occur"* (the whole-word text-layer search over the 26 pages); *"the paper uses no harmony"* (the same search and the
pages); *"Nothing is said about a line inside a texture"* (the pages as read); *"no count of 15 or fewer melodies"* (the
script enumerated every count up to 15); the paper's own *"the only way"* and *"all component predictors"*.

---

*Provenance: written 2026-12-01 by the Cowork sitting booted on
`records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_eighty_three.md`. The paper was read as page
images rendered from a staged copy in the container. Every value above is the paper's own (#17f, D-431), except the
arithmetic recorded under the results table and in finding (5), which is this sitting's on the paper's printed values.*
