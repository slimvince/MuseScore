# Question 8 — second-pass audit

**Completed 4 December 2026.** Companion to the [consolidated review](question-8-evidence.md), especially §10. This pass targeted the missing **same-model joint meter–harmony versus estimated-meter-fixed cascade** comparison. It did not run a recognition model, compile historical code, train a system, or reconstruct unpublished experiments.

## 1. Verdict and changes

**The central gap remains open in the inspected evidence.** The most consequential addition is positive evidence for the *cascade*: Degani et al. (2017) improve audio chord recognition using already estimated beat/bar positions. Masada–Bunescu (2019) show that metrical features help a symbolic harmonic model, while a separate estimated-versus-notated accent substitution has almost no effect in their coarse-accent HMPerceptron condition. Neither is a direct joint-versus-cascade test.

The implementation audit independently confirms that Melisma 2 really does search coupled meter/root states, but also confirms that a controlled cascade comparison is not a ready-made command-line mode. The recent SheetSage2 release inspected here implements grammar-constrained greedy AR generation; it does not supply an inspected, matched Prober-versus-AR inference-only switch.

## 2. Discovery and stopping boundary

- Repeated focused Academia full-text/semantic searches for joint meter/harmony, cascade controls, and the piano-notation application; irrelevant semantic matches were discarded.
- Forward-citation title screening through OpenAlex for Temperley (2009), **W2150319510**, and Papadopoulos–Peeters (2011), **W2170678332**. The queries returned **94 and 74 records**, respectively, with `per-page=100`; these are overlapping discovery lists, not 168 independent eligible studies or full texts read. Citation counts and returned-list counts differ; neither is treated as an exhaustive bibliography.
- Targeted primary retrieval for the strongest new leads: notation application, meter-conditioned cascade, symbolic metrical-feature/source controls, Markov-logic multiscale harmony, and a literal joint-versus-sequential rhythm comparison.
- Static source inspection of author-released Melisma 2, the chord semi-CRF repository linked from the 2019 paper, and the pinned SheetSage2 release. Only source/configuration/benchmark text was downloaded for the neural release, **not model weights**.
- Stopped after resolving these five primary-paper leads and three implementation checks. Long theses and every downstream transcription paper were not exhaustively inspected. OpenAlex’s citation coverage is incomplete, particularly for recent work; targeted web discovery supplements rather than fixes that limitation.

## 3. Primary-study disposition

| Lead | Primary location checked | What the comparison really tests | Disposition for Q8 |
|---|---|---|---|
| Cogliati, Temperley & Duan 2016 | §§3.2 and 4, PDF pp. 3–6 | Whole notation system using joint TRCs versus Finale, GarageBand and MuseScore; five theory doctoral students, 19 performed excerpts | Downstream usefulness; no coupling ablation and no identified matched cascade |
| Degani et al. 2017 | §§III–V; Table I, PDF p. 4 | Chord HMM with/without fixed estimated beat/bar information; separately with/without a two-stage **chord** decoder | Positive cascade evidence; “two-stage” is not alternating meter/harmony inference |
| Masada & Bunescu 2019 | §6.1, PDF pp. 7–8; Table 5, p. 8 | Metrical-feature ablation in semi-CRF; separately estimated-versus-notated accent inputs to HMPerceptron | Positive metrical-feature evidence; no jointly inferred meter variable |
| Papadopoulos & Tzanetakis 2017 | Tables II–III and §§IV.C.1–4, PDF pp. 11–13 | Joint chords/local keys with temporal and structural predicates supplied as evidence | “Multiscale” does not mean jointly inferred meter; excluded as a direct comparison |
| Böck & Davies 2020 | §2.1, PDF p. 3; §3.4/Table 3, p. 6 | Joint beat/downbeat decoding versus beats first, downbeats second | A real analogous decoding comparison, but **no harmonic-label output**; excluded as direct meter–harmony evidence |

### Numerical provenance and interpretation

**Degani Table I, PDF p. 4 (image inspected):** basic HMM **.751**; HMM+B **.763**; HMM+2S **.763**; HMM+B+2S **.773**. Thus the fixed-meter increment is **+1.2 pp** with the basic decoder and **+1.0 pp** with the two-stage decoder. The combined gain over the basic system is **+2.2 pp**, not wholly a meter effect. Scores use the MusOOEvaluator `Mirex2010` major/minor mapping. The 176-song Beatles pool is split 60% training / 40% evaluation; these are **not** all-176 held-out test scores. The paper separately says transition-on-meter probabilities were estimated on 50% of the dataset; its relation to the 60/40 partition is not fully specified. The paper calls the improvement significant but does not provide an identified inferential test, confidence interval, or repeated-split uncertainty for Table I. Do not equate this with demonstrated statistical significance or rank its .773 against other papers’ scores.

**Masada–Bunescu Table 5, PDF p. 8 (image/layout inspected):** with/without accent features: event accuracy **83.6/77.7%**; segment F1 **77.6/71.2%**. One random BaCh fold set is used for this ablation; do not substitute the main experiment’s repeated-fold estimates. Meter is a supplied feature. The separate source substitution is reported in §6.1, p. 7 prose: HMPerceptron estimated/notated-accent event accuracy **79.8/79.8%**, segment F1 **70.2/70.3%**; the authors report no significant difference. This latter result concerns coarse binary accent information and should not be generalized to rich metrical hierarchy or expressive performances. Segment F1 here requires correct boundaries **and label**, unlike Papadopoulos–Peeters’s boundary-tolerance F-measure.

**Böck–Davies Table 3, PDF p. 6 (image/layout inspected):** a useful safeguard against repeating a misleading summary is that Beatles downbeat F1 actually favors joint decoding (**.837 vs .829**), whereas Beatles **CMLt** favors sequential (**.748 vs .742**). The article’s prose calls Beatles an exception, but that exception is metric-specific. In any case, these are rhythm-only results and cannot establish a harmonic benefit.

Cogliati et al.’s evaluation protocol and significance statements are described in prose. No unverified median was read from its boxplots; its scores are not recast as meter accuracy or chord accuracy.

## 4. Implementation audit: Melisma 2

**Author page:** https://davidtemperley.com/melisma-v2/  
**Linked archive:** http://davidtemperley.com/wp-content/uploads/2018/09/polyph.zip  
**Downloaded archive:** 53,905 bytes, directory `polyph9-release/`.  
**SHA-256:** `9dadc258dba50a0ea209a2663ce5e8caf4d4017f0271e78657a96bba8ceff6ab`.

This fingerprints the author-hosted release retrieved for this audit; it does **not** prove byte identity with the exact binary used in the 2009 experiments.

| Source anchor, original line numbering | Static observation | Consequence |
|---|---|---|
| `main.c:26–42, 59–74` | CLI parses `-p` and `-v`; parameter-file reader call is commented out. Input loop accepts only four-field `Note` records and skips other record types | Passing `Beat` lines does not impose a meter; `-p` is not an active ablation facility in this release |
| `main.c:77–121` | `create_streams()` precedes meter/root span creation and DP; upper-level processing follows traceback | Confirms staged approximation, not simultaneous optimization of every structure |
| `metharm.c:549–650` | Tactus spans loop over 12 roots; subdivision candidates accumulate root-conditioned pitch scores | Confirms genuine meter/root interaction in local candidate scoring |
| `metharm.c:743–800` | Candidate pruning includes root-specific pitch-class validity tests | Removing only one harmonic prior would not reliably remove every harmonic influence |
| `metharm.c:917–1013` | DP retains root and lower-meter-division indices, searches preceding durations and roots, and stores joint backpointers | Confirms coupled structured decoding rather than a fixed-meter harmonic pass |
| `globals.c:27–85` | Tactus priors, harmonic pitch profile, anchoring penalties, and metrical-level harmonic-change parameters are distinct | A fair decoupling requires auditing several interacting factors and the pruning, not a single coefficient |

**Feasibility verdict:** the historical controlled test is technically approachable, but it requires a new, validated experimental implementation. One must define an independent meter estimator, hold streams/preprocessing fixed, constrain the same harmonic scoring to its meter, and compare with the existing coupled search. Taking the meter from the joint result and freezing it would leak harmonic evidence into the supposed independent cascade. A flat harmonic profile alone is also not the required comparison.

## 5. Implementation audit: symbolic semi-CRF

**Repository:** https://github.com/kristenmasada/chord_recognition_semi_crf  
**Pinned commit:** `ecad6f7aa3b3ee772b8142d44c10c14a3ade79e3`.

- `musicxml_parser/musicxml_parser.py:67,78,89` writes Music21’s `beatStrength` as event/note accent values.
- `src/cr/Event.java:16,23–27,34–37` stores and reads accent as an input attribute.
- `src/cr/WordWeakSemiCRFFeatureManager.java` exposes an `ACCENT` argument and multiple accent-weighted feature families.

This independently supports the **observed-meter-feature** classification. Importantly, the repository README describes the earlier ISMIR semi-CRF and running BaCh on the original ten folds. The current tree is **not by itself a complete manifest proving reconstruction of all 2019 experiments**, their random fold sets, and every dataset. Neither the original program nor its ablations were run here.

## 6. Implementation audit: SheetSage2

**Repository/revision:** https://huggingface.co/m-a-p/SheetSage2/tree/b83c3d79a6d98bcffaf8f9ed112c90aa887887bc  
**Pinned revision:** `b83c3d79a6d98bcffaf8f9ed112c90aa887887bc`.

- `generation_sheetsage2.py:188–213` decodes from audio memory and preceding tokens, applies a grammar mask, then chooses `masked_logits.argmax(dim=-1)`.
- `pipeline_sheetsage2.py:91–127` invokes constrained generation on audio windows, optionally conditioned on an overlap prefix; its `paper` preset sets inference behavior but is not a teacher/cascade ablation mode.
- The repository file listing and inspected source describe an AR inference package. **No Prober checkpoint or six-stage teacher-decoder implementation was identified in this inspected release.** That is a release-specific finding, not a claim that none exists elsewhere or privately.
- No model weights or gated parent encoder were fetched. Source accessibility does not establish that all model assets or training data can be obtained without access conditions.

**Verdict:** the release corroborates greedy unified generation. It does not turn the teacher/student comparison into a matched same-architecture, same-data experiment.

## 7. Saved primary sources added in this pass

- [cogliati-et-al-2016.pdf](sources/cogliati-et-al-2016.pdf) — *Transcribing Human Piano Performances into Music Notation*. Andrea Cogliati, David Temperley, Zhiyao Duan. ISMIR 2016, 758–764. DOI: [10.5281/zenodo.1416465](https://doi.org/10.5281/zenodo.1416465). Retrieved from the [author-lab mirror](https://labsites.rochester.edu/air/publications/cogliati2016transcribing.pdf).
- [degani-et-al-2017.pdf](sources/degani-et-al-2017.pdf) — *Audio Chord Estimation Based on Meter Modeling and Two-Stage Decoding*. Alessio Degani, Marco Dalai, Riccardo Leonardi, Pierangelo Migliorati. ISPA 2017, 65–69. DOI: [10.1109/ISPA.2017.8073570](https://doi.org/10.1109/ISPA.2017.8073570). [Institutional postprint](https://iris.unibs.it/bitstream/11379/501660/1/DDLM-ISPA17_post-print.pdf).
- [masada-bunescu-2019.pdf](sources/masada-bunescu-2019.pdf) — *Chord Recognition in Symbolic Music: A Segmental CRF Model, Segment-Level Features, and Comparative Evaluations on Classical and Popular Music*. Kristen Masada, Razvan Bunescu. TISMIR 2(1), 1–13. DOI: [10.5334/tismir.18](https://doi.org/10.5334/tismir.18). Publisher PDF; title-page citation has a first-initial typo, while the author block gives Kristen Masada.
- [papadopoulos-tzanetakis-2017.pdf](sources/papadopoulos-tzanetakis-2017.pdf) — *Models for Music Analysis From a Markov Logic Networks Perspective*. Hélène Papadopoulos, George Tzanetakis. IEEE/ACM TASLP 25(1), 19–34. DOI: [10.1109/TASLP.2016.2614351](https://doi.org/10.1109/TASLP.2016.2614351). [HAL author manuscript](https://hal.science/hal-01742729v1/file/PapTza2017.pdf), including cover page.
- [bock-davies-2020.pdf](sources/bock-davies-2020.pdf) — *Deconstruct, Analyse, Reconstruct: How to improve Tempo, Beat, and Downbeat Estimation*. Sebastian Böck, Matthew E. P. Davies. ISMIR 2020, 574–582. [Conference PDF](https://program.ismir2020.net/static/final_papers/223.pdf). Included to document a close but out-of-scope joint/sequential comparison, not as meter–harmony evidence.
