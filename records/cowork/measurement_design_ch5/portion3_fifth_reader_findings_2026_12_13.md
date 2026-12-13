# The fifth fresh reader's findings on chapter 5's third portion (the fourth correction), 2026-12-13

> Recorded word for word by the Cowork session started 08:35 on 2026-12-13 (`claude-opus-5-5`). The reader was a fresh
> subagent (`claude-opus-5-5`, Read tool only), given: the diff of the fourth correction
> (`portion3_fourth_correction_diff_2026_12_13.diff` beside this file, blob `a7f59925a0…`, against the specification's
> blob `3858b9a48c…`); the fourth reader's findings file (blob `e792116e2a…`) and its answers file (blob
> `024d733265…`), both outside git and checked by `git hash-object` on the device; the specification at blob
> `aaa1ea26d0…` at the passages where the fourth correction derives a rule (M-S52 whole; M-S54 (d); M-S58 (i) and its
> defense; M-S59's heading, (b) and (c); OQ-M23 to OQ-M27; §C5.19's paragraph *What the fourth reader's corrections
> changed*; §C5.24's choices and its last three paragraphs) and at the objects they cite (§0, M-S15 to M-S18, M-S20,
> M-S33, M-S38, the head of M-S47, M-S51, and any other cited statement it chose to locate); the L3 specification (blob
> `6b1d31e333…`) at L3-S4, L3-S5 (iii) and L3-S30; the L2 specification (blob `508b4e0d5d…`) at §0 lines 45 to 65 and
> L2-S44 with the rulings beside it (lines 2022 to 2077); `FRAMEWORK.md` §8.7 (blob `7f10864529…`, lines 1021 to 1062);
> the ten conventions (`docs/rules/gate_and_preset_policy.md`, blob `7442723431…`, lines 175 to 313). Every staged copy
> was checked equal to its blob on the device. It was asked the five checks the third and fourth readers were asked.
> Their prompt wording is not recorded in any file this session found; the five were put in the words of the headings
> of the fourth reader's report, *The five checks, in short* (that file, lines 162 to 191): each correction against its
> answer; the derived rules; additions beyond the answers; overstatement; change of algorithm. The brief gave §C5.19's
> paragraph at lines 4039 to 4049, which was wrong (the reader found it at 4055 to 4065). Its line numbers refer to the
> specification at blob `aaa1ea26d0…`. The report follows, unedited (only the harness's two-space indentation of every
> line removed).

Line numbers are those of the specification as it now stands, unless another file is named. Anything marked "(my inference)" is my own reasoning and is not stated by a source.

## Findings, most serious first

**1. Under way (A), the ground truth's change classes at the edges of a no-harmony stretch are set by a rule this file wrote. The analysis's classes at the matching silent-span edges are whatever L3-S30 publishes, which is unstated (OQ-M27). So an analysis that agrees with the annotation can still show per-class differences by construction.** Stands at a derived rule: finding 2, together with the silent-span rule added beyond the answers.
- *Where:* M-S52 (d) (A), lines 4192–4206. M-S52 (b), *Silent spans*, lines 4171–4181. OQ-M27, lines 4861–4866. Choice (4), lines 5067–5071. Against: M-S52's heading (4142) and defense (4257–4259), and M-S16 (a) (793–798).
- *What is wrong:*
  - (A) says: "The boundary where the stretch begins carries *no harmony* only. The boundary where it ends carries *no harmony* and each of the five classes whose value differs between the last label before the stretch and the first label after it." This compares the labels on either side of the stretch, as though the stretch were transparent.
  - (b) says of the analysis: "Which of the five classes L3-S30 publishes with such a boundary is not stated … it enters each per-class value by the classes L3-S30 publishes with it."
  - The heading reads the ground truth "by the definitions L3-S30 gives for the analysis", and the defense says this is done "so that one definition serves both sides".
  - M-S16 (a): "The analysis agrees there only where it publishes no chord over that span (a span it publishes with the chord field "silent" … counts as no chord)".
  - A case (my inference). The annotation writes `I`, then `@none` over a general pause, then `I`. The analysis publishes I, then a silent span over the same stretch, then I. By M-S16 (a) the analysis agrees. The ground truth has a boundary carrying *no harmony* only at each edge, so no per-class boundary at all. If L3-S30 compares the two adjacent spans (its falsifier: "a change class is wrong for the two adjacent spans", L3 line 1326), the analysis has a *root* boundary at each edge, and perhaps *quality*, *figure* or *tonality* as well. If L3-S30 publishes no class there, the analysis has none even where the key does change across the stretch.
  - So for nearly every answer to OQ-M27, the per-class boundary ratio, the per-class bar-count share (a value that can stop a fit, M-S59 (b)), the coarser view of M-S53 (c) and the per-class metric-class overlap differ over music where the analysis agrees.
  - (A) puts such a difference down to "the difference over sounding no-harmony music". But this music is silent, not sounding. Choice (4)'s cost and OQ-M27 do not mention the case either.
  - (A)'s reason, "No value … is formed for the class *no harmony*, since the analysis publishes no such class", is also narrower than the record. (b) shows that the measurement can pick out the analysis's silent-span edges, since it publishes their number per class, so a no-harmony comparison against them could be formed.
- *Suggested fix:* Make the ground truth's classes at the edges of a no-harmony stretch follow the rule L3-S30 applies at a silent span's edges, so that one definition serves both sides, and tie that rule to OQ-M27. Until OQ-M27 is answered, either set the boundaries at no-harmony edges and at silent-span edges apart on both sides in the per-class values (as augmented sixths are set apart, with their number published), or name the by-construction difference. In both cases add the silent, agreeing case to choice (4)'s cost and to OQ-M27.

**2. In M-S59 (c), the symmetric rule for unreadable labels makes the analysis's figure and the ceiling's figure stand on different counted durations. Ratified M-S38 (a) pairs them per piece, and this cost is not named.** Stands at a derived rule: finding 1.
- *Where:* M-S59 (c), lines 4774–4780. Choice (5), lines 5072–5074. Against: M-S38 (a), lines 1920–1922, and M-S52 (a), lines 4155–4156.
- *What is wrong:*
  - M-S59 (c) now treats an unreadable label of either side "by M-S52 (a)'s rule". For a label of which none of the values can be read, that rule says "neither side's boundaries inside it are counted", so on the pair, a compared-side label of that kind takes its duration out of the counted duration.
  - The analysis's figure on the same piece is formed against the reference side alone, where no compared-side label exists, so its counted duration keeps that stretch (my inference).
  - M-S38 (a) requires the two figures "on the same pieces, with the same reference side and the same crediting", and "Their difference per piece is resampled as a difference".
  - Under M-S33 (c)'s asymmetry, the reference side alone fixes the counted duration, and the two figures stand on one duration. The symmetric rule loses this. M-S58 (h) shows the file already cares about it there: "so that the two stand on one duration".
- *Suggested fix:* Either form the analysis's values on a paired piece over the same counted duration as the ceiling's, leaving out the compared side's unreadable stretches there too, with their duration published; or state the mismatch in M-S59 (c) and give it to choice (5) as a cost of the symmetric rule.

**3. In M-S59 (c), the reason given for departing from M-S33 (c) is wider than the facts, and it contradicts choice (5).** Stands at a derived rule (the departure's reason).
- *Where:* M-S59 (c), lines 4777–4779. Choice (5), lines 5072–5074. M-S59 (b), lines 4746–4748.
- *What is wrong:*
  - M-S59 (c) says: "The reason: a count of boundaries has no form of disagreement".
  - Choice (5) offers, as its first way, to keep the asymmetry "(and then a count-form of *"counted as disagreement"* is stated)". That presupposes that a form exists.
  - The bar-count share is itself an agreement share in M-S11's unit (M-S59 (b): "an agreement share in M-S11's unit"). For it, "counted as disagreement" has an obvious form: a bar holding a compared-side unreadable label counts as a bar where the counts do not agree (my inference). Only the ratio and the overlaps lack a ready form.
- *Suggested fix:* Narrow the reason, for example: "the boundary ratio and the two overlaps have no stated form of disagreement; for the bar-count share one exists, a bar holding such a label counted as not agreeing". Keep the second reason, that M-S16 (d)'s guard against gaming does not reach a human annotation, which holds.

**4. M-S52 (a), a label readable on some values only: the rule leaves several cases open.** Stands at a derived rule: finding 1.
- *Where:* M-S52 (a), lines 4152–4155. Against: M-S16 (d), lines 805–807, and M-S52 (b)'s augmented-sixth rule, lines 4167–4170.
- *What is wrong (each point my inference unless quoted):*
  - (i) The rule says the boundaries at the label's edges "are counted by their other classes, as (b) treats augmented sixths". The augmented-sixth rule is complete because "between an augmented sixth and any other chord the quality differs", so a boundary always remains. An unreadable value has no such guarantee. Where no readable value differs at an edge, nothing says whether the label start counts in the values for all boundaries. The same question arises for an analysis boundary at that position whose only classes are the suppressed ones.
  - (ii) The rule applies "at its two edges, on either side". On the analysis's side, nothing says whether "at its edges" means the exact position or something wider. Per-bar counts would treat an analysis boundary one beat away as a full-class boundary.
  - (iii) M-S16 (d) publishes an unreadable label's "duration … with its cause". The partly-readable case publishes only "their number". The label is also kept in every class's counted duration, whereas M-S16 (d) leaves it out of that axis's graded duration. This is not named as M-S16 (d) read for counts.
  - (iv) Under way (A), the end boundary of a no-harmony stretch compares "the last label before the stretch" with "the first label after it". If either is partly unreadable, the suppression "at its two edges" does not reach that comparison, because the stretch's end is not one of that label's edges.
- *Suggested fix:* State whether such a label start (and the analysis's boundary there) counts in the values for all boundaries, and publish the number. Define "at its edges" for the analysis's side, for example "in the bars holding those edges". Publish the label's duration with its cause, or say why the count stands in for it. Extend the suppression to (A)'s comparison across a stretch.

**5. Choice (4)'s cost is narrower than what way (A) does, and "under (B) they count nowhere" is wider than way (B).** This is wording on the ratification surface, carrying a derived rule's cost.
- *Where:* Choice (4), lines 5069–5072. Way (B), lines 4207–4209. M-S16 (a), lines 793–794. §0 lines 149 and 151.
- *What is wrong:*
  - The cost says the analysis's changes "count against the per-class boundary ratio and bar-count share". Under (A) they also enter the values for all boundaries, the duration overlap and the metric-class overlap (by (A): "counted by their own classes, as everywhere").
  - "under (B) they count nowhere": (B) takes them out of "every value of M-S53", and its counted bars take them out of M-S58 (h). But M-S16 (a) keeps a no-harmony span "in the graded duration", and §0 measures over- and under-segmentation "as a share of the graded duration". So the analysis's segmentation over the stretch still counts in M-S13 (my inference).
  - The silent, agreeing case of finding 1 above is missing from the cost.
- *Suggested fix:* Write "count against the boundary ratio, the bar-count share and both overlaps, for all boundaries and per class", and "under (B) they count in no value of M-S53 or of M-S58 (h)". Add the case of finding 1.

**6. M-S52 (a)'s pointer to way (A), and (A)'s edge rule, do not settle a no-harmony stretch that meets an edge of the counted duration.** Mostly wording, with one gap in completeness at the derived rule of finding 2.
- *Where:* (a), lines 4146–4151 and 4159–4160. (A), lines 4193–4198.
- *What is wrong:*
  - (a) now defines a boundary as including a label start "where a no-harmony label begins or ends". Read literally, that includes the start between two no-harmony labels, which (A) excludes: "A label start between two no-harmony labels is not a boundary".
  - (a) counts "a piece's start" and each edge of a left-out passage "as a boundary on neither side". (A) says "A label start where a no-harmony label begins … is a boundary of the ground truth". Which governs is not stated where a no-harmony label begins at a piece's start, or just after a passage left out or a fully unreadable label. The same holds where a no-harmony label ends at such an edge. (a)'s last sentence, "under its way (A) their edges are boundaries as (A) says, not edges of the counted duration", can be read either way (my inference).
- *Suggested fix:* In (a), write "where a no-harmony label begins after a chord label, or ends before one". Add: "an edge of the counted duration that coincides with a no-harmony stretch's edge is counted as (a) says".

**7. The silent-span exception in (c) would count a boundary between two silent spans. The ground truth's rule excludes the matching case.** Stands at a derived rule (the silent-span rule added beyond the answers); minor.
- *Where:* (c), lines 4185–4186. (b), lines 4177–4178. Against (A), lines 4197–4198.
- *What is wrong:* (b) counts a boundary at a silent span's edge "whatever classes L3-S30 publishes with it". A boundary between two adjacent silent spans, with nothing changed, would then be counted. The ground-truth side's counterpart, "A label start between two no-harmony labels", is not a boundary. Whether L2 can publish two adjacent silent spans was not established in what I read (my inference: L2-S44 speaks of one span over a silence, and L2's boundaries are a subset of change points).
- *Suggested fix:* Write "other than one at a silent span's edge where the span on the other side is not silent", or note that L2 cannot publish the case.

**8. Two citations in the silent-span passages are wider than, or misclass, what they cite.** Wording only.
- *Where:* M-S52 (b), lines 4176–4177. OQ-M27, lines 4862–4864.
- *What is wrong:*
  - Both call their source "the ruling beside L2-S44, Ruling 2 [checked: L2 file lines 2074 to 2076]". The text at those lines is a note "carried, UNSETTLED" beside Ruling 2, and its words are "**Left for the application, not ruled:** … which tonality a silent stretch carries". It is not a ruling. The sense quoted is right; the class is wrong.
  - OQ-M27 says "a silent span has no root, quality or inversion (L3-S5 (iii); M-S54 (a))". L3-S5 (iii) (L3 lines 277–278) states only "the chord symbol carries L2's named reason ("silent") and no root". The quality and the inversion rest on M-S54 (a), this file's own statement.
- *Suggested fix:* Write "the note carried beside L2-S44's Ruling 2, marked unsettled (*"Left for the application, not ruled"*)". In OQ-M27, write "no root (L3-S5 (iii)); no quality or inversion (M-S54 (a), this file's reading of L2-S44's chord field)".

**9. M-S52 (e): an "oracle cross-check against the score's notated time signatures and bar lines" names the tool's input, not an oracle.** Stands at a derived rule: finding 4; minor.
- *Where:* lines 4235–4237.
- *What is wrong:* The tool computes S-35's class from the notated time signatures and bar lines, so those are its input. An oracle cross-check needs the class established independently at the declared positions, for example read by hand by S-35's rule (my inference).
- *Suggested fix:* Write "by an oracle cross-check against S-35's class read by hand off the score's notated time signatures and bar lines at declared positions".

**10. §C5.19's new paragraph "What the fourth reader's corrections changed" leaves out two of the changes it should list.** Wording only.
- *Where:* lines 4055–4065. Against: the diff, lines 33–35 and 24–25.
- *What is wrong:*
  - It does not name the paragraph "What the third reader's corrections changed", which finding 15 changed (diff lines 33–35).
  - Its "this section's status lines" does not clearly cover §C5.19's line on what is in git (diff line 25). §C5.24's list beyond the answers names it (line 5171).
  - The fourth reader's finding 15 named the same kind of omission in the previous round.
- *Suggested fix:* Add "§C5.19's paragraph *What the third reader's corrections changed* and its line on what is in git".

## The five checks, in short

**Check 1: each correction against its answer.** Corrections 1, 2, 3, 4 and 6 are each made at the right place. Their text matches the answers word for word (M-S52 (a), (b), (d) (A) and the falsifier; M-S59 (c); M-S54 (d); M-S52 (e) and the premise; M-S58 (i); OQ-M23; choices (4) and (5)). The departures are three, all expected or named:
- In (A), the answer's placeholder "[to be checked at L3-S30 and L2-S44 first, as above]" became "((b))" after the read the answer asked for.
- The silent-span rule in (b) and (c), and OQ-M27, are named beyond the answers.
- Answer 5's closing note became a parenthesis in choice (2).

I found no departure that is not named.

**Check 2: the derived rules.**
- Finding 3 (the elaborations' table): sound, and consistent with §0 lines 182–185 and M-S46 (a) and (b).
- Finding 6 (the range on (e)'s table): sound.
- Finding 4 (what the direct check reaches): sound, apart from finding 9 above.
- Finding 1 (unreadable labels): sound in the main measurement for a label that can be read on no value. Incomplete for a label readable on some values (finding 4 above). On the pairs, its departure from M-S33 (c) carries an unnamed cost under M-S38 (a) (finding 2) and a reason that is too wide (finding 3).
- Finding 2 (way (A)): consistent with the five-class falsifier as amended, but its edge rule is not the one L3-S30 applies on the analysis's side. Per-class values then differ over silent music where M-S16 (a) says the analysis agrees (finding 1). Its edge cases are partly open (finding 6).
- The silent-span rule: consistent with L2-S44, L2's §0 *Boundary* and L3-S30 as read. It depends on OQ-M27 for every per-class value, and it admits the case of finding 7.
- I found no value that cannot be formed. I found no boundary counted twice, apart from the open case in finding 4 (i).

**Check 3: additions beyond the answers.** Each addition in the list at lines 5168–5171 is justified by what it cites: L3-S30 at lines 1299–1305, L2-S44 at lines 2022–2026, L2's §0 at line 54 and L3-S5 (iii) at lines 277–278 hold as quoted. The citation to the note beside Ruling 2 is misclassed (finding 8). At my passages, I found no change in the diff that neither an answer nor that list covers.

**Check 4: overstatement.**
- Absolutes: "a count of boundaries has no form of disagreement" (finding 3); "under (B) they count nowhere" (finding 5); OQ-M27's "no root, quality or inversion" credited to L3-S5 (iii) (finding 8).
- "The analysis's side has no unreadable label in this measurement" is marked [reading] and holds as far as I can see.
- "a reproduce-check alone cannot show a misreading" holds.
- Labels I checked at their objects, all true: M-S59 (c) at lines 1802–1806; M-S20's defense at lines 966–967 ("One implementation for both the fit and the grading is #6"); L3-S30; L2-S44; L2's §0; L3-S5 (iii); convention 1 (iii) at lines 187–189. The one misclass is "the ruling … Ruling 2" (finding 8).
- Counts: "Five choices" matches its list; "15 findings … all 15 upheld, findings 7 and 9 in part" matches the answers file.

**Check 5: change of algorithm.** No correction changes an algorithm of the analysis. M-S59 (c)'s departure from ratified M-S33 (c) is named and goes to the surface as choice (5), but its cost under ratified M-S38 (a) is not named (finding 2). Three readings of ratified statements are not named as readings:
- M-S52 (a)'s partly-readable case keeps the label in the counted duration, where ratified M-S16 (d) leaves an unreadable label out of the axis and publishes its duration (finding 4 (iii)).
- Under (A), the classes at a no-harmony stretch's end are compared across the stretch. This file should say why that is not "graded as a neighbouring chord", which is M-S16's falsifier (line 824) (my inference: it plausibly is not, since only a boundary's classes are read across the stretch and the stretch itself is not graded as a chord).
- OQ-M27 asks for an answer that would complete settled L3-S30. It is correctly put as a question for the user.

## What I read
- The fourth correction's diff: whole, lines 1–498.
- The fourth reader's findings: whole, lines 1–218.
- The answers to them: whole, lines 1–294.
- The specification:
  - §0, lines 115–197.
  - M-S15 to M-S18, lines 754–873.
  - M-S20, lines 943–1004.
  - M-S33, lines 1789–1818.
  - M-S38, lines 1917–1952.
  - M-S45 (f) to (h) through the head of M-S46 (b), lines 3060–3149.
  - §C5.19 from "What the second reader's corrections changed" through M-S54's premise, lines 4035–4443. This includes M-S52 whole, M-S53 and M-S54 (a) to (e). Note: §C5.19's paragraph "What the fourth reader's corrections changed" stands at lines 4055–4065, not 4039–4049 as the request gave.
  - The end of M-S57 through OQ-M27, lines 4625–4869: M-S58 whole, M-S59 whole, OQ-M20 to OQ-M27.
  - §C5.24 from its earlier list beyond the answers to the end of the file, lines 5040–5183, choices (1) to (5) included.
- L3 specification: L3-S4 and L3-S5, lines 243–300; L3-S30 with the head of L3-S31, lines 1295–1336.
- L2 specification: §0, lines 45–65; L2-S44 with the rulings and notes beside it, lines 2022–2077.
- `FRAMEWORK.md` §8.7, lines 1021–1062.
- `docs/rules/gate_and_preset_polic y.md`, lines 175–313.

## Asked but not read
- The head of M-S47 (lines 3502–3541) and M-S51 (lines 3833–3871). They are cited by M-S59 (b) and choice (1), which are outside my subject (finding 13 and the wording corrections), so I did not read them.
- M-S23, M-S24 (a), M-S25 (c), M-S30 (a), M-S34, M-S45 (b) as a separate read, M-S46 (c), M-S53 (d) as a separate read, M-S55 (f), M-S13, and L3-S31 beyond its head. Points that touch them (M-S13 in finding 5, M-S55 (f) in M-S58 (i)) rest on §0 or on the citing text, and are marked as my inference where they do.
