# Ratification surface 2 of the voice-leading axis act — the accepted melodic phrase (§5 and §6 of the axis file), 2026-12-06

> **STATUS: DECISION SURFACE, CHECKED BY ITS WRITER (§8), NOT YET RULED.** Cowork, 2026-12-06 (Stockholm), the sitting
> booted on `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_twenty_seven.md`. It asks nothing;
> the questions are put one per turn after it has been delivered. **No act of this sitting is a commit.**

---

## 1. What this surface covers, and what was read for it

**The file.** `cowork_derived_specification_voice_leading_axis_2026_12_02.md`, at the repository root, called *the axis
file* below: the detail specification of the voice-leading axis, the part of the analysis that runs beside the harmonic
layers L0 to L3. Its shape (§2) was ratified whole on surface 1 earlier today (Rulings 1 to 3 of
`records/cowork/rulings/cowork_rulings_2026_12_06_axis_ratification_surface_1_sitting.md`).

**This surface: the accepted melodic phrase**, the object that says where a single line's phrases begin and end. In the
axis file it is §5 (six statements, MP-1 to MP-6, and a closing part on how it relates to L3's phrase ends) with §6 (its
comparison with the outgoing design documents). Surface 1's cut puts the stock patterns (§7, §8) on surface 3.

**What each statement does, in one line each** (the full text is in the axis file at the statement):
- **MP-1** — the object works one notated voice at a time, and reads three numbers per onset from L1, never computing
  them itself: the melodic interval from the previous note (in semitones), the time since the previous attack, and the
  silence before the onset.
- **MP-2** — the baseline boundary strength is the Local Boundary Detection Model (LBDM, Cambouropoulos 2001, row 1 of
  the reading slice): for each of the three numbers, a strength from how much it changes against its neighbours, scaled
  to 0–1, then a weighted average. The weights (0.25 / 0.50 / 0.25), the caps and the 1-semitone added value are the
  paper's, declared as provisional stand-ins, unestablished, fitted only later under the fit gates.
- **MP-3** — what is published per voice: (a) the strength at every onset after the first; (b) the candidate boundaries
  (local peaks); (c) a principal set (the candidates that also pass Simple Picker's threshold, k = 0.5 provisional);
  (d) the other candidates as rival boundaries; (e) the three unweighted per-quantity profiles, which L3 reads. Each
  boundary carries its strength as its mass, marked as a strength, not a calibrated probability. Two parts are bounded
  gaps with stand-ins: whole rival segmentations with one mass each, and elided boundaries.
- **MP-4** — the other six central methods are recorded as rivals, not built: two that need no annotated corpus
  (information content under a trained model; row 7's graded inter-onset rule), and four that need a per-voice
  phrase-annotated corpus of this repertoire, whose existence the file does not establish.
- **MP-5** — where a voice sounds several pitches at once (a chordal voice), the pitch interval has no single value, so
  the pitch number is left out and the other two are reweighted; marked *pitch left out (chordal)*. The highest-note
  reading is a recorded rival.
- **MP-6** — L1's notated cues (fermata, breath mark, caesura, rest flags) and the metric class do not enter the baseline;
  each may enter only if a held-out measurement repays it. L3's phrase ends may enter the same way, but only the axis's
  weighted strength, never the profiles L3 reads, so the dependency stays one-way.
- **The closing part** — records the question of who computes the per-voice profiles (open question 2), and your ruling
  "D" of 2026-12-02 that answered it.

**What this sitting read** [checked]: the axis file's banner, §0, §1, shape statements 4 and 5, §3, §4, §5 and §6; the
ruling records the part cites: the melodic-phrase record
(`records/cowork/rulings/cowork_rulings_2026_12_02_melodic_phrase_surface_sitting.md`, Ruling 1 "D") and the
edit-list wordings record (`…_2026_12_02_edit_list_wordings_sitting.md`, Ruling 1); and, at the lines this surface
quotes, `FRAMEWORK.md` (L3's *Consumes* line; the second-axis section), the L3 specification (L3-S42 and the note beside
it; a search for "eligib"), the L0/L1 specification beside S-39 (Rulings 48 and 49), `DECISIONS.md` (D-479), and row
1's paper at p. 2 (the algorithm box, text layer). The other papers were not re-read: their claims were read at the page
at the derivation, and §4 of the axis file records those comparisons.

---

## 2. What your rulings already fixed — confirmed against their words

### MP-3 (e), MP-6's sentence on L3's phrase ends, and the closing part — your ruling "D"

**The ruling.** Ruling 1 ("D") of the melodic-phrase record: the axis computes and publishes *"the three weight-free
per-voice local-change profiles (pitch interval, time since the preceding attack, silence before the onset, each
normalised over the voice's working span)"*, for every notated voice; L3 reads them as fitted terms and keeps its own
weights, eligibility of voices, sum over voices and phrase decision. Carried with it: the profiles come from L1's facts
alone, and if L3's phrase ends later enter the axis (MP-6) they enter only the weighted strength, never the profiles.

**Confirmed** [checked at each place]. MP-3 (e) carries the profiles, for every notated voice, as facts for any
consumer, read by L3 as fitted terms, and homes D-479's per-voice half there, its texture half being L3's. MP-6 carries
the one-way condition in the ruling's terms. The closing part records the ruling. L3's side is written too: L3-S42 (i)
now reads *"L3 reads one fact of the axis: the three weight-free per-voice local-change profiles … it reads no other
fact of the axis in this specification"*, and L3's *Consumes* line in `FRAMEWORK.md` names the same fact [checked at
both]; the words were ratified by Ruling 1 of the edit-list wordings record and written by the applier run of
2026-12-02 [relayed for the run, as on surface 1].

**Staleness fixes, shown and not asked (your rule of 2026-09-22).** Each keeps the former wording beside it.
1. The closing part's heading reads *"open question 2, put and not settled"*. It gains: *"; answered by Ruling 1 ("D")"*.
2. Its first bullet quotes L3-S42 (i) as *"L3 reads no fact of the axis in this specification"*, labelled RULED. That
   wording has since been amended. The bullet gains: *"(since amended by Ruling 1 ("D"): L3 reads the three per-voice
   profiles and no other fact of the axis; L3-S42 (i) as now written)"*.
3. Its last paragraph says L3-S42 (i) and L3's *Consumes* line *"are amended by an applier run from a Cowork edit list,
   with the next landing run"*. That has happened. It becomes: *"were amended by the applier run of 2026-12-02, in the
   words ratified by Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_02_edit_list_wordings_sitting.md`"*.
4. §6, C-9, says the acyclicity condition is one *"which open question 2's answer decides"*. It gains: *"(decided by
   Ruling 1 ("D"); MP-6 as now written)"*.

### §6, the comparison — a record, not statements

§6 compares §5 with the outgoing design documents (C-1 to C-10). It states no rule of its own: what it found to add was
written into §5 (C-2 into MP-3, C-7 into MP-5, C-8 into MP-4, C-9 into MP-6) and is ratified with those statements. So
§6 is confirmed as the record of the comparison, with the one staleness fix above, and is not put as a question
[reading, yours to correct].

---

## 3. What no ruling has fixed — put with its defense

The defense of each statement is in the axis file at the statement, every load-bearing claim labelled (FACT read at the
paper's page, FACT from the first extract, RULED, or CONJECTURE for the file's own reasoning). Here: the substance, two
things this surface found at the objects, and what ratifying would settle.

### MP-1 and MP-2 — the inputs and the baseline strength

**Their defense, in short.** LBDM is one of only two central methods that need neither an annotated corpus nor a trained
model; it reads exactly the three numbers L1 publishes and gives a graded strength at every onset, which the spine's rule
that every fact carries its own mass needs. On one folk corpus where several methods ran under the same picker its mean
F1 was 0.63, against 0.66 and 0.58 for two others; that is off this repertoire and fitted on its own data, so it shows
only that LBDM is not a weak member of the class (#9, #20, #21). It is also the family of the project's former
phrase-boundary primitive. The values are the paper's and are marked provisional and unestablished (#17, #19).

**Found at the paper: the formula does not say what happens at the two ends of a voice's working span.** MP-2's strength
at an onset is *s_i = x_i · (r(i−1, i) + r(i, i+1))*: it needs the interval before and the interval after. At the first
interval of the span there is no interval before it, and at the last there is none after it. Row 1's p. 2 prints the
formula for a profile *x_1 … x_n* and gives no rule for *r(0, 1)* or *r(n, n+1)* [checked: the algorithm box, text layer,
p. 2]. MP-2 is silent too. So as written the baseline cannot be computed at those two onsets, and MP-1's falsifier, which
is a CODE falsifier, has nothing to test there.

The alternatives:
- **(a) A missing neighbour counts as no change: that side's r is 0.** The edge onset keeps a strength from the side
  that exists.
- **(b) The two edge onsets carry no strength**, as the first onset already does under MP-1.
- **(c) Leave it unsaid.** The statement stays incomplete.

**Recommended: (a).** Towards the objective: it keeps the evidence that exists at the span's ends, where a boundary is
likely to matter, and (b) throws it away. Towards the principles: #12 (no information loss) favours keeping a value that
can be computed; (c) leaves a specification that cannot be compared with code (#10). Meta level: it acts on the
analysis's specification, one sentence. It is the file's own reasoning [CONJECTURE]; the paper does not settle it. The
completing sentence, added to MP-2: *"Where an onset has no interval of the voice on one side within the working span,
that side's degree of change counts as 0 [CONJECTURE — row 1, p. 2, prints no rule for the ends]."*

**What ratifying them settles.** The baseline's inputs are L1's three relations, read and never recomputed, and its
strength is LBDM's rule at the paper's values, every value provisional and unestablished until measurement design fits
it on held-out material.

### MP-3 and MP-4 — what is published, and the rivals

**Their defense, in short.** LBDM says local peaks indicate boundaries and prints no threshold; Simple Picker (row 2) is
the threshold the paper comparing these methods used, with k = 0.5 for LBDM, chosen there to maximise F1, so here it is
provisional. A rival is published in the same stream as the principal reading (the charter, *NOT A LAYER*). No extract
of the seven central papers records a method that publishes calibrated masses over rival segmentations, so the mass
offered is the strength, and its status says what it is not (#19). The two gaps (whole rival segmentations; elision) are
declared with stand-ins, not hidden. MP-4 records why each of the other six methods is not the baseline: each needs a
trained model or a phrase-annotated corpus of this repertoire; the one such corpus held, the Essen collection, is folk
song and off repertoire [relayed: not checked at the corpus], and whether this project holds any per-voice phrase
annotation of its own repertoire is not checked [CONJECTURE, as the file says].

**What ratifying them settles.** What the axis publishes for the melodic phrase at the baseline, and that the six other
methods wait for measurement, entering only if a held-out measurement repays them.

### MP-5 and MP-6 — a chordal voice, and the candidate terms

**Their defense, in short.** L1 publishes the chordal count beside the per-voice relations; a chordal voice has no single
melodic successor (L2-S24); the loss is declared at the object that meets it (shape statement 3). LBDM is stated for
single notes. For MP-6: the notated flags and the metric class are L1's facts; an absent flag is never read as an absent
boundary (L0/L1, Ruling 48); their worth is measured, not assumed, as L3 does for slurs and dynamics; a rest flag would
count part of the silence evidence twice [CONJECTURE].

**Found at MP-5's own arithmetic: "the two strengths" is one short.** MP-5 says the pitch number is left out *"at the two
strengths it would enter"*. By MP-2's formula an interval *x_i* enters three strengths: its own, *s_i*, as a factor and
in both its degrees of change; the one before, *s_(i−1)*, through *r(i−1, i)*; and the one after, *s_(i+1)*, through
*r(i, i+1)* [checked: by reading the formula as MP-2 states it and as row 1, p. 2, prints it]. So the words undercount
where the pitch number must be left out. The correction, ratified with the statement: *"at every strength it would enter
(by MP-2's formula, an interval enters the strength at its own onset and at the onset on each side of it)"*, in place of
*"at the two strengths it would enter"*. It is a correction of a count, not a new choice.

**Found by reading MP-5 beside MP-3 (e): what the published pitch profile carries at a chordal onset is not said.** Your
ratified shape statement 4 requires that where a voice is chordal *"the object declares what it publishes for that
stretch"*. MP-5 declares it for the weighted strength (the mark *pitch left out (chordal)*), but not for the pitch
profile of MP-3 (e), which L3 reads. The record settles it: the pitch strength cannot be computed there (MP-5's own
premise), and a zero would read an absence as "no change", which the spine never does with absent evidence (L0/L1,
Ruling 48, by analogy) [reading]. So there is no real choice, and the completing sentence, added to MP-5, is: *"At those
strengths the pitch profile of MP-3 (e) carries no value, with the same mark; the time and silence profiles are
published as usual."*

**What ratifying them settles.** How a chordal voice is treated at the baseline, and that nothing beyond L1's three
relations enters the strength until a held-out measurement admits it.

---

## 4. Carried points this surface meets and does not settle

Each tested against the record; none is asked here.
- **What L3 does with a missing pitch value at a chordal onset.** L3 keeps *"its own eligibility of voices"* (ruling
  "D"; the note beside L3-S42), but the L3 specification states no rule for that eligibility [checked: one hit for
  "eligib" in the file, that note]. So how L3 uses the pitch profile where it carries no value is L3's and is unsettled
  by this act. A finding against a ratified specification, recorded here for you, not acted on.
- **D-479's home.** MP-3 (e) homes D-479's per-voice half; the register still points D-479 at
  `cowork_phrase_boundary_design.md` §6 [checked at `DECISIONS.md`]. The register cannot take the change while
  `cowork_register_rule_c_suspension_2026_08_28.md` is the route; ruling "D" §2 already records it for the register's
  own discharge.
- **Whether the spine may read any other fact of the axis** — UNSETTLED, the whole-architecture coherence review's (open
  question 4; ruling "D" §2).
- **Ground truth for the melodic phrase.** Whether any per-voice phrase annotation of this repertoire exists, and the
  agreement of any annotation used, are measurement design's (#9, #21; MP-2's and MP-4's falsifiers).

---

## 5. The questions, one per turn

**Question 1.** Confirm MP-3 (e), MP-6's sentence on L3's phrase ends and the closing part as fixed by your ruling "D",
and §6 as the record of the comparison, with the four staleness fixes of §2?

**Question 2.** Ratify MP-1 and MP-2 — L1's three relations as the inputs, LBDM's rule at the paper's provisional values
as the baseline strength — with the edge rule (a) added to MP-2 (or (b), or neither)?

**Question 3.** Ratify MP-3 (a) to (d) with its two bounded gaps, and MP-4, as written?

**Question 4.** Ratify MP-5, with the count corrected and the pitch-profile sentence added, and MP-6 as written?

**Documentation and algorithm.**
- **Question 1 only files documentation.** It confirms text already ruled and fixes stale wording. No algorithm
  changes.
- **Questions 2 to 4 decide the axis's own algorithm as its specification defines it**, for the first time: the axis
  has no decided method until this act ratifies one. The added sentences in questions 2 and 4 are part of that method.
- **No algorithm already decided changes.** The decided method is the harmonic layers', as the standing file §4 gives
  it: L3 as `FRAMEWORK.md` §5's L3 block, amended by the 55 L3 family rulings and ratified on 2026-11-29 (one Defense
  sentence of L3-S30 held out), with L3 reading the axis's three per-voice profiles under your ruling "D". Question 4's
  pitch-profile sentence says what those profiles hold at a chordal onset; L3's arithmetic and its own eligibility of
  voices are unchanged [reading].

---

## 6. How the rulings will be written

Each ruling is written in place in the axis file by Cowork, former wording kept (#12), each statement's *Status* marked
ratified, and a line added to the banner; landed through the commit tool and proved. The file is not yet a ratified
file, so no applier run is owed (Ruling 1 ("B") of 2026-12-02, step 4).

## 7. What this surface does not do

It ratifies nothing, writes nothing into the axis file, writes no edit list or dispatch, and allocates no
decisions-register identity.

## 8. The check of this surface, run after writing as a pass of its own

Run by the writing sitting before landing, for correctness at the objects, coherence, completeness and absolutes.
- **Correctness.** Every passage of the axis file this surface quotes for a fix, a correction or a completion was found
  once in the staged copy [checked by search]: the closing part's heading, its first bullet's quotation, its last
  paragraph's *"are amended by an applier run"*, C-9's *"which open question 2's answer decides"*, and MP-5's *"at the two
  strengths it would enter"*. L3-S42 (i)'s present wording and L3's *Consumes* line were read at their files. The
  three-strengths count was re-derived from MP-2's formula a second time, term by term.
- **Absolutes swept.** "every strength" in the MP-5 correction is the formula's own reach; "no rule" for the ends is
  limited to row 1's p. 2 and MP-2, the only places read; "states no rule for that eligibility" rests on one search of
  the L3 file for "eligib", said where it is used.
- **Coherence and completeness.** All six MP statements, the closing part and §6 are placed: the ruled parts in §2, the
  rest in §3, under four questions. Not checked here: that the applier run of 2026-12-02 was verified (relayed, as on
  surface 1).
