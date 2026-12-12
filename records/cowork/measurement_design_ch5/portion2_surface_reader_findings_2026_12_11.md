# The fresh reader's findings on the ratification surface of chapter 5's second portion, and what was done, 2026-12-11

> Written by the Cowork session started 20:34 on 2026-12-11 (`claude-opus-5-5`), on `records/cowork/progress.md`
> ("Next", item 1). The reader was a fresh subagent given the surface's first draft
> (`ratification_surfaces/cowork_measurement_design_chapter5_portion2_ratification_surface_2026_12_11.md`), its sources
> (§C5.13 to §C5.18 and the chapter banner of `cowork_derived_specification_measurement_design_2026_12_09.md`; the L3
> specification's terms table, L3-S8 to L3-S12, L3-S17 and OQ-L3-2; the rulings log's entries of 17:40 and 19:32; IC-L1
> S-29 and S-31; L2-S44; the first portion's surface for the form) and the user's rules on such surfaces, and asked to
> check correctness at the sources, the proposed L3 wordings, the trailing-rest point, completeness, coherence and
> wording. Its report stands below word for word; the line numbers in it refer to the first draft. The answers follow.

## The report

Fresh-reader check of the chapter 5, portion 2 ratification surface (`/mnt/user-data/outputs/cowork_measurement_design_chapter5_portion2_ratification_surface_2026_12_11.md`). The cited sources match in most places. Four findings are substantive (1–4); the rest are smaller.

**Checks that found nothing wrong**
- **L3 quotations:** every one matches word for word at the cited lines: line 70, 479–483, 514–517, 380–381, 419 and 410.
- **"Last moment":** it occurs in exactly three places (lines 70, 480, 481). A search across line breaks found no others.
- **Third sentence of L3-S10:** the claim that it must read the same instant is right.
- **Start-edge wording:** "a change point, or the working span's start edge" is correct. IC-L1 S-32 (lines 940–941) says the span's start and end are "each … a span edge … and not a change point".
- **L3-S17 and OQ-L3-2 citations:** lines 781–790, 842 and 1653–1655 are right.
- **Completeness:** every item the specification lists for ratification is carried: M-S49 (d), M-S49 (e), M-S50 (f) and the widening question of M-S51 (b). Nothing is put to Vincent that the specification does not support.
- **One item I could not verify:** the DCML reference file (lines 717–731) is not among my sources. See finding 13.

**Findings**

1. **The trailing-rest conclusion is overstated.**
   - *Where:* surface lines 146–148 (and OQ-M18 at line 349); in the specification, M-S47's false-negative path (around lines 3572–3574) and OQ-M18 (lines 3815–3816).
   - *What is wrong:* the surface says "no arrival and no cadence are published there". But L2-S44 makes the silent reading and the continuing reading rivals ("The two are rivals"). L3-S19 says "Rival cadences are read off L2's rivals at that phrase end", so a rival cadence is still published from L2's continuing reading. L3-S18's falsifier also fires "if a phrase end carries an empty cadence field". The surface also drops "principal", which the specification keeps.
   - *Fix:* "no *principal* arrival or cadence is published there; the cadence field carries a value under L3-S18, and a rival cadence is read off L2's continuing rival (L3-S19)". Make the same change in the specification.

2. **L3-S10's first sentence is left unamended, against the ruling's named scope, and the reason given misses the conflict.**
   - *Where:* surface lines 137–138.
   - *What is wrong:* the 19:32 ruling names "L3-S10 (its first two sentences)". The first sentence says "published as two positions"; L3-S11 says an elided boundary "is published as one position". The surface's reason ("names no instant") does not address this two-versus-one wording.
   - *Fix:* either amend it, e.g. "…as two positions, which may coincide; at an elided boundary they are the one position of L3-S11", or argue explicitly why "two" and "one" do not conflict.

3. **"Onset" collides with a defined term.**
   - *Where:* both alternatives' wordings (lines 156–162 and 180–183).
   - *What is wrong:* L3's terms table (line 57) defines onset as belonging to an event: "A change point is an onset or release of an eligible event." A last slice can begin at a release, and the surface's own trailing-rest case does: "the rest's onset … the last chord's release".
   - *Fix:* write "the start of the phrase's last slice". The ruled instant does not change. Say on the surface that this is a word fix, not a change to the ruling.

4. **L3-S8's sentence contradicts the ruled instant at the span's end edge under question 2's option C.**
   - *What is wrong:* "both span edges are candidate phrase ends" (lines 380–381). Under the ruled instant the end edge can never be a phrase end, and the new terms-table entry itself names only the start edge. So option C leaves a sentence that is false, not merely "looser" (line 224).
   - *Fix:* state this in question 2's "Why it arises" and in C's rating.

5. **A possible tension with L3-S10's falsifier.**
   - *What is wrong:* the falsifier fires "if a phrase end is moved to coincide with an arrival without the phrase model's decision" (line ~502). The new elision rule sets the closing phrase's end equal to the arrival by rule.
   - *Fix:* add to L3-S11's new sentence that the elided position is the boundary the phrase model decided, or add the case to "Not falsified by".

6. **The falsifier clause added to L3-S11 has three problems.**
   - *Justification overstated (line 167):* L3 statements carry one falsifier per statement, not one per rule. For example, L3-S10's phrase-end sentence has no clause of its own.
   - *Outside the ruled scope:* the clause goes beyond "the added rule", so present it as separable.
   - *Wording:* the observable is "grouping units at an elided cadence" (line 533), which does not cover published phrase ends. The clause also collides with "Not falsified by: a rival reading the position as an ordinary phrase end with no elision" (line 535). Restrict it to "in a reading that marks the boundary elided" and widen the observable.

7. **Line 92 is wider than the ruling.**
   - *What is wrong:* the surface says the alternatives "change no unit, rival, mass or arrival L3 decides". The ruling says "no arrival L3-S10's defense places", and finding 1's trailing-rest case shows that arrivals can depend on the instant.
   - *Fix:* use the ruling's words.

8. **Wrong count of the first reader's findings (line 55).**
   - *What is wrong:* the surface says "14 upheld, 1 partly". §C5.18 says "Finding 1 partly upheld … findings 2 to 14 upheld; finding 15 upheld but for its last point."
   - *Fix:* "13 upheld, 2 in part".

9. **Unfilled placeholder (line 5):** "blob `<BLOB>…`".

10. **The [checked] label at line 83 covers more than its source says.**
    - *What is wrong:* the standing file's §3 (lines 150–167) names M-S26, M-S28 (f) and the widening, but not OQ-M13.
    - *Fix:* put the OQ-M13 ruling under its own source (the rulings log, 19:32).

11. **Caplin "deceptive" is overstated.**
    - *Where:* surface lines 251–253 and 280; specification M-S49 (e).
    - *What is wrong:* in L3's Caplin table (around lines 800–806), V–I6 is deceptive only in view (ii), with top degree 1̂ or 3̂. Otherwise it gets "none", and in view (i) the type is not computable (rule R4).
    - *Fix:* qualify the claim to that case.

12. **Question 3 has an "only" claim and an interim that do not hold.**
    - *"Only" (lines 270–271 and 296):* under way 1 the DCML table is our own writing of DCML's definitions as feature rules. Example: "upper voice" read as the highest pitch, in view (ii), which is not validated. So a disagreement can still come from that translation, not the analysis. Soften "only".
    - *"3 is what 1 publishes in the meantime anyway" (line 297):* this conflicts with M-S49 (e)'s own text for way 1: "until it is applied, only the place (M-S48) and the merged counts of (c) by vocabulary are published". Way 3 says "the types published beside each matched pair as counts".
    - *Fix:* make the specification and the surface say the same thing about the interim.

13. **One label looks wrong (line 246).**
    - *What is wrong:* "[checked: the reference, lines 717 to 731, as quoted in M-S49 (b)]" reads as relayed from the specification. The quotations do match M-S49 (b) word for word.
    - *Fix:* use [relayed] unless the reference itself was re-read.

14. **Question 2's short form breaks its own ruling.**
    - *Missing ground:* the ruling of 2026-12-09, 08:10 requires "one line on each of the three grounds (towards the ultimate objective, towards the guiding principles, the meta level)". The alternatives at lines 219–225 have no meta-level line, and they drop "Towards".
    - *"You did not name" is arguable:* the 19:32 ruling lists the L3-S8 rewording as "to be put with it".

15. **Question 4 contains absolutes and a possibly manufactured option.**
    - *Option A (line 358):* "every phrase, cadence and section fact … is graded" is too wide. The type is not graded under the way-3 interim, section names are not graded (M-S50 (d)), and elision counts stop nothing.
    - *"Is stopped" (line 360):* should read "can be stopped when its fall exceeds its uncertainty range".
    - *Option B:* the heading says "stated", and the 17:40 ruling already covers "every agreement value of chapter 5". Option B therefore re-opens a ratified ruling. Either drop it or frame it plainly as amending the 17:40 ruling.

16. **Way 2 cites #20 (line 282) for the wrong idea.** Writing the table before seeing results is not #20 as the surface defines it at line 20 ("no value is graded on data that helped fit it").

17. **Quotes and line ranges:**
    - The ruling quote (line 107) ends "portion." without an ellipsis; the source continues ", then entered by edit list…".
    - The widening quote (line 307) stops before "as a fall of chapter 2's values does" without an ellipsis.
    - The falsifier is cited as "lines 533 to 535"; it is 533–534.

18. **Jargon used without a plain explanation:**
    - change point, working span, rival, mass (line 92);
    - view (i)/(ii), R1–R6 (line 272);
    - BCMH (line 398), OQ-M7 (line 319);
    - DCML, *When in Rome*, "whole label" (line 359);
    - blob and HEAD.

19. **"Against" and duplicated definitions.**
    - Line 141 has "[reading, against the text quoted above]". Use "read at the text quoted above".
    - Alternative A's cost says "one definition sentence", but A writes two (terms table and L3-S10).

20. **Possible omissions in L3-S9 and question 2's wording (not decided on the surface).**
    - L3-S9 (iii) measures "the distance in bars from the preceding phrase end". Under the ruled instant and question 2's rewording, that runs from a candidate boundary to the start of the previous phrase's last slice. If the intent is phrase length, this is an algorithm question. Flag it to Vincent; do not fix it as documentation.
    - In question 2's proposed L3-S8 wording, "its units" is ambiguous (the partition or the working span?). Write "the partition's units".

21. **One specification sentence is too wide.** M-S47 (a): "the analysis's last phrase end, the onset of the piece's last slice" is false when the last unit is a between-phrase stretch (L3-S12).
    - *Fix:* "…the onset of its last phrase's last slice".

## What was done, finding by finding

Each was checked at its object by the writing session before it was acted on.

1. **Upheld.** Read L3-S18 (its falsifier: *"falsified if a phrase end carries an empty cadence field"*) and L3-S19
   (*"Rival cadences are read off L2's rivals at that phrase end"*). Surface, M-S47's false-negative path and OQ-M18
   now say: no principal arrival; the principal cadence field carries *no cadence* with its reason; a rival cadence is
   read off L2's rival that carries the harmony through the rest.
2. **Upheld.** Both alternatives now amend L3-S10's first sentence: *"…as two positions, which may coincide; at an
   elided boundary they are the one position of L3-S11."*
3. **Upheld.** Read L3 line 57. The wordings say *"start"*; the surface states this is a word fix, the ruled instant
   unchanged. The specification's trailing-rest sentence says *"the start of the rest"*.
4. **Upheld.** Leaving L3-S8 as it is would leave a false sentence, so no real alternative remained: the former
   question 2 is removed, and the L3-S8 and L3-S9 rewordings are part of both alternatives of question 1, the reason
   stated in its facts.
5. **Upheld.** L3-S11's added sentence now says the elided position is *"the boundary the phrase model decided"*.
6. **Upheld.** The justification is reworded (*"so that the added rule can be checked like the rest of the statement"*,
   marked [reading]); the clause is presented as beyond the ruled places and separable; it is restricted to *"a reading
   that marks the boundary elided"* and the observable widened to *"grouping units and published phrase ends"*.
7. **Upheld.** The ruling's own words are quoted.
8. **Upheld.** Read §C5.18: 13 upheld, 2 in part.
9. **Upheld.** Filled when the specification's last change was made.
10. **Upheld.** OQ-M13 cited to the rulings log, 19:32, [checked] there.
11. **Upheld.** Read L3's Caplin table and R4. Surface and M-S49 (e) (both places) qualified: deceptive in view (ii)
    with ^1 or ^3 on top; *none* with another top degree; *type not computable* in view (i).
12. **Upheld, both points.** Way 1's rating says a disagreement can also come from how DCML's definitions are written as
    rules over L3's features. M-S49 (e) way 1's interim sentence changed to *"until it is applied, way 3 holds"*, matching
    the proposal *"1, with 3 until it is applied"*.
13. **Upheld.** Labelled [relayed: M-S49 (b), read at the reference by the deriving session].
14. **Moot.** The former question 2 is removed (finding 4).
15. **Upheld.** Option A's rating narrowed (phrase-end, cadence-place and section-boundary values, the type values once
    they exist; *"can be stopped"* when a fall exceeds its range). Option B removed, with a note why: the 17:40 ruling
    already covers these values.
16. **Upheld.** #20 removed from way 2; *"fixed before any result is seen"* stands without it.
17. **Upheld.** The ruling quote carries *"[…]"* and now includes its optional sentence; the widening is quoted from the
    17:40 log entry, whole as far as it goes; L3-S11's falsifier cited as lines 533 to 534.
18. **Upheld.** A list of plain explanations added to part 0 (L2 and L3, change point and slice, working span, rival and
    mass, arrival and elision, DCML, RomanText, *When in Rome*, TAVERN, BCMH, whole label, the widening); blob explained
    in the banner; *HEAD* replaced by *the latest commit*; OQ-M7, views (i) and (ii) and R1 to R6 explained where used.
19. **Upheld.** *"read at the text quoted above"*; A's cost says two definition sentences.
20. **Upheld.** Read L3 lines 427 to 428. Recorded as OQ-M19 in §C5.15 and in the surface's facts of question 1, as an
    algorithm question for the user, not reworded; *"the partition's units"* written in L3-S8's wording.
21. **Upheld.** M-S47 (a): *"the start of its last phrase's last slice, lies before the piece's end instant"*.

**Also done by the writing session, on its own sweep for absolutes:** *"every later reader"*, *"view (i) reads only the
bass and the chords"* and *"every left-out file and mark"* narrowed to what their objects establish.
