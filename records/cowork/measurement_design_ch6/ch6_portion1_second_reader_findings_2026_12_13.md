# Second fresh-reader findings: chapter 6, first portion, as corrected (2026-12-13)

> Recorded word for word from the report of a subagent (`claude-opus-5-5`) that the Cowork session started 14:39 on
> 2026-12-13 gave only the §0 rows 221 to 225 and lines 5551 to 5964 of
> `cowork_derived_specification_measurement_design_2026_12_09.md` at blob `296911113b…`, both records of the first
> reader, the text the first reader checked, the statements cited (by heading line) and the sources cited, reading by
> the Read tool only. Its line numbers refer to that blob. Not one finding is answered yet.

---

Second fresh-reader report: chapter 6, first portion (§0 rows 221 to 225; lines 5551 to 5964)

I read only with the Read tool, and only the files listed. I list only points that did not check out.

**Algorithm and adoption.** No statement from M-S60 to M-S64 changes the analysis's algorithm, and none adopts an input. Each one defines or withholds a measurement. M-S62 (e) only restates the existing guard that masses are compared within one method. M-S64's three ways of choosing tones are measurement choices only.

**Corrections.** All 19 of the first reader's findings were carried out as the answers say. The exceptions and side effects are in G4, G5, G7, G13, G15 and G17.

---

**G1.** Lines 5931 to 5932. Text: "it could not open the granularity surface or the research compilation's protocol, neither having been staged for it [relayed: its report]".
- What is wrong: §C6.6 says the report is recorded word for word. Nothing in the recorded report says this. Its only preface is "File checked: … Points that checked out are not listed."
- If the reader said it outside its findings, that text is not kept, and the label points to nothing.
- Evidence: `records/cowork/measurement_design_ch6/ch6_portion1_reader_findings_2026_12_13.md`, lines 1 to 4 and the whole file.
- Severity: error.

**G2.** Lines 5572 to 5574. Text: the protocol "defines eight comparisons, C0 to C7, each with its own endpoints and strata [checked: the protocol's §4 and §6 headings and rows …]".
- What is wrong:
  - C6's strata cell reads "Design review before experiment". It has no endpoints.
  - C7's strata cell reads "Blocked pending fresh review of Revision 1". §6.4 gives C7 conditions, not endpoints.
  - Endpoints are defined for C0 (§6.1), C1 to C4 (§6.2) and C5 (§6.3) only.
- The first reader could not check this.
- Evidence: `PHASE6_FALSIFICATION_AND_INTEGRATION_PROTOCOL.md`, lines 54 to 63 and 86 to 135.
- Severity: overreach.

**G3.** Lines 5565 to 5567, with M-S64 (c) and (d). Text: "five inputs, graded by measurements chapters 1 to 5 define, with five values defined here for them".
- What is wrong:
  - The granularity surface §1 item 3 says "chapter 6 only assigns metrics the earlier chapters define". This portion defines new measurements: M-S64's false-change share and missed-change share are new measurements, not assignments. §C6.1 cites §1 items 1, 2 and 4 of that surface but never says why item 3 does not bind.
  - Two of the "five values" (the ornament subset and the matched change set) are sets, not values.
  - M-S64 (c) also defines further restricted values that are not counted among the five: the chord share and the over-segmentation "over the ground-truth spans that hold the subset". How these are normalized is not stated.
- Evidence: granularity surface lines 87 to 89.
- Severity: incoherence.

**G4.** Line 5675. Text: "Where a level's areas carry masses, their key changes are checked as M-S58 checks events that have a place, with M-S28's matching".
- What is wrong: the correction for finding 4 narrowed (c)'s first sentences, but this sentence still covers every level, a middle one included.
- M-S28's matching pairs each change with the ground truth's local-key changes. For a middle level, that grades it against the local key.
- This contradicts "A level between them is graded by neither" (line 5674) and (d), which publishes such areas "as output only … and not graded".
- Severity: incoherence (left over from correcting finding 4).

**G5.** Lines 5692 to 5694, with (b) at lines 5666 to 5667. Text: "the values of (b) are read against the ceiling's key-change values (M-S39) where a pair is held".
- What is wrong: the correction for finding 6 added the tonality-class boundary ratio (M-S53 (a)) to (b). M-S39 holds only M-S28's matching and M-S29 (c) 3's class, not the ratio.
- The ratio's ceiling is M-S59 (c), "the ceiling of the harmonic rhythm", which M-S61 does not cite. Its source class names neither M-S39 nor M-S59.
- Evidence: this file, lines 1990 to 1996 and 4927.
- Severity: incoherence (introduced by a correction).

**G6.** Lines 5870 to 5873 (§C6.4 item 2). Text: "the precision and recall of key changes, are not in today's design …, so today's values cannot answer it (the tonality-class boundary ratio … was not compared here)".
- What is wrong: the conclusion rests on precision and recall alone.
  - It also admits the ratio was not compared.
  - M-S29 (c) 3's direction, also read by (b), is not compared either.
  - The draft's measurability ladder plans "KeyArea spans matching DCML `localkey≠globalkey` regions", which is not mentioned.
- So "cannot answer it" is wider than the check.
- Evidence: `docs/precision_metric_design.md`, line 279.
- Severity: overreach.

**G7.** Lines 5780 to 5782 and 5785 (way A, and "The class (A) leaves out stays out" under way B), and premise lines 5830 to 5831. Text: "simultaneous passing and neighbor tones are otherwise outside the subset as a class, by the standards' rule".
- What is wrong: M-S44 (a) says the DCML "upper neighbours" 2, 4 and 6 and the tutorial's added upper neighbor `V6(+6)` name a position, not a relation. It concludes "a tone a DCML label marks can be one L2 assigns as a neighbor". M-S44 (c) repeats this.
- So neighbor tones can enter the subset under (A) and (B). "As a class" is wider than M-S44 supports.
- This was taken over from the first reader's own wording ("as a whole class").
- Evidence: this file, lines 2885 to 2888 and 2917 to 2918.
- Severity: overreach.

**G8.** Lines 5814 to 5817 (M-S64's defense). Text: "these are met where this file already rules: … item 7's boundary and labeled-span values (M-S13, chapters 2 and 3)".
- What is wrong:
  - §11 item 7 asks for "exact labeled-span/boundary metrics". M-S13 deliberately does not grade boundaries by an exact-match count of segments; it uses a different measure. So the item is answered by a different measurement, not met.
  - Item 6 also asks that "style transfer [be] reported separately". That part is not addressed.
  - Item 4's "surface/enriched labels, and the chosen level of underlying harmonic segmentation" is not addressed. Only its note-function part is called unmet.
- Evidence: `question-4-evidence.md`, lines 333 to 336; this file, lines 737 and 743 to 745.
- Severity: overreach.

**G9.** Lines 5784 to 5785. Text: "(B) … RomanText's marks are permitted, not required, and the held clone uses them unevenly (M-S44 (b)), so its subset is smaller still".
- What is wrong: "smaller still" has no stated comparison. Under (B) the whole subset holds (A)'s subset plus RomanText's, so it cannot be smaller than (A)'s. If "its" means the subset from RomanText annotations, nothing establishes that it is smaller than the DCML subset.
- Severity: unclear.

**G10.** Lines 5772 to 5774, 5795 to 5796 and §0 rows 223 to 224. Text: the sounding pitches "form a chord of the analysis's vocabulary"; "the chord the sonority forms".
- What is wrong: it is not said whether "form" means that the spelled pitch set equals a vocabulary chord, or contains one. Nor is it said what happens when one sonority forms more than one chord (for example C-E-G-A as C with added sixth or A minor seventh). The false-change share's "the chord" assumes there is one.
- Severity: unclear.

**G11.** Lines 5804 to 5806, with (f) at lines 5807 to 5809. Text: the three BS-4 (a) excerpts "are graded by (c) and (d) where a held annotation … meets M-S9 …; where none does, … no rate is taken from them".
- What is wrong: it is not said whether the excerpts' shares are published on their own or only within their corpus's values under (f), which are on test pieces only. Published on their own, they would be a rate taken from three hand-picked excerpts, which M-S63 (d)'s reasoning and this sentence's own last clause exclude. Nor is it said whether an excerpt that is a fit or development piece is graded.
- Severity: unclear.

**G12.** Lines 5786 to 5788 (way C). Text: "a pedal point the label marks in the bass excepted (M-S46 grades it)".
- What is wrong: RomanText's `Pedal:` line is not in the label and names no voice. M-S46 grades it "in any voice".
- Under (C), it is not said whether a RomanText pedal in an upper or middle voice is taken out, or counted as tones outside the chord.
- Evidence: this file, lines 3181 to 3182 and 3194 to 3195.
- Severity: unclear.

**G13.** Line 5616. Text: "M-S55 (d)'s duration on that axis, ties aside [reading]".
- What is wrong: *tie* is a reserved word. Its non-musical sense must be the compound *tie-break*. Here bare "ties" means equal values.
- This was brought in by the correction for finding 1; the answer's wording carries it too.
- Evidence: `docs/rules/conventions.md`, lines 53 and 67 to 68.
- Severity: unclear (reserved word).

**G14.** Lines 5598, 5896, 5625/5753/5789/5864/5892/5900, and 5626. Texts:
- "the rest of `docs/rules/gate_and_preset_policy.md`"
- "**M-S64: no measure of chords formed by elaborations today"
- "rest on" and "rests on" throughout
- "the score-to-mass rule"

What is wrong:
- Bare *rest* in the sense of "the remainder" and bare noun *measure* in the sense of "a gauge" are named collisions.
- "Rests on" (depends on) is a non-musical use of a reserved word under the rule "used ONLY in its musical sense".
- "Score-to-mass" uses *score* in its numerical sense without one of the qualifiers the convention names.
- All of these were already there; the first reader did not report them.
- Evidence: `docs/rules/conventions.md`, lines 42 to 43, 51 to 52, 58 to 59 and 62 to 75.
- Severity: minor.

**G15.** Lines 5725, 5689 and 5824 to 5825 (source classes).
- What is wrong:
  - M-S62 (c) now cites M-S20 (c) for where the choice is made, but M-S62's source class does not name it. M-S60's source class, corrected for the same finding, does.
  - M-S61's source class omits M-S1 (its defense), M-S4 ((d)), M-S6 and M-S39 (its premise), and M-S47 ((c)).
  - M-S64's omits M-S11 (its defense).
- Severity: minor.

**G16.** Line 5627. Text: "Adopting the candidate is a choice between arms".
- What is wrong: §0 defines *arm* only as "One way of setting the combination weights … (statement M-S20)". Using it here for two rules for choosing the principal symbol stretches a defined term without saying so.
- Evidence: this file, line 165.
- Severity: minor.

**G17.** Lines 5582 and 5719 to 5720 (correction for finding 18). Two problems:
- **Line number.** The answer says the paragraph on candidate parallel methods is "line 120" (answers file, lines 312 and 318). It is line 121, which the specification gives correctly. The answers record is wrong, not the specification.
- **VL-C.** The answer says VL-C is explained "in plain words". The text only says "the outgoing design's texture classifier VL-C", which explains neither what VL-C is nor what the outgoing design is. Ruling 1 of the group B record calls it "VL-C's texture classifier (outgoing design §5.3)", that is, the classifier belongs to VL-C and is not VL-C itself.
- Evidence: the group B record, line 22.
- Severity: minor.

**G18.** Lines 5921 to 5922 (§C6.5). Text: "the ten conventions state no rule on … key areas".
- What is wrong: convention 9 binds "A change that decides where the music changes key". A built nested grouping would make that decision at its levels, and M-S61 itself grades key changes through M-S28, which is convention 9's measurement.
- The absolute "no rule" is wider than the check.
- Evidence: gate policy, lines 272 to 276.
- Severity: minor.

**G19.** Lines 5576 to 5578. Text: "whether a fact of the voice-leading axis that a layer could read improves that layer's reading on held-out data".
- What is wrong: Ruling 2 of the group A record reads "that a spine layer could read **without a cycle**". The condition is dropped.
- Evidence: the group A record, lines 65 to 66.
- Severity: minor.

**G20.** Lines 5632 to 5635. Text: "The segmentation values (M-S13) can differ beyond it: for each annotation span they take the analysis span that overlaps it most".
- What is wrong: that describes over-segmentation only. Under-segmentation takes, for each analysis span, the annotation span that overlaps it most (M-S13, line 736), and M-S30 (a) refines both per share. The conclusion holds, but the description given for "the segmentation values" fits only one of them.
- Severity: minor.

**G21.** Lines 5821 to 5823 (M-S64's defense on §2 of the report). Text: "§2 … warns that 'a genuine chord change' needs a stated annotation policy; here it is that of the annotators whose labels the way ruled under (b) reads".
- What is wrong: §2 names three non-interchangeable policies: a change of pitch collection, of root and quality at a level, or of function. M-S64 (c) and (d) themselves fix the analysis's change at root and quality without the inversion, which is §2's second policy, not the annotators'.
- The answer to §2 leaves out the policy the statement itself adopts.
- Evidence: `question-4-evidence.md`, line 32.
- Severity: unclear.

Number of findings: 21

---

*Note on G17's line number, added by the recording session:* the answers file's two mentions of "line 120" were
corrected to "line 121" by that session after this report came in (a staleness fix of its own error, under the user's
rule of 2026-09-22); the line numbers G17 gives for the answers file refer to it before that fix.
