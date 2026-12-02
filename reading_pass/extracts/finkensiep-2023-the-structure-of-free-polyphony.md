# EXTRACT — Finkensiep, "The Structure of Free Polyphony" (doctoral thesis, EPFL, 2023) — the voice-leading axis's slice, row 17, first pass, AT THE OBJECT, PARTIAL

> **STATUS: FIRST-PASS EXTRACT, PARTIAL — READ AT THE OBJECT IN THE NAMED PARTS ONLY (2026-12-02), IN THE LEAN FORM.**
> Written under `cowork_reading_pass_commission_2026_08_30.md` §4 (not re-read in this sitting; its form taken from the
> row 16 extract, read whole in this sitting) for the voice-leading axis's reading slice
> (`cowork_axis_slice_derivation_2026_12_01.md`, row 17, read at its row in this sitting), in the order put to the user
> on 2026-12-02 (`records/cowork/handoff/cowork_rules_and_plan_in_force.md` §6, the progress note added by entry 1393)
> [reading, his to overrule]. **The lean form** is the user's direction of 2026-12-01: the method, its inputs and
> outputs, its measured results with their test sets, quotations checked at the page, no bibliographic forensics unless a
> specification claim rests on them. **Aimed** (entry 1393 §3 step 3) at the question row 16's extract leaves: how a
> derivation is weighted or chosen, how a whole piece is parsed in practical time, any measured results with their test
> sets, and the schema-recognition case study.
>
> **The file.** `docs/research_papers/EPFL_TH9403.pdf`, 4,082,436 bytes. `pdfinfo`: "Title: The Structure of Free
> Polyphony", "Author: Finkensiep, Christoph", "Pages: 321". Its title page: "Thèse n° 9403", "Présentée le 13 février
> 2023", Digital and Cognitive Musicology Lab, EPFL; thesis director Prof. M. A. Rohrmeier. Printed page = PDF page − 28
> for the body (established at PDF pages 230, 235, 240). Page numbers below are the printed thesis pages.
>
> **What was read, and how.** At the text layer (`pdftotext`), in full: the abstract (p. vii), the table of contents
> (pp. xi–xiv), the list of publications (pp. xxvii–xxviii), **chapter 3 whole** (pp. 65–79), **§7.7.2 whole**
> (pp. 180–186, to the start of §7.8), **chapter 9 whole** (pp. 205–224), **§10.3 whole** (pp. 230–231), and chapter 6's
> first page (p. 129) for its reprint note. As page images: p. 75 (Table 3.2), p. 219 (Table 9.1), p. 221 (Table 9.2),
> because the text layer scrambles those tables; every figure in those three tables below is taken from the image.
> A text-layer search of PDF pages 157–252 for "spell", "enharmonic" and "interval class" (one hit, p. 168, a figure
> caption) bears on the coupling section.
> **Not read:** everything else — chapters 1, 2, 4, 5, 6 (beyond p. 129), 7 (beyond §7.7.2), 8, §10.1–§10.2, and the
> appendices (Appendix C, which holds the full model's pseudocode, Table C.1 of priors and posteriors, and the two Bach
> prelude analyses, among them). **No relay, no web-fetch read.** Neither the Haskell implementation nor the annotation
> repositories the thesis links were opened.
>
> **Independence.** No earlier extract of this thesis exists in `reading_pass/extracts/` or
> `reading_pass/extracts_second_pass/` (both listings read in this sitting). The row 16 extract was read whole before
> this thesis was opened, as entry 1393 §3 step 3 orders, for the question only. `FRAMEWORK.md` was **not** opened.
>
> **This extract derives no specification statement, amends no document, opens no code and writes no open-items row or
> decisions-register entry.**

## Identity

- **Author:** Christoph Finkensiep (EPFL, Digital and Cognitive Musicology Lab); director M. A. Rohrmeier.
- **Kind:** doctoral thesis no. 9403, EPFL, defended 13 February 2023; 321 PDF pages.
- **Reprinted papers it contains** (FACT, pp. xxvii–xxviii, "(included as Chapter n)"): chapter 2 = the *Oxford
  Handbook* chapter on model-driven corpus research (submitted); **chapter 3 = Finkensiep, Déguernel, Neuwirth &
  Rohrmeier, "Voice-Leading Schema Recognition Using Rhythm and Pitch Features", ISMIR 2020, pp. 520–526**; chapter 4 =
  the chord-types-and-ornamentation paper (in preparation); chapter 5 = the North Indian graph-grammar paper (ISMIR
  2019); **chapter 6 = Finkensiep & Rohrmeier, ISMIR 2021, pp. 189–196 — the slice's row 16** (p. 129: "Originally
  published as …"). The 2018 generalized-skipgram paper is listed as a publication but not marked as included.

## Claims, labeled

### Chapter 9 — weighting derivations: a Bayesian protovoice model (pp. 205–224)

- FACT (p. 205): the chapter "addresses the issue of judging the relative plausibility of different analyses for a given
  piece", expressing it as `p(a | s)` derived from a joint distribution.
- FACT (pp. 209–210): the protovoice generative process "cannot be expressed in terms of such a standard model" (Markov
  chain, HMM, PCFG) but can as a probabilistic program; that flexibility "comes at the cost of not being able to perform
  exact inference anymore".
- FACT (p. 211): the proof-of-concept model is the joint `p(θ, D) = p(θ) · p(D | θ)` over global parameters and
  derivations; it elaborates the leftmost one or two open transitions by split, spread or freeze, each operation's
  details decided by a sub-program; "all decisions within a derivation are made locally and independent from their
  context as far as possible"; "each random decision is only based on one corresponding global parameter"; priors are
  conjugate (Beta for Bernoulli decisions, Dirichlet for categorical) and "correspond to a uniform distribution over the
  domain of the respective variable". The full pseudocode is said to be in §C.2 and the priors in Table C.1 (**not
  read**).
- FACT (p. 214): random decisions are made only where their result is needed, so "all random decisions can be
  reconstructed from an annotated derivation"; permutation-independent parts carry a separate permutation term, ignored
  in parameter inference.
- FACT (p. 214), the author's own bound on the model: "The particular parametrisation of the model shown in this section
  is generally too simplistic for analytical purposes." Local, independent decisions "primarily serve a simple inference
  scheme".
- FACT (pp. 216–217): **learning is supervised from hand derivations.** Because each decision depends on one parameter
  and the priors are conjugate, the posterior of each parameter is computed exactly and incrementally by counting the
  observed decision outcomes across all training derivations (Eqs. 9.6–9.10). Footnote 5: probabilistic programs
  "generally" do not satisfy these independence conditions; otherwise approximate inference is needed.
- FACT (pp. 217–218): a **baseline random parser** (Algorithm 9.4) reduces the surface bottom-up, choosing uniformly
  among the available leftmost reductions, without backtracking; dead ends "seem to be extremely rare"; it "does not
  sample the distributions uniformly (thus introducing a potential bias)" but "does not make use of any musical
  information".

### Chapter 9 — measured results and their test set (pp. 219–222)

- **Test set** (FACT, Table 9.1, p. 219, from the image): 14 hand-made analyses — two complete Bach preludes (BWV 939,
  309 notes; BWV 940, 442 notes) and twelve excerpts and constructed examples from chapter 7 (from 3 to 124 notes; among
  them Fly Me to the Moon mm. 1–8, Träumerei mm. 1–5, the BWV 812 Allemande mm. 1–2.2, and constructed suspension,
  cadence and Quiescenza examples). The notes column sums to 1,138 [reading: summed in this sitting from the image].
  Who made the analyses is not stated on the pages read; the scores and analyses are said to be at the DCML
  `protovoice-annotations` repository (p. 219, footnote 6; not opened).
- **Protocol** (FACT, p. 220): leave-one-out cross-validation; predictive probability of the held-out derivation,
  marginalised over parameters by sampling (footnote 7); reported as log-probability per note (logppn, Eq. 9.12) and
  perplexity per note, aggregated over splits weighted by notes (Eq. 9.14).
- **Figures** (FACT, Table 9.2, p. 221, from the image):

  | test data / model | logppn (nats) | logppn (bits) | perppn |
  |---|---|---|---|
  | annotated, untrained (prior) | −6.602 | −9.525 | 736.58 |
  | annotated, trained (posterior) | −4.512 | −6.510 | 91.11 |
  | random baselines, trained | −5.357 | −7.729 | 212.18 |

- FACT (p. 221): each test derivation is compared with **100 baseline derivations of the same piece**; the
  annotated-versus-baseline difference is "about 0.8 nats or 1.2 bits", smaller than the untrained-versus-trained
  difference, so "the model's plausibility judgment refers to some extent to the pieces rather than their derivations".
- FACT (pp. 221–222, Fig. 9.3): "In all but one case (Fly Me to the Moon), the annotated derivation is rated higher than
  all of the baseline derivations"; in that case it is "close to the 98th percentile". Footnote 9: the rare-interval
  example has only five derivations, so its baselines include the annotated one.
- FACT (p. 222), the author's conclusion: "Even the simplistic proof-of-concept version of the model was able to learn
  useful parameters from a small dataset and to distinguish plausible from implausible derivations based on these
  observations."

### Chapter 9 — whole-piece parsing: stated as unsolved (pp. 223–224)

- FACT (p. 223): "there is currently no practically feasible solution that obtains an analysis with high plausibility for
  a given non-trivial piece. The exhaustive chart parsing approach from Chapter 6 cannot handle large pieces due to
  combinatorial explosion, while the random parser in Algorithm 9.4 does not take the quality of the derivation into
  account."
- CONJECTURE (the author's, pp. 223–224): replace the random choice with a learned heuristic policy — a reinforcement
  learning set-up with the derivation's probability as a sparse reward, deep RL to generalise over states, possibly with
  planning; parser and generative model trained together, semi- or unsupervised. Not built or measured in the pages read.
- CONJECTURE (the author's, pp. 222–223, §10.3 p. 230): a musically meaningful version would condition decisions on
  context and on latent harmonies and schemata, prefer contrary over parallel motion between protovoices, and favour
  coherent analysis of similar passages; this needs sampling-based or variational inference and, for large contexts,
  parameter sharing (e.g. a neural network). Rhythm and meter remain outside the model; integration with a rhythm
  grammar "is not straightforward" (p. 223).

### §7.7.2 — voice-leading schemata inside the protovoice model (pp. 180–186)

- FACT (p. 180): schema stages emerge as **latent slices** connected by a sequence of transitions, "so there is a level
  of reduction on which the full schema is directly visible"; shown by hand derivations of a Romanesca (Handel, Fig.
  7.15), a Fonte (Mozart K. 281 III, Fig. 7.16) and a lamento bass in BWV 812's Allemande (Fig. 7.17).
- FACT (p. 180): for the Fonte, non-simultaneous soprano and bass notes make the instance "very difficult to recognize
  for heuristic approaches that work with surface slices", whereas in the derivation the stage appears in one latent
  slice.
- FACT (p. 184): "Explicit soprano and bass voices … cannot be directly represented in the protovoice model"; deciding
  whether a candidate respects a prototype's explicit voices "remains part of the additional interpretative work".
- FACT (pp. 184–185): "latent entities do generally not emerge from protovoice analysis on its own"; "while the formal
  validity of a derivation is defined by the protovoice model itself, the preference for one valid derivation over
  another is partly determined by factors that refer to entities that are external to the model". In a generative
  version, chords and schemata would be generated explicitly, "potentially with a higher probability".
- FACT, as illustration only: every schema example in §7.7.2 is a hand derivation; **no automatic recognition of a
  schema with the protovoice model is reported in the pages read.**

### Chapter 3 — the schema-recognition case study (pp. 65–79; reprint of ISMIR 2020)

- FACT (p. 65): the method is **not** the protovoice model: "a skipgram model that computes schema candidates, which are
  then classified using a binary classifier on musical features related to pitch and rhythm".
- **Data** (FACT, pp. 68–70): Mozart's 18 piano sonatas, 54 movements, 103,829 notes, 7,500 measures; 10 schema types,
  20 subtypes (Table 3.1); "244 hand-annotated true instances (0.13%) and 190,994 automatically generated false
  instances"; annotations by two annotators in a dedicated app, also using harmonic signature, phrase structure, pattern
  repetition and form-functional context; candidates enumerated with generalized skipgrams (at most 1 bar displacement
  per stage, at most 1 bar between adjacent stage onsets), filtered by interval pattern regardless of local key,
  **restricted to two-voice variants**, and cut to at most 25 per group of overlapping candidates "using a previous
  version of the model presented here". No inter-annotator agreement figure is given on the pages read.
- **Classifier** (FACT, pp. 71–73): logistic regression over 13 features (harmonic-profile distance; rhythmic, metric
  and pitch regularity across stages; displacement within stages and within voices; octave jumps; onset count;
  duration; metric weight); 5-fold cross-validation; true instances upsampled to balance; a prior-corrected variant
  (King & Zeng 2001) for the unbalanced data. Non-linear models "do not increase model performance and instead lead to
  overfitting" in preliminary experiments.
- **Figures** (FACT, Table 3.2, p. 75, from the image), aggregated over the test folds:

  | condition | TP | TN | FP | FN | accuracy | precision | recall | F-score | MCC |
  |---|---|---|---|---|---|---|---|---|---|
  | Balanced | 171,400 | 169,867 | 21,107 | 19,574 | 0.893 | 0.890 | 0.898 | 0.894 | 0.787 |
  | Unbalanced | 219 | 169,867 | 21,107 | 25 | 0.889 | 0.010 | 0.898 | 0.020 | 0.089 |
  | Unbalanced (corrected) | 15 | 190,923 | 51 | 229 | 0.999 | 0.227 | 0.061 | 0.097 | 0.118 |
  | Grouped | 220 | 6,009 | 2,663 | 12 | 0.700 | 0.076 | 0.948 | 0.141 | 0.218 |
  | Grouped (corrected) | 43 | 8,596 | 76 | 189 | 0.970 | 0.361 | 0.185 | 0.245 | 0.245 |

- FACT (pp. 74, 77): on the real, unbalanced proportion the precision is 0.010 uncorrected and 0.227 corrected (recall
  0.061); "a minority remains indistinguishable from true instances under the model"; experts often reject a candidate
  for "the availability of a 'better explanation'", which an instance-by-instance classifier cannot see.
- FACT (p. 79), the conclusion: the main limitation is that the model "assesses suggested schema instances individually,
  without considering, or comparing it to, alternative interpretations"; the features "likely benefit from a general
  structural-analysis approach, in which schema instances are recognized in reductions of the musical surface".

## Measured results, as the thesis states them (in the parts read)

1. **Chapter 9:** log-probability and perplexity per note of 14 hand derivations (1,138 notes) under leave-one-out,
   against the untrained prior and against 100 random derivations per piece (table above); the annotated derivation
   ranks above all 100 random ones in 13 of 14 pieces. **This measures how a trained model ranks a hand analysis among
   random rivals; it does not measure recovery of an analysis from a score, and none is reported.**
2. **Chapter 3:** schema-candidate classification on the Mozart sonatas, two-voice schemata only (table above).

## Coupling facts (mandatory)

- **Assumes upstream** [FACT for what is stated]: chapter 9 — the protovoice surface (slices of pitches with
  simultaneity and succession, p. 223: "only their pitch and proto-temporal organization"), and, for learning, hand-made
  derivations. Chapter 3 — notes with onset, offset, pitch and metric position from MusicXML, with repeats unfolded;
  candidates from a skipgram enumerator; a key is **not** needed (p. 68: "it is not necessary to know the reference
  key"). **UNSETTLED at the parts read:** whether the protovoice model needs spelled pitch (row 16's open coupling
  question); the text-layer search in chapters 6–9 found no statement; the figures use spelled note names, which is not
  a statement of requirement.
- **Hands downstream** [FACT]: chapter 9 — a probability for any given derivation, so rival derivations can be ranked;
  it does not hand down a chosen derivation for a new piece, because no practical search exists (p. 223). Chapter 3 — a
  probability per two-voice schema candidate.
- **Stated scope and limits** [FACT]: no rhythm or meter in the generative model; decisions local and context-free in
  the proof-of-concept ("generally too simplistic for analytical purposes"); harmony and schemata external to the model;
  explicit soprano and bass voices not representable; the schema classifier two-voice only and instance-by-instance.

## What the voice-leading axis's detail specification could adopt, adapt, or must argue against

[reading, open to the user]

- **Fills part of row 16's gap — the scoring half.** A derivation can be given a probability by a generative program
  whose parameters are learned from hand derivations, and that score separates hand analyses from random rivals on a
  small test set. That is a way to rank rival voice-leading readings, consistent with publishing rivals rather than
  collapsing them (#12).
- **Does not fill the search half.** The thesis states that no practically feasible parser exists for a non-trivial
  piece; its proposed remedy (learned heuristic reduction by reinforcement learning) is unbuilt in the parts read. So the
  bounded gap row 16's extract states narrows to: **input surface slices; output a ranked set of protovoice derivations;
  the decision to make is how to search for high-probability derivations in practical time; scoring available in
  proof-of-concept form; stand-in unknown.**
- **Must bound, under #20 and #21:** the only measurement is on 14 analyses whose maker is not stated in the pages read
  and which the thesis itself presents (chapter 7 plus two preludes); its training data are hand derivations, of which no
  corpus of our repertoire exists that this sitting knows of [reading]. A specification resting on it would carry its
  figures as the author's, not as an established measurement tool (#19).
- **The stock patterns (group 3):** two routes, neither measured end to end. (a) Chapter 3's skipgram-plus-classifier
  route is measured, but at the real class balance its precision is low (0.010 uncorrected; 0.227 corrected, recall
  0.061), two-voice only, and the authors themselves locate the limit in judging candidates without rivals. (b) §7.7.2's
  route — schemata as latent slices in a derivation — is argued and illustrated by hand, not automated. The thesis's own
  conclusion points from (a) towards (b).
- **Coupling with the harmony axis:** chapter 9 and §7.7.2 both put chords and schemata outside the current model, to be
  generated as latent variables in a fuller one; the relation to our chord and key layers would have to be designed.

## ★ Findings, routed and not applied

- **No measured claim found false against its own figures in the parts read; no STOP.** One internal count difference,
  recorded and not adjudicated: p. 68 gives "190,994 automatically generated false instances", while Table 3.2's
  Balanced and Unbalanced rows give TN + FP = 169,867 + 21,107 = 190,974 [reading: summed in this sitting]. The
  difference (20) is the source's; it bears on no figure this extract carries forward.
- **Row 16 is reprinted whole as chapter 6** (FACT, p. 129 and p. xxvii). The row 16 extract's *Centrality* names this
  exact condition — "if row 17 is read and found to contain this paper's model whole, the load would rest on row 17 and
  this row could be re-graded NOT CENTRAL". **The condition is met by the reprint note; the thesis's chapter 6 was not
  compared with the ISMIR text in this sitting.** Re-grading row 16 is the user's [reading]; nothing in the row 16
  extract or the progress file's row 16 entry is changed here.
- **The slice's row 40 is held after all.** The derivation lists row 40 (Finkensiep, Déguernel, Neuwirth & Rohrmeier,
  ISMIR 2020) as "not held", "not taken" [checked at the derivation's row 40]. Its text is reprinted as this thesis's
  chapter 3 (FACT, p. 65, footnote 1), and chapter 3 is read whole above. Recorded for the derivation's owner, not
  applied.
- **The question row 17 leaves for the axis** [reading]: how high-probability derivations are found for a whole piece in
  practical time. The thesis names a route and does not build it in the parts read. Whether any later source on the
  slice addresses it is not known to this sitting.

## Centrality

**CENTRAL** [reading, open to the user]. It is the fuller form of row 16's model and adds the one thing row 16 lacked
that the axis would need first: a way to score rival derivations, with a measured (small, author-made) result. It also
holds the slice's only measured schema-recognition result read so far. **The doubts, stated:** the extract is PARTIAL —
the appendix with the full model and priors, and chapters 6–8 beyond what is named, were not read; its measured result
is on 14 analyses of the thesis's own examples; and the search problem it leaves is unsolved in the source. A second
independent extraction is owed under the commission's §4 as a separate later act, or judged unnecessary by the user
under the lean direction.

## What this extract does NOT do

It derives no specification statement, amends no document (the row 16 extract and the derivation included), opens no
code (the Haskell implementation included) and no linked repository, touches no measurement tool, corpus or golden,
writes no open-items row and allocates no decisions-register identity. It does not follow the thesis's references.
