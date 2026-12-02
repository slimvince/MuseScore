# EXTRACT — Cenkerová, Hartmann & Toiviainen, "Crossing Phrase Boundaries in Music" — the voice-leading axis's slice, row 7, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ WHOLE AT THE OBJECT (2026-12-01).** Written in the form of
> `cowork_reading_pass_commission_2026_08_30.md` §4 as `reading_pass/axis_slice_reading_progress.md` §1 (c) carries it
> (the commission itself not re-read in this sitting), for the voice-leading axis's reading slice
> (`cowork_axis_slice_derivation_2026_12_01.md`, row 7), in the order of the progress file's §2.
>
> **The grade.** The PDF has 6 pages, established at the tool (`pdfinfo`: "Pages: 6"). All six were rendered as page
> images in the container and read; the six images were checked to be present (six files, `pg-1.png` to `pg-6.png`),
> not only the call's success. Table 1 was re-rendered at a higher resolution and read again, and checked against the
> layout text layer. The text layer (`pdftotext`) was otherwise used only to check quotations and to search for words.
> **No relay, no web-fetch read.** Page numbers are the printed proceedings pages, SMC2018 66 to 71.
>
> **Why this paper.** Row 7 of the axis's slice, ADMITTED as *"A phrase-boundary model "based on the idea that melodic
> phrases tend to consist of notes, which increase rather than decrease in length towards the phrase end", and a
> meta-classifier combining it with others."* (the derivation's row 7, citing search list §1.8). The held file is
> `docs/research_papers/smc_2018_005.pdf`, the name the search list's URL ends in [relayed from entry 1379 §3 step 3];
> **page 1 confirms it**: title, the three authors with their affiliations, and the footer *"SMC2018 - 66"*.
>
> **Independence.** No earlier extract of this paper exists in `reading_pass/extracts/` or
> `reading_pass/extracts_second_pass/` (both listings read in this sitting). Before opening this paper, this sitting
> read the row 3 extract (Rodríguez-López, Volk & Bountouridis 2014) as the model of the form. That extract describes
> LBDM and Grouper, which this paper also runs, so where the two touch those models this reading is **not independent of
> row 3's**. After the paper was read, row 6's extract (Höthker, Thom & Spevak) was searched, not read whole, for its
> Essen figures, to check this paper's citation of it (finding 4). The row 1 and row 2 extracts were not read in this
> sitting. `FRAMEWORK.md` was not opened in this sitting; its words below are relayed from the row 3 extract.
>
> **This extract derives no specification statement, amends no document, opens no code and writes no open-items row or
> decisions-register entry.**

## Identity

Z. Cenkerová (Slovak Academy of Sciences), M. Hartmann and P. Toiviainen (University of Jyväskylä), "Crossing Phrase
Boundaries in Music". Proceedings of the Sound and Music Computing Conference 2018 (running footer *"SMC2018"*), pages
66–71. Licensed CC BY 3.0 Unported (p. 66 footnote).

**File:** `docs/research_papers/smc_2018_005.pdf` (358,930 bytes at the staging result).

## Claims, labeled

### Purpose (abstract and §1, pp. 66–67)

**[FACT, abstract]** A new model for segmenting symbolic music into phrases, *"based on the idea that melodic phrases tend
to consist of notes, which increase rather than decrease in length towards the phrase end."* It *"relies only on temporal
information about note onsets"*; boundaries are predicted *"at those points in a melody where the difference between
subsequent note-to-note intervals reaches minimal values."* On its own the model *"is parameter-free, does not require
adjustments to fit a particular dataset, and is not biased towards metrical music."* It is compared with LBDM and
Grouper; meter and pauses are investigated as two further predictors; all are integrated in a meta-classifier.

**[THEORY, cited by the authors]** GTTM's Grouping Preference Rules (Lerdahl & Jackendoff 1983) — slur/rest (GPR 2a),
inter-onset interval (2b), register, dynamics, articulation, length (3a–3d), symmetry (5), motivic similarity (6). In
listening experiments the effects of long IOIs and rests were *"typically found stronger than those of pitch changes"*
(the authors cite Deliège 1987, Frankland & Cohen 2004, Peretz 1989). Performers lengthen phrase-final notes and insert
micropauses (Friberg et al. 1998); the authors note Cambouropoulos (2001) suggests it is sometimes the penultimate note.

**[FACT, §1]** The pattern the model rests on *"is best seen on simple recitative songs, such as Gregorian chant."* The
authors' stated aim: *"a parsimonious, general, parameter-free model"*.

### Related work (§2, p. 67)

**[FACT]** Existing symbolic melodic segmentation models are *"largely limited to monophonic data"*. **LBDM**
(Cambouropoulos 2001): change and proximity rules over pitch, IOI and rest intervals; *"The default settings for the
relative weights of pitch, IOI, and rest intervals are set to .25, .5, and .25, respectively"*; a profile of border
strengths, thresholded. Thom et al. (2002) optimised it over a grid on over 2600 Essen songs, best mean F **.50**;
Pearce et al. (2010), 1705 Essen songs, default weights and threshold .05, mean F **.63**. **Grouper** (Temperley 2001):
gap score = sum of IOI and OOI, where OOI is the *"offset-to-onset interval"* of two consecutive notes; a logarithmic
length penalty around an optimal length *"set by default to 8"*; a penalty for phrases not metrically "in phase", using
the Meter Program's beat list. Thom et al. (2002): mean F **.62**; Pearce et al. (2010): **.66**.

### The new model, ΔIOI (§3, pp. 67–68)

**[FACT]** Boundaries are selected from differences between successive IOIs, *"second-order differences between note
onset times. OOIs are not considered; any note followed by a pause is treated as if it was lengthened by the duration of
the pause."* Candidates are only negative differences, *"transitions where a longer IOI is followed by a shorter IOI."*

**[FACT, the decision rule]** Because boundaries at every negative ΔIOI would oversegment, and the largest negative ΔIOIs
are expected at phrase ends, *"we considered only the lowest value of ΔIOI in each song."* Any equal value elsewhere in
the song is also chosen. So the binary ΔIOI model places boundaries only at the song's single lowest ΔIOI value and its
ties [FACT, as the rule is printed].

**[FACT, Figure 1, checked by this sitting's arithmetic]** "Happy Birthday" in 3/4: onsets 0, 0.75, 1, 2, 3, 4, 6, 6.75,
7, 8, 9, 10 beats; IOIs 0.75, 0.25, 1, 1, 1, 2, 0.75, 0.25, 1, 1, 1; ΔIOI −0.5, 0.75, 0, 0, 1, **−1.25**, −0.5, 0.75, 0, 0.
Each printed ΔIOI equals the next IOI minus the current one. The boundary falls before the second dotted note (the
note at onset 6), splitting the excerpt into two six-note groups.

### Method (§4, pp. 68–69)

**[FACT] Dataset (§4.1).** The Essen Folksong Collection, *"a set of 6,236 mostly Germanic folksongs in symbolic format,
with phrases annotated by music experts"*; *"simple diatonic melodies with a clear metrical structure."* The authors name
the disadvantage: findings *"cannot be generalized to other music styles and traditions."* **[FACT, a difference inside
the paper, recorded and not adjudicated]** The abstract says the model was tested *"on a set of 6226 songs"*; §4.1 gives
the collection as 6,236. Whether all of it was used is not stated.

**[FACT] Common output (§4.2).** Every model returns a binary vector of boundaries and non-boundaries; *"We assumed there
was always a boundary before the first note onset of every song."* The matching rule between predicted and annotated
boundaries (exact or with a tolerance) is **not stated** (text-layer search: no hit for *toleran*).

**[FACT] The eight models (§4.2.1–4.2.2).**
1. **LBDM**, MIDI Toolbox version, *"optimized for the Essen dataset"*: w1(pitch) = .10, w2(IOI) = .23, w3(rest) = .67,
   threshold .20, found by a Genetic Algorithm minimising the negative mean per-song F-measure. The authors note the
   optimum gives *"the lowest weight to the pitch rule"*.
2. **Grouper**, Temperley's original code, with (2a) and without (2b) the Meter Program's beat list; the variant without
   uses only IOIs, OOIs and a preferred phrase length.
3. **Meter**: Temperley's Meter Program alone, its beat list shifted cyclically so the first strong (level 4) beat falls
   at the first onset; a boundary at every note with a level-4 onset.
4. **Pause**: *"a simple all-or-nothing rest rule reminiscent of GPR 2a"* — a boundary after any pause.
5. **ΔIOI**, §3's model.
6. **Meter Finder** (Toiviainen & Eerola 2005): autocorrelation classifies double or triple meter; a boundary every 8 or 6
   beats from the first onset; a predicted boundary not on a note onset is left out.
7. **ΔIOI OR Meter Finder OR Pause**: the disjunction of 5, 6 and 4, *"expected to enhance recall."*
8. **Compound Model**: logistic regression as a meta-classifier over the binary outputs of 1, 2a, 2b, 3, 4, 5 and 6 and
   probabilistic versions — *LBDM(prob)*, the strength profile before thresholding; *Meter(prob)*, the exponential of
   the beat-level values, shifted as in 3; *Meter Finder(prob)*, a three-level profile (weights 1, .66, .33 at every 16th,
   8th and 4th beat in double meter; 12th, 6th and 3rd in triple), counted only on note onsets; *ΔIOI(prob)*, all ΔIOI
   values with positive ones replaced by zeros. Model selection: *"an exhaustive search for the best fit out of each
   possible combination of the 14 models (7 binary, 4 probabilistic, 3 interactions)"* by log likelihood, penalised by
   AIC and BIC. The three interactions are not named. The lowest-AIC model combined all except binary ΔIOI; the
   lowest-BIC model *"excluded the binary versions of LBDM and ΔIOI"* and is the one reported. How the regression's
   per-note output was turned into the binary vector (its decision threshold) is **not stated**.

**[FACT] The overfitting check (§4.2.2, model 8).** *"10 times 10-fold cross-validation on the compound model"*: mean F
*"very similar to the one reported (mean F = .76; min = .75, max = .78)."* And: *"this cross-validation analysis, as
well as the AIC/BIC calculations, was computed for concatenated data from all songs."*

### Results (§5, pp. 69–70)

**[FACT] The premise test (§5.1, Figure 2).** Over all phrases of the collection, the number of note onsets per annotated
phrase ranges **2 to 49, median 8**, *"suggesting that the songs have sometimes been segmented on different hierarchical
levels."* Each phrase's IOI vector (an added note closing the last IOI: the next phrase's first onset, or a phantom note at
the song's end) was divided by the number of note onsets in the phrase and interpolated to 100 points; the IOIs
*"displayed an ascending tendency at the ends of phrases."* Figure 2 shows the median and the middle 20 % to 80 % bands;
no number for the rise is printed. This descriptive test was made on the same collection the models are evaluated on.

**[FACT, Table 1]** Mean precision, recall and F, as printed; the heavy rule splits *"existing models (top)"* from *"new
approaches (bottom)"*, each group sorted by F:

| Model | Precision | Recall | F |
|---|---|---|---|
| Grouper with Meter | .77 | .73 | .74 |
| Grouper without Meter | .68 | .66 | .66 |
| LBDM | .81 | .60 | .65 |
| Meter | .59 | .70 | .61 |
| Pause (GPR 2a) | **.98** | .48 | .60 |
| Compound (BIC) | .92 | .68 | **.75** |
| ΔIOI OR Meter Finder OR Pause | .64 | **.81** | .68 |
| Meter Finder | .70 | .64 | .64 |
| ΔIOI | .79 | .54 | .58 |

**[FACT, this sitting's arithmetic on the printed values, recorded so the table is not misread]** F is not recomputable
from the printed mean P and R (Compound: 2 · .92 · .68 / 1.60 = .78, printed .75; ΔIOI: .64, printed .58), so the F column
is a mean of per-song F values, as LBDM's optimisation objective is described.

**[FACT, significance]** Paired two-sample sign tests on per-song F for the 7 binary models: of 21 pairs, three are not
significant at α = .001 (LBDM–Meter Finder, Meter–Pause, Grouper–Meter Finder; which Grouper version is not said). *"The
Compound performed significantly better than any other model, based on the sign test results."*

**[FACT, §6, the authors' reading]** (1) ΔIOI *"does not on its own reach the performance of LBDM and Grouper"*; its
simplicity and versatility partly compensate. The pitch weight's minimality *"supports the importance of timing over
pitch"*. (2) GA-optimised LBDM beat Pearce et al. (2010) and Thom et al. (2002); Grouper's .74 is *"considerably higher"*
than their .62 and .66. (3) Pauses are highly reliable border indicators in Essen (Pause's precision .98); the authors
add that rests in folk transcriptions are sometimes a transcriber's convention or a breathing point (citing
Rodríguez-López 2016) and call for checking transcriptions against performances. (4) Metrical symmetry predicts Essen's
phrase layout; Meter Finder beat Meter; *"Modifying the model to include imperfectly aligned note onsets resulted in
improved recall, but lower precision, with similar F-scores"* (figures not printed). (5) The disjunction beat every
individual model except Grouper with Meter and had the highest recall. (6) The Compound had the best F, its slightly lower
recall than Grouper with Meter *"balanced out by a considerable improvement in precision."* (7) The selected model is
*"still relatively high-dimensional and thus difficult to interpret"*; feature selection is future work.

**[FACT, §7]** Temporal information alone is *"a valid approach"*; the findings *"are limited to European
ethnomusicological material."*

**[FACT, not stated] The relation between fitting data and evaluation data.** LBDM's weights and threshold were fitted by
the GA to the Essen data on which its .65 is reported. The Compound's model search ran on all the data; the
cross-validation was run on *"concatenated data from all songs"*, so whether a fold could split a song is not said, and the
model search was not repeated inside the folds. Grouper, Meter, Pause, ΔIOI and Meter Finder carry no fitted parameter
on this data, as described (Grouper with its defaults, as far as stated). (Text-layer search: no hit for *held* or *test
set*; the *fold* hits are the cross-validation above.)

## Measured results, as the paper states them

| What | Corpus | Metric | Value | Where |
|---|---|---|---|---|
| Compound (BIC), logistic regression, model searched and fitted on all data | Essen (6226 or 6,236 songs; see the claims), expert phrase annotations | mean P / R / F | **.92 / .68 / .75** | Table 1 |
| Compound, 10 × 10-fold CV on concatenated notes, model selection not nested | the same | mean F (min, max) | **.76 (.75, .78)** | §4.2.2 |
| ΔIOI (no parameters) | the same | mean P / R / F | **.79 / .54 / .58** | Table 1 |
| ΔIOI OR Meter Finder OR Pause | the same | mean P / R / F | **.64 / .81 / .68** | Table 1 |
| LBDM, GA-optimised on the same data | the same | mean P / R / F | **.81 / .60 / .65** | Table 1 |
| Grouper with / without Meter | the same | mean F | **.74 / .66** | Table 1 |
| Pause | the same | mean P / R / F | **.98 / .48 / .60** | Table 1 |
| Meter / Meter Finder | the same | mean F | **.61 / .64** | Table 1 |

The Compound and LBDM figures carry the qualification of the *not stated* paragraph closing the claims section
(principle #20).

## Coupling facts (mandatory)

*The commission's coupling paragraph speaks of "one layer"; the axis has no layers yet. Applied, as
`reading_pass/axis_slice_reading_progress.md` §1 (c) reads it, to the axis's own neighbour relations: what the method
needs from L0 and from the spine, and what it would hand on.*

**What it ASSUMES about its upstream.** **One melodic line.** ΔIOI needs **note onsets only**; a rest is folded into the
preceding IOI. The other models need, in addition: rests (Pause; LBDM's rest interval; Grouper's OOI), pitch (LBDM, the one model the paper describes as reading pitch),
and a **metrical grid that the models compute themselves** — Temperley's Meter Program, or Meter Finder's autocorrelation
classification into double or triple meter — anchored at the first onset. The Compound needs **a phrase-annotated corpus**
to fit its regression, and LBDM's optimised setting needs one to fit its weights. **The words *harmony*, *chord*, *key*,
*voice* and *polyphony* do not occur in the paper** (text-layer search, whole-word for *key*). Nothing is said about a line
inside a texture.

**What it HANDS downstream.** Every model: **a binary boundary vector** over the notes, with a boundary assumed before the
first note. The four probabilistic variants are **graded profiles** used only as regression inputs. The Compound's
regression yields a per-note fitted value, but only its binary result is reported, by a threshold not stated. **One level**
of phrasing is evaluated, against Essen's one level — which the authors themselves suspect mixes hierarchical levels
(phrase lengths 2 to 49 onsets).

**Its own STATED SCOPE and limits.** Monophonic European folk song (the Essen collection); timing information only for
ΔIOI; the Compound high-dimensional; rests in folk transcriptions possibly a notational convention.

**Against the axis's neighbours, as `FRAMEWORK.md` states them** [relayed from the row 3 extract; `FRAMEWORK.md` not
opened in this sitting]:
- **L0's *Given* list** includes *"voice membership, metric position and bar"*. So the metrical grid the paper's Meter and
  Meter Finder models compute is, in this project, given rather than inferred [reading]: a specification adopting the
  metrical cue would read L0's published metric position rather than re-derive one, under the fact-publication corollary
  (`CLAUDE.md`). The per-voice line is likewise given without a separation stage.
- **The axis's object.** The second-axis section grounds the axis in melodic phrases tiling within one voice. The paper's
  models segment one line, so the output form agrees with a per-voice catalogue of spans.
- **L3's phrase ends.** `FRAMEWORK.md` says *"the notated cues lead among the evidence"* for where phrases end at L3. This
  paper's Pause result (precision .98 on Essen) is a measured instance of a notated cue — the rest — predicting expert
  phrase ends on monophonic folk song, with the authors' own caution that the rest may be a transcriber's convention. The
  relation between per-voice melodic boundaries and L3's published phrase ends stays where row 1's extract routes it
  [relayed through row 3's extract]; this paper adds nothing that settles it.
- **DP-K (rivals in the same stream, each with its mass)** [reading]: every reported output is binary, and ΔIOI's rule
  keeps only the song's lowest value. A specification adopting the cue would keep the graded profile (the paper's
  ΔIOI(prob)) rather than the argmin. The Compound's logistic regression gives a per-note value on a probability scale,
  but the paper reports no calibration of it.

## What the voice-leading axis's detail specification could adopt, adapt, or must argue against

*(The charter: `FRAMEWORK.md` §5, "The second axis", relayed from the row 3 extract — the accepted melodic phrase, chord
voicing and arrangement, part-writing, the stock eighteenth-century outer-voice patterns; the boundary row: published
facts only across the axes.)*

- **Adopt or argue against, as a candidate per-line cue — the signed second-order IOI difference (ΔIOI), with rests
  folded into the preceding IOI.** It encodes phrase-final lengthening, keeping only longer-then-shorter transitions.
  How far it differs from LBDM is not settled here: this paper describes LBDM's Change Rule as grading *"the degree of
  change between the two intervals"* and its Proximity Rule as favouring the larger interval, which together already
  respond to a long IOI followed by a shorter one. The comparison belongs at row 1's object, whose extract was not read
  in this sitting. Its graded form, ΔIOI(prob), is the form that fits DP-K.
- **Adapt — the decision rule.** The rule of *"only the lowest value of ΔIOI in each song"* ties the number of boundaries to ties of one
  global minimum. That suits short folk songs; for long movements with many phrases it cannot place more than the ties of
  one value [reading, from the rule as printed]. A specification adopting the cue would need a local decision, or none
  (publish the profile).
- **Adopt, as a candidate combination — a probabilistic meta-classifier over binary and graded cue profiles, with model
  selection by BIC.** It is a second combination shape beside row 3's relevance-weighted Viterbi search; it combines per
  note, with no segment-level prior. Its fitted weights would be fitted under the fit gates with declared held-out data
  (#20) on this project's material (#9).
- **Adapt — the metrical cue.** The paper infers metre per song; in this project metric position is given at L0, so the
  cue would be read from L0's output, not re-derived (#6, the fact-publication corollary) [reading].
- **Must argue against, or answer — the evaluation basis as a ceiling or target.** Monophonic Essen folk song; one level of
  annotation, possibly mixing levels; no matching tolerance stated; LBDM's and the Compound's figures fitted on the
  evaluation data; the Compound's cross-validation over concatenated notes with model selection outside it. Its figures
  carry no weight as accuracies for the axis without a measurement on this project's material (#9, #20, #21).

## ★ Findings, routed and not applied

**(1) The Compound's .75 and LBDM's .65 are not held-out figures (#20).** LBDM's weights were fitted by the GA to the same
Essen data; the Compound's model search and fit used all the data, and its 10 × 10-fold check ran on concatenated notes
with the search outside the folds. ΔIOI, Pause, Meter, Meter Finder and Grouper (with its defaults, as far as stated) carry
no fitted parameter on this data. Routed to measurement design.

**(2) Three printed points, recorded at the object and not adjudicated:** the abstract's 6226 songs against §4.1's 6,236;
the Table's .75 against the cross-validation's *"mean F = .76"*, called *"very similar to the one reported"*; and no stated
matching tolerance or regression threshold. None is a load-bearing figure on a citation list, so no DIVERGES verdict
arises.

**(3) Essen phrase lengths, measured by the authors: 2 to 49 note onsets per phrase, median 8**, read by them as mixed
hierarchical levels. Relevant to any use of Essen as an off-repertoire bracket (named by row 2's finding 2 [relayed from
the progress file's row 2 line]). Routed to measurement design.

**(4) For row 6 — a citation consistent with row 6's paper, giving a venue and year its file does not print.** This
paper's reference [19] is *B. Thom, Ch. Spevak, and K. Hötker, "Melodic segmentation: evaluating the performance of
algorithms and musical experts", Proc. Int. Computer Music Conference (ICMA 2002), San Francisco, 2002, pp. 65–72*. Its
text credits Thom et al. (2002) with over 2600 Essen songs, LBDM best mean F .50 and Grouper .62; row 6's extract records
Essen *All* as 2612 songs with Grouper 0.62 ± 0.34 and LBDM 0.50 ± 0.31 (its Table 4) [checked by search of row 6's
extract]. The author order and the spelling *Hötker* differ from row 6's page 1 as its extract records it (*Höthker,
Thom, Spevak*). A citation, not established at row 6's object; recorded here, not written into row 6's extract or the
progress table.

**(5) For row 1's owed second extraction — a fifth citation of LBDM's venue.** Reference [4]: *Proc. Int. Computer Music
Conference (ICMA 2001), San Francisco, 2001, pp. 17–22*. The pages agree with row 2's citation; the place differs from row
6's *Havana* [both relayed from the progress file's row 3 and row 6 lines]. Also this paper's statement of LBDM's default
weights (.25 pitch, .5 IOI, .25 rest), for comparison at row 1's object. Routed to row 1's second extraction.

**(6) For row 3's owed second extraction — OOI is again the rest.** This paper defines Grouper's OOI as the
*"offset-to-onset interval"*, as row 6's paper does, where row 3's paper's *ooi* is onset-to-offset [relayed from the
progress file's row 6 line]. Routed to row 3's second extraction.

**(7) No falsifier.** Nothing read contradicts a CHOSEN design point. DP-J (phrase boundaries are not harmonic boundaries)
is not touched, since the paper uses no harmony. The DP-K item above is a requirement on how a specification would adopt
the cue, not a contradiction of the design point. **No STOP fires** under the commission's §6 [relayed: the commission not
re-read in this sitting].

## Centrality

**CENTRAL** for the axis's melodic phrase [reading, open to the user]. It has a method of its own — a per-line cue
(phrase-final lengthening as a signed second-order IOI difference, with a descriptive test of its premise on the
corpus) and a second combination shape (a probabilistic meta-classifier over binary and graded profiles) beside row 3's.
That puts it in the class of rows 1 to 3 rather than row 6, whose verdict rested on having no method of its own. **The
doubt, stated:** how far the cue differs from LBDM's IOI rules is not settled (the adopt list's first item). What would
make it not central: a finding at row 1's object that the cue adds nothing to LBDM's change and proximity rules, together
with a ruling that the combination adds nothing to row 3's architecture. **A second independent extraction is owed** under the commission's §4 and is a separate later act; it has
not been performed.

## What this extract does NOT do

It derives no specification statement, amends no document (rows 1, 3 and 6's extracts included), opens no code, touches
no measurement tool, corpus or golden, writes no open-items row and allocates no decisions-register identity. It does not
follow the paper's references, and it does not establish Meter, Meter Finder or Grouper beyond what the six pages print.

## The read-back, recorded

After the sections above were written, the text was read back against the page images and the text layer; the quoted
strings were checked by a read-only script against the text layer (line-end hyphens and line breaks normalised), and the
file was swept for absolutes (only, never, every, all, none, whole, complete, exhaustive, entirely and the like), each hit
read at its line.

**The quotation check,** run on the first draft and again on the corrected file: every quotation from the paper was found, except one that the script missed
for a reason of form and that was checked by hand: *"a simple all-or-nothing rest rule reminiscent of GPR 2a"*, where the
text layer joins a line-end hyphen inside the compound (*"all-ornothing"*), and the page image (p. 68) reads
*all-or-nothing*. Four other misses are not quotations from the paper: the derivation's row 7 wording, quoted from that
file; the two `FRAMEWORK.md` phrases, relayed from the row 3 extract, which checked them at that file; and *"only the
lowest value of ΔIOI in each song"*, which the first draft opened with a capital letter, now corrected.

**A degradation tell, caught before landing.** The first draft said, in the adopt list and in Centrality, that rows 1
to 3 do not state the ΔIOI cue *"in this form"* because LBDM's proximity rule and Grouper's gap score *"are first-order"*.
That rested on extracts not read in this sitting, and this paper's own description of LBDM's Change Rule (*"the degree of
change between the two intervals"*) contradicts the *first-order* part for IOI. Both places now state the open question
and route it to row 1's object; the centrality reading now carries the doubt.

**Changed at the absolutes sweep:** *"pitch (LBDM only)"* was narrowed to the one model the paper describes as reading
pitch, since the paper does not describe the Meter Program's inputs. **Kept, with their reach:** *"All six"* (the six page
images, checked present); *"Every model returns a binary vector"* and *"Every model: a binary boundary vector"* (§4.2,
*"all models were set up to return a binary vector"*); *"all are integrated"* (the abstract's *"integrated all
approaches"*); *"combined all except binary ΔIOI"* (§4.2.2's wording); *"Over all phrases"* (§5.1's *"all phrases of the
Essen collection"*); *"ran on all the data"* (§4.2.2, *"concatenated data from all songs"*); *"every reported output is
binary"* (Table 1 reports binary outputs only); *"the words … do not occur"* and *"the paper uses no harmony"* (the
text-layer search over the six pages); *"beat every individual model except Grouper with Meter"* (§6 point 5, and Table 1
agrees); the paper's own *"any other model"* and *"exhaustive search"*.

---

*Provenance: written 2026-12-01 by the Cowork sitting booted on
`records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_seventy_nine.md`. The paper was read as page
images rendered from a staged copy in the container. Every value above is the paper's own (#17f, D-431), except the F
recomputations under Table 1 and the Figure 1 difference check, which are this sitting's arithmetic on the paper's printed
values.*
