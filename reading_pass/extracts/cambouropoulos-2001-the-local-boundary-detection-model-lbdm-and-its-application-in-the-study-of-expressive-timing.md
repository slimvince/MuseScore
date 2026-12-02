# EXTRACT — Cambouropoulos, "The Local Boundary Detection Model (LBDM) and its Application in the Study of Expressive Timing" — the voice-leading axis's slice, row 1, first pass, AT THE OBJECT

> **STATUS: FIRST-PASS EXTRACT, READ WHOLE AT THE OBJECT (2026-12-01).** Written under
> `cowork_reading_pass_commission_2026_08_30.md` §4, for the voice-leading axis's reading slice
> (`cowork_axis_slice_derivation_2026_12_01.md`, row 1).
>
> **The grade.** The PDF has 4 pages, established at the tool (`pdfinfo`: "Pages: 4"). All four were rendered as
> page images in the container and read; the four images were checked to be present (four files, `pg-1.png` to
> `pg-4.png`), not only the call's success. The text layer (`pdftotext`) was used only to check the wording of
> quotations against the images. **No relay, no web-fetch read.** The paper prints no page numbers, so locations are
> given as PDF page and section.
>
> **Why this paper.** Row 1 of the axis's slice, ADMITTED because it is *"a model for "the detection of local
> boundaries in a melodic surface" used "for musical segmentation" — a method for the melodic phrase"*.
>
> **Independence.** No earlier extract of this paper exists in `reading_pass/extracts/` or
> `reading_pass/extracts_second_pass/` (both listings read in this sitting). Before reading the paper this sitting
> had read the axis charter only as the derivation's §1 quotes it; after reading the paper it read `FRAMEWORK.md`
> §5 at L0, L3, the second-axis section, the NOT A LAYER list and the boundary table, to write the sections that
> relate the paper to the charter.
>
> **This extract derives no specification statement, amends no document, opens no code and writes no open-items
> row or decisions-register entry.**

## Identity

Emilios Cambouropoulos, "The *Local Boundary Detection Model (LBDM)* and its Application in the Study of Expressive
Timing". Austrian Research Institute for Artificial Intelligence, Vienna (p. 1).

**Venue and year are not printed on the four pages.** The PDF's metadata gives the subject "Paper Session 20:
Expression 1" and a creation date of 2001; the latest reference is Widmer 2001, *Proceedings of the International
Computer Music Conference (ICMC'2001)* (p. 4). The year 2001 in this file's name rests on those two, not on a
printed date; the venue is **not established** here.

**File:** `docs/research_papers/local-boundary-detection-model-lbdm-and-its-application.pdf` (309,854 bytes at the
staging result).

## Claims, labeled

### The model (§2.1, pp. 1–2)

**[FACT, abstract, p. 1]** The model *"enables the detection of local boundaries in a melodic surface and can be
used for musical segmentation"*.

**[FACT, §2.1, p. 1]** LBDM *"calculates boundary strength values for each interval of a melodic surface according
to the strength of local discontinuities; peaks in the resulting sequence of boundary strengths are taken to be
potential local boundaries."*

**[FACT, §2.1, p. 1]** Two rules. *Change rule*: *"Boundary strengths proportional to the degree of change between
two consecutive intervals are introduced on either of the two intervals (if both intervals are identical no boundary
is suggested)."* *Proximity rule*: *"If two consecutive intervals are different, the boundary introduced on the
larger interval is proportionally stronger."* The change rule needs only two entities; the proximity rule at least
three.

**[FACT, §2.1, p. 1]** The author's ground for the model against Gestalt-based models (Tenney & Polansky 1980;
Lerdahl & Jackendoff 1983): those detect no boundary in the rhythmic sequence printed on p. 1 *"even though a
listener easily hears a possible point of segmentation"*. **[FACT, as the author's claim; not shown in this paper]**
that both those models *"are special cases of the proposed model"*, demonstrated, the author says, for an earlier
version (Cambouropoulos 1996, 1997).

**[FACT, §2.1, p. 1]** What the refined version adds over the earlier one: it *"can be applied on any performed
melodic sequence (not only on quantised score-like representations)"*, and it takes into account the *degree of
change* between intervals, *"this way boundaries can be determined at various hierarchic levels"*. **[The
hierarchic-levels claim is the author's; no hierarchical result is reported in the paper.]**

**[FACT, the boxed algorithm, p. 2]** The algorithm, as printed:
- A melodic sequence is converted into independent interval profiles *P_k* for *pitch* (pitch intervals), *ioi*
  (inter-onset intervals) and *rest* (*"calculated as the interval between current offset and next onset"*).
- Upper thresholds cap interval size, *"e.g. the whole-note duration or 3 seconds for ioi & rest and the octave for
  pitch"*; larger intervals are truncated to the maximum.
- Degree of change between successive interval values: *r = |x_i − x_{i+1}| / (x_i + x_{i+1})* if
  *x_i + x_{i+1} ≠ 0*, and 0 if both are 0. *"A small value may be added to the size of all the intervals, e.g. 1
  semitone to pitch intervals, so as to avoid irregularities introduced by intervals of size 0."*
- Boundary strength for interval *x_i*: *s_i = x_i · (r_{i−1,i} + r_{i,i+1})*.
- Each profile's strength sequence is normalised to [0, 1]; the overall profile is a weighted average, *"weights used
  in current experiments: w_pitch=0.25, w_ioi=0.50, w_rest=0.25"*. *"Local peaks in this overall strength sequence
  indicate local boundaries."*

**[FACT, p. 2]** Multiplying the degree of change by the interval's own size makes larger intervals stronger in
absolute terms: with equal degree of change, a half note following a quarter outscores an eighth following a
sixteenth.

**[FACT, p. 2]** Only pitch, IOI and rest profiles were used in the paper's experiments. Profiles for dynamics
(velocity differences) or *"for harmonic intervals (distances between successive chords)"* are possible; such
distances may be asymmetric (*p*–*f* larger than *f*–*p*).

**[FACT, p. 2] What "local peak" means is not defined further on the page**: no peak-picking rule is printed, and
the evaluation's *"cutoff threshold for the important peaks"* (§2.2) is not given a value.

### The evaluation against a punctuation rule system (§2.2, p. 2)

**[FACT, §2.2]** The comparison is with Friberg et al. (1998)'s punctuation rules, which *"mark low-level structural
boundaries in a melody"*, on their data: 52 melodies on which *"an expert performer"* marked his preferred
punctuation positions by hand. **The ground truth is one performer's punctuation marks, not analysts' phrase
annotations.**

**[FACT, Table 1]** Default LBDM settings against the performer's 498 marks: 567 boundaries, 312 the same, Found
63%, Extra 45%. The punctuation rule system: 501 boundaries, 345 the same, Found 69%, Extra 31%. *Found* is the
share of the performer's marks found; *Extra* the share of a system's marks the performer did not make.

**[FACT, §2.2]** Results improved *"when groups of one note were allowed, the cutoff threshold for the important
peaks was adjusted and the weights for the different parametric profiles altered (best values: Found=74% and
Extra=49%)"*. **The tuned settings are not printed, and they were adjusted on the same 52 melodies they are reported
on** (principle #20, fit/evaluation separation, applies to the 74%).

**[FACT, §2.2]** *"Overall the LBDM performance was comparable to the performance of the punctuation rule system."*
*"A possible advantage of LBDM over other systems is its simplicity and generality."*

**[FACT, §2.2] The author's stated limits:** LBDM *"is not a complete model of grouping in itself"*; extensions
(*"e.g. harmonic component"*) and complementary models for grouping by melodic similarity are necessary. Composer's
grouping marks (slurs, breath marks) should also be considered, but *"using slurs in LBDM has been avoided as this,
in some sense, defeats the point of grouping analysis since slurs indicate one possible grouping in advance"*.
*"Integrated models for musical segmentation are still in their infancy."*

### The timing experiments (§3, pp. 2–4)

These test a performance hypothesis, not the segmentation; they are recorded for completeness, and this file
relates none of them to the axis.

**[FACT, §3.1, Table 2]** LBDM applied to the soprano parts of 7 Mozart sonatas (K279–283, K332, K333), one pianist,
about 21,000 notes. A threshold split notes into *strong* (*"roughly 25% of all the notes"*) and *weak*. IOI deviation
classes *shorter / same / longer* (±3% from ratio 1). Weak: 39 / 24 / 37%; strong: 28 / 24 / 48%; boundary peaks:
29 / 24 / 47%. Lengthened notes on strong positions and peaks are *"roughly double"* the shortened ones; only about
half the boundary notes are lengthened.

**[FACT, §3.2]** The first 20 bars of Chopin's Etude Op. 10 No. 3, 22 pianists, about 2,200 notes. The piece has
*"approximately 17 boundaries"*; *"The LBDM detects correctly all the important boundaries with only one exception
(boundary between bars 15 and 16)"*. **That judgment is the author's own; no annotated ground truth or count is
given for it.**

**[FACT, Table 3]** Weak: 46 / 13 / 41%; strong: 31 / 18 / 50%; boundary peaks: 21 / 31 / 48%.

**[FACT, §3.2, Table 4]** Second-to-last notes at the 11 strong boundaries (242 instances): 3% shorter, 5% same,
92% longer; in 89% of cases the second-to-last note was lengthened relatively more than the last.

**[CONJECTURE, the author's, §3.2]** A long note needs a large absolute lengthening to be perceived as longer, so
delaying it by lengthening the preceding short note is more effective.

## Measured results, as the paper states them

| What | Corpus | Metric | Value | Where |
|---|---|---|---|---|
| LBDM, default settings | 52 melodies, one expert performer's punctuation marks (Friberg et al. 1998) | Found / Extra | **63% / 45%** | Table 1 |
| Punctuation rule system | same | Found / Extra | **69% / 31%** | Table 1 |
| LBDM, tuned on the same data (settings not printed) | same | Found / Extra | **74% / 49%** | §2.2 |
| LBDM boundary peaks vs IOI deviation | 7 Mozart sonatas, soprano, one pianist, ~21,000 notes | shorter / same / longer | **29 / 24 / 47%** | Table 2 |
| LBDM boundary peaks vs IOI deviation | Chopin Op. 10 No. 3, bars 1–20, 22 pianists, ~2,200 notes | shorter / same / longer | **21 / 31 / 48%** | Table 3 |
| Second-to-last note at strong boundaries | the same Chopin set, 242 instances | shorter / same / longer | **3 / 5 / 92%** | Table 4 |

## Coupling facts (mandatory)

*The commission's coupling paragraph speaks of "one layer"; the axis has no layers yet. Applied here, as
`records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_seventy_five.md` §3 item 2 (c) reads it, to the
axis's own neighbour relations: what the method needs from L0 and from the spine, and what it would hand on.*

**What it ASSUMES about its upstream.** **One melodic line**: a sequence of single notes, each with a pitch, an onset
and an offset (the rest profile needs the offset). It was applied to soprano parts only. Its printed algorithm reads no
key, chord, meter or notated mark, and the author deliberately uses no slurs. It does not say what to do with a line that holds
chords. Pitch is taken as an interval size (semitones, capped at an octave); spelling is not used.

**What it HANDS downstream.** Per interval of the line, a **graded boundary strength in [0, 1]**; its local peaks are
*"potential local boundaries"*. It hands on no decided phrase, no phrase level and no grouping hierarchy. A threshold
turns the graded profile into decisions, and the paper prints neither the threshold nor the peak rule.

**Its own STATED SCOPE and limits.** Low-level local boundaries in a melodic surface; *"not a complete model of
grouping"*; harmony, melodic similarity and composer's grouping marks left out (the last on purpose); weights fixed
by hand for the experiments.

**Against the axis's neighbours, as `FRAMEWORK.md` states them** [checked at §5, read after the paper]:
- **L0 gives voice membership, metric position, fermatas and ties.** So the one-line input LBDM needs is available per
  voice without a separation stage; and two L0 facts LBDM does not read (metric position, fermatas) are given here
  for free.
- **L3 publishes the phrase and section grouping** — texture-wide phrase ends, decided with notated cues leading and
  cadential evidence weighed. The axis's object is *"the accepted melodic phrase"*, per voice, whose spans overlap
  across voices. LBDM decides per-line boundaries from interval change alone, so it is a method for the axis's object
  and not a re-derivation of L3's phrase ends; but run on the top voice its output would sit close to L3's facts.
  **This side's reading:** the axis's specification has to say how a per-voice melodic boundary relates to L3's
  published phrase ends — read as a published fact under the boundary row, or kept apart and said why.

## What the voice-leading axis's detail specification could adopt, adapt, or must argue against

*(The charter: `FRAMEWORK.md` §5, "The second axis" — the accepted melodic phrase, chord voicing and arrangement,
part-writing, the stock eighteenth-century outer-voice patterns; the boundary row: published facts only across the
axes, neither re-deriving the other's.)*

- **Adopt, as one candidate cue for melodic-phrase boundaries — the change-and-proximity boundary strength over pitch,
  IOI and rest profiles.** It is stated on one page in full except for the peak rule and the threshold, needs one voice's notes, and its output is graded, which
  fits the project's rule that every published fact carries its own mass.
- **Adapt — the input.** For notated input the profiles can be computed from durations rather than performed IOIs, and
  L0's metric position and fermatas are available; whether adding them helps is a measurement question, not settled
  by this paper.
- **Must argue against — the refusal of slurs.** The author leaves slurs out because they give *"one possible grouping
  in advance"*. That is a stance about grouping analysis, not a measured result. On the spine, slurs cross to L3 *"only
  if measured to help"* (L3-S9 (iv)); the axis's specification needs its own position, and this paper gives it no
  measurement either way.
- **Must argue against, or answer — the evaluation basis.** Its only accuracy figures are against one performer's
  punctuation marks on 52 melodies, with the best figure tuned on the same data. They do not measure agreement with an
  analyst's melodic phrases, so they carry no weight as an accuracy for the axis's accepted melodic phrase.

## ★ Findings, routed and not applied

**(1) The figures are performance-punctuation agreement, not phrase-annotation accuracy**, and the 74% / 49% best
values were tuned on their own test data. Any later citation of LBDM's accuracy carries both qualifications. Routed
to measurement design.

**(2) The paper's evaluation data and its two piano datasets** (Friberg et al.'s 52 melodies; the Mozart and Chopin
performance sets) are performance data, not held here as far as this sitting knows; **not checked**.

**(3) A relation to settle for the axis:** per-voice melodic boundaries against L3's published phrase ends (coupling
facts above). Routed to the axis's derivation.

**(4) No falsifier.** Nothing read contradicts a CHOSEN design point: DP-J (phrase boundaries are not harmonic
boundaries) is not touched, and the paper's per-line method agrees with the second-axis section's ground that melodic
phrases tile only within one voice. **No STOP fires** under the commission's §6.

## Centrality

**CENTRAL** for the axis's melodic phrase. Its rules and profiles would carry load in the axis's detail specification,
as a candidate or as a baseline a candidate is measured against. The slice's rows 2, 3 and 6 compare, combine or review
existing boundary models, by the derivation's account of their first pages; whether LBDM is among them is for their own
readings, and is not claimed here.
**A second independent extraction is owed** under the commission's §4 and is a separate later act; it has not been
performed.

## What this extract does NOT do

It derives no specification statement, amends no document, opens no code, touches no measurement tool, corpus or
golden, writes no open-items row and allocates no decisions-register identity. It does not establish the venue, and it
does not follow the paper's references.

## The read-back, recorded

After the sections above were written, the text was read back against the page images and the text layer, the Table 1
percentages were recomputed from its counts (312/498 = 62.7%; 255/567 = 45.0%; 345/498 = 69.3%; 156/501 = 31.1%), and
the file was swept for absolutes (only, never, every, all, none, whole, complete, fully and the like), each hit read at
its line. **Changed at that check:** "fully stated on one page" now names its two exceptions (the peak rule and the
threshold); "assumes nothing about key" now says what the printed algorithm reads; the timing section's "carry
nothing for the axis" now says this file relates none of it; the centrality section no longer says rows 2, 3 and 6
build on LBDM, which their first pages, as the derivation records them, do not establish. **Kept, with their reach:** "only accuracy figures" (the four pages print no other). "The
punctuation rule system" figures are as printed.

---

*Provenance: written 2026-12-01 by the Cowork sitting booted on
`records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_seventy_five.md`. The paper was read as page
images rendered from a staged copy in the container. Every value above is the paper's own (#17f, D-431), except the
four recomputed percentages of the read-back, which are this sitting's arithmetic on the paper's counts.*
