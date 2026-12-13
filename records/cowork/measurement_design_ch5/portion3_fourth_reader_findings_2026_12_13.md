# The fourth fresh reader's findings on chapter 5's third portion (the third correction), 2026-12-13

> Recorded word for word by the Cowork session started 08:11 on 2026-12-13 (`claude-opus-5-5`). The reader was a fresh
> subagent (`claude-opus-5-5`, Read tool only), given: the diff of the third correction
> (`portion3_third_correction_diff_2026_12_13.diff` beside this file, blob `0070fdeabf…`, against the specification's
> blob `a8884ddbad…`); the specification at blob `3858b9a48c…` at the passages the diff changes, at §C5.24 in full, and
> at the objects those passages cite (§0, M-S11, M-S15 to M-S18, M-S20, M-S33, M-S38, the banner, the heads of M-S45 and
> M-S47, M-S51); the third reader's findings and answers files; `FRAMEWORK.md` §8.7 (blob `7f10864529…`, lines 1021 to
> 1062); the ten conventions (`docs/rules/gate_and_preset_policy.md`, blob `7442723431…`, lines 175 to 313); the L2
> specification (blob `508b4e0d5d…`) at lines 1567 to 2021; the L3 specification (blob `6b1d31e333…`) at L3-S4 and
> L3-S28 to L3-S35. Every staged copy was checked equal to its blob (the findings and answers files, outside git, by
> size: 22,900 and 20,750 bytes). It was asked the five checks the third reader was asked. Its line numbers refer to
> the specification at blob `3858b9a48c…`. The report follows, unedited (only the harness's two-space indentation of
> every line removed).

Fourth reader's report on the third correction to chapter 5's third portion (M-S52 to M-S59, §C5.19 to §C5.24)

Line numbers are those of the specification as it now stands, unless another file is named. Anything marked "(my inference)" is my own reasoning and is not stated by a source.

## Findings, most serious first

**1. M-S52 (a): the new rule for unreadable labels is symmetric. That conflicts with M-S59 (c) and departs, without saying so, from the deliberate asymmetry of ratified M-S16 (d) and M-S33 (c).**
- *Where:* M-S52 (a), lines 4138–4139. M-S59 (c), lines 4728–4729. M-S33 (c), lines 1802–1805. M-S16 (d), lines 805–808, and its defense, lines 817–820.
- *What is wrong:*
  - The new text reads: "A label the measurement cannot read (M-S16 (d)) is treated, on the side where it stands, as a passage left out: its edges are counted as a boundary on neither side, and nothing inside it is counted [reading]."
  - M-S59 (c), in the same correction, says of the same values: "a label the measurement cannot read is left out on the reference side only (M-S33 (c) [checked: lines 1802 to 1806])".
  - M-S33 (c), which is ratified, says such a label "is left out on the reference side and counted as disagreement on the compared side (M-S16 (d))".
  - M-S16 (d), also ratified: "An output of the analysis that the measurement cannot map onto the axis is a disagreement. The rule is asymmetric on purpose." Its defense gives the reason: "Without the asymmetry, an analysis could raise its figure by emitting labels the comparison cannot read."
  - Under the new rule, a compared-side label in one of M-S34's pairs is left out. M-S59 (c) and M-S33 (c) say it counts against that side.
  - The sentence is also unclear within itself. "On the side where it stands" and "on neither side" are in tension, and it does not say whether the other side's boundaries inside the label are counted.
  - M-S16 (d) works per axis, but a boundary is read on five values together. The rule does not say what happens to a label that cannot be read on one of the five values only, for example the applied target.
  - Way (B)'s departure from M-S16 (a) is named. This departure is not.
- *Proposed correction:* Limit the rule to the ground truth's side, and to the reference side in a pair. There the label is left out on both sides: its edges are a boundary on neither side, and nothing inside it is counted on either side. Then state the compared side's case separately, as the count-form of M-S33 (c)'s "counted as disagreement", or name it as a departure with its reason. Also say that a label unreadable on any one of the five values is treated this way.
- *Stands at:* the rule derived at finding 11.

**2. M-S52 (d), way (A): the new class *no harmony* is not fitted into the definition, the falsifier or the per-class values. Several cases are left undefined.**
- *Where:* (A), lines 4162–4169. (a), lines 4131–4133. (b), line 4143. (c), lines 4153–4154. Falsifier, line 4240. M-S53 (a), (b) and (d). M-S58 (h).
- *What is wrong:*
  - (a) still defines a boundary as a label start where "at least one of five values differs". (b) still says "These are the five classes L3-S30 names". The falsifier still forbids "A ground-truth boundary counted where none of the five values differs".
  - (A) now counts a boundary "carrying a class of its own, *no harmony*". So (A) can meet its own statement's falsifier, unless an absent value counts as "differs", which nothing says.
  - The analysis never carries *no harmony*. Nothing says whether M-S53 (a), (b) and (d), or M-S58 (h), form a per-class value for it. Under the new test of M-S59 (b), a per-class bar-count share would be a value that can stop a fit.
  - At the stretch's edges, the ground truth carries only *no harmony*. The analysis's boundary there "counted by their own classes" carries root, quality and so on. So per class, the one-sided surplus that finding 4 asked to remove returns. Only the all-boundaries count is balanced (my inference).
  - "The first label after the stretch is compared with the no-harmony label" does not say which classes that boundary carries. A key change across the stretch, from the label before it to the label after, is lost on the ground truth's side but kept on the analysis's (my inference).
  - Two no-harmony labels in a row: the start between them is "where a no-harmony label begins or ends", so it is a boundary. (c) says a label written again is not one (my inference).
  - The text says the count of the analysis's boundaries is published "as the class of its own M-S16 (a) asks for". M-S16 (a) asks for "The duration of such spans, and the agreement over them" (line 796). A count is a stand-in for that, and it is not marked as one.
- *Proposed correction:* In (a), (b) and the falsifier, add the sixth class under way (A). State which classes the boundary at the stretch's end carries, for example *no harmony* together with every class that differs between the label before the stretch and the label after it. State whether per-class values are formed for *no harmony*, and whether the analysis's root and quality boundaries at the edges count against the classes the ground truth does not carry there. Exempt consecutive no-harmony labels as (c) exempts a label written again. Mark the count as this file's reading of M-S16 (a)'s "agreement over them".
- *Stands at:* the rule derived at finding 4.

**3. M-S54 (d): the elaborations table for M-S46 runs over the wrong set of tones.**
- *Where:* M-S54 (d), lines 4358–4362. §0, lines 182 and 185.
- *What is wrong:*
  - The text: "The table is formed over the duration of the analysis's marked tones, each marked spelled pitch apart, … since precision's denominator is that duration (§0); the outcome is M-S45's (or M-S46's) match, that a marked tone of the ground truth with the same spelled pitch stands there."
  - §0 line 182: "against a DCML corpus the pedal point in the bass is M-S46's alone". So against DCML, the analysis's marked tones leave out exactly the tones M-S46 grades.
  - §0 line 185: pedal precision is formed "from the ground truth's and the analysis's pedal points of M-S46 (a) and (b)". M-S46's denominator is the duration of the analysis's pedal points, and its match is with a ground-truth pedal point.
  - The ground the text gives ("precision's denominator is that duration") is true of M-S45 only.
- *Proposed correction:* "formed over the duration precision divides by: for M-S45 the analysis's marked tones, for M-S46 the analysis's pedal points (M-S46 (b)), each spelled pitch apart; the outcome is M-S45's match, or M-S46's (a ground-truth pedal point of M-S46 (a) with the same spelled pitch)".
- *Stands at:* the rule derived at finding 13. The answer to finding 13 has the same wording, so the defect starts in the answer.

**4. M-S52 (e) and its premise: the direct check reaches less of the measurement tool than the premise says, and "one of #19's methods" can be met by a method that catches nothing.**
- *Where:* (e), lines 4180–4181 and 4189–4194. Premise, lines 4237–4239.
- *What is wrong:*
  - The check compares the two implementations only "at the analysis's boundary positions", the places where L1 publishes a class.
  - (e) itself extends S-35's rule by a reading: "for a label start that is no change point the same rule is applied to its position [reading]". The tool's reading at those positions is never compared with anything.
  - Yet the premise says an error "in the tool's [reading] shows in the direct check of (e) as a disagreement". That holds only at positions where the analysis has a boundary (my inference).
  - The premise then rests the error both implementations share on establishing the tool "by one of #19's methods that does not use L1's output". A reproduce-check is one of #19's three methods, and re-running the same tool cannot reveal a misreading (my inference).
- *Proposed correction:* In the premise, say "at the analysis's boundary positions". Say that the tool's reading at label starts that are no change point is established only by its own establishment. Name the method: an oracle cross-check against the notated meter, or a derivation of what the tool measures, and not a reproduce-check alone.
- *Stands at:* the rule derived at finding 1.

**5. Choice (2) and M-S52 (e): L1's way is presented as "the one that keeps one implementation", without saying that it would take the ground truth's class from L1, which this same statement bars.**
- *Where:* (e), lines 4182–4186. Falsifier, lines 4241–4242. §C5.24 choice (2), lines 4999–5002. The conventions, lines 187–189.
- *What is wrong:*
  - (e) says: "The ground truth's class is not taken from L1 because the analysis's own output is no standard of correctness for the ground truth (convention 1 (iii))". The falsifier forbids "the ground truth's metric class taken from the analysis's L1".
  - Convention 1 (iii), which is ratified: "no self-annotation ever enters a measurement — our own outputs … never a standard of correctness".
  - The other way on the surface ("L1 publishes the class at any position the measurement asks for") is exactly taking the ground truth's class from L1.
  - The new sentences put the choice as a departure from #6 against "L1's way is the one that keeps one implementation". They do not say that L1's way would, on (e)'s own reading, breach ratified convention 1 (iii) and meet M-S52's own falsifier. Read as written, the surface offers a choice that the record may already settle (my inference).
- *Proposed correction:* Add to (e) and to choice (2): "L1's way would take the ground truth's class from L1, which convention 1 (iii) as (e) reads it, and this statement's falsifier, bar; adopting it would need that reading of convention 1 (iii) ruled otherwise." Or explain why L1's way does not breach convention 1 (iii).
- *Stands at:* the wording of finding 2's correction (the ratification surface).

**6. M-S58 (i) leaves out the type table of (e), so one calibration gap still has no uncertainty range.**
- *Where:* M-S58 (i), lines 4635–4636. (e), lines 4614–4615. M-S59 (b), lines 4712–4713. OQ-M23, lines 4789–4791.
- *What is wrong:*
  - (i) gives a range to "Each value of (b), (c) and (h)".
  - (e) forms "the same table … over the pairs matched by place", and that table has a calibration gap.
  - M-S59 (b): "A fit after which a calibration gap rises beyond its uncertainty range is reported as a finding". That sentence cannot apply to (e)'s gap. This is the gap finding 10 named, left open for one table.
- *Proposed correction:* "(b), (c), (e) and (h)". In OQ-M23, add (e)'s calibration gap.
- *Stands at:* the rule derived at finding 10.

**7. M-S52 (e): "in this file #6 means one implementation" is wider than the file, and its [checked] label is not among the reads the correcting sitting states.**
- *Where:* lines 4183–4184. Against: M-S53 (e), line 4278; M-S58's defense, lines 4643 and 4661; M-S52's defense, line 4215; §C5.24, lines 4932–4934.
- *What is wrong:*
  - The file also applies #6 to one set of values ("which stay the values for it (#6)", M-S53 (e)), to one procedure ("one procedure serves the agreement values and the reliability table (#6)", M-S58) and to one definition (M-S52's defense).
  - The [checked] on "as M-S20's defense applies it" is not supported by the stated reads. §C5.24 lists the 07:50 session's reads as §8.7, M-S38 (a), M-S56 and the first answers file. M-S20's defense was checked by the 07:05 session (answer 2). Elsewhere in this correction such reads are labelled [relayed …].
  - The quotation itself is correct: M-S20's defense, line 966–967, reads "One implementation for both the fit and the grading is #6".
- *Proposed correction:* "In this file #6 is applied to one implementation (M-S20's defense), one procedure (M-S58) and one definition (this statement's defense); two implementations of one rule are what it speaks against". Label it [relayed: … checked by the session started 07:05], or add M-S20's defense to §C5.24's list of reads.
- *Stands at:* wording only (finding 2's correction).

**8. M-S59's heading is wider than its corrected (d).**
- *Where:* heading, lines 4683–4684. (d), lines 4737–4739.
- *What is wrong:*
  - The heading still says "the calibration values have none".
  - (d) now says "no ceiling for the calibration values is formed from the DCML annotations, nor from the other held formats until they are searched". That is a bound for now, not an absence.
- *Proposed correction:* "…and the calibration values have none formed from the annotations searched so far".
- *Stands at:* wording only (left over from finding 8).

**9. §C5.24: one [checked] label names a finding of the first answers file that the stated reads do not include.**
- *Where:* lines 5031–5032, against lines 4933–4934 and 4978.
- *What is wrong:* The label reads "[checked: the first answers file, findings 6, 8 and 10]". The reads are stated twice as "the first answers file at findings 6, 8 and 9". The sentence the label sits on concerns answers 6 and 8 only.
- *Proposed correction:* "[checked: the first answers file, findings 6 and 8]". Or, if finding 10 was read, add it to the stated reads.
- *Stands at:* wording only.

**10. §C5.24, "Whether a fourth reader is needed": the count of the third reader's findings at derived rules is again understated.**
- *Where:* lines 5041–5044, against lines 4887 and 4902, and the third reader's findings file, lines 38 and 119.
- *What is wrong:*
  - By §C5.24's own entries, the second correction's rule at finding 12 includes "the definition one and the implementations two … [reading]" (line 4902). The third reader's finding 2 stands exactly there ("the implementations are two").
  - The third reader's finding 12 calls itself "a consequence of the new wording" of M-S52 (a), which is the edges rule at finding 2 (line 4887).
  - So the count is eight or nine, not six or seven.
  - The list names finding 4 as "(way (A))". Way (A) is not among the eight rules listed for the second correction. Finding 4 does stand at the edges rule.
  - The conclusion, that a fourth reader is needed, is not affected.
- *Proposed correction:* Add findings 2 and 12 with their rules, and write the count from the list.
- *Stands at:* wording only.

**11. §C5.24 classes M-S56 (c)'s range two ways.**
- *Where:* line 5045, against lines 4983–4992 and answer 10 (answers file, lines 196–197).
- *What is wrong:*
  - The fourth-reader paragraph calls "M-S56 (c)'s range" a rule added "beyond the answers". The "Beyond the answers" paragraph does not list it.
  - Answer 10 itself offered the range ("either gives M-S56 (c)'s mean a range in the same way … or says why it has none"). What goes beyond the answer is that both of (c)'s means get a range, not one.
- *Proposed correction:* In the fourth-reader paragraph: "the range on M-S56 (c)'s second mean". Add that to the "Beyond the answers" paragraph.
- *Stands at:* wording only.

**12. Three labels depart from their answers without saying so.**
- *Where:* M-S58 (a), line 4600 (answer 7 asked for "[checked]"). M-S54 (d), line 4354 (answer 14 asked for "[checked: L3-S28 and L3-S32]"). The census sentence, line 4090 (answer 15 cited the tutorial as checked). §C5.24, line 4932: "each as its answer gives it".
- *What is wrong:*
  - The text writes [relayed … checked by the session started 07:05] in all three places. That is the more accurate label, since the writing session did not read those objects.
  - But §C5.24 says each correction is written as its answer gives it.
  - I checked the relayed line numbers in the L2 and L3 files, and they hold.
- *Proposed correction:* Add to §C5.24: "the labels at findings 7, 14 and 15 written as relayed, since the correcting sitting did not read those objects".
- *Stands at:* wording only.

**13. M-S59 (b): the [checked] on M-S51 (b) covers words M-S51 (b) does not hold.**
- *Where:* lines 4696–4699, against M-S51 (b), lines 3841–3845.
- *What is wrong:*
  - "…applies it to each value of M-S47 to M-S50 with an uncertainty range, the precision and recall of positions included [checked: M-S51 (b), lines 3841 to 3845]". M-S51 (b) says "Each value of M-S47 to M-S50 that carries an uncertainty range". It does not name precision and recall. That they carry ranges is M-S47 (c)'s (line 3535: "Both per corpus with M-S18's intervals").
  - "This portion reads it as M-S51 (b) read it" credits M-S51 (b) with a definition of *agreement value* that it does not state. M-S51 (b) applied the widening to every value with a range, less the ones it excludes by name. The definition is this file's [reading], and the next sentence correctly marks it so.
- *Proposed correction:* "[checked: M-S51 (b), lines 3841 to 3845; M-S47 (c), line 3535]". Write "This portion reads the banner's test in a way consistent with M-S51 (b)'s application of it".
- *Stands at:* wording only (finding 3's correction). By my own check the set of values that stop a fit is unchanged; see check 2.

**14. M-S53 (c): the old clause is kept beside the new one, which contains it.**
- *Where:* lines 4269–4272.
- *What is wrong:*
  - "cut by a left-out stretch (M-S52 (d))" is one kind of "edge of the counted duration (M-S52 (a))", which is the new clause.
  - Under way (A) the old clause refers to nothing. This was the second point of the third reader's finding 12, and it is still open.
- *Proposed correction:* Replace both clauses with "and so is one cut by an edge of the counted duration (M-S52 (a)) other than a piece's start or end".
- *Stands at:* wording only.

**15. Smaller points of completeness.**
- §C5.19's paragraph *What the third reader's corrections changed* (lines 4044–4052) does not name:
  - §C5.19's paragraph *What the second reader's corrections changed*, which finding 17 completed;
  - the status lines of M-S52 to M-S59, since "this section's … status lines" reaches only §C5.19;
  - the reference to L3-S34 added in OQ-M26's heading.
- §C5.24's "34 places" (line 5048) does not say how it was counted. My own split of the diff gives 33 places outside the status lines and §C5.24. The difference may only be how one splits M-S58 (h) or M-S59 (c).

## The five checks, in short

**Check 1: each correction against its answer.** Answers 1 to 17 are each carried out at the right place. I compared the wording of answers 1, 4, 6, 8, 9 and 15 with the text, and it matches. The departures are:
- three labels written [relayed] where the answers had [checked], which is more accurate but not named (finding 12);
- M-S56 (c)'s range given to both means where the answer named one, which is named, but classed two ways (finding 11);
- M-S53 (c), where the answer's new clause was added and the old clause kept (finding 14).

Every other departure is named in §C5.24's "Beyond the answers" paragraph. The defects at findings 1, 3 and 13 of this report come from wording the answers themselves gave.

**Check 2: the derived rules.**
- Finding 1's direct check: sound as a comparison of the two implementations, but it reaches fewer positions than its premise says (finding 4).
- Finding 3's test of an agreement value: I re-checked it value by value. The values that can stop a fit remain the bar-count share and the agreement at each declared coverage. The label overstates what M-S51 (b) says (finding 13). Way (A)'s new per-class values are not covered by that check (finding 2).
- Finding 4's edge rule for way (A): incomplete, as set out in finding 2.
- Finding 5's counted bars: consistent with L3-S31 and M-S52 (a). Way (A)'s per-class mismatch reaches M-S58 (h) as well.
- Finding 10's ranges: (e)'s table is left out (finding 6).
- Finding 11's rules: the zero-ratio and both-zero cases are consistent with M-S53 (a). The pairing rule beyond the answers is consistent with M-S38 (a) ("Their difference per piece is resampled", line 1922). The unreadable-label rule conflicts with M-S59 (c) and M-S33 (c) (finding 1).
- Finding 13's elaborations table: wrong set of tones for M-S46 (finding 3).

**Check 3: additions beyond the answers.** Each listed addition is justified by what it cites. I checked §8.7 at FRAMEWORK.md lines 1033–1034, M-S38 (a) and M-S51 (b). One change is missing from both the answers and the list: the range on M-S56 (c)'s second mean (finding 11). I found no other change in the diff that neither an answer nor the list covers.

**Check 4: overstatement.**
- Absolute claims: "in this file #6 means one implementation" (finding 7); M-S59's heading (finding 8); the premise's "shows in the direct check" (finding 4).
- Labels: findings 7, 9, 12 and 13.
- Counts: the fourth-reader count (finding 10) and "34 places" (finding 15).
- Quotations I verified word for word at their objects: L2 lines 1613 ("the whole sequence of spans"), 2003 ("fewer spans first") and 1599–1601; L3 lines 1237–1240, 1379–1380, 1426–1428, 1446–1447, 1458–1461 and 1483; M-S20's defense, lines 966–967; M-S33 (c), lines 1802–1806; FRAMEWORK.md §8.7, lines 1021–1062; convention 1 (iii), lines 187–189.
- I did not verify the tutorial's line 228 myself; the text labels it as relayed.

**Check 5: change of algorithm.** No correction changes an algorithm of the analysis, and none edits the text of a ratified statement. But:
- the unreadable-label rule departs from the asymmetry of ratified M-S16 (d) and M-S33 (c) for these values without naming it, unlike way (B)'s departure, which is named (finding 1);
- choice (2) does not say that its other way would breach ratified convention 1 (iii), as this file reads that convention (finding 5).

## What I read
- The third correction's diff: whole, lines 1–610.
- The specification:
  - §0: lines 115–197.
  - M-S11: lines 655–684.
  - M-S15 to M-S18: lines 754–873 (M-S15, M-S16, M-S17, and M-S18 (a) to (d) with the start of its defense).
  - M-S20: lines 943–1004.
  - M-S33: lines 1789–1818.
  - M-S38: lines 1917–1952.
  - The banner: lines 2228–2290.
  - The head of M-S45: lines 2946–2995.
  - The head of M-S47: lines 3502–3541.
  - M-S51: lines 3833–3871.
  - The end of the second portion's records, §C5.19 to §C5.23, and §C5.24 in full: lines 3968–5051 continuously.
- The third reader's findings: whole (208 lines).
- The answers to them: whole (298 lines).
- FRAMEWORK.md: lines 1015–1066.
- gate_and_preset_policy.md: lines 175–313.
- The L2 specification: lines 1567–1626 (L2-S35 with its entries, the head of L2-S36 with its defense); lines 1826–1975 (L2-S40, L2-S41, L2-S42 with their entries); lines 1990–2021 (the end of L2-S43 with the tie order).
- The L3 specification: lines 243–270 (L3-S4); lines 1237–1486 (L3-S28 to L3-S35 with the record beside L3-S35).

## Asked but not read
- The L2 specification lines 1627–1825 (the rest of L2-S36, L2-S37 to L2-S39, and the head of L2-S40's face) and lines 1976–1989 (the statement and defense of L2-S43). I read L2-S43's entries only.
- M-S18 was read only through the start of its defense (line 873). Its item (a), which is what is cited, was read.
- Outside the list, and not read: the first reader's answers file, the DCML tutorial page and guiding_principles.md. Points resting on them are taken from the files that relay them, and are marked so above.
