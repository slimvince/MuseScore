# The third fresh reader's findings on chapter 5's third portion (the second correction), 2026-12-13

> Recorded word for word by the Cowork session started 07:05 on 2026-12-13 (`claude-opus-5-5`). The reader was a fresh
> subagent (`claude-opus-5-5`, Read tool only), given: the diff of the second correction
> (`portion3_second_correction_diff_2026_12_13.diff` beside this file, blob `8dd834b4f4…`, against the specification's
> blob `cdb5c65579…`); the specification at blob `a8884ddbad…` at §C5.19 to §C5.21 and §C5.24 in full, the chapter's
> banner and the ratified statements cited; the second reader's findings and answers files; the L2 specification (blob
> `508b4e0d5d…`) at L2-S35 to L2-S43; the L3 specification (blob `6b1d31e333…`) at L3-S4 and L3-S28 to L3-S35; the ten
> conventions (`docs/rules/gate_and_preset_policy.md`, blob `7442723431…`, lines 175 to 313); Academia's question-5
> claims file and its saved DCML tutorial page; `census_alternatives_checks.py` and its output. Every staged copy was
> checked equal to its blob (the files outside git by size). Its line numbers refer to the specification at blob
> `a8884ddbad…`. The report follows, unedited.

Third fresh reader's report on the second correction to chapter 5's third portion

Line numbers below are in the CORRECTED specification (`cowork_derived_specification_measurement_design_2026_12_09.md`) unless another file is named. Anything marked "(my inference)" is my own reasoning, not something a source states.

## Findings, most serious first

**1. M-S52 (e): the new "direct check" checks the measurement tool against L1's output, which the same paragraph says may not serve as a standard.**
- Where: M-S52 (e), lines 4161–4164; the premise, lines 4202–4205.
- What is wrong:
  - The text says the comparison of the tool's class with L1's class "establishes the tool (#19) and shows an error in L1's reading of the meter apart from placement".
  - Two lines earlier, line 4160–4161 says the ground truth's class is not taken from L1 "because the analysis's own output is no standard of correctness for the ground truth (convention 1 (iii))". Convention 1 (iii) reads: "no self-annotation ever enters a measurement — our own outputs … never a standard of correctness" (`gate_and_preset_policy.md` lines 187–189).
  - The check makes L1 the reference that the tool is established against. When the two agree, both could share one misreading of the notation. When they disagree, the check cannot say which one is wrong. So it can neither establish the tool positively (#19), nor attribute a difference to L1.
  - The premise repeats the attribution: an L1 error "shows in the direct check of (e)". A tool error would show there in the same way.
- Proposed correction:
  - Keep the check as a comparison of the two implementations. A disagreement found there is examined at the score's notated time signature and bar lines.
  - Establish the tool against the notation, by a check that does not use L1's output.
  - Reword it to: "a disagreement shows that one of the two implementations misreads the meter; which one is read at the score".
  - Either name the tension with convention 1 (iii) or remove it.
- Note: this follows answer 12 word for word, so the defect is in the answer.

**2. M-S52 (e): the second reader's point about #6 is still not answered, and the new wording admits what #6 means in this file.**
- Where: M-S52 (e), lines 4159–4160; the defense, line 4184.
- What is wrong:
  - Finding 12 asked the text to "State why #6 does not bar a measurement-side reading of the notation, or name the departure."
  - The answer (answers file, lines 210–219) and the text now say "The definition stays one, S-35's rule; the implementations are two". Neither names #6.
  - In this file #6 is about having one implementation. M-S20's defense, line 967: "One implementation for both the fit and the grading is #6". The conventions, line 202: "implemented in ONE shared reduction … (#6)". The defense at line 184 still invokes #6 as "one definition serves both sides".
  - "Two implementations" is therefore what #6 speaks against, and the text does not say so.
  - The banner (line 2238) and §C5.24 say every finding was "answered and corrected"; this part of finding 12 was not.
- Proposed correction: in M-S52 (e), name the departure from #6 (two implementations of S-35's rule) with its reason, convention 1 (iii). Put it on the ratification surface with choice (2).

**3. M-S59 (b): the new sentence says the banner's test and M-S51 (b)'s wording "picked the same values" in the second portion, but M-S59 (b)'s own test does not reach that portion's values.**
- Where: M-S59 (b), lines 4636–4641.
- What is wrong:
  - The values M-S59 (b) admits as stop values are each "an agreement share in M-S11's unit". It excludes rival recall as "not an agreement value in M-S11's sense".
  - M-S11 (lines 655–657) defines agreement as duration agreed divided by the graded duration.
  - The second portion's values are not of that kind. They are precision and recall over matched positions (M-S47 (c), lines 3533–3534: "the matched positions of the analysis over all its positions") and the type share over matched pairs (§0, line 191). These are counts.
  - So if "agreement value" means "in M-S11's sense", the banner's test would not have picked M-S51 (b)'s values, and "the two picked the same values" is false.
  - If "agreement value" is wider, then "in M-S11's sense" is not the reason rival recall is excluded.
- Proposed correction: state the banner's test without tying it to M-S11's unit. For example: "a value that grades whether the analysis's published value agrees with the annotation". Keep the rival-recall reason, which is the second half of line 4640. Or else drop the claim about the second portion.

**4. M-S52 (d), way (A) leaves undefined the edges of a no-harmony stretch and the label after it. That brings back finding 2's one-sided surplus.**
- Where: M-S52 (a), lines 4121–4123; (d) (A), lines 4145–4147.
- What is wrong:
  - Under (A) the stretch is not "left out under (d)". So the new edge rule in (a) does not apply to it, and neither does "compared with no label before it".
  - Nothing says whether a label start at which a no-harmony label begins or ends is a boundary of the ground truth. One side then has no root, quality or inversion, and (a) does not say whether a missing value "differs".
  - Nothing says which classes such a start carries, or what the first chord label after the stretch is compared with.
  - Nothing says whether the analysis's boundaries at the edges are counted. (A) only says "the analysis's boundaries inside it are counted".
  - If the edges are not ground-truth boundaries while the analysis changes chord there, the one-sided surplus of finding 2 returns under (A).
  - Also, M-S16 (a) publishes "the duration of such spans, and the agreement over them" as a class (line 796). (A) publishes only "Its duration".
- Proposed correction: give (A) its edge rule. For example: a label start where a no-harmony label begins or ends is a boundary carrying a class of its own (or every chord class), on both sides, and the label after it is compared with the no-harmony label. Say what is published over the stretch besides its duration.

**5. M-S58 (h): the new rules on counted bars and on edges do not line up with M-S53 (a)'s boundary ratio or with the per-bar expected count (my inference).**
- Where: M-S58 (h), lines 4567–4573; M-S52 (a), lines 4121–4123; M-S52 (d), lines 4141–4142.
- What is wrong:
  - (a) Different domains. M-S53 (a)'s boundary ratio is counted "over the duration the annotation covers with labels". Only the per-bar values are limited to "bars that lie wholly inside it" (M-S52 (d)). (h) is now formed over the counted bars only. So the two values set "beside" each other are still counted over different durations, which is a remaining form of finding 10's complaint.
  - (b) Edges inside a counted bar. A counted bar can begin at an edge of the counted duration: after a passage left out under M-S16 (c), or, under way (B), after a no-harmony stretch that ends at a bar line. The new rule in (a) counts no ground-truth boundary at that edge. L3-S31's per-bar expected count includes the analysis's boundary mass at that change point, and it cannot be taken out (L3-S31, L3 file lines 1335–1342).
  - (h) names only M-S52 (b)'s and (c)'s exclusions as present on one side only, not this one. If an L2 boundary stands at a piece's start, the first bar is affected too.
  - Smaller points: (h) does not say which of the two published ground-truth counts the ratio and the mean difference are formed with. And "included in it" holds only for the all-boundaries count when the boundaries carry no class (M-S52 (c)), since such boundaries enter no per-class count.
- Proposed correction: publish the boundary ratio over the same counted bars beside (h). Add the edge exclusion to (h)'s list of exclusions present on one side only. Say which ground-truth count forms the ratio.

**6. M-S54 (a): the label attributes to L2-S36 a definition that L2-S36 does not give.**
- Where: M-S54 (a), lines 4283–4286.
- What is wrong: the label says "L2-S36's defense calls a whole reading *"the whole sequence of spans"*". L2-S36's defense (L2 file, line 1613) says "The charter forbids discarding a rival before the whole sequence of spans has been scored". That says when discarding is barred. It does not say what a whole reading is. The rest of the label is fair: the entry beside L2-S35 (lines 1599–1601) normalises over "every whole reading of the working span".
- Proposed correction: "L2-S36's defense speaks of 'the whole sequence of spans' being scored before a rival is discarded; L2-S43's tie order counts a reading's spans ('fewer spans first', L2 line 2003)", and keep "not stated in those words".

**7. M-S58 (a): "[checked]" that L3 states no remainder for the mass given L2's principal reading reaches further than the record allows (my inference).**
- Where: M-S58 (a), lines 4545–4547; OQ-M26 (1), lines 4728–4730.
- What is wrong:
  - L3-S35's statement attaches the remainder to the marginal (L3 file, line 1459).
  - The record beside it, line 1483, reads: "its mass given L2's principal reading (the conditional) and its marginal mass … (the overall), with the unaccounted remainder published". The closing clause can be read as covering both masses.
  - L3-S34 (lines 1426–1428) also publishes "L3-S35's unaccounted remainder" for such views without restricting it to one mass. Its falsifier requires "a view's published masses and its unaccounted mass" to "sum to one" (lines 1447).
- Proposed correction: "L3-S35's statement attaches the remainder to the marginal; the record beside it and L3-S34 can be read as covering both masses; which holds is OQ-M26 (1)." Drop the [checked] on "states no remainder".

**8. Conclusions still wider than their now-bounded ground.**
- Where: M-S59 (d), lines 4666–4668; M-S56 (d), lines 4434–4438.
- What is wrong:
  - M-S59 (d) now bounds its premise to "the DCML standard" with the other formats "not searched". It then concludes "so two held annotations cannot be compared on one", which is a claim about every held annotation.
  - M-S56 (d) likewise bounds the premise, then says the value "is therefore not formed".
- Proposed correction: M-S59 (d): "so no ceiling for the calibration values is formed from DCML annotations, nor from the other formats until they are searched". M-S56 (d): state "not formed" as a rule of this statement, not as a consequence of the bounded premise.

**9. M-S56: the new premise conflicts with the statement's own (c).**
- Where: premise, lines 4482–4483; (c), lines 4430–4431.
- What is wrong:
  - The premise says an uncontested moment is one "where the annotation records no alternative and every other held annotation … gives the same value".
  - (c) reads M-S15 (a) per axis: contested "only where the recorded readings give more than one value on that axis".
  - Take a moment whose recorded alternative gives the same value on this axis. Under (c) it is uncontested on this axis. Under the premise it is not.
- Proposed correction: "where the readings the annotation records give one value on that axis and every other held annotation … gives that value (M-S15 (a), read per axis as in (c))".

**10. The addition in OQ-M23 (that M-S58's values have no uncertainty range) is correct but leaves a gap.**
- Where: OQ-M23, lines 4717–4718; M-S59 (b), line 4645; M-S58 (a) to (h).
- What is wrong:
  - I confirmed that M-S58 gives no uncertainty item.
  - M-S59 (b) says "A fit after which a calibration gap rises beyond its uncertainty range is reported as a finding". That cannot apply to M-S58's calibration gap.
  - The text records the missing range but neither gives one nor says why there is none.
  - OQ-M23 is also silent on M-S56 (c)'s mean mass on the recorded set, which has no range clause either.
- Proposed correction: give M-S58 an item "(i) Uncertainty", as M-S53 (f) and M-S55 (f) do, or state why it has none. Classify M-S56 (c)'s mean.

**11. M-S59 (c): the zero-ratio rule and the orientation sentence rest on things M-S53 and M-S52 do not say.**
- Where: M-S59 (c), lines 4652–4658.
- What is wrong:
  - "as M-S53 (a) treats a piece where the ground truth has none" is inexact. M-S53 (a) (lines 4219–4220) says such a piece "is counted, and it still enters the corpus's summed ratio". It does not say "published apart".
  - A piece where neither side has a boundary is not covered.
  - The new sentence says "a label the measurement cannot read is left out on the reference side only (M-S33 (c))". M-S33 (c) (lines 1804–1805) does say this for shares on one axis, under M-S16 (d). But M-S52 nowhere says how an unreadable label enters the counts of boundaries, which use five values together. M-S52 (a)'s list of edges does not include such a label, and the compared side's "counted as disagreement" has no meaning for a count.
- Proposed correction: state the both-zero case. Say whether such pieces enter the corpus's summed ratio and M-S38 (a)'s paired differences. Add to M-S52 how an unreadable label is treated (left out, with its edges counted on neither side, on the reference side).

**12. M-S53 (c) no longer reaches gaps the annotation leaves out (a consequence of the new wording).**
- Where: M-S53 (c), lines 4235–4236; M-S52 (a), lines 4121–4123.
- What is wrong:
  - The new (a) separates "a stretch left out under (d)" from "a passage the annotation leaves out (M-S16 (c))".
  - M-S53 (c) counts apart only a stretch "cut by a left-out stretch (M-S52 (d))". So a stretch cut by an uncovered passage in mid-piece is not counted apart.
  - Under way (A) the clause refers to nothing at all.
- Proposed correction: "cut by a stretch or passage left out under M-S52 (a)".

**13. M-S54 (d): the elaborations rule does not say what population or unit its table runs over (my inference).**
- Where: lines 4314–4318.
- What is wrong:
  - The value is per spelled pitch ("whether the analysis marks a spelled pitch at the moment"). Several pitches can be marked at one moment.
  - The table is formed "only where precision is graded". Precision's denominator is the duration of the analysis's marked tones (§0, line 184).
  - M-S55 (b)'s table runs over "the moments" of the graded duration. Which duration and which unit the elaboration table uses (the analysis's marked tones, each with its spelled pitch) is not stated.
- Proposed correction: add "formed over the duration of the analysis's marked tones, per spelled pitch, sorted by that tone's value mass".

**14. M-S54 (d): "neither statement says which mass it carries or how that mass is formed [checked: L3-S28 and L3-S32]" is slightly too wide.**
- Where: lines 4312–4313.
- What is wrong: L3-S32's defense (L3 file, lines 1379–1380) says how L3's masses are formed in general: "L3's masses are sums of L2's masses (L3-S34), and products of them with L3's own normalised model (L3-S35)". It is true that neither statement gives the continuo-grain figure's mass. But neither form fits a figure read off L1 alone, which is the point that matters.
- Proposed correction: "neither states it for the continuo-grain figure; L3-S32's defense forms L3's masses from L2's (L3-S34) or with L3's model (L3-S35), and the figure depends on neither".

**15. §C5.19: the census sentence is wider than the newly cited script items.**
- Where: lines 4073–4077.
- What is wrong:
  - "no alternative is written in them in another way" is tagged [checked] by items A and B only. A covers column names containing "alt"; B covers a dash outside parentheses in the label.
  - An alternative in a comment column, or in a separate file, is not checked. The saved tutorial itself asks for "an alternative set of annotations in a separate file" (tutorial HTML, line 228).
  - The figures themselves match the output exactly: 40; 1,308; A 0; B 674 files, 0 rows; C 4,353 / 299 / 278 / 21 / 0 / opposite 2.
- Proposed correction: "no alternative is written in them in either of two other ways checked: …".

**16. §C5.24, "Whether a third reader is needed": the count "five of them" is understated, and it is the ground for this reader's narrowed scope.**
- Where: lines 4877–4883.
- What is wrong:
  - Second finding 11 (M-S58 (a)) is at the rule the first answers derived at finding 9.
  - Second finding 18 (the share now in M-S55 (d)) is at the rule derived at finding 10.
  - Arguably second finding 7 (the map's order, first finding 6) and second finding 6 (M-S54 (a), first finding 8) are too.
  - Evidence: the second reader's §2 maps "8: M-S54 (a) and premise; 9: M-S58 (a), (c); 10: M-S55 defense, M-S57 (d); 6: M-S59 (a), OQ-M21". All four are in the [reading] list at line 4795–4797.
  - The list of "seven rules" also leaves out the new [reading] behind M-S54 (a) and its premise ("A whole reading's spans cover the music … once").
- Proposed correction: give the count derived from the two lists, and add the M-S54 (a) reading to the rules.

**17. Smaller points.**
- §C5.19, lines 4035–4040: the list of places the second correction changed leaves out M-S52's premise, M-S55's defense, M-S56's defense, M-S58's "alternatives not taken" paragraph, the banner and §C5.24.
- Banner (line 2238) and §C5.19 status (lines 3974–3975): "every finding of each answered and corrected". Second finding 6 was partly not upheld, so that part was answered, not corrected. Add finding 2 of this report too. Suggest "answered, and corrected where upheld".
- M-S59 (b), lines 4643–4644: the label "whether a calibration value or rival recall should stop a fit is OQ-M23" is now narrower than OQ-M23, which lists the overlaps, the boundary ratio and M-S57 (c) as well.
- Terms (lines 4108–4111): with *withheld mass at a moment* and *withheld total mass per span* now listed apart, bare "withheld mass" (M-S54 (c) line 4305, M-S54 falsifier line 4357, M-S57 (d) line 4514, M-S57 falsifier) matches neither term exactly.
- Finding 6: the premise's new first sentence (lines 4345–4346) goes slightly beyond answer 6. It follows the reader's own fix and is consistent, but §C5.24's entry for finding 6 does not mention it.

## The five checks, in short

- **Check (1), each correction against its answer.** Answers 1 to 11 and 13 to 19 and the staleness fix are carried out as written. I checked each at its place. The one exception is answer 12, whose correction is carried out but leaves open the reader's point about #6 (finding 2 of this report). One correction departs from its answer and says so: OQ-M23 does not count the expected-count ratio among the values with a range, as answer 5 had (named at lines 4842–4844, and correct).
- **Check (2), the seven derived rules.**
  - The edges rule: consistent with M-S16 (c) and with M-S47 (a)'s analogue, but see findings 4 and 5.
  - The declared publication: consistent with L2-S40's "within one working span's publication" (L2 lines 1831–1832) and with L2-S43 and L2-S36 Ruling (ii).
  - The elaborations: consistent with §0 lines 182–187 and M-S45 (b). See finding 13.
  - The continuo-grain figure: correct at L3-S28. See finding 14.
  - The counted bars: see finding 5.
  - The direct check: see finding 1.
  - The zero ratio: see finding 11.
  - Ways (A) and (B): (B) is correctly named as departing from M-S16 (a), whose falsifier is quoted correctly from line 824. (A) is incomplete (finding 4).
- **Check (3), additions beyond the answers.** "within one working span's publication" is justified by L2-S40. OQ-M26 (2) is justified. The OQ-M23 note on M-S58 is correct but leaves a gap (finding 10). The line on what is in git agrees with the findings file's blob and commit. The paragraph listing changes is incomplete (finding 17).
- **Check (4), overstatement.** See findings 1, 6, 7, 8, 14, 15 and 16. The figures match the script output. The quotations from L3-S4, the entries beside L2-S35, MD5-Q5-C54 ("for cadences and phrase ends"), the tutorial's *Solution 1* and *Solution 2*, and M-S33 (c) (lines 1802–1806) are verbatim.

(a) **Check (5), change of algorithm:** No correction changes an algorithm of the analysis or the content of a ratified statement without saying so. Way (B)'s departure from M-S16 (a) is named. But the direct check of M-S52 (e) stands in unnamed tension with ratified convention 1 (iii) and with #6 (findings 1 and 2), and M-S59 (b)'s new sentence reads ratified M-S51 (b) in a way that is not shown (finding 3).

(b) **What I read:**
- The diff: whole file, lines 1–679.
- The specification:
  - §0, lines 115–197
  - M-S11, lines 655–684
  - M-S15 (a) to (c), lines 754–765
  - M-S16 and M-S17, lines 792–861
  - M-S20, lines 943–1004
  - M-S33, lines 1789–1818
  - the banner, lines 2228–2290
  - the head of M-S45, lines 2946–2995
  - the head of M-S47, lines 3502–3541
  - M-S51, lines 3833–3871
  - lines 3972–4738 in full
  - §C5.24, lines 4782–4883
- The second reader's findings: whole file.
- The answers to those findings: whole file.
- The L2 specification: lines 1567–2021 (L2-S35 to L2-S43 with their entries).
- The L3 specification: L3-S4, lines 243–270; L3-S28 to L3-S35, lines 1237–1486.
- The conventions: lines 175–313.
- The claims file: whole file.
- The tutorial HTML: lines 180–309 (*Level of detail*, *Solution 1*, *Solution 2*).
- The census script and its output: both whole.
- Asked but not read: the specification lines 4739–4781 (§C5.22 and §C5.23), which the diff shows unchanged apart from context, and M-S47 beyond line 3541. For M-S47 (c) I relied on lines 3532–3541 and §0. Nothing else that I was asked to read was left unread.

The memory snapshot played no part in this check.
