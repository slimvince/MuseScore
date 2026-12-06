# Question 3: competing harmonic readings of identical pitch classes

**Evidence review — 4 December 2026; updated with targeted second-pass findings**  
Scope: analytical criteria and measurements concerning spelling, bass, voice leading, and context. Published findings, analytical prescriptions, listener responses, computational accuracy, and unresolved leads are separated below. This is a targeted review, not an exhaustive systematic review.

## 1. Answer in brief

**There is direct evidence of the minor-sixth/half-diminished confusion, and quantitative evidence that bass representation and sequential context help harmonic analysis. However, I did not find a verified study assigning each of the four cues a correct-decision percentage on the specific identical-pitch-class alternatives in the question.**

The computational evidence includes **22 half-diminished chords labeled as minor chords with added sixths**. The second pass also recovered an **exact-sonority listener experiment**: Parncutt's 1990 report interprets its probe-tone profile as favoring the minor-sixth root (§13.1). That is a fit-rating result, not a percentage of correct chord-name choices. Another study compares bass and spelling representations: bass encoding improves overall Roman-numeral prediction; spelling yields a small, statistically nonsignificant average improvement. The second-pass audit establishes that this latter system has **no distinct minor-added-sixth output class**, so its global accuracy cannot directly evaluate that pair (§13.3).

The analytical answer is conditional. Spelling constrains interval interpretation; bass constrains voicing and inversion; preparation and resolution distinguish uses; larger context supplies tonal and stylistic expectations. **They need not produce a unique label.** A diminished seventh and a rootless dominant flat ninth can describe the same dominant-function event under different analytical conventions.

### First distinguish the examples

These are pitch-set checks made for this review, not experimental findings:

| Example | What is identical? | What remains open? |
|---|---|---|
| **Am6 / F♯ø7** | Both contain A–C–E–F♯, even with unchanged spelling. | Root, quality, and function. A in the bass is compatible with Am6 and an inversion of F♯ø7. |
| **B°7 / G7(♭9), G omitted** | B–D–F–A♭ is the upper structure of G–B–D–F–A♭. | Whether to infer an absent G and how to name the dominant-function event. A complete dominant flat ninth has **five**, not four, pitch classes. |
| **Relative major / relative minor** | The natural diatonic collections coincide, not their tonic triads: C–E–G differs from A–C–E. | Tonal center and organization. **C6 / Am7**, C–E–G–A, would be a genuine identical-set chord comparison. |

For B–D–F–A♭ resolving toward C, motions such as B→C, F→E, and A♭→G can support **both** vii°7 and rootless V7(♭9). Resolution can settle dominant function without settling that terminological choice. By contrast, a common-tone or passing diminished seventh may have a different role.

## 2. Evidence map

| Question | Verified evidence | Limitation |
|---|---|---|
| Has the exact half-diminished/minor-sixth confusion been counted? | **Yes:** 22 mismatches in a 919-chord GCT evaluation. | Not a conditional cue-accuracy rate; denominator of all relevant ambiguous cases not established here. |
| Does bass help? | **Yes:** class-plus-bass encoding outperforms class-only encoding by 4.7 percentage points in average complete-RN accuracy. | General task, not the requested ambiguity subset; model representation, not a listener experiment. |
| Does spelling help? | In the same study, spelling averages +0.4 percentage points in complete-RN accuracy, **not statistically significant**. | Richer label space makes this more than an ordinary identical-task cue ablation. |
| Does context help? | A contextual root-finding thesis reports 95.34% for a manual model versus 80.21% for its Schmid baseline. | Headline benchmark is not a clean independent held-out estimate and excludes unknown reference roots. |
| Are missing-root/diminished structures measured? | A jazz corpus study measures bass and doubling distributions, including diminished subsets. | Not reference-label classification of root-absent, identical four-note sets. |
| Are human responses measured? | **Yes, including the exact half-diminished/minor-sixth sonority:** Parncutt (1990), plus other tone-matching, key-identification, and context-categorization experiments (§13). | The exact-sonority result is a probe-fit profile, not a cue-by-cue correct-label percentage. |
| Are voice-leading criteria developed systematically? | Yes: analytical accounts of half-diminished resolutions, double emploi, and root determination. | Theory and examples are not validated cue-success percentages. |
| Is there a verified four-cue ranking for the exact alternatives? | **Nothing found.** | Search outcome, not proof that no such research exists. |

## 3. Exact-match computational evidence: GCT

**Maximos Kaliakatsos-Papakostas, Asterios Zacharakis, Costas Tsougras, and Emilios Cambouropoulos (2015).** *Evaluating the General Chord Type Representation in Tonal Music and Organising GCT Chord Labels in Functional Chord Categories.* Proceedings of the 16th ISMIR Conference, 427–433.  
[Repository](https://zenodo.org/records/1417379) · [Primary PDF](https://zenodo.org/records/1417379/files/Kaliakatsos-Papakostas15.pdf)

### Design and reference standard

GCT rearranges a pitch-class set into a maximally consonant base and extensions. The evaluation uses 46 Kostka–Payne excerpts. **Local key is supplied**, and output is compared with the Instructor's Manual Roman-numeral analyses, **disregarding inversions**. “Correct” means reference-label agreement, not an independently measured consensus among analysts.

**Verified quotation — §2.2, p. 429:**

> “From the 919 chords of the dataset, GCT successfully encodes 847 chords, and 72 chords are labelled differently. This means that the algorithm labels 92.16% of all chords correctly.”

**Exact requested ambiguity — same section/page:**

> “Twenty two (22) half-diminished chords [0, 3, 6, 10] were labelled as minor chords with added sixth [0, 3, 7, 9]; e.g. [B, D, F, A] was re-ordered as [D, F, A, B].”

The paper reports that iiø6/5 in minor was identified as ivadd6 and viiø7-type chords in major as iiadd6. It also counts **23 diminished-seventh errors**, **17 errors involving missing salient notes**, **eight pedal-note discrepancies**, and two sus4 errors.

### What this demonstrates

The representation can systematically favor a consonant minor-triad base plus sixth over a diminished-triad base plus seventh. It has detected the notes but selected the wrong root/quality relative to the reference. This is direct evidence of the requested problem, not merely a theoretical example.

The authors propose extending the model to use:

> “voicing (e.g. the bass note), chord transition probabilities (functions), and, even, higher-level domain-specific harmonic knowledge”

—p. 429.

**Limit:** that is a proposed repair, not a tested cue ablation. The 22 errors cannot be converted into the percentage of relevant cases that bass or voice leading would fix. The overall 92.16% is not accuracy on ambiguous chords. The 23 diminished-seventh errors are not a diminished-seventh/rootless-flat-ninth confusion matrix.

**Related precursor, not independent replication:** Emilios Cambouropoulos, Maximos Kaliakatsos-Papakostas, and Costas Tsougras (2014), *An Idiom-independent Representation of Chords for Computational Music Analysis and Generation*, Proceedings of ICMC–SMC 2014. [Academia source](https://www.academia.edu/16701539/An_idiom_independent_representation_of_chords_for_computational_music_analysis_and_generation) · [Saved PDF](sources/gct-2014.pdf).

On PDF p. 4 its additional disambiguation rules describe a scale-membership preference as:

> “this rule is rather arbitrary and is under consideration”

Remaining ties can be chosen at random. These are implementation decisions, not measured cue reliability. The primary PDF names all three authors; discovery metadata was incomplete.

## 4. Bass and spelling: a quantitative representation comparison

**Gianluca Micchi, Mark Gotham, and Mathieu Giraud (2020).** *Not All Roads Lead to Rome: Pitch Representation and Model Architecture for Automatic Harmonic Analysis.* *Transactions of the International Society for Music Information Retrieval* 3(1), 42–54.  
[DOI / article](https://doi.org/10.5334/tismir.45) · [Primary PDF](https://transactions.ismir.net/articles/45/files/submission/proof/45-1-1134-1-10-20200512.pdf)

Models are compared across chromatic/spelled pitch input, with full register, pitch classes only, or pitch classes plus an explicit lowest-note vector. Ninety percent of scores are used for training and ten percent for validation, proportionally within constituent corpora; alternative analyses of the same TAVERN piece are kept together.

**Definition — §3.2, p. 47:**

> “music is encoded with two vectors per frame: one with the lowest note and another with the total pitch content.”

Thus “bass” is an input encoding, not an already validated harmonic bass or a rule that lowest note equals root. Full-register input also contains information from which a model could infer the lowest note. This tests the presentation and learning of information, not simply its presence versus absence.

### Verified Table 6 results

**Printed p. 50 / PDF p. 9; values checked against the table image and aligned layout.** Rows after each reference are reported by the paper as differences, not absolute accuracies.

| Averaged input representation | Complete-RN accuracy | Inversion accuracy |
|---|---:|---:|
| Class plus explicit bass: reference | 39.2% | 70.1% |
| Full register: difference from bass reference | −3.7 percentage points | −3.5 percentage points |
| Class only: difference from bass reference | −4.7 percentage points | −4.7 percentage points |
| Spelling: separate reference | 36.5% | 67.6% |
| Chromatic: difference from spelling reference | −0.4 percentage points | −0.5 percentage points |

The register and spelling comparisons average different groups of configurations. Their reference rows should not be treated as competing individual models. Complete RN is a joint label task, not root identification alone.

**Authors' interpretation — §4.1, p. 49:**

> “including the bass information (CPb/PSb) results in markedly higher performance not only in identifying the correct inversions, but for all of the tasks”

They report p < .01 for that comparison. For spelling:

> “using full pitch spelling generally leads to slightly higher results overall, but the results are not statistically significant.”

A spelling-aware system distinguishes enharmonically equivalent keys and roots, so it also solves a more detailed task. Nonsignificance is not evidence that spelling is useless.

**Especially important — §4.2, p. 50:** the authors identify apparent errors that are acceptable alternative readings and call for corpora offering:

> “not a single ‘correct’ answer, but a list of viable options.”

**Verdict:** strong evidence for explicit bass encoding in this computational setting. **No reported percentage isolates the user's chord pairs while holding other cues constant.** These are not human correct-decision rates, and the spelling comparison is not a simple four-cue causal ranking. **Second-pass qualification:** a publication-era code audit finds half-diminished seventh but no separate minor-added-sixth or dominant-flat-ninth quality class; see §13.3. This is a vocabulary limitation, not merely a missing published confusion matrix.

## 5. Sequential context: improvement with evaluation qualifications

**Samuel Rupprechter (2016).** *Automatic Determination of Chord Roots.* B.Sc. thesis, University of Innsbruck, Institute of Computer Science; arXiv:1601.02546.  
[Record](https://arxiv.org/abs/1601.02546) · [Primary PDF](https://arxiv.org/pdf/1601.02546)

The model extends root determination with neighboring-chord information, shared-note/subchord relations, and features of changing notes, using manual and automatically learned decision trees.

**Abstract, PDF p. 3:**

> “We present a new method which takes sequential context into account to resolve ambiguities and detect nonharmonic tones.”

**Appendix B, Table B.1, printed p. 41 / PDF p. 53; visually checked:**

| Model | Reported overall root correctness |
|---|---:|
| Stacking thirds | 86.13% |
| Schmid | 80.21% |
| Schmid with interval order | 81.67% |
| Manual contextual model | 95.34% |
| Automatically generated contextual tree | 85.01% |

The benchmark concerns 26 annotated Bach pieces. Its caption explicitly says chords with unknown correct roots are excluded. Chapter 5 describes training on annotated chord pairs; the full-piece benchmark includes training samples. A separate pair-level test is not the same outcome as end-to-end root accuracy on unseen pieces.

**Authors' caution — §7.1, p. 35:**

> “we built a decision tree by hand, which works moderately well for pieces from Bach, but will probably fail for pieces from many different musical epochs.”

**Verdict:** quantitative evidence that combined sequential rules can improve root assignments in this material. **Not** evidence that voice leading alone correctly resolves 95.34% of identical-set ambiguities. The headline result is not a clean independent generalization estimate; unknown reference roots are excluded; multiple contextual features are combined; no pair-specific accuracy is supplied. Shared-pitch relations are not a complete voice-by-voice contrapuntal analysis.

## 6. Jazz corpus evidence: bass, doubling, and diminished subsets

**Richard Parncutt and Lazar Radovanovic (online 2021; issue 2023).** *The Missing Fundamentals of Harmonic Theory: Chord Roots and Their Ambiguity in Arrangements of Jazz Standards.* *Musicae Scientiae* 27(2), 366–389.  
[DOI](https://doi.org/10.1177/10298649211062934) · [Saved primary copy](sources/parncutt-radovanovic-jazz-roots.pdf)

The inspected early-view PDF is numbered 1–24; locations below use that version. Crossref verifies online publication on 30 December 2021 and final issue publication in 2023. The primary PDF and Crossref establish both authors, correcting incomplete discovery metadata.

The study analyzes **100 MIDI arrangements** of jazz standards from songs composed in the 1930s and 1950s. Sonorities around beat locations are related to bass, doubling, added-tone distributions, and psychoacoustic root predictions.

**Abstract, PDF p. 1:**

> “Roots that were theoretically less ambiguous were more often in the bass or (to a lesser extent) doubled.”

**Results, PDF p. 13:**

> “The root of a diminished seventh chord (0369) is often a semitone below one of the tones (2, 5, 8, or L).”

This is relevant to dominant roots underlying diminished upper structures. However, the methodological qualification is crucial:

> “we identified each chord type (e.g., major triad 047) whenever it occurred within a chord, regardless of the chord’s cardinality (number of pitch classes).”

—PDF p. 15.

A diminished subset can therefore occur within a larger sonority whose dominant root actually sounds. The results must not be presented as classification of **root-absent, identical four-note sets**.

**Verdict:** valuable evidence of musical usage and ambiguity in jazz. The measured outcome is **distribution**, not accuracy with which independent listeners or analysts choose a reference label. No exact percentage has been inferred here from plotted distributions.

## 7. Listening evidence: root matching is not harmonic labeling

**Richard Parncutt, Sabrina Sattmann, Andreas Gaich, and Annemarie Seither-Preisler (2019).** *Tone Profiles of Isolated Musical Chords: Psychoacoustic Versus Cognitive Models.* *Music Perception* 36(4), 406–430.  
[DOI](https://doi.org/10.1525/MP.2019.36.4.406) · [Saved primary copy](sources/parncutt-et-al-2019-tone-profiles.pdf)

Forty musicians participate in tasks concerning nine three-chroma chords of octave-complex tones: tone–chord fit, hearing a tone as present, and selecting a matching tone. These response tasks do not operationalize “root” identically.

**Experiment 3, p. 422 / PDF p. 17:**

> “Among chord tones, the most commonly matched chroma corresponded to the music-theoretical root in all cases where it could clearly be defined as the higher tone of a P4 interval.”

That criterion gives clear predictions for seven of the nine chords, excluding diminished and augmented trichords. The abstract also reports that participants more sensitive to missing fundamentals in isolated complex tones were not more sensitive to missing fundamentals in chords.

**Verdict:** actual behavioral evidence for root-like pitch choices, with task-dependent interpretation. But the stimuli are **isolated trichords**, not the requested tetrads in context, and octave-complex tones do not present ordinary instrumental bass voicings. This supplies no four-cue success rate for choosing Am6 over F♯ø7.

## 8. Relative major/minor: distribution helps, but does not uniquely determine key

**David Temperley and Elizabeth West Marvin (2008).** *Pitch-Class Distribution and the Identification of Key.* *Music Perception* 25(3), 193–212.  
[DOI](https://doi.org/10.1525/mp.2008.25.3.193) · [Author-hosted primary PDF](https://davidtemperley.com/wp-content/uploads/2015/11/temperley-marvin.pdf)

Thirty highly trained listeners judge tonic and mode for 60 forty-note random melodies, in timed and untimed conditions. Generation uses tonal pitch-class distributions. The stimuli do not deliberately supply ordinary phrase structure or hold the histogram identical across relative-key alternatives.

**Results, p. 201 / PDF p. 9:**

> “.51 (SE = .03) of the judgments matched the generating key in the untimed experiment and .52 (SE = .03) in the timed experiment.”

> “Overall, the MPK judgments accounted for only 56.1% of the 1800 judgments.”

MPK means the most popular key judgment for each melody. The generating key is not automatically the perceptually correct key: random generation can yield music implying another key, as the authors explicitly recognize (footnote 7, p. 201).

**Conclusion, p. 209:**

> “Our random melodies seem to lack important cues to tonality—presumably, structural cues of some kind—that are present in real tonal music.”

Relative-key disagreements occur in the discussion, but the study does not provide a separately controlled relative-major/minor cue accuracy. **The 51–52% is not a relative-key discrimination rate; 56.1% is not analyst agreement on natural scores.** Pitch-class frequencies contribute information beyond membership in a seven-note collection, without completely determining tonal interpretation.

## 9. Analytical prescriptions and theoretical dependence

### 9.1 Half-diminished voice leading

**Philip Lambert (2020 issue; online 2021).** *Half-Diminished Seventh Chords and Their Contexts.* *Music Analysis* 39(3), 277–313.  
[DOI](https://doi.org/10.1111/musa.12154) · [Saved primary copy](sources/lambert-half-diminished-contexts.pdf)

The inspected early-view PDF is numbered 1–37; locations refer to it. Lambert develops four models based on the outer tones of a seventh: inward wedge, outward wedge, fixed root, and fixed seventh, including movement to major and minor triads.

**PDF p. 4, “Complete Voice-Leading Models”:**

> “the tones of the seventh (B–A) move by contrary motion inward, as in the progression of leading-note seventh chord to tonic”

The discussion contrasts outward motion and common-tone links. On PDF p. 3 Lambert explicitly discusses:

> “the double emploi iiø7 or ivadd6 progressing to a major tonic”

**Implication:** destination and voice leading distinguish uses better than assuming every half-diminished sonority has leading-tone function. But the account can preserve alternative descriptions rather than force a unique chord name.

**Evidence class:** analytical theory and repertoire examples, not a blinded accuracy experiment. Relevant opening theory was read; the whole repertoire inventory was not independently reanalyzed and no table frequencies are used.

### 9.2 Missing roots and double emploi

**Sören Sönksen (2013 issue; online 2014).** *Die Idee des stummen Fundamentes bei Rameau, Kirnberger und Sechter.* *Zeitschrift der Gesellschaft für Musiktheorie* 10(2), 373–387.  
[DOI](https://doi.org/10.31751/730) · [Official primary text](https://www.gmth.de/zeitschrift/artikel/730.aspx)

**§I, discussion of double emploi:**

> “richtet sich nicht nach dem Terzenaufbau der Akkorde, sondern nach deren Fortschreitung.”

Translation: “[It] is governed not by the chords' stacking in thirds, but by their progression.”

Section III discusses the diminished seventh as, in modern terms, a shortened dominant flat ninth, while exposing difficulties with silent fundamental-bass assumptions.

**Evidence class:** historical-theoretical scholarship, not behavioral validation and not direct testimony newly checked against the original historical treatises. It explains why an absent-root analysis is a theoretical commitment, not simply an acoustically observed note. No cue-success percentage was found. The official journal dates correct misleading discovery metadata.

### 9.3 Root models do not necessarily implement every advertised factor

**Karl Traugott Goldbach (2009).** *Modelle der Akkordgrundtonbestimmung.* *Zeitschrift der Gesellschaft für Musiktheorie* 6(2–3), 385–422.  
[DOI](https://doi.org/10.31751/446) · [Official primary text](https://www.gmth.de/zeitschrift/artikel/446.aspx)

Goldbach compares root models on selected jazz/pop progressions and critiques their relation to harmonic interpretation.

**Section “Richard Parncutt”:**

> “Die Stimmführung als vierten Faktor deutet Parncutt nur kurz an, integriert sie aber nicht in sein Modell.”

Translation: “Parncutt only briefly indicates voice leading as a fourth factor, but does not integrate it into his model.”

**Implication:** a list of relevant cues is not evidence that each was implemented and tested. Numerical bass or tonality weights are not necessarily empirical probabilities of correctness. This is critical theoretical comparison on examples, not a large benchmark. Its account of Parncutt is **secondary evidence** about his original models.

### 9.4 Spelling can be an output rather than an independent input

**David Temperley (1997).** *An Algorithm for Harmonic Analysis.* *Music Perception* 15(1), 31–68.  
[Stable record](https://www.jstor.org/stable/40285738) · [Author-hosted primary PDF](https://davidtemperley.com/wp-content/uploads/2015/11/temperley-mp97.pdf)

**Abstract, p. 31:**

> “distinctions are made between different spellings of the same pitch class.”

The algorithm infers a tonal-pitch-class representation and root-labeled spans from pitches in time with metrical information. Its implementation discussion states that score spellings and key signatures are not supplied (p. 66). Spelling is therefore partly an inferred result, not a separately given cue.

The paper illustrates interacting preferences and errors, including diminished-triad difficulties. It labels roots rather than fully separating quality and extension. **No general cue-by-cue correct-decision rate for the user's alternatives was verified.** Illustrative matches to an analysis are not that experiment.

## 10. Practical synthesis: how the cues decide—and when they do not

**This section is the review's synthesis, not an experimentally fitted decision rule.**

| Cue | What it contributes | Why it is not decisive by itself |
|---|---|---|
| **Spelling** | Diatonic identity, interval type, expected tendencies; particularly informative for enharmonically different readings. | Am6/F♯ø7 and B°7/rootless G7(♭9) can retain the same spelling. Written enharmonic identity is not directly audible in an otherwise identical equal-tempered performance. |
| **Bass/register** | Voicing, inversion, salience, and style-specific root expectations. | Inversions, pedals, and independent lines defeat lowest-note-equals-root. Adding an absent root changes the pitch-class set rather than merely its voicing. |
| **Voice leading** | Preparation, common tones, tendency-tone resolution, and distinctions between structural and embellishing events. | Multiple descriptions can predict the same resolution; shared pitch sets alone do not identify individual voice trajectories. |
| **Context/style** | Key, cadential role, root progression, phrase organization, and idiomatic priors. | A context can favor a function without forcing a unique nomenclature; analytical level and theoretical framework still matter. |

“Which cue decides correctly?” needs an explicit target: a particular analyst's label, independent analysts' distribution, listeners' root choices, perceived fit, the written spelling, or the inferred tonal center. These are not interchangeable. Nor is an algorithm's overall accuracy an estimate of its accuracy conditional on encountering an ambiguous chord.

**Human analytical agreement on the exact alternatives:** no verified dedicated study was found here. Listener tone matching and key judgments are not substitutes for such agreement data. The Micchi paper's acceptable alternative readings make the issue explicit.

## 11. Screened leads, access limits, and search scope

The following are **not additional verified positive experiments**:

- **Richard Parncutt (1997), *A Model of the Perceptual Root(s) of a Chord Accounting for Voicing and Prevailing Tonality*, in Marc Leman (ed.), *Music, Gestalt, and Computing*, 181–199, [DOI](https://doi.org/10.1007/BFb0034114).** Bibliographic identity was checked; the original chapter was not recovered and read. Goldbach's account was read. **Original cue-validation passage: not verified.** High-priority follow-up.
- **Richard Parncutt (2024), *The Root of a Chord*, [DOI](https://doi.org/10.7551/mitpress/15050.003.0023).** Scholarly record/abstract located; attempted MIT Press PDF access returned HTTP 403. **Full-text claims and evaluation: unverified.**
- **Nicolas Meeùs, *Transitivité, rections, fonctions tonales. Une approche cognitive de la tonalité.*, [Academia record](https://www.academia.edu/156177/).** French indexed text concerns double emploi and continuation. **Year, original venue, exact page, and an empirical cue test: not verified.**
- **Cathy Cox (2017), *シェンカー理論と調性音楽の分析教育について*, *芸術教育研究* (Tamagawa University departmental publication), [record](https://www.academia.edu/35322521/).** Abstract/indexed passages concern Schenkerian pedagogy and a Schumann analysis with half-diminished harmonies. **Full PDF, pagination, and a cue-accuracy passage: not verified.**
- **Shan Shifeng, *A Study on Structures of Prokofiev's Violin Concerto No. 1*, [record](https://www.academia.edu/29023159/).** A Chinese indexed passage offers four interpretations of one sonority with different roots/omissions. **Year, institution/venue, exact page, and full text: unverified.** Analytical lead, not a measured frequency of correct decisions.
- **David Temperley (2009), *A Unified Probabilistic Model for Polyphonic Music Analysis*, *Journal of New Music Research* 38(1), 3–18, [primary PDF](https://davidtemperley.com/wp-content/uploads/2015/11/temperley-jnmr09.pdf).** Primary abstract inspected; joint meter, harmony, and stream segregation. Detailed evaluation/ablations were not assessed here; no numerical result above is attributed to it.

### Search record

Discovery used Academia scholarly/full-text search, OpenAlex, Crossref metadata checks, official journals, author-hosted archives, arXiv, and citation following. Query families covered identical-pitch-class ambiguity, minor-sixth/half-diminished equivalence, roots and listeners, spelling/bass/context, relative-key identification, double emploi, and missing fundamentals.

Language expansion included German primary scholarship, French theoretical searches, Japanese `和音`/`根音`, and Chinese `和弦`/`根音`. Some searches yielded irrelevant or purely pedagogical material. **Coverage is not equivalent across languages.** General web-search calls repeatedly failed in the first pass; scholarly tools and direct primary-source routes were used instead. **Web search worked in the second pass**, enabling recovery of the 1990 exact-sonority experiment. OpenAlex again rate-limited requests. These limits weaken any claim of comprehensive coverage, especially of regional and recent literature.

Only relevant portions of long works were read. Main findings above are separated from abstracts, indexed passages, unread leads, and inaccessible sources. Micchi Table 6 and Rupprechter Table B.1 were checked visually; other numerical results used are explicit prose statements. No new classifier, corpus reanalysis, or human experiment was performed. Pitch-set checks, the practical synthesis, and the **publication-era repository inspection in §13.3** are explicitly this review's own work, not newly published findings.

## 12. Focused next questions

The first pass identified the following priorities. **The targeted second pass is reported in §13:** the output-vocabulary question is now answered, an exact-sonority listener study has been recovered, and the 1997 chapter remains inaccessible. Remaining gaps should be pursued rather than collecting more generic chord definitions:

1. Recover the event-level GCT confusions and denominator of relevant chords; check whether later work actually tests the proposed bass/transition repair.
2. Audit ambiguity-specific labels and confusion matrices in Micchi's resources and successors. A benchmark must offer both candidate readings before it can evaluate the requested distinction.
3. Recover Parncutt's original voicing/tonality model and distinguish measured validation from chosen model weights.
4. Seek matched-context experiments holding pitch-class content fixed, with explicit competing readings and independent pre-consensus analyst/listener distributions.

An ideal study would report cue effects on the **same ambiguous events**, interactions and cue conflicts, acceptable alternative labels, and held-out piece/style performance. A single global accuracy dominated by unambiguous chords would not answer Q3.

## 13. Targeted second pass: what changed

### 13.1 An exact-sonority listener experiment was found

**Richard Parncutt (1990).** *Pitch properties of chords of octave-spaced tones.* *Speech Transmission Laboratory Quarterly Progress and Status Report* (STL-QPSR) 31(1), 25–36.  
[Institutional primary PDF](https://www.speech.kth.se/qpsr/1990/1990_31_1_025-036.pdf) · [Saved reading copy](sources/parncutt-1990-pitch-properties.pdf).

**Version warning:** a later article with the same title is catalogued as Parncutt (1993), *Contemporary Music Review* 9(1–2), 35–50, [DOI](https://doi.org/10.1080/07494469300640331). The Academia record [112478016](https://www.academia.edu/112478016/Pitch_properties_of_chords_of_octave_spaced_tones) supplies a PDF whose actual cover says **STL-QPSR, 1990**. The report below therefore cites the inspected 1990 version, not unverified 1993 pagination, and does not count the two records as independent experiments.

**Experiment 2 design — pp. 27–28 / PDF pp. 5–6.** Thirty-two people participated; five were excluded because their responses correlated negatively with the presence/absence of chord tones. The retained **27** averaged twelve years of musical practice. Five sonorities, including the half-diminished and fully diminished tetrads, were followed by each of twelve probe pitch classes. Both chords and probes were octave-spaced tones. Participants rated fit from 0 to 3, with instructions to answer 3 if they thought the probe was actually in the chord. The half-diminished stimuli were transposed between trials; the diminished sonority was not, which the author identifies as a possible absolute-pitch influence.

**Exact-match result — p. 28 / PDF p. 6:**

> “In the case of the major-minor tetrad 047Q and the half-diminished tetrad 036Q, there was a further clear peak in the responses at the root (0 and 3 respectively). So 036Q was most often heard as a minor sixth chord (0379).”

Here Q means ten semitones. For the half-diminished set {0,3,6,10}, the favored candidate at 3 yields {0,3,7,9} relative to that candidate: the minor-added-sixth reading. This is the same transpositionally invariant ambiguity as Am6/F♯ø7. Figure 2, p. 29 / PDF p. 7, was inspected visually to check the interpretation; **no exact rating means were estimated from its graph**.

**What is—and is not—measured.** This is directly relevant behavioral evidence that the isolated sonority can favor the minor-sixth root. But participants did **not** choose between the written labels “minor sixth” and “half-diminished seventh.” The phrase “most often heard” is the author's interpretation of averaged probe-fit responses, **not a reported proportion of people choosing one name**. There is no factorial bass, spelling, voice-leading, or tonal-context manipulation. The octave-spaced stimulus deliberately differs from an ordinary register-specific voicing.

**The model is not a cue-accuracy benchmark.** The “Model” section, p. 32 / PDF p. 10, explicitly distinguishes pitch salience for these stimuli from musical chord-root salience. “Modelling of Experimental Data,” p. 34 / PDF p. 12, describes adjusting parameters to optimize fit to these same experimental results. That is fitted model agreement, not held-out prediction of correct ambiguous-chord labels. No values from its parameter tables are used here.

**Change to the first-pass conclusion:** there is more exact human evidence than the initial review located. The narrower finding remains: **no per-cue correct-decision percentage is established**.

### 13.2 A direct context manipulation: expectation can shift categorization in the opposite direction

**Bob McMurray, Joel L. Dennhardt, and Andrew Struck-Marcell (2008).** *Context Effects on Musical Chord Categorization: Different Forms of Top-Down Feedback in Speech and Music?* *Cognitive Science* 32(5), 893–920.  
[DOI](https://doi.org/10.1080/03640210802222021) · [Academia source](https://www.academia.edu/27737721/Context_Effects_on_Musical_Chord_Categorization_Different_Forms_of_Top_Down_Feedback_in_Speech_and_Music) · [Saved author manuscript](sources/mcmurray-et-al-2008-context-effects.pdf).

The PDF and Crossref identify all three authors; the discovery record lists only McMurray. Page locations below use the NIH author manuscript's own pagination, not the final journal page numbers.

**Design — §§2.1 and 3.1, manuscript pp. 9–13.** Experiment 1 uses thirteen music majors; Experiment 2 uses fourteen. Contexts imply major or minor continuations, followed by eleven-step triad continua made by moving the third between minor and major. Thus a given target can be judged under different contexts. Experiment 2 changes timbre to sine waves, removes the additional low-register note, changes voicing, and adds an isolated-target baseline. These changes were not independent factorial manipulations of bass and timbre.

**Verified result — §2.2, manuscript p. 11:**

> “after a major-expecting sequence, category boundaries shifted toward the major end of the continuum, resulting in fewer major responses.”

The expectancy effect is F(1,12) = 17.4, p = .001 in Experiment 1. It replicates in Experiment 2, F(1,13) = 6.3, p = .03 (§3.2, manuscript p. 13). **However**, Experiment 2's planned comparisons against the neutral baseline are weaker: minor versus neutral p = .051, major versus neutral p = .12. These are reported prose statistics, not graph estimates.

**Interpretation and limits.** Context changes categorization, but not by simply expanding the expected category. The authors discuss category contraction and the possibility of a major/not-major response strategy. The result cautions against equating “context affects perception” with “context always improves correct harmonic identification.” These targets are an **acoustic continuum** between parallel major/minor triads, not two conventional readings of an unchanged twelve-tone pitch-class tetrad. Relative keys enter the context design, but the response is chord quality, not relative-key identification. The dependent measure is a category-boundary shift, not a cue-correctness percentage.

### 13.3 Original inspection: the Micchi system cannot directly output both members of the first pair

**This is a repository audit performed for this review, not a published experimental result.** The official paper links [algomus.fr/functional-harmony](https://gitlab.com/algomus.fr/functional-harmony). To avoid silently using a later implementation, the audit inspected the last commit returned by the API before the paper's 12 May 2020 publication date:

- Commit: `1b9b91cc9467f2098cf9c7e7c66e6413e61c0ac0`, dated **5 March 2020**.
- File: [`config.py` at that commit](https://gitlab.com/algomus.fr/functional-harmony/-/blob/1b9b91cc9467f2098cf9c7e7c66e6413e61c0ac0/config.py).
- Output definition: `QUALITY = ['M', 'm', 'd', 'a', 'M7', 'm7', 'D7', 'd7', 'h7', 'Gr+6', 'It+6', 'Fr+6']`.
- The accompanying `utils.py` decodes the quality by indexing that list. `config.py` separately maps triad inversion 1 to the Roman-numeral figure `6`.

**Finding.** Half-diminished seventh is represented (`h7`), but **minor added sixth is not a distinct quality**. Nor is dominant flat ninth a distinct quality. `Gr+6`, `It+6`, and `Fr+6` are augmented-sixth categories, not minor-added-sixth chords; a Roman-numeral `6` for a triad denotes inversion, not an added sixth.

**Consequence.** Its accuracy cannot directly score a choice between Am6 and F♯ø7 as two fully expressible quality labels. A system might interpret one pitch as embellishing a simpler chord, but that is not the same output task. Likewise, distinguishing d7 from a specified rootless dominant flat ninth is not explicitly provided as a pair of quality labels. This is a firmer limitation than merely failing to locate a pair-specific confusion matrix.

**Audit boundary.** No model was trained or run and no annotation frequencies were counted. The commit is a publication-era snapshot, not a claim that its bytes are proven to be the exact training revision for every published model. The current branch was also inspected and differs, which is why the historical snapshot is specified.

### 13.4 Earlier primary model recovered; the 1997 chapter remains unread

**Richard Parncutt (1988).** *Revision of Terhardt's Psychoacoustical Model of the Root(s) of a Musical Chord.* *Music Perception* 6(1), 65–94.  
[Author-hosted primary scan](https://static.uni-graz.at/fileadmin/_Persoenliche_Webseite/parncutt_richard/Pdfs/Pa88_Root.pdf) · [Saved reading copy](sources/parncutt-1988-root-model.pdf).

Relevant opening/model passages and the “Voicing and Context” section were inspected, not the whole paper exhaustively. The scan has two journal pages per PDF page. On p. 89 / PDF p. 13:

> “Context may strongly affect the perceived roots of ambiguous chords whose roots are not clearly defined on a psychoacoustical basis.”

The surrounding discussion uses preceding roots, bass, harmonic rhythm, doubling, and a half-diminished/Tristan example. It explicitly develops contextual interpretation around a pitch-class root model rather than reporting a four-cue classification experiment. Model weights and root-ambiguity measures are **not** per-cue success probabilities. This primary reading strengthens the theoretical account without manufacturing a quantitative answer.

The 1997 chapter remains unverified in full text: the Springer PDF route returned a small HTML response rather than a PDF, and an alternate-host attempt timed out. These attempts do not resolve the first-pass access gap. No claim about its original validation is promoted to verified status.

### 13.5 A later GCT comparison does not establish the proposed repair's accuracy

**Konstantinos Giannos and Emilios Cambouropoulos (2017).** *Chord Encoding and Root-finding in Tonal and Non-Tonal Contexts: Theoretical, Computational and Cognitive Perspectives.* Proceedings of the 10th International Conference of Students of Systematic Musicology (SysMus17), London, 13–15 September; Peter M. C. Harrison, editor. Six-page paper.  
[Academia source](https://www.academia.edu/63705561/Chord_Encoding_and_Root_finding_in_Tonal_and_Non_Tonal_Contexts_Theoretical_Computational_and_Cognitive_Perspectives) · [Saved primary PDF](sources/giannos-cambouropoulos-2017-root-finding.pdf).

Both authors are named in the PDF, correcting incomplete discovery metadata. The abstract explicitly allows a:

> “utilitarian notion of ‘reference tone’ in cases where root ambiguity is strong and cannot be resolved.”

The inspected introduction and conclusion compare representations on selected tonal/non-tonal excerpts; this is **not** a new cue-by-cue listener experiment or an event-level benchmark demonstrating that the 22 earlier half-diminished confusions were fixed. No new accuracy is inferred from its representation tables. This follow-up therefore does not supply the missing repair evaluation; it does not prove that no other follow-up does.

### 13.6 Remaining second-pass limits

Web search was working in this pass, but OpenAlex rate-limited the attempted citation lookup. A further relative-mode lead was located: **B. R. Burnham, E. Long, and J. Zeide, *Pitch direction on the perception of major and minor modes*, *Attention, Perception, & Psychophysics* 83, 399–414 (2021), [DOI](https://doi.org/10.3758/s13414-020-02198-6)**. Bibliographic details beyond the abbreviated author names returned by discovery were not independently established; the PDF route returned HTML rather than a paper. It remains **an unread lead, not a verified accuracy result**, and no experiment statistics from it are used. The GCT event-level error denominator, a dedicated independent-analyst agreement study, and a clean four-cue accuracy experiment on the specified pairs remain unresolved.

## Bottom line

**The second pass adds direct listener evidence for a minor-sixth-root preference in the exact half-diminished sonority, but not a percentage of correct chord-name choices.** Bass and context have measured effects, yet context can shift judgments away from the expected category. The main neural benchmark does not even offer minor-added-sixth as a separate output quality. Spelling and voice leading remain important analytical constraints without verified universal correct-decision percentages for these alternatives. Some readings are different descriptions of the same functional event, so correctness must be defined before it can be counted.
