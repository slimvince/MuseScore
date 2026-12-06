# Question 6: enharmonic modulation, delayed interpretation, and pitch spelling

**Evidence review — 4 December 2026; first and bounded second passes complete**  
Scope: symbolic pitches, score-like MIDI, and written pitch spelling. The nine first-pass PDFs are supplemented by five primary PDFs, including verified proceedings versions of PKSpell and PSE 2024. This review distinguishes candidate search from future-context processing, and functional pivot interpretation from reproduction of a score’s orthography. No model was trained or run, and no new recognition experiment was conducted. The agreed agenda is preserved in §12; second-pass findings and unresolved access limits appear in §14.

**What changed in the second pass:** an explicit diminished-seventh dual-pivot annotation was located in Beethoven Op. 13/I, m. 142; a chord-sequence parser provides a stronger positive example of competing functional analyses; PKSpell’s historical ps13 row was traced to the original **1,164-error** result; and released PSE outputs were audited, revealing numerical discrepancies. PSE’s core implementation remains inaccessible. The accompanying [audit workbook](second-pass-artifact-audit.xlsx) records source pins, counts, options, passage evidence, and limits.

## 1. Answer in brief

**There are methods that defer spelling decisions through search, but the strongest verified evidence concerns note spellings and local keys/scales—not an explicitly evaluated inventory of alternative diminished-seventh or German-sixth pivot interpretations.**

Four particularly relevant approaches are:

1. **Conditionally Independent Voices (CIV), Teodoru–Raphael (2007):** exact full-piece inference over hidden local keys and note-level solfège/spelling states. Later evidence can select an earlier interpretation through dynamic programming and backtracking. This is the clearest older example of genuinely deferred state selection. However, the authors explicitly identify German-sixth and secondary leading-tone situations among its failures.
2. **PSE, Bouquillard–Jacquemard (2024; expanded 2026):** shortest-path search among note spellings, coupled to candidate keys/scales. Importantly, the **2026 extension adds a shortest-path search over whole sequences of bar-level local scales**, rather than merely the earlier local-key grid construction. It therefore offers both within-bar spelling search and a cross-bar contextual search. It still does not expose an explicit Ger+6/V7 or diminished-seventh functional-pivot lattice, and its classical evaluation retains an older grid variant.
3. **Minimum-cut spelling, Wetherfield (2020):** global optimization of interacting spelling choices in a static score. Future notes can affect earlier choices without a fixed sliding window. This is a useful alternative architecture, but the paper explicitly leaves large-corpus accuracy evaluation for future work.
4. **Granroth-Wilding–Steedman’s parser (2014):** competing lexical and parse analyses include four diminished-seventh functional schemas; subsequent chord context can select an earlier interpretation. This is the clearest positive chord-level example found in the second pass. Its input is chord symbols with enharmonically collapsed roots, however—not unspelled individual notes—and its evaluation is not pivot-specific (§14.3).

**PKSpell (2021) supplies the strongest inspected ablation evidence that future context helps:** bidirectional rather than unidirectional processing improves spelling accuracy from **95.10% to 96.50%** on its ASAP validation set. That is not evidence of an explicitly retained set of chord hypotheses or a measured enharmonic-pivot success rate.

**Evaluation is the main gap.** Among these inspected sources, none reports an accuracy with a denominator consisting specifically of diminished-seventh or German-sixth **pivot modulations**. There are direct chord-type error analyses and an unusually revealing enharmonic-orthography stress case, but neither is the requested pivot benchmark. In particular, the often-repeated Haydn Symphony No. 100 example is a **D♭-major → C♯-major notational relabeling**, not a change to a different sounding tonic.

## 2. What exactly has to remain open?

Four different computational claims should not be conflated:

| Claim | What would establish it | What would not establish it |
|---|---|---|
| **Alternative spellings remain available during inference** | Distinct candidate assignments/states, with contextual costs and later selection | Merely outputting probabilities over note names |
| **Future context influences spelling** | Bidirectional processing, look-ahead, whole-sequence inference, or a global objective | A strictly past-only streaming procedure |
| **Earlier spellings can be revised** | Explicit respelling/correction after an initial assignment | Evidence that alternatives were retained before commitment |
| **Alternative chord functions remain available** | Distinct chord/function/key analyses of a pivot, selected or jointly retained using subsequent context | Multiple note spellings, or two functions assigned after spelling was fixed |

For equal-tempered pitch input, the distinction is concrete. The pitch-class collection spelled **B–D–F–A♭** can instead be spelled **G♯–B–D–F**, supporting leading-tone diminished-seventh readings toward C and A respectively. Likewise **A♭–C–E♭–F♯** as Ger+6 in C and **A♭–C–E♭–G♭** as A♭7 toward D♭ share the same pitch classes. These are explanatory examples, not experimental test items from the reviewed papers.

A pivot can also legitimately bear a source-key and destination-key function **without the score printing both spellings**. Consequently, exact score-orthography recovery is not identical to correct harmonic interpretation. Nor does every ambiguous diminished seventh have one uniquely compelled analytical reading. A method may produce a useful dual analysis while disagreeing with an edition’s chosen note names.

Global enharmonic renaming is another issue again: a whole passage in D♭ major and the same passage in C♯ major can have identical equal-tempered pitches. More future MIDI cannot necessarily identify the composer’s editorial preference. An evaluation must say whether it rewards the original spelling, an equivalent global spelling, or both.

## 3. Architectural comparison

“Search” below means optimization over alternatives described in the paper; it does not imply that all alternatives survive indefinitely or are returned to the user.

| Method | Alternatives/context actually represented | How later context can matter | Boundary on the claim |
|---|---|---|---|
| **Granroth-Wilding–Steedman, 2014** | Alternative chord-function lexical categories and chart parses, including diminished-seventh schemas | Later chord context affects full-parse selection; beam search retains competing partial analyses | Chord-symbol input with enharmonically collapsed roots; not a note-spelling model or pivot-specific test |
| **CIV, 2007** | Hidden measure-level keys and note-level altered scale degrees in voices | Exact whole-piece dynamic programming; final backtracking | No explicit Ger+6/diminished-seventh chord states; first-order voice memory |
| **PSE, 2024** | Within-measure spelling paths and multiple candidate global keys; local-key grid | Later notes within a bar, global candidate scoring, subsequent spelling pass | Earlier local-key construction is not an unrestricted cross-bar functional lattice |
| **Expanded PSE, 2026** | Within-bar spelling paths; candidate scales; optimized sequences of local scales | Shortest path over the complete local-scale sequence, followed by spelling refinement | Staged rather than fully joint chord/function inference; classical tests use the older rank grid variant |
| **Minimum cut, 2020** | Enharmonic spelling assignments coupled by interval/proximity costs | Global static-score network connects earlier and later notes | No chord/function inventory or modulation-specific accuracy evaluation |
| **PKSpell, 2021** | Contextual hidden representations; per-note spelling and key-signature outputs | Bidirectional recurrent layers | No demonstrated n-best chord-spelling lattice or explicit pivot hypotheses |
| **ps13 / PS1303** | Tonic-implied spelling scores in a surrounding note window; optional respelling | Explicit following-note window; post-processing can change initial note names | Contextual selection/correction, not maintained chord-function alternatives |
| **Well-Tempered Spelling, 2004** | Separate harmonic/key analysis plus key-invariant spelling classifiers | Features include future pitch evidence and resolution search | Not a joint search retaining alternative pivot analyses |
| **Chew–Chen, 2005** | Candidate note names relative to Spiral Array context | Two-stage spelling/respelling of the current chunk using present and past | Explicitly streaming; does not wait for later chunks to disambiguate an earlier pivot |

## 4. CIV: an explicit older note-spelling search, with unusually relevant failures

**Gabi Teodoru and Christopher Raphael (2007).** *Pitch Spelling with Conditionally Independent Voices.* ISMIR, 201–206.  
[Primary record / DOI](https://doi.org/10.5281/zenodo.1414946) · [Author-hosted PDF](https://music.informatics.indiana.edu/~craphael/papers/cond_indep_voices_final.pdf) · [Saved PDF](sources/teodoru-raphael-2007-civ.pdf)

### Mechanism

Each measure has a hidden key. Each note in each voice has a hidden solfège variable, including chromatic alterations that distinguish, for example, a raised second from a lowered third. The voices are conditionally independent given the key sequence; within a voice, successive note states interact. The model requires **measure boundaries and a partition into voices**, though it is not restricted to four SATB voices.

The inference section is explicit about computing the most likely configuration of **all** hidden key and spelling variables. Its dynamic program retains the best prefixes needed for the relevant separator states, reaches the end of the piece, and backtracks to recover the global solution (§3, PDF pp. 4–5). Thus, it need not irrevocably spell each note from the prefix alone. This is genuine delayed selection, not merely a rhetorical claim that context matters.

Two limits are especially important:

- The hidden key is represented as **12 tonic pitch classes × major/minor**, not distinct C♯-major and D♭-major key states. Its chromatic scale-degree distinctions should not be mistaken for a fully spelled inventory of all enharmonic keys.
- Global inference does not remove the conditional-independence assumptions. The note-to-note voice model has only one-step pitch memory; it does not acquire a chord-level state simply because decoding is global.

### Evaluation and the exact relevant failure evidence

The test corpus contains **216 movements/pieces, 195,972 notes**, by eight Baroque/Classical composers, with approximately equal note totals per composer. Table 1 (PDF p. 5 / printed p. 205) reports an **overall note-spelling error rate of 0.175%**. Haydn’s rate is **0.449%** and Mozart’s **0.322%**. These are all-note rates, not rates on chromatic chords or modulation sites.

The authors tuned parameters by hand on part of the same corpus subsequently used for evaluation: **all five Beethoven movements**, five Haydn quartet movements, and one Mozart concerto movement. This is not a clean held-out test. Baum–Welch training slightly degraded performance relative to the hand-set parameters (§4).

Most directly relevant, the discussion explicitly lists difficulties with **Ger+6 → cadential 6/4 in major; vii°7/V → cadential 6/4 in major; secondary dominants and leading-tone chords more generally; and delayed resolution** (PDF p. 6 / printed p. 206; chord notation normalized here). It then states:

> “Other situations require a deeper notion of the harmonic state than provided by the local key, as in the German augmented sixth chord, which seems nearly impossible to spell correctly without recognizing it as such.”

The authors also explain that a note’s eventual resolution need not be the next note in its voice. An intervening note can defeat the one-step dependency even though the piece is decoded globally. They anticipate problems with arpeggiated figurations that mix voices and note that their corpus contains almost no figurations.

**Assessment:** highly relevant architecture and unusually direct negative evidence on the requested harmonic vocabulary. It does **not** establish reliable enharmonic-pivot interpretation, and the named failure cases are not themselves a stratified test of pivot modulations.

## 5. PSE: distinguish the 2024 method from the expanded 2026 search

### 5.1 Original PSE

**Augustin Bouquillard and Florent Jacquemard (2024).** *Engraving Oriented Joint Estimation of Pitch Spelling and Local and Global Keys.* TENOR-associated manuscript; inspected version **arXiv:2402.10247v1**, 15 February 2024.  
[Version record](https://arxiv.org/abs/2402.10247v1) · [Saved PDF](sources/bouquillard-jacquemard-2024-pse-v1.pdf)

Given pitches and **bar boundaries**, PSE searches for spellings that minimize engraving costs, especially the accidentals actually printed after accounting for key signature and within-bar accidental persistence. A shortest-path procedure avoids enumerating every complete spelling sequence. It maintains spelling-state alternatives within the measure and considers multiple candidate global keys. Estimated local keys then influence a subsequent spelling pass.

This is more than selecting the simplest spelling of each isolated chord. However, the 2024 local-key grid uses cost rankings, distance from the assumed global key, and the preceding local estimate; it should not be described as an arbitrary cross-bar search over competing chord functions.

The procedure also constrains simultaneous notes of the same pitch class to have the same name (§3.2, PDF pp. 4–5). This helps control combinatorics but excludes rare contradictory simultaneous spellings. It does **not** prevent alternative consistent spellings of an entire chord from being explored on different paths.

Table 1 (PDF p. 9) reports, for example:

| Corpus/subset | Notes | PSE spelling accuracy | Deterministic PS13b variant |
|---|---:|---:|---:|
| Bach WTC in ASAP | 55,530 | 99.50% | 98.27% |
| Mozart sonata subset (paper calls it five movements) | 10,043 | 99.11% | 97.30% |
| That subset plus Mozart’s Fantaisie | 13,830 | 97.65% | 95.97% |
| Beethoven: 33 sonata movements | 87,292 | 97.64% | 95.65% |
| Chopin: 13 études | 25,103 | 96.71% | 96.03% |

PS13b is the paper’s deterministic, scale-constrained variant—not simply the original Meredith ps13 implementation. The Mozart rows overlap and must not be added. The table misprints the Fantaisie number as K.745; the text identifies K.475. **Second-pass artifact qualification:** the released sonata manifest lists four movements/eight parts, not five movements; the Fantaisie-inclusive CSV has 327 errors, giving 97.64% rather than the paper’s 97.65%. The table above preserves the paper’s figures; see §14.1. A separately verified [final TENOR 2024 proceedings PDF](sources/bouquillard-jacquemard-2024-pse-proceedings.pdf) is now saved alongside the inspected preprint.

**Enharmonic reference normalization matters.** In §4.3 (PDF p. 8), under specified conditions involving the first-pass candidate keys and the final global estimate, a piece is renamed into the enharmonic rival key before errors are counted. These results are therefore not unconditionally strict recovery of the original written orthography. The original paper also could not evaluate PSE directly on the historical MuseData benchmark because its supplied files lacked the bar-boundary information the procedure needs.

### 5.2 Expanded PSE: a materially stronger cross-bar search

**Augustin Bouquillard and Florent Jacquemard (2026).** *Pitch Spelling Jazz Lead Sheets, Solo Transcriptions, Classical Piano and Monophonic Scores.* Inspected **arXiv:2606.20198v1**, 18 June 2026; treated here as a preprint, not a verified journal version.  
[Version record](https://arxiv.org/abs/2606.20198v1) · [Saved PDF](sources/bouquillard-jacquemard-2026-pse-expanded-v1.pdf)

This version expands the candidate scales from a tonal set to **165 scales across 11 modes** and changes the architecture in a way directly relevant to the question. Its modal stage (§4.1, PDF pp. 13–14) searches for a whole sequence of local scales, balancing:

- per-bar spelling costs;
- distance from a candidate global/starting scale;
- transitions between successive local scales, explicitly termed modulation costs.

For each candidate starting scale, the sequence is computed with a shortest-path algorithm. **Later bars can therefore change the preferred earlier local-scale path.** A subsequent tonal stage chooses global key signature and spelling using the estimated local scales. This remains staged optimization; it is not a joint symbolic analysis of chord roots, functions, pivot roles, voice leading, and notation.

A crucial evaluation qualification appears in §5.3: **the classical-corpus tests use the older “rank” grid variant**, not automatically the new scale-sequence optimization. Do not attribute every published classical percentage to the new cross-bar search. There is no pivot-specific ablation demonstrating how much that architectural change improves enharmonic-modulation handling.

The extended version also adds an optional **external chord-symbol constraint** for jazz data. “Force” genuinely means extracting the notes of supplied chord symbols and constraining their spellings at those positions—not just requiring simultaneous pitch-class consistency. Chord-symbol notes are excluded from the spelling-error count (§§5.3–5.4). Thus this is informed spelling using supplied harmony, not independent recovery of that harmony or evidence of maintaining competing pivot functions.

Selected Table 1 results (PDF p. 19; exact option columns retained):

| Jazz corpus | PKSpell | PSE: 30 scales, no chord symbols, no rewrite | PSE: 30 scales, forced chord symbols, rewrite | PSE: 165 scales, forced chord symbols, no rewrite |
|---|---:|---:|---:|---:|
| Real Book | 96.71% | 97.35% | 98.01% | 97.89% |
| Parker Omnibook | 96.01% | 94.95% | 96.78% | 96.92% |
| FiloBass | 94.73% | 94.68% | 94.68% | 95.23% |

The ordinary Omnibook row is shown, not its additional editorial-restriction row. Restricting the permitted note names to match that edition’s conventions produces a separate result. Increasing the scale inventory does not uniformly improve accuracy, and supplied chord-symbol information makes the compared inputs unequal.

The 2026 classical table also directly reports PKSpell comparisons absent from the original PSE table: for Mozart including the Fantaisie, **PKSpell 99.20% versus PSE 97.65%**; for Beethoven, **97.81% versus 97.64%** (Table 2, PDF p. 20; nondeterministic PSE column). But PKSpell was trained on ASAP, so its appearance here on ASAP material must not be assumed to constitute an independent held-out comparison. The paper itself urges caution over differing inputs and training repertoire. It does not establish a universal winner.

**Assessment:** expanded PSE is a particularly useful current lead for explicit contextual search over spelling and scale alternatives. Neither paper supplies a diminished-seventh/German-sixth pivot denominator, pivot interpretation accuracy, or delay-to-disambiguation measure. The 2024 normalization protocol should not be silently projected onto the 2026 evaluation code without checking it.

## 6. PKSpell: measured benefit from future context, but not explicit chord hypotheses

**Francesco Foscarin, Nicolas Audebert, and Raphaël Fournier-S’Niehotta (2021).** *PKSpell: Data-Driven Pitch Spelling and Key Signature Estimation.* ISMIR; inspected **arXiv:2107.14009v1**, 27 July 2021.  
[Version record](https://arxiv.org/abs/2107.14009v1) · [Saved PDF](sources/foscarin-et-al-2021-pkspell-v1.pdf) · [Code](https://github.com/fosfrancesco/pkspell)

The model takes an onset-ordered note sequence, using pitch class and discretized duration, without requiring voice assignment or bar boundaries. Two bidirectional recurrent layers jointly estimate note spelling and key signature. The outputs include **35 tonal pitch-class spellings** and **15 key signatures**. Key signature is not a major/minor key label and is not a complete local harmonic-function analysis.

Bidirectional computation explicitly gives a note access to later context. However, the inspected description does not demonstrate a maintained beam of alternative whole-chord spellings or functional analyses. Softmax alternatives should not be equated with an n-best pivot lattice.

Its augmentation procedure is particularly revealing about the learning target:

> “Since our goal is to learn an input-output mapping, we cannot accept multiple sequences of tonal-pitch-classes that correspond to the same sequence of pitch-class.”

—§2.2, PDF p. 3.

This refers to choosing training labels for enharmonically ambiguous transpositions, not to a claim that a neural network cannot represent uncertainty. It nevertheless confirms that the evaluated target is a single reference sequence, not a set of admissible pivot analyses.

### Results and ablation

The paper describes removal of two overlaps and training/validation on **220 ASAP scores, split 187/33**. The released training code instead comments one exclusion as overlap and the Mozart Fantaisie exclusion as an incoherent key signature; this provenance difference does not establish the exact split used for the released checkpoint (§14.2). The external MuseData corpus is reported to have no pieces in common with training. Table 1 (PDF p. 6) gives **256 spelling errors, 0.13% error**, over the historical **195,972-note** corpus. PKSpell and the cited ps13 result use temporally perturbed/noisy input, whereas the cited CIV result uses the quantized corpus.

Figure 6, on the **33-piece ASAP validation set**, gives:

| Processing | Spelling accuracy | Key-signature accuracy |
|---|---:|---:|
| Full bidirectional PKSpell | 96.50% | 90.30% |
| Unidirectional variant | 95.10% | 87.10% |
| Difference | **+1.40 percentage points** | **+3.20 percentage points** |

The authors adjust hidden dimensions to keep parameter counts comparable. This is meaningful evidence for the contribution of future context, but the set is also used for model selection, and neither column is restricted to enharmonic pivots.

The error analysis (§3.2, PDF p. 5) identifies **multiple modulations in a short span and abrupt key-signature changes** as difficult. It explicitly says the model fails to detect the Haydn D♭/C♯ change discussed in §8 below. No subgroup rates are supplied for German sixths, diminished sevenths, or pivot locations.

**Baseline discrepancy resolved to its source:** the composer counts match Meredith’s original **PS13S1〈33,25〉 noisy-input row**, totaling **1,164**, not 1,064. The separately verified [final ISMIR 2021 paper](sources/foscarin-et-al-2021-pkspell-proceedings.pdf), Table 1, retains the 1,064 total and inconsistent composer count/rate pairs. This is not merely an arXiv-v1 problem. PKSpell’s own row sums consistently to 256. The original protocol and native PKSpell scoring are not sufficiently aligned to turn this transcription correction into a new fair leaderboard (§14.2).

## 7. Direct error analysis of the requested chord types: Well-Tempered Spelling

**Joshua Stoddard, Christopher Raphael, and Paul Utgoff (2004).** *Well-Tempered Spelling: A Key-Invariant Pitch Spelling Algorithm.* ISMIR, 106–111.  
[Primary record / DOI](https://doi.org/10.5281/zenodo.1414762) · [Saved PDF](sources/stoddard-raphael-utgoff-2004.pdf)

This method uses an independently obtained harmonic/key analysis, then reduces chromatic spelling to key-invariant classification decisions. Its features include past/future pitch-class evidence, key-related features, and a forward resolution search. It is relevant to later contextual information, but not a joint lattice in which alternative spellings and pivot functions remain open together.

Its evaluation covers movements from **15 chamber works**, with train/test assignments at movement level and some works represented on both sides. Training data are pruned for pathological harmonic-parser cases; test data are not. The paper reports **71 errors among 22,593 test notes**. Of the 71, **70 concern 1,395 notes requiring accidentals**. Thus the derived overall accuracy is about **99.69%**, while accuracy on those accidental-requiring notes is about **94.98%**. The authors subsequently identify 26 of the 71 disagreements as ground-truth errors; these should not simply disappear from an unqualified headline percentage.

Table 4 (PDF p. 4) is unusually useful:

- **7 misspelled notes in augmented-sixth chords**;
- **24 misspelled notes in fully diminished seventh chords**: 10 in one spelling category and 14 in another;
- **22 misspelled notes classified as non-chord tones**.

These are **note counts, not numbers of misidentified chords or modulations**. The table gives no denominator for all augmented-sixth or diminished-seventh notes, so it cannot yield a chord-type accuracy.

The discussion and Figures 5–7 (PDF p. 5) directly address Ger+6/dominant-seventh enharmonic equivalence and alternative diminished-seventh spellings. A spelling can express an **expected functional resolution that is not the literal next semitone motion**: Ger+6 may proceed through a cadential 6/4 or to V7. A heuristic looking for the next actual semitone resolution can therefore be misled.

**Assessment:** the best inspected numerical breakdown specifically naming the requested chord families. It establishes a real failure concentration, not a measured success rate for those chords as enharmonic pivots. The paper’s remarks about variable compositional spelling of diminished sevenths also reinforce the need to separate score matching from analytical validity.

## 8. The canonical “enharmonic change” test is not the requested pivot benchmark

**David Meredith and Geraint A. Wiggins (2005).** *Comparing Pitch Spelling Algorithms.* ISMIR, 280–287.  
[Academia source](https://www.academia.edu/326125/Comparing_Pitch_Spelling_Algorithms) · [Saved PDF](sources/meredith-wiggins-2005-comparison.pdf)

**David Meredith (2006).** *The ps13 Pitch Spelling Algorithm.* *Journal of New Music Research* 35(2), 121–159. Inspected copy: 56-page author manuscript, with manuscript pagination.  
[DOI](https://doi.org/10.1080/09298210600834961) · [Author PDF](https://www.titanmusic.com/papers/public/meredith-ps13-jnmr.pdf) · [Saved manuscript](sources/meredith-2006-ps13-author-manuscript.pdf)

### Haydn’s Military Symphony: what is actually tested

The 2005 comparison and the 2006 evaluation-method section identify **only one sudden enharmonic change of this kind** in their 216-movement corpus: **Haydn, Symphony No. 100, fourth movement, bar 166**, where written D♭ major becomes C♯ major. Meredith explicitly states that no change of sounding key is perceived at that point (2006 manuscript, PDF p. 27).

The output is evaluated against both:

1. the original notation with the enharmonic change;
2. a modified reference omitting the change, continuing the earlier enharmonic spelling.

Alternative scores are given when the modified reference produces better results. In the 2005 comparison, approximately **70% of the errors** of the tested half-speed Temperley–Sleator MH/MH2P systems arise from this one notational switch. For MH2P, total corpus accuracy changes from **97.79% to 99.30%** when the alternative reference is used (Table 2, PDF p. 7 / printed p. 286). That is a change in the evaluation target, not a correction learned by the algorithm.

This is strong evidence that orthographic policy can dominate aggregate error counts. It is **not** a benchmark of whether a system hears or analyzes a Ger+6 or diminished seventh as a pivot into a new sounding key. Nor does “only one sudden enharmonic change” mean the corpus contains only one modulation or only one chromatic chord.

### A second reference-assisted choice: whole-movement enharmonic equivalence

The 2006 methodology generates, for each movement and algorithm:

- the original output spelling;
- that spelling transposed up a diminished second;
- that spelling transposed down a diminished second.

It then calculates all three error counts and reports **the smallest** as that algorithm’s result for the movement (manuscript §6, PDF pp. 26–27). This is reference-assisted selection among globally enharmonic outputs—an equivalence-normalized evaluation. It is **not** evidence that ps13 retains three evolving chord hypotheses and uses later musical context to select one.

### Why ps13 still matters to the question

ps13 explicitly uses both preceding and following notes in a context window to estimate tonic-implied spellings. PS1303 adds a post-processing step that can respell notes by an enharmonic diminished-second shift when this better fits their context on the line of fifths (2006 manuscript §8.2, PDF pp. 32–34). These are genuine future-context and retrospective-correction mechanisms, but not a chord-function search.

For orientation, the 2005 Table 2 reports **99.43%** for ps1303, **99.31%** for ps13, and **99.15%** for the selected Chew–Chen reimplementations. Multiple variants and parameter settings were selected using the evaluated corpus: for example, 1,260 Chew–Chen configurations were tried. These are historical development comparisons, not a modern untouched-test leaderboard. They should not be conflated with differently named later ps13 variants or the noisy-input baseline printed by PKSpell.

## 9. Two contrasting mechanisms: global optimization versus streaming respelling

### 9.1 Minimum cut: global spelling assignment without a pivot evaluation

**Benjamin Wetherfield (2020).** *The Minimum Cut Pitch Spelling Algorithm: Simplifications and Developments.* TENOR, 149–157.  
[Primary record / DOI](https://doi.org/10.5281/zenodo.4105958) · [Saved PDF](sources/wetherfield-2020-minimum-cut.pdf) · [Code](https://github.com/bwetherfield/PitchSpellingModel)

The model encodes spelling choices in a weighted network and obtains a globally optimized assignment by minimum cut. Its static-score formulation expressly permits pitches to influence one another “forwards and backwards across the page,” replacing a fixed context window with a network whose influence is damped with distance (§1, PDF p. 1).

This is a valid way to leave an earlier spelling undecided until the entire objective is solved. It need not enumerate a left-to-right beam to exploit future information. However, a globally optimal solution to the chosen interval-cost objective is not automatically a correct harmonic analysis, and the model does not identify alternative chord functions as such.

The inverse/learning demonstration derives weights from spelled pitch collections, including dyads. The conclusion explicitly calls for a large-corpus study to tune hyperparameters, validate heuristics, and compare accuracy (PDF p. 9 / printed p. 157). **No pivot-modulation accuracy is established.**

### 9.2 Chew–Chen: present-and-past context, not future disambiguation

**Elaine Chew and Yun-Ching Chen (2005).** *Real-Time Pitch Spelling Using the Spiral Array.* *Computer Music Journal* 29(2), 61–76. Inspected copy: 29-page author manuscript.  
[DOI](https://doi.org/10.1162/0148926054094378) · [Academia source](https://www.academia.edu/97137435/Real_Time_Pitch_Spelling_Using_the_Spiral_Array) · [Saved manuscript](sources/chew-chen-2005-author-manuscript.pdf)

The algorithm chooses candidate spellings relative to a contextual center of effect in the Spiral Array. Its two-phase procedure first spells the current chunk from prior context and then respells **that current chunk** using current/recent and cumulative context (manuscript PDF pp. 16–18).

The paper explicitly restricts real-time input to **present and past** information (PDF p. 4). Its respelling stage should therefore not be described as retaining an earlier pivot until several future chunks reveal its destination. This distinction is useful precisely because the procedure does revise spelling, but not in the future-dependent sense requested here.

Selected Beethoven and contemporary examples demonstrate the original method; the large-corpus 99.15% figure in §8 belongs to the independent Meredith–Wiggins reimplementation and tuning, not to an original pivot-specific experiment.

## 10. What has actually been evaluated?

| Evidence | Directly supports | Does not establish |
|---|---|---|
| CIV: 0.175% overall note error | Strong aggregate spelling on a largely non-figurated historical corpus, with in-corpus tuning | Accuracy of Ger+6/diminished-seventh pivots or unambiguous recovery of spelled key names |
| Stoddard et al.: 7 augmented-sixth and 24 diminished-seventh note errors | Direct errors in the relevant chord families | Chord-type accuracy without denominators; pivot-modulation accuracy |
| PKSpell: 95.10% → 96.50% bidirectionality ablation | Aggregate advantage from future context on the selected validation set | Explicit hypothesis retention, pivot decisions, or a modulation-only gain |
| Haydn bar 166; 97.79% → 99.30% MH2P under alternate reference | Sensitivity to local orthographic renaming and ground-truth policy | Success at discovering a new sounding key through a pivot |
| PSE spelling tables | Score-spelling performance under specified candidates, inputs, and evaluation policies | Validated local-key boundaries or pivot functions |
| Expanded PSE with supplied chord symbols | Benefits/limits of constraining spelling with known harmony | Independent chord recognition or fair comparison with systems denied those symbols |
| Minimum-cut formulation | A global context-sensitive optimization mechanism | Empirically established modulation accuracy |

The following targets therefore require separate scores: **note spelling; exact whole-chord spelling; harmonic function; pivot dual interpretation; destination key; modulation boundary; and exact original orthography versus admissible enharmonic equivalence**. A high all-note percentage cannot be substituted for any of the others.

## 11. First-pass access record, superseded where noted by §14

This section preserves the initial light access check. The second pass inspected repository contents and final proceedings versions; its source pins and narrower remaining limits supersede the corresponding entries below.

All nine first-pass PDFs were successfully opened and their relevant method/evaluation sections inspected. Numerical table claims above were checked against page images and column-preserving layouts, rather than flattened running text. Author-manuscript PDF page numbers are explicitly distinguished from published pagination.

A light access check, not a reproducibility audit, found:

| Resource | Access observed | Boundary |
|---|---|---|
| [PKSpell code](https://github.com/fosfrancesco/pkspell) | Public GitHub repository; MIT license metadata | Checkpoints, environment, exact split identities, and inference were not tested |
| [PSE jazz evaluation outputs](https://github.com/florento/PSjazzEval) | Public GitHub repository; MIT license metadata | Public repository presence does not prove a separate license for every underlying score or transcription |
| [PSE classical evaluation outputs](https://github.com/florento/PSEval) | Public GitHub repository; no license detected in repository API metadata | File contents, reference normalization, and table regeneration remain unaudited |
| [PSE implementation](https://gitlab.inria.fr/pse/pse) | Host returned a maintenance page at this check | The code was not inspected or built; this is not evidence that it is permanently unavailable |
| [Minimum-cut code](https://github.com/bwetherfield/PitchSpellingModel) | Public GitHub repository; no license detected in repository API metadata | Paper/implementation correspondence and runnable state were not checked |

The first-pass PKSpell, original PSE, and expanded PSE PDFs are explicitly versioned preprints. The second pass additionally retrieved and inspected final proceedings PDFs for PKSpell 2021 and PSE 2024. The expanded 2026 manuscript remains a preprint, not a verified journal publication. The CIV DOI resolves to version record **1414946**, rather than simply reusing a neighboring/concept identifier from a secondary citation.

Discovery combined Academia searches with primary-source citation following, author-hosted PDFs, conference/repository records, and arXiv version records. This is a targeted first-pass review, not a systematic claim that no other method anywhere represents alternative enharmonic functions.

## 12. Agreed bounded second pass — completed search, with access-limited items open

The following was the agreed agenda. Results are in §14; inaccessible implementation details, some protocol choices, and missing passage metadata remain explicitly unresolved rather than silently counted as verified.

1. **Audit the 2026 PSE implementation and evaluation artifacts.** Confirm exactly which corpora/options use whole-sequence scale search versus the rank grid; whether equal-cost spelling paths survive; when local-scale alternatives are collapsed; how the 2026 scripts handle global enharmonic equivalence; and whether the reported outputs identify concrete pivot passages. Keep forced-chord and unconstrained runs separate.
2. **Trace the historical Haydn protocol across actual released inputs and outputs.** Reconcile strict-original and alternate-reference scoring, the 2006 whole-movement three-way equivalence normalization, and PKSpell’s noisy-input baseline. Resolve the PKSpell v1 ps13 row against the cited original result/final proceedings table rather than guessing a correction. This can establish what an “enharmonic error” meant in each comparison without running a new model.
3. **Follow the explicit CIV/Stoddard failures into chord-aware models.** Seek primary examples where competing Ger+6/V7 or diminished-seventh functions remain distinct during inference, including joint harmonic/key models and parsing approaches. Require an actual state definition or worked inference, not just an augmented-sixth label in the output vocabulary. Models operating on already fixed note names belong in a separate category.
4. **Locate existing passage-level ground truth before proposing a benchmark.** For any available German-sixth/diminished-seventh pivot annotations, verify score edition, voice realization, source/destination key, whether both functions are admissible, and the location of disambiguating evidence. Published annotated examples can support a passage inventory; they do not by themselves supply a representative success-rate denominator.

If a later experiment is commissioned, the minimal protocol should distinguish **pivot versus non-pivot occurrences of the same chord types**, include delayed resolutions and cadential 6/4 intermediaries, score strict and equivalence-normalized orthography separately, and measure whether the correct interpretation remains available before resolution. A latency/look-ahead measure and whole-chord exact match would answer the present question more directly than another all-note percentage. This is a proposed protocol, **not work performed in this review**.

## 13. Bottom line

**For alternative functional interpretations:** start with Granroth-Wilding–Steedman’s chord-sequence parser, while respecting its chord-symbol input. **For alternative spellings from unspelled pitches:** use CIV and expanded PSE as the strongest inspected state-search leads; minimum cut supplies a different global-assignment formulation. **For measured benefit from later context:** use the PKSpell bidirectionality ablation. **For direct evidence on German-sixth and diminished-seventh difficulties:** use Stoddard et al.’s breakdown and CIV’s discussion.

There is now a verified **annotated diminished-seventh pivot passage**, but still no inspected method evaluation with a pivot-specific success-rate denominator. Do not conflate the existence of that ground truth, a parser’s functional ambiguity resolution, and demonstrated recovery of enharmonic pivots from MIDI.

## 14. Bounded second-pass results

### 14.1 PSE: released artifacts audited; implementation boundary retained

**What was inspected.** The workbook pins [PSEval](https://github.com/florento/PSEval/tree/39a8e646cf964aa0f4b9f87c0d91a28943174818) at `39a8e646…` and [PSjazzEval](https://github.com/florento/PSjazzEval/tree/b6a559e8bd2719c3279ed0e81554b5cdbab0da03) at `b6a559e8…`. Their latest pinned commits are February and March 2025, respectively: they are released artifacts predating the expanded 2026 paper, not a newly reproduced 2026 experiment.

The jazz repository contains **16 inspected PSE run directories**: four Real Book, eight Omnibook, and four FiloBass. Their **1,392 piece-run rows** all sum to the released per-run note/error totals. Real Book runs each contain 200 pieces/20,931 evaluated notes; Omnibook 50/22,698; FiloBass 48/53,463. Repeated runs use the same pieces, so these rows are not 1,392 distinct works.

The run READMEs explicitly call `grid=ps.pse.Grid_Exhaustive`, with 30 or 165 candidate scales. They distinguish `csflag=0` (ignore chord symbols) from `csflag=2` (force their spellings). The eight Omnibook runs additionally separate ordinary spelling from an editorial restriction excluding C♭, B♯, F♭, E♯ and double accidentals. These caller configurations corroborate the intended exhaustive-grid mode; **a caller name does not independently verify the internal dynamic program or its tie retention**. The paper remains the primary source for the claim that classical results use the older rank grid.

Each inspected jazz export supplies before/after-rewrite errors. Some directories also contain `grid.csv`, `table1.csv`, `table2.csv`, and annotated score exports with one chosen local-scale label per bar. These are useful diagnostics, but not an exported n-best functional-pivot lattice. The inventory yielded no pivot-specific ground-truth denominator.

**Numerical reconciliation.** Comparing all 32 corresponding jazz accuracy entries against the 2026 Table 1 gives 30 matches at the printed two-decimal precision and two disagreements:

| Configuration | Released counts and accuracy | Paper | Finding |
|---|---|---|---|
| Real Book, 165 scales, no chord symbols, before rewrite; run `20250327-1247` | 683 errors/20,931 notes → **96.74%** | **96.24%** | Material **0.50 percentage-point** difference; not rounding |
| Omnibook, 165 scales, ordinary spelling, no chord symbols, after rewrite; `20250326-1254` | 1,160/22,698 → **94.89%** | **94.88%** | Small discrepancy, not an exact table regeneration |

The released Mozart sonata manifest contains **four movements/eight parts**: Sonata 8/I and Sonata 12/I–III, rather than the paper’s five-movement description. Adding the Fantaisie gives ten parts and 13,830 notes. Its summary contains **327 errors**, hence **97.64%**, whereas both the original reported row and expanded paper print **97.65%**. These are artifact/paper differences, not claims that a fresh run would necessarily reproduce either number. The historical Mozart README also records skipped key-change cases and failed score exports; it is not a complete successful passage-level audit trail.

**What remains inaccessible.** The PSE GitLab project, raw beta README, and API still return a maintenance page rather than implementation source. The anonymous `PSE-DB4D` source endpoint returns `410 repository_expired`; the `PSE-D30` endpoint returns `404 repo_not_found`. PSEval’s current `scripts/README.md` points back to the unavailable core repository. Consequently, this pass **cannot source-verify equal-cost branch retention, the precise point of alternative collapse, or current 2026 enharmonic-normalization code**. Older notes about adding an enharmonic candidate do not settle those questions. No PSE build or inference was attempted.

### 14.2 Historical Haydn/ps13 versus PKSpell: what is resolved

**The final PKSpell table does not repair the baseline.** The [proceedings record](https://doi.org/10.5281/zenodo.5624435) supplies the final eight-page paper, pp. 197–204. Its Table 1 (PDF p. 6 / printed p. 202) repeats the same eight ps13 composer counts as the preprint. They match Meredith 2006, **Table 11, PDF p. 47**, specifically **PS13S1 with Kpre=33, Kpost=25 on noisy corpus C′**:

`42 + 345 + 11 + 68 + 220 + 282 + 82 + 114 = 1,164`.

The original reports **99.41% accuracy** on 195,972 notes, consistent with those counts. PKSpell instead prints a total of **1,064**, while printing 0.59% error, which is compatible with 1,164 after rounding. Some composer rates are independently wrong: Mozart’s 282 errors out of 24,494 notes imply approximately **1.15%**, not the printed **0.23%**. The workbook records every original denominator, count and recalculated rate. This identifies a specific historical row; it must not be mixed with PS13S1〈10,42〉 or the later complete-ps13 row.

**The actual reference archives were compared.** The [original data page](https://www.titanmusic.com/data.php) links [quantized](https://www.titanmusic.com/data/dphil/opnd-m.zip) and [noisy](https://www.titanmusic.com/data/dphil/opnd-m-noisy.zip) OPNDV archives. Both contain **216 files and 195,972 note events**. Every paired file has the same stored pitch-name/voice sequence. In particular, `haydndoversyms-10004m.opnd-m` has **6,384 notes** in both archives, with **zero pitch-name/voice differences**. Its timing values differ; the noisy archive has not removed or respelled the Haydn orthographic switch. Across the whole movement there are 245 C♯ and 72 D♭ events; these are an inventory, **not a pivot denominator**. OPNDV supplies no explicit measure fields, so this audit does not manufacture a mapping from its onset units to m. 166.

**Three distinct evaluation decisions must remain separate:**

1. Meredith’s reference-assisted choice among an output and its whole-movement ±diminished-second renamings.
2. The separate Haydn alternative reference suppressing the local D♭/C♯ switch.
3. Whether the actual system input is quantized or temporally perturbed.

The historical 1,164 result belongs to the original paper’s evaluation framework. It is not simply a raw strict-reference output file discovered in PKSpell’s repository.

**Native PKSpell code was statically inspected.** At [commit `477e6687…`](https://github.com/fosfrancesco/pkspell/tree/477e6687a7114f1991492e73f5c66edcb6241899), `download_dataset.py` requests the noisy archive; its HTTPS equivalent was reachable even though the code uses HTTP. `prepare_dataset.py` reads the written OPNDV note names, sorts by onset, and converts accepted spellings without a special Haydn respelling. The inspected `models/inference.py` path compares predicted and reference labels directly; it does not implement the historical three-way global renaming or alternate Haydn target. This is a code-path observation, not a checkpoint rerun or a guarantee about every private experiment used in the paper.

There is also a smaller provenance discrepancy: `train.py` removes Bach BWV 865 as an overlap, then removes Mozart K. 475 with the comment **“because of incoherent key signature”**. The paper describes two overlap removals. This does not by itself identify the exact training membership of the released weights, but it should prevent treating the paper’s rationale as independently code-confirmed. The released PSE Real Book PKSpell-evaluation notebook compares reference and predicted pitch steps and skips tied continuations; this is another evaluation path, not proof that every historical scoring convention was unified.

**Resolved:** which original ps13 row was copied, its correct count, the persistence of the error in the final paper, and the absence of Haydn pitch respelling in the distributed clean/noisy input pair. **Unresolved:** whether CIV’s quoted result used the alternative Haydn target and precisely how every historical author implemented reference normalization. Therefore no new “corrected” percentage-error-reduction leaderboard is claimed.

### 14.3 Chord-aware ambiguity: a positive parser result and two important exclusions

#### Granroth-Wilding–Steedman (2014): genuine competing functional analyses

**Mark Granroth-Wilding and Mark Steedman.** *A Robust Parser-Interpreter for Jazz Chord Sequences.* *Journal of New Music Research* **43(4)**, 355–374. [DOI](https://doi.org/10.1080/09298215.2014.910532) · [Saved author version](sources/granroth-wilding-steedman-2014-parser-author-version.pdf). The saved copy has a repository cover: PDF page numbers are one greater than the internal manuscript pagination.

This is a stronger answer to the chord-function part of Q6 than another note-spelling method. The input supplies chord roots and chord types, with **enharmonically equivalent roots collapsed**. The grammar supplies alternative syntactic/semantic categories; parsing determines a tonal-space interpretation. The authors explicitly write that enharmonic disambiguation “is part of the analysis performed during parsing” and can be inferred from the logical form of a full parse (§6.1, PDF pp. 11–13).

Figure 14 (PDF p. 13 / internal p. 12) gives four diminished-seventh lexical schemas, **Dim-♭VII, Dim-V, Dim-III, and Dim-♭II**, applicable to a diminished input chord. Thus alternatives are not merely probabilities over four independently named notes: they are distinct functional interpretations within candidate parses. The discussion relates the equivalent D°7/F°7/A♭°7/B°7 sonority to a dominant interpretation leading toward C. This is analytical disambiguation despite the input’s enharmonic root collapse—not recovery of four literal written note names.

The chart parser retains competing partial analyses under a **beam per chart node**, ranks complete parses, and returns a best full interpretation. Its adaptive supertagging can add lower-probability lexical categories when an initial set fails to parse (§§7.2–7.3). Later chord context can therefore determine an earlier role, but beam pruning can also discard the eventual correct analysis. It is not exact unpruned retention of every interpretation, nor does it output all acceptable pivot readings by default.

Evaluation uses **76 annotated jazz sequences, about 3,000 chords**, with one principal annotator and some problematic/ambiguous cases excluded. The ten-fold evaluation is explicitly described as closer to development testing because earlier modeling decisions had used the dataset. Table 1 (PDF p. 19 / internal p. 18) reports tonal-space-path **F scores** of **80.98** for HMMPATH, **90.50** for PCCG, and **91.46** for supertagging plus PCCG. These are not note-spelling percentages, whole-chord exact match, or pivot-specific accuracy. No German-sixth/dominant-seventh pivot test or pivot-class denominator was verified.

**Verdict:** the strongest positive follow-up found for **retaining competing diminished-seventh functions**; not an end-to-end solution from unspelled MIDI and not evidence that enharmonic pivot recognition is solved.

#### Temperley (2000): the ambiguity is explicit; the solution is not implemented there

**David Temperley.** *The Line of Fifths.* *Music Analysis* **19(3)**, 289–319. [DOI](https://doi.org/10.1111/1468-2249.00122) · [Saved PDF](sources/temperley-2000-line-of-fifths.pdf).

Section 3 (PDF p. 13 / printed p. 301) distinguishes **diachronic ambiguity**, in which an initial interpretation is revised after subsequent events, from persistent **synchronic ambiguity**. The diminished-seventh example initially suggests G minor with E♭ but later requires an E-minor interpretation with D♯. Crucially, Temperley says the model does **not adequately handle this case**: its past-oriented center of gravity is not influenced by subsequent events. A future-sensitive modification is suggested but expressly not pursued. Cite this as a clear statement of the problem and a model limitation, not as a completed pivot-retention algorithm.

#### Fixed representation boundaries: Raphael–Stoddard and McLeod–Rohrmeier

**Christopher Raphael and Josh Stoddard (2003).** *Harmonic Analysis with Probabilistic Graphical Models.* ISMIR. [DOI](https://doi.org/10.5281/zenodo.1415574) · [Saved PDF](sources/raphael-stoddard-2003-probabilistic-harmony.pdf). Its joint key/mode/harmonic-function inference is relevant structurally, but PDF p. 2 explicitly states: **“since MIDI does not use enharmonic spellings, we do not model them.”** Its hidden harmonic alternatives must not be described as retained enharmonic spellings. This is a different model from CIV.

The [McLeod–Rohrmeier 2021 modular system already inspected for Q5](../keyboard-dense-textures/sources/mcleod-rohrmeier-2021-modular-system.pdf) searches alternatives over segmentation, chords and keys using a beam. However, its input pitches are **already spelled**. Its fully diminished quality is relevant to harmonic interpretation, but the listed chord-quality inventory has no separate augmented-sixth class. It therefore belongs under **alternative harmonic interpretations of fixed spelling**, not alternative spellings retained from unspelled input.

### 14.4 Passage-level ground truth: one verified dual pivot, one candidate, one near-miss

#### Verified: Beethoven, Sonata Op. 13, first movement, m. 142

The pinned [When-in-Rome annotation](https://github.com/MarkGotham/When-in-Rome/blob/1c61fe41b8c2910296d7d2bcbf6476c7c1f2fe35/Corpus/Piano_Sonatas/Beethoven,_Ludwig_van/Op013(Pathetique)/1/analysis.txt) credits **Mark Gotham, after Tsung-Ping Chen and Li Su’s BPS dataset**. Its literal label is:

`m142 viio7 || g: viio42`

The preceding explicit context is **e minor** (m. 135); the destination is **g minor**, with V7 at m. 143 and i64 at m. 147. At m. 142, beat 1 in 2/2, the two functions analytically imply **D♯–F♯–A–C** and **F♯–A–C–E♭**. These are the two analytical realizations of an enharmonically equivalent diminished seventh, not a claim that both spellings appear simultaneously in the printed edition. The [RomanText syntax guide](https://github.com/MarkGotham/When-in-Rome/blob/1c61fe41b8c2910296d7d2bcbf6476c7c1f2fe35/syntax.md) explicitly defines **`||` as a pivot separator**; `=` in these files denotes measure repetition, not a second harmonic reading.

An independent [DCML Beethoven harmony file](https://github.com/DCMLab/beethoven_piano_sonatas/blob/ea7181bff88abc8713257234f7ec4033178c57a9/harmonies/08-1.harmonies.tsv) identifies the same printed measure as **`mn=142`**, internally **`mc=145`**, with `v.#viio2` and chord type `o7`; its alternative-label field is empty. This supports the **destination-context reading**, not independent confirmation of both WiR functions. Failing to distinguish `mn` from `mc` would shift the passage by three bars.

The corresponding [note table](https://github.com/DCMLab/beethoven_piano_sonatas/blob/ea7181bff88abc8713257234f7ec4033178c57a9/notes/08-1.notes.tsv) gives E♭3 at onset 0; A3–C4–F♯4–F♯5 at 1/4; then A3–C4 with G octaves at 1/2 and A octaves at 3/4. This is an **unfolded/ornamented realization**, not four required pitch classes all attacked together. The workbook preserves the actual staff/voice/event rows.

**Remaining metadata limits:** the repository provides a machine-readable score and general source metadata, but this inspection did not establish a precise printed edition. The annotation locates a pivot retrospectively; it does not label the earliest event at which a listener/model could disambiguate it. Those are missing fields, not reasons to reject the explicit dual-pivot evidence. WiR-derived material and inherited BPS content have source-dependent terms; the independent DCML material is CC BY-NC-SA 4.0. Do not treat underlying scores and all conversions as one uniformly licensed dataset.

#### Candidate only: Chopin, Mazurka Op. 33 No. 4, mm. 61–63

The [WiR analysis credited to “Dmitri Tymoczko and his computer”](https://github.com/MarkGotham/When-in-Rome/blob/1c61fe41b8c2910296d7d2bcbf6476c7c1f2fe35/Corpus/Keyboard_Other/Chopin,_Fr%C3%A9d%C3%A9ric/Mazurkas/BI115-4/analysis_DT.txt) includes `m61 b3 Ger7`, then `m62 V7 b2 bb: Ger7 b3 i64`, followed by `m63 b: V7`. It contains the relevant succession of labels but **no explicit `||` dual-pivot annotation at this site**.

The [DCML concordance](https://github.com/DCMLab/chopin_mazurkas/blob/5931135e614985023b96de2a291c74b7ef90b287/harmonies/BI115-4op33-4.harmonies.tsv) also differs analytically: at m. 62’s opening it labels **I**, not the WiR analysis’s V7, before Ger7/v and cadential 6/4 of v. This passage requires score-level adjudication of chord identity, spelling and analytical segmentation. It is a useful **candidate**, not a verified same-sonority Ger+6↔V7 dual-pivot test item. The exact printed edition was not established.

#### Near-miss: Mozart K. 475, textbook example 19-12

The pinned [DDMAL file](https://github.com/DDMAL/key_modulation_dataset/blob/6602ae6a607edcbdf6384ee1899d2c414bf981b9/kostka-payne/ex19-12.krn) identifies **Kostka–Payne–Almén, Mozart Fantasia K. 475, mm. 6–16, simplified**. The excerpt’s first bars label D♭:V7, I64, E♭ minor:vii°7/V, I64, then B:I. Its changing key/chord labels and diminished seventh do **not** annotate a single sonority with both enharmonic functions. It is not automatic pivot ground truth, and its simplified texture must not be passed off as the complete original score.

The bounded annotation search included 86 Beethoven sonata `analysis.txt` files and 36 Chopin `analysis_DT.txt` files, plus the textbook cross-check. It was not an exhaustive search of every annotated repertoire. **The positive result is one concrete dual diminished-seventh pivot; no equally verified Ger+6↔V7 dual-pivot annotation was established in this pass.**

### 14.5 What this pass closes—and what it does not

The requested follow-up now supplies **a stronger functional-search precedent, an actual dual-pivot annotation, a source-resolved historical baseline discrepancy, and a version-pinned arithmetic audit of released PSE outputs**. None required running a recognition model.

Still open are PSE’s inaccessible internal retention/normalization details, CIV’s precise alternate-reference policy, a source-adjudicated German-sixth dual pivot, the Beethoven passage’s exact printed edition, and event-level disambiguation timing. These are the specific remaining evidential gaps. A representative pivot benchmark and a new model comparison were neither commissioned nor performed.
