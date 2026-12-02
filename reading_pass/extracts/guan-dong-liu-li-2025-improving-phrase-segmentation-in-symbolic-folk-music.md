# EXTRACT — Guan, Dong, Liu & Li, "Improving Phrase Segmentation in Symbolic Folk Music: A Hybrid Model with Local Context and Global Structure Awareness" — the voice-leading axis's slice, row 8, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ WHOLE AT THE OBJECT (2026-12-01).** Written under
> `cowork_reading_pass_commission_2026_08_30.md` §4, for the voice-leading axis's reading slice
> (`cowork_axis_slice_derivation_2026_12_01.md`, row 8), in the order of `reading_pass/axis_slice_reading_progress.md` §2.
>
> **The grade.** The PDF has 16 pages, established at the tool (`pdfinfo`: "Pages: 16"): pages 1–15 to the Conflicts of
> Interest statement, then the references (p. 15 to p. 16). All sixteen were rendered as page images in the container
> and read; the sixteen images were checked to be present (sixteen files, `pg-01.png` to `pg-16.png`), not only the
> call's success. Tables 1 and 2 were re-rendered at a higher resolution and read again, and both were checked against
> the layout text layer. The text layer (`pdftotext`) was otherwise used only to check quotations and to search for
> words the paper does not use. **No relay, no web-fetch read.** Page numbers are the article's own, "1 of 16" to
> "16 of 16".
>
> **Why this paper.** Row 8 of the axis's slice, which cites search list §1.9 [checked at the derivation's row 8 by the
> sitting of entry 1380; not re-read here — relayed through entry 1380 §3 step 3]. **Page 1 confirms the file**
> `docs/research_papers/entropy-27-00460.pdf`: title, the four authors and *"Entropy 2025, 27, 460"* in the footer.
>
> **Independence.** No earlier extract of this paper exists in `reading_pass/extracts/` or
> `reading_pass/extracts_second_pass/` (both listings read in this sitting). Before opening this paper, this sitting read
> the row 3 extract (Rodríguez-López, Volk & Bountouridis 2014) at its identity, *Coupling facts*, *What the voice-leading
> axis's detail specification could adopt* and *Findings* sections, as the model of the form, and the progress file
> whole. After the paper was read, the row 7 extract (Cenkerová, Hartmann & Toiviainen 2018) was searched at its
> identity, its Table 1 and its findings, because this paper's Table 1 quotes row 7's paper; those points are marked
> where used. Rows 1, 2 and 6's extracts were not read in this sitting. `FRAMEWORK.md` was read after the paper, at L0's
> *Given* list, the second-axis section and DP-J and DP-K in §9.
>
> **This extract derives no specification statement, amends no document, opens no code and writes no open-items row or
> decisions-register entry.**

## Identity

X. Guan, Z. Dong (School of Microelectronics, Tianjin University), H. Liu (School of Music and Film, Tianjin Normal
University) and Q. Li (Tianjin University; corresponding author), "Improving Phrase Segmentation in Symbolic Folk
Music: A Hybrid Model with Local Context and Global Structure Awareness". *Entropy* 2025, 27, 460,
https://doi.org/10.3390/e27050460. Received 11 February 2025, revised 23 April 2025, accepted 23 April 2025, published
24 April 2025. Licensed CC BY 4.0 (p. 1 margin). The authors call the model **TransPhrase** (p. 11).

**File:** `docs/research_papers/entropy-27-00460.pdf` (566,278 bytes at the staging result and at `pdfinfo`).

## Claims, labeled

### Purpose (abstract and §1, pp. 1–3)

**[CONJECTURE — the authors' motivation, not measured in the paper]** BiLSTM-CRF segmenters rely on local semantics and
miss long-range dependencies; a standard Transformer has static embeddings and its multi-head self-attention *"struggles
with local context modeling"* (abstract), which the authors say causes over-segmentation or merging errors. The paper
proposes to combine contextual (ELMo) note embeddings with a Transformer encoder in which some heads are guided towards
within-phrase attention.

**[THEORY, cited and not read]** Rule-based segmentation from long notes and rests (Tenney & Polansky [5]), GTTM
(Frankland [18]), Narmour's Implication-Realization theory [19], and LBDM [20], which *"segments phrases by defining
rules to detect significant changes in pitch or duration"* (§2, p. 3); probabilistic methods (maximum entropy [21], RBMs
[22], prediction-error models [23], [24]); neural methods (RNNs [23], LSTM [25], BiLSTM-CRF [9]).

### The task (§3.1, p. 4)

**[FACT, the definition]** A melody is a sequence of *T* notes; each note *i* gets a binary label, 1 *"if note i is the
last note of a phrase"*, 0 otherwise (equation (1)). **A boundary is therefore a note, the phrase's last one**; there is
no boundary between notes and no graded strength in the target.

### The model (§3.2–§3.5, pp. 4–8)

**[FACT, the architecture]** An embedding module, an encoder and a decoder (Figure 1). The encoder is *"a single-layer
Transformer encoder without residual connections"* with a Fusion Attention Layer; the decoder is a linear-chain CRF
(§3.2).

**[FACT, the input]** Each note is a five-part vector: bar, position, pitch, duration and time signature (equation (2),
p. 5). **Rests are not among the five, and the paper does not say how a rest is represented** (text-layer search: the
word *rests* occurs only in the introduction, the related work and the Pause baseline's description). The input vectors pass through a
two-layer bidirectional-LSTM ELMo model (equations (4)–(6)) and a sinusoidal positional encoding is added (equations
(7)–(9)).

**[FACT, the attention]** Two kinds of head are concatenated (equation (15)): *n₁* traditional self-attention heads and
*n₂* "intra-phrase" heads (four of each, p. 10). The intra-phrase heads are trained towards a target attention matrix
(equation (14), p. 7) that is uniform, 1/|*s_k*|, between notes of the same phrase *s_k* and zero between notes of
different phrases, *"effectively eliminating cross-phrase dependencies"*; the distance is a Kullback–Leibler divergence
(equation (13)). **The target is built from the annotated phrases.** The paper does not say in words that it is used in
training only; it enters only through the loss (equation (25)), so at inference the heads carry what training taught
them [reading].

**[FACT, the decoder]** A linear layer gives a score *z_t* per note; a sigmoid turns it into *p(ŷ_t = 1)* (equation
(21)); a CRF with a transition matrix over the two labels scores a whole label sequence (equation (22)), and at inference
*"the CRF layer uses the Viterbi algorithm to find the most likely sequence of labels"* (§3.5, p. 8), equation (23).

**[FACT, the loss]** Binary cross-entropy per note (equation (24)) plus the KL attention loss, weighted α and β, both 1
(equation (25); p. 10). **No CRF likelihood term is in the printed loss**, so how the CRF's transition matrix is trained
is not stated [the six equations of §3.6 as read].

### The data and the training (§4.1–§4.2, pp. 9–10)

**[FACT]** The Essen Folksong Collection, which *"currently contains 6236 extensively annotated folk songs"*, with
*"phrase boundaries marked by music experts"* (§4.1, p. 9). One level of phrasing.

**[FACT]** *"90% of the data were used for the training set, with the remaining 10% randomly allocated as the test
set"*; the training set was augmented by transposing each song *"within an octave range (from −12 to +12 semitones)"*
(§4.2, p. 9). Then: *"we employed 5-fold cross-validation and an early stopping strategy"*, with the validation set
evaluated after each epoch and the learning rate adjusted on the validation loss (pp. 9–10). **How the 90/10 split, the
five folds and the validation set relate is not stated**, and which data the early stopping watched is not stated.

**[FACT]** Hyperparameters as printed (p. 10): ELMo, positional and encoder dimensions 128; two ELMo layers; four heads
of each kind; learning rate 1 × 10⁻⁵; batch 32; α = β = 1; padding length 300. **How they were chosen is not stated.**
Adam, dropout; PyTorch 1.13.1; one NVIDIA 4070 Ti GPU; 40–50 minutes per fold for the full model (p. 12).

### Evaluation (§4.3–§4.6, pp. 10–14)

**[FACT, the measure]** Precision, recall and F1 over notes: a true positive is *"The number of notes correctly
predicted as boundaries that are indeed actual boundaries"* (p. 10). **No matching tolerance is stated** (text-layer
search: *tolerance* does not occur); as defined, a boundary predicted one note early counts as both a false positive and
a false negative.

**[FACT, the protocols in one table]** *"both Pause and LBDM do not require a train–test split or cross-validation, as
they are applied directly to the entire dataset without model training"*; *"CNN-CRF and BiLSTM-CRF were evaluated using
a fixed train–test split without cross-validation"*; the Random Forest by cross-validation; TransPhrase *"averaged
across 5-fold cross-validation"* (p. 11). **Whether the other rows were re-run by the authors or copied from the cited
papers is not stated**; each row carries a citation bracket.

**[FACT, Table 1, p. 11]** See *Measured results*.

**[FACT, the ablation, Table 2, p. 12]** On the same dataset; the baseline uses static embeddings and standard
attention. Two printed descriptions of the baseline disagree: *"both the baseline and our proposed model use a
single-layer Transformer encoder followed by a CRF decoder"*, and *"The baseline experiment employs the standard
Transformer architecture with 8 layers of multi-head self-attention"* (pp. 11–12). Recorded, not adjudicated.

**[FACT, illustration only]** Attention heatmaps of one traditional and one intra-phrase head on one example score
(Figures 2–4) and piano rolls of BiLSTM-CRF against TransPhrase on that score (Figure 5). The example's source is not
stated. These are single-example illustrations, not measurements.

**[FACT, the stated limit]** *"our current experiments are conducted on a dataset consisting exclusively of folk
songs"*; generalisation to *"classical, popular, or jazz"* is called an open question (§5, p. 15).

**[FACT]** *"The data presented in this study are available in this article."* (p. 15). No code or trained model is
named (text-layer search: *github*, *released* do not occur; *code* occurs only in "Associative Code").

## Measured results, as the paper states them

| Model (citation as printed) | Data | Protocol, as p. 11 states it | P / R / F1 (%) | Where |
|---|---|---|---|---|
| Pause [28] | EFSC | whole dataset, no training | 98 / 48 / 60 | Table 1 |
| LBDM [19] | EFSC | whole dataset, no training (but see finding 2) | 81 / 60 / 65 | Table 1 |
| Random Forest [29] | EFSC | cross-validation | 90 / 70 / 79 | Table 1 |
| RBM (10-gram) [22] | EFSC | not stated | 83 / 50 / 60 | Table 1 |
| ETPR [24] | EFSC | not stated | 77 / 81 / 77 | Table 1 |
| CNN-CRF [9] | EFSC | fixed split | – / – / 82 | Table 1 |
| BiLSTM-CRF [9] | EFSC | fixed split | 85 / 83 / 84 | Table 1 |
| TransPhrase (ours) | EFSC | five-fold average | 87 / 84 / 86 | Table 1 |
| Ablation: Baseline / With ELMo / With intra-phrase heads / Full | EFSC | not restated | 85.27 / 79.34 / 82.17; 85.61 / 81.29 / 83.39; 85.93 / 84.02 / 84.96; 86.59 / 84.49 / 85.52 | Table 2 |

*This sitting's arithmetic on the printed values:* the harmonic mean of P and R reproduces Table 2's F1 to within 0.03
on every row, and Table 1's TransPhrase F1 (85.47 from 87 and 84; Table 2's 85.52 rounds to 86). For Pause, LBDM, RBM
and ETPR it does not (64.44, 68.94, 62.41, 78.95 against 60, 65, 60, 77), which fits per-song or per-fold averaged
figures; the paper does not say how F1 was averaged.

## Coupling facts (mandatory)

*The commission's coupling paragraph speaks of "one layer"; the axis has no layers yet. Applied, as
`reading_pass/axis_slice_reading_progress.md` §1 (c) reads it, to the axis's own neighbour relations: what the method
needs from L0 and from the spine, and what it would hand on.*

**What it ASSUMES about its upstream.** **One melodic line** of notes, each with bar, metric position, pitch, duration
and time signature (equation (2)). And, twice over, **a phrase-annotated corpus in the target style**: for the labels,
and for the intra-phrase attention target, which is built from the annotated phrases. **The words *harmony*, *chord*,
*polyphony* and *voice* do not occur in the paper as words**, except *Voice* in a cited journal's title (*Voice Yellow
River*, reference [3]); *harmonic* occurs once, as *"harmonic mean"*; *key* occurs as the attention "key" matrix, as an
ordinary adjective (*"key metrics"*, *"key difference"*) and in reference [14]'s title, never for tonality (text-layer
search, whole word, each hit read). Nothing is said about a line inside a texture.

**What it HANDS downstream.** **One binary label per note** (phrase-final or not), the Viterbi optimum of the CRF. A
per-note sigmoid probability exists inside the model (equation (21)) but is not what is published, and nothing in the
sixteen pages as read says it is calibrated. **One level** of phrasing.

**Its own STATED SCOPE and limits.** Folk song only (§5); Essen only; one annotation level; the comparison mixes
protocols, which the paper nevertheless calls *"a robust and comparable basis"* (p. 11).

**Against the axis's neighbours, as `FRAMEWORK.md` states them** [checked at lines 321, 592–606 and 937–950 after the
paper]:
- **L0's *Given* list** includes *"voice membership, metric position and bar, time signature"*. So all five of the
  method's input fields are given by L0 for a per-voice line (pitch spelled there, where the method uses pitch number
  [reading: the paper does not say whether its pitch is spelled]). How the method treats rests is not stated, so what it
  would take from L0's durations for a rest is open.
- **The axis's object.** The second-axis section grounds the axis in phrases that *"tile only within one voice"* (its
  emphasis on *within*). The method's output tiles one melody, so its output form agrees with a per-voice catalogue of
  spans; its last-note convention fixes each span's end and leaves the start implicit (the note after the previous end).
- **DP-J (phrase boundaries are not harmonic boundaries).** Not touched: the method reads no harmony.
- **DP-K (rivals in the same stream, each with its mass)** [reading]: the method publishes the Viterbi optimum alone. A
  specification adopting it would have to publish rival segmentations with their masses, for example from the CRF's
  marginals or a k-best list, which the paper neither computes nor discusses.

## What the voice-leading axis's detail specification could adopt, adapt, or must argue against

*(The charter: `FRAMEWORK.md` §5, "The second axis" — the accepted melodic phrase, chord voicing and arrangement,
part-writing, the stock eighteenth-century outer-voice patterns; the boundary row: published facts only across the axes,
neither re-deriving the other's.)*

- **Adopt, as a candidate method shape for the accepted melodic phrase — a learned per-note boundary labeller with a
  sequence decoder.** It is the first paper in the slice read so far whose boundary decision is a supervised model
  trained end to end on annotated boundaries; rows 1, 2, 3, 6 and 7, as the progress file's one-line accounts give
  them, use rule-based or statistical cues, combined in rows 3 and 7 by fitted combiners [relayed through the progress
  file]. It takes metric position and bar as input fields of its own.
- **Adapt — the intra-phrase attention target (equation (14)).** A training device that pushes some heads towards
  attending within the annotated phrase. On this paper's own ablation it moves F1 from 82.17 to 84.96 (Table 2), a
  figure that carries the evaluation qualifications below. Any adoption fits it under the fit gates with declared
  held-out data (#20), on this project's material (#9).
- **Adapt — the boundary convention.** A boundary as the phrase's last note, scored by exact note, without tolerance.
  A specification would have to state its own convention and tolerance, and say how a convention of this kind compares
  with the boundary conventions of the slice's other papers, which this sitting did not check at their extracts.
- **Must argue against — publishing only the optimum** (the coupling section's DP-K item) [reading].
- **Must argue against, or answer — the evaluation as a ceiling or target for this project.** Monophonic folk song; one
  expert annotation level of undocumented agreement; a table that mixes whole-dataset, fixed-split and five-fold figures
  from different sources; an unstated relation between the test split, the folds and early stopping; hyperparameters
  of unstated choice. Its figures carry no weight as accuracies for the axis without a measurement on this project's
  material (#9, #20, #21).

## ★ Findings, routed and not applied

**(1) Table 1 is not a like-for-like comparison, and TransPhrase's own figure is not shown to be held out.** The table
mixes three protocols (p. 11) and does not say whether the rows other than TransPhrase were re-run or copied from the
cited papers. For TransPhrase, the 90/10 split, the five folds and the validation set used for early stopping and
learning-rate adjustment are all named, and their relation is not stated; hyperparameter choice is not stated. So the
two-point margin over BiLSTM-CRF (86 against 84 F1) is not established as a held-out difference (#20), and no
uncertainty is reported for any figure (#24). Routed to measurement design.

**(2) Table 1's Pause and LBDM figures are row 7's paper's, and the protocol this paper states for LBDM disagrees with
what row 7's extract records.** Pause 98 / 48 / 60 and LBDM 81 / 60 / 65 equal row 7's Table 1 (Pause .98 / .48 / .60;
LBDM .81 / .60 / .65) as row 7's extract records them [checked at row 7's extract; relayed for row 7's object]. Pause
is cited [28], which is row 7's paper (Cenkerová, Hartmann & Toiviainen, SMC 2018). This paper says LBDM was applied
*"directly to the entire dataset without model training"*; row 7's extract records LBDM's weights and threshold as
fitted by a Genetic Algorithm on the Essen data on which its .65 is reported. Recorded, not adjudicated; for
measurement design and for row 7's owed second extraction.

**(3) Printed inconsistencies, recorded at the object and not adjudicated.** (a) Table 1 cites LBDM as [19], which is
Narmour's book; LBDM is [20] in §2 and in the reference list. (b) The text says TransPhrase *"achieves measurable
improvements, with an accuracy of 87% and a recall of 86%"* (p. 11); Table 1 prints precision 87, recall 84, F1 86, and
the paper uses *accuracy* for precision in that paragraph. (c) The ablation baseline is described as a single-layer
encoder and as *"the standard Transformer architecture with 8 layers of multi-head self-attention"* (pp. 11–12). (d) The
ablation section names the dataset *"ESFC"* (p. 11). (e) The printed loss has no CRF term (finding 4). None is a
load-bearing figure on a citation list, so no DIVERGES verdict arises.

**(4) How the CRF is trained is not stated.** The loss (equations (24)–(25)) is per-note cross-entropy plus the
attention KL; the CRF's transition matrix appears only in equation (22). For a second extraction and for any adoption.

**(5) A sixth citation of LBDM's venue, for row 1's owed second extraction.** Reference [20]: Cambouropoulos, *The local
boundary detection model (LBDM) and its application in the study of expressive timing*, Proceedings of the ICMC, Havana,
Cuba, 17–22 September 2001, *"p. 8"*. A citation, not read at row 1's object; recorded here, not written into row 1's
extract.

**(6) For row 7's owed second extraction — a citation of row 7's venue.** Reference [28] gives the Sound and Music
Computing Conference (SMC 2018), Limassol, Cyprus, 4–7 July 2018, with no pages. Row 7's extract records the proceedings
pages 66–71 and no place [checked at row 7's extract's identity]. Recorded for row 7; not written into row 7's extract.

**(7) Essen's size: this paper prints 6236 songs.** Row 7's extract records that paper's 6226 (abstract) against 6,236
(§4.1) [checked at row 7's extract]. This paper agrees with the second figure and does not say whether all of the
collection was used. For measurement design, beside row 7's finding.

**(8) No falsifier.** Nothing read contradicts a CHOSEN design point. DP-J is not touched (no harmony is read). The
one-melody output agrees with the second-axis section's ground. The DP-K item is a requirement on how a specification
would adopt the method, not a contradiction of the design point. **No STOP fires** under the commission's §6.

## Centrality

**CENTRAL** [reading, open to the user] for the axis's melodic phrase: it has a method of its own — a learned per-note
labeller (contextual embeddings, a Transformer encoder with intra-phrase-guided heads, a CRF decoder) — and it is the
first supervised end-to-end segmenter read in the slice so far [relayed through the progress file for the others], a
candidate shape the axis's choice will have to weigh against the
cue-combining shapes of rows 3 and 7. **The doubt, stated:** its evaluation does not establish its margin (findings 1–3),
and its contribution may be judged a generic neural sequence labeller applied to Essen rather than a method the axis
would adopt in this form; the centrality rests on the method, not on its figures. **A second independent extraction is
owed** under the commission's §4 and is a separate later act; it has not been performed.

## What this extract does NOT do

It derives no specification statement, amends no document (rows 1 and 7's extracts included), opens no code, touches no
measurement tool, corpus or golden, writes no open-items row and allocates no decisions-register identity. It does not
follow the paper's references, and it establishes nothing about the cited models beyond what the sixteen pages print and,
where marked, what row 7's extract records.

## The read-back, recorded

After the sections above were written, the text was read back against the page images and the text layer; the quoted
strings were checked by a read-only script against the text layer, and the file was swept for absolutes (only, never,
every, all, none, whole, complete, exhaustive, entirely and the like), each hit read at its line.

**The quotation check:** every quotation from the paper and from `FRAMEWORK.md` was found, except two that the script
missed for reasons of form and that were checked by hand: *"we employed 5-fold cross-validation and an early stopping
strategy"* and *"both the baseline and our proposed model use a single-layer Transformer encoder followed by a CRF
decoder"* each run across a page break, where the running header interrupts the text layer; their continuations were
read at the tops of pages 10 and 12.

**Changed at the read-back and the absolutes sweep.** (a) *"rests occurs only in the related work and the Pause
baseline's description"* missed the introduction (p. 1); corrected. (b) *"key occurs only as the attention key matrix
and in reference [14]'s title"* missed two adjectival uses (pp. 11 and 12); corrected, each hit read. (c) **A
degradation tell, caught before landing:** the draft said the method reads metric position *"which rows 1 and 7's cues
do not"* — a claim about other rows' papers resting on extracts not read for that point, and contradicted for row 7 by
row 7's extract, which records meter predictors among that paper's models. The clause was removed, and the comparison
with the other rows was restated from the progress file's one-line accounts and marked relayed; a parenthetical about
rows 1 and 7's boundary conventions was removed for the same reason. (d) *"nothing in the paper says it is calibrated"*
was narrowed to the sixteen pages as read. **Kept, with their reach:** *"All sixteen"* (the page images, checked
present); *"the words … do not occur"* (the text-layer search over the sixteen pages); *"no harmony is read"* (the input
of equation (2) and the same search); *"every row"* of Table 2 (four rows, each recomputed); *"all five of the method's
input fields"* (equation (2) against L0's *Given* line, both read).

---

*Provenance: written 2026-12-01 by the Cowork sitting booted on
`records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_eighty.md`. The paper was read as page images
rendered from a staged copy in the container. Every value above is the paper's own (#17f, D-431), except the F1
recomputations under the results table, which are this sitting's arithmetic on the paper's printed values, and the row 7
values, which are row 7's extract's.*
