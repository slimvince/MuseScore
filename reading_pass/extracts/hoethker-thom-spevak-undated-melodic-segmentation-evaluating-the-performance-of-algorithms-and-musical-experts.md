# EXTRACT — Höthker, Thom & Spevak, "Melodic segmentation: evaluating the performance of algorithms and musical experts" — the voice-leading axis's slice, row 6, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ WHOLE AT THE OBJECT (2026-12-01).** Written under
> `cowork_reading_pass_commission_2026_08_30.md` §4, for the voice-leading axis's reading slice
> (`cowork_axis_slice_derivation_2026_12_01.md`, row 6), in the order of `reading_pass/axis_slice_reading_progress.md` §2.
>
> **The grade.** The PDF has 16 pages, established at the tool (`pdfinfo`: "Pages: 16"). All sixteen were rendered as
> page images in the container and read; the sixteen images were checked to be present (sixteen files, `pg-01.png` to
> `pg-16.png`), not only the call's success. Tables 3 and 4 were re-rendered at a higher resolution and read again, and
> Table 3 was also checked against the layout text layer. The text layer (`pdftotext`) was otherwise used only to check
> quotations and to search. **No relay, no web-fetch read.** Page numbers are the file's own printed page numbers, 1 to
> 16: eight pages of paper (references on page 8) and four appendices (pages 9 to 16).
>
> **Which file, and how it was found.** The derivation's row 6 names no file. Its *List* cell points at the targeted
> search list's §1.7, which gives an open URL and says *"Venue and year are not established here."* The held file is
> `docs/research_papers/Volltext.pdf` (167,472 bytes at the staging result and at `pdfinfo`). It was picked from the
> folder listing as the file placed on the device between the files of rows 5 and 7 (`2012-015.pdf`,
> `entropy-27-00460.pdf`) [reading — a placement order, not a proof], and **page 1 confirms it**: the title, the three
> authors in the order Höthker, Thom, Spevak, and *"Institut für Logik, Komplexität und Deduktionssysteme, Universität
> Karlsruhe"*.
>
> **Why this paper.** Row 6, ADMITTED as one that *"Reviews segmentation algorithms and evaluates them against experts —
> the comparison a detail specification uses to choose among them."* (the derivation's row 6).
>
> **Independence.** No earlier extract of this paper exists in `reading_pass/extracts/` or
> `reading_pass/extracts_second_pass/` (both listings read in this sitting). Before opening this paper, this sitting read
> the row 3 extract (Rodríguez-López, Volk & Bountouridis 2014) as the model of the form; that extract describes LBDM and
> Grouper, which this paper evaluates, so where the two touch those models this reading is **not independent of row
> 3's**. The extracts of rows 1 and 2 were not read in this sitting. `FRAMEWORK.md` was read after the paper, at L0's
> *Given* line, the L3 phrase-end paragraph, the second-axis section, the boundary-contracts table, and DP-J and DP-K.
>
> **This extract derives no specification statement, amends no document, opens no code and writes no open-items row or
> decisions-register entry.**

## Identity

K. Höthker, B. Thom and C. Spevak, "Melodic segmentation: evaluating the performance of algorithms and musical experts".
Institut für Logik, Komplexität und Deduktionssysteme, Universität Karlsruhe. **Venue and year are not printed on the
16 pages.** The latest dated references are of 2002 (Dahlig, personal communication; Spevak, Thom & Höthker, ICMAI'02);
the PDF's metadata gives a creation date of 17 November 2003 and the internal title *"ilkd02.dvi"*. Neither settles the
venue or year, so the file name of this extract says *undated*. Page 1, footnote: *"Author ordering was determined by
stochastic simulation."* (The search list records that another chapter's reference list orders them Thom, Spevak,
Höthker.)

## Claims, labeled

### Purpose and framing (abstract, §1, pp. 1–2)

**[FACT, abstract]** *"We review several segmentation algorithms, qualitatively highlighting their strengths and
weaknesses."* Two existing approaches, Temperley's Grouper and Cambouropoulos's LBDM, are evaluated quantitatively. A
corpus of melodic excerpts in different styles was compiled, and the authors *"collected individual segmentations from
19 musicians"*; the algorithms are assessed against those segmentations and against Essen folk-song data.

**[FACT, §1]** The task is simplified to a *segment stream*, defined as *"a series of non-overlapping, contiguous
fragments"*; hierarchy is replaced by two levels of granularity, the **phrase level** and the **sub-phrase level**.
Overlapping segments and unclassified areas are named as things a segmentation in general may involve, and set aside.

**[FACT, §1, the authors' stated goal]** *"our ultimate goal is not to determine which algorithm is better but to obtain
a feel for how these algorithms might perform when used off-the-shelf in our applications"* (Höthker's research on
higher-level melodic features; Thom's improvising agent BoB).

**[FACT, §1]** Ambiguity is placed at the centre: there may be several musically plausible segmentations for one
melody, so the musicians' average agreement among themselves (Exp A) is used as *"an upper-bound on how well a computer
algorithm can be expected to perform"*. Two further notions are defined: **flexibility** (how well an algorithm can do
in principle when its parameters are tuned to the data) and **stability** (how well it does when tuned on one domain
and applied to another).

### Notation (§2, p. 2)

**[FACT]** Input: a melodic line as a note list, each note a discrete pitch with onset and offset time. Output: a
segmentation vector *s ∈ {0,1}^n*, a boundary between notes *i−1* and *i* iff *s_i = 1*. Derived profiles: IOIs
(onset to onset), **OOIs, *"offset-to-onset intervals"*, which *"measures the rests between successive note pairs"***, and
APIs, absolute pitch intervals in semitones regardless of direction.

### The algorithms reviewed (§2, pp. 2–4)

**[FACT] Grouper (§2.1).** Part of the Melisma Music Analyzer; preference rules adapted from Lerdahl & Jackendoff — a
Gap Rule (boundaries at large IOIs and OOIs), a Phrase Length Rule (a predefined number of notes), a Metrical Parallelism
Rule (successive groups at parallel metric positions). It requires a beat list. *"Because duration values are normalized,
tempo is not used. Grouper also ignores a melody's pitch content."* A gap score per note pair (IOI plus OOI); penalties
for deviation from an ideal length and for metrically non-parallel phrases; the optimum is the segmentation of lowest
total penalty, found by dynamic programming over the 2^n candidates. Five user-adjustable parameters: a gap weight, an
ideal phrase length, a length penalty, two metric penalties. (Footnote 2: the beat list was generated from each song's
meter rather than inferred.)

**[FACT] LBDM (§2.2).** Three interval profiles (APIs, IOIs, OOIs); per profile a Change Rule (a value proportional to
the rate of change between successive interval pairs) and a Proximity Rule (scaling by interval size); each profile
normalised and the three combined into a weighted sum; boundaries between notes whose overall value is a local maximum.
Six parameters: *"three profile weights, two offset values, and a threshold parameter"* (footnote 4: the offsets shift
the API and OOI profiles above zero). On the threshold: *"It was not specified how to determine the threshold."* The
authors chose a real-valued fraction of the profile's global maximum; *"Only the highest peak in any region that crossed
this cutoff was assigned a boundary."* Their implementation is available at the address in footnote 3.

**[FACT] Other approaches (§2.3).** Bod's data-oriented parsing (DOP), learned from a large training set of Essen data,
not tested here (no ready-to-use version); Rowe's phrase-boundary agent in *Cypher* (features including register,
dynamics, duration, harmony and beat, summed against a threshold); Friberg et al.'s rule-based and neural-network
systems for musical punctuation, which read harmony and a context of up to five notes. **[FACT]** *"We also do not
consider any models that rely on harmonic analysis"*, because *"it made sense to decouple this analysis from the
segmentation process"*; the Essen data carry no harmonic information, and *"one could imagine needing segmentation as a
preprocessing step for harmonic analysis."*

**[FACT, the authors' assessment, §2.4]** *"LBDM is a local algorithm in the following sense"*: its rules look at no more
than four and two adjacent notes; it can run on raw MIDI, with *performed* IOIs and OOIs, and would need only online
peak estimation for real time; its boundary strengths show why a boundary was chosen. Grouper combines a local view
with metric structure; dynamic programming must scan the whole melody before it returns. Grouper had no profile showing
how relevant each segment was to the solution. DOP's probabilistic basis is named as its greatest asset — an estimate of
how likely a solution is. Each extension of LBDM or Grouper (motivic parallelism, learning) brings further parameters.

**[CONJECTURE, the authors', §2.4]** Pitch content might be less relevant than metric information for segmenting
melodies; stated as needing closer investigation. Combining the hard-wired algorithms' features with DOP's probabilistic
approach is named as *"perhaps the most promising future direction"*.

### The data (§3, pp. 4–5)

**[FACT] Essen.** Phrase boundaries *"are typically modeled after a song's text phrases."* Dahlig is quoted on how the
Essen segmentation was made, ending *"there are no rules, the division is and will be subjective."* The authors use
Essen because it *"provides an unambiguous, single-layer segmentation"*. Table 1: four subsets with simple meters —
Kinder 208 songs, Fink 554, Ballad 869, Kaszuby 981, *All* 2612 (the four merged) — with notes per song from 37.9 to
58.7 on average and notes per phrase from 7.0 to 11.5. (Footnote 6: meters 4/4, 3/4, 2/4, 3/8, 6/8, for automatic beat
lists.)

**[FACT] The musician corpus.** Ten excerpts (Table 2): four Essen songs, J. S. Bach WTC I Fugue XV, Haydn's String
Quartet op. 76/4 first movement, Wagner's *Parsifal* (Karfreitagszauber), the bluegrass standard *Grey Eagle*, the pop
standard *Saving all my love for you*, and Charlie Parker's *KoKo*; 8 to 32 bars, 30 to 190 notes. Nineteen musicians
(professionals, musicologists, music teachers, amateurs) marked salient chunks at the phrase and sub-phrase levels.
*"Subphrases were only required to be more fine-grained than phrases"*; *"Instructions were kept deliberately vague."*;
*"the term motive was not used because we wanted the musicians to draw upon their musical intuition rather than perform
explicit melodic analysis"*. Subjects *"were given a minimal score of the monophonic melody including its meter and a
dead-pan MIDI file"*. The data are available at the address in footnote 7.

### Method (§4, pp. 5–6)

**[FACT] Comparing solutions (§4.1).** Each location is treated as independent; TP, TN, FP, FN; accuracy rejected because
of class inequality (8.7 non-boundaries per boundary on average in the *All* subset); F = 2·P·R/(P+R). The authors name
two weaknesses of F: mismatches are treated alike whatever their location, and F says nothing about ambiguity; *"Ideally,
ambiguity might be handled with a probabilistic model"* (pursued in their ICMAI'02 paper and Appendix D). Here ambiguity
enters through an **average F**, F̄ = (1/n) Σ F(s*, s_i), one segmentation against each musician's. Exp A averages F over
all pairs of musicians' solutions. The first boundary (*i = 1*) is ignored (footnote 8).

**[FACT] Tuning (§4.2).** *"Suitable parameter sets were searched among a fixed grid of candididates"* (sic), keeping the
setting with the best average F. *"Since the Essen subsets are quite large, over-fitting was unlikely to occur."* The
musician data are small, so *"over-fitting becomes more likely"*; the authors say this matters only when investigating
stability, and that for flexibility the question is how far an algorithm *can* be fitted.

**[FACT] The four experiments (§4.3).** Exp A — ambiguity, the musicians' pairwise average F per excerpt. Exp B — Grouper
and LBDM tuned **per excerpt to that excerpt's musicians' solutions**, the best average F reported. Exp C — *"Each
algorithm was configured using the best parameters obtained in Exp D for the All subset"* and evaluated on every
excerpt of the musician corpus. Exp D — each algorithm tuned to each Essen subset, the best average F reported.

### Results (§5, pp. 7–8; Tables 3 and 4; Appendix B)

**[FACT, Table 3]** Average F ± standard deviation per excerpt, as printed:

| Exc | Exp A musicians, phrase / sub-phrase | Exp B Grouper, phrase / sub | Exp B LBDM, phrase / sub | Exp C Grouper, phrase / sub | Exp C LBDM, phrase / sub |
|---|---|---|---|---|---|
| 1 | .70±.27 / .80±.16 | .78±.25 / .88±.15 | .36±.15 / .39±.15 | .27±.17 / .56±.14 | .17±.22 / .29±.16 |
| 2 | .66±.30 / .80±.31 | .56±.23 / .90±.24 | .14±.16 / .41±.10 | .09±.25 / .04±.14 | .08±.17 / .07±.21 |
| 3 | .76±.16 / .79±.24 | .82±.14 / .89±.19 | .82±.19 / .89±.19 | .64±.09 / .49±.14 | .81±.15 / .40±.11 |
| 4 | .57±.36 / .75±.32 | .72±.31 / .77±.22 | .43±.19 / .74±.19 | .72±.31 / .65±.20 | .02±.09 / .01±.05 |
| 5 | .42±.27 / .50±.23 | .37±.16 / .43±.09 | .39±.20 / .39±.19 | .28±.19 / .34±.10 | .20±.20 / .11±.09 |
| 6 | .61±.22 / .56±.29 | .48±.11 / .68±.32 | .75±.22 / .66±.33 | .42±.11 / .52±.21 | .46±.18 / .14±.04 |
| 7 | .14±.25 / .35±.26 | .28±.23 / .54±.29 | .21±.31 / .46±.27 | .16±.23 / .34±.23 | .30±.26 / .45±.25 |
| 8 | .41±.25 / .36±.19 | .43±.21 / .44±.21 | .39±.28 / .45±.15 | .23±.13 / .28±.15 | .42±.15 / .41±.18 |
| 9 | .82±.14 / .76±.16 | .89±.12 / .84±.13 | .84±.12 / .73±.11 | .89±.12 / .59±.10 | .65±.13 / .36±.06 |
| 10 | .82±.12 / .58±.17 | .71±.09 / .64±.13 | .88±.10 / .62±.30 | .67±.08 / .62±.12 | .81±.12 / .52±.19 |

**[FACT, Table 4, Exp D]** Grouper / LBDM, average F ± s.d.: Kinder .64±.32 / .51±.30; Kaszuby .70±.35 / .49±.34; Ballad
.60±.36 / .51±.31; Fink .65±.28 / .56±.25; *All* .62±.34 / .50±.31.

**[FACT, the authors' reading]** Exp A ranges from 0.14 (Wagner, phrase) to 0.82 (excerpts 9 and 10, phrase). *"If the
musicians disagree on the segmentation of a particular excerpt (a low F̄ in Exp A), an algorithm cannot possibly agree
with all of them simultaneously"* — so Exp B and C are read against Exp A's baselines. In Exp B, Grouper agrees better
with the musicians than LBDM on excerpts 1 and 2, LBDM better on some (excerpt 6, phrases); on excerpt 2's phrase level
LBDM reaches 0.14 though the musicians agree at 0.66, which the authors attribute to identical arch-shaped phrases and
long durations falling mid-phrase. In Exp C performance falls against Exp B, more for sub-phrases (stated as 0.26 and
0.30 on average for Grouper and LBDM) than for phrases (stated as 0.17 and 0.15). In Exp D Grouper beats LBDM on every
subset, *"supporting the idea that metrical parallelism has significant influence"* on Essen phrase structure; the
minimum F in a subset is usually zero, so *"average F score assesses an algorithm's general stability but is not a
reliable measure for predicting its behaviour on individual melodies."*

**[FACT, parameters, §5 and Appendix B]** The tuned LBDM parameters *"tend to confirm those recommended by
Cambouropoulos"* (pitch and rest weight 1/4, IOI weight 1/2); *"the inter-onset stream appears to be the most relevant
parameter"*. In Grouper's best settings the length weight was never zero, and in Exp D the optimal length correlates with
notes per phrase. Tables 5 to 8 print every tuned set (LBDM: three weights, two offsets, threshold, per excerpt and
level and per Essen subset; Grouper: optimal length, length weight, gap weight, *"phase3"* and *"phase4"* penalties — as
printed — with each set's average F).

**[FACT, §6, the authors' conclusions]** For offline use, *"Temperley's Grouper provides a well-balanced choice"*; an
LBDM-style approach would suit online settings but, as is, performs less well, and might improve with metric
information. Ambiguity is substantial even for simple folk songs, so measurements on single-reference corpora *"should be
interpreted cautiously"*; *"when ambiguity is not considered, the obtained measurements might appear overly
pessimistic."*

### The appendices (pp. 9–16)

**[FACT, Appendix A]** Selecting significant local maxima: Cambouropoulos (2001) is quoted as calling the peaks
*potential* boundaries, with the quotation's location given as *"page 290"* and a further remark at page 291; *"a large
number of algorithmic instantiations could be imagined"*. The authors' threshold heuristic rests on the observation that
segments rarely contain a single note or two. Figure 2 shows one threshold succeeding in one region of a profile and
failing in the two others; the point taken is that *"local peak-finding is difficult"*. The text refers to *"(c.f.
Appendix 6)"*; there is no Appendix 6 on the sixteen pages (the profiles are Appendix C).

**[FACT, Appendix C]** LBDM's tuned profiles for each excerpt at both levels, against the musicians' boundary
frequencies; their peaks are *"often not aligned"*, which the authors explain as *"the structure that is driving the
melodic segmentation process cannot be teased out from a mere local view of a melody's surface"*.

**[FACT, Appendix D]** Probabilistic fitness of a segmentation from the musicians' boundary counts: a normalised weight
vector *w*, fitness ∝ Π w_i^{s_i}, then a version also weighting the zeros. Two difficulties are named: the class
inequality between ones and zeros, and that *"the assumption that individual boundary locations can be independently
modeled breaks down"* (two musicians placing boundaries at adjacent locations 8 and 9). The file ends on page 16 with
this discussion; whether the appendix continued in another version is not known.

**[FACT, this sitting's arithmetic on the printed Table 3, recorded and not adjudicated]** The four averages of Exp B
minus Exp C over the ten excerpts are: Grouper phrase 0.167, Grouper sub-phrase 0.258, LBDM phrase 0.129, LBDM
sub-phrase 0.298. Three agree with the text's 0.17, 0.26 and 0.30; **LBDM's phrase-level drop computes to 0.13, against
the printed 0.15.** The paper does not say how its averages were taken. Also checked: Table 4's Grouper column agrees
with Table 8's per-subset average F to the two decimals printed, and Table 3's Exp B Grouper columns agree with Table 7
(whose sub-phrase rows are labelled *"motive"*).

## Measured results, as the paper states them

| What | Corpus | Metric | Value | Where |
|---|---|---|---|---|
| Musicians among themselves (Exp A) | 10 excerpts, 19 musicians, phrase / sub-phrase | average pairwise F, per excerpt | **0.14 to 0.82 / 0.35 to 0.80** | Table 3 |
| Grouper / LBDM, tuned per excerpt to its musicians (Exp B) | the same 10 excerpts | average F vs the musicians, per excerpt | Table 3 (above) | Table 3, Table 7 |
| Grouper / LBDM, tuned on Essen *All*, applied to the musician corpus (Exp C) | the same 10 excerpts | average F vs the musicians, per excerpt | Table 3 (above) | Table 3 |
| Grouper / LBDM, tuned per Essen subset (Exp D) | Essen *All*, 2612 songs, one reference each | average F | **0.62 ± 0.34 / 0.50 ± 0.31** | Table 4 |
| Drop from Exp B to Exp C | the 10 excerpts | average F, sub-phrase / phrase | stated **0.26, 0.30 / 0.17, 0.15** (Grouper, LBDM) | §5 |

**[FACT, how the figures stand under principle #20]** Exp B and Exp D report the best average F of a grid search on the
**same** data that is graded; Exp B fits each excerpt on that excerpt's own musicians' solutions, and the authors call
it a test of what an algorithm can do in principle, not a prediction. **Exp C is the one figure graded on data that did
not tune it** (Essen-tuned, musician-graded). No standard error of a difference and no significance test are reported;
the standard deviations are across reference segmentations, and some intervals pass beyond 0 or 1, which the authors
attribute to non-symmetric distributions and small numbers.

## Coupling facts (mandatory)

*Applied, as `reading_pass/axis_slice_reading_progress.md` §1 (c) reads the commission, to the axis's neighbour
relations: what the method needs from L0 and from the spine, and what it would hand on.*

**What it ASSUMES about its upstream.** **One melodic line** as a note list with pitch, onset and offset. Grouper also
needs **a beat list** (here generated from the notated meter); LBDM needs none. Both run on symbolic or performed MIDI.
The musicians were given the monophonic melody only, so even the Bach fugue and Haydn quartet excerpts were judged as
single lines, not inside their textures [the paper's own description of what subjects received].

**What it HANDS downstream.** A segment stream: one tiling of the line into non-overlapping contiguous segments, at a
chosen level. LBDM also exposes a graded boundary-strength profile before its peak step; Grouper exposes only its
optimum (the authors list the missing per-segment relevance as a drawback).

**Its own STATED SCOPE.** Monophonic melody; two levels instead of a hierarchy; no overlap; harmony deliberately kept out,
with segmentation imagined as a step **before** harmonic analysis; off-the-shelf use, not a ranking.

**Against the axis's neighbours, as `FRAMEWORK.md` states them** [checked after the paper]:
- **L0's *Given* line** (`FRAMEWORK.md` line 321) includes *"voice membership, metric position and bar"*, so the line and
  the beat list both algorithms need are given, not separated or inferred.
- **The axis's object.** The second-axis section grounds the axis in melodic phrases that *"tile only *within* one
  voice"*. This paper's segment stream is exactly such a within-line tiling, at two levels.
- **The order of harmony and segmentation.** The paper keeps harmony out by design and imagines segmentation feeding
  harmonic analysis. The framework places the decision of where phrases end at L3, after the harmonic spine, with the
  cadence weighed (line 575), and across the axes only published facts cross, neither re-deriving the other's (the
  boundary table's last row). A per-voice melodic segmentation that reads no harmony sits on the axis side of that row
  and hands across only what it publishes [reading]; nothing in the paper settles how such boundaries relate to L3's
  phrase ends.
- **Rests.** This paper's OOI is the rest between notes (*"offset-to-onset"*), a cue both algorithms read. The row 3
  extract records that paper's *ooi* as *"onset-to-offset interval"* — **a different quantity under the same
  abbreviation**, recorded and not adjudicated (see Finding 4).
- **DP-K (rivals in the same stream, each with its mass)** [reading]: both algorithms publish one segmentation. The
  authors themselves name the lack of a likelihood as a drawback and sketch a probabilistic fitness (Appendix D), so the
  requirement DP-K places on any adopted method is one this paper points toward rather than meets.

## What the voice-leading axis's detail specification could adopt, adapt, or must argue against

- **Adopt, as an evaluation design — judging a segmentation against several independent musicians, with their pairwise
  agreement as the reference ceiling.** Exp A's average pairwise F is the kind of annotator agreement principle #21 asks
  for, here for melodic phrase segmentation; its numbers are for this corpus, not this project's.
- **Adopt, as a design point to keep — the distinction between flexibility (tuned on the graded data) and stability
  (tuned elsewhere).** It is close to the fit/evaluation separation of principle #20, with a change of domain added;
  only Exp C's figures are of the second kind.
- **Adopt, as a candidate fact — two levels of melodic segmentation (phrase and sub-phrase).** The musicians agree more at
  one level or the other depending on the excerpt; a single level loses that.
- **Adapt — LBDM's peak step.** The paper confirms at the object that the original does not specify the threshold and
  shows one fixed threshold failing within a single profile (Appendix A). A specification adopting LBDM's profile must
  specify the decision step itself, or publish the graded profile instead.
- **Must argue against, or answer — the single-reference corpus as a target.** The paper's own conclusion is that
  single-reference figures understate an algorithm when the task is ambiguous; Essen-type figures carry no weight for the
  axis without a measurement on this project's material (#9, #21).
- **Must argue against — publishing one segmentation.** As in the DP-K item above.

## ★ Findings, routed and not applied

**(1) A multi-annotator melodic-phrase corpus exists and is public by the paper's own statement:** ten excerpts, nineteen
musicians, two levels, data at the address of footnote 7. It is small, mixes styles, and the melodies were judged out of
texture; whether this project holds it is **not checked**. Its pairwise-F figures (Exp A) are measured inter-annotator
agreement for melodic segmentation on ten excerpts, one of them Baroque (the Bach fugue) and one Classical (the Haydn
quartet). Routed to measurement design, as a possible
bracket for the axis's own agreement ceiling — not a gate corpus, and not a ceiling for this repertoire.

**(2) Only Exp C is a held-out figure; Exp B and Exp D are best-of-grid on the graded data** (principle #20). Any later
citation of Grouper's or LBDM's accuracy from this paper carries that qualification. Routed to measurement design.

**(3) A printed average that the printed table does not reproduce:** LBDM's phrase-level drop from Exp B to Exp C
computes to 0.13 from Table 3, against 0.15 in the text; and the text refers to an "Appendix 6" the file does not
contain. Neither figure is on a citation list, so no DIVERGES verdict arises; recorded so a later citation does not
repeat the 0.15 without it.

**(4) OOI means two different things in two of the slice's papers.** Here it is *offset-to-onset* (the rest); the row 3
extract records Rodríguez-López et al.'s *ooi* as *onset-to-offset*. The row 3 extract's bracketed reading that a rest is
recoverable as IOI minus OOI rests on its paper's definition, not this one's. Recorded, not written into row 3's extract;
routed to row 3's owed second extraction and to whichever reading settles the cue set.

**(5) For row 1's owed second extraction — a fourth citation of LBDM.** This paper's reference list gives *"Proceedings
of the International Computer Music Conference (ICMC01), Havana, Cuba."* with no pages, and Appendix A cites a quotation
at *"page 290"* and a remark at page 291. Row 2's and row 3's papers give pages 17–22 and 232–235 respectively [relayed —
row 3's extract records both; row 2's was not read in this sitting]. All are citations, not read at row 1's object.
Routed to row 1's second extraction. This paper also confirms, at its object, that LBDM's threshold is unspecified —
consistent with row 1's extract finding no peak rule [relayed through row 3's extract].

**(6) For DP-K's ground, a related observation, no contradiction asserted** [reading]: in Exp B a single tuned
segmentation's average F against the nineteen musicians exceeds the musicians' own pairwise average on several excerpts
(for example excerpt 4, phrase: Grouper 0.72 against 0.57). A segmentation fitted to many annotators can sit closer to
each of them than they sit to one another; this is a fitted, in-sample figure (Finding 2) and is not a measurement of
the kind DP-K cites. Recorded so the axis's measurement design meets it.

**(7) No falsifier.** Nothing read contradicts a CHOSEN design point. DP-J is not touched (the paper keeps harmony out).
Its within-line tiling agrees with the second-axis section's ground. The DP-K items are requirements on how a method would
be adopted. **No STOP fires** under the commission's §6.

## Centrality

**NOT CENTRAL, by this reading** [reading, open to the user]. It adds no method of its own: its two algorithms are rows 1
(LBDM) and Grouper, which reaches the slice through rows 2 and 3 as a comparison model; its threshold heuristic is a
stated stopgap. What it adds is an **evaluation design** — multi-annotator ground truth, an agreement ceiling, the
flexibility/stability split — and those go to measurement design rather than to the axis's choice of method. **No second
extraction is owed** under the commission's §4 on that ground. If the user or a later reading judges the evaluation design
load-bearing for the axis's choice, the centrality is reopened and a second extraction becomes owed.

## What this extract does NOT do

It derives no specification statement, amends no document (the extracts of rows 1, 2 and 3 included), opens no code,
touches no measurement tool, corpus or golden, writes no open-items row and allocates no decisions-register identity. It
does not follow the paper's references or fetch the data of footnote 7.

## The read-back, recorded

After the sections above were written, the text was read back against the page images and the text layer. The quoted
strings were checked by a read-only script against the text layer (ligatures and line-end hyphens normalised): every
quotation was found except three misses of form, each checked by hand — *"off-the-shelf"* (a line-end hyphen the layer
drops), the six-parameter list (a footnote marker inside it), and *"overly pessimistic"* (the layer reads
*"neasurements"* where the page image prints *"measurements"*); a fourth, the Exp A sentence, misses only because the
layer drops the F̄ symbol, and its two parts were found. *"ilkd02.dvi"* is from `pdfinfo`, not the page text.
**Changed at the sweep:** Finding 1 first said the musician corpus held *"two Baroque excerpts"*; Haydn's quartet is
Classical, so it now names one Baroque and one Classical excerpt — a count not derived from the object, caught before
landing. *"exactly the kind of per-axis agreement principle #21 asks for"* became *"the kind of annotator agreement"*;
*"the fit/evaluation separation of principle #20 under other names"* became *"close to"* it, the stability test also
changing domain; a sentence on Exp B's fitting data was rewritten to say what it fits. The Table 3 values were entered from the high-resolution
image and re-checked against the layout text layer. The quotations from `FRAMEWORK.md` were checked at that file (line
321, line 575 and its paragraph, the second-axis section, the boundary table). The file was swept for absolutes (only,
never, every, all, none, whole, exactly, entirely and the like) and each hit read at its line; *"the one figure graded on
data that did not tune it"* is bounded to the four experiments; *"every subset"* (Exp D) is the five rows of Table 4;
*"exactly such a within-line tiling"* is the paper's own definition of a segment stream; *"All sixteen"* is the sixteen
images checked present.

---

*Provenance: written 2026-12-01 by the Cowork sitting booted on
`records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_seventy_eight.md`. The paper was read as page
images rendered from a staged copy in the container. Every value above is the paper's own (#17f, D-431), except the four
Exp B minus Exp C averages, which are this sitting's arithmetic on the paper's printed Table 3.*
