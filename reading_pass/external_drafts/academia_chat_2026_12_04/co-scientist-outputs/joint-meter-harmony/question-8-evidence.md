# Question 8: inferring meter and harmony together

**Evidence review — 4 December 2026; bounded second pass complete**  
Question: evaluations of joint meter–harmony inference, in the tradition of Temperley and Sleator’s preference rules, compared with estimating meter first and harmony second.

**Scope and method.** This is a focused primary-source review, not an exhaustive systematic review or a new model benchmark. Thirteen primary PDFs are saved below. Numerical table results were checked against the original page images; page references refer to these saved PDFs, counting repository cover sheets. The second pass adds forward-citation screening, five follow-up papers, and static implementation checks (§10 and the [second-pass audit](question-8-second-pass-audit.md)). No recognition model was trained or run.

## 1. Answer in brief

**Joint meter–harmony inference has credible empirical support, especially for chord segmentation, but the inspected literature does not establish that it consistently outperforms a matched meter-first, harmony-second cascade.** Most comparisons answer a different question: whether metrical coupling helps compared with no such coupling, or whether a new joint model approaches an older harmonic analyzer supplied with correct meter.

The decisive findings are:

- **Temperley–Sleator (1999) did not implement simultaneous meter–harmony optimization.** They described a sequential dependency and a possible harmonic-feedback pass, explicitly saying that an efficient joint solution had not yet been found.
- **Temperley (2004) tested harmonic feedback into meter estimation.** Overall metrical scores changed from **.931 to .923** on quantized inputs and **.908 to .909** on performed inputs: no overall improvement of practical consequence on those small test sets.
- **Temperley (2009) genuinely coupled meter and chord-root inference**, after a separate stream-segregation stage. Root accuracy was **78.7%**, versus **80.8%** for Melisma supplied with **correct score meter**. This is an important feasibility result, but not a comparison with an inferred-meter cascade.
- **Papadopoulos–Peeters (2011) provide particularly useful audio ablations.** With automatically estimated tatums, metrical coupling increased chord-label accuracy from **71.2% to 72.8%** and chord-boundary F-measure from **48.2% to 62.0%**. Beat/tatum timing nevertheless remained an upstream input.
- **SheetSage2 (2026 preprint)** compares a rhythm-first structured teacher with a unified autoregressive student. The student improves both beat and downbeat benchmarks, but chord major/minor scores improve on only one of three datasets. Architecture, training data, and distillation change too; this is not an inference-only ablation.

**Second-pass addition:** Degani et al. (2017) demonstrate a **meter-first cascade** gaining **+1.2 percentage points** in chord recognition from fixed estimated beat/bar information. Masada–Bunescu (2019) separately show substantial benefits from metrical features without inferring meter jointly. Thus, a gain over “no meter” is demonstrably not unique to joint decoding; see §10.

**Best-supported conclusion:** allowing harmonic and metrical hypotheses to constrain one another can help, particularly with harmonic boundaries and bar phase. **The stronger claim—joint inference is generally better than fixing estimated meter before harmony—remains unverified by a clean, matched comparison in the sources inspected here.** This is a bounded evidence gap, not a claim that no such comparison exists anywhere.

## 2. What counts as “joint”?

Let `x` denote observations, `m` metrical structure, and `h` harmony. Four designs must not be conflated:

| Design | Decisions | What it establishes |
|---|---|---|
| Meter-first cascade | Estimate `m` from `x`; fix it; estimate `h` given `x,m` | Harmony cannot repair the selected meter |
| Feedback / alternating analysis | Estimate preliminary harmony, revise meter, then possibly revise harmony | Information flows both ways, but not necessarily through a joint objective or global search |
| Coupled structured decoding | Search over compatible `(m,h)` configurations under one score or probability model | Harmonic evidence can affect the metrical choice during decoding |
| Multitask / unified neural prediction | Shared representations or one serialized output sequence | Potential cross-task dependence; not automatically a coupled structured search or an evaluation of its benefit |

A schematic joint decision is `argmax_(m,h) P(m,h | x)`. That is different from choosing the best meter first and then the best harmony conditional on that choice. It is also different from summing over metrical uncertainty before choosing harmony. A modern autoregressive model defines a distribution over a unified sequence, but greedy generation is not an exact global joint maximization and does not revise already emitted tokens.

**The target variables matter.** Beat times/tactus, downbeat phase, time signature, and a multilevel metrical hierarchy are different tasks. Likewise, chord roots, chord quality/inversion, and functional Roman-numeral analyses are different harmonic targets. None of the evaluations below establishes an advantage for joint inference of a full metrical hierarchy and complete Roman-numeral analyses.

## 3. Evidence map: what was actually compared?

| Study | Joint or interacting variables | Actual comparator | Matched joint vs inferred-meter cascade? |
|---|---|---|---|
| Temperley–Sleator 1999 | Preference-rule meter and roots; proposed feedback | Musical examples | **No:** joint optimization explicitly not implemented |
| Temperley 2004 | Harmonic feedback into a metrical analyzer | Default metrical analyzer | **No:** direct feedback test, not joint decoding |
| Temperley 2009 | Meter and roots; streams fixed first | Older metrical analyzer; older harmonic analyzer with oracle meter | **No:** different models and oracle-meter harmonic control |
| Papadopoulos–Peeters 2008 | Chords and bar position on supplied beat/tatum grid | No metrical coupling; manually known downbeats | **No:** useful precursor, selected correctly tracked inputs |
| Mauch–Dixon 2010 | Bar position, chords, bass, key on estimated beats | DBN variants disabling context nodes | **No:** metrical coupling vs no metrical coupling |
| Papadopoulos–Peeters 2011 | Chords and bar position, with predominant-meter alternatives | No metrical coupling; independent downbeat estimator | **No:** no control fixing independently predicted downbeats before chord decoding |
| Cogliati–Temperley–Duan 2016 | Joint meter/root analysis used for piano notation | Three complete notation programs, judged by humans | **No:** downstream whole-system comparison |
| Degani et al. 2017 | Chords conditioned on previously estimated beat/bar positions | Chord HMM without metrical conditioning; separate chord-decoder variant | **No:** positive evidence for a cascade, without a matched joint condition |
| Masada–Bunescu 2019 | Chord segmentation/labels with supplied accents | Accent-feature removal; separate accent-source substitution | **No:** meter is an input, not a jointly inferred variable |
| Beat-U 2025 | Shared multiscale beat/downbeat/chord/structure representation | Separate task-specific systems | **No:** no matched coupling/cascade ablation found |
| SheetSage2 2026 | Unified AR rhythm/harmony/melody/form sequence | Rhythm-first structured teacher | **System-level comparison, yes; controlled inference-only comparison, no** |

## 4. The preference-rule tradition: the original proposal and its feedback test

### Temperley and Sleator (1999)

*Modeling Meter and Harmony: A Preference-Rule Approach.* Computer Music Journal 23(1), 10–27. DOI: [10.1162/014892699559616](https://doi.org/10.1162/014892699559616). [Saved PDF](sources/temperley-sleator-1999.pdf).

The system takes note pitches and onset/offset times and applies metrical and harmonic preference rules. The basic harmonic analyzer requires a metrical analysis. The article recognizes the circularity: harmony depends on meter, while changes of harmony can mark strong beats.

The crucial qualification occurs on **PDF p. 16, printed p. 25**:

> “One solution would be to compute everything at once, optimizing over both the metrical and harmonic rules, but we have not yet found an efficient way of doing this.”

The proposed practical alternative is a feedback procedure: obtain provisional harmony, use harmonic changes to encourage strong metrical positions, and analyze harmony again. A Schumann example illustrates its value. **That example is not a controlled corpus evaluation of joint decoding against a cascade.** The paper is the conceptual starting point, not the empirical proof of joint superiority.

### Temperley (2004)

*An Evaluation System for Metrical Models.* Computer Music Journal 28(3), 28–44. DOI: [10.1162/0148926041790621](https://doi.org/10.1162/0148926041790621). [Saved PDF](sources/temperley-2004.pdf).

This is the important counterweight to positive demonstrations. A harmony analysis is fed back into a modified meter program with a preference for strong beats at harmonic changes. Table 2 reports:

| Kostka–Payne test material | Default overall metrical score | With harmonic factor | Difference |
|---|---:|---:|---:|
| Quantized, 46 excerpts | .931 | .923 | −.008 |
| Performed, 19 excerpts | .908 | .909 | +.001 |

**Source:** Table 2, **PDF p. 14**; procedure and interpretation on pp. 13–15. These are the article’s note-address-based metrical scores, **not** beat F1 or chord accuracy.

The harmonic factor improves some metrical levels and worsens others. The author cautions about corpus size and the desirability of a larger held-out evaluation; differences of about one percentage point on this corpus should not be treated as convincing. **Feedback is musically plausible, but these results do not support a general overall meter gain.** Nor does this experiment measure whether a genuinely joint optimizer would do better.

## 5. Genuine symbolic coupling: Temperley (2009)

*A Unified Probabilistic Model for Polyphonic Music Analysis.* Journal of New Music Research 38(1), 3–18. DOI: [10.1080/09298210902928495](https://doi.org/10.1080/09298210902928495). [Saved PDF](sources/temperley-2009.pdf).

### What is joint—and what is staged

The generative model relates meter, harmony, and streams. The implemented analysis is approximate and staged:

1. Infer streams with a neutral provisional metrical/harmonic setting; fix those streams.
2. Use dynamic programming over **tactus–root combinations** to infer chord roots and metrical levels 0–2 together.
3. Add the higher metrical level in a subsequent pass, with root revision.

Thus there is **real meter–root coupling**, not merely chord decoding on an externally fixed beat grid. But it is not exact simultaneous inference of all stream, meter, and harmony variables. The harmonic target is roots rather than complete Roman-numeral labels. Method details are on **PDF pp. 7–10**.

### Evaluation and comparator fairness

| Outcome | Melisma | Probabilistic model |
|---|---:|---:|
| Correct tactus length, 46 quantized excerpts | 32/46, **69.6%** | 37/46, **80.4%** |
| Correct tactus length, 19 performed excerpts | 14/19, **73.7%** | 14/19, **73.7%** |
| Correct harmonic root, percentage of total time | **80.8%** | **78.7%** |

**Sources:** Table 2, **PDF p. 10**, and Table 3 plus comparator discussion, **PDF p. 11**. Correct tactus length means agreement within 10% of the reference average period; it is not full metrical-hierarchy accuracy.

The harmonic comparison’s asymmetry is decisive: **Melisma receives the correct meter from the score; the probabilistic model must infer meter.** Near-oracle-baseline root performance is encouraging, but it neither proves nor disproves an advantage over a cascade using *estimated* meter. The metrical comparison also changes the model, rather than switching jointness on and off within one model.

The Beethoven example in Figure 6 shows the joint model avoiding a phase error made by the older analyzer. It illustrates the intended mechanism, but it is not an estimate of the corpus-wide causal contribution of harmonic coupling. The performed-input results also warn against assuming that quantized-score gains transfer to expressive timing.

## 6. Audio: clearer ablations, but beat timing usually comes first

### Mauch and Dixon (2010)

*Simultaneous Estimation of Chords and Musical Context From Audio.* IEEE Transactions on Audio, Speech, and Language Processing 18(6), 1280–1289. DOI: [10.1109/TASL.2009.2032947](https://doi.org/10.1109/TASL.2009.2032947). [Saved PDF](sources/mauch-dixon-2010.pdf).

A dynamic Bayesian network couples metric position, chord, bass, and key. **An automatic beat tracker runs first**, supplying beat-synchronous chroma. The metrical variable is principally **position in a four-beat bar**, with allowances for irregularities—not a freely inferred multilevel hierarchy or unrestricted meter type. See **PDF pp. 3–4**.

The staged ablation is useful: `plain` disables meter, bass, and key; `M` adds metric position; `MB` adds bass; `MBK` adds key. The plain model already includes chord-duration modeling, so it is not an unsmoothed framewise straw man.

| Full-vocabulary model variant | Chord-label MIREX score ↑ | Segmentation divergence ↓ |
|---|---:|---:|
| plain | .654 | .186 |
| M | .662 | .176 |
| MB | .704 | .167 |
| MBK | .709 | .166 |

**Sources:** Tables I–II, **PDF p. 8**, 176 songs. The model’s full vocabulary contains 109 chord classes, but this headline MIREX labeling evaluation uses a coarser major/minor interpretation; it is not exact 109-class accuracy.

The isolated meter addition yields **+0.8 percentage points** in the label score. The paper reports significant improvements for the successive full-vocabulary labeling additions using its Friedman/Tukey–Kramer procedure at 95%, and significant segmentation improvements for plain→M and M→MB. **The full .654→.709 gain must not be attributed to meter:** bass and key are also added.

This supports latent bar-position coupling relative to disabling that coupling. It does **not** test whether first predicting bar phase independently, then fixing it in the otherwise identical chord model, would be equally effective.

### Papadopoulos and Peeters (2011)

*Joint Estimation of Chords and Downbeats From an Audio Signal.* IEEE Transactions on Audio, Speech, and Language Processing 19(1), 138–152. DOI: [10.1109/TASL.2010.2045236](https://doi.org/10.1109/TASL.2010.2045236). [Saved author manuscript](sources/papadopoulos-peeters-2011.pdf).

An HMM jointly represents chord and position in the bar. Alternative transition structures favor predominant 3/4 or 4/4, while allowing some irregular bars and meter changes. Beat/tatum locations still come from an earlier stage. The main evaluation retains 162 Beatles songs after exclusions for complex or ambiguous metrical annotations. Harmony is reduced to 24 major/minor triads.

The useful contrast is **NM** (no metrical coupling) versus **WM** (with metrical coupling). Both still use beat/tatum-synchronous observations.

| Outcome, automatically estimated tatums | NM | WM | Absolute change |
|---|---:|---:|---:|
| Chord-label accuracy | 71.2% | 72.8% | **+1.6 pp** |
| Chord-boundary F-measure | 48.2% | 62.0% | **+13.8 pp** |

**Sources:** Table II, **PDF p. 10**, and Table VI, **PDF p. 14**, column EB–TAT. Label-accuracy improvements are reported as significant by paired-sample t-tests at 5% across the tested front ends. The boundary-matching tolerance is 30% of the minimum interbeat gap. The published ± values are across-song standard deviations, not confidence intervals.

**This is the clearest result here for harmonic segmentation:** the boundary improvement is much larger than the label-accuracy improvement. But chord-boundary F-measure and Mauch–Dixon’s segmentation divergence are different measures and must not be pooled or directly ranked.

The paper also evaluates the other direction. With estimated tatums, its downbeat F-measure is **.79**, versus **.72** for an independent M.E.P. Davies-based downbeat estimator using the same beat tracker. On songs with perfect beat tracking, the independent estimator is better (**.90 vs .86**); on imperfectly tracked songs, the joint approach is better (**.64 vs .32**). See **Table V, PDF p. 12**. This indicates conditional rather than universal benefit. The methods also differ beyond coupling, and the independent comparator assumes known time signature.

**The missing comparison remains:** the authors do not take those independently estimated downbeats, freeze them, and rerun the otherwise identical chord decoder. Consequently, the paper demonstrates useful interaction, not a clean victory over a matched meter-first harmonic cascade. Also, the frequently encountered **89%** figure belongs to a downbeat condition with annotated tactus, **not** chord-recognition accuracy.

### The 2008 precursor

Papadopoulos–Peeters’s ICASSP paper, *Simultaneous estimation of chord progression and downbeats from an audio file*, DOI [10.1109/ICASSP.2008.4517561](https://doi.org/10.1109/ICASSP.2008.4517561), already used joint chord/bar-position states. [Saved PDF](sources/papadopoulos-peeters-2008.pdf).

Its 66-song Beatles evaluation selected songs with correctly tracked tactus and constant 4/4. It compares absent metrical coupling, jointly inferred downbeats, and manually supplied downbeats. That is useful as a developmental precursor, but the 2011 evaluation is more informative about imperfect front ends and variable meter. Its simple downbeat-phase chance baseline must not be mistaken for a strong independent meter-first system.

## 7. Recent neural work: distinguish shared learning from the decoding comparison

### Beat-U (2025): multitask evidence, not a matched pipeline test

Zhao, Nishiyama, Sumi, Fujishima, and Maezawa. *Beat-U: Multi-Task Music Understanding with Hierarchical Timescales.* ISMIR late-breaking/demo extended abstract. [Saved PDF](sources/zhao-et-al-2025-beat-u.pdf) · [Original PDF](https://futuremirex.com/portal/wp-content/uploads/2025/audio-beat-tracking/BeatU.pdf).

A U-shaped Transformer shares multiscale representations across beats, downbeats, chords, and structural boundaries. The paper reports competitive results on an internal, predominantly J-Pop corpus, while recognizing weaker generalization to more diverse genres. **No matched joint-versus-cascade or shared-versus-independent training ablation was identified in this short paper.** Improvements over separate published systems do not isolate the value of meter–harmony interaction. It should be classified as multitask representation learning, not counted as direct evidence for coupled structured decoding.

### SheetSage2 (2026): a real cascade/unified comparison, with important confounds

Jiang, Yuan, Pan, Xue, Guo, Xia, and LeCun. *SheetSage2: Coherent Lead-Sheet Transcription with Synthetic Supervision.* **arXiv:2610.05336v1, 4 October 2026; preprint.** [Primary record](https://arxiv.org/abs/2610.05336v1) · [Saved PDF](sources/jiang-et-al-2026-sheetsage2-v1.pdf).

The **Prober** shares acoustic representations but uses explicitly sequential structured decoding: tempo anchor → pulses/local tempo → downbeats/meter → key/structure → chords → melody. Each stage fixes decisions constraining later stages. Despite joint rhythm substeps and multitask training, this is **not joint meter–harmony decoding**.

The **AR student** generates rhythm, meter, harmony, melody, and form as a unified event sequence, conditioning on audio and preceding events. It can model cross-task dependencies, but uses greedy, grammar-constrained generation rather than global joint search or iterative repair. See §§2.1–2.5 and Appendix C.5.

| Benchmark and metric (%) | Prober: staged decoding | AR: unified sequence | AR − Prober |
|---|---:|---:|---:|
| GTZAN beat F1 | 82.93 | 86.27 | +3.34 |
| osu2017 beat F1 | 92.28 | 93.01 | +0.73 |
| GTZAN downbeat F1 | 78.74 | 80.45 | +1.71 |
| osu2017 downbeat F1 | 92.79 | 92.90 | +0.11 |
| osu2017 chord maj/min | 90.43 | 90.08 | −0.35 |
| Chords1217 chord maj/min | 84.29 | 83.81 | −0.48 |
| JAAH chord maj/min | 62.94 | 64.50 | +1.56 |

**Source:** Table 2, **PDF p. 7**. Beat/downbeat F1 uses 70-ms tolerance and macro-averaging; chord scores are duration-weighted major/minor recall. Differences above are arithmetic differences of point estimates, not established significant effects.

This is relevant system-level evidence: a unified sequence model can improve rhythm while largely preserving the teacher’s chord performance, with a gain on the jazz dataset. **It does not show uniform harmonic superiority.** More importantly, the student is trained on teacher-generated pseudo-labels, with a different architecture and training corpus. Distillation, data, and model changes are confounded with decoding design.

The paper’s rhythm-decoder ablation compares rhythm decoding schemes; it is **not** a meter–harmony coupling ablation. The authors also explicitly limit the system to predominantly steady-beat popular-music lead sheets, rather than expressive classical polyphony. It therefore cannot settle the original symbolic preference-rule question.

## 8. Synthesis: what can safely be claimed?

### Supported by the inspected evidence

1. **The circular dependency is real and implementable.** Temperley’s tactus–root search and the audio chord/bar-position models make harmonic evidence available to metrical decisions.
2. **The strongest isolated benefits concern boundaries and local metrical organization.** Papadopoulos–Peeters’s segmentation result is more striking than its chord-label improvement; Mauch–Dixon finds a smaller but significant meter-only increment.
3. **Benefits are conditional.** Harmonic feedback can redistribute metrical errors without improving the overall score; independent downbeat estimation can win when the beat grid is already correct; unified neural decoding need not improve every harmonic benchmark.
4. **Joint bar-phase/chord decoding is often embedded inside a larger cascade.** A fixed beat front end prevents harmony from correcting all upstream timing errors. “Simultaneous” does not imply joint inference from raw audio to a complete hierarchy.

### Not established

- A general accuracy advantage over a **same-model, predicted-meter-fixed cascade**.
- That benefits arise from jointness rather than different duration models, bass/key information, architectures, training data, or supervision.
- Improved **complete Roman-numeral analysis**, especially for expressive classical performances.
- A single transferable effect size across root accuracy, chord labeling, chord-boundary scores, tactus length, and downbeat F1.

### The decisive experiment still needed

Use the same observations, chord vocabulary, model parameters, duration priors, and evaluation split, and compare:

1. **Cascade:** estimate meter independently; freeze it; infer harmony.
2. **Feedback:** allow a specified harmonic-feedback pass under a comparable computational budget.
3. **Joint:** decode meter and harmony together under the same coupled model.
4. **Oracle meter:** provide reference meter as a diagnostic ceiling, not the primary cascade baseline.
5. **Coupling disabled:** retain temporal smoothing but remove cross-task factors.

Report both metrical and harmonic outcomes, separating beat timing, bar phase, meter type, root/quality/inversion, and segmentation. For audio, distinguish fixed-grid experiments from experiments permitting beat revision. Stratify by beat-tracking correctness, harmonic rhythm, syncopation, expressive timing, and meter changes; use held-out tuning and paired uncertainty estimates. This would distinguish gains from useful interaction, relief from upstream errors, and merely stronger component models.

## 9. Reading order and source inventory

For the closest answer to the question, read **Temperley 2009 → Papadopoulos–Peeters 2011 → Temperley 2004**. Add Mauch–Dixon for a clean sequence of context-node ablations, the 1999 paper for the historical qualification, and SheetSage2 for a recent but confounded cascade/unified comparison.

The eight first-pass originals are saved unchanged:

- [Temperley–Sleator 1999](sources/temperley-sleator-1999.pdf): original preference rules and explicit limitation of joint optimization.
- [Temperley 2004](sources/temperley-2004.pdf): direct harmonic-feedback evaluation, including the near-null overall result.
- [Temperley 2009](sources/temperley-2009.pdf): coupled symbolic meter/root search and oracle-meter baseline caveat.
- [Papadopoulos–Peeters 2008](sources/papadopoulos-peeters-2008.pdf): early joint chord/downbeat HMM under selected front-end conditions.
- [Mauch–Dixon 2010](sources/mauch-dixon-2010.pdf): joint musical-context DBN and node ablations.
- [Papadopoulos–Peeters 2011](sources/papadopoulos-peeters-2011.pdf): larger chord/downbeat evaluation, segmentation gains, and independent downbeat comparator. Repository cover sheet adds one PDF page.
- [Zhao et al. 2025](sources/zhao-et-al-2025-beat-u.pdf): recent multitask architecture, without a matched cascade ablation.
- [Jiang et al. 2026, v1](sources/jiang-et-al-2026-sheetsage2-v1.pdf): preprint comparing staged teacher and unified autoregressive student.

The second pass adds five unchanged originals:

- [Cogliati–Temperley–Duan 2016](sources/cogliati-et-al-2016.pdf): human evaluation of a notation system using coupled meter/root analysis.
- [Degani et al. 2017](sources/degani-et-al-2017.pdf): fixed estimated-meter conditioning and a separate two-stage chord decoder.
- [Masada–Bunescu 2019](sources/masada-bunescu-2019.pdf): symbolic metrical-feature ablation and accent-source substitution.
- [Papadopoulos–Tzanetakis 2017](sources/papadopoulos-tzanetakis-2017.pdf): multiscale harmony model with metrical predicates supplied as evidence.
- [Böck–Davies 2020](sources/bock-davies-2020.pdf): genuine joint/sequential rhythm comparison, retained as an explicitly out-of-scope control.

**Search boundary.** Discovery combined Academia searches with author, repository, conference, and arXiv sources. This review prioritizes papers whose methods and evaluations could be inspected directly. Later uses of harmonic features in beat tracking, or joint beat/downbeat tracking without a harmonic output, are not automatically evidence for joint meter–harmony inference. No claim is made that every relevant thesis, implementation, or later application has been exhausted.

## 10. Second iteration: cascade evidence and implementation audit

**What changed:** the search now includes positive tests of metrical conditioning in a cascade, an explicit symbolic metrical-feature ablation, a later application of Temperley’s joint model, and source-code verification. **What did not change:** no inspected source supplies the decisive same-model comparison in which meter is estimated independently and then fixed for harmony versus decoded jointly with harmony. Full retrieval details, exclusions, code revisions, line anchors, and caveats are in the [audit](question-8-second-pass-audit.md).

### 10.1 A meter-first system can obtain the same kind of metrical benefit

**Degani, Dalai, Leonardi, and Migliorati (2017)**, *Audio Chord Estimation Based on Meter Modeling and Two-Stage Decoding*, ISPA, 65–69. DOI: [10.1109/ISPA.2017.8073570](https://doi.org/10.1109/ISPA.2017.8073570). [Saved postprint](sources/degani-et-al-2017.pdf).

This paper explicitly estimates beat/bar positions **before chord decoding**. A meter-index function then modulates the chord HMM’s transition probabilities, making changes likelier near stronger metrical positions. Meter is not a latent variable that the chord decoder can revise. A separate two-stage chord decoder computes state posteriors with forward–backward and then applies Viterbi to those scores; “two-stage” here does **not** mean alternating meter and harmony inference.

| Chord model / decoder | Without estimated-meter conditioning | With fixed estimated-meter conditioning | Meter increment |
|---|---:|---:|---:|
| Basic HMM decoding | .751 | .763 | **+1.2 pp** |
| Two-stage chord decoding | .763 | .773 | **+1.0 pp** |

**Source:** Table I, **PDF p. 4**, verified from its image. Scores use the MusOOEvaluator `Mirex2010` major/minor mapping. These are results on a **40% evaluation split of a 176-song Beatles pool**, with 60% used for training—not all-176 held-out scores. The paper’s separate 50% estimate for meter-conditioned transition frequencies is not clearly reconciled with that split. No identified significance test or uncertainty accompanies Table I, despite the authors describing the improvement as significant.

This is an important addition because it establishes that **metrical conditioning can improve a cascade too**. The paper compares its increments with earlier joint models’ published increments, but does not rerun them under matched splits, observations, and parameterization. Its higher absolute score therefore cannot establish cascade superiority either.

### 10.2 Symbolic music: metrical features matter, but that is not joint meter inference

**Masada and Bunescu (2019)**, *Chord Recognition in Symbolic Music: A Segmental CRF Model, Segment-Level Features, and Comparative Evaluations on Classical and Popular Music*, TISMIR 2(1), 1–13. DOI: [10.5334/tismir.18](https://doi.org/10.5334/tismir.18). [Saved PDF](sources/masada-bunescu-2019.pdf).

Their semi-CRF jointly infers **chord segmentation and labels**, while metrical accents come from notated meter via Music21. On one random BaCh fold set, Table 5 reports:

| Semi-CRF condition | Event chord accuracy | Segment F1 |
|---|---:|---:|
| With accent-based features | **83.6%** | **77.6%** |
| Without accent-based features | **77.7%** | **71.2%** |

**Source:** Table 5, **PDF p. 8**, image/layout checked. Segment correctness requires matching **both boundaries and chord label**; this is not the boundary-only tolerance score used in §6. The result supports metrical features in harmony estimation, not jointly inferred meter.

A separate, especially relevant control replaces HMPerceptron’s **estimated Melisma accents** with **notated Music21 accents**. Event accuracy stays **79.8%**; segment F1 changes **70.2→70.3%**, with no significant difference reported (§6.1, **PDF p. 7**, prose). The authors explain that HMPerceptron uses only coarse accented/unaccented information. This does not establish that meter errors are generally harmless, or that finer metrical information would be equally insensitive.

The linked source repository confirms the input status of meter: its parser writes `beatStrength` values into XML, and the recognizer reads accent as an event attribute. Its README documents an earlier BaCh experiment, however, not a complete manifest of every 2019 evaluation. The word “joint” in this paper refers to **segmentation plus chord labeling**, not meter plus harmony.

### 10.3 Follow-ups that do not close the gap

- **Cogliati, Temperley, and Duan (2016)** apply joint tactus–root analysis to notation of human piano performances. Five Music Theory doctoral students blindly rate outputs for 19 performed excerpts against Finale, GarageBand, and MuseScore. The study supports the usefulness of the **whole notation system**, with improvements in pitch and rhythmic notation, but does not ablate coupling or identify a matched meter-first implementation. See §§3.2 and 4, **PDF pp. 3–6**. [Saved PDF](sources/cogliati-et-al-2016.pdf).
- **Papadopoulos and Tzanetakis (2017)** formulate multiscale harmony with Markov logic networks. Their beat succession and same-bar predicates are **given evidence**; chords and local keys, not meter, are queried variables. “Multiscale” is therefore not sufficient grounds to count it as joint meter–harmony inference. See Tables II–III and §IV.C, **PDF pp. 11–13**. [Saved PDF](sources/papadopoulos-tzanetakis-2017.pdf).
- **Böck and Davies (2020)** genuinely compare joint beat/downbeat decoding with beats-first downbeat inference. This is a useful methodological analogue, but neither condition produces chord labels: it is **not** evidence for the requested meter–harmony comparison. See §2.1, **PDF p. 3**, and Table 3, p. 6. [Saved PDF](sources/bock-davies-2020.pdf).

### 10.4 What the code independently establishes

The retrieved **Melisma 2 author release** performs stream assignment before the tactus/root search, scores tactus subdivisions conditional on chord roots, and retains metrical-duration and root alternatives together in its DP. This corroborates the first-pass classification of real but staged joint inference.

Crucially, it does **not** expose an inspected ready-made fixed-meter cascade mode. Its input loop skips `Beat` records, and the apparent parameter-file option has its reader call commented out. Root-dependent candidate pruning and multiple harmonic factors also mean that flattening one pitch profile would not create a validated independent meter baseline. A fair historical comparison would require new implementation work, not just a different invocation of the released binary.

The pinned **SheetSage2** source likewise confirms grammar-masked greedy `argmax` generation from audio and previous events. No Prober checkpoint or complete teacher-decoder implementation was identified in that inspected release, so its public AR package does not itself supply the missing matched teacher/cascade ablation. These are static inspection findings, not execution results; archive hashes, commits, and source anchors are recorded in the audit.

**Revised synthesis:** the evidence now more clearly supports **using meter in harmonic inference**, whether through a cascade or coupled decoding. The relative advantage of **letting harmony revise the metrical choice** is still not isolated by the recovered comparisons. The experimental design in §8 remains the appropriate test.

