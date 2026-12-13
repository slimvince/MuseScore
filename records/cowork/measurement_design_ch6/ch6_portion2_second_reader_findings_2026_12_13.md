# The second fresh reader's findings on the first reader's corrections to chapter 6's comparisons portion, 2026-12-13

> Recorded word for word by the Cowork session started 20:44 on 2026-12-13 (`claude-opus-5-5`), on
> `records/cowork/progress.md` ("Next", item 1), under the stop condition of the rulings log, 2026-12-13, 20:23. The
> reader: a subagent requested on the model `opus` (its exact model identifier not recorded [declared]), reading by the
> Read tool only, given: the first reader's corrections to the statements only
> (`ch6_portion2_second_reader_changes_diff_2026_12_13.txt` beside this file: the hunks of `git diff fb07a6b3bd…
> 2c7efd6a46…` with the hunks of §C6.12, §C6.7's derivation paragraph and three status lines left out; two kept hunks
> hold a status line, which the reader was told to ignore); the first reader's findings and their answers file; in the
> corrected file at blob `2c7efd6a46…`, line 129, the §0 rows at lines 170 to 174 and 230 to 234, §C6.7 to §C6.11
> (lines 6303 to 6743, less lines 6325 to 6346), and the ranges of the statements they cite (the ranges located by a
> script on the staged copy, whose hash was checked to be that blob); the protocol, the handover, the P-T0 and frozen
> P-X0 specifications, `FRAMEWORK.md` §8.7, the comparison file, the placement procedure, the parallel-paths and
> research-comparison ruling records, `reading_pass/research_sorting.md` at lines 428 to 442, 663 to 684, 812 to 828 and
> 1334 to 1345, the L2 specification, `docs/rules/conventions.md` lines 40 to 95, the gate policy and
> `docs/precision_metric_design.md`, each equal to its blob at `HEAD` = `87bb8eef2e…` (the two research files at the
> research repository's `HEAD` = `ebc0cf452d…`) [checked: `git hash-object` beside `git rev-parse HEAD:<path>`].
> Not given: §C6.12, the banner, the first corrections diff.

---

Second fresh reader's report: the corrections to chapter 6's comparisons portion (§C6.7 to §C6.11, M-S65 to M-S69), corrected blob `2c7efd6a46…`

Only points that are wrong are listed. Line numbers are those of the corrected file unless another file is named.

**G1.** Where: line 6306 (§C6.7), line 6352 (M-S65 heading) and lines 6450 to 6451 (M-S66 heading). Text: "names the values of chapters 2 to 5 that would grade it"; "by the values of chapters 2 to 5"; "most have a counterpart in chapters 2 to 5". What is wrong: the F1 correction changed line 6315 to "chapters 2 to 6 (M-S62 and M-S64 … among them)", and the M-S68 heading now says "chapters 2 to 6". But the three places quoted still say "2 to 5". M-S67 (f) grades C5 by M-S62, M-S67 (h) grades C7 by M-S64's values, and M-S66's portfolio row has M-S62 as its counterpart. All three are chapter 6 statements. So §C6.7 now contradicts itself within nine lines. Evidence: this file, lines 6306, 6315, 6352, 6450, 6470, 6533, 6549. Severity: incoherence. Reach: changes what a statement says (§C6.7; the headings of M-S65 and M-S66).

**G2.** Where: lines 6361 to 6364 (M-S65 (b)). Text: "The other arms are on no list: C0's bounded unfiltered segmental reference and strong non-segmental reference, and C7's controls (the protocol's lines 56 and 63; the handover's line 34) [checked]; each is a configuration the research defines beside its own methods". What is wrong: the cited lines say what the arms are. They do not say that the arms are absent from §8.7's list, which is `FRAMEWORK.md` line 1062, and line 1062 is not cited for this sentence. The objects point the other way:
- The sorting rows tie C0 to the ledger entries "L2-04a/b" and C7 to "L2-11 (c), L2-11a/b".
- Row N-135 says "L2-11a/b's row sets these controls, with C7".
- Line 1062 lists L2-04a, L2-04b (b), L2-11 (b) and L2-11a as candidates.
- C7's controls are also arms R0 to R4q, which the frozen P-X0 specification itself specifies as "six analytical arms". P-X0 is a listed candidate. So "beside its own methods" is wrong for them, and it also sits badly with the same clause's "each is still built on the research's method".

Whether the unfiltered reference is P-A0 (b), the measurement-only row and not on the list, is not said. Evidence: `research_sorting.md` lines 431, 676, 684 and 1339; `FRAMEWORK.md` line 1062; P-X0 specification lines 217 to 224; handover line 34. Severity: overreach. Reach: changes what a statement says (M-S65 (b)).

**G3.** Where: lines 6350 and 6358 (M-S65 heading and (b)); line 234 (§0 row). Text: "Each of the research's comparisons C0 to C7 has an arm that is…"; "The other arms are … C0's … and C7's controls"; §0: "a method, a method with or without a building block, or a control". What is wrong:
- C6 has no arms. M-S67 (g) calls it "A design review before any experiment, not a comparison".
- C5's portfolio arm, a combination of methods (M-S62's routes), is neither a listed candidate nor among "the other arms" that (b) names.
- The §0 definition's three kinds do not include a portfolio either.

Evidence: protocol lines 61 and 62; this file, lines 6532 to 6540. Severity: omission. Reach: changes what a statement says (M-S65 heading and (b); §0 row).

**G4.** Where: lines 6440 to 6445 (M-S65 premise, false-negative path). Text: "P-A0's unfiltered reference arm as the one whose search matches our rule (its T7) while P-A0 differs at the other points of §9 [checked]". What is wrong: two problems.
- Of §9's eight points, T25's escape tone is sourced to P-X0 alone ("P-X0 66–75"), so "P-A0 differs at the other points" is wider than §9 shows.
- The comparison file marks its own T7 sentence "[reading]", but the premise reports it as something the file "finds". M-S65 (b) words it correctly ("reads as").

Evidence: comparison file lines 76, 113 and 185 to 187. Severity: overreach. Reach: changes what a statement says (M-S65 premise).

**G5.** Where: line 234 (§0) and the whole portion; most sharply lines 6373 to 6374. Text: "The choice among the arms is made on development pieces (M-S19 (b)), as M-S20 (c) makes its choice between arms". What is wrong: §0 now defines *arm of a research comparison* as distinct from *arm*, the M-S20 sense. But the portion never uses the new term and writes bare "arm" throughout. In this sentence the two senses stand side by side. A reader holding §0 reads bare "arm" in the M-S20 sense. So F3 is answered at §0 but not at the word. Evidence: lines 173, 234 and 6371 to 6374; the uses of "arm" in M-S65 to M-S69. Severity: unclear. Reach: changes what a statement says (§0 row; M-S65 (c)).

**G6.** Where: lines 6379 and 6381 (M-S65 (c)). Text: "better on no part of the measurement corpus"; "Here the parts of the corpus are its corpora and the subsets". What is wrong: *part* is a reserved word whose bare form carries the musical sense; the other sense must be written *portion* or *component*. The correction introduces two new bare non-musical uses, while F21's correction removed "part" twice elsewhere. Evidence: conventions.md lines 58 and 74 to 75. Severity: unclear. Reach: wording only (M-S65 (c)).

**G7.** Where: lines 6381 to 6382 (M-S65 (c)). Text: "the pooled result is the result of the route M-S62 grades with and without the item". What is wrong: M-S62 grades three routes. Route (3) has no combined reading: M-S62 (b) lets the single best method stand for it, and its defense says "(3) has no combined reading". So "the route M-S62 grades" does not fix which result is the pooled one. Evidence: lines 5754 to 5760 and 5776 to 5777. Severity: unclear. Reach: changes what a statement says (M-S65 (c)).

**G8.** Where: lines 6411 to 6413 (M-S65 (g)). Text: "The protected strata S6 to S8 cut within corpora (lines 46 to 50) [checked], so within a corpus the rule is met only by a subset". What is wrong: protocol lines 46 to 50 do not say that S6 to S8 cut within corpora. Their assets are named as whole corpora or datasets: ACoRD and SMD for S6, TAVERN and the Schenkerian Graph Corpus for S7. S8 is material "if later held". The [checked] label covers a reading. Where a protected stratum is a whole corpus, the per-corpus value already meets the rule, so "only by a subset" is too wide. Evidence: protocol lines 46 to 50. Severity: overreach. Reach: changes what a statement says (M-S65 (g)).

**G9.** Where: lines 6414 to 6416 (M-S65 (g)) and 6578 to 6583 (M-S68 (a)). Text: "(S6's ACoRD and SMD assets, and test 3.3 of its §7; S6's other diagnostics are notated scores)"; "The fifteen excerpts". What is wrong:
- After the correction, "its §7" now reads as S6's §7.
- "S6's other diagnostics are notated scores" is stated by neither row cited in the [relayed] label (S6 (c), BS-3 (c)), nor by protocol line 46.
- M-S68 (a) still names "fifteen excerpts" as the cases and then says test 3.3 (a MIDI dataset, not an excerpt) is reached by nothing in the statement.

Evidence: `research_sorting.md` lines 673 and 822; protocol lines 46 and 151. Severity: unclear. Reach: wording only.

**G10.** Where: lines 6452 to 6453 (M-S66 heading). Text: "a function beyond the numeral has no ground truth; and the illegal-factor and consistency values have one only where a B-statement states it". What is wrong: two problems.
- The nearest antecedent of "one" is "ground truth", so the heading reads "have a ground truth only where a B-statement states it". The table means a counterpart (a check by M-S22), and B-statements need no annotation.
- The heading's list is again narrower than its table: the row for line 84 (no silent re-ranking) is also "Counterpart where a B-statement states it".

Evidence: lines 6465 and 6472; M-S22 (a), lines 1064 to 1068. Severity: unclear. Reach: changes what a statement says (M-S66 heading).

**G11.** Where: line 6452 (M-S66 heading), with §C6.10 item 5, lines 6715 to 6720. Text: "a function beyond the numeral has no ground truth". What is wrong: the new heading states without qualification what the table row marks "[reading]". But the DCML standard writes cadence types, which M-S48 and M-S49 grade against the analysis's types (§0, lines 207 and 208). The corrected item 5 itself treats "cadential function (PAC/HC)" as a function for which the draft reserves a slot, and says "Cadences are graded by M-S48 and M-S49". So the absolute is wider than its object, and item 5's "in agreement with M-S66, which … finds no ground truth for a function beyond it" now leans on it. Evidence: lines 207, 208, 6460 and 6715 to 6720; draft lines 139 to 143. Severity: overreach. Reach: changes what a statement says (M-S66 heading).

**G12.** Where: lines 6707 to 6711 (§C6.10 item 4). Text: "segment-label F1 refused today for M-S13's reason, in other words". What is wrong: the F9 correction makes M-S66's defense name M-S13's reason as mixing boundary and label errors in one number. The draft's reason, which item 4 quotes, is a different one: "the metric's denominator is the segmentation". Item 4 was not changed, so it now equates two reasons that M-S66 no longer equates. Evidence: lines 6477 to 6479 and 6707 to 6711; M-S13 defense, lines 751 to 754; draft lines 151 and 152. Severity: incoherence. Reach: changes what a statement says (§C6.10 item 4).

**G13.** Where: lines 6704 to 6706 (§C6.10 item 3). Text: "OQ-C1 … a split by corpus; M-S19 splits by work … so OQ-C1's form differs from M-S19's [reading]". What is wrong: §C2.4 item 7 says the opposite: "The draft's open question on the held-out split (its OQ-C1) is answered in form by M-S19, by work after finding the same music across corpora; which corpora go where is still open." The correction leaves the two comparisons contradicting each other. Evidence: lines 1133 and 1134; draft lines 369 to 372. Severity: incoherence. Reach: changes what a statement says (§C6.10 item 3; §C2.4 item 7 is left saying the opposite).

**G14.** Where: lines 6693 to 6695 (§C6.10 item 2). Text: "that they act within the analysis, not as pass rules of a measurement, is read from that instruction [reading]". What is wrong: the instruction at gate policy lines 8 to 11 is "calibrated against the Baroque corpus … Do NOT adjust them to accommodate other musical styles". It says nothing about where the thresholds act. The reading names a ground that does not bear on it. Evidence: gate policy lines 8 to 11. Severity: unclear. Reach: changes what a statement says (§C6.10 item 2).

**G15.** Where: lines 6604 to 6606 (M-S68 (c), BS-5). Text: "a property of the output, graded against no ground truth (M-S1) save where a B-statement states it". What is wrong: the clause says that where a B-statement states the property, it is graded against a ground truth. A B-statement is checked by M-S22 on the analysis's own output and needs no annotation. It should say that M-S22 checks it where a B-statement states it. Evidence: M-S22, lines 1062 to 1071; line 6594. Severity: error. Reach: changes what a statement says (M-S68 (c)).

**G16.** Where: lines 6602 to 6604 (M-S68 (c), BS-4). Text: "rival recall (M-S57 (d)) shows whether the reading not made principal keeps its mass [reading]". What is wrong: rival recall is formed only over the duration where the principal value disagrees with the ground truth's main reading, or agrees with no recorded reading, and it measures the mass of the ground truth's value. Where the principal is the annotation's reading, it says nothing about the other reading of the cadential six-four. BS-4's assertion is that both readings are retained. Evidence: M-S57 (d), lines 4762 to 4765; §0 line 226. Severity: overreach. Reach: changes what a statement says (M-S68 (c)).

**G17.** Where: lines 6601 to 6606 (M-S68 (c)). Text: "where a held annotation serves, M-S26 grades it"; "graded by the bass note (M-S40) where a held annotation serves". What is wrong: the corrected heading and (b) allow agreement values only where a held annotation meets M-S9 and the piece is a test piece. The new BS-4 and BS-5 routes give only the first condition, so read alone they would grade a case on a fit or development piece, which the falsifier forbids (lines 6616 to 6617). Evidence: lines 6574 to 6577, 6584 to 6588 and 6616 to 6617. Severity: incoherence. Reach: changes what a statement says (M-S68 (c)).

**G18.** Where: lines 6663 to 6665 (OQ-M28). Text: "The ground truth's reading of a passage is the annotation's labels over it, and several readings where several are recorded (M-S15)". What is wrong: M-S15 credits recorded readings moment by moment, and says itself that acceptable agreement can combine readings "no single annotator wrote" (M-S15 (c)). It defines no set of whole readings of a passage. The protocol's whole-reading values require one permissible reading: "within **one** permissible reading"; "Individual surviving spans from incompatible readings cannot form a pass". So the citation does not supply the passage-level ground truth that the sentence attributes to it, and how recorded alternatives form whole readings is left unstated. Evidence: lines 802 to 805; protocol lines 76, 94 and 95. Severity: unclear. Reach: changes what a statement says (§C6.9, OQ-M28).

**G19.** Where: lines 6666 to 6667 and 6673 (OQ-M28 and OQ-M29 bodies). Text: "Needed before C0, C2, C4 or C5 can be graded…"; "Needed before C0's survival endpoints are read against the decided method." What is wrong: both headers now cite M-S69 (b), which routes P-T0's top-*k* coverage and survival to these questions. The "needed before" sentences were not extended to N-139. Evidence: lines 6632 to 6634, 6659 and 6668. Severity: omission. Reach: changes what a statement says (§C6.9).

**G20.** Where: lines 6648 to 6650 (M-S69 defense and source class). Text: "Derived from the row and from M-S13, M-S17, M-S18, M-S25, M-S45, M-S53, M-S62 and M-S68"; "M-S68 for the cases." What is wrong: the corrected (b) and (e) now rest on M-S54 (c), M-S65 (g), M-S66, OQ-M28 and OQ-M29, and none is in the source class or the defense. M-S68's source class was updated for its own new citations; M-S69's was not. Evidence: lines 6632 to 6634 and 6644 to 6646. Severity: omission. Reach: wording only (source class); the defense is a statement part.

**G21.** Where: the answers file, lines 22 to 24 and the F8, F12, F13, F15, F24 and F25 entries. Text: "eight are wording or record only (F4, F8, F12, F13, F15, F21, F24, F25)". What is wrong: by the answers file's own reach definition (its lines 15 to 17), corrections to "a statement's heading, lettered clauses …, or §C6.7 and §C6.9 to §C6.11" change what a statement says. Several corrections classed as wording touch exactly those parts:
- F8: M-S65 (e).
- F12: M-S66's heading.
- F13: M-S67 (a).
- F15: M-S67 (h).
- F24: §C6.10 item 3.
- F25: §C6.11.

The count of seventeen is therefore not the count its definition gives. All of these are in the diff and were checked here. Evidence: answers file lines 15 to 24 and 60 to 131. Severity: incoherence. Reach: record only.

**Count by severity:** error 1 (G15); incoherence 5 (G1, G12, G13, G17, G21); overreach 5 (G2, G4, G8, G11, G16); omission 3 (G3, G19, G20); unclear 7 (G5, G6, G7, G9, G10, G14, G18). Total 21.

**Asked to check but could not, and why:**
- Whether C0's references and C7's controls are in fact on §8.7's list (G2). The sorting rows L2-04a/b, L2-11a/b, T7 (a) and T1 (b) are outside the line ranges I was allowed to read in `research_sorting.md`.
- I did not open M-S1, M-S3, M-S9, M-S24, M-S25, M-S27, M-S28, M-S38, M-S40, M-S44 to M-S48, M-S53 or M-S59 in full. Where corrected text cites them (M-S1 and M-S40 in M-S68 (c)), I relied on §0's rows, and I found nothing in the corrections that depended on more than those rows.
- I did not check the L2 specification beyond L2-S42 (L2-S29 and L2-S36 were taken as the spec cites them).
- I did not check the first diff of the corrections (`ch6_portion2_first_reader_corrections_diff…`), which was not given to me. Nor did I check the two post-diff self-check edits beyond their presence in the corrected text, which matches what the answers file describes.
- §C6.12, the Status lines and the derivation record (lines 6325 to 6346) were excluded by the instructions.
