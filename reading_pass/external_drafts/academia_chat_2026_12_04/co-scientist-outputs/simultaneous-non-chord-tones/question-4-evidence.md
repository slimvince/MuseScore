# Question 4: simultaneous non-chord tones that resemble another chord

**Evidence review — 4 December 2026; updated with targeted second-pass findings**  
Scope: symbolic scores, especially simultaneous or overlapping ornamental motion in several voices. This review separates analytical prescriptions, worked demonstrations, note-classification results, and actual chord/segmentation evaluation. This is a targeted review, not an exhaustive systematic review. **The second iteration is complete and reported in §13**, including repository/data audits, earlier and later primary studies, and resolution of the Japanese and French leads.

## 1. Answer in brief

**Yes: there is research addressing this exact problem, not merely isolated non-chord-tone detection.** Condit-Schultz, Ju, and Fujinaga (2018) explicitly discuss simultaneous and staggered decorative motion in multiple voices, including consonant “passing chords” and passages in which the underlying harmony never sounds in full. Their solution retains multiple harmonically and contrapuntally consistent interpretations rather than assuming every vertical slice is a new chord.

The strongest directly relevant quantitative complement is **joint chord segmentation and labeling**: Masada and Bunescu (2019) evaluate candidate chord spans using segment-level evidence and chord-dependent figuration rules. More recent graph models represent both within-voice succession and between-voice overlap, but their published scores concern **individual note labels**, not success in rejecting deceptive chord changes.

The practical answer is to compare competing explanations of a passage:

- **One continuing harmony**, with several coordinated ornaments and their anchors/resolutions.
- **A genuine harmonic change**, with its own span, bass/inversion, voice-leading consequences, and contextual role.
- Where appropriate, **a surface chord change within a longer prolongation**: these are different analytical levels, not necessarily contradictory answers.

**No verified study located across the two passes reports accuracy specifically on cases where at least two simultaneous NCTs combine into another legal chord, contrasted with genuine changes of similar appearance.** Overall NCT F1, overall chord accuracy, and suspension-label accuracy must not be substituted for that missing result.

**What the second pass adds:** an October 2026 expert-annotated NCT-type dataset, an explicit 2002 diagnosis of false chords formed by passing tones, and an original audit locating the competing readings in released chorale data. It also corrects an important first-pass overstatement: the inspected semi-CRF implementation does **not** explicitly track notated voices when finding figuration (§13.3).

## 2. What exactly needs distinguishing?

### Three related but different tasks

1. **Note function:** which notes are ornamental relative to a hypothesized harmony?
2. **Harmonic segmentation:** does the underlying harmony change here?
3. **Surface enrichment:** should a continuing chord receive a suspension, added-note, or alteration label?

A system can perform one without solving the others. A binary NCT classifier need not propose chord boundaries. A postprocessor can add `sus4` to a supplied chord without independently establishing its root. A surface chord label can correctly describe a neighboring triad while a reduction treats the entire figure as one prolonged harmony.

Consequently, “a genuine chord change” needs an explicit annotation policy: a change of sounding pitch collection, a change of chord root/quality at a specified analytical level, or a change of harmonic function. These are not interchangeable.

### Constructed example A: two consonant neighbors create a complete alternative triad

**This is an analytical illustration constructed for this review, not a published experiment.** In C major, consider these simultaneous pitches, listed from low to high:

| Event | Pitches | Literal sonority |
|---|---|---|
| Before | C3–G3–E4–C5 | C major |
| Middle | C3–A3–F4–C5 | F major over C: IV6/4 |
| After | C3–G3–E4–C5 | C major |

Let the two Cs be held, while G–A–G and E–F–E occur in separate voices. If the middle event is short and metrically subordinate, two upper neighbors within a tonic prolongation are a strong explanation. Nevertheless, the middle event is a **complete consonant F-major triad**, not an arbitrary dissonant cluster.

Template matching cannot settle this: IV6/4 fits the middle pitch collection perfectly. Nor is the neighbor interpretation logically forced by stepwise motion. A surface I–IV6/4–I analysis may coexist with the longer tonic prolongation; duration, placement, style, and the intended analytical level matter.

### Constructed example B: accent does not prove a new underlying harmony

Over a continuing G bass, let upper C and E resolve to B and D: **4–3 and 6–5**. Before the resolution, G–C–E looks like C/G; afterward, G–B–D is G major. In an appropriate cadential context, the first event can be understood as a cadential 6/4 elaborating dominant harmony rather than an independent tonic-function chord.

The first event may be **accented and substantial**. A blanket rule that only weak, short notes are ornamental would fail. Whether the two notes are prepared suspensions or unprepared accented displacements depends on the preceding voices; preparation is not supplied by this abbreviated example. McLeod and Rohrmeier explicitly discuss the cadential 6/4 as a two-note voice-leading transformation (§6 below).

## 3. Evidence map

| Evidence | What it establishes | What it does not establish |
|---|---|---|
| Condit-Schultz et al. 2018 | Exact multi-voice problem; explicit melodic constraints; alternative harmonic segmentations. | Held-out accuracy selecting the uniquely correct analysis. |
| Masada & Bunescu 2019 | Joint segmentation/labeling with chord-dependent figuration features; measured chord and segment improvements. | Accuracy specifically on simultaneous-NCT alternative-chord cases; an isolated causal effect of those features. |
| Ju et al. 2017 | A four-voice classifier can output several simultaneous NCT flags; local context improves reported NCT F1. | Correct chord-change decisions after those flags are combined. |
| Uehara & Tojo 2025 | Note graphs explicitly connect horizontal succession and vertical overlap; measured NCT identification across textures. | Joint harmonic inference or a deceptive-sonority subgroup result. |
| McLeod & Rohrmeier, online 2024 | Enriching supplied chord labels with alterations/suspensions; exact pitch-set evaluation. | Conventional underlying-triad NCT accuracy or unrestricted chord/root inference. |
| Hu & Arthur 2021 | Transparent duration, metric, and melodic predictors for a single extracted melody. | Recognition of coordinated ornaments in several voices. |
| Finkensiep et al. 2025 | Learned chord-specific figuration distributions; harmony and figuration are not independent. | Timing-sensitive differentiation of simultaneous ornaments from sequential notes or new chord boundaries. |
| Pardo & Birmingham 2002; second pass | Explicit false-chord error analysis and measured loss when segmentation must be inferred. | A separately scored simultaneous-NCT subgroup or a validated voice-leading repair. |
| Takahashi et al. 2026; second pass | Expert NCT-type annotations, retained alternatives, and conditional type-classification baselines. | Independent inter-annotator agreement, unknown-harmony detection, or the exact chord-change contrast. |

**Human evidence:** the second pass recovers a three-expert annotation process and explicit guidelines on granularity (§§13.2 and 13.6). Consensus after collaborative review is not an independent agreement percentage. No controlled inter-analyst agreement rate for the exact simultaneous-NCT versus genuine-change contrast was verified.

## 4. The closest direct match: alternative, contrapuntally consistent analyses

**Nathaniel Condit-Schultz, Yaolong Ju, and Ichiro Fujinaga (2018).** *A Flexible Approach to Automated Harmonic Analysis: Multiple Annotations of Chorales by Bach and Prætorius.* Proceedings of the 19th ISMIR Conference, 66–73.  
[Repository record](https://zenodo.org/records/1492345) · [Primary PDF](https://zenodo.org/records/1492345/files/283_Paper.pdf) · [Saved reading copy](sources/condit-schultz-et-al-2018-flexible-harmonic-analysis.pdf)

### Why this is an exact conceptual match

**Verified quotation — p. 67, §1.1:**

> “decorative tones may appear in multiple voices at different times, at the same time, or even staggered such that one voice’s decorative dissonance cooccurs with another’s consonant resolution.”

The authors immediately identify the consequence:

> “the consonant harmonies which undergird musical syntax may never be explicitly sounded as sonorities.”

Their ambiguity discussion (§1.3, p. 67) expressly asks whether there can be **consonant non-chord tones**, especially when several voices move decoratively at once and create “passing chords.” This is more specific to the question than a generic inventory of suspensions and passing tones.

### How their recognizer handles it

The method groups successive slices into candidate windows, enumerates possible harmonic segmentations and permissible NCT interpretations, and tests whether the remaining notes support an allowed harmony. Passing tones, neighbors, suspensions/retardations, appoggiaturas, escape tones, pedals, and double-passing patterns receive explicit melodic constraints (§§2–3, pp. 68–70).

Crucially, the explanations are **coupled**. An ornamental note generally requires a chord-tone anchor or resolution. Two notes cannot both be discarded independently if one is the other's necessary harmonic anchor. Figure 1 and its caption (p. 69) demonstrate such mutually exclusive interpretations. The system can admit multiple legal analyses rather than forcing a unique answer from the instantaneous pitch set.

This also handles the conceptual difficulty of **staggered resolution**: waiting for a single completely “clean” chord is not sufficient when one ornament begins before another has resolved.

### Limits

- This is an explicit, inspectable analytical framework and generated annotation resource, **not a held-out accuracy benchmark** for choosing among the alternatives.
- Its rules and vocabulary are chorale-oriented. The authors describe the approach as “rather ‘over fit’ to chorale music” (§2, p. 68).
- Particular requirements on accent, duration, anchors, and admissible harmonies are implementation assumptions, not universally valid definitions.
- Within a segment, instances of the same pitch class receive the same CT/NCT status (p. 70, footnote). That can collapse different voice-specific roles of the same pitch class.
- “Double passing” here concerns a consecutive melodic pattern; it must not be confused with two simultaneous NCTs in different voices.

**Assessment:** the best starting point for the precise problem and its analytical ambiguity; not evidence that a single interpretation can always be recovered reliably.

## 5. Joint chord spans and labels: the strongest segmentation evidence

**Kristen Masada and Razvan Bunescu (2019).** *Chord Recognition in Symbolic Music: A Segmental CRF Model, Segment-Level Features, and Comparative Evaluations on Classical and Popular Music.* *Transactions of the International Society for Music Information Retrieval* 2(1), 1–13.  
[DOI / article](https://doi.org/10.5334/tismir.18) · [Supplement](https://doi.org/10.5334/tismir.18.s1) · [Saved final paper](sources/masada-bunescu-2019-segmental-crf.pdf)

### Why joint inference matters

A semi-Markov conditional random field jointly chooses **segment boundaries and chord labels**. Candidate spans are evaluated using segment purity, chord coverage, bass, transitions, metrical information, and figuration-aware features. Notes are evaluated as possible ornaments **relative to a candidate chord**, rather than removed in a harmony-independent preprocessing step.

The authors state the circularity succinctly:

> “detecting figuration requires segment information.”

—§6.4.1, p. 10 (the associated Figure 6 is on p. 11).

Their figuration heuristics cover passing and neighboring notes, anticipations, and suspensions; these are not a complete taxonomy of all ornamental possibilities. Appendix B describes anchor-note timing, steps, durations, accent, and boundary relations; it does not explicitly require notated-voice identity. Its suspension definition allows tied or restruck notes. The appendix is included in the 2018 arXiv version and supplied separately with the final article. **Correction following the second-pass code audit:** these heuristics must not be described as a verified same-voice implementation; see §13.3 for the repository's actual representation and checks.

### Verified quantitative results

**Final paper Tables 2–3 and 6, pp. 7–8; values checked against page images and column-aligned tables.** “Full chord” means the study's normalized output vocabulary, not an unrestricted vocabulary of altered chords.

| Corpus | Method | Event accuracy | Exact labeled-segment F1 |
|---|---|---:|---:|
| BaCh | Semi-CRF | 83.2% | 77.5% |
| BaCh | HMPerceptron | 77.2% | 69.9% |
| TAVERN | Semi-CRF | 78.0% | 64.0% |
| TAVERN | HMPerceptron | 57.0% | 22.5% |

Segment F1 requires **both boundaries and the chord label** to match. Event accuracy counts basic events, rather than weighting each event by its duration. For TAVERN, the test set comprises ten variation sets, with seventeen other sets used for training; only the first annotation is used.

These results support contextual, segment-level harmonic modeling. They **do not isolate simultaneous NCTs**: the systems differ in multiple features and modeling choices. The large TAVERN improvement is not a measured “simultaneous ornaments solved” rate.

### A useful cue ablation, with a narrow interpretation

**Table 5, p. 8:** on a random BaCh fold set, retaining metrical-accent features yields **83.6% event accuracy / 77.6% segment F1**; removing them gives **77.7% / 71.2%**. These are a separate ablation run, not interchangeable with the headline BaCh averages above.

This is evidence that meter helps the overall task, **not** that strong beats always mark chord changes. The authors explicitly distinguish weak-position passing/neighbor figures from strong-position suspensions (p. 7).

### Worked cases and remaining errors

The Mozart examples in Figures 4–5 (p. 8) show contextual spans avoiding erroneous first-event roots when a chord's root is initially absent. Figure 6, involving *Let It Be* (p. 11), contrasts a G-major analysis with an erroneous added-sixth analysis involving E; the authors attribute the difference “most likely” to figuration features. The suspension and neighbor in that example occur at different times: **it is not a demonstrated simultaneous-NCT test case**, nor a controlled feature ablation.

Errors remain when a dissonant note spans an entire segment, when roots are absent, and when larger patterns are needed. The output also normalizes seventh types, omits inversion distinctions, and does not predict key/function. That constrains what its good segmentation results establish about altered-chord readings.

**Assessment:** strong evidence for the joint formulation and measured segmentation gains; no exact-subproblem success percentage.

## 6. Suspensions and altered labels: close relevance, a different target

**Andrew McLeod and Martin Rohrmeier (online 2024).** *Detecting chord tone alterations and suspensions.* *Journal of New Music Research* 52(5), 425–435.  
[DOI / version of record](https://doi.org/10.1080/09298215.2024.2412595) · [Author manuscript](https://apmcleod.github.io/pdf/chord-sus-jnmr.pdf) · [Saved manuscript](sources/mcleod-rohrmeier-2024-alterations-suspensions.pdf)

**Dating note:** published online **11 October 2024**, but assigned to volume 52's **2023** issue. The author's publication page uses 2024. Page references below are to the 14-page author manuscript, not inferred journal pagination.

### What it does

Given a score already labeled with chord roots, qualities, inversions, and spans, a contextual neural model identifies notes that should contribute to an enriched label. Pitch-class vectors and heuristic merging then express alterations, added notes, and suspensions. The input can be expert harmony or a previous model's predictions.

The introduction explicitly uses the **cadential 6/4**, in which two notes displace the dominant's third and fifth, as a motivating example (manuscript p. 1). This is directly relevant to coordinated multiple-note displacement.

### The crucial definition difference

Here, a “chord tone” means a pitch **that should appear in the final enriched label**, including a suspension pitch. It does **not** mean simply membership in the unembellished underlying triad. The paper defines it as:

> “a PC that should be included in the chord label”

—Introduction, manuscript p. 2.

Thus a note traditionally described as a suspension/NCT relative to the underlying harmony can be a **positive CT target in this study**. Its results cannot be directly compared with conventional triad-membership NCT F1.

### Read the subgroup results, not just the overall score

Evaluation tests exact pitch-class-set agreement on windows formed from the reference and predicted boundaries. **Table 1, manuscript p. 8, full vocabulary and expert chord input:**

| Method | Default pitch-set accuracy | Non-default accuracy | Overall accuracy |
|---|---:|---:|---:|
| Baseline | 80.2% | 42.0% | 76.1% |
| Proposed | 96.1% | 36.7% | 89.2% |

The overall improvement is substantial, but **non-default accuracy is lower than the baseline** in this condition. The 89.2% figure is therefore emphatically **not 89.2% suspension/alteration detection accuracy**.

With noisy chord-model input, **Table 3, manuscript p. 10**, full-vocabulary overall accuracy improves from **61.1% to 73.2%**, and non-default accuracy from **30.7% to 35.8%**. A version caveat matters: Table 3's caption incorrectly repeats “ground truth input”; §3.4 and the surrounding discussion identify this as the noisy-input experiment.

### What its examples reveal

A Schubert excerpt includes correctly recognized 6/4, 4, and 6 suspension forms. But another note is wrongly treated as replacing a missing chord member rather than as an added note. The authors write:

> “In future work, explicitly searching for a resolution for such ‘suspensions’ might lead to improved performance.”

—§3.3, manuscript p. 8.

In a Grieg example, the model correctly detects a seventh but incorrectly merges two chords (pp. 10–12). These examples are important: recovering the right added pitch does not guarantee the right boundary, and a plausible suspension label without resolution checking can be wrong.

**Assessment:** the most relevant study for distinguishing enriched realizations of a given underlying label. It is not an unrestricted joint root/function/segmentation solution, and its target differs from ordinary NCT classification.

## 7. Four-voice NCT prediction: useful, but not chord-change evaluation

**Yaolong Ju, Nathaniel Condit-Schultz, Claire Arthur, and Ichiro Fujinaga (2017).** *Non-chord Tone Identification Using Deep Neural Networks.* Proceedings of the 4th International Workshop on Digital Libraries for Musicology, 13–16.  
[DOI](https://doi.org/10.1145/3144749.3144753) · [Academia source](https://www.academia.edu/76853224/) · [Author PDF](https://simssa.ca/assets/files/Ju2017.pdf) · [Saved reading copy](sources/ju-et-al-2017-non-chord-tone-dnn.pdf)

The model uses four-part Bach chorale slices and predicts a separate binary NCT flag for each voice. Therefore it can **represent multiple NCTs in the same slice**. Inputs include pitch class, beat position, and neighboring slices; there is no supplied chord label at inference.

**Table 2, PDF p. 3, visually verified:**

- Pitch-class input alone: **57.00% NCT F1**.
- Pitch class, beat, and one preceding/following slice: **72.19% F1**, with **86.02% precision** and **63.14% recall**.
- Larger windows do not improve the result monotonically.

The corpus contains 140 usable chorales after alignment repairs. NCT labels are derived from membership in the supplied harmonic annotation, not independently elicited expert note-function judgments. NCTs are rare enough that an all-chord-tone classifier has approximately 92% accuracy; raw accuracy is consequently a poor headline metric.

**Limits:** the paper gives no deceptive-sonority subgroup, no exact multi-voice-set accuracy, and no downstream chord-boundary evaluation. Its short description does not clearly establish a piece-held-out splitting unit; that should be audited before interpreting it as generalization to unseen chorales. Analytical ambiguity in the labels is explicitly acknowledged. A predicted set of simultaneous NCTs is a useful hypothesis, not proof that no harmonic change occurred.

## 8. Note graphs: explicit horizontal and vertical relationships

**Yui Uehara and Satoshi Tojo (2025).** *Note-level Nonchord-tone Identification with Graph Neural Networks.* Proceedings of APSIPA ASC 2025, 216–221.  
[Primary PDF](https://www.apsipa.org/proceedings/2025/papers/APSIPA2025_P319.pdf) · [Code](https://github.com/yui-u/gnn-ncti) · [Saved reading copy](sources/uehara-tojo-2025-graph-nct-identification.pdf)

### Why it matters here

Notes/rests form graph nodes. Edges encode **successive notes in the same notated voice** and **overlapping notes in different voices**, with timing and other note features. This is an appropriate representation for distinguishing a coordinated ornamental configuration from an isolated vertical template. The system uses MusicXML voice information rather than solving voice separation itself.

### What was actually evaluated

The study uses 306 chorales, 44 *Little Organ Book* pieces, and 24 *Well-Tempered Clavier* **preludes**, with five-fold evaluation and three random seeds. Its two labeling conventions differ: a full-harmony version versus a triad-plus-dominant version that treats non-dominant sevenths as NCTs.

**Table IV, printed p. 220 / PDF p. 5, checked visually:** GATv2's reported NCT F1 is:

- Chorales, full labels: **87.04%**.
- Chorales, triad-plus-dominant labels: **88.70%**.
- Organ, triad-plus-dominant labels: **81.21%**.
- WTC, full labels: **66.13%**; triad-plus-dominant labels: **70.08%**.

These are different datasets and label definitions, not a single cross-style accuracy. The authors expressly reject a direct comparison with Ju et al.'s 2017 score because the data amount and prediction unit differ. Their ablation supports useful contributions from edge, pitch-class, and beat information, without establishing cue reliability on the exact simultaneous-NCT subset.

### Reference-label and temporal limitations

Labels are derived automatically from harmonic annotations at **note onset**. A consequence of that convention is that one sustained note cannot acquire a second target label when the harmony changes beneath it. A prepared suspension can be a chord tone at its onset but become non-chordal later. This is a consequence of the representation, **not a quantified error rate reported by the authors**.

The authors also warn that unannotated temporary harmonic fluctuations may undermine automatically generated NCT targets. Their conclusion calls for:

> “validate the quality of automatically generated labels against NCTs analyzed by human experts.”

—§VI, printed p. 221.

Joint NCT and harmonic recognition remains future work. Their phrase “simultaneous recognition” refers to **joint tasks**, not a reported test of several simultaneous NCTs.

**Assessment:** promising representation and substantial note-level evidence, including non-chorale textures. Still not a demonstrated solution to deciding whether the deceptive sonority is a new harmony.

## 9. Two useful partial contributions—and why neither solves the question

### 9.1 Transparent melodic cues, but only one line

**Tianxue Hu and Claire Arthur (2021).** *A Statistical Model for Melody Reduction.* Proceedings of the Future Directions of Music Cognition International Conference, 6–7 March 2021.  
[Academia source](https://www.academia.edu/66729653/) · [OSF project record](https://doi.org/10.17605/OSF.IO/326CH) · [Saved five-page version](sources/hu-arthur-2021-statistical-melody-reduction.pdf)

A logistic model uses duration, beat, arriving/departing intervals, and interactions to distinguish CTs/NCTs in an extracted upper melody. The abstract explicitly states:

> “our focus is on melodic reduction rather than predicting harmony.”

**Table 4, PDF p. 4, visually verified:** TAVERN accuracy is **76.4%**, against a **71.2%** baseline; Haydn accuracy is **70.6%**, against **66.0%**. Reported AUCs are .7766 and .6852 respectively. The TAVERN retesting includes random note sampling; these results should not be presented as a clean piece-held-out multi-voice harmonic test.

This is useful evidence for simple cue combinations. It cannot establish whether independent ornaments in several voices jointly create a misleading alternative chord.

### 9.2 Chord-specific figuration priors, but no temporal ordering

**Christoph Finkensiep, Petter Ericson, Sebasian Klassmann, and Martin Rohrmeier (2025).** *Chord Types and Figuration: A Bayesian Learning Model of Extended Chord Profiles.* *Music & Science* 8, 1–19.  
[DOI](https://doi.org/10.1177/20592043241291661) · [Repository PDF](https://pure.uva.nl/ws/files/303691386/finkensiep-et-al-2025-chord-types-and-figuration-a-bayesian-learning-model-of-extended-chord-profiles.pdf) · [Saved reading copy](sources/finkensiep-et-al-2025-chord-types-figuration.pdf)

The model learns separate, potentially overlapping chord-tone and figuration profiles from harmonically annotated classical and popular-music corpora, with heuristically determined note-type information. The result supports **chord- and style-dependent figuration expectations**, rather than one universal penalty for every pitch outside a chord template.

But chord labels/boundaries are given, and:

> “The temporal order and duration of notes are not considered”

—model assumptions, journal pp. 4–5 / repository PDF pp. 5–6.

A bag of notes cannot distinguish two passages that contain the same notes but arrange them differently in time, including simultaneous versus successive ornaments. The discussion explicitly calls for timing, octave, and preceding/following-note information (journal p. 14 / PDF p. 15).

**Assessment:** a useful prior for a future joint recognizer, not a published detector of the disputed chord boundaries. The repository provides processed materials, but licensing restrictions apply to full EWLD source data; “all underlying scores freely downloadable” would overstate access.

## 10. How to distinguish the readings in a symbolic score

**The following is a synthesis of the sources and an analytical recommendation, not a newly validated algorithm.**

### 10.1 Preserve enough score information

Retain note identity, spelling, register, voice, onset/offset, ties, meter, and phrase/cadential context. Construct slices from onsets **and offsets**, while retaining links back to sustained notes. Do not reduce immediately to an unordered pitch-class set: that destroys preparation/resolution paths and makes repeated pitches in different voices indistinguishable.

### 10.2 Generate competing span-level explanations

For the suspicious interval, consider both a longer chord span with ornaments and one or more shorter spans with a changed chord. Where the vocabulary permits, also consider an enriched version of the continuing chord. The candidate harmony determines possible NCT functions; proposed NCTs in turn affect the best chord span. Resolve that circularity jointly or iteratively, not by irrevocable note deletion.

### 10.3 Check voice-specific explanations—and their compatibility

For each proposed ornament, identify its approach, preparation where applicable, resolution/return, metric relation, and harmonic anchor. Then check the collection of explanations:

- Do all proposed ornaments fit one coherent span and harmonic hypothesis?
- Is an anchor itself being discarded as another ornament, creating circular justification?
- Does a genuine change of harmony explain the same stepwise motion just as well?
- Are resolutions staggered, so that the underlying chord need not appear as one complete verticality?
- Does the same pitch class play different roles in different voices or at different times?

Do not demand preparation for every appoggiatura, or a tie for every repeated suspension. Conversely, downward stepwise motion alone does not establish a suspension.

### 10.4 Weigh contextual cues without making any one decisive

| Cue | Supports an ornamental reading when… | Why it cannot decide alone |
|---|---|---|
| Voice leading | Several notes form credible neighbor, passing, or suspension patterns relative to a continuing harmony. | Real chord changes also proceed by step and share common tones. |
| Bass | Bass/pedal and its contextual role support a continuing harmony. | Harmonies change over pedals; bass itself may be ornamental. |
| Meter and duration | A short subordinate event fits local figuration and harmonic rhythm. | Accented suspensions/appoggiaturas and weak-beat genuine changes both occur. |
| Preparation/resolution | Displaced notes relate convincingly to earlier/later harmonic anchors. | Ambiguous resolutions and missed local changes can support several readings. |
| Segment coverage | Notes distributed across a span support the longer chord despite incomplete individual slices. | Overlong spans can merge genuine changes; brief chords can be complete. |
| Cadential/phrase context | The event participates in an established cadential or prolongational schema. | A schema is a contextual hypothesis, not permission to ignore contrary score evidence. |
| Parallel passages/style | Comparable passages clarify which details are variable ornamentation. | Repetitions can reharmonize; conventions differ between chorales, keyboard music, and jazz/pop. |

**Consonance is deliberately not a decision rule.** Several NCTs can form an ordinary consonant triad. Conversely, sevenths and extensions can be structural members of a genuine chord. A recognizer must distinguish function relative to a hypothesis from interval roughness or template fit.

### 10.5 Preserve ambiguity or multiple levels when warranted

A useful output can state: “surface IV6/4; two upper neighbors within a tonic prolongation,” rather than force a single exclusive label. If alternatives remain at the same analytical level, report their assumptions or confidence. Penalizing every extra boundary without counterexamples would merely replace over-segmentation with under-segmentation.

## 11. What an adequate evaluation would need

**Proposed evaluation requirements, not results already established by the reviewed papers:**

1. An explicitly identified test subset with **two or more overlapping NCTs in different voices**, whose combined sonority fits another chord in the output vocabulary.
2. Matched passages where a similar sonority **does** constitute a new harmony; otherwise always retaining the old chord could appear successful.
3. Coverage of synchronous and staggered ornaments, accented and unaccented events, absent roots, pedals, consonant neighboring/passing chords, and ornaments over actual harmonic changes.
4. Separate annotation of note function over time, surface/enriched labels, and the chosen level of underlying harmonic segmentation. Sustained-note roles may need to change mid-note.
5. Multiple expert annotations with the analytical policy stated and disagreements retained or adjudicated. Automatically deriving all NCT labels from one chord analysis does not independently validate that analysis.
6. Piece-held-out splits, keeping transpositions and alternative analyses of the same music together; style transfer reported separately.
7. Both **false chord-change rate** on the ornamental cases and **missed-change rate** on genuine changes, plus exact labeled-span/boundary metrics. Report NCT precision/recall and complete simultaneous-note-set correctness separately.
8. Ablations of voice links, vertical overlap, meter, resolution context, and joint versus staged inference **on that subset**, with uncertainty and case counts.

None of the reviewed headline scores satisfies this complete test. Note-wise F1 can remain high while a small number of simultaneous mistakes creates exactly the false chord change of concern.

## 12. Search scope, access, and unresolved leads

### What the first pass covered

Initial discovery combined Academia searches, primary proceedings/journal/author repositories, and English, German, French, and Japanese web queries around simultaneous/multiple NCTs, passing/neighboring chords, suspensions, figuration, and joint harmonic segmentation. Seven primary sources were read for §§4–9. Numerical table values were checked against page images rather than flattened PDF prose.

The initial core was **2017–2025**. The targeted second pass extends verified primary coverage backward to 2002 and forward to October 2026; its findings and audit boundaries are reported in §13.

### Access and metadata qualifications

- The ISMIR archive's direct download for the 2018 flexible-analysis paper returned HTTP 406; its **Zenodo copy was accessible and read**. This is an alternate-route success, not an unread paywalled source.
- OpenAlex was rate-limited during part of discovery. Other search/repository routes were available; that limitation should not be described as a complete database search.
- Masada and Bunescu's **2018 arXiv preprint and 2019 final paper are versions of one study**, not independent replications. The saved main paper is the final version; Appendix B was also checked in the preprint.
- Academia's discovery metadata for the Ju and Hu papers listed only Claire Arthur. The primary PDFs identify the full author lists given above. Their downloaded Academia PDFs are preserved as the reading copies linked in §§7 and 9.1.
- The McLeod paper's online/issue years and its Table 3 caption discrepancy are identified in §6. Its saved file is an author manuscript.

### Follow-up status after the second iteration

All four principal unread leads from the first pass were recovered and checked:

- **Pardo and Birmingham 2002:** now primary-read, including its explicit diagnosis of false chords from passing tones (§13.1).
- **Rameau 2008:** recovered through Academia after the proceedings HTML route returned HTTP 403; its reported comparison does not establish the requested segmentation result (§13.5).
- **Japanese JSAI 2015 paper:** author names and English/Japanese titles verified; the reported experiment evaluates rule-based candidate generation, with HMM implementation/integration left to future work (§13.5).
- **French HAL lead:** identified as a **2021 conference paper, not a thesis**. Its NCT illustration concerns one added F♯ and attention weights, not simultaneous-NCT chord segmentation (§13.5).

The second pass also checked human-annotation policy, recent boundary-aware recognition, and the closest released code/data. The surviving gap is the **case-specific comparative evaluation**, not merely a failure to locate these earlier leads.

## 13. Targeted second pass: what changed

### 13.1 An earlier primary study explicitly diagnoses the false-chord failure

**Bryan Pardo and William P. Birmingham (2002).** *Algorithms for Chordal Analysis.* *Computer Music Journal* 26(2), 27–49.  
[DOI](https://doi.org/10.1162/014892602760137167) · [Author-hosted PDF](https://interactiveaudiolab.github.io/assets/papers/pardo-birmingham-cmj02.pdf) · [Saved reading copy](sources/pardo-birmingham-2002-algorithms-chordal-analysis.pdf)

This is not just a generic antecedent. Discussing Schumann's *Aus meinen Thränen spriessen*, the authors identify errors in measures 10 and 14 as:

> “spurious vertical simultaneities that happen to spell chords.”

They explain that both search methods favor exact chord-template matches:

> “even if the chord is clearly (to a human) the result of passing tones.”

—p. 45 / PDF p. 19, discussion of Figure 19; the score itself is on p. 46 / PDF p. 20.

**This directly documents the failure mechanism in the question.** The passage was read and the score inspected, but no new count of simultaneous NCTs is inferred from the reproduction. The paper does not give a dedicated two-or-more-NCT confusion matrix.

**Verified Table 5, p. 43 / PDF p. 17:** over 45 Kostka–Payne excerpts, the mean grade is **88.65% with answer-key segmentation**, **76.50% with Relaxation search**, and **75.81% with HarmAn search**. These are the paper's grading scores over minimal segments, with credit divided among multiple guesses—not exact labeled-span F1 or duration-weighted chord accuracy. They are not directly comparable with Masada and Bunescu's percentages.

The result isolates a useful distinction: good labeling **given the right spans** does not establish good harmonic segmentation. Even the mathematically optimal search can choose the wrong musical spans if template-based segment scores reward ornamental simultaneities. This is evidence against treating optimization quality as analytical validity, not a tested voice-leading remedy.

### 13.2 A new expert-annotated resource was recovered: the Classical NCT Dataset

**Takuya Takahashi, Hitomi Kaneko, Shigeki Sagayama, and Toru Nakashika (2026).** *The Classical NCT Dataset: Collection of Non-chord Tone Annotated Score Data for Music Analysis.* *Journal of Information Processing* 34, 998–1006, October 2026; released on J-STAGE 15 October.  
[DOI / article](https://doi.org/10.2197/ipsjjip.34.998) · [Primary PDF](https://www.jstage.jst.go.jp/article/ipsjjip/34/0/34_998/_pdf/-char/ja) · [Saved reading copy](sources/takahashi-et-al-2026-classical-nct-dataset.pdf)

**What changes:** there is now a directly relevant expert NCT-type resource, rather than only CT/NCT labels generated mechanically from harmonic membership. The paper reports **57 pieces, 224,784 note events, and 24,966 NCTs** (§§2.2–3.1, pp. 999–1000). Seven NCT categories follow the Japanese Geidai tradition; these theoretical choices should be retained when comparing labels across corpora.

**Annotation process, §2.3, p. 1000:** one expert initially analyzes a piece, the other two validate/refine it, and disagreements are discussed. Where multiple interpretations remain valid:

> “all viable labels are recorded in the dataset”

A consensus primary label is used for evaluation. This is **collaborative expert validation**, not three independent annotations with a published agreement coefficient. It also does not independently settle whether the supplied harmonic segmentation is the right analytical level.

**The benchmark's conditioning is decisive.** In §4.1, p. 1002, the authors state that the task assumes:

> “which notes are non-chord tones is already known.”

It predicts **NCT type given harmony and known NCT locations**. It does not discover the NCT locations, the chord roots, or the disputed boundaries. Joint harmonic/NCT analysis is proposed in §5.2, not evaluated as an achieved result.

**Table 2, p. 1004 / PDF p. 7, checked visually:** weighted NCT-type F1 is **0.68** for the Bayesian classifier and **0.28** for the Transformer. The Bayesian suspension F1 is **0.14**, while passing-tone and appoggiatura F1 are **0.79** and **0.63**. These are conditional multiclass results, not binary NCT F1, suspension-event detection rates, or false-chord-change accuracy. The split is described as 8-measure units divided 80/10/10 (§4.3), not an established piece-held-out design.

The paper's “double non-chord tones” discussion concerns **transitions between NCTs** in its bigram analysis. It must not be relabeled as an evaluation of simultaneous NCTs in different voices.

**Original access/schema audit for this review:** the printed `non_chordtones.zip` URL returned 404 over both HTTP and HTTPS. The authors' [directory listing](https://coconuts-palm-lab.com/NCT/) exposed the working **hyphenated** archive, [non-chordtones.zip](https://coconuts-palm-lab.com/NCT/non-chordtones.zip). It was retrieved without authentication: **10,158,354 bytes, 57 JSON files**. Inspection confirmed score-location identifiers, timing, pitch, harmonic information, and `tone_types` arrays; an actual multiple-type entry `[2, 3]` was found, corroborating that alternatives are retained. Numeric codes were not converted into named types without a verified mapping.

These fields make overlap-based case extraction plausible, but **no exact-subproblem test set or classifier accuracy was computed here**. Voice/staff/instrument identifiers also require checking before treating a GUI “voice” identifier as one contrapuntal melodic strand. The full archive contains no README/license notice; the separately available sample has a copyright/permission notice with attribution requirements. Accessibility is verified; the scope of reuse terms for the full release should be clarified rather than assumed.

### 13.3 Original code audit: the semi-CRF's figuration is not explicitly voice-tracked

**This is source inspection for this review, not a published experiment or a rerun.** The inspected [repository snapshot](https://github.com/kristenmasada/chord_recognition_semi_crf/tree/ecad6f7aa3b3ee772b8142d44c10c14a3ade79e3) is commit `ecad6f7aa3b3ee772b8142d44c10c14a3ade79e3`, **8 August 2018**. Its README still points to the 2017 precursor. It is a publication-era resource, **not proven to be the exact revision for every 2019 result**.

Files inspected include `musicxml_parser/musicxml_parser.py`, `src/cr/Note.java`, `src/cr/WordWeakSemiCRFFeatureManager.java`, `src/cr/SongEvaluator.java`, and sample feature/output files.

**Verified findings:**

- The parser and `Note` class retain pitch, duration, onset, accent, and carry-over status, but **no notated voice identity**.
- `getNonFigurationNotesInSegment` loops through notes in neighboring events and applies pitch/time/accent/membership tests. It does not test whether the matched notes belong to the same notated voice.
- Candidate-chord dependence is real: the segment's label produces `parentNotes`, which is passed into the figuration routine. Sample feature counts contain `FIG_PURITY` and other figuration-aware features.
- The suspension branch checks a preceding equal pitch, timing, relative duration, candidate non-membership, and a preceding consonance-based anchor proxy. **That branch does not explicitly search for a subsequent stepwise resolution.** This is a limitation of the inspected heuristic, not a measured error percentage.
- The evaluator reports labeled-span and event scores. It does not contain the proposed simultaneous-NCT deceptive-sonority subgroup evaluation.

**Correction to the first pass:** “same-voice anchors” was too strong a characterization of this model. Appendix B specifies anchor timing/pitch relations but does not explicitly require voice identity; the inspected implementation does not enforce it. Cross-voice coincidences can therefore satisfy those local tests. That consequence follows from the representation and loops; its frequency and effect were **not** measured.

For the user's problem, an ideal voice-leading explanation and a heuristic that happens to find the same pitch/time pattern must be kept distinct. The repository permits further auditing, but it does not by itself supply expert NCT annotations with which to score that difference.

### 13.4 Original data audit: released alternatives really do expose the competing readings

The 2018 flexible-analysis project's [DDMAL repository](https://github.com/DDMAL/Flexible_harmonic_chorale_annotations/tree/87efd245d5ede4054af07bc8ab5b98929dd2500b) is reachable. It supplies raw scores, an R-package archive, and a [manual](https://raw.githubusercontent.com/DDMAL/Flexible_harmonic_chorale_annotations/87efd245d5ede4054af07bc8ab5b98929dd2500b/FlexibleChoraleHarmonicAnalysis_0.8.0.pdf). Its GUI is explicitly marked defunct: **available data do not imply a working GUI**.

The manual points to a [source/data repository](https://github.com/Computational-Cognitive-Musicology-Lab/FlexibleChoraleHarmonicAnalyses/tree/b551c17780f58e7c45f8afcdef112bc69e89fbec). The audit loaded its three relevant RData objects at commit `b551c17780f58e7c45f8afcdef112bc69e89fbec`, **22 December 2020**, using base R without installing or running the analysis package. This is a later released snapshot, not an assertion about the exact original 2018 files.

**Observed structure:** 42,928 slices and **98,453 candidate-analysis rows across 24,852 contextual windows**. `PermutationalChoraleAnnotations` includes slice indices, per-chord spans, roots/qualities, and `CT_Note_Number`/`NCT_Note_Number` lists. The slice table supplies voice, pitch, and timing. A window-level total NCT count alone would not establish simultaneity; the per-note/slice links are what make that test possible.

**Concrete audit example, not an independently validated analysis:** in `Chorales_Bach_001.krn`, measure 1, window 2, slices 2–4 have literal sonorities:

| Slice | Position in tactus units | Pitches, high to low | Literal reading |
|---|---:|---|---|
| 2 | 0 | G4–D4–B3–G3 | G major |
| 3 | 1 | G4–E4–C4–E3 | C/E |
| 4 | 1.5 | G4–E4–B3–E3 | E minor |

Released **candidate row 2** permits one G-major harmony over all three slices; at the middle slice E4, C4, and E3 are NCTs under that hypothesis. **Candidate row 10** permits G major → C major → E minor as three successive chords, with no NCTs. Other alternatives are present too.

This is a reproducible instance of the requested **competing representations in real score data**, including multiple simultaneous non-chordal voices whose pitches form a complete different triad. It is **not proof that the one-chord reading is the correct expert interpretation**. The alternatives were generated under the system's rules; choosing among them still needs an explicit analytical policy and validation. Slice-level note IDs can repeat a sustained physical note across slices and should not be counted as independent note onsets.

**What is now established:** retrospective extraction is technically possible from these released objects. **What remains unestablished:** a human-adjudicated matched test set and a published accuracy rate on it. No model was trained and no new recognition benchmark was run.

### 13.5 The multilingual and Rameau leads are now resolved

**Fumiya Yokoi, Keiji Hirata, and Yoshinari Takegawa (2015).** *ルール処理とHMMを統合した和音認識器の実現* / *Realization of Chord Recognizer Integrating Rule Processing and HMM.* Proceedings of the 29th Annual Conference of JSAI, session 4G1-4, four pages.  
[DOI / primary record](https://doi.org/10.11517/pjsai.JSAI2015.0_4G14) · [Saved PDF](sources/yokoi-et-al-2015-rule-processing-hmm.pdf)

The symbolic jazz-piano problem is relevant: altered/extended pitch sets, omitted roots, and chord identity depend on the span chosen. But the reported experiment evaluates **rule-based chord-candidate generation**, not the completed integrated HMM recognizer. The conclusion states:

> “今後は, HMM を実装しルール処理と統合する.”

—§5, PDF p. 4. Translation: “In future work, we will implement the HMM and integrate it with rule processing.”

Its candidate recall/coverage trade-off must therefore not be cited as accuracy of a finished joint recognizer, let alone a simultaneous-NCT detector. The paper is dated 2015; its later J-STAGE release date is not a new study.

**Mikaela Keller, Kamil Akesbi, Lorenzo Moreira, and Louis Bigo (2021).** *Techniques de traitement automatique du langage naturel appliquées aux représentations symboliques musicales.* JIM 2021—Journées d'Informatique Musicale.  
[HAL record / PDF](https://hal.science/hal-03279850v1) · [Saved PDF](sources/keller-et-al-2021-nlp-symbolic-music.pdf)

This is the previously unidentified French lead: a **conference paper, not a thesis**. Section 4.2.4, repository PDF pp. 8–9, examines attention to C4–E4–F♯4–G4 under two note orderings. The added F♯ receives less attention. That is an interpretability illustration with **one** foreign note, not a classified multi-voice ornament configuration, a boundary decision, or an accuracy experiment on the question. No quantitative detector performance is inferred from attention weights.

**Pedro Kröger, Alexandre Passos, Marcos Sampaio, and Givaldo de Cidra (2008).** *Rameau: A System for Automatic Harmonic Analysis.* Proceedings of ICMC 2008; inspected eight-page version.  
[Academia source](https://www.academia.edu/2995136/RAMEAU_A_SYSTEM_FOR_AUTOMATIC_HARMONIC_ANALYSIS) · [Saved PDF](sources/kroger-et-al-2008-rameau.pdf)

The primary PDF corrects Academia's incomplete two-author metadata. It permits non-chord-tone sonority labels and alternative answer-sheet readings, but its Pardo–Birmingham reimplementation explicitly leaves segmentation out. Section 5.1, PDF p. 4, states:

> “We have found no need, as of yet, of implementing the segmentation algorithm, since segmentation is trivial in Bach Chorales.”

That is the authors' task-specific simplifying assumption, **not this review's endorsement that chorales pose no segmentation ambiguities**. Rameau's reported sonority/root/quality comparisons consequently do not settle the present chord-span question.

### 13.6 Annotation level and recent models: stronger corroboration, not the missing benchmark

The **DCML Harmonic Annotation Guidelines**, [“Level of detail”](https://dcmlab.github.io/standards/build/html/tutorial/detail.html), accessed 4 December 2026, give coarse- and fine-grained readings of Corelli op. 1 no. 4, movement II. They explicitly identify how much music one label compresses as a major cause of disagreement, and state that there is not one correct answer at all levels. In their replacement-note syntax:

> “The upper neighbours can occur simultaneously”

—“Solution 3: Indicating replaced chord tones,” with `V(42)` as an example. This is a verified way to **encode** coordinated displacements while retaining an underlying root. It is an annotation convention and worked tutorial, not an experiment showing that a recognizer can choose that reading correctly.

**Andrew McLeod, Xavier Suermondt, Yannis Rammos, Steffen Herff, and Martin A. Rohrmeier (2022).** *Three Metrics for Musical Chord Label Evaluation.* FIRE '22, seven pages. [DOI](https://doi.org/10.1145/3574318.3574335) · [Author PDF](https://apmcleod.github.io/pdf/fire-chord-eval.pdf). Its introduction, PDF p. 2, explicitly discusses consonant NCTs, alternative “diagonal” bass–melody relations, and interpretive disagreement. The agreement range it cites comes from earlier studies/surveys; it is **not a new experiment on the present contrast**. Its task-specific evaluation argument supports separating sounding-pitch similarity from the correctness of root/function/segmentation. The paper is from 2022, not the 2026 crawl date returned by discovery.

**Mingyang Yao, Ke Chen, Shlomo Dubnov, and Taylor Berg-Kirkpatrick (2026, inspected preprint v2 dated 5 February).** *BACHI: Boundary-Aware Symbolic Chord Recognition through Masked Iterative Decoding on Pop and Classical Music.* [arXiv record](https://arxiv.org/abs/2510.06528) · [PDF](https://arxiv.org/pdf/2510.06528). The original arXiv identifier is from 2025; the read version is the 2026 revision. It combines supervised chord-boundary predictions with iterative root/quality/bass decoding. Its evaluation (§3.2) reports macro-accuracy for those elements and full chords, not a simultaneously annotated NCT subgroup. Boundary awareness is therefore present in newer symbolic recognition, but should not be advertised as a verified solution to this exact failure class.

### 13.7 Second-pass scope and surviving limits

The iteration followed the four unresolved primary leads, inspected the two closest code/data resources, searched expert annotation and agreement work, and checked recent boundary-aware recognition. English, Japanese, French, and German searches were used; regional coverage remains uneven. An **OpenAlex forward-citation query succeeded in this pass**, unlike the earlier rate-limited lookup. Citation indexing and targeted search are not exhaustive coverage.

The strongest additions are **positive**, not merely “nothing found”: an explicit historical failure analysis, a new expert-type dataset with workable access, an implementation correction, and a concrete released-data example of the competing readings. The German expansion did not add a primary computational evaluation that changed the conclusion. Some broader model leads were only screened and are not counted as verified results.

No new human study, model training, full corpus accuracy calculation, or matched-case recognition experiment was performed. The repository/schema inspections and extracted chorale example are **this review's original audits**, clearly separated from published results. The exact conditional success rate, independent expert-agreement rate, and a validated repair on matched deceptive-versus-genuine changes remain unverified—not proven nonexistent.

## Bottom line

**The second pass strengthens the evidence base and makes a focused benchmark more feasible, but does not recover the missing accuracy percentage.** The false-chord mechanism is explicitly documented as early as 2002; expert NCT-type data are now available, and released alternative analyses expose real-score instances of the competing readings. Yet those resources do not themselves decide which reading is correct, and one important segmental recognizer's inspected heuristics are less voice-specific than the first pass suggested. The defensible recommendation remains joint span/harmony/voice-leading reasoning, with the analytical level and acceptable alternatives stated explicitly.
