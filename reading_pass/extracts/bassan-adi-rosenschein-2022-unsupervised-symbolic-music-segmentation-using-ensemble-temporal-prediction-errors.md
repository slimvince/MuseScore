# EXTRACT — Bassan, Adi & Rosenschein, "Unsupervised Symbolic Music Segmentation using Ensemble Temporal Prediction Errors" — the voice-leading axis's slice, row 62, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ WHOLE AT THE OBJECT (2026-12-01).** Written under
> `cowork_reading_pass_commission_2026_08_30.md` §4 (the commission itself not re-read in this sitting [relayed through
> `reading_pass/axis_slice_reading_progress.md` §1 (c) and the row 3 extract]), for the voice-leading axis's reading
> slice (`cowork_axis_slice_derivation_2026_12_01.md`, row 62), in the order of the progress file's §2.
>
> **The grade.** The PDF has 5 pages, established at the tool (`pdfinfo`: "Pages: 5"); page 5 is the references. All five
> were rendered as page images in the container and read; the five images were checked to be present (five files,
> `pg-1.png` to `pg-5.png`), not only the call's success. Equation 2 and Tables 2 and 3 were re-rendered at a higher
> resolution and read again, and every table (1 to 6) was checked against the layout text layer. The text layer
> (`pdftotext`) was otherwise used only to check quotations and to search for words. **No relay, no web-fetch read.**
> Page numbers below are the PDF's pages, 1 to 5; the paper prints none.
>
> **Why this paper.** Row 62 of the axis's slice, *Unsupervised Symbolic Music Segmentation using Ensemble Temporal
> Prediction Errors*, arXiv 2207.00760 (the derivation's row 62, as entry 1381 §3 item 3 records it [relayed]). **Page 1
> confirms the file** `docs/research_papers/bassan_2022_unsupervised_symbolic_music_segmentation_ensemble_temporal.pdf`:
> the title, Shahaf Bassan, Yossi Adi and Jeffrey S. Rosenschein, Hebrew University of Jerusalem, and the arXiv margin
> stamp *"arXiv:2207.00760v1 [cs.SD] 2 Jul 2022"*.
>
> **Independence.** No earlier extract of this paper exists in `reading_pass/extracts/` or
> `reading_pass/extracts_second_pass/` (both listings read in this sitting). Before opening the paper, this sitting read
> the row 3 extract whole, as the model of the form. After the paper was read, the extracts of rows 2, 7 and 8 were
> **searched, not read whole**, for the points where this paper's Table 2 quotes their papers or is quoted by them; every
> statement below about those rows rests on those searches and is marked relayed. `FRAMEWORK.md` was **not** opened in
> this sitting; the coupling section uses its words only as the row 3 extract quotes them, marked relayed.
>
> **This extract derives no specification statement, amends no document, opens no code and writes no open-items row or
> decisions-register entry.**

## Identity

S. Bassan, Y. Adi and J. S. Rosenschein, "Unsupervised Symbolic Music Segmentation using Ensemble Temporal Prediction
Errors". Hebrew University of Jerusalem. arXiv:2207.00760v1 [cs.SD], 2 July 2022. Funded in part by Israel Science
Foundation grant 1340/18 (p. 4). **The five pages name no conference**; the words *Interspeech* and *Incheon* and the
name *ETPR* do not occur (text-layer search). Row 8's paper cites this work as ETPR, Interspeech 2022, Incheon (entry
1381 §3 item 3 [relayed]); that the arXiv text is the conference version is not established at this object.

**File:** `docs/research_papers/bassan_2022_unsupervised_symbolic_music_segmentation_ensemble_temporal.pdf` (1,622,664
bytes at the staging result and at `pdfinfo`).

## Claims, labeled

### Purpose (abstract and §1, p. 1)

**[FACT, abstract]** An unsupervised method for segmenting symbolic music, *"based on an ensemble of temporal prediction
error models"*: during training each model predicts the next token; at test time *"we perform a peak detection algorithm
to select segment candidates"*, and the predictions of the models in the ensemble are aggregated into the final
segmentation. The authors claim state-of-the-art performance *"on the Essen Folksong dataset under the unsupervised setting
when considering F-Score and R-value"*, and state that the method *"is inferior to the supervised setting"*.

**[FACT, §1]** The motivation: labelled segmented symbolic datasets are scarce, annotation being time-consuming,
expensive and subjective; segmentation by temporal prediction errors — detecting peaks in the error curve of a model
trained to predict a sequence frame by frame — was first tested on character-based text and more recently on phoneme and
word speech segmentation (the paper's [11]–[16]).

**[FACT, §1, the stated contributions]** (i) the first use of temporal prediction error models for symbolic music phrase
segmentation; (ii) state-of-the-art unsupervised results on F-Score and R-Value on Essen; (iii) ensemble learning as a way
to enhance temporal prediction error methods.

**[FACT, §1, definitions as printed]** *Musical phrase* is defined as *"a unit of musical meter that has a complete
musical sense of its own"*, citing GTTM ([17]); *bar* and *time signature* are given their notational meanings.

**[FACT, §1]** Certain boundaries *"can be subjective or ambiguous"*, which the authors say several studies comparing the
segmentations of listeners and musicians have shown ([3]–[7]).

### Related work (§2, pp. 1–2)

**[FACT]** Rule-based models named: Tenney & Polansky, Grouper, GTTM's grouping rules and their quantification, Narmour's
Implication-Realization and its quantification, Rodríguez López ([24], his 2016 thesis) and Cenkerová ([8]), and LBDM
([25]), described as working on local changes in pitch, IOIs and rests, and as not identifying changes from the
prediction errors of a learned model. Learned models named: DOP-Markov ([9]), Juhász's maximum-entropy model ([26]),
IDyOM ([1]), an RBM ([32]), CNN or LSTM with a CRF for supervised boundary learning ([33], [34]). Speech work using
temporal prediction errors: Michel et al. ([13]), Wang et al. ([14]), Kreuk et al. ([15]).

### The model (§3, pp. 2–3)

**[FACT] Two components, trained separately and cascaded at inference (§3):** a temporal prediction model that predicts
the next symbolic representation from the previous ones, *"similar to a language modeling task"*; and a peak detection
algorithm that takes segmentation scores and outputs boundaries.

**[FACT] Input representation (§3.1).** An input file is *x = (x_1, …, x_t)*, *1 ≤ t ≤ T*, *T* varying between inputs.
Each *x_t* is four scalars *x_{t,1}, …, x_{t,4} ∈ {0 … 128}*, *"where these corresponds to different states of the note
(128 represents the 128 possible unassigned midi values)"* (as printed). The four are: i) a note burst at the beginning of
a bar; ii) a note burst in the middle of the bar; iii) a note continuation at the beginning of a bar; iv) a note
continuation in the middle of the bar. Each note is sampled at a constant rate α (*"e.g., 8th notes, 16th notes"*). **How
a rest is encoded is not stated** [reading: plausibly all four at the unassigned value; the paper does not say].

**[FACT] Objective and network (§3.1).** Given a training set *S = {x_i}_{i=1}^n*, minimise
*ℓ(S) = Σ_i Σ_t ℓ(x_t^i; x_{0…t−1}^i)* (Eq. 1), *ℓ* the negative log likelihood. An embedding layer, an LSTM with one
hidden layer, a linear projection and a softmax; trained by back-propagation through time.

**[FACT] Peak detection (§3.2).** At inference the per-time-step loss of Eq. 1 is computed; the first several time steps
are ignored (following [13]), their number not stated. The losses are smoothed (following [35]) by Eq. 2, read at the
high-resolution image:
*nℓ(j) = max(0, a·ℓ(x_{j+1}^i; ·) + ℓ(x_j^i; ·) − ℓ(x_{j−1}^i; ·) − b·ℓ(x_{j−2}^i; ·))*,
*a* and *b* being *"two more hyper-parameters added to stabilize the peak prediction procedure"*; their values are not
stated. Peaks are found on the normalised losses by controlling the prominence δ, set per song by binary search so that
the number of peaks stays below a threshold, *"the number of bars in the song divided by 2"*.

**[FACT] Constraint search (§3.2).** Two constraints: i) *Pause* *"selects boundaries after musical rests and doesn't
select peaks within a range of distance Δ from each rest"*; ii) *Bar* *"selects loss peaks only if they are at the
beginning of a bar"*. For a song with an anacrusis, the bar notation is shifted *"such that the first strong beat occurs
on the first onset"*. Δ's value is not stated.

**[FACT] Ensemble (§3.3).** *"We follow the ensemble approach by training k different models for each time-signature
independently."* The segment candidates of all models are united, sorted by the number of votes, and output from the top
until all are taken or the threshold (bars divided by 2) is reached. *k* is not stated. (§4.5 describes *Multi-Temp* as *"a
separate model for each time signature"* and the full method as aggregating *"a few different models for each time
signature separately"*.)

### Experiments (§4, pp. 3–4)

**[FACT] Dataset (§4.1).** The Essen Folksong Collection ([36]): *"6,236 European folksongs in a symbolic format, most of
them from Germany"*, *"annotated by musical experts, containing phrases boundaries at the note level"*. *"We used the
standard train/test split, where we randomly sampled 10% of the training set for validation."* **Which split is "the
standard" one is not cited or described, and the size of the test set is not stated.** Six time-signature groups;
Table 1 gives the corpus distribution: 4/4 26.65 %, 2/4 22.03 %, 3/4 20.44 %, 6/8 13.00 %, 3/8 5.22 %, other 12.56 %
(these sum to 99.9, this sitting's arithmetic).

**[FACT] Evaluation function (§4.2).** Precision, recall and F1, following [8], [9], [15] and [13]; and the R-value of
[39], to counter F1's sensitivity to over-segmentation, printed as Eq. 3:
*R-value = 1 − |r_1| − |r_2|*, *r_1 = √((1 − R)² + OS²)*, *r_2 = (−OS + R − 1)/√2*, *OS = R/P − 1*. *"For a fair comparison
we calculate the R-values based on the mean precision and recall in all settings."* **No matching tolerance is stated**
(text-layer search: no hit for *toleran*); the corpus annotation is described as *"at the note level"*.

**[FACT, this sitting's arithmetic on the printed values] Eq. 3 as printed does not reproduce the printed R-values; the
same formula with the two distances halved, 1 − (|r_1| + |r_2|)/2, does for 28 of the 31 distinct printed
precision–recall–R-value triples (Tables 2 to 5; *Single-Temp* appears in both Tables 4 and 5 and is counted once)** —
within the range the rounding of the printed precision and recall allows for Table 2's whole-number rows, and to within
0.02 for the two-decimal rows. For "Ours", Eq. 3 as printed gives 63.2 against the printed 82; the halved form gives
81.6. Three triples are not reproduced by the halved form either: *Grouper without meter* (71.96 against 68; 71.5 to 72.4
over the rounding range) and *ΔIOI, Meter Finder, Pause* (67.56 against 63; 66.5 to 68.6) in Table 2, about four points
off; and Table 5's *Bars,Pause* (19.51 against 19.06). Whether [39] defines the halved form was **not checked** ([39] not
read). Recorded, not adjudicated.

**[FACT] Setup (§4.3).** *"We launch a grid search over learning rate, batch size, and input sequence length and used the
best configuration over the held-out set."* Two input pipelines: transposing each song by 5 semitones, or *"scaling all
songs to the same musical key"*. ADAM, one hidden layer, dropout 0.2. **Which set "the held-out set" is — the 10 %
validation split or the test split — is not stated, nor the criterion of the grid search.** The selection of α, *a*, *b*,
Δ, *k*, the number of ignored steps and the threshold rule is not described.

**[FACT, Table 2, p. 3]** As printed; the caption: *"Results are listed in increasing order by F-score per setting. Since
some of the models are rule-based they were evaluated on the entire data-set and thus denoted by: *"*. The ordering holds
within each group (checked).

| Group | Model | Precision | Recall | F-Score | R-Value |
|---|---|---|---|---|---|
| Rule based | ΔIOI* [8] | 79 | 54 | 58 | 67 |
| | Pause* [8] | 98 | 48 | 60 | 63 |
| | Meter* [19] | 59 | 70 | 61 | 65 |
| | Meter Finder* [37] | 70 | 64 | 64 | 72 |
| | LBDM* [25] | 81 | 60 | 65 | 71 |
| | Grouper without meter* [19] | 68 | 66 | 66 | 68 |
| | ΔIOI, Meter Finder, Pause* [8] | 64 | 81 | 68 | 63 |
| | Grouper with meter* [19] | 77 | 73 | 74 | 78 |
| Unsup. | IdyOM [1] | 76 | 50 | 58 | 64 |
| | RBM (10-gram) [32] | 83 | 50 | 60 | 64 |
| | Hybrid IdyOM [38] | 87 | 56 | 66 | 69 |
| | ΔIOI Compound (BIC) [8] | 92 | 68 | 75 | 77 |
| | **Ours** | 77 | **81** | **77** | **82** |
| Sup. | Ripper [30] | 78 | 63 | 69 | 73 |
| | RandomForest [30] | 83 | 69 | 76 | 77 |
| | DOP-Markov [9] | 77 | 86 | 81 | 81 |
| | CNN-CRF [33] | – | – | 82 | – |
| | BI-LSTM-CRF [33] | – | – | 84 | – |

**[FACT, this sitting's arithmetic]** F-Score is not recomputable from the printed precision and recall (for "Ours",
2 · 77 · 81 / 158 = 78.95, printed 77), as for rows 3, 2 and 7 by their extracts' accounts [relayed]; the paper does not
say whether F is a per-song mean.

**[FACT, §4.4, the authors' reading]** Pause is a comparative baseline (*"we annotate a segment boundary on every rest in
the music melody"*). *"When considering recall our model is comparable to the method proposed in [8] however with a
significantly better precision value."* The method *"significantly closes the gap between supervised and unsupervised
methods"*. **No significance test is reported on the five pages** (text-layer search for *significan*: six hits, none
naming a test; no hit for *Friedman*, *sign test*, *p-value*, *confidence*, *variance*, *seed*). And no figure carries an
uncertainty.

**[FACT, Table 3, the test set by time signature]** P / R / F / R-value: 4/4 81.36 / 84.08 / 81.70 / 85.06; 2/4 75.30 /
76.36 / 74.14 / 79.30; 3/4 71.33 / 81.33 / 73.67 / 76.77; 6/8 83.51 / 87.02 / 84.69 / 87.11; 3/8 61.12 / 83.16 / 68.60 /
61.43; other 80.92 / 72.76 / 73.94 / 79.41. The authors: significantly better on 4/4 and 6/8, lowest on 3/8, *"the least
common of the above 5 time signatures"*.

### Ablation (§4.5, p. 4)

**[FACT, Table 4]** P / R / F / R-value: *Single-Temp* (one model, with the search constraints) 75.62 / 74.32 / 73.14 /
78.66; *Multi-Temp* (one model per time signature) 80.51 / 75.59 / 75.96 / 80.95; *Ensemble-Multi-Temp* (the full method)
76.96 / 80.81 / 77.03 / 81.53. **Table 2's "Ours" (77 / 81 / 77 / 82) is Table 4's full method rounded** (this sitting's
comparison). *"A new hyper-parameter search was performed for each ablation configuration."*

**[FACT, Table 5]** Search constraints without the temporal prediction model — *Bars,Pause* 47.34 / 89.83 / 60.87 /
19.06; *Bars* 45.47 / 83.32 / 57.63 / 22.2; *Pause* 98.28 / 48.74 / 61.09 / 63.76 — and the single model with and
without them: *Single-Temp* 75.62 / 74.32 / 73.14 / 78.66; *without Pause* 64.16 / 61.82 / 60.97 / 68.61; *without Bars*
59.7 / 63.67 / 60.5 / 66.34; *without Bars,Pause* 46.86 / 52.07 / 48.39 / 54.53. The authors: the prediction model without
the constraints *"yields considerably low results"*; adding Pause and Bar raises F *"from 48.39 to 73.14"*.

**[FACT, this sitting's reading of Tables 5 and 2, stated as arithmetic only]** The prediction-error profile alone
(48.39) scores below the Pause rule alone (61.09) and below Bars alone (57.63); with both constraints it reaches 73.14.
Table 5's own Pause (98.28 / 48.74 / 61.09) differs from Table 2's *Pause* [8]* (98 / 48 / 60), the latter evaluated on
the entire dataset per the caption; which set Table 5's is evaluated on is not stated.

**[FACT, Figure 3 and §4.5]** For *Single-Temp* without the constraints, precision and recall fall as the number of notes
in a song grows, the authors hypothesising that the RNN has trouble with long-term dependencies; an increase after 80
notes is not concluded on, *"due to a low number of testing files in that region"*. That count *"obviously excludes the
first few notes that were discarded for evaluation"*. **How many notes are discarded from evaluation is not stated.**

**[FACT, Table 6]** F by time signature for *Single-Temp without Bar,Pause* / *Single-Temp* / *Ensemble-Multi-Temp*: 4/4
49.88 / 79.73 / 81.70; 2/4 51.65 / 73.87 / 74.14; 3/4 48.37 / 69.19 / 73.67; 6/8 50.02 / 78.57 / 84.69; 3/8 47.33 / 61.37 /
68.60; other 39.36 / 64.72 / 73.94. Its last column equals Table 3's F column (checked). **[CONJECTURE, the authors']**
The per-meter differences of the final model *"are due to the constraint search being biased towards specific time
signatures"*, which *"has to do more with the data-set bias and less with the temporal prediction method"*.

### Conclusion (§5, p. 4)

**[FACT]** State of the art on Essen under the unsupervised setting by F1 and R-value is claimed; future work:
semi-supervised (a limited number of human-labelled segments), performance-MIDI and audio segmentation.

## Measured results, as the paper states them

| What | Corpus | Metric | Value | Where |
|---|---|---|---|---|
| Ensemble-Multi-Temp (the method) | Essen, "the standard" test split (unidentified, size not stated), expert note-level phrase annotations | P / R / F / R-value | **76.96 / 80.81 / 77.03 / 81.53** (Table 2: 77 / 81 / 77 / 82) | Tables 4, 2 |
| Multi-Temp | the same | P / R / F / R-value | **80.51 / 75.59 / 75.96 / 80.95** | Table 4 |
| Single-Temp, with constraints | the same | P / R / F / R-value | **75.62 / 74.32 / 73.14 / 78.66** | Tables 4, 5 |
| Single-Temp, no constraints | the same | P / R / F / R-value | **46.86 / 52.07 / 48.39 / 54.53** | Table 5 |
| Pause rule alone / Bars alone / both, no prediction model | set not stated | F | **61.09 / 57.63 / 60.87** | Table 5 |
| The method, by meter | test set | F, 4/4 · 2/4 · 3/4 · 6/8 · 3/8 · other | **81.70 · 74.14 · 73.67 · 84.69 · 68.60 · 73.94** | Table 3 |
| Comparison rows | quoted from other papers; the rule-based ones "on the entire data-set" | P / R / F / R-value | as Table 2 above | Table 2 |

**Every figure for the method carries the qualifications of the claims section** (principles #20 and #24): the split is
unidentified; the grid search used "the held-out set", not identified; α, *a*, *b*, Δ, *k* and the threshold rule are of
unstated choice; no tolerance is stated; an unstated number of opening notes is discarded from evaluation; no uncertainty
or significance test is given. The R-values follow a formula other than the one printed (the claims section's arithmetic).

## Coupling facts (mandatory)

*The commission's coupling paragraph speaks of "one layer"; the axis has no layers yet. Applied, as
`reading_pass/axis_slice_reading_progress.md` §1 (c) reads it, to the axis's own neighbour relations: what the method
needs from L0 and from the spine, and what it would hand on.*

**What it ASSUMES about its upstream.** **One melodic line**, sampled on a fixed grid (α), each step carrying a MIDI
pitch value and whether the note starts or continues there, and **whether the step is at the beginning of a bar** (§3.1).
Beyond the network's input, the method reads **the bar lines** (the Bar constraint and the anacrusis shift), **the number
of bars** (the peak cap), **the rests** (the Pause constraint) and **the time signature** (one model or one ensemble per
meter group). It needs **unlabelled melodies in the style** to train the predictors. Whether the phrase annotations enter
the choice of hyper-parameters is not stated (the setup paragraph). The words *harmony*, *chord*, *voice* and
*polyphony* do not occur (text-layer search); *key* occurs once, in the transposition pipeline. Nothing is said about a
line inside a texture.

**What it HANDS downstream.** Per time step, a loss profile and its smoothed form *nℓ* — **a graded per-step surprisal**;
after peak picking, the constraints and the vote, **one set of boundaries**, at most bars/2, with each candidate's vote
count used for ranking and then dropped. **One level** of phrasing, evaluated against one level of annotation.

**Its own STATED SCOPE and limits.** Symbolic monophonic folk song (Essen); unsupervised in the sense that the predictors
are trained without boundary labels; inferior to supervised methods by the authors' own account; trouble with long songs
hypothesised; meter-dependent results attributed to the constraints.

**Against the axis's neighbours** [relayed — `FRAMEWORK.md` was not opened in this sitting; its words are taken from the
row 3 extract, which checked them at that file]:
- **L0's *Given* list** includes *"voice membership, metric position and bar"* [relayed from the row 3 extract]. So the
  inputs this method reads beyond pitch — bar position, bar lines, time signature — are given facts, and a per-voice line
  is available without a separation stage [reading].
- **The axis's object.** The second-axis section grounds the axis in melodic phrases tiling within one voice [relayed
  from the row 3 extract]. This method's output is a boundary set on one melody, so its output form agrees with a
  per-voice catalogue of spans [reading].
- **L3's phrase ends.** `FRAMEWORK.md` says *"the notated cues lead among the evidence"* for where phrases end at L3
  [relayed from the row 3 extract]. This paper's Table 5 is a measurement of exactly that kind of lead on its corpus: the
  notated rests and bar lines carry more of the score than the learned profile alone does (61.09 and 57.63 against
  48.39) [reading of the printed values]. It says nothing about harmonic phrase ends (text-layer search: no hit for
  *harmon* or *chord*).
- **DP-K (rivals in the same stream, each with its mass)** [reading]: the method's surprisal profile is graded, but what
  it publishes is one boundary set with a hard cap; the vote counts and the losses are discarded. A specification
  adopting the method would keep the graded profile, or rival segmentations with masses, rather than the capped set.
- **The bar-only constraint.** *"selects loss peaks only if they are at the beginning of a bar"* forbids a phrase
  boundary anywhere else. As a fixed rule it is a design commitment the axis would have to argue for or against; on
  Essen its cost is visible only through Table 5 [reading].

## What the voice-leading axis's detail specification could adopt, adapt, or must argue against

*(The charter: `FRAMEWORK.md` §5, "The second axis" — the accepted melodic phrase, chord voicing and arrangement,
part-writing, the stock eighteenth-century outer-voice patterns [relayed from the row 3 extract]; the boundary row:
published facts only across the axes.)*

- **Adopt, as a candidate per-line cue — the next-step prediction error of a model of the line.** Its loss is the
  negative log likelihood of the next step given the past (Eq. 1), which is the quantity row 2's extract records as
  IDyOM's information content, *h(e|c) = log₂ 1/p(e|c)*, up to the base of the logarithm [the formula relayed from row
  2's extract; the identification this sitting's reading]. So this paper offers a second model class (an LSTM on a fixed
  grid) for the closure-as-unexpectedness cue rows 2 and 3 already name, not a new kind of cue.
- **Adopt, as candidate evidence — the two notated constraints, read as evidence rather than as filters.** Rests and bar
  beginnings carry a large share of the measured result (Table 5). The axis may publish them as graded per-line facts;
  as hard filters (no boundary except at a bar's beginning; none within Δ of a rest; at most bars/2) they are design
  commitments to argue under the principles, not to take over.
- **Adapt — the ensemble vote.** Several predictors' peak sets united and ranked by votes; the vote count is a natural
  graded mass, which the paper discards after ranking.
- **Adapt — the R-value**, as an over-segmentation-aware measure for measurement design, with the printed formula's
  discrepancy noted (the claims section) and [39] to be read before use.
- **Must argue against — the evaluation basis as a target for this project.** Monophonic folk song; an unidentified
  split; hyper-parameters chosen on an unidentified held-out set; no tolerance stated; no uncertainty; comparison rows
  quoted from other papers under other protocols. Its figures carry no weight as accuracies for the axis without a
  measurement on this project's material (#9, #20, #21, #24).

## ★ Findings, routed and not applied

**(1) The method's figures are not shown to be held out, and none carries an uncertainty** (#20, #24). The grid search
used "the held-out set", not identified as validation or test; α, *a*, *b*, Δ, *k*, the number of ignored steps and the
threshold rule are of unstated choice; the "standard" split is not identified and its size not stated; no tolerance is
stated; an unstated number of opening notes is excluded from evaluation. Its margin over the next unsupervised row (F 77
against 75; R-value 82 against 77) is two F points, with no significance test reported. Routed to measurement design.

**(2) Table 2 compares figures produced under different protocols and from different papers, and classes two of them
differently from how their own papers' extracts record them** [relayed, from searches of the row 7 and row 2 extracts].
- **All nine rule-based-or-compound rows citing [8], [19], [25] and [37] equal row 7's Table 1 as row 7's extract records
  it** (ΔIOI .79/.54/.58; Pause .98/.48/.60; Meter .59/.70/.61; Meter Finder .70/.64/.64; LBDM .81/.60/.65; Grouper
  without meter .68/.66/.66; the disjunction .64/.81/.68; Grouper with meter .77/.73/.74; Compound (BIC) .92/.68/.75).
  This paper cites Meter and Grouper to Temperley [19], Meter Finder to [37] and LBDM to [25], not to row 7's paper, from
  whose table the figures appear to come [reading].
- **LBDM** is starred here as rule-based and evaluated on the entire dataset without training; row 7's extract records
  it as GA-optimised on the same Essen data — the same disagreement row 8's extract records for row 8's paper.
- **ΔIOI Compound (BIC)** is placed in the *Unsup.* group; row 7's extract records it as a logistic-regression
  meta-classifier whose model search and fit ran on all the data; a meta-classifier fitted that way is trained on the
  boundary annotations [reading — the row 7 extract was searched, not read whole, for this point].
- **Hybrid IdyOM [38] (87 / 56 / 66) and IdyOM [1] (76 / 50 / 58)** equal row 2's Table 1 hybrid (0.87 / 0.56 / 0.66) and
  IDyOM (0.76 / 0.50 / 0.58) as row 2's extract records them; row 2's extract records that evaluation as on 1705 Essen
  melodies, not the whole collection, and the hybrid as a logistic regression whose fitting data are not stated. This
  paper cites the IDyOM row to [1], not to [38].
- This paper computes R-values for the quoted rows from their mean precision and recall (§4.2).
Routed to measurement design, and to the second extractions of rows 2 and 7.

**(3) Eq. 3 as printed does not reproduce the printed R-values; a halved form does for 28 of 31 distinct triples, and
three triples are not reproduced by either** (the claims section). Recorded at the object, not adjudicated; [39] not read.
Routed to measurement design, which would read [39] before adopting the R-value.

**(4) Agreement with row 8's citation of this work, as row 8's extract records it** [relayed]: row 8's Table 1 gives ETPR
[24] as 77 / 81 / 77, equal to this paper's "Ours"; its RBM (10-gram) row (83 / 50 / 60) equals this paper's. **They
disagree on Random Forest**: row 8's extract records 90 / 70 / 79, this paper prints *RandomForest* [30] 83 / 69 / 76.
BiLSTM-CRF: row 8's extract records 85 / 83 / 84, this paper – / – / 84. Not adjudicated; for row 8's second extraction
and for measurement design.

**(5) Citations for other rows' second extractions** (none read at those rows' objects here): **LBDM** as *"in ICMC,
2001, p. 8"* (reference [25]; no city), a seventh citation of LBDM's venue, for row 1's; **row 6's paper** as B. Thom,
C. Spevak and K. Höthker, *"Melodic segmentation: Evaluating the performance of algorithms and musical experts,"* in
ICMC, Citeseer, 2002 (reference [5]) — author order and venue to set beside row 7's citation (ICMA 2002, San Francisco,
pp. 65–72, as the progress file records it), for row 6; **row 7's paper** as Proceedings of the Sound and Music Computing
Conferences, 2018 (reference [8]); **row 2's paper** as ISMIR 2008, pp. 89–94 (reference [38]), consistent with row 2's
identity in the progress file; **Rodríguez López**'s 2016 Utrecht thesis (reference [24]), by row 3's first author.

**(6) No falsifier.** Nothing read contradicts a CHOSEN design point. DP-J (phrase boundaries are not harmonic
boundaries) is not touched, since the paper uses no harmony. Its one-melody boundary set agrees with the ground that
melodic phrases tile within one voice [relayed from the row 3 extract]. The DP-K item and the bar-only rule are
requirements on how a specification would adopt the method, not contradictions. **No STOP fires** under the commission's
§6.

## Centrality

**CENTRAL** [reading, open to the user]: a method of its own for the accepted melodic phrase — an unsupervised,
learned per-line surprisal profile, peak picking, notated constraints and an ensemble vote — and an ablation (Table 5)
that measures how much of a segmentation's score the notated rests and bar lines carry against the learned profile.
**The doubt, stated:** its cue is the quantity rows 2 and 3 already carry (unexpectedness), in another model class; and
its own ablation shows the learned profile alone scoring below the rest rule alone. It may be judged a variant of row 2's
cue plus two notation rules. **A second independent extraction is owed** if the centrality stands, and is a separate
later act; it has not been performed.

## What this extract does NOT do

It derives no specification statement, amends no document (the row 2, 3, 7 and 8 extracts included), opens no code,
touches no measurement tool, corpus or golden, writes no open-items row and allocates no decisions-register identity.
It does not follow the paper's references ([39] included), and it does not establish the method's details beyond what
the five pages print.

## The read-back, recorded

After the sections above were written, the text was read back against the page images and the text layer; the quoted
strings were checked by a read-only script against the reading-order text layer (ligatures and line-end hyphens
normalised), and the file was swept for absolutes (only, never, every, all, none, whole, complete, exhaustive, entirely
and the like), each hit read at its line. The cross-row statements were each written after a search of that row's
extract for the point, and are marked relayed; the row 3 extract's quotations of `FRAMEWORK.md` are used as that
extract records them and are marked relayed.

**The quotation check:** every quotation from the paper was found, except five that the script missed. One was a real
error and was corrected: the abstract says *"under the unsupervised setting"*, and the draft had *"in"*. Four are misses
of form, checked by hand at the text layer: the Pause constraint's Δ is printed as U+2206 (∆), not U+0394; *"For a fair
comparison …"* breaks across a column (the word *For* ends the left column); *"held-out"* is hyphenated across a line;
and *"significantly closes the gap … methods"* breaks across a page. The two quotations of `FRAMEWORK.md` are not in this
paper, as expected; they are the row 3 extract's, marked relayed. **Changed at the absolutes sweep and the arithmetic
re-check:** the draft said the halved R-value form reproduces 27 of 31 triples and listed four exceptions; a re-check over
the rounding range of the printed inputs puts *DOP-Markov* within rounding, so it now says 28 of 31 distinct triples
(*Single-Temp*, printed in Tables 4 and 5, counted once) with three exceptions, in both the claims section and finding 3.
The clause that row 7's Compound *"uses the boundary annotations"* was this sitting's inference and is now marked as a
reading. *"It says nothing about harmonic phrase ends"* now names the search it rests on. **Kept, with their reach:**
*"All five"* (the page images, checked present); *"every table (1 to 6)"* (each was compared with the layout text layer);
*"All nine"* (the nine Table 2 rows citing [8], [19], [25] and [37], each compared with row 7's extract's table);
*"No significance test is reported on the five pages"* (the five pages as read, and the searches named there);
*"Nothing is said about a line inside a texture"* and *"the paper uses no harmony"* (the text-layer searches named).

---

*Provenance: written 2026-12-01 by the Cowork sitting booted on
`records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_eighty_one.md`. The paper was read as page
images rendered from a staged copy in the container. Every value above is the paper's own (#17f, D-431), except the
R-value and F recomputations, the Table 1 sum and the Table 4–2 and 6–3 comparisons, which are this sitting's arithmetic
on the paper's printed values.*
