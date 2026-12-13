# The second fresh reader's findings on the corrections to chapter 5's third portion, 2026-12-13

> Written by the Cowork session started 06:06 on 2026-12-13 (`claude-opus-5-5`). The report below the line is the
> second fresh reader's, set down as it returned it. The reader was a subagent on `claude-opus-5-5`, given only what is
> listed here, reading by the Read tool only. It is model output and untrusted until each finding is checked at its
> object. None is answered yet; where they stand: §C5.24 of `cowork_derived_specification_measurement_design_2026_12_09.md`.
> Line numbers in the report refer to the specification file at blob `cdb5c65579…`, which is the file at commit
> `248f90256b`.
>
> **What the reader was given** (container copies, each checked equal to its blob at commit `36e06ec027` where it is in
> git):
> - the measurement design: the portion as corrected, lines 3970 to 4739; §0, 115 to 197; M-S1 211–238; M-S2 239–251;
>   M-S3 252–298; M-S9 432–469; M-S10 470–500; M-S11 655–683; M-S12 684–700; M-S13 701–731; M-S15 754–791; M-S16
>   792–828; M-S17 829–857; M-S18 858–892; M-S19 893–942; M-S20 943–1005; M-S23 1181–1227; M-S24 1228–1282; M-S25
>   1283–1314; M-S26 1315–1358; M-S30 1505–1529; chapter 4's opening 1645–1696; M-S31 to M-S38 1697–1952; OQ-M7
>   2070–2074; chapter 5's banner 2228–2286; §C5.1 2287–2329; M-S40 2332–2410; M-S41 2411–2469; M-S42 2470–2541; M-S43
>   2542–2619; M-S44 2812–2945; M-S46 3132–3195; §C5.13 3339–3499; M-S47 3502–3633; M-S48 3634–3694; M-S49 3695–3777;
>   M-S50 3778–3832; M-S51 3833–3869; §C5.18 3926–3969;
> - the L3 specification (`cowork_derived_specification_l3_2026_11_08.md`, blob `6b1d31e333…`): L3-S4 243–270; L3-S14
>   590–627; L3-S30 to L3-S36 1299–1505;
> - the L2 specification (`cowork_derived_specification_l2_2026_10_10.md`, blob `508b4e0d5d…`): L2-S29 1305–1339;
>   L2-S35 with the entries beside it 1567–1608; L2-S38 with the entries beside it 1715–1781; L2-S40 to L2-S43
>   1826–2021;
> - the L0/L1 specification (`cowork_derived_specification_l0_l1_2026_09_03.md`, blob `b69421c1d6…`): S-35 1019–1059;
> - the ten conventions: `docs/rules/gate_and_preset_policy.md` (blob `7442723431…`), lines 175 to 313;
> - the first reader's two records: `portion3_reader_findings_2026_12_12.md` and
>   `portion3_reader_findings_answers_2026_12_12.md` in this folder;
> - the censuses with their scripts: `census_alternatives_2026_12_12.tsv` with `census_alternatives.py`, and
>   `census_chapter5_marks_2026_12_11.tsv` with `census_chapter5_marks.py`, in this folder;
> - Academia's answer to question 5 with its saved sources:
>   `C:\s\ms-antigravity\academia_chat_2026-12-11\ch5-q5\md-ch5-question-5-claims.md` and the 28 files of `sources\`
>   beside it.
>
> **What it was asked:** to check the portion as corrected: whether each answer was applied as the answers file gives
> it; whether the corrections introduced new errors; whether the rules the answers derived ([reading]) are sound and
> agree with the ratified statements they rest on; correctness at the sources, coherence, completeness, overstatement,
> wording and any change of algorithm; §C5.24's three choices and its paragraph *Weighed with the corrections*; and
> whether the portion's own claims about what it changes are true. It was told that `FRAMEWORK.md`, the rulings, the
> files under `reading_pass/`, the tools and documents §C5.22 quotes, `records/cowork/progress.md` and any score or
> annotation table were not among its files.

---

## Section 1. Findings (most serious first)

**1. M-S52 (d) departs from ratified M-S16 (a) for the bar-count share, and the departure is not named**
- **Where:** lines 4123–4128 (M-S52 (d)), 4194–4197 (M-S53 (b)), 4573–4576 (M-S59 (b)).
- **What is wrong:**
  - M-S52 (d) says a no-harmony stretch "is left out of the duration over which boundaries are counted, on both sides". M-S53 (b) divides by "the duration of the bars counted (M-S52 (d))".
  - M-S59 (b) calls the bar-count share "an agreement share in M-S11's unit" and makes it a value whose fall stops a fit.
  - Ratified M-S16 (a) (lines 793–798) puts a no-harmony span "in the graded duration". Over a sounding no-harmony span it says the analysis "disagrees by construction; that is reported, not removed". Its falsifier (line 824) is "A no-harmony span left out of the graded duration".
  - The text does not say whether bars that hold a no-harmony stretch are dropped from the bar-count share or kept. If they are dropped, that is M-S16 (a)'s falsifier. If they are kept, both counts are zero by rule, so those bars agree automatically. That is the opposite of M-S16 (a)'s treatment, and it raises a value that stops fits.
- **Fix:** state which of the two holds for the bar-count share. Name it as a departure from M-S16 (a) with its reason, or keep M-S16 (a)'s treatment for this value. Put the point on the ratification surface.
- **Algorithm:** measurement text only. Through M-S20 (b) it bears on which fitted weights are adopted.

**2. Edges of the counted duration are treated differently on the two sides; gaps in the middle of a piece are not covered**
- **Where:** lines 4104–4106 and 4123–4128 (M-S52 (a), (d)).
- **What is wrong:**
  - For a no-harmony stretch, the ground truth's "label starts at its edges are not boundaries", but only "the analysis's boundaries inside it are not counted".
  - If a stretch is read as half-open, an analysis boundary at its end edge is counted, while the ground truth's label start at the same instant is not. That is a systematic surplus in the analysis's counts. The same happens at the first covered label after uncovered music (M-S16 (c)).
  - A label start after an uncovered passage in mid-piece (M-S16 (c): "a passage it leaves out") is compared with the label before the gap under (a). Nothing in (d) treats such gaps.
- **Fix:** state that the analysis's boundaries at the edges of every left-out stretch are not counted either. Extend (d) to uncovered gaps inside a piece.
- **Algorithm:** measurement text only.

**3. §C5.24's "none changes an algorithm" contradicts its own choice (2)**
- **Where:** lines 4714–4717; compare §C5.19 lines 4028–4029 and M-S52 (e) lines 4137–4140.
- **What is wrong:** the paragraph opens "(short form; none changes an algorithm of the analysis)". Its choice (2) then reads "the second being an L1 change". §C5.19 also says "The choice in M-S52 (e) has an alternative that would change L1". Choice (1) also bears on which weights the decided method adopts, which the banner itself states for the widening (lines 2266–2267).
- **Fix:** say that the derived ways change no algorithm, that choice (2)'s other way would change L1's output (S-35 publishes "per change point"), and that choice (1) bears on which fitted weights are adopted.
- **Algorithm:** this is a misstatement in the text of whether an algorithm changes.

**4. The chapter banner is stale**
- **Where:** lines 2236–2238 (chapter 5 banner).
- **What is wrong:** the banner says "The third (…; §C5.19 to §C5.24) is DERIVED, not yet checked by a fresh reader, and NOT RATIFIED". §C5.19's status (line 3972) and every statement's status line say "checked by a fresh reader, its findings corrected".
- **Fix:** update the banner and keep the former wording, as the file does elsewhere.
- **Algorithm:** documentation only.

**5. M-S59 (b) and OQ-M23 read the ratified widening differently from ratified M-S51 (b), and the surface question is narrower than the real one**
- **Where:** lines 4573–4583 (M-S59 (b)), 4642–4645 (OQ-M23), 4715–4716 (choice (1)); compare M-S51 (b), lines 3839–3843.
- **What is wrong:**
  - M-S51 (b) applied the same banner words as "Each value of M-S47 to M-S50 that carries an uncertainty range". M-S59 (b) uses a different test, "agreement value in M-S11's sense".
  - Under M-S51 (b)'s test, every value that M-S53 (f), M-S55 (f) and M-S57 (e) give a range would stop a fit: the boundary ratio, both overlaps, the calibration gap, the log score, rival recall, and M-S57 (c)'s mass difference. The text does not say why the two portions apply the ratified words differently.
  - OQ-M23 names "a calibration value, rival recall … or an overlap". It leaves out the boundary ratio, M-S58 (h)'s expected-count ratio and M-S57 (c).
  - M-S59 (b) says the values stop "L2's fitted weights". The banner says "fitted values" (line 2263). The divisor's fit can reorder moments by value mass, so it can move the coverage curve. Which fit a fall stops is not stated.
  - Choice (1) does not state its cost: every declared coverage × axis × corpus, and every per-class bar-count share, becomes a separate stop value. Many stop values raise the chance that one fires by chance.
- **Fix:**
  - State the test and why it differs from M-S51 (b), or align the two.
  - Widen OQ-M23 to every value with a range.
  - Say whether the divisor's fit is covered.
  - Put the multiplicity cost on the surface with choice (1).
- **Algorithm:** bears, through M-S20 (b), on which fitted weights are adopted. No L0–L3 algorithm changes.

**6. M-S54 (a) and (c) rest on an unlabelled claim; the premise names a path the statement itself closes**
- **Where:** lines 4252–4254 and 4268–4272 (M-S54 (a), (c)); premise lines 4304–4309.
- **What is wrong:**
  - "Every whole reading has exactly one span covering the moment" carries no label and no source. The first reader said it could not establish this, and no answer addressed it.
  - (c)'s "withheld mass at a moment" and the claim that value masses sum to one at the top setting both depend on it. So does the claim that they sum to one within one working span: whether working spans overlap ("context included", L2-S43) was not read.
  - The premise now names as its false-negative path the no-value rivals, which (a)'s own *no value on this axis* rule already closes.
- **Fix:** label the claim [reading] with its ground (L2-S35's whole readings of one working span), or cite L2 for it. Make it the premise. Name overlapping working spans as its false-negative path.
- **Algorithm:** measurement text only.

**7. §C5.24 (i) is right as far as it goes but incomplete: a map fitted to value masses is not a map of what L2 publishes**
- **Where:** lines 4720–4724, M-S54 defense 4291–4295, M-S56 (f) 4398–4400, M-S59 (a) 4566–4572, OQ-M21.
- **What is wrong:**
  - (i) shows correctly that L2-S40's falsifier ("a boundary rival and a label rival over the same stretch are merged into one mass", L2 line 1857) is about what L2 publishes.
  - But M-S55's tables grade value masses, which the measurement forms by summing across span-rivals. L2-S40's map turns L2's published masses into "a calibrated probability … only through a fitted reliability map" (L2 lines 1865–1866).
  - A map fitted on M-S55's tables, which is what M-S56 (f) and M-S59 (a) speak of, would map a quantity L2 does not publish. It could not be applied to span-rival masses as they stand.
- **Fix:** state this in M-S59 (a) and OQ-M21: which quantity a map would map (span-rival mass or value mass), and that a value-mass map would need either an L2 publication or a measurement-side map.
- **Algorithm:** bears on L2's future map (L2-S40). Nothing changes now.

**8. M-S54 (d)'s placement of the elaborations and the continuo-grain figure does not fit the statements it cites**
- **Where:** lines 4274–4280.
- **What is wrong (elaborations):**
  - "(a)'s sum applies with the relation as the value". But M-S44 (c) (line 2869) and M-S45 (c) match a marked tone "by its pitch, whatever relation the analysis gives it".
  - M-S44 publishes relation durations as "never agreement values" (§0 line 187).
  - So no outcome is stated for a reliability table of elaborations, and the relation is not what agreement turns on.
  - M-S45's precision applies only "against a standard read as requiring the marks" and M-S46's only against DCML (§0 lines 184–185). M-S58 (d)'s recall-only rule ("no table") is applied to M-S50 but not to these.
- **What is wrong (continuo-grain figure):** it is placed under L3-S34 [checked]: "a view read off one span has the total mass of the L2 readings that give it". L3-S34 (L3 line 1420) names only "the chord symbol, the span figure". §C5.1 (lines 2306–2307) describes the continuo-grain figure as read off "the lowest sounding pitch that L1 publishes at every slice", which is not an L2 span. Its mass may then be one throughout (L3-S32 "Not falsified by: a mass of one"). I could not check L3-S28.
- **Fix:** give, for M-S45 and M-S46, the value (elaborated or not, per spelled pitch), the outcome, and where a table is formed. Check at L3-S28 how the continuo-grain figure is massed, and drop the [checked] there.
- **Algorithm:** measurement text only.

**9. Absolutes about annotation masses are wider than what was checked**
- **Where:** M-S56 (d) line 4386 ("No held annotation gives a share for any reading"); M-S56 defense line 4407 ("which no held annotation gives (§C5.19)"); M-S59 (d) line 4600 ("No annotation carries a mass").
- **What is wrong:** §C5.19 (lines 4083–4085) establishes this only "for the DCML standard … RomanText and the other held formats were not searched for it". BCMH's `**harm` spines and TAVERN were not searched either.
- **Fix:** bound each sentence to the DCML standard as read, or search the other formats.
- **Algorithm:** documentation only.

**10. M-S58 (h)'s expected-count ratio does not use M-S52's counting rules**
- **Where:** lines 4514–4517.
- **What is wrong:** it sums L3-S31's expected count "over the bars", per change class. It does not apply:
  - M-S52 (b): no root or figure class at augmented sixths;
  - M-S52 (c): L2 boundaries with no class are not counted;
  - M-S52 (d): no-harmony stretches, and only bars wholly inside the covered duration.

  It is set "Beside M-S53 (a)'s boundary ratio", but the two are then counted under different rules.
- **Fix:** state that (h) uses M-S52 (b) to (d), or say how it differs.
- **Algorithm:** measurement text only.

**11. M-S58 (a): the phrase-event mass as worded can leave out the principal reading, and one remainder is not stated**
- **Where:** lines 4489–4494.
- **What is wrong:**
  - "the sum of the masses of L3's published phrase rivals that place it" does not clearly include the principal phrase reading's own mass. L3-S35 publishes masses "for each L3 rival", and its clause "a rival's marginal mass exceeding the principal's" shows that the principal has masses of its own.
  - L3-S35 publishes an "unaccounted remainder" for the marginal. It states none for the mass given L2's principal reading. M-S58 (a) attaches "L3-S35's unaccounted remainder" to both forms.
- **Fix:** say "the principal reading and its published rivals". State the conditional form's remainder, or name it as an L3 question.
- **Algorithm:** measurement text only. If L3 must publish the conditional remainder, that would be an L3 publication change.

**12. M-S52 (e): the first reader's #6 point is unanswered, and the premise overstates what M-S53 (d) shows**
- **Where:** lines 4129–4140; premise lines 4174–4176.
- **What is wrong:**
  - The chosen way is exactly the "second implementation of S-35's rule inside the measurement (#6)" that finding 4 named. The text answers convention 1 (iii) but says nothing on #6.
  - The premise says an L1 meter error "shows in M-S53 (d)". But M-S53 (d) compares two distributions taken at different boundary positions, so a meter error cannot be told apart from differences in placement.
- **Fix:**
  - State why #6 does not bar a measurement-side reading of the notation, or name the departure.
  - Add the direct check: compute the tool's class at the analysis's boundary positions and compare it with L1's published class. That also establishes the tool (#19).
  - Narrow "shows" to "can show, mixed with placement".
- **Algorithm:** measurement text only.

**13. Three [checked] figures rest on scripts and outputs that are named nowhere**
- **Where:** lines 4060–4063 (no `alt` column; no dash in the 674 files; scripts "run by the session started 20:48") and lines 4076–4079 and 4728–4731 (299, 278 and 21; script "run by the session started 20:56").
- **What is wrong:**
  - No script path or output file is given, unlike the two censuses. I could not check these figures, and a successor cannot rerun them.
  - "in 21 only the alternative writes one … as the DCML tutorial's *Solution 2* asks" reads as if all 299 follow the tutorial. The 21 do not repeat the mark on both sides.
  - The opposite count is missing: alternatives that leave out a mark the main reading writes. Judging M-S47 (c)'s clause needs it.
- **Fix:** commit the scripts and outputs beside the census and cite them. Reword "as … asks". Add the opposite count.
- **Algorithm:** documentation only.

**14. Edits beyond the answers file are not identified, and the second reader's attention list is incomplete**
- **Where:** §C5.24 lines 4710–4712 and 4736–4739; §C5.19 lines 4021–4029.
- **What is wrong:**
  - §C5.24 says the corrections were written "each as its answer gives it". But M-S54 (c)'s new rule on the withheld mass at a moment, M-S54's defense on L2-S40's falsifier, and §C5.19's phrase-mark count come from no answer. They come from §C5.24's "Weighed with the corrections", which is not said to add edits.
  - The [reading] list for the second reader ("findings 2, 4, 8, 9, 13 to 16, 19 and 23") leaves out M-S54 (c)'s new rule. It also leaves out rules the answers derived at findings 1 (coverage stops a fit), 6 (the order of the map), 7 (the matched table stays the main form) and 10 (the new published share).
  - M-S52 (a)'s "Boundaries are read off the main reading", which answer 2 derived as [reading], stands in the text with no label.
- **Fix:** say that (i) to (iii) were added by the 20:56 session beyond the answers. Complete the list. Label M-S52 (a)'s sentence.
- **Algorithm:** documentation only.

**15. Terms: "withheld mass" is both borrowed and newly defined; the §0 row named does not fit**
- **Where:** lines 4093–4095; M-S54 (c) lines 4268–4273.
- **What is wrong:**
  - "withheld mass" is listed among "the L2 and L3 specifications' terms". But M-S54 (c) defines its own "withheld mass at a moment" and says it differs from L2-S42's "withheld total mass per span" ("the two figures need not be equal").
  - §0 line 169 is the row for "change point, slice, working span | Terms of `FRAMEWORK.md` and the L0/L1 specification". It is not a general row for terms used in other specifications.
- **Fix:** add "withheld mass at a moment" to the terms this portion adds. Name a new §0 row for the L2 and L3 terms, or widen line 169's row explicitly.
- **Algorithm:** documentation only.

**16. M-S53 (e)'s "None of them grades where in time a boundary stands" is too wide**
- **Where:** line 4211.
- **What is wrong:** the bar-count share exists to tell "equal numbers in the same bars from equal numbers in different bars" (defense, lines 4224–4225). That is placement at the grain of the bar. The metric-class overlap grades metric position.
- **Fix:** say they do not grade placement finer than the bar, nor position in time as M-S13 does.
- **Algorithm:** documentation only.

**17. M-S56's premise departs in wording from M-S15 (a) and overreaches**
- **Where:** lines 4431–4437.
- **What is wrong:**
  - "An uncontested moment is one where every held annotation of the piece gives one and the same reading" drops M-S15 (a)'s "on an axis" and "that meets M-S9". It reads as whole-reading agreement across every held file.
  - "The pairs of M-S34 show how often a second annotator differs there" refers to corpora with one annotation. The pairs are TAVERN, the chorales and the sonatas, not "there".
- **Fix:** "on an axis, where every held annotation that meets M-S9 gives one value". Say "show, on their own music, how often…".
- **Algorithm:** documentation only.

**18. M-S55's new published share stands only in the defense**
- **Where:** lines 4348–4349.
- **What is wrong:** "The share of the graded duration on which the highest value mass exceeds the principal value mass is published beside the table". This is a rule, but it is not among items (a) to (f), and the falsifier does not reach it.
- **Fix:** move it into (b) or (d), and add it to the falsifier.
- **Algorithm:** measurement text only.

**19. Smaller points**
- **Logarithm of a zero ratio.** The per-piece |log ratio| of M-S59 (c) has no value where the analysis (or, in a pair, the compared side) has no boundary in a piece that has ground-truth boundaries. Fix: state the rule.
- **Orientations in M-S59 (c)** (lines 4588–4592), "each is symmetric in the two sides, so M-S33 (c)'s two orientations give one figure for all four values":
  - The counted bars, the left-out no-harmony stretches and the unreadable labels all belong to the reference side. M-S33 (c) names the last of these as a cause of asymmetry (lines 1803–1805). So the claim holds only where both sides cover the same duration.
  - Fix: say "give one figure where both sides cover the same duration and no stretch is left out on one side only". Keep publishing both orientations, as M-S33's falsifier requires.
- **M-S59 (a):** a map for L3 facts would also follow L3's weights, not only "the weights and the divisor".
- **M-S59 (f):** the conventions check names convention 3 as applied, but not convention 1 (iii) (M-S52 (e)), convention 5 (M-S52 (g), M-S59 (e)) or convention 6 (M-S57 (b)).
- **M-S58, the alternatives not taken:**
  - (2) is "which Academia proposes for cadences". MD5-Q5-C54 says "for cadences and phrase ends".
  - "that mean is a sum" should be "is the sum divided by the number of positions".
- **Label ranges and relabelling:**
  - §C5.19's "[checked at the L3 specification, lines 1297 to 1428…]" covers a paragraph that also cites L3-S35 (lines 1456 onward).
  - The first reader's marked-place notes (d) (mark M-S52 (b) as checked at L3-S4) and (f) (withdraw "L2-S35 itself was not" read at line 4422) were neither applied nor answered. They were not numbered findings.

## Section 2. Points checked and found right
- **The 27 answers:** every correction is present as its answer gives it.
  - 1: M-S59 heading and (b), §C5.19 (1), OQ-M23.
  - 2 and 3: M-S59 (c) and premise.
  - 4: M-S52 (e) and premise.
  - 5: M-S56 (d), premise, M-S57 (c).
  - 6: M-S59 (a), OQ-M21, §C5.19 (3).
  - 7: M-S58 alternatives, OQ-M25.
  - 8: M-S54 (a) and premise.
  - 9: M-S58 (a), (c).
  - 10: M-S55 defense, M-S57 (d).
  - 11: M-S55 (e) defense.
  - 12: census paragraph.
  - 13: M-S54 (d).
  - 14: M-S52 (a), (d), M-S53 (a), (c).
  - 15: M-S52 (b).
  - 16: M-S52 (c).
  - 17: M-S58 (d) and its label.
  - 18: §C5.19 and M-S58 (g).
  - 19: M-S56 (c).
  - 20: M-S54 (c).
  - 21: M-S52 defense.
  - 22: each placement.
  - 23: M-S54 (a), M-S59 (f).
  - 24: all seven wording points.
  - 25 to 27.
- **§C5.24's verdicts:** partly upheld for 1, 5, 6 and 12; 24 partly at its fourth point. The sessions that answered (20:42 for 1–7, 20:48 for 8–27) match the answers file.
- **Census figures** match the TSV:
  - 40 folders; 1,308 files; 246,166 rows; 4,353 rows with an alternative; 634 files; 39 corpora; 674 files without `alt_label`; 642 rows with no duration; 6,545.77 of 374,832.69 = 1.746 %.
  - Corpus shares: Couperin 0.021, ABC 0.117, Mahler 0.109, Grieg 12.223, Poulenc 10.952, Medtner 8.057, Tchaikovsky 6.009, *Kleine geistliche Konzerte* 5.078.
  - On every corpus line, files with an alternative plus files without the column equal the corpus's files.
  - The script counts what the text says.
- **Cross-check with the marks census:** file and label-row counts equal `census_chapter5_marks_2026_12_11.tsv` on all 40 corpus lines, not only the ten the text says were read.
- **DCML tutorial:** the *Level of detail*, *Solution 1* and *Solution 2* quotations are verbatim. The "separate file" sentence stands inside the exercise box, as answer 5 says.
- **L0/L1:** S-35's rule, "ordinal with period", and *off-grid* / *unmetered* having no period.
- **L3:**
  - L3-S30's five classes, unit and consumer coarse view; L3-S31's expected count and unaccounted mass.
  - L3-S32's class; L3-S33's last sentence and "fitted and established on held-out music".
  - L3-S34's two masses and the cadence/phrase-unit wording; L3-S35's statement and "Not falsified by" clause.
  - L3-S4's figure = "which chord member is in the bass".
- **L2:**
  - L2-S40's quotations and its defense and falsifier at lines 1843–1846 and 1855–1857; the entry beside L2-S40.
  - L2-S41's "Not falsified by"; L2-S42's "may be withheld" and its per-span withheld mass.
  - The entry beside L2-S38 (divisor order, pieces, "does not make the masses calibrated"); the entries beside L2-S35 (divisor "one positive number").
- **Sources:**
  - Baan and others 2022: p. 2 (ECE wording, binning by highest probability, eq. 3); p. 3 quotation; p. 4 (0.25 vs 0.14; 0.14 to 0.03; 0.26 to 0.22).
  - Tao and others 2026, p. 1: "MCTS S=1", "voted labels alone", and the "can appear well-calibrated…" sentence.
  - Hentschel and others 2026, p. 4: "perceptibly higher granularity…" and "(when removing immediate duplicates)".
  - Duc and others 2013, pp. 5–6: eqs. (2), (3) and (6) as described.
- **MD5-Q5 claims** C1, C7, C9, C10, C11, C20, C21, C23, C24, C28, C29, C36, C38, C39, C40, C41, C42–C44, C47–C51 and C54 say what the portion attributes to them (one wording point on C54, item 19).
- **Conventions:** none of the ten states a rule on harmonic rhythm or on the calibration of a mass. "calibration" stands at line 201 in a report name. Convention 3 is at lines 203–207. The names set aside in §C5.23 (2) stand at lines 198, 201, 202, 212, 216 and 300.
- **Ratified statements cited:** M-S47 (c)'s "carry no alternative" clause, M-S47 (f), M-S48 (c), M-S50 (c) (recall only), M-S51 (b), M-S15 (a)/(b), M-S16 (a)/(b), M-S18 (a), M-S19 (a)/(b), M-S24 (a), M-S25 (c), M-S26 (c), M-S30 (a), M-S33 (a)–(c), M-S34 roles (1) and (3), M-S35 (c)/(d), M-S38 (a)–(e).
- **Other figures:** §C5.13's "40 … folders … 1,308 files".

## Section 3. How I read
- **Read in full with the Read tool:**
  - the artifact, lines 3970–4739;
  - both first-reader records;
  - `census_alternatives.py` and its TSV; `census_chapter5_marks.py` and its TSV;
  - Academia's claims file for question 5.
- **Measurement-design file, other ranges:**
  - Read: 115–299 (§0, M-S1–M-S3), 655–1005 (M-S11–M-S20), 1228–1358 (M-S24–M-S26), 1505–1529 (M-S30), 1645–1954 (chapter 4 opening, M-S31–M-S38), 2228–2329 (banner, §C5.1), 2542–2581 (M-S43 head), 2812–2871 (M-S44 head), 3339–3438 (§C5.13 opening), 3502–3701 (M-S47, M-S48, M-S49 head), 3778–3969 (M-S50 to §C5.18).
  - Not read: M-S9, M-S10, M-S23, M-S40–M-S42, M-S46, the rest of M-S44 and M-S49, OQ-M7.
- **L3:** L3-S4 (243–270), L3-S14 (590–627), L3-S30–L3-S36 (1297–1506).
- **L2:** L2-S35 with its entries (1567–1608), L2-S38 with its entries (1715–1781), L2-S40–L2-S43 (1826–2021). Not read: L2-S29.
- **L0/L1:** S-35 (1019–1059).
- **Conventions:** lines 175–313.
- **DCML tutorial HTML:** lines 1–60 and 100–308, which hold *Level of detail* and *Solutions 1–2*.
- **PDF pages:** Duc pp. 5–6; Tao p. 1; Baan pp. 2–4; Hentschel p. 4.
- **Sources not read** (I relied on the first reader's check or the claims file): Micchi, Nápoles López (pp. 140, 172, 194), Korzeniowski, Xi and McFee, Wright, Küppers, Tao pp. 3–4, Duc p. 14.
- **Could not check** (not among my files):
  - L3-S28 and L2-S44;
  - `FRAMEWORK.md` §8.3 and B9; the rulings; the standing file;
  - `reading_pass/` (the measurement-list rows, Batches 32 and 33);
  - the tools and documents of §C5.22;
  - `progress.md`;
  - the scripts and outputs of the 20:48 and 20:56 checks (the 674-file dash check, the absence of other `alt` columns, the 299/278/21 counts);
  - the second reading of the ABC and Medtner;
  - whether the text is in git.
- **Tools:** only Read. No other tool was used on the files.
