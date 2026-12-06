# Question 7: calibrated confidence, ranked harmonic alternatives, and combining analyzers

**Evidence review — 4 December 2026; bounded second pass complete**  
Scope: ranked harmonic interpretations, empirical probability calibration, and fusion of different analysis systems. Symbolic Roman-numeral analysis is distinguished from audio chord recognition, chord-root estimation, and key estimation. Ten primary PDFs are saved with this review; the jazz-parser paper is linked from Q6. The second pass adds pinned source-code, archived-release, split-manifest, and multi-analyst-reference checks (§11 and the [audit workbook](question-7-second-pass-audit.xlsx)). No recognition model, calibrator, or ensemble was trained or run.

## 1. Answer in brief

**There is direct music-specific work on calibrating chord-root and key probabilities, and direct work on combining different chord-recognition systems. However, the inspected evidence does not yet establish a system that returns ranked, complete harmonic readings and validates the probabilities of all those readings—including lower-ranked alternatives—after multi-analyzer fusion.**

The strongest leads answer different parts of the question:

1. **Xi–McFee (2021)** directly calibrate chord-root and key estimators, measure reliability diagrams and expected calibration error (ECE), and evaluate the combined **relative-root** analysis. This is the closest verified calibration study. It is a three-page late-breaking/demo extended abstract, not a full-scale evaluation of complete Roman-numeral interpretations.
2. **Koops et al. (2016)** combine the outputs of twelve automatic chord-estimation submissions through reliability- and dependency-aware data fusion. They demonstrate better reference-label accuracy, but do **not** establish calibration of the fused chord probabilities.
3. **Odekerken–Koops–Volk’s DECIBEL (2021)** integrates audio, MIDI, and tab-derived chord sequences. It strengthens the practical evidence for heterogeneous fusion, but its final probabilities are likewise not tested with probability-calibration metrics.
4. **Karystinaios et al. (2026)** provide an unusually direct symbolic interface: **top-3 Roman-numeral candidates** at note, onset, beat, and measure levels. Although the paper calls their numbers likelihoods, the inspected public interface computes **unnormalized geometric-mean ranking scores**, not joint candidate probabilities. Neither calibration nor omitted candidate mass is established (§11.2).
5. **Granroth-Wilding–Steedman (2014)** explicitly rank alternative complete harmonic parses. Their evaluation selects the best interpretation, rather than testing the empirical correctness frequencies of the ranked probabilities.

**The central distinction is therefore: ranked alternatives exist; empirical calibration exists for narrower harmonic components; multi-system fusion exists; their full conjunction remains unverified in this search.** This is a bounded search result, not a claim that no such work exists anywhere.

## 2. What would count as satisfying the request?

Four properties need separate evidence:

| Property | Evidence required | Insufficient substitute |
|---|---|---|
| Ranked alternatives | Multiple distinct readings with an explicit ordering | A single label plus a confidence score |
| Meaningful probabilities | A stated probability space and target event: root, chord, function, joint RN, or whole passage analysis | Arbitrary costs, margins, votes, or softmax scores merely called probabilities |
| Calibration | Held-out agreement between predicted probabilities and observed frequencies, with the unit and reference policy specified | High top-1 accuracy, low entropy, or source-quality correlation |
| Calibrated fusion | Combination of multiple analyzers, followed by evaluation of the **combined** probabilities | Voting or averaging calibrated inputs and assuming the result stays calibrated |

A useful standard confidence-calibration condition is:

`P(predicted reading agrees with reference | reported confidence = p) = p`.

But this only addresses the **selected reading**. The user's stronger requirement also concerns alternatives that are not ranked first. For a particular candidate h, one needs to investigate whether cases assigned `P(h)=p` agree with h about p of the time. Good top-label ECE alone does not establish that property for second and third choices.

The target must also be explicit. Agreement with one corpus annotator, the distribution of judgments among a defined analyst population, and membership in a set of defensible analyses are different events. A probability calibrated to the first is not automatically calibrated to the other two. Nor is a language model's probability of the *next chord* the same as the probability of an analysis of an already observed score.

## 3. Direct calibration evidence: Xi–McFee (2021)

**Qingyang Xi and Brian McFee.** *Beyond Hard Decisions: Accounting for Uncertainty in Deep MIR Models.* Extended Abstracts for the Late-Breaking Demo Session, ISMIR 2021.  
[Conference PDF](https://archives.ismir.net/ismir2021/latebreaking/000043.pdf) · [Saved PDF](sources/xi-mcfee-2021-beyond-hard-decisions.pdf)

### What is calibrated

The paper applies post-hoc **temperature scaling** to:

- CREMA's **chord-root** estimator;
- MADMOM's **key** estimator.

For an existing class-probability vector p, the transformation is:

`q(k) = p(k)^β / Σj p(j)^β`, with `β > 0`.

The parameter is fitted by minimizing **cross-entropy on labeled calibration data**, not by minimizing ECE. The paper uses bounded Brent optimization and reports β=0.79 for CREMA and β=1.25 for MADMOM. ECE and reliability diagrams assess the result. This distinction between the fitting objective and the evaluation measure is important.

Positive scalar temperature scaling preserves the ordering of the individual model's classes. It can improve probability reliability **without changing that model's top-1 predictions or its ranked order**. This is not a method for discovering additional candidate readings.

### The evaluation and its most consequential finding

CREMA's test set is used as its calibration set; GiantSteps Key and Billboard supply the key calibration data. Entries with modulations or labels outside MADMOM's vocabulary are discarded from those key calibration collections. For the Rock Corpus application, the key estimator operates on single-key segments; segments shorter than five seconds are discarded.

The calibrated root and key outputs are combined to estimate **relative roots**—for example, G as IV in D. This is more analytically useful than an absolute chord root, but still does not encode chord quality, inversion, tonicization, phrase structure, or a complete Roman-numeral reading.

**Table 1, PDF p. 2, checked from the page image and column-aligned layout:**

| Key input ↓ / chord-root input → | Hard | Uncalibrated | Calibrated | Annotation/oracle |
|---|---:|---:|---:|---:|
| Hard | 23.66% | 11.44% | 6.18% | 13.65% |
| Uncalibrated | 10.16% | 4.55% | 7.07% | 6.74% |
| Calibrated | 13.03% | 2.21% | 3.64% | 5.99% |
| Annotation/oracle | 17.00% | 4.78% | 1.59% | 0% |

All entries are **ECE**, not classification errors or accuracy. Lower is better.

Three conclusions matter:

- With the other component supplied by annotation, root calibration improves ECE from **4.78% to 1.59%**, and key calibration from **6.74% to 5.99%**.
- For the joint application, both calibrated outputs give **3.64% ECE**, compared with **4.55%** for both uncalibrated and **23.66%** for both hard decisions.
- **Calibrating every component is not uniformly best.** Calibrated key with *uncalibrated* root gives **2.21%**, lower than the both-calibrated result. With an uncalibrated probabilistic key, calibrating the root worsens ECE from **4.55% to 7.07%**. The authors explicitly acknowledge this non-monotonic behavior.

This directly supports evaluating the final combined result rather than assuming that component calibration survives combination.

### Boundaries

- This combines **complementary component estimators**, not a panel of independent complete harmonic analyzers voting on the same RN label.
- Its ECE is a selected-output confidence measure; it does not validate every lower-ranked class or complete passage hypothesis.
- It supplies no evaluated ranked list of complete Roman-numeral analyses and no pivot-specific calibration.
- CREMA's former test set is repurposed for calibration. The second pass recovered public split manifests consistent with the calibration notebook's track count and first ID, and found specific **work-level overlaps** with Rock Corpus. Exact recording-level overlap and the complete author-local calibration manifest remain unresolved (§11.1); Rock Corpus must not simply be assumed independent of all upstream data.
- The short paper does not provide uncertainty intervals for the ECE comparisons or a detailed genre-transfer study. Small ECE differences should not be treated as statistically established improvements without further evaluation.

**Assessment:** the first paper to read for the calibration part of Q7, with a particularly relevant warning about composed outputs.

## 4. Combining several methods: Koops et al. (2016)

**Hendrik Vincent Koops, W. Bas de Haas, Dimitrios Bountouridis, and Anja Volk.** *Integration and Quality Assessment of Heterogeneous Chord Sequences Using Data Fusion.* ISMIR 2016, 178–184.  
[Conference PDF](https://archives.ismir.net/ismir2016/paper/000019.pdf) · [Saved PDF](sources/koops-et-al-2016-chord-data-fusion.pdf)

### What is combined

The inputs are chord sequences from **twelve MIREX 2013 ACE submissions**, evaluated on two Billboard subsets of **188 songs each**. Different systems' segmentations are resampled to a common 10 ms grid. Separate experiments map labels to root-only, major/minor, and major/minor-plus-sevenths vocabularies; inversions are not included in the comparison.

The fusion procedure estimates mutually dependent quantities:

1. **source accuracy**, based on the probabilities of the labels that source supplies;
2. **chord-label probabilities**, based on reliability-weighted support;
3. **source dependency**, downweighting agreement suspected of arising from shared/copy-like information.

The quantities are iteratively updated until convergence or detected oscillation. The final published output takes the highest-probability chord at each position.

This is directly relevant to combining different harmonic-analysis methods: no access to their internal neural networks is required, and the input systems can supply hard chord labels. However, internally computed label probabilities and the final single chosen sequence are not the same deliverable as a user-facing ranked set of coherent whole analyses.

### What is actually measured

Section 4.1 and Figure 1 (PDF p. 5 / printed p. 182) report gains of **3.6–5.4 percentage points in weighted chord symbol recall (WCSR)** over the best individual submission across the tested datasets/vocabularies. The authors report significant gains over the best submission, majority voting, and random picking, using Friedman and Tukey tests, with p<0.01.

The paper also evaluates source-quality ranking through correlation between estimated source accuracy and observed WCSR. Its notion of more **“reliable”** fusion additionally includes lower variability of song-level accuracy. Neither correlation nor lower score variance is a probability-calibration test.

**No reliability-diagram/ECE, Brier-score, or log-score evaluation of the fused chord probabilities was verified in the paper.** The method's normalized probabilities should therefore not be described as empirically calibrated.

### Particularly relevant assumptions

The model's reasoning includes an assumption about distributing incorrect values across alternatives, and its dependency detection uses shared uncommon labels. Harmonic errors are often structured—relative-major/minor confusion, omitted sevenths, shared segmentation errors—rather than uniformly distributed. Rare shared labels can also reflect a correct unusual analysis. These are reasons to validate the fusion on the intended repertoire, not reasons to dismiss the method.

**Assessment:** the strongest direct precedent found for combining several chord analyzers. It establishes **accuracy-improving fusion**, not calibrated fused probabilities.

## 5. Heterogeneous fusion in practice: DECIBEL (2021)

**Daphne Odekerken, Hendrik Vincent Koops, and Anja Volk.** *Improving Audio Chord Estimation by Alignment and Integration of Crowd-Sourced Symbolic Music.* *Transactions of the International Society for Music Information Retrieval* 4(1), 141–155.  
[DOI / journal article](https://doi.org/10.5334/tismir.81) · [Academia record](https://www.academia.edu/148685773/Improving_Audio_Chord_Estimation_by_Alignment_and_Integration_of_Crowd_Sourced_Symbolic_Music) · [Saved final PDF](sources/odekerken-koops-volk-2021-decibel.pdf) · [Code](https://github.com/DaphneO/DECIBEL)

DECIBEL integrates **audio-derived, MIDI-derived, and tab-derived chord sequences** after alignment. It compares using all available symbolic sources with choosing an estimated best MIDI and tab source. The vocabulary is **24 major/minor chords plus no-chord**; this is not a rich functional-harmony vocabulary.

The study uses 200 Beatles/Queen songs, with multiple MIDI and tab files matched to recordings. It evaluates twelve audio ACE baselines by augmenting each with symbolic sources. **This is not one experiment in which all twelve audio models are pooled together.**

Its data-fusion formulation iteratively updates source accuracies, weighted votes, and normalized label probabilities, then selects one chord per sample. The paper fixes the update count to five, rather than using the earlier study's convergence stopping rule. The displayed formulation should not be assumed to carry over every dependency mechanism from the 2016 method.

### Verified results and the distinction from calibration

Table 4 (PDF p. 11 / printed p. 151), checked from the page image, gives examples:

| Audio baseline | Audio-only WCSR | DF-BEST WCSR |
|---|---:|---:|
| CHF | 82.0% | 84.6% |
| KBK2/FK2 | 87.3% | 87.9% |
| HL2 | 67.2% | 80.8% |

The paper reports gains across its tested methods of **0.5–13.6 percentage points**. The gain column uses underlying precision: for example, the displayed 87.3→87.9 pair is accompanied by a printed 0.5-point gain; subtracting rounded endpoints is not an exact reconstruction.

For the CHF comparison, DF-BEST and majority-vote BEST both significantly outperform the original audio system, but their difference is not significant. Selecting suitable sources matters; the study does not justify assuming that more sources, or more elaborate fusion, always helps.

There is **no reported probability-calibration evaluation of the final fused label probabilities**. Alignment error scores, template similarity, and tab-alignment log-likelihood are useful selection/confidence proxies, but are not calibrated probabilities that a harmonic interpretation is correct.

**Assessment:** the most useful practical multimodal fusion precedent here, with openly linked implementation and a final journal paper. It does not complete the calibration requirement. The second pass also found a **paper/code vote-weight discrepancy in the paper-linked 2021 release**, not just in current code; this requires clarification before implementation-level replication (§11.3).

## 6. Ranked symbolic harmonic readings: what exists beyond confidence scores

### 6.1 Top-3 RN candidates: Karystinaios et al. (2026)

**Emmanouil Karystinaios, Johannes Hentschel, Markus Neuwirth, and Gerhard Widmer.** *From Prediction to Collaboration: Interactive Symbolic Music Analysis.* Inspected **arXiv:2607.13587v1**, dated 15 July 2026. The PDF carries an ISMIR 2026 proceedings header; a separate final proceedings version was not verified in this pass.  
[Version record](https://arxiv.org/abs/2607.13587v1) · [Saved PDF](sources/karystinaios-et-al-2026-interactive-analysis-arxiv-v1.pdf) · [Code linked by authors](https://github.com/manoskary/analysisgnn)

This is the closest inspected symbolic example to the requested presentation of alternatives. It combines pretrained MusicBERT representations with a graph-analysis model, then produces **top-3 Roman-numeral candidates with displayed scores**—called likelihoods in the paper—at four scopes: note, onset, beat, and measure. Figure 2 (PDF p. 3, inspected as an image) shows candidate inspection and editing, with component-level agreement/disagreement highlighted.

The system supports constrained revision using a masked-completion model. It also studies mean pooling, learned note-specific voters, and optional beam decoding with legality and transition constraints. These are relevant ways to turn note-level predictions into usable analytical candidates.

But the limits are decisive for Q7:

- The evaluation emphasizes RN correctness, component accuracies, structural F1, loss, and partial-label completion—not empirical calibration of displayed candidate likelihoods.
- The inspected paper does not provide a top-3 coverage/MRR evaluation establishing the quality of the alternatives as a ranked list.
- Its conclusion explicitly places **adding uncertainty estimates** in future work. Thus the existing likelihood display should not be recast as validated confidence calibration.
- Top-3 labels at an onset/measure are not necessarily three globally coherent analyses of an entire passage.
- Combining MusicBERT features with a graph model is **architectural fusion**, and voting across notes is **within-model aggregation**. Neither is, by itself, an ensemble of separately trained complete harmonic analyzers.

**Assessment:** a strong interface/representation lead, not evidence that ranked RN probabilities are already calibrated. The pinned public interface does not even normalize its reconstructed ranking scores over candidates; lack of empirical calibration is therefore not the only limitation (§11.2).

### 6.2 Probabilistically ranked complete parses: Granroth-Wilding–Steedman (2014)

**Mark Granroth-Wilding and Mark Steedman.** *A Robust Parser-Interpreter for Jazz Chord Sequences.* *Journal of New Music Research* 43(4), 355–374.  
[DOI](https://doi.org/10.1080/09298215.2014.910532) · [PDF saved with Q6](../enharmonic-modulation-spelling/sources/granroth-wilding-steedman-2014-parser-author-version.pdf)

Section 7.2 (PDF p. 16 / internal p. 15) states explicitly that the statistical parsing model assigns probabilities to full derivation trees and that **multiple complete parses can be ranked by these probabilities**. Candidate categories encode functional harmonic interpretations and tonal-space trajectories; these are more substantive alternatives than independent guesses for RN components.

The paper immediately qualifies its evaluation: **“we will always choose the single most probable interpretation.”** It uses beam pruning and supertagging to make search tractable. Its reported harmonic-path evaluation therefore does not establish calibration of the probabilities assigned to alternative complete readings. The input is already a chord-symbol sequence, not raw unspelled notes.

A further issue for any implementation is that different derivations can potentially express equivalent analytical content. A probability over derivations is not automatically a probability over distinct user-visible readings; the equivalence/grouping policy needs to be defined. This is an evaluation/design requirement identified here, not an additional result claimed for the paper.

### 6.3 Explicit n-best local progressions: Yu et al. (2012)

**Yi Yu, Roger Zimmermann, Ye Wang, and Vincent Oria.** *Recognition and Summarization of Chord Progressions and Their Application to Music Information Retrieval.* IEEE International Symposium on Multimedia, 9–16.  
[DOI](https://doi.org/10.1109/ISM.2012.10) · [Author-hosted PDF](https://smcnus.org/wp-content/uploads/2013/09/chord-progression.pdf) · [Saved PDF](sources/yu-et-al-2012-ranked-chord-progressions.pdf)

The modified Viterbi procedure retains ranked **local chord/progression candidates** for retrieval-oriented summaries (§III.B, PDF pp. 3–4). Importantly, the underlying SVM-HMM equations use additive **scores**, even where the prose calls them likelihoods. The local multi-probing procedure is not an evaluated calibrated posterior over complete functional analyses. This is useful evidence that n-best harmonic candidates are not a new idea, but not a substitute for calibration.

## 7. Why coherent alternatives must come before calibrating them

**Malcolm Sailor (2024).** *RNBert: Fine-Tuning a Masked Language Model for Roman Numeral Analysis.* ISMIR 2024.  
[Author-hosted paper](https://malcolmsailor.com/assets/RNBERT_ISMIR_Camera_Ready.pdf) · [Saved PDF](sources/sailor-2024-rnbert.pdf)

Sections 3.6 and 4.1–4.2 supply a concrete warning about treating component confidence as confidence in a complete reading. If an A-minor chord is interpreted either as **vi in C** or **ii in G**, independent key/degree outputs can instead produce **ii in C** or **vi in G**—composites describing different sounding chords.

The paper conditions RN prediction on key to improve coherence and also explains why a modulation reading and a tonicization reading can both be defensible despite one disagreeing with the corpus annotation. It does not report a calibration experiment.

For Q7 this has two consequences:

1. A ranked list should contain **valid joint readings**, not arbitrary Cartesian products of individually plausible components.
2. Calibration against one annotation convention measures that convention's agreement frequencies; it does not resolve legitimate analytical plurality.

Low entropy or a high product of marginal probabilities cannot repair either issue.

## 8. General probability methods that can be transferred—but are not music results

### Temperature scaling and calibration measurement

**Chuan Guo, Geoff Pleiss, Yu Sun, and Kilian Q. Weinberger (2017).** *On Calibration of Modern Neural Networks.* ICML, PMLR 70, 1321–1330.  
[PMLR record](https://proceedings.mlr.press/v70/guo17a.html) · [Saved PDF](sources/guo-et-al-2017-neural-network-calibration.pdf)

This is the methodological source behind Xi–McFee's temperature scaling. It defines confidence calibration, reliability diagrams, ECE, and post-hoc calibration methods. Its experiments concern image/document classification, **not harmony**. The important transferable baseline is to fit calibration without retraining the original analyzer and to evaluate on held-out data from the intended distribution.

### Why averaging calibrated analyzers is not a guarantee

**Tilmann Gneiting and Roopesh Ranjan (2013).** *Combining Predictive Distributions.* *Electronic Journal of Statistics* 7, 1747–1782.  
[Journal DOI](https://doi.org/10.1214/13-EJS823) · [Author-manuscript record](https://arxiv.org/abs/1106.1638) · [Saved author manuscript](sources/gneiting-ranjan-combining-predictive-distributions-author.pdf)

The paper develops calibration/coherence theory for combining predictive distributions and studies linear and nonlinear pooling. Its framework includes discrete outcomes and binary events, though not a harmony experiment. The key practical lesson is that **a nontrivial pool need not preserve the calibration of its component forecasts**; precise theoretical results depend on the stated assumptions and calibration notion. It is not a claim that every average of predictions is always miscalibrated.

Together with Xi–McFee's musical example, this supports treating **fusion followed by calibration/evaluation of the fused result** as a separate stage. It does not establish that any particular pooling rule is optimal for Roman-numeral analysis. The saved copy is an author manuscript, not the journal's typeset version.

## 9. What a convincing evaluation of the requested system would report

The following is a synthesis/proposed acceptance test, **not an experiment performed here**:

1. **Define the outcome.** State whether probabilities concern local chord labels, complete key/degree/quality/inversion tuples, or whole passage analyses. Align different analyzers' ontologies and temporal units without silently collapsing the very alternative readings of interest.
2. **Preserve coherent candidates and account for omitted mass.** Report top-k coverage/recall and a ranking measure such as MRR. A softmax renormalized over only the surviving beam or displayed top three is conditional on that candidate set; it is not automatically an unconditional probability that each reading is correct.
3. **Separate ranking, probability quality, and calibration.** Report top-1 and top-k performance; NLL and multiclass Brier score for full-distribution quality; confidence and classwise/candidate reliability diagrams or calibration errors. NLL/Brier are proper scoring rules, not pure calibration measures. In particular, audit second- and third-ranked alternatives rather than inferring their reliability from top-label ECE.
4. **Evaluate the final ensemble, not just its parts.** Compare individual systems, equal-weight pooling, learned weighting/stacking, and dependence-aware fusion. Fit a combiner using out-of-fold or genuinely held-out base predictions; fit its calibration without using the final test labels. Shared corpora, encoders, and theoretical assumptions can make apparently different analyzers strongly dependent.
5. **Use musical independence units.** Split and quantify uncertainty by piece/work, with composer/style transfer where relevant—not random adjacent frames. A 10 ms grid creates many highly correlated observations and can make confidence estimates appear more precise than they are.
6. **State the reference policy.** Evaluate single-reference agreement separately from multi-analyst distributions or expert-adjudicated admissible sets. Analyst agreement frequency requires a defined sampling population and is uncertain when few analysts label a passage.
7. **Test difficult regimes separately.** Include modulations, enharmonic alternatives, cadential interpretations, rare chord types, and distribution shift. A good aggregate score dominated by stable major/minor passages does not validate probabilities on these cases.

For a practical first baseline, **out-of-fold fusion followed by held-out temperature scaling of the fused distribution** is defensible to test. More flexible multiclass calibration may be needed if errors are class-specific; it needs more calibration data and stronger overfitting checks. This is a recommended test architecture, not a published successful harmony result attributed to the papers above.

## 10. Evidence status, access, and bounded follow-up

### What is established in the inspected sources

| Question | Status |
|---|---|
| Are harmonic-related confidence scores empirically calibrated and checked? | **Yes:** chord-root/key estimators and combined relative roots, Xi–McFee 2021. |
| Are several chord-recognition methods combined into a better result? | **Yes:** Koops et al. 2016; heterogeneous extension in DECIBEL 2021. |
| Are complete alternative harmonic parses explicitly ranked? | **Yes:** Granroth-Wilding–Steedman 2014; evaluation nevertheless selects one best. |
| Are ranked RN candidates with numerical scores exposed for inspection? | **Yes:** Karystinaios et al. 2026; inspected interface scores are geometric means, not normalized joint probabilities. |
| Are lower-ranked complete RN readings frequency-calibrated? | **Not established by the inspected studies.** |
| Is a multi-analyzer ensemble of complete functional readings empirically calibrated after fusion? | **Not established by the inspected studies.** |

Primary method/evaluation passages were inspected for the included papers. Exact table values used above were read from page images and column-preserving layouts: Xi–McFee p. 2 and DECIBEL p. 11. The 2016 fusion results figure and the 2026 candidate-interface figure were also inspected as images. The second pass audited the specific public scoring, calibration, and fusion paths described below, not entire repositories or live deployments. Saved notebook outputs are historical artifacts, not results rerun here.

Discovery used Academia searches followed by author-hosted PDFs, ISMIR archives, journal records, and arXiv version records. The final DECIBEL PDF and journal record establish **2021**, despite the Academia metadata listing 2020. The Xi–McFee item is a late-breaking/demo extended abstract. The inspected 2026 interactive paper is explicitly tied to its arXiv version rather than assumed to be an independently verified final conference file. General calibration/pooling papers are labeled as methodological transfers, not musical evidence.

The agreed four-thread second pass is complete within its bounds. The [audit workbook](question-7-second-pass-audit.xlsx) records pinned sources, claim-level checks, historical notebook values, reference coverage, overlap examples, and unresolved limits. Original 2016 fusion code, the exact final Xi–McFee evaluation pipeline, and a full recording-level overlap audit were not recovered. A targeted search did not identify an expanded Xi–McFee calibration study; this is not proof of its absence.

## 11. Second-pass source and reference audit

### 11.1 Xi–McFee: code recovered, final experimental provenance still incomplete

The authors' public workspace is [TomXi/beyond_hard_decisions](https://github.com/TomXi/beyond_hard_decisions/tree/26dfb57aba7c12bdea4db9c112f31559e5a21f7e), pinned to **26dfb57**, last commit 28 July 2021. It contains Python helpers and exploratory notebooks, but no root README/license, shipped prediction arrays, or author-local `index_test.json`. Publicly readable code is not necessarily licensed for reuse.

**Verified calibration semantics.** `better_calibrate` implements `p^β` followed by row normalization; fitting minimizes frame-mean negative log-likelihood. `CalibrationBenchmark` uses **15 equal-width bins of the maximum class probability**, with correctness determined by `argmax`. This is top-label ECE, not reliability of each ranked alternative. `relative_root` combines circularly shifted root probabilities weighted by tonic probabilities: a factorized root/key combination, not a learned joint dependence model.

**Do not conflate the repository's variants with the final paper.** The root notebook stores β=0.79566256 and ECE 0.05072581→0.00521207 on the same calibration arrays (244 tracks; 580,453 frames). Those are **calibration-set notebook outputs**, not the paper's Rock Corpus 4.78%→1.59% comparison. Old key helpers combine major/minor log probabilities before calibration (a normalized product-like operation, not probability marginalization); another helper calibrates 24 classes before adding major/minor probabilities. Their defaults include β=0.78063320 and β=1.18801623, while a July notebook stores a different 24-class fit, β=1.15593587. None can simply be substituted for the paper's reported key β=1.25.

The repository **does retain analyst disagreement in an exploratory distribution-level evaluation**: `ann_data` averages the two Rock Corpus readers' one-hot reference arrays; the May/July KL notebooks compare predicted relative-root distributions with these soft targets. This is more informative than silently selecting a single reader. However, KL is not a candidate-calibration test, the exploratory scripts use a different whole-track processing path, and I did not recover the code producing the final paper's single-key-segment 16-cell ECE table. Its exact reference conversion/binning path is therefore not established by these notebooks. The unfinished Billboard notebook ends with a bare `class`, and the root notebook contains a reference to `y_all` before initialization in its aggregation cell: these are additional reasons not to describe the repository as a clean, rerun-verified reproduction.

**Overlap is a concrete concern, not merely a generic warning.** Public CREMA chord manifests contain 973 training and 244 test IDs, with no identical IDs across those splits. The test count and first ID agree with the calibration notebook, and the manifests are identical in the inspected upstream and Xi fork. Nevertheless, the exact local file is absent, so identity of all calibration tracks is not proven. Work-level cross-checks find **Let It Be** in public CREMA training and Rock Corpus; **Purple Haze, Strawberry Fields Forever, and Bridge Over Troubled Water** in public CREMA test metadata and Rock Corpus. CASD's inspected **Lookin' for Love** item also appears in public CREMA test metadata. These are repertoire/work matches, **not audio-fingerprint confirmation of identical recordings**. The workbook provides IDs and source links. Neither Rock Corpus nor CASD should automatically be declared a clean held-out reference for a CREMA-based evaluation.

### 11.2 Interactive RN interface: candidate scores are not joint probabilities

The audited [AnalysisGNN source](https://github.com/manoskary/analysisgnn/tree/fd954460bc0537570ec629d21683c0d721b84337) is pinned to **fd95446**, dated 6 November 2026, later than the inspected July arXiv v1. This establishes the semantics of this public code snapshot, not byte-for-byte identity with the earlier paper or any hosted deployment.

The path is `examples/gradio_hybrid_analysis_app.py` → `aggregation/roman_numeral.py` → `aggregation/scoring.py`, followed by `examples/assets/verovio_score_graph.js`:

1. The caller normally takes the top three labels for each of **quality, degree1, inversion, localkey, degree2**. Group labels are selected using mean per-note task probabilities. Five tasks with three labels each yield at most **243 raw combinations**, before pruning.
2. It removes illegal inversions and invalid constructions, formats the survivors as DCML labels, and deduplicates them. Deduplication keeps the first surviving encoding; it does not sum probability mass for equivalent readings.
3. `GeometricMeanScorer` scores a candidate as the geometric mean of its selected per-note/per-task probabilities: `s(h)=exp(mean(log p(note,task,label_h)))`. It is **not their joint probability**. Evidence across notes and component heads is not made independent by this operation.
4. Candidates are sorted by this score and truncated to three. The Python payload rounds the score to four decimals; the JavaScript displays it to three. **Neither step normalizes across candidates.** A local-key mode heuristic also transfers/sums major/minor head mass before scoring; this is not learned probability calibration.
5. Enumeration diagnostics count combinations surviving each stage, but do not measure retained or omitted probability mass; the inspected UI caller discards that trace. Extra validation labels used for agreement coloring do not establish a calibrated probability for the core tuple.

A purely constructed arithmetic check makes the distinction explicit: with five binary component heads all assigning 0.5 to each label, every unrestricted tuple has geometric-mean score 0.5. The 32 tuple scores sum to 16, not 1; three displayed scores would sum to 1.5. This is **not a model run or an assertion about musical legality**. It shows why scores lying in [0,1] are not automatically probabilities. Even renormalizing a displayed top three would create only a score-derived distribution over that restricted candidate set, without recovering omitted mass or proving calibration.

### 11.3 Fusion: original dependence correction is not verified in DECIBEL code

The 2016 paper explicitly describes dependency-aware weighting based on shared uncommon labels. I did **not** locate its original implementation in the bounded search. DECIBEL's later source must not be used as proof of that original mechanism.

For DECIBEL I inspected both [current source at 6d04b0d](https://github.com/DaphneO/DECIBEL/tree/6d04b0dac61c8827c3cefa61feefbe26d9fb8da3) and the paper-linked **v1.0.0 archive, 11 July 2021**, [Zenodo DOI 10.5281/zenodo.5090853](https://doi.org/10.5281/zenodo.5090853). The archive checksum matches the Zenodo record, and its `decibel/data_fusion/data_fusion.py` is byte-identical to the current file.

**A consequential paper/code discrepancy:** published Equation 2 weights a source's vote by `ln((|V|−1) A_s / (1−A_s))`; the archived implementation instead adds **A_s directly** to its label's vote count, then softmax-normalizes across labels. It iterates five times and returns only the final argmax labels. This is a verified implementation discrepancy, **not evidence that the published WCSR results are wrong**; determining which implementation generated those results requires experimental provenance or author clarification.

The inspected fusion function contains **no explicit pairwise copy/dependence term**. MIDI filtering does remove identical beat-level chord-label sequences, and BEST selection limits poor sources; neither is equivalent to the 2016 dependency model. The standard output writer saves start/end/chord labels, not a ranked posterior export. I found no final-probability ECE, Brier, or log-score evaluation in the inspected fusion paper/code path. Thus the original accuracy-versus-calibration distinction remains intact.

### 11.4 Usable multi-analyst references: choose by target

**CASD — strongest inspected four-reader chord reference.** Koops et al. (2019), *Annotator subjectivity in harmony annotations of popular music*, JNMR 48(3), 232–252, [DOI](https://doi.org/10.1080/09298215.2019.1613436) · [saved paper](sources/koops-et-al-2019-annotator-subjectivity.pdf). Methods §§3.1–3.4 are on PDF pp. 7–8, including the repository cover pages. The [pinned repository](https://github.com/chordify/CASD/tree/f9f8f7d4542f7cd75c0c29fe867da89f350ea7b1) has 50 JAMS files; documentation specifies four expert tracks per song (200 transcriptions). The inspected `12.jams` contains all four readers, stable IDs A1–A4, instrument metadata, second-based beat intervals, and Harte chord labels. Its `confidence=1.0` fields are not elicited correctness probabilities. Two readers are guitarists and two pianists; the task is an instrument-appropriate band transcription, **not full RN/key analysis**. The shared checked beat grid also constrains segmentation disagreement. Annotation license: **CC BY-NC-SA 4.0**; audio rights are separate.

**TAVERN — closer to complete symbolic RN/function alternatives.** Devaney et al. (2015), *Theme And Variation Encodings with Roman Numerals (TAVERN): A New Data Set for Symbolic Music Analysis*, ISMIR, 728–734, [saved paper](sources/devaney-et-al-2015-tavern.pdf). Its annotation protocol (PDF p. 3) uses two independent initial analyses, including phrase segmentation, followed by adjudication by a third theorist; individual analyses are released alongside adjudicated data. **This is not three independent votes.** The [pinned release](https://github.com/jcdevaney/TAVERN/tree/7cc65dc5365603a92376af50ac71491bea7a16ae) exposes A/B analysis files with RN/function differences: in inspected Beethoven WoO 63 phrase `B063_00_01`, A labels a quarter-note event V and B labels it V7. The raw files actually use `**chords`/`**function` spines, rather than assuming every file follows the paper's described joined `**harm`/`**func` format. Published scope is 27 sets/1,060 phrases, but public paired coverage is incomplete: the manifest has 958 A, 1,104 B, and 61 C `.krn` encoding files, with **943 A/B filename-stem matches**. One B backup file is excluded. Those are inventory counts, not 943 validated temporally aligned independent phrase pairs. Initial segmentation differences require alignment, and A/B folder names alone do not establish stable person identities across sets. Corpus license: **CC BY-SA 4.0**, distinct from the paper's CC BY license.

**Rock Corpus — usable two-reader popular-music RN reference, with conversion caveats.** The [official protocol](https://rockcorpus.midside.com/harmonic_analyses.html) describes independent DT/TdC analyses, later agreement on meter/barlines and correction of clear errors, with genuine analytical differences retained. The [pinned mirror](https://github.com/ejhumphrey/rock_corpus/tree/492cf79ebc1d778790bb0192a6d3375c5cbbbccf) has 400 RS200 `.har` files for 200 songs; the official site licenses its material under **CC BY 4.0**. Preserve the original recursive RN analyses: the standard chord-list converter collapses consecutive labels with the same root/key and can erase quality/inversion distinctions. Key tokens encode tonic without a separate mode distinction; subcategorical spelling is not fully standardized. This is useful for disagreement-sensitive evaluation, not a universal rich-RN ontology.

**Recommendation for the intended test:** use CASD for analyst-conditioned absolute-chord distributions; use validated paired TAVERN analyses for symbolic RN/function alternatives, or Rock Corpus for popular-music RN alternatives. Keep individual references rather than counting adjudication/consensus as extra readers. Four-reader frequencies have only quarter-step resolution, two-reader frequencies only half-step resolution; neither small panel defines the full set of defensible readings or precise population probabilities. Split by work, retain analyst/task metadata, quantify piece-level uncertainty, and audit upstream training/calibration overlap before treating any as held out.

**Bottom line after the second pass:** the evidence supports ranked alternatives, component calibration, and accuracy-improving fusion separately. The public RN interface supplies ranking scores rather than joint probabilities; the calibration and fusion repositories leave important final-experiment provenance unresolved. A validated, calibrated ensemble over complete alternative harmonic readings is still **not established by the inspected evidence**.
