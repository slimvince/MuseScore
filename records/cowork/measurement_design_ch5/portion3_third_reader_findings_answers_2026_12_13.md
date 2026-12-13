# Answers to the third fresh reader's findings on chapter 5's third portion, 2026-12-13

> Written by the Cowork session started 07:05 on 2026-12-13 (`claude-opus-5-5`). The findings are in
> `portion3_third_reader_findings_2026_12_13.md` beside this file; its line numbers, and those below, refer to the
> specification file at blob `a8884ddbad…` (not in git; `HEAD` = `origin/master` = `36e06ec027`, where the file is blob
> `cdb5c65579…`). Each finding was checked at its object, read as a staged copy by the Read tool: the specification,
> the L2 file (blob `508b4e0d5d…`), the L3 file (blob `6b1d31e333…`), the conventions (blob `7442723431…`) and the
> saved tutorial page; `docs/rules/guiding_principles.md` was read at `HEAD` by `git show` (#6 at line 23, #19 at lines
> 119 to 126). **None of the corrections below is written into the specification yet**; they wait for the correcting
> sitting (`records/cowork/progress.md`). A correction marked [reading] is a rule this sitting derives; the correcting
> sitting writes it with that label.
>
> **Algorithm.** No correction below changes an algorithm of the analysis or the content of a ratified statement.
> Finding 2 names a departure from guiding principle #6 in how the measurement is implemented, and adds it to choice (2)
> on the ratification surface. Finding 4 completes way (A) of choice (4). Finding 3 changes the stated ground of
> M-S59 (b)'s test and, as far as this sitting read, not the values it picks.

## Finding 1. M-S52 (e): the direct check uses L1's output as the reference

**Verdict: upheld.**

**Checked at:** M-S52 (e), lines 4159 to 4164, and its premise, lines 4202 to 4205 [checked]. Convention 1 (iii),
`gate_and_preset_policy.md` lines 187 to 189 [checked]: our own outputs are *"never a standard of correctness"*.
#19, `guiding_principles.md` lines 119 to 122 [checked at `HEAD`]: a measurement tool is trusted only after being
*"positively established (oracle cross-check, derivation of what the measurement unit actually measures,
reproduce-check)"*.

**What holds.** The check compares two implementations of S-35's rule. A disagreement shows that one of them misreads
the meter and does not show which; an agreement can hide a misreading both share. So the comparison cannot establish
the tool under #19 (it would make L1's output the oracle, which convention 1 (iii) bars), and it cannot by itself show
an error in L1's reading. The premise's *"shows in the direct check of (e)"* has the same defect. The defect came from
the answer to the second reader's finding 12.

**Correction** [reading]. In M-S52 (e): the direct check is kept as a comparison of the two implementations at the
analysis's boundary positions; a disagreement found there is settled at the score's notated time signature and bar
lines, which says which side misreads; the tool is established by one of #19's methods that does not use L1's output.
The sentence *"this establishes the tool (#19) and shows an error in L1's reading of the meter apart from placement"*
becomes: *"a disagreement shows that one of the two implementations misreads the meter, apart from differences of
placement, and which one is read at the score; the tool itself is established before it carries load (#19) without
L1's output"*. In the premise: *"an error in L1's reading of the meter, or in the tool's, shows in the direct check of
(e) as a disagreement, read at the score; in M-S53 (d) it shows only mixed with placement"*.

## Finding 2. M-S52 (e) and #6

**Verdict: upheld.**

**Checked at:** M-S52 (e), lines 4159 to 4160, and its defense, line 4184 [checked]. #6, `guiding_principles.md` line
23 [checked at `HEAD`]: *"Total unification — no duplication of any code. One path per concern."* M-S20's defense,
lines 966 to 967 [checked]: *"One implementation for both the fit and the grading is #6"*. The conventions, lines 201
to 202 [checked]: *"implemented in ONE shared reduction … (#6)"*.

**What holds.** In this file #6 means one implementation, as M-S20 applies it. The way M-S52 (e) derives has two
implementations of S-35's rule, which is what #6 speaks against, and the text does not name it. The defense's *"one
definition serves both sides (#6)"* is about reading the ground truth by the analysis's definitions and is not wrong,
but it reads as if #6 were met in (e). `guiding_principles.md` line 24 points to `FRAMEWORK.md` §8.7 for how #6 reads
beside parallel methods; this sitting did not read §8.7.

**Correction.** M-S52 (e) names the departure: the way derived here has two implementations of S-35's rule, which #6
speaks against; the reason is convention 1 (iii), and choice (2)'s other way (L1 publishes the class at any position
asked) is the one that keeps one implementation. The correcting sitting reads `FRAMEWORK.md` §8.7 at the range
`guiding_principles.md` line 24 points to before writing, and says whether it bears. Choice (2) on the ratification
surface gains this point. The banner and §C5.19's status line then say *"answered, and corrected where upheld"*
(finding 17).

## Finding 3. M-S59 (b): what "agreement value" means

**Verdict: upheld.**

**Checked at:** M-S59 (b), lines 4632 to 4645 [checked]. The banner, lines 2263 to 2266 [checked]: *"every agreement
value the chapter defines, each of which carries an uncertainty range"*. M-S51 (b), lines 3841 to 3845 [checked], its
label: *"the widening names every agreement value of the chapter"*, applied to every value of M-S47 to M-S50 with a
range. M-S11, lines 655 to 657 [checked]: agreement is duration agreed over the graded duration.

**What holds.** M-S51 (b)'s label counts the second portion's precision and recall of positions among the chapter's
agreement values, so it reads *agreement value* wider than M-S11's unit. M-S59 (b) grounds its two stop values on
*"an agreement share in M-S11's unit"* and excludes rival recall as *"not an agreement value in M-S11's sense"*. The two
readings of the banner's word differ, and the new sentence that the two tests *"picked the same values"* holds only
under M-S51 (b)'s wider reading.

**Correction** [reading]. M-S59 (b) states the banner's test as M-S51 (b) read it: a value that grades whether the
analysis's published value agrees with the annotation's, at a place or over a duration. The bar-count share and the
agreement at each declared coverage meet it; rival recall does not, for the reason the second half of line 4640 gives
(it grades whether some published rival gives the annotation's value a mass, not whether the published value agrees);
*"in M-S11's unit"* stays as a description of the two values and stops being the ground. The sentence on the second
portion is kept with that reading named. The correcting sitting checks value by value that the set of stop values in
this portion is unchanged by the new wording, and says so.

## Finding 4. M-S52 (d), way (A): the edges of a no-harmony stretch

**Verdict: upheld.**

**Checked at:** M-S52 (a), lines 4117 to 4124, and (d) (A), lines 4145 to 4147 [checked]. M-S16 (a), lines 793 to 798
[checked]: the duration of such spans *"and the agreement over them, are published as a class of their own"*.

**What holds.** (a)'s edge rule names *"a stretch left out under (d)"*; under (A) the stretch is not left out, so its
edges fall under no rule. (a) compares five values, and a no-harmony label has no root, quality or inversion, so
whether its start or end is a boundary is not stated, nor which classes it carries, nor what the first label after it
is compared with, nor whether the analysis's boundaries at its edges are counted. (A) publishes the stretch's duration
only, where M-S16 (a) also publishes the agreement over it.

**Correction** [reading]. Under (A): a label start where a no-harmony label begins or ends is a boundary of the ground
truth carrying a class of its own, *no harmony*; the label after the stretch is compared with the no-harmony label,
and the label after that with the label before it as usual. On the analysis's side, its boundaries at the edges and
inside are counted by their own classes, as everywhere. Over the stretch are published its duration and the analysis's
boundaries inside it, per bar and in all, as the class of its own M-S16 (a) asks for. Way (B) is unchanged. Choice (4)
on the ratification surface carries (A) with this edge rule.

## Finding 5. M-S58 (h): domains and edges

**Verdict: upheld.**

**Checked at:** M-S58 (h), lines 4567 to 4573; M-S52 (a), lines 4121 to 4123; M-S52 (d), lines 4141 to 4142; M-S53
(a), lines 4217 to 4222 [checked]. L3-S31, L3 file lines 1335 to 1342 [checked]: the expected count in a bar is
*"the sum, over the change points in it, of the mass of L2 readings that place a boundary there"*.

**What holds.** M-S53 (a)'s boundary ratio is counted over the duration the annotation covers; (h) is now formed over
the counted bars only, so the two values set beside each other still stand on different durations. A counted bar can
begin at an edge of the counted duration (after a passage left out under M-S16 (c), or, under way (B), after a
no-harmony stretch that ends at a bar line, and at a piece's start), where (a) counts no ground-truth boundary while
L3-S31's count includes whatever boundary mass L2 places there; (h) names only M-S52 (b)'s and (c)'s exclusions. (h)
does not say which of the two published ground-truth counts the ratio and the mean difference are formed with. The
analysis's boundaries with no class (M-S52 (c)) enter L3-S31's count of all boundaries and no per-class count, so
*"included in it"* holds for (c)'s boundaries in the all-boundaries count only.

**Correction** [reading]. In (h): M-S53 (a)'s boundary ratio is published again over the same counted bars beside the
expected-count ratio; the edges of the counted duration that begin a counted bar join (b)'s and (c)'s exclusions as
present on the analysis's side only, with their number published; the ratio and the mean difference are formed with
the ground truth's count as M-S52 counts it, and the second count is published beside them; *"included in it"* is
narrowed to the all-boundaries count for M-S52 (c)'s boundaries.

## Finding 6. M-S54 (a): what L2-S36 says

**Verdict: upheld.** Documentation only.

**Checked at:** L2-S36's defense, L2 file line 1613 [checked]: *"The charter forbids discarding a rival before the
whole sequence of spans has been scored"*. The entry beside L2-S35, lines 1599 to 1601 [checked]: *"every whole
reading of the working span"*. The tie order beside L2-S43, line 2003 [checked]: *"fewer spans first"*.

**Correction.** M-S54 (a)'s label reads: L2-S36's defense speaks of *"the whole sequence of spans"* being scored before
a rival is discarded; the tie order beside L2-S43 counts a reading's spans (*"fewer spans first"*); the entry beside
L2-S35 normalises over every whole reading of the working span; that a whole reading's spans cover the music once is
not stated in those words, and is the statement's premise.

## Finding 7. M-S58 (a): "L3 states no remainder"

**Verdict: upheld.**

**Checked at:** L3-S35, L3 file lines 1458 to 1461, and the record beside it, line 1483 [checked]: *"its mass given L2's
principal reading (the conditional) and its marginal mass over L2's published readings (the overall), with the
unaccounted remainder published"*. L3-S34, lines 1426 to 1428 and its falsifier, lines 1446 to 1447 [checked].

**What holds.** L3-S35's bold text attaches the remainder to the marginal; the record's last clause and L3-S34's
*"L3-S35's unaccounted remainder"* can be read as covering both masses, and L3-S34's falsifier asks that a view's
published masses and its unaccounted mass sum to one. So *"L3 states no remainder [checked]"* is wider than what was read.

**Correction.** M-S58 (a): *"L3-S35's statement attaches the remainder to the marginal; the record beside it and L3-S34
can be read as covering both masses"*, labelled [checked] at those places, and *"which holds is OQ-M26 (1)"*. OQ-M26
(1) is reworded to ask which reading holds.

## Finding 8. Conclusions wider than their bounded ground

**Verdict: upheld.** Documentation only.

**Checked at:** M-S56 (d), lines 4434 to 4438 [checked]; M-S59 (d), as the diff gives it [checked: the diff, the hunk
at new line 4663].

**Correction.** M-S59 (d): *"so no ceiling for the calibration values is formed from the DCML annotations, nor from the
other held formats until they are searched"*. M-S56 (d): *"A value that compares the analysis's masses with a
distribution of annotators' readings is not formed"* stated as this statement's rule, with the bounded premise as its
present reason, not as its consequence (*therefore* goes).

## Finding 9. M-S56's premise and its (c)

**Verdict: upheld.**

**Checked at:** M-S56 (c), lines 4429 to 4431 [checked]: contested on an axis *"only where the recorded readings give
more than one value on that axis"*, labelled as M-S15 (a) read per axis. M-S15 (a), lines 756 to 758 [checked]. The
premise, as the diff gives it [checked].

**Correction.** The premise reads: *"An uncontested moment on an axis is one where the readings the annotation records
give one value on that axis and every other held annotation of the piece that meets M-S9 gives that value (M-S15 (a),
read per axis as in (c))"*.

## Finding 10. M-S58 has no uncertainty range

**Verdict: upheld.**

**Checked at:** M-S58 (a) to (h) as read for findings 5 and 7 and in the diff [checked: no item on uncertainty];
M-S55 (f), lines 4381 to 4383 [checked]; M-S59 (b), line 4645 [checked]: *"A fit after which a calibration gap rises
beyond its uncertainty range is reported as a finding"*. M-S56 (c)'s mean: no range clause in (c) [checked, lines
4429 to 4433]; whether M-S56 has one elsewhere [relayed: the reader says none].

**Correction** [reading]. M-S58 gains *"(i) Uncertainty"*: each value of (b), (c) and (h) carries an uncertainty range
from resampling as M-S18 (a) sets the unit, as M-S55 (f) gives it. OQ-M23's added sentence then goes, and M-S58's
calibration gap and expected-count ratio join its list of values with a range that stop nothing. The correcting sitting
reads M-S56 whole and either gives M-S56 (c)'s mean a range in the same way, naming it in OQ-M23, or says why it has
none.

## Finding 11. M-S59 (c): the zero ratio and unreadable labels

**Verdict: upheld.**

**Checked at:** M-S53 (a), lines 4219 to 4220 [checked]: such a piece *"is counted, and it still enters the corpus's
summed ratio"*. M-S52 (a) to (g), lines 4117 to 4173 [checked]: no rule on a label the measurement cannot read. M-S59
(c) and M-S33 (c) as the diff quotes them [checked].

**What holds.** M-S53 (a) does not publish such a piece apart, so *"as M-S53 (a) treats"* is inexact; a piece where
neither side has a boundary is not covered; M-S52 has no rule for an unreadable label, which M-S59 (c)'s orientation
sentence assumes.

**Correction** [reading]. M-S59 (c): a piece where one side has no boundary and the other has some forms no logarithm;
its number is published apart, and it enters the corpus's summed ratio as M-S53 (a) has it; a piece where neither side
has one forms no ratio and agrees on the count, and its number is published. Whether either kind enters M-S38 (a)'s
paired per-piece differences: neither forms a per-piece logarithm, so neither does, and their numbers stand beside
them (this sitting did not read M-S38 (a); the correcting sitting checks this there before writing it). M-S52 gains in (a): a label the measurement cannot read (M-S16 (d)) is treated on the side where it stands as a
passage left out: its edges are counted as a boundary on neither side, and nothing inside it is counted.

## Finding 12. M-S53 (c) and passages left out

**Verdict: upheld.**

**Checked at:** M-S53 (c), lines 4235 to 4236 [checked]: *"cut by a left-out stretch (M-S52 (d))"*.

**Correction.** *"and so is one that is cut by an edge of the counted duration (M-S52 (a)) other than a piece's start or
end"*. Under way (A) with finding 4's rule, a no-harmony stretch is not such an edge.

## Finding 13. M-S54 (d): the elaborations' table, what it runs over

**Verdict: upheld.**

**Checked at:** M-S54 (d), as the diff gives it [checked]; §0, line 184 [checked]: precision's denominator is *"the
duration of the analysis's marked tones"*; M-S55 (b), lines 4370 to 4371 [checked]: the table is over moments of the
graded duration.

**Correction** [reading]. M-S54 (d), the elaborations: the table is formed over the duration of the analysis's marked
tones, each marked spelled pitch apart, sorted by that pitch's value mass; the outcome is M-S45's (or M-S46's) match.

## Finding 14. M-S54 (d): how L3's masses are formed

**Verdict: upheld.** Documentation only.

**Checked at:** L3-S32's defense, L3 file lines 1379 to 1380 [checked]: *"L3's masses are sums of L2's masses (L3-S34),
and products of them with L3's own normalised model (L3-S35)"*. L3-S28, lines 1237 to 1240 [checked].

**Correction.** *"neither states it for the continuo-grain figure; L3-S32's defense forms L3's masses from L2's (L3-S34)
or with L3's model (L3-S35), and the figure, read off L1's publication at every slice, rests on neither"* [checked:
L3-S28 and L3-S32].

## Finding 15. §C5.19's census sentence

**Verdict: upheld.** Documentation only.

**Checked at:** §C5.19, lines 4073 to 4077, as the diff gives it [checked]; the tutorial page, line 228 [checked]:
*"please create an alternative set of annotations in a separate file"*.

**Correction.** *"no alternative is written in them in either of the two other ways checked: none of the 1,308 files
has a column whose name contains alt other than alt_label, and in the 674 no label holds a dash outside parentheses"*;
and a sentence that alternatives in a comment column or in a separate file, which the tutorial asks for in one case,
were not searched for.

## Finding 16. §C5.24's count of the second reader's findings at derived rules

**Verdict: upheld.**

**Checked at:** §C5.24, lines 4795 to 4797 and 4877 to 4883 [checked]: the first answers' [reading] sites include 9
and 10, 10 being *"the share of the duration where the highest value mass exceeds the principal value mass, now M-S55
(d)"*; the answers to the second reader, finding 18 [checked]: the share now in M-S55 (d). Second finding 11's site
(M-S58 (a)) as the rule first answer 9 derived [relayed: the second reader's §2, as the third reader quotes it]; second
findings 6 and 7 at rules of first answers 8 and 6 [relayed, and arguable].

**What holds.** At least six of the 19 stand at rules the first answers derived (the five named, and 18); with 11, which
this sitting did not check at the first answers file, seven; with 6 and 7, nine. *"five of them"* is understated, and
the list of the second correction's derived rules leaves out M-S54 (a)'s new [reading].

**Correction.** The correcting sitting reads the first answers file at findings 6, 8 and 9 and writes the count it
derives, naming the findings; the list of rules gains M-S54 (a)'s premise as the eighth.

## Finding 17. Smaller points

- **§C5.19's list of places changed.** Upheld. Lines 4059 to 4066 as the diff gives them [checked]. The list gains
  M-S52's premise, M-S55's defense, M-S56's defense, M-S58's alternatives not taken, the banner and §C5.24, as the diff
  shows each changed.
- **"every finding … answered and corrected".** Upheld. The banner, lines 2236 to 2238, and §C5.19's status, lines
  3974 to 3975, as the diff gives them [checked]. Both become *"every finding answered, and corrected where upheld"*,
  with the third reader added once its corrections are written.
- **M-S59 (b)'s label narrower than OQ-M23.** Upheld. Lines 4643 to 4644 [checked]. The label reads *"whether a value
  of this portion that is not an agreement value should stop a fit is OQ-M23"*.
- **Bare "withheld mass".** Upheld. The diff's M-S54 (c), *"The withheld mass is published beside every value of M-S55
  to M-S57"* [checked]; the other three places [relayed]. Each bare use names which of the two it means.
- **M-S54's premise, first sentence.** Upheld as documentation. §C5.24's entry for finding 6 names it.

## Judgement after the answers

Every finding is upheld; none changes an algorithm of the analysis. Seven corrections derive rules ([reading] at
findings 1, 3, 4, 5, 10, 11 and 13); findings 2 and 4 bear on choices (2) and (4) of the ratification surface. By the reasoning §C5.24 gives for a third reader, rules derived in a correction are where the
readers' findings have stood; whether a fourth reader is given only the passages the third correction changes is for
the correcting sitting to judge once they are written, before the portion goes to the surface.
