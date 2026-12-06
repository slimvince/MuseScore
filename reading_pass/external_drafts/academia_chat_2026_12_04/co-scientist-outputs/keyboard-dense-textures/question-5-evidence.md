# Question 5: harmonic analysis of keyboard music and dense, changing textures

**Evidence review — 4 December 2026; first and defined second passes complete**  
Scope: symbolic scores and score-like MIDI, prioritizing actual keyboard and other non-chorale evaluations. Architectural freedom from fixed voices, measured recognition, and texture-specific evidence remain separate. **§13 records the second pass:** released-split audits, Harmony Transformers, the updated AugmentedNet/Mozart evaluation, TonalGraph and older leads, later graph models, texture annotations, and POP909-CL access. Corrections are also incorporated into §§5 and 9. No recognition experiment was run.

## 1. Answer in brief

**Yes. There are evaluated methods that do not require four continuously identifiable voices, and piano music is central—not incidental—to several of their benchmarks.** The strongest relevant families are:

1. **Joint harmonic segmentation and labeling over candidate spans.** These can accumulate the notes of a broken chord before assigning a label. Masada and Bunescu (2019) test this on held-out complete Mozart/Beethoven variation sets, with exact labeled-span evaluation and concrete examples of misleading first-event bass notes.
2. **Voice-independent, temporally contextual piano-roll or bass-plus-chroma networks.** These accept changing polyphony without assigning soprano/alto/tenor/bass channels. AugmentedNet (2021) explicitly synthesizes **Alberti bass, separated bass/chord attacks, and syncopated textures**, and evaluates on piano sonatas, variations, and WTC preludes, as well as chamber music.
3. **Note-event and note-graph models.** McLeod and Rohrmeier (2021) use an onset-ordered note sequence and modular span inference; ChordGNN (2023) connects notes by timing relationships rather than four fixed voice identities. ChordGNN reports a separate Beethoven-sonata test and discusses an actual viola–cello crossing in its musical error analysis.
4. **Direct segmentation evaluation.** Harmony Transformer studies evaluate piano-sonata chord boundaries and segmentation quality; the 2021 study also evaluates WTC preludes (§13.2). BACHI, now verified as an ICASSP 2026 publication, adds classical and pop-piano recognition, but predicts absolute root/quality/bass, **not full RNA**. Its quoted numbers still come from the inspected arXiv v2.

**What is established:** genuine out-of-sample harmonic recognition on non-chorale music, including piano-only test subsets. **What is not established by the verified sources:** a success rate separately for Alberti bass, voice-crossing passages, high-density passages, or bars where the number of contrapuntal voices changes. “No four-voice input requirement” is not the same as “every difficult keyboard texture has been validated.”

The most useful starting points for this question are **Masada–Bunescu for span-based recognition of figuration, AugmentedNet for explicit texture augmentation, and ChordGNN for voice-independent note relations and crossing-sensitive inversion analysis**.

## 2. What the representation must—and need not—assume

A variable number of sounding notes is not identical to a variable number of contrapuntal voices. The models below can usually accept the former without first solving the latter.

| Texture problem | Relevant mechanism | Remaining qualification |
|---|---|---|
| Arpeggiation; a chord never sounds vertically complete | Accumulate evidence over candidate harmonic spans, or learn temporal context from several successive frames/notes | Instantaneous `chordify`/template matching is not an equivalent solution |
| Broken chords and Alberti bass | Learn that changes of sounding pitch need not be chord changes; synthetic texture augmentation can train this distinction | Explicit Alberti training is not an Alberti-only test result |
| Voice crossing and cross-staff writing | Avoid treating a fixed staff/instrument/rank as the bass; use actual pitch and temporal context | Lowest sounding note can itself be ornamental or a pedal; voice-free input does not determine harmonic bass automatically |
| Changing number of notes/voices | Use sets of active pitches, variable-length event sequences, or variable-size graphs rather than four voice channels | Such models may discard voice identity that would help explain ornaments |
| Dense chords and overlapping sustained notes | Preserve register, duration, overlap, pitch spelling, and sufficient context where possible | More notes can also mean more misleading NCT evidence; density-stratified validation is still needed |

These are representation-level implications, not new experimental results. In particular, none of the shortlisted methods needs a prior reduction of a piano score to four steady SATB parts. That does **not** mean that all preserve the full contrapuntal information in the original notation.

## 3. The most relevant repertoire resource: TAVERN

**Johanna Devaney, Claire Arthur, Nathaniel Condit-Schultz, and Kirsten Nisula (2015).** *Theme And Variation Encodings with Roman Numerals (TAVERN): A New Data Set for Symbolic Music Analysis.* Proceedings of the 16th ISMIR Conference, 728–734.  
[DOI / primary record](https://doi.org/10.5281/zenodo.1417497) · [Academia source](https://www.academia.edu/66729655/Theme_And_Variation_Encodings_with_Roman_Numerals_TAVERN_A_New_Data_Set_for_Symbolic_Music_Analysis) · [Saved PDF](sources/devaney-et-al-2015-tavern.pdf) · [Data repository](https://github.com/jcdevaney/TAVERN)

This is unusually well matched to the question: **27 complete sets of piano themes and variations by Mozart and Beethoven**, with similar harmonic structures realized through different textures. It is not a chorale corpus relabeled as a piano benchmark. The authors state:

> “comparable harmonic structures are realized in different ways.”

—Abstract, p. 728 / PDF p. 1.

The intended use is to investigate whether an analyzer generalizes across those textural realizations. The resource includes Roman numerals and a separate phrase-function layer; agreement at the latter level need not imply agreement on every surface chord.

**Annotation and preprocessing matter.** The original paper describes independent analyses by pairs of trained theorists, with disagreements reviewed by a third (§3.2, p. 730). It releases individual analyses as well as adjudicated data. But this description must not be projected onto every later experiment: Masada and Bunescu explicitly used only the first annotation because their snapshot lacked complete second/adjudicated annotations (§5.2 of their paper).

The TAVERN paper also states:

> “ornamentation and grace notes were removed in order to simplify the data.”

—§4.1, p. 731 / PDF p. 4.

This is a limitation on claims about complete notational detail; it is **not** evidence that broken-chord figuration was removed—the supplied musical examples and subsequent recognition studies retain that problem. Scores were converted from MIDI and manually corrected against printed editions. Thus, tests on TAVERN are tests on a curated symbolic representation, not on raw OMR or unquantized piano performance.

**Assessment:** a particularly good resource for texture-sensitive evaluation, but the dataset paper itself is not a recognition-accuracy experiment. Holding related variations and duplicate analyses apart is essential when designing a new test.

## 4. Direct span-level evidence: Masada and Bunescu (2019)

**Kristen Masada and Răzvan Bunescu (2019).** *Chord Recognition in Symbolic Music: A Segmental CRF Model, Segment-Level Features, and Comparative Evaluations on Classical and Popular Music.* *Transactions of the International Society for Music Information Retrieval* 2(1), 1–13.  
[DOI / article](https://doi.org/10.5334/tismir.18) · [Saved PDF](sources/masada-bunescu-2019-segmental-crf.pdf) · [Code](https://github.com/kristenmasada/chord_recognition_semi_crf)

### Why it is relevant to keyboard texture

The model jointly chooses chord spans and labels, rather than assigning an independent chord to every onset. Segment features include chord-tone coverage, duration-weighted coverage, purity, bass evidence, metrical accent, figuration, and chord transitions. Notes of an arpeggiated harmony can contribute across the span even if the first event is incomplete or misleading.

**The piano evaluation is genuinely held out by complete variation set.** Six Beethoven sets and four Mozart sets are test data; the remaining eleven Beethoven and six Mozart sets are training data (§6.2, pp. 7–8). It is not a random split of notes from the same variation between training and testing.

**Verified TAVERN results, Tables 6–7, p. 8 / PDF p. 8:**

| Evaluation | Segmental CRF | HMPerceptron |
|---|---:|---:|
| Full-label event accuracy | **78.0%** | 57.0% |
| Exact labeled-segment F1 | **64.0%** | 22.5% |
| Root-only event accuracy | **86.0%** | 69.2% |
| Exact root-labeled-segment F1 | **71.4%** | 33.2% |

An event is a score event, not a duration-weighted slice of elapsed music. A segment is correct only if **both boundaries and its label** match the reference. “Full label” here is the study's normalized absolute chord vocabulary: **not full key/function/inversion RNA**. Inversions are not prediction targets, and seventh types are coarsened in the main labels. These numbers must not be compared directly with the RNA percentages below.

### Concrete keyboard cases, not just aggregate scores

In **Mozart K.179, measure 280**, the opening beat doubles E in the bass. HMPerceptron predicts E minor for that beat, then C major; the segmental model retains **C major over the entire measure** (Figure 5 and §6.2.1, p. 8; score inspected). In **Mozart K.25, measure 55**, C♯ at the start similarly misleads the baseline, while the segmental model identifies the longer-span label used by the reference (Figure 4).

The authors attribute the harder TAVERN results, relative to chorales, to more figuration and greater rhythmic diversity. Their explanation of the improvement is that span-level coverage can recover the root after an unrepresentative initial event. This is a measured model comparison plus illustrative error analysis, **not an isolated causal ablation proving that one coverage feature accounts for the entire gain**.

A further non-chorale test uses **59 easy-piano arrangements of pop/rock songs**: event accuracy **70.1%** and exact labeled-segment F1 **55.9%** for the semi-CRF, versus 61.3% and 34.6% for HMPerceptron (Table 2, p. 7). These are simplified arrangements, not dense original ensemble scores.

**Important carry-over from Q4:** the inspected publication-era code does not explicitly enforce same-notated-voice matching in its figuration heuristics. Do not describe this as a fully voice-tracked contrapuntal system. The [Q4 implementation audit](../simultaneous-non-chord-tones/question-4-evidence.md) (§13.3) also explains why source inspection is not a rerun of the 2019 experiment.

## 5. Explicit Alberti-bass treatment: AugmentedNet (2021)

**Néstor Nápoles López, Mark Gotham, and Ichiro Fujinaga (2021).** *AugmentedNet: A Roman Numeral Analysis Network with Synthetic Training Examples and Additional Tonal Tasks.* Proceedings of the 22nd ISMIR Conference, 404–411.  
[DOI / primary record](https://doi.org/10.5281/zenodo.5624533) · [Saved PDF](sources/napoles-lopez-et-al-2021-augmentednet.pdf) · [Code and model](https://github.com/napulen/AugmentedNet)

### No SATB-channel requirement

Each timestep contains **spelled chroma and a separate lowest-note/bass input**, not four voice streams. Separate convolutional blocks process these two inputs; bidirectional recurrent layers supply longer context. The model predicts tonal components and reconstructs a Roman numeral at each timestep. The number of active score notes can change without changing the input dimensions.

This compresses away much registral and voice-identity information; it does not solve voice separation. The separate bass feature is useful, but it is not an independently validated harmonic-bass analysis.

### The texture augmentation is explicit

Section 3.5.2, p. 407 / PDF p. 4, explains why plain synthetic block chords were insufficient:

> “it did not capture the complex texture of real keyboard music”

The authors generate scores from harmonic annotations and recursively apply:

- **Bass-split:** bass first, remaining chord notes later.
- **Alberti bass:** low–high–middle–high broken-chord pattern.
- **Syncopation:** highest note first, remaining notes delayed.
- Random mixtures and unchanged chords.

Figure 2 shows this procedure alongside Beethoven op. 2 no. 1, mm. 1–4. These are **synthetic realizations of the labels**, not evidence that the original passage itself is an Alberti-bass test item. The recursion is restricted to 3–4-note slices to control synthetic generation; that is **not a four-voice restriction on real-score inference**.

### Quantitative evidence on named non-chorale test sets

**Table 4, p. 409 / PDF p. 6, checked against the page image:** the best 2021 configuration, trained on the combined training collections, gives:

| Held-out test collection | Root accuracy | Conventional full RN | Alternative full RN |
|---|---:|---:|---:|
| Beethoven piano-sonata first movements, BPS | 84.4% | **45.4%** | **49.3%** |
| TAVERN piano variations; audited test: four Beethoven sets | 81.5% | **42.6%** | **52.9%** |
| WTC preludes, WTC | 82.7% | **46.2%** | **47.9%** |
| Haydn string quartets, HaydnSun | 86.5% | **48.6%** | **52.1%** |
| Beethoven string quartets, ABC | 78.9% | **44.5%** | **48.4%** |

These are time-step label scores, not exact-span F1. The alternative RN reconstruction combines key, inversion, and a vocabulary of 75 common RN classes, rather than independently combining all conventional component predictions. It is not a synonym for root accuracy or a new analytical level.

**What the augmentation ablation actually establishes:** Table 3, p. 408 / PDF p. 5, averages experiments trained separately on each of the six datasets. Adding synthetic examples raises full RN from **43.3% to 44.6%** in the six-task configuration, and from **43.1% to 45.0%** in the eleven-task configuration. These are improvements from the **combined synthetic-texture procedure**, not an isolated Alberti-only effect, and not a piano-only average.

The authors explicitly acknowledge:

> “we have not yet assessed the chord segmentation of our model”

—Conclusion, p. 409 / PDF p. 6.

Thus, adding a harmonic-rhythm output does not justify claiming an evaluated boundary detector. Full RN accuracy can improve while boundary quality remains incompletely characterized.

### Split and version cautions

Table 2 reports **seven BPS test files**. The second-pass audit of the actual v1.0.0 archive resolves the TAVERN unit: **eight test files are two analyses each of four complete Beethoven sets, WoO 70, 75, 77, and 78**. The A/B analyses stay together. This is **not a held-out Mozart-variation result**. No identical declared score or annotation path crosses any split in the archive; this does not establish musical-content deduplication across differently named sources. Final-test training merges the original training and validation portions. Full methods, limits, and an exported manifest are in §13.1.

The current repository distinguishes **v1.0.0, corresponding to the 2021 paper**, from **v1.9.1, corresponding to the 2022 dissertation**. The scores above concern the paper configuration, not the latest checkpoint. The repository was inspected for this version statement; inference was not run.

## 6. Notes rather than fixed voices: ChordGNN (2023)

**Emmanouil Karystinaios and Gerhard Widmer (2023).** *Roman Numeral Analysis with Graph Neural Networks: Onset-wise Predictions from Note-wise Features.* Proceedings of the 24th ISMIR Conference, 597–604.  
[DOI / final proceedings record](https://doi.org/10.5281/zenodo.10265357) · [Saved final PDF](sources/karystinaios-widmer-2023-chordgnn.pdf) · [Code](https://github.com/manoskary/chordgnn)

### Why the representation fits changing polyphony

Individual score notes are graph nodes, with spelled pitch, duration, and metric-position features. Edges represent **shared onset, overlap, immediate temporal succession, and succession across silence** (§3.2, p. 599). These relationships are defined by onset/duration, not by assigning every note to soprano, alto, tenor, or bass.

Graph convolution passes information between related notes; an edge-contraction/pooling layer combines same-onset notes, after which recurrent layers process an onset sequence. A variable number of simultaneous notes is therefore structurally admissible. Crossing voices do not require relabeling four input channels because there are no such channels.

**Qualification:** a `follow` edge is a temporal relation, not proof of continuity of one melodic voice. This graph does not recover and validate all contrapuntal strands. Its advantage for this question is avoiding the four-steady-voice prerequisite while retaining note-level information that chroma compresses away.

### A separate piano test, not only a mixed-corpus headline

The authors use the same six source collections and splits as AugmentedNet; Table 1 distinguishes the **BPS piano-sonata subset** from the mixed full test set. The BPS corpus has 32 first movements; the later benchmark's held-out BPS portion has seven sonatas. Do not misread the entire corpus count as 32 test pieces.

**Table 1, p. 601 / PDF p. 5:**

| Model | BPS conventional RN CSR | Mixed full-test conventional RN CSR |
|---|---:|---:|
| AugmentedNet 2021 | 45.4% | 46.4% |
| ChordGNN | **46.2%** | **48.9%** |
| ChordGNN + post-processing | **49.1%** | **51.8%** |

CSR measures the proportion of score time assigned the correct label, sampled at 32nd-note resolution. It is **not** exact-span accuracy or the separate onset-count accuracy column. The post-processing stage integrates the component predictions; its gain must not all be attributed to the graph encoder.

On BPS, the post-processed model's **root score is 82.5%**, while its **full RN score is 49.1%**. AugmentedNet's root score is higher, **84.4%**, despite a lower conventional RN score. This is a useful warning against choosing an analyzer by root accuracy when key, degree, quality, and inversion are required together.

### An actual voice-crossing example

Figure 5 and §5.4, p. 602 / PDF p. 6, discuss Haydn's string quartet op. 20 no. 3, movement IV. At measure 2, the authors note that:

> “the viola at that point is lower than the cello”

They argue that this makes the reference inversion wrong, and both models predict the correct root-position reading at that point. The score and figure were inspected. This is **direct qualitative evidence against identifying the cello part automatically with the bass**, but it is one discussed example, not a crossing-specific success rate.

The same example exposes a second limitation: ChordGNN sometimes chooses eighth-note chords where the human annotation describes a longer prolongation. The authors discuss both readings. A voice-independent graph does not abolish the analytical-level ambiguity from Q4.

The paper's later experiment adds Mozart sonatas, more tasks, and updated augmentation. Its results should not be merged with the table above as though only the graph architecture changed. No new run was performed for this review.

## 7. A different route: modular note-event inference (2021)

**Andrew McLeod and Martin Rohrmeier (2021).** *A Modular System for the Harmonic Analysis of Musical Scores using a Large Vocabulary.* Proceedings of the 22nd ISMIR Conference, 435–442.  
[DOI / primary record](https://doi.org/10.5281/zenodo.5624433) · [Author PDF](https://infoscience.epfl.ch/server/api/core/bitstreams/67fb1ac4-d917-428f-9ae3-e186e089a063/content) · [Saved PDF](sources/mcleod-rohrmeier-2021-modular-system.pdf) · [Code](https://github.com/apmcleod/harmonic-inference)

The input is an **onset-ordered note sequence**, with simultaneous notes ordered by pitch. Note features include spelling, register, onset/offset metric levels, duration, and neighboring onset distances—not four voice labels. Separate modules model chord transitions, chord-window classification, chord sequences, key changes, and key sequences, with beam search integrating them. It predicts spans, chord root/type/inversion, and local keys.

This is a particularly relevant alternative when interpretability of the segmentation/labeling pipeline matters. Candidate chord windows can contain different numbers of notes. The classifier also uses relative pitch/register features: the authors added these after observing inversion errors in passages lacking low-register notes (§2.3, p. 437 / PDF p. 3).

**Table 1, p. 439 / PDF p. 5:**

| Training/evaluation corpus | Best CSM-T full chord CSR: root + type + inversion | Best CSM-T full chord-and-key CSR |
|---|---:|---:|
| Functional-harmony meta-corpus | **58.1%** | **45.9%** |
| Larger internal corpus | **62.8%** | **46.9%** |

The functional-harmony corpus includes piano variations, Beethoven sonatas, and RomanText material. The internal corpus spans many composers and genres, including keyboard repertoire; **these two rows are mixed-corpus results, not piano-only scores**. Part of the internal corpus was private at publication. The two corpora are trained/tested separately using 80/10/10 splits.

Comparison against the earlier pre-trained model is not a completely controlled architecture-only ablation: data, annotation policy, output representation, and training conditions also matter. Applied chords are represented as brief key changes, which changes component-level evaluation; the paper identifies its full score as the more comparable quantity.

**Real keyboard failure analysis:** Figure 2 and §3.2, p. 440 / PDF p. 6, show Grieg's *Notturno*, op. 54 no. 4, mm. 3–5. The model gets bar 3 right, misses the augmented A♭ triad in bar 4, then **over-segments bar 5**, neglecting an earlier C and inferring the wrong subsequent harmony/key. This is an informative limitation on success with dispersed pitch evidence, not a reason to reject the model merely because it was not designed for chorales.

## 8. Earlier voice-independent neural evidence

### 8.1 Chen and Su (2018): a genuinely piano-first benchmark

**Tsung-Ping Chen and Li Su (2018).** *Functional Harmony Recognition of Symbolic Music Data with Multi-task Recurrent Neural Networks.* Proceedings of the 19th ISMIR Conference, 90–97.  
[DOI / primary record](https://doi.org/10.5281/zenodo.1492351) · [Saved PDF](sources/chen-su-2018-functional-harmony.pdf) · [Code/data](https://github.com/Tsung-Ping/functional-harmony)

The original BPS-FH paper contains **23 Beethoven piano-sonata first movements**, not the later 32-movement version. A piano-roll BLSTM jointly predicts key, two degree components, quality, and inversion. It does not need pre-separated SATB voices.

Its input, however, is reduced to **61 pitches, C1–C6**, with out-of-range notes octave-transposed into that range (§3.3, p. 93). This is a consequential simplification for large-register keyboard textures. The representation uses 32nd-note frames; the network processes fixed temporal segments rather than oracle harmonic spans. Training, validation, and testing are split by movement.

**Table 3, p. 95 / PDF p. 6:** chord-symbol accuracy is **72.71%** for its dedicated chord-symbol model. Full functional-label accuracy is **25.53%** for one task-specific layer and **25.69%** for two. These are different prediction tasks/models, not two scores for the same output. The paper calls its metric segment-level accuracy: here the segments are the model's temporal prediction units, **not exact inferred chord spans**. The low full score and much higher chord-symbol score demonstrate why identifying an absolute sonority cannot be equated with functional harmonic analysis.

The six held-out movements in this original 23-movement study must not be conflated with the seven-piece BPS test in later expanded versions.

### 8.2 Micchi, Gotham, and Giraud (2020): pitch spelling, bass, and longer context

**Gianluca Micchi, Mark Gotham, and Mathieu Giraud (2020).** *Not All Roads Lead to Rome: Pitch Representation and Model Architecture for Automatic Harmonic Analysis.* *Transactions of the International Society for Music Information Retrieval* 3(1), 42–54.  
[DOI / article](https://doi.org/10.5334/tismir.45) · [HAL PDF](https://hal.science/hal-02934374/file/2020-tismir-rome.pdf) · [Saved PDF](sources/micchi-gotham-giraud-2020-not-all-roads.pdf) · [Code](https://gitlab.com/algomus.fr/functional-harmony)

This study combines piano variations, Beethoven sonatas, string quartets, Bach preludes, and Romantic songs. It compares pitch-class, full-register, and bass-plus-pitch-class encodings, each with and without pitch spelling. A local convolutional component is followed by longer-range recurrent or dilated-convolution processing.

The authors explicitly reject an automatic equation of lowest note with harmonic bass:

> “The fact that the lowest note may not be indicative of the bass is one of the many tasks that the system would need to learn.”

—§3.2, p. 47 / HAL PDF p. 7.

Their frame representation accepts changing numbers of simultaneous notes, but does not distinguish repeated from held notes, and does not retain voice identity. Input is sampled at 32nd-note resolution; output chords at eighth-note resolution. Binary quantization entails errors for some tuplets and shorter durations.

**Relevant ablation rather than a piano-only headline:** Table 6, p. 50 / PDF p. 10, reports that bass-plus-class encodings outperform full-register and class-only encodings by **3.7 and 4.7 percentage points in full RN accuracy**, respectively, when averaged over the corresponding configurations. These are mixed-repertoire, multi-model averages—not crossing-specific or Alberti-specific effects. Full spelling provides richer distinctions, but the overall accuracy difference from chromatic encoding is not statistically significant in this study.

Section 3.5 describes a 90/10 training/validation allocation, stratified by source collection; it should not be presented as a wholly independent final test. The authors' musical error analysis (§4.2) identifies **over-segmentation in complex passages** as a major discrepancy and discusses Schubert's *Einsamkeit*. This reinforces the importance of measuring chord boundaries, not only chord components.

## 9. Recent non-chorale complement: BACHI, verified ICASSP 2026 publication

**Mingyang Yao, Ke Chen, Shlomo Dubnov, and Taylor Berg-Kirkpatrick.** *BACHI: Boundary-Aware Symbolic Chord Recognition through Masked Iterative Decoding on Pop and Classical Music.* Inspected arXiv v2, **5 February 2026**; original arXiv identifier from 2025.  
[Verified proceedings DOI](https://doi.org/10.1109/ICASSP55912.2026.11464157) · [arXiv record](https://arxiv.org/abs/2510.06528) · [Inspected version PDF](https://arxiv.org/pdf/2510.06528v2) · [Saved PDF](sources/yao-et-al-2026-bachi-v2.pdf)

**Publication correction from the second pass:** IEEE-deposited Crossref metadata verifies *ICASSP 2026*, pp. 15257–15261, published 3 May 2026. The version-of-record PDF was not recovered; the numerical evidence below remains explicitly arXiv v2 evidence.

This provides newer evidence on **pop-piano arrangements as well as classical scores**, without requiring a voice decomposition. The model uses an 88-pitch piano roll, supervised boundary prediction, and iterative prediction of root, quality, and bass. Input has 12 frames per beat; the embedding reduces time by six, with the labels at that reduced resolution (§2.1). Fine input sampling must therefore not be mistaken for arbitrary-resolution chord-boundary output.

The classical corpus combines deduplicated DCML and When-in-Rome material; Roman numerals are converted into absolute chord labels. POP909-CL consists of piano arrangements of 909 Chinese pop songs with professionally reviewed corrections of chord/beat/key/meter annotations. The paper reports separate classical and pop models, 9:1 train/test splits, and training-only transposition. The second pass audited current release access, schemas, and exclusions (§13.6), but did not establish texture-subgroup test distributions or reproduce the paper's exact dataset snapshot.

**Table 1, PDF p. 3, checked visually: full root–quality–bass macro-accuracy per piece:**

| Model, retrained within this study | Classical corpus | POP909-CL piano arrangements |
|---|---:|---:|
| AugmentedNet | 57.2% | 78.7% |
| ChordGNN | 58.5% | 71.6% |
| Harmony Transformer v2 | 62.1% | 82.2% |
| BACHI | **68.1%** | **82.4%** |

These are **not full RN scores**: no local-key/scale-degree correctness is required. Nor are they exact-span F1. The small pop difference from Harmony Transformer v2 should not be called a major robustness gain. The classical row is not a separately identified dense-keyboard subset, whereas the pop row is explicitly piano-arrangement repertoire.

**Evidence status:** proceedings publication and public data access are now verified separately from the inspected preprint's results. The pinned October 2026 POP909-CL release contains **906 usable processed songs**, not 909; it postdates the paper, and some labels have specific provenance caveats (§13.6). No results were reproduced. Neither publication nor release availability substitutes for texture-stratified evaluation or full functional harmonic analysis.

## 10. What the evaluations support—and what they do not

### Supported by the verified studies

- **Non-chorale evaluation is real.** Piano sonatas and variation sets are not merely out-of-domain demonstrations attached to chorale training results.
- **Several models do not require a fixed voice count.** The mechanisms are active-pitch arrays, onset-ordered note sequences, and timing-based note graphs.
- **The misleading first-event problem has direct piano examples and aggregate comparative results.** The TAVERN segmental-CRF evaluation is particularly strong evidence here.
- **Alberti and staggered attacks have been explicitly used in training design.** AugmentedNet tests the combined augmentation strategy on real held-out scores.
- **Voice crossing matters even in the reference labels.** ChordGNN's Haydn example shows why an instrument's conventional role cannot decide the inversion.
- **Boundary errors remain prominent.** Both the Grieg modular-system example and Micchi et al.'s analyses show continuing over-segmentation in real keyboard/accompaniment textures.

### Not established after either pass

1. An Alberti-only test accuracy, or a controlled comparison of Alberti, block-chord, and arpeggiated realizations of matched unseen harmonies.
2. Crossing-only inversion accuracy, with independent expert adjudication of the harmonic bass.
3. Accuracy conditioned on the **number of voices changing within a passage**, rather than simply accepting a variable number of notes.
4. A density curve showing how recognition changes with simultaneous-note count, register span, or overlapping sustained parts.
5. Reliable generalization to highly chromatic late-Romantic/modern keyboard writing or full orchestral scores. Mixed Western-classical data and a few Grieg examples are not sufficient to establish that.
6. End-to-end robustness to raw scans, OMR errors, expressive timing, or sustain-pedal resonance. The cited tests largely start from curated symbolic notes.

These are **unverified claims**, not claims that no such study exists. Likewise, accepting MusicXML does not imply that a model uses its staff, voice, tie, pedal, and articulation information faithfully.

### The metrics must stay separate

- **Root accuracy:** the root alone can be right while function, quality, bass, or boundaries are wrong.
- **Absolute full-chord accuracy:** typically root + quality + inversion/bass, but vocabulary and reduction policies differ.
- **Full RN accuracy:** additionally requires the local tonal/degree interpretation; conventional and alternative reconstructions can differ.
- **Exact labeled-segment F1:** requires both the correct label and exact boundaries, strongly penalizing fragmentation.
- **Time-weighted versus event/onset accuracy:** rapid figuration produces more events without proportionately more elapsed score time.

Accordingly, **78% event chord accuracy, 49% RN CSR, and 82% pop root–quality–bass accuracy are not positions on one shared leaderboard**.

## 11. Practical reading and assessment priorities

For selecting a method rather than collecting generic harmony papers:

1. **Begin with the TAVERN segmental evaluation** if the main failure is broken chords being split into false chord changes. It reports exact labeled spans on held-out complete variation sets.
2. **Read AugmentedNet's texture-generation and ablation sections** if accompaniment pattern variation is central. Keep its explicit Alberti training separate from its aggregate real-score scores.
3. **Read ChordGNN's graph construction and Haydn example** if note identity, duration, overlap, and crossing matter. Its onset-wise pooling avoids SATB preprocessing but is not a voice-separation system.
4. **Use the modular system as an interpretable alternative**, particularly for inspecting why a boundary or inversion was chosen. The Grieg failure example is as important as its aggregate scores.
5. **Use BACHI only for its absolute-chord target**, distinguishing the verified proceedings record, inspected arXiv numerical version, and later data release.
6. **Add the Harmony Transformer segmentation study and updated Mozart audit in §13** before selecting a model on the basis of keyboard coverage. Movement-held-out is not whole-sonata-held-out.

For a future method comparison, the relevant test is **unseen scores or complete variation sets**, with texture labels, source/analysis deduplication, and separate reports for full chord, RN, and boundary performance. Human annotation must state whether passing chords, pedals, and prolongations are surface labels or reduced harmony. This is a proposed evaluation design, not a benchmark run in this review.

## 12. First-pass search scope and original second-pass agenda

Discovery began with Academia search and expanded to proceedings, journal, author, HAL, Zenodo, arXiv, and code-repository sources. English, French, German, and Japanese searches addressed keyboard harmonic analysis, arpeggiation/Alberti bass, voice crossing, and non-chorale evaluation. The main verified set comprises **eight primary documents**: the TAVERN dataset paper, six established method papers from 2018–2023, and the inspected BACHI preprint revision. Tables quoted numerically were checked against page images/layout views; figures underpinning the Mozart, Grieg, and Haydn discussions were inspected.

Some ISMIR archive PDF routes returned **HTTP 406**. Reading copies were recovered from Zenodo, HAL, EPFL, and arXiv. The final ChordGNN conference PDF was recovered and used for its reported tables and figure, rather than relying solely on the earlier arXiv copy. TAVERN was recovered through Academia; its four-author primary PDF corrects the incomplete one-author index entry.

No software was installed, no recognition model was run, and no new accuracy experiment was performed in either pass. The first-pass repository inspection established only the AugmentedNet version statement and resource links; the second pass adds the original metadata/split audit described in §13. Primary paper/data versions remain separate.

**Original agenda for the defined second iteration — completed within the access and verification limits documented in §13:**

- Audit the released AugmentedNet/ChordGNN split manifests for identical-score alternative analyses, related variations, and overlap between meta-collections; verify how much the TAVERN figures depend on the grouping unit.
- Trace dedicated **Harmony Transformer** papers and later note-graph/event models for direct segmentation tests and keyboard-specific subgroup results, rather than treating their baseline rows here as independently reviewed primary studies.
- Check the 2022 AugmentedNet dissertation/model and annotated Mozart-sonata evaluations as distinct versions, including texture-specific errors.
- Follow the French **TonalGraph** internship-report lead and older probabilistic/grammar-based systems for explicit texture handling, verifying primary metadata and held-out repertoire before counting results. The report surfaced in first-pass discovery; the second-pass primary reading is now documented in §13.4.
- Seek a controlled voice-crossing/density/voice-count-change benchmark and verify POP909-CL access and annotation/release details. No such exact texture-stratified benchmark was established here.

## 13. Defined second pass: findings, audits, and remaining limits

### 13.1 Released splits: the TAVERN ambiguity is resolved; Mozart has a different grouping limit

**This subsection is an original manifest/code audit, not a published recognition result.** I downloaded the actual AugmentedNet release archives, read `dataset/dataset_summary.tsv` rather than the synthetic-data summary, compared split membership by declared score and annotation path, and inspected pinned split/generation code. The accompanying [released-split-audit.xlsx](released-split-audit.xlsx) contains all **949 release-summary rows**, source URLs and SHA-256 hashes, collection counts, TAVERN grouping, and the Mozart movement/sonata cross-tabulation.

| Released resource | Annotation/file rows | Distinct declared score paths | Identical declared score paths crossing splits | Identical declared annotation paths crossing splits |
|---|---:|---:|---:|---:|
| AugmentedNet v1.0.0, paper-era archive | 353 | 326 | 0 | 0 |
| AugmentedNet v1.9.1, dissertation-associated archive | 596 | 569 | 0 | 0 |

These counts are computed from the downloaded manifests, not inferred from a paper's flattened tables. Repeated score paths are the paired TAVERN analyses. Neither archive contains evidence of **exact-path** cross-split duplication. This is reassuring, but is not a full audit of equivalent musical content, aliases, excerpt/full-work overlap, or every constituent repository revision.

**TAVERN grouping is identical in these two releases:** training contains 38 annotation files for 19 sets; validation has eight files for four sets; test has eight files for four sets. The four test sets are **Beethoven WoO 70, 75, 77, and 78**, each with its A and B annotations in the same split. Validation comprises Beethoven WoO 64 and 80 and Mozart K.455 and K.501. The final-test generator merges training and validation, giving **23 sets for training and four for test**, while augmenting training only. Thus the 2021 TAVERN scores in §5 concern four unseen Beethoven sets assessed against paired analyses. They do not measure eight independent sets, nor unseen Mozart variation sets. Masada–Bunescu's ten-set test in §4 is a different experiment and remains the verified Mozart-plus-Beethoven set-held-out result.

**ChordGNN:** the inspected loader explicitly downloads AugmentedNet **v1.0.0**, maps validation to training for final evaluation, and leaves test examples unaugmented. This corroborates the paper's shared-split statement. The inspected ChordGNN snapshot is a later revision, not a recovered 2023 training environment; the separate `Latest` dataset loader uses a mutable latest-release URL and must not be substituted silently.

**Mozart piano sonatas in v1.9.1:** the manifest has 38 training, eight validation, and eight test **movements**. Test movements are K.282/III, K.309/I, K.310/I, K.332/II, K.457/II–III, K.545/I, and K.576/I. These span seven sonatas, and **all seven have other movements in training or validation**. Therefore the later Mozart evaluation is movement-held-out, not whole-sonata-held-out. This is not identical-example leakage; it is a narrower generalization claim than unseen complete sonatas. Training plus validation gives the dissertation's 46 non-test Mozart files.

**Pinned provenance:** [v1.0.0 archive](https://github.com/napulen/AugmentedNet/releases/download/v1.0.0/dataset.zip), code commit [`709dc59470412453fd9046ef4fb53e5663141144`](https://github.com/napulen/AugmentedNet/tree/709dc59470412453fd9046ef4fb53e5663141144), 6 August 2021; [v1.9.1 archive](https://github.com/napulen/AugmentedNet/releases/download/v1.9.1/dataset.zip), code commit [`6d1fb5738dc29e0c347a2ce5637617edd88e56dc`](https://github.com/napulen/AugmentedNet/tree/6d1fb5738dc29e0c347a2ce5637617edd88e56dc), 7 August 2022. The relevant files are `common.py` (`DATASPLITS`), `dataset_tsv_generator.py`, and `dataset_npz_generator.py`. ChordGNN snapshot: [`2a38dee737a1cb07791c3f66d3c98dab68ced7dd`](https://github.com/manoskary/chordgnn/tree/2a38dee737a1cb07791c3f66d3c98dab68ced7dd), 11 June 2026, especially `chordgnn/data/datasets/chord.py`.

### 13.2 Harmony Transformers: direct piano segmentation evidence, with distinct metrics

**Tsung-Ping Chen and Li Su (2019).** *Harmony Transformer: Incorporating Chord Segmentation into Harmony Recognition.* ISMIR, 259–267. [DOI](https://doi.org/10.5281/zenodo.3527794) · [Saved PDF](sources/chen-su-2019-harmony-transformer.pdf).

This is direct score-to-harmony work, not merely an audio baseline borrowed by BACHI. An encoder estimates harmonic boundaries; regionalized pooling forms segment representations for decoding. Symbolic inputs are register-preserving piano rolls rather than SATB channels. Table 1, p. 263 / PDF p. 5, gives BPS-FH chord-symbol WCSR **83.96%** for HT versus **78.87%** for BLSTM; adding tonal-centroid features gives **84.18%**. HT's reported chord-segmentation F1 is **66.65%**. Table 2 gives functional-task segmentation F1 **67.34%**, separately from component accuracies such as key **78.35%** and degree **65.06%**. Both tables were checked in the page image. These component scores do **not** establish a joint full-RN score. The reported segmentation F1 is not to be relabeled as exact labeled-span F1; this pass did not independently reconstruct its boundary-matching tolerance.

**Chen and Su (2021).** *Attend to Chords: Improving Harmonic Analysis of Symbolic Music Using Transformer-Based Models.* *TISMIR* 4(1), 1–13. [DOI](https://doi.org/10.5334/tismir.65) · [Saved PDF](sources/chen-su-2021-attend-to-chords.pdf).

The evaluation uses **32 Beethoven-sonata first movements and 24 WTC Book I preludes**, not chorales. Input is an 88-pitch piano roll sampled at sixteenth notes. The improved HT* adds localized attention and positional information. **HT* here is not the 2019 HT* tonal-centroid variant.**

Table 4, p. 8, checked against the image, reports these four-fold means ± SD:

| Corpus/model | Chord-symbol accuracy | Chord segmentation SQ | Key accuracy | RN-output accuracy | Functional segmentation SQ |
|---|---:|---:|---:|---:|---:|
| BPS-FH, BTC | 82.46 ± 1.55 | 81.30 ± 1.08 | 77.65 ± 1.83 | 37.98 ± 1.34 | 66.73 ± 4.05 |
| BPS-FH, HT | 83.19 ± 1.65 | 83.47 ± 1.22 | 77.94 ± 2.24 | 37.00 ± 2.88 | 71.93 ± 2.72 |
| BPS-FH, HT* | **83.98 ± 1.08** | **85.09 ± 0.96** | **79.07 ± 2.70** | **41.74 ± 2.63** | **75.50 ± 1.72** |
| WTC preludes, HT* | 78.54 ± 2.06 | 83.86 ± 2.24 | 56.28 ± 2.53 | 25.95 ± 1.67 | 73.60 ± 1.80 |

All entries are percentages, but **SQ is neither boundary F1 nor exact labeled-span F1**. Section 3.4 defines it from the maximum of the two directional Hamming distances between segmentations: an overlap-based penalty for incompatible partitions. It measures segmentation, not simultaneous label correctness.

Two further qualifications prevent misleading comparisons. First, the absolute-chord task maps sevenths to major/minor categories and excludes the remaining `others` category from evaluation (§3.2); it is not an unrestricted root–quality–bass task. Second, key is a separate output from the combined degree/quality/inversion RN output. **41.74% must not be called full key-plus-RN accuracy.** Training uses early stopping on the validation fold and reports its best result; the table is explicitly averaged over four **validation** sets, not a separate untouched final test (§3.3; Table 4 caption).

**What changes:** the review now includes direct, quantitatively evaluated segmentation on piano-only corpora. What does not change is the absence of Alberti-only, crossing-only, or density-conditioned results in these studies.

### 13.3 Updated AugmentedNet: actual Mozart results, not a 2021 checkpoint relabeled

**Néstor Nápoles López.** *Automatic Roman Numeral Analysis in Symbolic Music Representations.* McGill PhD dissertation, title page **December 2022**; repository record dated 2023. [Repository / DOI](https://doi.org/10.82308/38516) · [Saved dissertation](sources/napoles-lopez-2022-dissertation.pdf). Only the relevant representation and evaluation sections were read; this is not a claim to have reviewed all 270 PDF pages. Printed page numbers are **PDF page minus 41**.

The later system has three inputs: lowest sounding spelled pitch, all sounding spelled pitches, and **measure/note-onset information** (§5.1.4, pp. 116–119 / PDF pp. 157–160). Its outputs named Bass35, Tenor35, Alto35, and Soprano35 are **notes of a closed-position realization of the annotated harmony**, not four extracted contrapuntal voices (§5.4, pp. 124–128 / PDF pp. 165–169). Thus the SATB terminology does not reintroduce four-voice score input. Harmonic bass can differ from the instantaneous lowest sounding note, as the dissertation explicitly explains on p. 126.

**Mozart-specific evidence:** Table 6.8, p. 153 / PDF p. 194, reports MPS component accuracies after training on the aggregated collections: **local key 90.9%, pitch-class set 83.9%, numerator 73.0%, and harmonic-rhythm class 84.4%**. The table was checked visually. These are separate classifier accuracies—not joint full RNA, and the rhythm-class score is **not boundary F1**. The grouping limit is the eight held-out movements audited in §13.1.

**Texture augmentation is helpful but not uniformly additive.** Table 6.7, p. 152 / PDF p. 193, checked visually, gives mean accuracy across tasks for the independently trained MPS experiment: **73.2%** without augmentation, **75.2%** with synthesis, **81.8%** with transposition, and **81.5%** with both. Synthesis helps relative to no augmentation, but adding it to transposition does **not** improve this Mozart row. These are task averages, not full-RN percentages, and no Alberti-only causal effect is isolated.

**A consequential evaluation transformation:** for the cross-model comparison, all **94 test MusicXML files** were processed with `music21.chordify()`, collapsing staves and voices to a single staff with block chords and tied notes, initially to make conversion to `**kern` reliable (§6.4.1.1, pp. 154–155 / PDF pp. 195–196). This collapses notational voice identity; it is not evidence that the systems were tested on faithful original staff/voice metadata. It also does not mean all figuration was reduced to oracle harmonic spans: successive sounding configurations can remain successive block chords.

The comparison further standardizes predictions **and references** through NaTEM, reconstructing numerators/tonicizations from pitch-class set and key (§6.4.2, pp. 157–159). Micchi's model was retrained after excluding 49 overlapping test pieces; the McLeod–Rohrmeier comparison uses its better private-data pretrained model. These protocol changes are useful, but their results cannot be pasted into the 2021 paper's table as an architecture-only update or an independently controlled texture experiment.

### 13.4 TonalGraph and the older grammar/probabilistic leads

**Sébastien Li (2024).** *Automatic harmonic analysis using the tonal graph.* Master's internship report, IRCAM, supervised by Gonzalo Romero-Garcia, Carlos Agon, and Gérard Assayag. [Primary report](https://www.atiam.ircam.fr/wp-content/uploads/2024/10/LI_Sebastien_Memoire_Stage.pdf) · [Saved PDF](sources/li-2024-tonalgraph.pdf) · [Code](https://github.com/Sebastien-li/Tonal-Graph). This is a primary-read report, **not a verified peer-reviewed conference article**.

The method scores spelled chord candidates over note-graph windows using repetition, register, duration, and additional note/onset rules. A **rhythm tree** chooses temporal windows, after which a tonal graph supplies contextual paths (§§4.1–4.4, pp. 17–25). It is therefore directly relevant to accumulating notes across figuration and choosing harmonic rhythm without SATB input; its musical rules remain heuristics, not exception-free NCT laws.

Its manually curated comparison has **11 Beethoven variation pieces, three Chopin piano pieces, and 20 Fanny Mendelssohn lieder** (§5.2, p. 31). Table 5.1, p. 32, checked in the image, gives duration-weighted **degree-plus-quality** accuracy:

| Repertoire | AugmentedNet | TonalGraph |
|---|---:|---:|
| Beethoven | 69.0% | 52.4% |
| Chopin | 58.6% | 47.0% |
| Fanny Mendelssohn | 63.5% | 52.9% |

These are not strict full-RNA scores including inversion. In Chopin's *Revolutionary Étude*, op. 10 no. 12, the report separately gives **degree** accuracy of 59.2% versus 33.8% (p. 32). This is valuable negative keyboard evidence rather than a demonstration that an interpretable graph solves dense texture.

**Specific Mozart failure:** the inspected Figures 5.6–5.7, p. 33, show K.545, mm. 10–11. The report diagnoses excessive quarter-note segmentation amid non-harmonic notes, where higher half-note rhythm-tree nodes would offer a more convincing reading. This is an illustrative diagnosis, not a measured improvement after a segmentation intervention.

**An unresolved training-exposure discrepancy must remain visible.** On p. 33, the report attributes AugmentedNet's perfect *God Save the King* example to training inclusion. However, that work is Beethoven **WoO 78**, and both audited release manifests place its paired TAVERN analyses in **test**. The exact checkpoint, possible alternative source, and training inventory used for the report have not been reconciled. Consequently, neither “verified leakage” nor “cleanly verified unseen benchmark” is warranted from this example. The report's statement is a primary-source claim, not corroboration of overlap; the archive audit does not rule out differently named duplicates. The 34-piece comparison should not be promoted as an independently audited out-of-sample leaderboard.

**HarmTrace resolved:** W. Bas de Haas, José Pedro Magalhães, Frans Wiering, and Remco C. Veltkamp, *Automatic Functional Harmonic Analysis*, *Computer Music Journal* 37(4), 37–53, [DOI](https://doi.org/10.1162/COMJ_a_00209), bibliographic publication December **2013**. [Saved author-hosted PDF](sources/de-haas-et-al-2013-harmtrace.pdf). Its PDF footer says Winter 2014; Crossref gives 2013, and the discrepancy is not silently harmonized. Crucially, the abstract states that its input is **“a sequence of symbolic chord labels”** (p. 37 / PDF p. 1). The evaluation uses Band-in-a-Box-derived chord sequences and measures parsing/correction behavior (pp. 49–50). It does **not** establish recognition of harmony from arpeggiated or dense piano notes. It belongs downstream of that task, not on the direct keyboard-recognition shortlist.

**Raphael and Stoddard (2004)** remains access-limited: [DOI](https://doi.org/10.1162/0148926041790676). Publisher/MUSE records were located, but no readable primary full text was recovered. No repertoire-specific accuracy or texture claim from it is counted here.

### 13.5 Texture labels exist; the exact harmony benchmark is still not verified

**Louis Couturier, Louis Bigo, and Florence Levé (2022).** *A Dataset of Symbolic Texture Annotations in Mozart Piano Sonatas.* ISMIR, 509–516. [Paper DOI](https://doi.org/10.5281/zenodo.7316712) · [Saved PDF](sources/couturier-bigo-leve-2022-mozart-texture.pdf).

This is a substantive resource missing from the first pass: **1,164 bar annotations over all nine movements of K.279, K.280, and K.283** (abstract and §2.2; Table 1, p. 511 / PDF p. 3, visually checked). Labels describe textural layers, melodic/harmonic/static roles, density, parallelism, repeated/sustained notes, and within-bar changes. Figure 1 explicitly illustrates Alberti bass. But `HS1` is a broader harmonic/static single-line category: it must not automatically be treated as a uniquely Alberti label.

One expert annotated the corpus, with two reviewers and consensus resolution (§2.3); this is not three independent complete annotations or a chance-corrected agreement coefficient. The paper's machine-learning experiment predicts **texture attributes**, not harmonic labels conditioned on texture. Its publication and content are verified; the current raw annotation download was not recovered from the cited Algomus landing page, so a ready-to-run joined benchmark is not claimed.

**A concrete split incompatibility:** matching these nine movement IDs against v1.9.1 gives **seven training and two validation movements, zero test movements**. For the standard final-test configuration, training merges those portions. Therefore simply attaching the published texture labels to an existing v1.9.1 checkpoint would not create an unseen texture benchmark. A new grouping/retraining protocol or genuinely independent texture-annotated scores is needed. This ID match is an original metadata audit; no annotations were joined or models scored.

**Later-model check:** Emmanouil Karystinaios, Johannes Hentschel, Markus Neuwirth, and Gerhard Widmer (2026), *From Prediction to Collaboration: Interactive Symbolic Music Analysis*, inspected [arXiv v1, 15 July 2026](https://arxiv.org/abs/2607.13587v1) · [Saved PDF](sources/karystinaios-et-al-2026-interactive-analysis-v1.pdf). The inspected PDF bears an ISMIR 2026 proceedings header; its proceedings record was not independently audited here. The RNHybrid model combines pretrained sequence embeddings and note/beat/measure graph structure, and reports **57.6%** full-RN CSR on its mixed AugNet test subset and **57.8%** on its mixed Distant Listening subset (Table 1, PDF p. 4, visually checked). Its cited historical baseline rows are not all new reruns (§4.2).

This primary source extends the note-graph family beyond ChordGNN, but does not provide a separate keyboard-texture subgroup result. Its higher masked-completion scores condition on known reference labels and must not be reported as blind recognition accuracy; cadence/phrase F1 is not harmonic-boundary F1. The study explicitly leaves end-user validation to future work. RNBert and AnalysisGNN are identifiable antecedents here, but their original papers were not separately audited in this pass; their numbers are not promoted as independently verified primary results.

The bounded follow-up searches also separated texture-controlled **generation**, score-question answering, audio-transcription metrics, and hand separation from symbolic harmonic recognition. None supplies the missing controlled crossing/density/voice-count-change result merely because it uses the word “texture.” **No exact texture-stratified harmony-recognition benchmark was verified in the sources inspected—not proof that none exists.**

### 13.6 POP909-CL/BACHI: accessible, published, and not identical to the paper snapshot

**Publication is no longer an unresolved lead.** The [IEEE-deposited record](https://api.crossref.org/works/10.1109/ICASSP55912.2026.11464157) verifies the four authors, ICASSP 2026 venue, 3 May publication date, and pp. 15257–15261. The official [conference program](https://www.cmsworkshops.com/ICASSP2026/view_paper.php?PaperNum=17335) also identifies the work. This establishes proceedings publication, not numerical identity between the unread version-of-record PDF and arXiv v2.

**Current POP909-CL data are publicly reachable without authentication.** The audit pinned [repository commit `0e06063995ef237585c2ad48336cfae1b960beae`](https://github.com/AndyWeasley2004/POP909-CL-Dataset/tree/0e06063995ef237585c2ad48336cfae1b960beae), 24 October 2026, checking its tree, README, metadata, archive directory, sample MIDI, and sample chord CSV. The 4,814,351-byte processed ZIP is reachable; it contains **906 MIDI files**, not 909. There are 906 released label CSVs and 909 raw annotated MIDI files: these are alternate representations, not additive song counts. Metadata has 909 rows, with three marked missing.

The exclusions are explicit: **367** lacks a chord track, **553** duplicates the content of 543 and has no genuine annotation, and **658** lacks a score track. Ten released items carry flags; notably **518** retains algorithmic rather than human-annotated chords. Do not describe every released item as independently expert-labeled without qualification.

**Label provenance matters.** The CSV schema is `offset_qb, root, quality, bass, local_key`. The [pinned metadata](https://raw.githubusercontent.com/AndyWeasley2004/POP909-CL-Dataset/0e06063995ef237585c2ad48336cfae1b960beae/POP909_processed/metadata.csv) records item-level status/flags. The [pinned README](https://github.com/AndyWeasley2004/POP909-CL-Dataset/blob/0e06063995ef237585c2ad48336cfae1b960beae/README.md) explains that fields are derived from the annotated `CHORDS` track by simple pitch-class template matching and that **“the lowest note gives the bass.”** The exported root/quality/bass fields are therefore not three independently entered human judgments. A human-created block-chord annotation and an independently adjudicated harmonic-bass label are not the same provenance claim. The sampled type-1 MIDI contains metadata plus MELODY, BRIDGE, PIANO, and CHORDS tracks; correct evaluation must not feed the answer-bearing CHORDS track to a score-to-chord model.

The associated [Hugging Face data release](https://huggingface.co/datasets/Itsuki-music/BACHI_Chord_Recognition/tree/7fd45be21b2b917d0a3fc349b6f48e9486f6ad19) is also publicly reachable. Its classical side has 1,515 score-bearing directories at the audited revision—not independently verified unique works or proof of the paper's exact 1,500-piece inventory. The POP repository declares MIT licensing; the classical dataset card also says MIT, but component score/annotation rights were not comprehensively audited.

**What is not established:** the October release is the paper's exact train/test snapshot; the published 82.4% is reproducible on all 906 current items; or either release provides the required crossing/density/voice-count-change strata. Public availability resolves access, not those further questions. No weights were downloaded, no inference was run, and no benchmark accuracy was recomputed.

### 13.7 Second-pass assessment and verification boundary

The defined agenda yields four material additions: **direct piano segmentation evaluation; verified release-level grouping; later Mozart-specific results with their movement-level limit; and a published texture-annotation resource whose existing movements are not held out by the standard updated model.** BACHI publication/access and the TonalGraph/HarmTrace leads are also resolved to the extent stated above.

The strongest positive evidence for the original question remains complete-set-held-out piano recognition and voice-independent temporal/note representations. The review is now more precise about *which* unseen repertoire each number concerns. It does not convert aggregate piano accuracy into proven Alberti, crossing, or density robustness.

**Audit limits:** exact declared-path checks are not content-equivalence deduplication; later code snapshots are not reconstructed publication environments; a primary source's training-overlap assertion is not independently verified overlap; proceedings metadata is not a read version-of-record PDF; and neither a label-resource paper nor an interactive interface is a completed texture-specific recognition or user study. Seven additional primary PDFs are saved with this pass. The workbook records an original metadata audit only. No recognition models, training, annotation joins, or new accuracy experiments were run.

## Bottom line

**The four-steady-voice assumption is avoidable, with substantial evaluated piano work and direct segmentation evidence.** The remaining gap is texture-specific validation, not the absence of non-chorale experiments. The second pass also narrows two important claims: AugmentedNet's paper-era TAVERN test is four Beethoven sets with paired analyses, while its updated Mozart test holds out movements, not complete sonatas. A defensible new comparison must preserve those grouping distinctions and test the texture difficulties explicitly.
