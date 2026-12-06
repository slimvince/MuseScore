# Question 2: Telling modulation from tonicization

*Evidence review — 4 December 2026; updated after a targeted second iteration. Primary-source quotations, evidence distinctions, multilingual screening, data inspections, and unresolved leads are consolidated here; no supplementary document is required.*

### What changed in the second iteration

The second pass followed the first pass’s strongest findings and access gaps rather than repeating the broad search:

- **de Clercq:** recovered the five public data files and checked the 2013 precursor and later citations. The released files reproduce the corpus’s event count but do **not** expose paired analyst judgments or identify the disputed cases (§1.1).
- **Actual corpus files:** inspected the textbook encodings and the Mozart workbook. They support more limited tests than their descriptions might suggest: reproducing annotation conventions is feasible; independently validating a universal duration/cadence rule is not (§§1.2, 1.5).
- **Two access gaps narrowed:** the Sandoval-Cisternas thesis is now primary-verified, including its survey table (§4.4). An associated Mizener–Dowling manuscript was recovered from OSF, revealing independent expert stimulus confirmation and a cadence-defined response window; it is explicitly **not verified as the final journal text** (§3.5).

**The substantive conclusion survives, but the evidence gap is now more precise.** Human terminology convergence, expert confirmation of selected stimuli, and corpus consensus are real evidence—but none supplies a broad, independently labeled set of borderline excursions with held-out tests of competing rules. File counts and encoding inspections below are **checks performed for this review**, not new published results.

## Answer

**The most consistently proposed distinction is structural establishment of a new key, not simply the presence of an applied dominant or a fixed length of stay.** Sources variously operationalize establishment through a genuine cadence in the destination key, sustained use of its scale and harmonic functions, preparation by its predominant, and its autonomy in the larger tonal plan. These are not interchangeable criteria, and their interpretation depends on the analytical framework.

**There is some direct evidence about analysts’ decisions, but much less than there is advice about how they should decide.** The strongest direct comparison located remains de Clercq’s (2015) check of Bach-chorale cadence encodings with David Temperley: over 95% identical encodings in a subset of about 10% of the corpus, with the primary differences specifically concerning tonicization versus modulation. This is **not** a reported 95% agreement rate on the binary distinction, and the released data do not permit reconstructing those disagreements. The second pass also verified instructor terminology convergence on two already analyzed excerpts and independent expert confirmation of selected experimental stimuli. Neither is a reliability estimate for unconstrained binary decisions. Brown et al. (2026) provide unusually explicit evidence of a cadence-required annotation policy actually used in a Mozart corpus, including a concrete rejected modulation; their process is collaborative revision, not independent agreement measurement.

**The strongest exact computational match is Nápoles López et al. (2020):** 201 textbook examples with separate modulation and tonicization label layers, used to test existing local-key models. **The strongest interpretable cue-combination test is Feisthauer et al. (2020):** pitch compatibility, V–I voice-leading evidence, and tonal-distance constraints evaluated on annotated Mozart quartet movements. Neither establishes a universal duration threshold or a universal cadence rule that predicts independent analysts’ binary judgments.

| Requested component | What was found |
|---|---|
| Explicit criteria distinguishing the categories | **Found:** cadence/confirmation, sustained new-key scale and functions, predominant preparation, structural autonomy, return to the prevailing key, and framework-dependent hierarchy. See §§2–3. |
| Comparison of actual analysts’ decisions | **Found, narrowly:** de Clercq’s two-analyst cadence-encoding check; its paired judgments were not found in the public release. Additional evidence concerns selected-stimulus expert confirmation (§3.5) and terminology for two pre-analyzed examples (§4.4), not unrestricted binary agreement. |
| An explicit distinction used in a real annotated corpus | **Found:** Brown et al.’s cadence-required policy and DCML’s autonomy/prevalence/cadence guidance. These are operational standards, not demonstrations that the standards are uniquely correct. |
| Algorithms tested against both modulation and tonicization annotations | **Found:** Nápoles López et al. (2020). The outcome is duration-weighted local-key fit to each annotation layer, not binary event-classification accuracy. |
| Interpretable musical cues tested against annotated keys | **Found:** Feisthauer et al. (2020), including an ablation. The V–I cue is weak as implemented; the combined model performs much better. Same-corpus parameter selection limits generalization claims. |
| A validated cutoff of *n* bars, chords, or seconds | **Nothing found** meeting the target of predicting analysts’ modulation-versus-tonicization decisions on a suitable annotated test set. Sliding-window choices and listener-memory times are not such a cutoff. |
| A controlled comparison showing how analysts weight duration versus cadence | **Nothing found** in the verified sources. Pedagogical rankings and listener experiments are informative but do not supply this measurement. |
| Independent multi-analyst binary labels, with rule-by-rule held-out testing | **Nothing found** in the verified material. This is a search outcome, not proof of nonexistence. |

### Three distinctions needed to interpret the evidence

1. **Class versus boundary:** analysts may agree that a passage modulates but disagree whether the destination key begins at a pivot, its dominant, or its tonic. Boundary-policy differences must not automatically be counted as disagreements about whether modulation occurs.
2. **Key estimate versus analytical category:** the key that best fits a short pitch window may be the tonicized key while the prevailing key remains unchanged. A local-key algorithm does not acquire a modulation interpretation merely by producing a key label.
3. **Cadential progression versus cadence:** finding V–I is not equivalent to finding formal closure. Even a phrase-ending applied progression can leave a choice between a tonicized half cadence in the home key and an authentic cadence in V.

## 1. Evidence about analysts and corpus-tested models

### 1.1 de Clercq (2015): a direct two-analyst comparison, with the requested distinction at the center of disagreement

**Author:** Trevor de Clercq.  
**Year:** 2015.  
**Title:** *A Model for Scale-Degree Reinterpretation: Melodic Structure, Modulation, and Cadence Choice in the Chorale Harmonizations of J. S. Bach*.  
**Venue:** *Empirical Musicology Review* 10(3), 188–206.  
**DOI / article:** https://doi.org/10.18061/emr.v10i3.4334 ; https://emusicology.org/article/id/4649/  
**Full text:** https://emusicology.org/article/4649/galley/5024/download/

**Verified passage — printed p. 195, PDF p. 8:**

> “The classic case of tonicization versus modulation comes to mind, where it may not be clear, for instance, whether we have a half cadence in the key of tonic or an authentic cadence in the key of the dominant.”

> “Within the test subset (about 10% of the total), we had identical encodings for over 95% of the cadence events. It was found that our primary differences did, in fact, concern the issue of tonicization versus modulation.”

**What was actually compared.** De Clercq asked another music-theory Ph.D., David Temperley, to analyze a portion of the chorales using the same encoding method. The encoding jointly specifies local key area, cadence classification, and soprano chord member at the arrival. The complete corpus contains 2,124 unique fermata events (p. 196). Thus the agreement statistic concerns **composite cadence-event encodings**, not a separately tabulated modulation/tonicization variable.

**Procedure — p. 195:**

> “The actual task of categorizing cadences was done by ear at the piano, using the shorthand described above, with the results stored in a separate tab-delimited text file (see Figure 11).”

**A concrete negative criterion — p. 194, discussion of chorale 1, bars 13–14:**

> “Note how the F natural in bar 13, which tonicizes the C-major chord under the fermata, is not strong enough to make this arrival sound like an authentic cadence in the key of IV.”

**What this answers.** It is direct evidence that two expert analyses can agree on most phrase-ending events while concentrating their disagreements in precisely this distinction. It also documents an analyst rejecting a new-key authentic-cadence reading despite chromatic tonicizing evidence.

**Limits.** There are only two analysts; the subset size is approximate; the passage does not explicitly establish blindness to the first analyst’s labels; and the activity includes hearing/playing rather than score-only judgment. No separate binary agreement, disagreement inventory, duration threshold, or model of the analysts’ cue weights is given. The paper’s broader predictive model concerns melodic structure and cadence choices, not a controlled test of duration-versus-cadence rules. **Do not report “analysts agree 95% about modulation versus tonicization.”**

**Second-pass data audit — original inspection, not a published reliability reanalysis.** Footnote 8, p. 205, directs readers to the encoded tab-delimited files. The reachable directory, https://www.midside.com/publications/chorales/, exposes five files: `chorale_cadences.txt`, `chorale_endings.txt`, `chorale_keys.txt`, `chorale_mel_modes.txt`, and `chorale_tsigs.txt`. The cadence file has 371 numbered rows, 25 marked `DUP`, and **2,124 event tokens** in the remaining rows, reproducing the published event count. Each event has one composite label, e.g. `I-HF5` or `V-PA1`. The other files supply melodic endings, global keys, modes, and time signatures—not a second analyst’s labels. **Nothing found in this release identifying Temperley’s subset, paired alternatives, or the individual modulation/tonicization disagreements.** No disagreement rate was recomputed.

**Precursor checked.** Trevor de Clercq (2013), *How Melody Engenders Cadence in the Chorales of J. S. Bach: A Corpus Study*, MWMC presentation text, https://www.midside.com/presentations/declercq_2013_mwmc_text.pdf. The “Methodology” section, p. 2, states:

> “I can say that I asked Davy Temperley to analyze a portion of the chorales, and the agreement level between our analyses level surpassed 95%.”

The duplicated “level” is in the source. Pages 2–3 discuss the same HC-in-I versus AC-in-V ambiguity; they do not supply the missing paired judgments or a cue-weight analysis. This is an earlier account of the **same check**, not an independent replication. Citation follow-up also found a stylistic-preference commentary and algorithmically generated multiple analyses, neither resolving the gap (§4.7).

**Relation to Q1.** This is an additional human-comparison finding, but it does not supply the strict, separate local-key or modulation-boundary agreement measurement requested there. Q1 has not been silently revised.

### 1.2 Nápoles López et al. (2020): the closest exact corpus evaluation

**Authors:** Néstor Nápoles López, Laurent Feisthauer, Florence Levé, Ichiro Fujinaga.  
**Year:** 2020.  
**Title:** *On Local Keys, Modulations, and Tonicizations: A Dataset and Methodology for Evaluating Changes of Key*.  
**Venue:** Proceedings of the 7th International Conference on Digital Libraries for Musicology (DLfM ’20), 18–26. ACM.  
**Correct published DOI:** https://doi.org/10.1145/3424911.3425515  
**Full text inspected:** https://hal.science/hal-02934937/document  
**Author’s published-version link:** https://napulen.github.io/media/modulation_tonicization/napoles20local.pdf  
**Dataset:** https://github.com/DDMAL/key_modulation_dataset

*Version caution: the inspected HAL manuscript contains a placeholder ACM DOI. The DOI above is the published one. Locations below give sections and PDF pages of the HAL copy, including its cover.*

**Research question — abstract, PDF p. 2:**

> “In our experiment, instead of assuming the music-theoretical meaning of the local keys predicted by an algorithm, we evaluate whether these coincide better with the modulation or tonicization annotations of the same musical fragment.”

**Annotation provenance — §3, PDF p. 6:**

> “All the annotations related to modulations have been obtained exclusively from the textbooks.”

> “Tonicizations rely on the roman numeral annotations of the chords and these were not always provided in the textbooks, therefore, we supplied some of them.”

**Materials.** The 201 excerpts come from five textbooks: Aldwell–Schachter–Cadwallader, Kostka–Payne, Reger, Rimsky-Korsakov, and Tchaikovsky. The mixture includes repertoire excerpts and author-composed instructional examples. These are selected modulation examples, not a representative sample of arbitrary score passages with and without modulation.

**A particularly important analyst-convention finding — §3.2, PDF p. 7:**

> “Rim and Tch also tend to set the annotations of the destination key of a modulation in the tonic degree, considering any preceding dominant chords as secondary dominants and, consequently, part of the departure key (as shown on Figure 1). Other theorists, on the other hand, often set the destination key already in the dominant chords that precede the tonic.”

This supplies concrete evidence of different **onset conventions**. It is not a controlled comparison in which those theorists analyzed the same passages independently.

**Test design — §4.3, PDF p. 8:**

> “The dataset of modulations and tonicizations introduced in Section 3 has been utilized only as a test set to these models.”

Existing symbolic local-key models are evaluated against two label streams: a modulation-level key and a tonicization-sensitive key. The metric weights key matches by onset duration; an additional MIREX score grants partial credit for related keys. The streams coincide wherever no tonicization distinguishes them. High overall fit therefore does not isolate success on the difficult passages.

**Result — §5, PDF p. 8:**

> “However, in Tch and especially Rim, where there is a heavier use of tonicizations, the local-key-estimation models show an inclination toward the tonicization predictions, rather than the modulation ones.”

**What this answers.** It demonstrates empirically that several models commonly described as local-key estimators can track tonicizations rather than the intended prevailing-key trajectory. It provides usable annotations for testing that distinction and exposes a real dependence on analytical convention.

**Limits.** This is not an experiment asking human analysts to choose between the two categories; the textbook samples differ between theorists. Some tonicization-related Roman numerals were supplied by the dataset authors. The study does not ablate “cadence required,” “stay at least *n* bars,” or “continue after the cadence.” Nor does it report binary classification F1 on independently agreed modulation/tonicization events. Its held-out use of the textbook collection is a strength, but the collection remains small and pedagogically selected.

**Second-pass repository audit — original inspection.** The GitHub tree at commit [`6602ae6a607edcbdf6384ee1899d2c414bf981b9`](https://github.com/DDMAL/key_modulation_dataset/tree/6602ae6a607edcbdf6384ee1899d2c414bf981b9) contains **201 Humdrum `.krn` scores**: 7 Aldwell, 15 Kostka–Payne, 117 Reger, 37 Rimsky-Korsakov, and 25 Tchaikovsky. I read six small score encodings spanning all five books, plus `get_keys.py` and `NOTES.md`; this is a schema/convention check, **not a new full-corpus musical analysis**. The inspected files were `aldwell/ex27-2a.krn`, `kostka-payne/ex18-3a.krn`, `reger/01.krn`, `rimsky-korsakov/3-5a.krn`, `rimsky-korsakov/3-10a.krn`, and `tchaikovsky/173a.krn`.

The encodings substantiate the published onset-convention warning. In Reger `01.krn`, the destination label `G=>:ii6` begins before the destination tonic; in Kostka–Payne `ex18-3a.krn`, `F=>:V` declares F major on its dominant. By contrast, Rimsky-Korsakov `3-5a.krn` retains `V7/IV`, `vi/IV`, `IV/IV`, `Cad64/IV`, and `V/IV` under the departure-key analysis, then declares `F=>:I` at the tonic in measure 4. Tchaikovsky `173a.krn` similarly moves from `V7/N` to `Db=>:I`. These are **observed annotation boundaries**, not this review’s independent judgments of when modulation truly occurs.

The extraction script derives `local_key` from `label.main_key` and `tonicized_key` from `label.secondary_key`, together with offset and chord information. Thus the two analytical levels are recoverable from Roman-numeral syntax; they are not stored as independently elicited binary judgments. **No independent-rater layers or explicit formal-cadence ground-truth field were found in the inspected schema.** Meter and score durations permit feature extraction, but would require additional parsing and an explicit definition of an excursion and cadence.

**Can duration/cadence rules be tested here?** A clearly scoped test of *reproducing these textbook conventions* is feasible after constructing candidate events and features. A test establishing that one rule predicts independent analysts generally is not: the labels inherit theoretical conventions, the examples were selected to illustrate modulation, and there is no representative negative set of arbitrary nonmodulating excursions. In particular, a later destination-key label in one book can reflect an onset convention rather than a requirement for a longer stay. The repository licenses score encodings CC BY-SA 4.0 and code MIT, according to its README.

### 1.3 Feisthauer et al. (2020): an interpretable cue-combination test, including ablation

**Authors:** Laurent Feisthauer, Louis Bigo, Mathieu Giraud, Florence Levé.  
**Year:** 2020.  
**Title:** *Estimating keys and modulations in musical pieces*.  
**Venue:** Proceedings of the 17th Sound and Music Computing Conference (SMC 2020), Torino, 323–330.  
**Full text:** https://hal.science/hal-02886399/document  
**Project data portal cited in the paper:** https://www.algomus.fr/data/

**Why V–I alone is insufficient — §2.2.1, printed p. 325, PDF p. 4:**

> “Due to tonicization, modulations can thus not be solely based on V → I, but such progressions are nevertheless important contributions to modulations.”

**Model.** The system combines three kinds of evidence: compatibility with a changing diatonic pitch collection; V–I harmonic anchoring; and distance between successive candidate keys. The anchoring heuristic requires at least two of three voice-leading signals: leading tone to tonic, dominant seventh to tonic third, and root-to-root motion from V to I. A dynamic program selects a key trajectory across the piece. This is a cue-based model rather than an opaque binary classifier.

**Corpus.** Thirty-eight movements from Mozart string quartets, with manually annotated tonalities and cadences. The reported key score is the percentage of beats with the annotated key correctly predicted.

**Verified ablation — Table 2, printed p. 329, PDF p. 8; checked in the table image/layout:**

| Model condition | Correct key prediction, percentage of beats |
|---|---:|
| Pitch-compatibility measure alone | 67.3% |
| V–I anchoring alone | 16.3% |
| No-modulation baseline | 50.0% |
| Best combination of measures | 84.8% |

**Authors’ interpretation — §4.3, printed p. 328:**

> “cV→I is generally high and does not significantly help the detection here, probably due to the false positives (see the discussion in the previous section).”

“Significantly” here should not be turned into a claim of a reported statistical significance test. The relevant interpretation is that this implementation of V–I evidence contributes little and generates false positives. It does **not** show that formally identified cadences are unhelpful.

**Important evaluation limitation — same section:**

> “Although no training set was separated from the corpus, we felt that overfitting was a minor risk due to the size of the corpus and the very small number of parameters.”

**What this answers.** Musical heuristics really were tested against annotated keys, and combinations outperform individual measures on this corpus. The results directly warn against treating any detected V–I as sufficient evidence of modulation.

**Limits.** Weights were selected on the evaluation corpus. The 84.8% is **not** analyst agreement, binary modulation/tonicization accuracy, or modulation-boundary F1. In the conclusion the authors explicitly leave evaluation of each modulation’s detected position for future work. The independent textbook test in §1.2 is therefore an important complement rather than a redundant result.

### 1.4 Brown et al. (2026): an explicit cadence-required policy used by working corpus analysts

**Authors:** Jenine L. Brown, Daphne Tan, Victoria Boerner, Yeonju Lindsey Lee.  
**Year:** 2026.  
**Title:** *A Context-Sensitive Analysis of the Pre-Dominant Function*.  
**Venue:** *Music Theory Online* 32(1).  
**DOI / full text:** https://doi.org/10.30535/mto.32.1.3 ; https://www.mtosmt.org/issues/mto.26.32.1/mto.26.32.1.brown.html  
**Dataset linked by the article:** https://doi.org/10.17605/OSF.IO/7PA6M

**Decision rule and worked rejection — footnote 14:**

> “The distinction between modulation and tonicization can also be debated. In our dataset, a modulation to a new local tonic required a cadence. As an example, the passage CM–DM6–GM would be analyzed as a tonicized half cadence in C major (Clendinning and Marvin 2021, 402–3) rather than as a modulation to V (G), given that the D major chord is not in root position (Caplin 1998).”

**Actual analyst procedure — §2.1:**

> “Three analysts created the dataset, with one providing an initial version while the other two reviewed the entire dataset three times each.”

> “During each round of review, discrepancies in interpretation were discussed between all analysts; some discrepancies led us to refine analytical methodologies and to revisit earlier analyses to ensure that the correct analytical method was applied consistently across the entire dataset”

**What this answers.** The authors document a criterion actually implemented in an analytical dataset, not simply a general textbook maxim. The destination-key dominant’s inversion can determine whether an apparent cadence qualifies under their adopted formal theory. The dataset covers all 22 sonata-allegro movements of Mozart’s piano sonatas and 1,129 dominants.

**An important complication — §2.5:**

> “we identified twelve cadences in the movement, while Hentschel, Neuwirth, and Rohrmeier identified twenty.”

This comparison concerns K. 279/i. Their explanations include a V–I occurring too early within a main theme and events regarded as post-cadential codettas. Thus a cadence-required modulation rule inherits disagreement over **what counts as a cadence**, including formal function, not only chord content. These counts are reported directly in prose; they are not a modulation-agreement statistic.

**Limits.** Repeated collaborative review produces a consensus analysis; it does not measure independent agreement. The paper studies predominant function, not binary key-change classification. Although chord onsets and durations were collected, §2.1 explicitly places analysis of the temporal data beyond the article’s scope. It therefore does not validate a length-of-stay rule.

### 1.5 Brown, Tan, and Lin (2023): the original Mozart data report and an audit of the actual workbook

**Authors:** Jenine Brown, Daphne Tan, Michelle Lin.  
**Year:** 2023; published 7 March, in an issue designated 2021.  
**Title:** *An Analytical Dataset of Approaches to V in Mozart*.  
**Venue:** *Empirical Musicology Review* 16(2), 341–350.  
**DOI / official text:** https://doi.org/10.18061/emr.v16i2.8511 ; https://emusicology.org/article/id/4775/  
**PDF:** https://emusicology.org/article/4775/galley/5260/download/  
**Public workbook:** https://osf.io/7pa6m/ ; direct file https://osf.io/download/pre53/

**Verified process — p. 344, “Dataset Creation Process”:**

> “Discrepancies in interpretation were discussed at an initial stage between JB, DT, and ML, and at a later stage between JB and DT, to arrive at consensus.”

> “No computational tools (e.g., key finding algorithms, tools for phrase segmentation) were used.”

The report says Brown and Tan separately reviewed the whole dataset twice, with revisions to methodology and earlier analyses as discrepancies emerged. The later 2026 article describes three rounds. These version-specific accounts document review, not independently preserved pre-consensus judgments; they should not be combined into an agreement statistic.

**Why “local key” is not automatically a binary modulation label — p. 345:**

> “A local minor key within a global major key could suggest the presence of modal mixture.”

The example is K. 533/i, mm. 36–41, surrounded by C-major music. A change in the workbook’s local-key column therefore cannot simply be counted as a modulation without interpreting the ontology and context.

**Cadence comparisons — notes 6–7, pp. 347–348.** The report states that its analysis agrees with 69 of 70 half-cadence instances listed by Martin and Pedneault-Deslauriers (2015). Conversely, for K. 279/i it reports:

> “we compared our dataset to the Annotated Mozart Sonatas corpus (Hentschel, Neuwirth, & Rohrmeier, 2021) for cadences listed in K. 279/1 and found only 60% agreement”

The authors count 12 versus 20 cadences and explain the difference through formal function, including presentations and codettas. These comparisons have different scopes and denominators; neither is binary modulation/tonicization agreement, and the first does not measure agreement on all possible noncadences. They are the **data-report authors’ comparisons**, not newly recomputed results here; the cited comparison sources were not independently reanalyzed. Together they show why one should neither universalize the 60% nor presume cadence labels are framework-neutral.

**Second-pass workbook audit — original inspection.** The public file is `Public Mozart Dataset Brown Tan Lin v4.0.xlsx`, internally dated **12 February 2025**. Its single sheet has 23 columns and **1,129 musical data rows spanning 22 movements**; the additional sheet rows are explanatory notes and a change log, not extra events. Each data row centers on one V and up to three preceding harmonies. Columns include global/local key, formal location, V-arrival measure, cadence type, and onset/length for the four possible harmonic events. There is **no explicit binary modulation/tonicization field, independently retained analyst field, or exhaustive continuous key-area boundary track**.

Crucially, the lengths are **individual harmonic-event durations in meter-dependent beats**, not duration of a destination-key area (report p. 346). Some dominant lengths offer a second, prolonged interpretation in brackets. The version-4 change log includes HC→NC revisions at K. 330/iii, mm. 24 and 119, among other changes. That documents revisions to a consensus dataset—not an independent disagreement distribution.

**Can duration/cadence rules be tested here?** The workbook is useful for testing associations involving dominant approaches, chord duration, formal function, and the adopted cadence labels. By itself it is **not a ready benchmark for minimum destination-key duration versus cadence confirmation**: the complete key-area span and an independently judged binary outcome are missing. Scoring a cadence-required rule against labels created under that policy would test conformity to the policy, not independently validate it. Full scores, an explicit segmentation procedure, and fresh judgments retaining alternative analyses would be needed for the stronger test.

**Audit provenance.** Workbook SHA-256: `62c5d6a1ed6386b660390d8608f7680d6c5e7fc00136fb74ee6c06ebfe7de76a`. The audit checks file shape and interpretability; it does not fit a threshold, estimate accuracy, or create new analyst labels. The article’s CC BY-NC license was verified; a separate workbook license was not established.

## 2. Proposed criteria and annotation conventions

The following sources answer **what criteria are proposed**, but must not be mistaken for empirical demonstrations of how a population of analysts decides.

### 2.1 John Paul Ito (2011): sustained scale evidence outranks the local dominant cue

**Author:** John Paul Ito.  
**Year:** 2011.  
**Title:** *Distinguishing between Modulation and Tonicization in Cadences*.  
**Venue:** *Notes on Form*, Carnegie Mellon University course handout, 2 pp.  
**Full text:** https://www.andrew.cmu.edu/user/johnito/music_theory/Form/Form1PhrPer/ModulationTonicization.pdf

**First cue — p. 1:**

> “The first cue has to do with how long we have been hearing new scale degrees. It takes some time to really modulate to a new key, and accidentals thrown in at the last moment won’t create a sense of modulation.”

**Ranking and exception — p. 2:**

> “The first cue is more reliable than the second. You will sometimes find tonicized half cadences employing the dominant chord’s own root position V7. But it is much more unusual to find a tonicized half cadence that has been preceded by several measures in which the scale of the dominant has been used consistently.”

**Interpretation.** The criterion is not elapsed time alone: the passage must consistently project the destination scale. Ito also examines whether the apparent dominant of the destination key has cadentially convincing inversion/voice leading. Crucially, root-position V7 is supporting evidence, not a guarantee.

**Status:** explicit, ranked pedagogical heuristics with notated examples. **No analyst experiment or corpus validation found in this handout.** “Several measures” is qualitative guidance, not an estimated threshold.

### 2.2 Robert Hutchinson (undated online edition): eventual cadence, stronger preparation, retrospective analysis

**Author:** Robert Hutchinson.  
**Year:** Undated online edition inspected; a publication year for this version was not verified.  
**Title:** *Music Theory for the 21st-Century Classroom*, §22.2, “Tonicization versus Modulation.”  
**Venue:** University of Puget Sound, open online textbook.  
**Full text:** https://musictheory.pugetsound.edu/mt21c/TonicizationVersusModulation.html

**Verified passages — §22.2:**

> “Tonicization, involving secondary chords, can be as short as two chords (V/V to V, for example) but can sometimes encompass several measures as in the following example.”

> “A modulation to a new key requires an eventual cadence to confirm that new key.”

> “This means there will be ambiguity between a tonicization and a short modulation ending in an authentic cadence, especially in music with fast harmonic rhythm, like Bach chorales (usually in quarter-note harmonic rhythm).”

**Interpretation.** The chapter recommends locating the cadence and working backward to see whether the destination dominant was approached by destination-key predominants, then finding a logical pivot. The text distinguishes stronger cadential preparation from a bare V–I. Length alone cannot separate the categories because tonicization can occupy several measures.

**Status:** a clear procedural account of analysis, **not an observed decision study or tested classification rule**. “Eventual” confirmation also makes this a retrospective criterion; it does not locate a real-time listener’s moment of certainty.

### 2.3 DCML (undated maintained guidelines): autonomy, prevalence, cadences, and an onset convention

**Author:** Digital and Cognitive Musicology Laboratory (corporate author).  
**Year:** Undated maintained documentation, accessed for this review.  
**Title:** *DCML Guidelines*, “Questions & Examples,” subsection “Modulation and Secondary Keys.”  
**Venue:** DCML harmony annotation standard, online documentation.  
**Full text:** https://dcmlab.github.io/standards/build/html/reference/examples.html

**Category distinction — “Modulation and Secondary Keys”:**

> “For distinction, the common-place distinctions based on the autonomy (prevalence, cadences) of the new key come into play.”

The preceding sentences explicitly distinguish a modulation from temporary tonicization to a secondary key. Uncertain cases are checked against the annotator’s conception of the larger disposition of keys.

**Boundary policy — “Positioning a modulation”:**

> “the change of local key should be annotated as early as consistently possible.”

The documentation immediately allows exceptions, illustrating a preference for a cleaner representation of a cadential ending.

**Status.** This is primary evidence about **instructions governing corpus annotation**. It is not independent evidence that annotators uniformly implement the instruction or that the resulting binary distinction is reproducible. The onset rule also differs from a rule that starts every new key only on the arrival tonic. This distinction helps interpret the textbook differences in §1.2.

### 2.4 Caplin (2004): a cadence is a formal-function judgment, not just a chord pattern

**Author:** William E. Caplin.  
**Year:** 2004.  
**Title:** *The Classical Cadence: Conceptions and Misconceptions*.  
**Venue:** *Journal of the American Musicological Society* 57(1), 51–118.  
**Author-hosted full text:** https://williamcaplin.com/download/caplin-classical-cadence%20(1).pdf

**Why “cadence required” does not settle everything — p. 51:**

> “a cadence recognized by one writer often fails to meet the requirements for cadence set by another.”

**A specific formal exclusion — p. 59:**

> “the initial four-measure phrase of the sentence, what I have termed a presentation, never closes with a cadence, even if its final harmonic progression (V–I) suggests one.”

**Interpretation.** If modulation requires cadence under a Caplin-based policy, a V–I in an initiating or post-cadential context may fail the test despite looking harmonically cadential. This explains why a chord-pattern detector and an analyst applying formal-function theory can diverge.

**Status:** theoretical argument and comparative analysis, primarily grounded in the Classical instrumental repertoire. Relevant portions were inspected, not all 68 PDF pages. **No modulation-versus-tonicization analyst-agreement experiment or binary classifier validation was found in those portions.** His typical phrase-length discussion must not be converted into a universal minimum duration for modulation.

### 2.5 Pescarini (2020): tonic marking plus cadential constituency

**Author:** Diego Pescarini.  
**Year:** 2020.  
**Title:** *Locality in music and syntax: a minimalist analysis of modulation*.  
**Venue:** *Quaderni di Linguistica e Studi Orientali / Working Papers in Linguistics and Oriental Studies* 6, 161–171.  
**Full text inspected:** https://hal.science/hal-03094866/document

**Verified passage — §3.3, HAL PDF p. 7:**

> “Given this state of affairs, we can define modulation as a process of tonicisation that takes place in the context of a cadence: if a new tonic is introduced at the edge of a phrase, the new tonic will be will become the centre of the newly established key domain”

The duplicated “will be will” is in the manuscript. Its Clementi example distinguishes an applied dominant within the phrase from its recurrence in a cadential formula at the phrase edge; the latter establishes the key domain extending into the following phrase.

**What this adds.** It makes structural location explicit: tonicizing harmony alone does not establish a key domain. The proposed account uses linguistic locality/phase concepts rather than a duration cutoff.

**Limits.** A formal theoretical proposal with worked examples, not an analyst experiment or annotated-corpus rule test. Some formulations and restrictions are specific to this account and should not be treated as universally accepted definitions. A sentence earlier in §3.3 appears to reverse “former/latter”; the explicit definition and worked example quoted here avoid relying on that wording.

### 2.6 Burkhart (2022; lecture originally 2002): the binary distinction is framework-dependent

**Author:** Charles Burkhart; German translation of the original lecture by Sigrun Heinzelmann.  
**Year:** 2022 online publication; original Munich lecture 2002.  
**Title:** *Die Modulation bei Heinrich Schenker in Theorie und Praxis*.  
**Venue:** In Stefan Rohringer, ed., *Musiktheorie – »Begriff und Praxis«. 2. Jahreskongress der Deutschen Gesellschaft für Musiktheorie München 2002*, GMTH Proceedings 2002, 19–44.  
**DOI / record:** https://doi.org/10.31751/p.215 ; https://www.gmth.de/proceedings/artikel/215.aspx  
**Full text:** https://storage.gmth.de/proceedings/articles/215/pdf/gmth-proceedings-artikel-215.pdf

**Verified passage — p. 24, PDF p. 7:**

> “Der Begriff ›Tonikalisieren‹ impliziert also ein mehrschichtiges Verständnis der Struktur – einen Hintergrund und einen Vordergrund –, was beim Begriff ›modulieren‹ nicht der Fall ist.”

**Translation:** “The term ‘tonicizing’ thus implies a multilayered understanding of structure—a background and a foreground—which is not the case with the term ‘modulating.’”

**Interpretation.** Burkhart explains tonicization as elaboration of a Stufe in its own key. This is a hierarchical meaning, not merely a very short excursion. A substantial foreground key area can remain subordinate at a deeper level. Before combining annotations, therefore, one must establish whether their authors are using the same sense of tonicization.

**Status:** theoretical exposition with score analyses. The terminology and introductory examples were inspected; **no controlled analyst comparison or numerical duration-rule test found there**. The publication year is verified from the GMTH record, not inferred from a search engine’s crawl date.

### 2.7 Feisthauer (2021): French definitions and the same empirical research program

**Author:** Laurent Feisthauer.  
**Year:** 2021; defended 18 May.  
**Title:** *Annotation automatisée des métadonnées structurelles dans les partitions musicales : Cas des modulations et des cadences pour la forme sonate*.  
**Venue:** Ph.D. thesis in computer science, Université de Lille.  
**Record:** https://pepite.univ-lille.fr/ori-oai-search/notice/view/2021LILUI032  
**Full text:** https://pepite-depot.univ-lille.fr/LIBRE/EDSPI/2021/2021LILUI032.pdf

**Verified criterion — §2.2, printed p. 16, PDF p. 18:**

> “Comme établir une nouvelle tonalité locale, c’est aussi changer les relations et les fonctions de chacun des degrés, la modulation doit être préparée et la tonalité d’arrivée reste la tonalité locale pendant quelques mesures.”

**Translation:** “Since establishing a new local key also means changing the relationships and functions of each degree, modulation must be prepared and the destination key remains the local key for a few measures.”

**A concrete rejection — same page:**

> “On pourrait penser qu’on module en Sol Majeur mais il n’en est rien. On revient tout de suite en Ré mineur sans ambiguïté puisqu’on a une cadence parfaite en Ré mineur dont le point d’arrivée est sur le premier temps de la mesure 8.”

**Translation:** “One might think that there is a modulation to G major, but that is not the case. We immediately return unambiguously to D minor, since there is a perfect cadence in D minor whose arrival is on the first beat of measure 8.”

**Status.** The thesis gives a native French formulation and a notated counterexample: the immediate home-key cadential return defeats a modulation interpretation. Its introduction describes the Mozart and textbook experiments discussed above. Those shared experiments should **not be counted as independent replications**. The introduction and relevant definitions were inspected; the thesis was not read in full. “A few measures” is an adopted qualitative description, not an independently fitted threshold, and “must be prepared” should not be exported as a universal rule excluding direct modulation.

## 3. Adjacent empirical evidence: useful, but different response variables

### 3.1 Farbood (2016): duration and cadence affect tonal memory, not a binary analytical cutoff

**Author:** Morwaread M. Farbood.  
**Year:** 2016.  
**Title:** *Memory of a Tonal Center after Modulation*.  
**Venue:** *Music Perception* 34(1), 71–93.  
**DOI:** https://doi.org/10.1525/mp.2016.34.1.71  
**Author-hosted full text:** https://bpb-us-e1.wpmucdn.com/wp.nyu.edu/dist/f/11865/files/2020/08/Farbood_MP_2016_Memory_after_Modulation.pdf

**Verified result — abstract, p. 71:**

> “The tension slopes following the modulations indicated a gradual decay in the memory of the previous key as the length of the new key section increased. When sequences lacked cadences, traces of the initial key appeared to persist longer.”

**Interpretation of the cadence manipulation — General Discussion, p. 90:**

> “Although the memory of the original key faded increasingly with longer time spans in a new key, the decay was more marked for Type I sequences, which incorporated cadences in the new key.”

**Design.** Musically trained listeners rated harmonic tension in constructed chord sequences. Experiment 1 varied the duration of the intervening key area from 3 to 21 seconds and used contrasting harmonic contexts; Experiment 2 extended durations to 45 seconds and compared returns to the initial key with departures to a third key. These are listening judgments, not score annotations.

**What this answers.** It provides experimental evidence that duration and harmonic/cadential context influence the persistence of the preceding key. It supports considering both temporal and structural evidence rather than assuming that elapsed time alone determines tonal establishment.

**What it does not answer.** The often-citable finding that the original key was retained after 15–20 seconds, with insufficient evidence beyond 20 seconds, is **not a 15–20-second boundary between tonicization and modulation**. Remembering the old key and representing the current key are not mutually exclusive. Cadential and noncadential contexts also differ in broader progression characteristics; this is not a matched-score binary analyst decision experiment.

### 3.2 Ferenc (2015): qualitative reports of real analytical difficulty in a classroom

**Author:** Anna Ferenc.  
**Year:** 2015.  
**Title:** *Transforming Passive Receptivity of Knowledge into Deep Learning Experiences at the Undergraduate Level: An Example from Music Theory*.  
**Venue:** *Collected Essays on Learning and Teaching* 8, article beginning p. 55.  
**DOI / record:** https://doi.org/10.22329/celt.v8i0.4254  
**Full text:** https://celt.uwindsor.ca/index.php/CELT/article/download/4254/3550

**Verified student reflection — Table 1a, statement 6, p. 59:**

> “The differences between tonicization and modulation also became clearer to me because I knew how to identify tonicization but I was never sure if I should identify a phrase as having modulated or just tonicizing a new key.”

**Another reflection — Table 1b, statement 17, pp. 61–62:**

> “Even so, the example which the author presented turned out to be quite controversial because it did not fall into the definitions of tonicization and modulation as defined in class.”

**What was studied.** Second-year music majors worked in author/editor pairs on a modulation-related explanatory project. Thirty-six students participated in the qualitative study of reflections. The “author” in the second quotation is the student partner, not the author of a published theory textbook.

**Status.** This is genuine, primary qualitative evidence that learners encounter borderline cases when applying class definitions, and that discussion changes their understanding. It is **not** expert inter-analyst agreement, an inventory of cue-dependent decisions, or a controlled demonstration that the project improves binary classification accuracy. Self-reported clarity should not be converted into measured analytical reliability.

### 3.3 Rojo González and Santini (2019): window-length sensitivity and pivot localization

**Authors:** María Rojo González, Simone Santini.  
**Year:** 2019.  
**Title:** *Structural Characterization of Musical Harmonies*.  
**Venue:** arXiv preprint 1912.12362v1; no peer-reviewed publication venue verified here.  
**Record / full text:** https://arxiv.org/abs/1912.12362 ; https://arxiv.org/pdf/1912.12362

**Verified passage — §5, pp. 10–11:**

> “The problem is made more complicated by the fact that there is, in these cases, no established ground truth: whether a series of chords are a tonicization (or a false modulation) or simply a few chords far from the tonal center, is a matter of interpretation, and different analysts may (and will) differ in their analysis.”

**Reported evaluation — §5, p. 11:**

> “The data are based on a sample of 55 modulations from musical pieces of the XVII, XVIII, and XIX centuries. In about 97% of the cases, the estimated pivot is within two chords of the actual one.”

**Interpretation.** The sliding-window model combines numerical key evidence with harmonic grammar. The authors discuss shorter windows overdetecting tonicizations and longer windows smoothing away brief events; they suggest style-dependent window choices. Major and minor modes are collapsed in the key representation.

**Limits.** The quoted performance is pivot localization on a sample of modulations, not discrimination between modulation and tonicization. The inspected results do not establish an independently double-annotated ground truth or a held-out search for an optimal binary cutoff. Their statements about analyst disagreement are arguments about interpretation, **not a measured disagreement study**. Window length is a modeling scale, not a validated musical definition.

### 3.4 Tsai (2026): current corpus work on multiscale tonal continuity, not a binary classifier

**Author:** Chen-Gia Tsai.  
**Year:** 2026, submitted 9 November.  
**Title:** *Constraining Evidence Strength in Bayesian Tonal-State Inference: A Posterior-Continuity Diagnostic*.  
**Venue:** arXiv preprint 2611.12006v1, independent researcher; no peer-reviewed publication verified.  
**Record / full text:** https://arxiv.org/abs/2611.12006 ; https://arxiv.org/pdf/2611.12006

**Verified clarification — §4.1, p. 8:**

> “In this analysis, expert annotations locate key changes and characterize their contexts, including the subcorpus screening, but they do not serve as targets for posterior concentration. The constraint on evidence strength comes from the posteriors themselves.”

**What it contributes.** The study examines pitch-evidence strength and posterior continuity across 26 subcorpora of the Distant Listening Corpus, with a multiscale Mozart example. It explicitly allows local and prevailing-key interpretations to coexist over different spans.

**Limits.** Its continuity criterion and window sizes are **not** a learned human modulation/tonicization boundary. The study does not test cadence and length-of-stay rules against independently elicited binary judgments. Relevant introduction, methods, and discussion passages were inspected; detailed table values are not used here. Its chief relevance is as a recent warning against collapsing temporal scale and prevailing-key identity.

### 3.5 Mizener and Dowling (2022): associated manuscript recovered; expert confirmation and a cadence-defined scoring window

**Authors:** Brendon Mizener, W. Jay Dowling.  
**Year / journal work:** 2022.  
**Title:** *Real-Time Modulation Perception in Western Classical Music*.  
**Venue:** *Music Perception* 39(5), 484–502.  
**DOI / publisher:** https://doi.org/10.1525/mp.2022.39.5.484  
**Associated public project:** https://osf.io/n8c6h/  
**Manuscript actually inspected:** `Code/RTMParticle_rev.Rmd`, uploaded 17 September 2021; https://osf.io/download/vx5eb/ ; file metadata https://api.osf.io/v2/files/vx5eb/ . This RMarkdown file contains the same title and authors, manuscript prose, and analysis code. **It predates publication; equivalence to the final journal text has not been verified.** The journal endpoints still returned HTTP 403.

**Newly verified primary passage — associated 2021 manuscript, Methods → “Stimuli,” lines 260–266 in the downloaded source:**

> “Harmonic analysis was performed on musical works to identify excerpts that matched the modulation criteria described above, and confirmed independently by two outside musical experts.”

> “Each excerpt also had to meet structural criteria including the presence of a single modulation, surrounded on either side by a stable tonic area, and enough time to instantiate the initial key before the modulation occurred.”

This is meaningful **independent expert confirmation of selected stimuli** and upgrades the first pass’s poster-only account. It does not provide a denominator of candidate passages, rejected or borderline cases, separate expert labels, an agreement coefficient, or expert cue weights. Independent confirmation is stated; blindness is not established.

**The critical scoring assumption — same section:**

> “The window for each modulation ended at the tonic chord of an authentic cadence in the new key.”

> “Technically speaking, the cadence that marked the end of the modulation hit window may not represent a true confirmation of the new key, as might be seen in a larger musical form like a sonata development. However, for the purposes of the present study, since the excerpts were short and participants were actively listening for modulations, we assumed that this cadence would function as such a confirmation.”

Listeners clicked when they heard a modulation. Only their first click per excerpt was analyzed; a click within the predefined window counted as a hit. The manuscript describes 42 modulating and seven nonmodulating excerpts. **Perceptual performance under this scoring window cannot independently establish that an authentic cadence is a necessary or sufficient analytical modulation criterion:** confirmation is part of the scoring assumption, and the authors explicitly qualify it.

**Second-pass data inspection — original check.** The associated `stimdata.csv`, https://osf.io/download/gbdtq/, has **42 rows and 27 columns**, covering the modulating excerpts, not all 49 stimuli. Fields include `rw_start`, `rw_end`, `ex_len`, `tcrit`, `tpre`, `tpost`, and `rw_len`. These make the time-window operationalization inspectable; they do not form a general corpus of independently classified tonicizations and modulations. No response statistics were recomputed for this review. Manuscript SHA-256: `2652ecdd01de2149d473ad3ae8c91b913c95226390d7884b924b36bb3833aea7`.

**Earlier primary material retained:** the one-page SWPA 2021 poster, https://bpb-us-e2.wpmucdn.com/labs.utdallas.edu/dist/f/100/files/2021/07/BM-SWPA2021-Poster2.pdf, states in “Summary,” item 3:

> “The most helpful surface feature is a sustained pitch that both provides reference and time to allow for listener comprehension.”

**Verdict.** Relevant real-time listening evidence with expert-vetted stimuli, now documented beyond the poster. **A broadly validated score-analyst binary decision rule: nothing found in the inspected methods. Final journal wording and numerical results: not verified.** All new manuscript quotations above belong to the associated 2021 version, not silently to the 2022 publication.

## 4. Additional screened sources, exclusions, and unresolved leads

This section retains sources substantively considered during the search without presenting them as positive answers. “Not verified” is not the same as “the source contains no answer.” Incidental search hits, anonymous SEO pages, unrelated uses of “tonicity,” and works merely appearing in a bibliography are not treated as screened research evidence.

### 4.1 Japanese corpus documentation: an explicit warning against treating every key label as modulation

**Author:** JAIST/Tojo-laboratory project, *統計的文法理論と構成的意味論に基づく音楽理解の計算モデル* (corporate/project attribution; no individual page author stated). The page credits harmonic analyses to practicing organists including 即興工房TOKYO, led by 浅井寛子.  
**Year:** Undated webpage.  
**Title:** *オルガン小曲集の解析* [Analysis of the Orgelbüchlein].  
**Venue:** Japan Advanced Institute of Science and Technology project documentation.  
**Primary page:** https://www.jaist.ac.jp/is/labs/tojo-lab/kiban-A/software.html

**Verified passage — “和声分析参考事例集の構築と留意点,” sixth bullet:**

> “調性の変わり目となる部分は転調の発生箇所を主張するものではない。厳密に転調を定義するならばカデンツの存在が必要であるが、曲中に一時的に他調の和音が使われることはありうることである。それを転調と捉えるか否かについての議論は本取組の対象外であり”

**Translation:** “Places where the key changes do not claim to identify points where modulation occurs. If modulation is defined strictly, a cadence is necessary, but chords of another key can be used temporarily within a piece. Discussion of whether to regard this as modulation is outside the scope of this project.”

**Verdict:** useful primary evidence of annotation scope and a stated cadence criterion. **Excluded as a ground-truth corpus for validating the binary distinction**, because its creators explicitly leave that decision outside the project. It does not supply analyst agreement.

### 4.2 Emura, Miura, and Yanagida (2004): key detection, not the distinction

**Authors:** 江村伯夫 (Norio Emura), 三浦雅展 (Masanobu Miura), 柳田益造 (Masuzo Yanagida).  
**Year:** 2004.  
**Title:** *調内音としての適合性と機能的適合性に基づく調の判定*; printed English title: *Key and mode judgement based on weighting by on-scale feasibility and functional harmony*.  
**Venue:** FIT2004, 第3回情報科学技術フォーラム, G-017, 379–382.  
**Full text:** https://ipsj.ixsq.nii.ac.jp/record/154874/files/KJ00006540894.pdf

**Inspection:** all four scanned pages were inspected as images. The method combines pitch-in-scale and functional-harmonic suitability to narrow key candidates while reading melody data.

**Passage answering the requested distinction: nothing found.** The article concerns selection among 24 candidate keys, not classification of an excursion as modulation or tonicization. No passage is offered as if its key-detection task answered the binary question. **Nothing found in the inspected article testing modulation versus tonicization labels or comparing analysts’ decisions.** Excluded from the answering evidence.

### 4.3 Chinese-language annotation guide: a different task and ontology

**Author:** instr3 / MIRDataManager project (GitHub handle/project attribution, not a verified personal author name).  
**Year:** Undated version inspected; repository history was not used to assign a publication year.  
**Title:** *和弦标注指南* [Chord annotation guide], in `Tutorial/Tutorial.md`.  
**Venue:** MIRDataManager GitHub documentation.  
**Primary text:** https://github.com/instr3/MIRDataManager/blob/master/Tutorial/Tutorial.md

**Verified passage — “如何标记调性,” item 2:**

> “对于关系大小调中的转调（例如a小调转C大调），一般不按1处理，而是将其视为一个调性。视为哪个调性由关系大小调哪个在全曲中占有主导地位决定”

**Translation:** “For modulation between relative major and minor (for example, A minor to C major), generally do not proceed according to item 1, but regard them as one key. Which key to regard it as is determined by which of the relative major/minor keys predominates in the whole piece.”

**Verdict:** a real annotation convention, but for audio-oriented contemporary-music chord labeling, with a key simplification that differs from the target tonal-score ontology. **No tested modulation-versus-tonicization decision rule or analyst comparison found.** Its use of 离调 also spans examples that should not automatically be equated with a narrow applied-dominant definition of tonicization.

### 4.4 Sandoval-Cisternas (2018): full text recovered; terminology convergence on two pre-analyzed excerpts

**Author:** Enrique Sandoval-Cisternas.  
**Year:** 2018.  
**Title:** *Undergraduate Music Theory Terminology Used by Selected Spanish-Speaking Instructors in Chile: Development, Similarities, and Limitations*.  
**Venue:** M.A. thesis, Music, University of Kentucky; *Theses and Dissertations—Music* 119.  
**Record / DOI:** https://uknowledge.uky.edu/music_etds/119/ ; https://doi.org/10.13023/etd.2018.243  
**Recovered full text:** https://www.academia.edu/77410049/Undergraduate_Music_Theory_Terminology_Used_by_Selected_Spanish_Speaking_Instructors_in_Chile_Development_Similarities_and_Limitations  
**Saved reading copy:** [sandoval-cisternas-2018-terminology.pdf](sandoval-cisternas-2018-terminology.pdf).

The institutional PDF endpoint was blocked, but a complete 104-page thesis was recovered through Academia in the second iteration. Relevant full-text methods, results, and discussion are now primary-verified.

**Task description — §5E, printed p. 55, PDF p. 67:**

> “Key and Roman numeral analysis are provided, and both questions contain a hyperlink with an audio example of each excerpt.”

Question 19 presents an applied-dominant tonicization of V, returning to the original D-major key. Question 20 presents a longer G-major-to-D-major change, ending in the destination key. Thus **the instructors saw supplied analytical information and were asked for terminology**, not to perform an unconstrained key analysis of unfamiliar, unannotated passages.

**Verified results — Table 15, p. 55 / PDF p. 67, read in the table image/layout.** For the tonicization example, subjects 1, 2, 3, 4, and 6 use *función transitoria*; subject 2 additionally gives *doble dominante*; subject 5 does not answer. All six give *modulación* for the modulation example.

**Discussion — §6.7, p. 73 / PDF p. 85:**

> “As Table 15 shows, the terminology used to label modulation has a total agreement along the answers (‘modulación’).”

**What this adds.** This is an actual same-example comparison among six Chilean instructors and evidence of convergent terminology for the intended concepts—not merely a list of competing textbook definitions. The first pass’s full-text access gap is resolved.

**Limits.** Two illustrative examples, supplied key/Roman-numeral analyses, and simultaneous differences in duration and return-versus-different-ending prevent isolating the decision criterion. Terminology convergence is **not** a general modulation/tonicization reliability estimate or validation of a minimum-duration rule. **A controlled test of cadence versus duration: nothing found in these survey questions/results.** The thesis is in English and concerns Spanish-speaking instructors; it is not counted as a Spanish-language experiment.

### 4.5 Wieland (undated): a useful anthology, not primary verification of five textbooks

**Author:** William Wieland (compiler/page author).  
**Year:** Undated webpage.  
**Title:** *Modulation and Tonicization*, in *Theory Things*.  
**Venue:** personal teaching website.  
**Page:** https://williamwieland.com/theory/vofv/modulate.htm

The page was read. It reproduces passages attributed to Aldwell–Schachter, Burstein–Straus, Clendinning–Marvin, Kostka–Payne, and Laitz, with edition/page references. They emphasize duration/significance, cadence, continuation, predominant preparation, and an imprecise boundary.

**A quotation as reproduced there — attributed to Aldwell and Schachter, third edition, p. 209:**

> “The two terms overlap to a considerable extent; we cannot precisely determine where one stops and the other begins.”

**Verification status:** this wording was verified **on Wieland’s page**, not against the original book. It is a secondary discovery aid, not five independently verified primary sources. The report’s positive textbook criteria instead rest on the directly accessible sources in §2. **No empirical analyst comparison or rule-validation result is supplied by the anthology.**

### 4.6 Other deliberately considered leads, not claimed as verified answers

- **Brett Clement (2019), *Diatonic and Chromatic Tonicization in Rock Music*, *Journal of Music Theory*, DOI https://doi.org/10.1215/00222909-7320450.** Discovered through scholarly/full-text search as a possible genre-specific qualification. Original article methods and relevant passages were not inspected in primary full text in this review. **Answering quotation: not verified.** It is not cited as proof that common-practice cadence criteria generalize to rock, nor as an analyst-comparison study.
- **William Forde Thompson and Lola L. Cuddy (1989), *Sensitivity to Key Change in Chorale Sequences: A Comparison of Single Voices and Four-Voice Harmony*, *Music Perception* 7(2), 151–168, https://doi.org/10.2307/40285455.** Identified in citation following as auditory key-change research. A publicly indexed copy was located at https://pure.bond.edu.au/ws/portalfiles/portal/198485145/Sensitivity_to_Key_Change_in_Chorale_Sequences.pdf but was not read for this review. **Passage answering modulation versus tonicization: not verified.** Not presented as a same-score analyst comparison.
The Brown–Tan–Lin (2023) data report, previously an unread lead, was recovered and inspected in the second iteration and is now treated substantively in §1.5, together with the actual workbook. It is no longer an unresolved lead.

These leads are retained for handover, not counted as additional answering studies. Sources encountered only in another work’s bibliography, without substantive follow-up, are not independently assessed here.

### 4.7 Targeted citation-following: relevant-looking works that do not supply the missing binary judgments

**Matthew Woolhouse (2015), *Probability and Style in the Chorales of J. S. Bach*, *Empirical Musicology Review* 10(3), 207–214.** DOI https://doi.org/10.18061/emr.v10i3.4861 ; full text https://emusicology.org/article/4644/galley/5019/download/ . This direct commentary on de Clercq was inspected through its experiment and discussion. It states on p. 209:

> “My aim was to test whether students, versed in four-part harmony à la Bach chorales, could distinguish between more- and less-stylistic cadences based upon the frequencies reported by de Clercq.”

Its classroom forced choice is about **Bachian style**, not modulation versus tonicization; figuration is manipulated. **Nothing found supplying de Clercq and Temperley’s disputed event list or a new binary analyst comparison.** It should not be counted as a replication of that comparison.

**Nathaniel Condit-Schultz, Yaolong Ju, and Ichiro Fujinaga (2018), *A Flexible Approach to Automated Harmonic Analysis: Multiple Annotations of Chorales by Bach and Prætorius*, Proceedings of ISMIR 2018.** DOI https://doi.org/10.5281/zenodo.1492344 ; primary repository record https://zenodo.org/records/1492345 ; PDF https://archives.ismir.net/ismir2018/paper/000283.pdf . **Abstract-level screening only in this iteration**, not a claim to have read the full article. The repository abstract states:

> “rather than computing harmonic analyses based on one specific set of rules, we compute all possible analyses which satisfy only basic, uncontroversial constraints.”

“Multiple annotations” here means **algorithmically generated alternatives**, not independently recorded human modulation/tonicization judgments. **A human binary-decision result: not established by the inspected abstract.** The lead was not pursued as a substitute for the missing paired analyst data.

## 5. What this warrants for score-based harmony software

**The following are design inferences from the evidence, not findings experimentally established by a single source.**

1. **Represent two levels separately:** a prevailing/local-key trajectory and a temporary tonicization target. The textbook experiment shows why forcing both into one “key” stream can misinterpret model output.
2. **Treat establishment as a bundle of cues:** sustained destination-scale evidence, destination-key harmonic organization, cadential preparation and closure, continuation, and the larger tonal plan. Do not reduce the bundle to one accidental, one V–I, or a duration alone.
3. **Keep cadence detection framework-explicit.** A root-position requirement or a prohibition on cadences within presentations is an adopted theoretical policy, not a neutral acoustic fact. The policy can be configurable without pretending all configurations are equally validated.
4. **Separate onset from confirmation.** A retrospective analysis may backdate the new key to a pivot or dominant once later closure establishes it. Store a possible onset and confirming event separately; an online estimate can remain provisional.
5. **Allow ambiguity without confusing it with missing data.** In particular, preserve the alternative of home-key tonicized HC versus destination-key AC when evidence does not settle it. A confidence score requires calibration; it should not be asserted from the present literature alone.
6. **Evaluate difficult cases separately from background key agreement.** Report binary event-classification performance on actual candidate excursions, prevailing-key fit, tonicization-target fit, and boundary error as distinct outcomes. The reviewed model scores cannot substitute for those measurements.

**The main empirical gap is precise:** independently elicited analyses of the same score passages, with alternative readings retained, followed by held-out tests of duration, cadence, predominant, continuation, and formal-location features. The existing two-analyst check establishes that the issue matters, but does not estimate the decision boundary needed to hard-code a universal rule. The second-pass file audits show why simply adding a duration column to an existing key corpus will not close this gap: the outcome, candidate-event set, formal context, and independence of the labels all need to be established first.

## 6. Search scope, verification, and stopping limits

### Target and inclusion rules

The target was the distinction between a new key becoming established and a temporary tonicization of a chord within the prevailing key. Priority went to (a) comparisons of analysts’ actual classifications, (b) explicit annotation instructions used in corpora, and (c) interpretable rules tested against annotated scores. Theoretical/pedagogical proposals and listening experiments were kept in separate evidence classes.

A result about global key detection, listener sensitivity to key change, cadence strength, tonal memory, or general harmony pedagogy was **not promoted into an answer to the binary distinction** merely because it used the word modulation.

### Discovery routes and languages

The search combined Academia scholarly/full-text search, general scholarly and web search, institutional repositories, open journal sites, theses, author-hosted PDFs, project documentation, and citation following from the most exact studies. English, German, French, Japanese, Chinese in simplified and traditional scripts, and Spanish were searched. Representative query families included:

- **English:** `modulation tonicization analyst agreement`; `tonicization analysts cadence disagreement`; `modulation tonicization duration annotated corpus`; exact-title and citation follow-ups.
- **German:** `Tonikalisierung Modulation Kriterien Analyse empirisch`; searches around temporary key areas, cadence, and Schenkerian terminology.
- **French:** `tonicisation modulation critères analyse cadence`; `modulation tonalité locale annotation thèse`; Lille/HAL repository follow-ups.
- **Japanese:** `一時的転調 転調 分析 コーパス`; combinations of `主音化`, `転調`, `終止`, `判定`, and `和声分析`; FIT and JAIST primary documentation.
- **Simplified Chinese:** `离调 转调 标注 语料`; searches combining `判断`, `终止式`, `和声分析`, and `论文`.
- **Traditional Chinese:** `離調 轉調 分析 論文 終止`; Taiwanese thesis/repository follow-ups.
- **Spanish:** `tonicización modulación analistas estudio`; `tonicización modulación tesis criterios cadencia`; also `tonicalización` and terminology-survey follow-ups.

Terminological matches were screened contextually: Japanese “temporary modulation,” Chinese 离调, French emprunt, and Schenkerian Tonikalisierung do not automatically denote identical label categories.

### Outcome of the language expansion

German theory, French doctoral work, Japanese corpus documentation, and Chinese annotation guidance added substantive qualifications. The Spanish-speaking-instructor thesis was recovered in full on the second pass and adds a verified, narrow terminology comparison. **No additional primary-verified unconstrained multi-analyst binary-decision study or validated numerical duration cutoff was found in the Japanese, Chinese, or Spanish searches.** English publication language is not evidence that a result is culturally universal.

### Verification and access limits

- Quotations in the answering sections were checked in the primary PDF or official webpage. Printed page numbers are distinguished from PDF page positions where a repository cover shifts pagination. Translations are this review’s translations, not quotations from published translations.
- Exact ablation values from Feisthauer et al. and the Sandoval-Cisternas Table 15 responses were checked in the respective table page images/layouts. Search snippets were used for discovery, not as support for detailed statistics.
- Brown’s and DCML’s webpages required removal of embedded scripts to inspect the full prose and footnotes; this did not alter the wording quoted.
- Sandoval-Cisternas full-thesis access was resolved via Academia despite the institutional HTTP 403. Mizener–Dowling journal access remains blocked, but an associated, date-identified 2021 RMarkdown manuscript was recovered from OSF’s Code folder. The report distinguishes that manuscript from the final 2022 publication and does not attribute unverified journal wording or numerical results to it.
- Second-pass inspections used repository/API listings before downloading the workbook, small tabular files, and selected score encodings. Reported file counts and schema observations are original checks, not published experimental findings. The checks did not fit rules, reanalyze listener performance, or invent independent annotations.
- The initial McGill-hosted Caplin PDF link failed; an author-hosted copy was located and relevant pages verified. The German article’s actual publication date was checked in the publisher record rather than inferred from the proceedings’ conference year.
- This is a targeted evidence review, not a preregistered systematic review with a complete exportable database-search log. No exact search count or fabricated screening-flow diagram is supplied. Not all cited works within the retrieved sources were pursued.

### Second-iteration scope and stopping judgment

The first pass’s broad multilingual search was followed by three targeted chains: **(1)** de Clercq’s footnoted data release, 2013 precursor, and later citing literature; **(2)** the textbook repository’s fixed-commit inventory and six cross-book examples, plus Brown’s original data report and current public workbook; **(3)** alternate full-text access for Sandoval-Cisternas and deeper inspection of Mizener–Dowling’s OSF Code folder. An OpenAlex citing-works lookup for de Clercq’s work, `W2212441679`, returned eight accessible bibliographic records for title/abstract triage; only relevant follow-ups actually inspected are treated as sources here. This is a discovery-route count, not a systematic-review screening total.

**What changed:** a full-thesis access gap was closed; a version-qualified manuscript and its expert-confirmation procedure were recovered; actual public files were checked for the fields needed by the proposed tests; and important onset, cadence, and local-key ontology issues were established more concretely. **What did not appear:** paired de Clercq/Temperley event judgments, a broad independent binary-labeled challenge set, or a held-out duration-versus-cadence comparison.

The second iteration stops here because the remaining obstacle is no longer merely finding an obvious public link: it is missing or unreported independent judgments and candidate-event definitions. More generic definitions or more runs against inherited consensus labels would not answer that question. No authors were contacted and no new human annotations were collected. Some journal text and historical teaching materials remain unverified. **This is documented targeted follow-up, not exhaustive coverage or proof that no suitable study exists.**

## Bottom line

**Cadential confirmation plus sustained and structurally autonomous destination-key organization is a defensible analytical policy; a universal numerical cutoff is not supported by the verified evidence.** Analysts’ actual disagreements over the distinction are documented, but their cue weights have not been adequately measured. Existing corpus studies offer useful test beds and strong warnings about interpreting local-key outputs—not a settled algorithm-independent boundary between modulation and tonicization.
