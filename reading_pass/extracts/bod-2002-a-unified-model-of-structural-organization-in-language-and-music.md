# EXTRACT — Bod, "A Unified Model of Structural Organization in Language and Music" — the voice-leading axis's slice, row 67, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ WHOLE AT THE OBJECT (2026-12-01).** Written under
> `cowork_reading_pass_commission_2026_08_30.md` §4, for the voice-leading axis's reading slice
> (`cowork_axis_slice_derivation_2026_12_01.md`, row 67), in the order of `reading_pass/axis_slice_reading_progress.md` §2.
>
> **The grade.** The PDF has 20 pages, established at the tool (`pdfinfo`: "Pages: 20"). All twenty were rendered as page
> images in the container and read; the twenty images were checked to be present (twenty files, `pg-01.png` to
> `pg-20.png`), not only the call's success. Table 1 was re-rendered at a higher resolution, read again and checked cell
> by cell against the layout text layer. The text layer (`pdftotext`) was otherwise used only to check quotations and to
> search for words the paper does not use. **No relay, no web-fetch read.** Page numbers are the printed journal pages,
> 289 to 308; pp. 304–308 carry the references.
>
> **Whether the file is the whole paper.** Page 1 carries the running header *"Journal of Artificial Intelligence
> Research 17 (2002) 289-308"* and no page number of its own; pages 2 to 20 carry the printed numbers 290 to 308 without a
> gap (each page's last line read at the text layer, and the numbers seen on the page images). So the file is the whole
> journal paper as printed.
>
> **Why this paper.** Row 67 of the axis's slice, ADMITTED as *"Data-oriented parsing models that predict perceived phrase
> structure, tested on the Essen collection — a method for the melodic phrase."* (the derivation's row 67).
>
> **Independence.** No earlier extract of this paper exists in `reading_pass/extracts/` or
> `reading_pass/extracts_second_pass/` (both listed in this sitting). Before opening this paper, this sitting read the
> row 3 extract (Rodríguez-López, Volk & Bountouridis 2014) at its opening, *Coupling facts*, *What the voice-leading
> axis's detail specification could adopt*, *Findings* and closing sections, as the model of the form. After the paper
> was read, the extracts of rows 2 and 62 were **searched** (not read whole) for Bod's DOP model and for Temperley's
> parser, and row 1's for Bod and Gestalt. Every statement below about those rows' papers rests on those searches and is
> marked [relayed]. `FRAMEWORK.md` was read after the paper at L0's *Given* list, the second-axis section, and DP-J and
> DP-K in §9.
>
> **This extract derives no specification statement, amends no document, opens no code and writes no open-items row or
> decisions-register entry.**

## Identity

R. Bod, "A Unified Model of Structural Organization in Language and Music". Institute for Logic, Language and
Computation, University of Amsterdam, and School of Computing, University of Leeds. *Journal of Artificial Intelligence
Research* 17 (2002), pages 289–308; submitted 6/02, published 10/02 (p. 289). A preliminary version was given as a
keynote talk at the LCG workshop, Tübingen, 2001 (p. 304, Acknowledgements).

**File:** `docs/research_papers/bod_2002_unified_model_structural_organization_language_music.pdf` (85,681 bytes at the
staging result and at `pdfinfo`).

## Claims, labeled

### Purpose (abstract and §1, pp. 289–291)

**[THEORY, the paper's own hypothesis]** The perceptual system *"strives for the simplest structure (the "simplicity
principle"), but in doing so it is biased by the likelihood of previous structures (the "likelihood principle")"*
(abstract). The paper asks whether one general model predicts perceived phrase structure in language and in music, and
tests it on the Penn Treebank's Wall Street Journal portion and on the Essen Folksong Collection (§1, p. 289).

**[FACT, the paper's framing]** Musical tree structures are unlabelled, unlike linguistic ones, because *"in principle
any note may be combined with any other note"* (p. 290). The ambiguity problem — the same input admitting several
structures — is named as the central difficulty, harder for music than for language (pp. 290–291).

### The two principles (§2, pp. 291–292)

**[THEORY]** Likelihood (Helmholtz): the input is organised into its most probable structure. Simplicity (Wertheimer and
the Gestalt tradition): the simplest structure. Lerdahl and Jackendoff's preference rules are presented as an
embodiment of the simplicity principle (p. 292).

### The method (§3, pp. 292–296)

**[FACT] Data-oriented parsing (DOP), §3.1.** A grammar is not written; subtrees of arbitrary size are extracted from a
treebank of analysed inputs and combined by a substitution operation (leftmost nonlexical leaf node) to analyse new
input. A *derivation* is a combination of subtrees yielding a whole tree; many derivations can yield the same tree, and
different derivations can yield different trees (pp. 292–294, Figures 3–6).

**[FACT] Likelihood-DOP, §3.2.** A subtree's probability is its count divided by the total count of treebank subtrees
with the same root label; a derivation's probability is the product of its subtrees' probabilities; a tree's
probability is the sum over its distinct derivations, *P(T) = Σ_d Π_i P(t_id)*; the best tree is the argmax over the
input's trees (pp. 294–295). Subtree probabilities are relative frequencies; the paper states that this estimator *"does
not maximize the likelihood of the training data"* (citing Johnson 2002), and keeps it because no other estimator has
outperformed it so far (p. 295; footnote 1).

**[FACT] Simplicity-DOP, §3.3.** The best tree is the one produced by the derivation of fewest treebank subtrees,
*T_best = argmin L(d_T)*, independent of the subtrees' probabilities (p. 295). Ties among shortest derivations are
broken by a frequency rank: each subtree is ranked by frequency within its root label, a derivation's rank is the sum
of its subtrees' ranks, and the lowest sum wins (p. 296). One adjustment: a subtree's rank is the arithmetic mean of
the ranks of all its sub-subtrees, itself included (p. 296). Footnote 2: a node-count metric of simplicity is *"known to
perform quite badly"*.

**[FACT] The combination, §3.4.** *SL-DOP* selects the simplest tree among the *n* likeliest; *LS-DOP* selects the
likeliest tree among the *n* simplest. At *n* = 1, SL-DOP equals Likelihood-DOP and LS-DOP equals Simplicity-DOP; as *n*
grows, SL-DOP converges to Simplicity-DOP and LS-DOP to Likelihood-DOP. *n* is the model's one free parameter (p. 296).

### Computation (§4, pp. 297–298)

**[FACT]** Subtrees are converted to context-free rules indexed to the original subtrees (Bod 1993). The most probable
tree is estimated from the **10,000 most probable derivations** found by Viterbi *k*-best chart parsing, summing those
that yield the same tree; the paper states this does not guarantee the most probable tree is found, citing Bod (2000a)
for its performing at least as well as Monte Carlo estimation on ATIS (p. 297). Computing the most probable parse is
NP-hard (Sima'an 1996, cited). The shortest derivation is found by the same Viterbi optimisation with every rule given
probability 1/*R*, *R* the number of distinct rules (pp. 297–298). For SL-DOP and LS-DOP, *n* likeliest or *n*
simplest trees are computed by Viterbi; *n* is never larger than 1,000 (p. 298).

### The musical test domain (§5, pp. 298–299)

**[FACT] Essen.** About 6,200 European folksongs *"manually enriched with their perceived musical grouping structures"*,
in the Essen Associative Code (ESAC) (p. 298). **The encoding:** pitches as scale-degree numbers 1–7 standing for the
movable solfège syllables (*"1 corresponds to "do""*), with *#* or *b* for chromatic alteration and *+* or *−* for the
octave above or below; duration by *.* (+50%) or *_* (+100%, repeatable), no indicator meaning the smallest value; a
pause is 0, possibly with a duration indicator; **each note encoding is one atomic symbol**; *"No loudness or timbre
indicators are used in ESAC"* (p. 298). **The annotation:** phrase boundaries are hard returns in ESAC, phrases
unlabelled; the author added labels S (song), P (phrase) and N (note) so that each song is a tree S → P … → N …
(pp. 298–299, Figure 7). The label N is new against Bod (2001b/c), which used S and P only; the author states it
*"enhances the productivity and robustness"* and yields many more subtrees (p. 299). Subtrees can carry partial
information, such as *"a phrase starting with a note 1, followed by exactly one other (unspecified) note"* (p. 299,
Figure 8).

### Evaluation (§6, pp. 299–302)

**[FACT] Protocol.** *"the blind testing method which randomly divides a treebank into a training set and a test set"*
(p. 299); PARSEVAL precision and recall over constituents, a constituent being correct if one of *"the same label"*
spans the same atomic symbols in the gold tree; computed with the `evalb` program (footnote 3); F-score as the harmonic
mean (p. 300). **Ten training/test splits**; for Essen each test set is 1,000 folksongs; *"there were no unknown notes"*
(p. 300). **Subtree limits, taken from previous work on the WSJ (Bod 2001a):** depth at most 14, random samples of
400,000 subtrees per depth > 1 (footnote 4 describes the sampling), at most 12 atomic symbols per subtree, unlexicalised
subtrees at most depth 6; smoothing by simple Good-Turing estimation (Bod 1998) (p. 300).

**[FACT] Table 1** — mean F-scores, SL-DOP and LS-DOP, Language and Music, *n* = 1, 5, 10–15, 20, 50, 100, 1,000 (p. 300);
values in the results section below.

**[FACT, the paper's reading of Table 1]** Both rise from *n* = 1; SL-DOP falls after *n* = 13 towards Simplicity-DOP;
LS-DOP keeps rising towards Likelihood-DOP; *"The highest accuracy is obtained by SL-DOP at 11 ≤ n ≤ 13, for both
language and music"* (p. 301). The SL-DOP *n* = 11 over *n* = 1 gain is statistically significant by paired *t*-tests,
language *p* < .0001, music *p* < .006 (p. 301). The paper calls it *"even more surprising that exactly the same model
(with the same parameter setting) obtains maximum accuracy for both language and music"* (p. 301).

**[FACT] Comparisons stated (p. 301).** On the standard WSJ division (sections 2–21 train, 23 test), SL-DOP at *n* = 11
reaches F 90.7% (≤ 100 words) and 91.8% (≤ 40 words), against 89.7% for the best previous models. On Essen, Bod's
(2001b/c) hybrid DOP-Markov parser obtained 80.7% F *"on the same training/test set splits"*, against SL-DOP's 87.3%; the
paper explains the gap by DOP's subtrees of near-arbitrary width and depth and by the label N. Temperley's (2001)
melodic parser *"correctly identified 75.5% of the phrase boundaries"* on one test set of 65 folksongs *"cleaned up by
eliminating folksongs with irregular meter"*, its phrase length tuned on the Essen average; the paper states it is
*"difficult to compare"* and then calls 75.5% *"lower than the 87.3% obtained by SL-DOP"*.

**[CONJECTURE, the author's, cited from Bod 2001c] Jump-phrases (p. 302).** Gestalt principles of proximity and
similarity predict wrong phrase boundaries for some folksongs, where the boundary falls *just before* or *after* a large
pitch or time interval rather than *at* it; *"melodic parallelism, meter and harmony"* predict the same wrong
boundaries; *"We have conjectured that such jump-phrases are inherently memory-based"*. The evidence is in Bod 2001b/c,
not on these pages.

### Discussion (§7, pp. 302–304)

**[FACT, the paper's stated limits]** Two: the musical test domain is *"rather restricted"*, musical treebanks being few;
and only the parse *results* were evaluated, not the parse *process* — *"how accurately our models can mimic the
input-output behavior of a human annotator"* (p. 303). **[THEORY]** Information-theoretic simplicity (−log₂ *p_i* bits)
would make Simplicity-DOP equal to Likelihood-DOP; the paper's simplicity, counted in subtrees, is *"provably different"*
from likelihood (p. 303). MDL for estimating DOP's subtrees is left open (pp. 303–304). The paper does not propose that
separate language and music faculties do not exist (p. 304).

**Not stated in the twenty pages, recorded so a later reader does not assume them (principles #20, #24):** how the
1,000-song test sets relate to one another across the ten splits; how *n* was chosen other than by reading Table 1, on
which the headline figures are also reported; whether the S and N constituents enter the music F-scores, and so how the
F-score relates to phrase-boundary placement; who annotated the Essen phrases and with what agreement; any standard
deviation or confidence interval (the paired *t*-test *p*-values are the only uncertainty given). The words *chord*,
*voice*, *polyphony*, *tonic*, *slur*, *bar* (as a word), *Grouper* and *LBDM* do not occur (text-layer search; *bar*
and *rest* checked whole-word). *Harmony* occurs only in the quoted rule *"prefer phrase boundaries at changes of
harmony"* and in the jump-phrase sentence (p. 302); *meter* only in the Temperley comparison and the same sentence (*Metre* only in a reference title).

## Measured results, as the paper states them

| What | Corpus | Metric | Value | Where |
|---|---|---|---|---|
| Likelihood-DOP (SL-DOP, *n* = 1) | Essen, 10 splits × 1,000 test songs | mean F | **86.0%** | Table 1 |
| Simplicity-DOP (LS-DOP, *n* = 1) | as above | mean F | **84.3%** | Table 1 |
| SL-DOP, *n* = 11, 12, 13 | as above | mean F | **87.3%** | Table 1 |
| SL-DOP, *n* = 10 / 14–15 / 20 / 50 / 100 / 1,000 | as above | mean F | **87.2 / 87.2 / 86.9 / 85.6 / 84.3 / 84.3%** | Table 1 |
| LS-DOP, *n* = 5 / 10–20 / 50–1,000 | as above | mean F | **85.5 / 85.7 / 86.0%** | Table 1 |
| SL-DOP vs Likelihood-DOP, music | as above | paired *t*-test | **p < .006** | p. 301 |
| Same models, language | WSJ, 10 splits, ≤ 40 words | mean F | SL-DOP 87.9% (*n* = 1) to **90.2%** (*n* = 10–15); LS-DOP 85.6% to 87.9% | Table 1 |
| SL-DOP, *n* = 11 | WSJ sections 2–21 / 23 | F | **90.7%** (≤ 100 words), **91.8%** (≤ 40 words) | p. 301 |
| Hybrid DOP-Markov (Bod 2001b/c), quoted | Essen, same splits | F | **80.7%** | p. 301 |
| Temperley (2001), quoted | 65 Essen songs, irregular-meter songs removed | phrase boundaries correctly identified | **75.5%** | p. 301 |

**[FACT, this sitting's reading of the table, recorded so it is not misread]** The F column is a mean over the ten
splits; precision and recall are not printed, so nothing is recomputable. The music figures are constituent F-scores in
the paper's PARSEVAL sense, not boundary F-scores, and the Temperley figure is a share of boundaries on a different and
smaller test set: the two are not the same measurement (the paper itself says the comparison is difficult). Every SL-DOP
and LS-DOP figure carries the *not stated* paragraph above.

## Coupling facts (mandatory)

*The commission's coupling paragraph speaks of "one layer"; the axis has no layers yet. Applied, as
`reading_pass/axis_slice_reading_progress.md` §1 (c) reads it, to the axis's own neighbour relations: what the method
needs from L0 and from the spine, and what it would hand on.*

**What it ASSUMES about its upstream.** **One melodic line** as a sequence of atomic note symbols, each a
**tonic-relative scale degree** with alteration, octave and duration class; pauses as symbols (§5). No metre, bar or
onset time is in the encoding as the paper describes it; durations are classes relative to the song's smallest value.
Beyond the line, it needs **a phrase-annotated treebank in the target style** — here about 5,200 songs per training
split (this sitting's arithmetic: the paper's approximate 6,200 less the 1,000 test songs) — from which every subtree is drawn; at parse time the model has no rule except what that treebank holds.

**What it HANDS downstream.** **One tree per song**: S over a sequence of P over a sequence of N, so **one level** of
unlabelled phrases tiling the song. Internally it computes the *n* likeliest trees with their probabilities (summed over
up to 10,000 derivations), and the shortest derivation for each; SL-DOP publishes the one tree selected among them.

**Its own STATED SCOPE and limits.** Folksong melody; a restricted musical domain; results, not process; a relative
frequency estimator known to be biased; the most probable tree estimated, not guaranteed.

**Against the axis's neighbours, as `FRAMEWORK.md` states them** [checked at §5 and §9 after the paper]:
- **L0's *Given* list** is *"spelled pitch, duration, voice membership, metric position and bar, time signature, key
  signature, bar lines, repeats, fermatas, ties, pedal marks, and whether each note sounds and is visible"*. A key
  signature is given; **a tonic is not**. The ESAC scale-degree encoding presupposes the tonic. So a specification
  adopting the method's representation would either read a published key across the boundary row from the spine, or
  re-encode the line without a tonic, which this paper does not test [reading]. Spelled pitch is given, so alteration is
  recoverable; metric position and bar are given and the encoding as described uses neither.
- **The axis's object.** The second-axis section grounds the axis in the fact that melodic phrases *"tile only within one
  voice"* (its words, its emphasis on *within*). The method's output tiles one song, so its output form agrees with a
  per-voice catalogue of spans; the paper says nothing about a line inside a texture (the text-layer search above).
- **DP-J (phrase boundaries are not harmonic boundaries).** The paper uses no harmony; it reports that harmony, metre and
  parallelism predict the same wrong boundaries as the Gestalt rules on jump-phrases (p. 302, citing Bod 2001b/c, not
  shown here). Nothing in it bears on DP-J.
- **DP-K (rivals in the same stream, each with its mass, including rivals that differ in segmentation)** [reading]:
  Likelihood-DOP produces a probability per tree, and different trees here are different segmentations of one song, so
  the method could in principle publish rival segmentations with masses. SL-DOP, which the paper finds best, publishes one
  tree chosen by a non-probabilistic criterion (fewest subtrees among the *n* likeliest); the selection carries no mass.
  A specification adopting the method would have to say which quantity is published as a mass; the paper does not
  discuss it.

## What the voice-leading axis's detail specification could adopt, adapt, or must argue against

*(The charter: `FRAMEWORK.md` §5, "The second axis" — the accepted melodic phrase, chord voicing and arrangement,
part-writing, the stock eighteenth-century outer-voice patterns; the boundary row: published facts only across the axes,
neither re-deriving the other's.)*

- **Adopt, as a candidate method class for the accepted melodic phrase — a memory-based parse over a phrase-annotated
  treebank of the style.** Among the rows read so far, it is the first method that chooses among whole segmentations by reuse of stored
  fragments of earlier analyses rather than by per-note cues, and it is what the author offers for boundaries the
  cue-based models miss (the jump-phrase conjecture). The phrase-level tree it produces is the per-voice tiling the axis
  needs.
- **Adapt — the likelihood half as the source of masses.** The per-tree probability of Likelihood-DOP is the quantity a
  DP-K publication could carry; SL-DOP's simplicity selection would then be a choice over published rivals rather than a
  replacement for them [reading].
- **Adapt — the input representation.** The tonic-relative encoding would read the spine's published key (the coupling
  section); the encoding as described drops metric position, which L0 gives and which rows 8 and 62 use [relayed: from
  the progress file's one-line accounts of those rows, not re-read at their extracts].
- **Adapt — the free parameter *n* and the subtree limits.** *n* was read off the test results and the limits were taken
  from WSJ work; a specification adopting the method fits them under the fit gates with declared held-out data (#20), on
  this project's material (#9).
- **Must argue against, or answer — the evaluation basis as a ceiling or target for this project.** Monophonic folksong;
  one phrase level of undocumented annotation; a constituent F-score whose relation to boundary placement is not stated;
  no standard deviation or interval given. Its figures carry no weight as accuracies for the axis without a measurement on this project's material
  (#9, #21).
- **Must argue against, or answer — the cost.** Most-probable-parse computation is NP-hard (cited) and is estimated from
  10,000 derivations; the author says it is unlikely humans process input this way. Whether this is affordable per voice
  per piece is for the project's make-it-work-first rule to answer later, not here.

## ★ Findings, routed and not applied

**(1) The headline figures are not held out from the choice of *n*.** The best SL-DOP value (87.3%) is the maximum of
Table 1 over *n*, and Table 1 is the reported test result; no development set is named. The subtree limits came from WSJ
work, not from Essen data. Test-set overlap across the ten random splits is not stated. The only uncertainty given is two
paired *t*-test *p*-values. Any later citation of 87.3% carries that qualification (#20, #24). Routed to measurement
design.

**(2) What the music F-score measures is not stated.** Constituents are matched *"of the same label"*; the trees carry S,
P and N. Whether `evalb` as run counts the S and N constituents is not stated; if the one-per-note N constituents were
counted, every tree would score them correct whatever its phrasing, and the F-score would not be a phrase-boundary
measure [reading — the paper does not say]. The comparison with Temperley's 75.5% (a share of boundaries, 65 songs) is
across measures and test sets, as the paper itself half-concedes. Routed to measurement design, and to the second
extraction of rows 2 and 62, below.

**(3) One printed inconsistency, recorded at the object and not adjudicated.** The text says the highest accuracy is at
11 ≤ *n* ≤ 13 for both language and music; Table 1 gives language 90.2% at every *n* from 10 to 15, so for language the
maximum spans 10 ≤ *n* ≤ 15. Music's 87.3% is at *n* = 11, 12 and 13 only, as the text says. No load-bearing figure
changes.

**(4) For the second extractions of rows 2 and 62 — this paper's own statement of Bod's DOP-Markov figure.** This paper
gives the hybrid DOP-Markov parser of Bod (2001b/c) as **80.7% F** on Essen, on the same splits, beside its own
constituent F-scores; whether it was measured the same way is not stated. Row 2's extract records its paper giving Bod's supervised model **F1 = 0.81 on unseen EFSC boundaries**,
and row 62's extract records its Table 2 listing **DOP-Markov [9] at 77 / 86 / 81 / 81** (P / R / F / R-value) [both
relayed, from searches of those extracts]. Entry 1382 §3 records row 62's [9] as R. Bod, "Memory-based models of melodic
analysis: Challenging the gestalt principles", *Journal of New Music Research* 31 (1), 2002 [relayed]; this paper lists
the same title and journal issue as Bod (2001c), pp. 26–36, dated **2001** (p. 304). Whether the 0.81 the later papers
quote is this paper's 80.7, and whether it is a boundary or a constituent figure, is for those rows' second extractions;
nothing is written into their extracts here.

**(5) For the reading of Temperley's parser where rows 2, 3 and 6 compare it** — this paper gives Temperley's own
evaluation as 75.5% of phrase boundaries on 65 Essen songs with irregular-meter songs removed and the phrase length tuned
on Essen. Row 2's extract records Temperley's own evaluation as 65 EFSC melodies, recall 0.76, precision 0.74, and names
the parser Grouper [relayed, from a search of row 2's extract]. Consistent in count; this paper does not use the name
Grouper. Recorded, not adjudicated.

**(6) No falsifier.** Nothing read contradicts a CHOSEN design point. DP-J is not touched; the one-song tiling agrees with
the second-axis section's ground; the DP-K item is a requirement on how a specification would adopt the method, not a
contradiction. **No STOP fires** under the commission's §6.

## Centrality

**CENTRAL** for the axis's melodic phrase [reading, open to the user]. Among the rows read so far it is the first
memory-based method,
choosing among whole segmentations of a line by reuse of a treebank's stored fragments, with a probability per rival
segmentation available from its likelihood half; and it carries an author's conjecture that some boundaries are not
placed correctly by the cue rules it names (the jump-phrases, cited from Bod 2001b/c). **The doubt, stated:** the evaluation is a constituent F-score whose relation to boundary
placement is not stated, with *n* chosen on the reported results; the input presupposes a tonic; and the paper is a
general parsing model tested on music as one of two domains, whose musical content on these pages is the encoding, the
evaluation and the jump-phrase passage cited from Bod 2001b/c. If
the user judges a method class with this evaluation basis not central, the extract stands as the record and no second
extraction is owed. **A second independent extraction is owed** under the commission's §4 if CENTRAL stands, and is a
separate later act; it has not been performed.

## What this extract does NOT do

It derives no specification statement, amends no document (the extracts of rows 1, 2, 3 and 62 included), opens no code,
touches no measurement tool, corpus or golden, writes no open-items row and allocates no decisions-register identity.
It does not follow the paper's references (Bod 2001b/c in particular, which carry the jump-phrase evidence), and it does
not establish the DOP model beyond what the twenty pages print.

## The read-back, recorded

After the sections above were written, the text was read back against the page images and the text layer; the quoted
strings were checked by a read-only script against the text layer, and the file was swept for absolutes (only, never,
every, all, none, whole, complete, exhaustive, entirely and the like), each hit read at its line.

**The quotation check:** thirty quotations; every one from the paper was found in the text layer. Four the script missed
for reasons of form, each checked by hand: the running header (a line break inside the status block); the derivation's
row 67 verdict, checked at that file's row 67; and the two quotations from `FRAMEWORK.md`, checked at its L0 *Given* list
and its second-axis section (the second carries that section's emphasis on *within*).

**Changed at the read-back, before landing.** Two statements about other rows went wider than the one-line accounts they
rested on, and were corrected: metric position was first said to be used by rows 7 and 62, where the progress file's
account of row 7 names no metric position (now rows 8 and 62); and a pointer said rows 2, 3, 6, 7, 8 and 62 locate LBDM
in the ICMC 2001, Havana, proceedings, where those accounts name Havana for rows 6 and 8 only and give no venue in row 7's
— the pointer added nothing and was removed. The page-number sentence said the twenty pages carry 289 to 308; page 1
prints no number, so it now says pages 2 to 20 carry 290 to 308. The training-split size of about 5,200 is now labelled
as this sitting's arithmetic. *"The slice's first"* memory-based method was narrowed to the rows read so far. *"Not
reachable by cue rules at all"* was narrowed to what p. 302 says. *"No musical analysis of its own beyond the encoding"*
was narrowed to what the pages carry. *"No spread given"* now says no standard deviation or interval, since two *p*-values
are given. **Kept, with their reach:** *"All twenty"* (the twenty page images, checked present); *"the words … do not
occur"* (the text-layer search over the twenty pages, *bar* and *rest* whole-word); *"the paper uses no harmony"* (the
same search: *harmony* only in a quoted rule and in the jump-phrase sentence); *"every tree would score them correct"*
(marked a reading, conditional on the N constituents being counted); *"every n from 10 to 15"* (Table 1, read twice).
