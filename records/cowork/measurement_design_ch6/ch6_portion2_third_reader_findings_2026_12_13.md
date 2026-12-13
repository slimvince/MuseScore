# The third fresh reader's findings on the second reader's corrections to chapter 6's comparisons portion, 2026-12-13

> Recorded word for word by the Cowork session started 21:02 on 2026-12-13 (`claude-opus-5-5`), on
> `records/cowork/progress.md` ("Next", item 1), under the stop condition of the rulings log, 2026-12-13, 20:23. The
> reader: a subagent requested on the model `opus` (its exact model identifier not recorded [declared]), reading by the
> Read tool only, given: the second reader's corrections to the statements only
> (`ch6_portion2_third_reader_changes_diff_2026_12_13.txt` beside this file: the hunks of `git diff 2c7efd6a46…
> 55965b6aa2…` with the hunks of the banner, §C6.12 and the two hunks holding only a status line left out; three kept
> hunks hold a status line, which the reader was told to ignore); the second reader's findings and their answers file;
> in the corrected file at blob `55965b6aa2…`, line 132, §0 (lines 134 to 237), §C6.7 to §C6.11 (lines 6306 to 6775,
> less lines 6328 to 6349), and the statements the portion cites, by heading line (located by a script on the staged
> copy, whose hash was checked to be that blob); the protocol, the handover, the P-T0 and frozen P-X0 specifications,
> `FRAMEWORK.md` §8.7 (lines 1021 to 1075), the comparison file, the placement procedure, the parallel-paths and
> research-comparison ruling records, `reading_pass/research_sorting.md` at lines 340 to 342, 428 to 442, 509 to 580,
> 663 to 684, 812 to 828 and 1334 to 1345, the L2 specification, `docs/rules/conventions.md` lines 40 to 95, the gate
> policy and `docs/precision_metric_design.md`, each equal to its blob at `HEAD` = `87bb8eef2e…` (the four research
> files at the research repository's `HEAD` = `ebc0cf452d…`) [checked: `git hash-object` beside `git rev-parse
> HEAD:<path>`, and the staged copies' hashes]. Not given: the banner, §C6.12, the derivation paragraph, the first
> answers file.

---

Third reader's report on the corrections to chapter 6's comparisons portion (§C6.7 to §C6.11), corrected blob `55965b6aa2…`

Only wrong points are listed. Line numbers refer to the corrected file unless another file is named.

**H1.** Where: line 6323 (§C6.7, "A reading the whole portion rests on"). Text: "Every comparison has at least one arm that is a research method or building block this project has not admitted". What is wrong: the G3 correction made M-S65 say that C6 has no arms and that C5's portfolio arm is a combination of methods. This sentence was left as it was. It still says every comparison has an arm, and that the arm is a method or building block. So §C6.7 now contradicts M-S65's heading and (b). Evidence: lines 6353 to 6354, 6365 to 6366, 6373 to 6375; protocol lines 61 and 62. Severity: incoherence. Reach: (i).

**H2.** Where: lines 6362 to 6364 (M-S65 (b), first sentence). Text: "Each of C0 to C5 and C7 has an arm that is … listed as a candidate: P-A0 (a), P-AF, P-X0 and P-T0". What is wrong: P-T0 is not an arm of any of C0 to C7. The protocol's comparisons name P-A0, P-AF, P-AK, P-AP, P-AN, the P-B0 gap and P-X0. P-T0 is N-139's method, which M-S69 handles. The correction took P-B0 off this list on the ground that it is no arm ("P-B0, no arm, leaves (b)'s list"), but left P-T0 on it although the same ground applies. Evidence: protocol lines 5 and 54 to 63; `research_sorting.md` line 1343; this file, M-S69, lines 6644 to 6670. Severity: error. Reach: (i).

**H3.** Where: line 6735 (§C6.10 item 3). Text: "[checked: lines 1133 and 1134]". What is wrong: those are the line numbers of the old blob `2c7efd6a46…`, where the second reader cited them. In the corrected file the banner insertion moved the text down three lines. §C2.4 item 7's sentence on OQ-C1 is now at lines 1136 and 1137. Lines 1133 and 1134 now hold the search note on *variant* and *alternative* and the sentence on analyst variants. Evidence: this file, lines 1132 to 1137; the diff's hunk header `@@ -231,7 +234,7 @@`. Severity: error. Reach: (i) (text of §C6.10).

**H4.** Where: lines 6392 to 6395 (M-S65 (c)). Text: "under route (3), which combines nothing (M-S62's defense), there is no pooled result, and the first two items of §4's test decide". What is wrong: M-S62's defense says only that route (3) "has no combined reading". Under route (3) every method's readings are still shown side by side (M-S62 (a)). The placement procedure's item 3 exists so that a method that "loses every head-to-head comparison" is not retired while it can "still supply the right reading as a rival the others miss". That ground still holds when readings are shown side by side. Dropping item 3 under route (3) makes retirement easier than the procedure's test allows, and the cited object does not support it. Evidence: placement procedure lines 86 to 94; this file, M-S62 (a) and its defense, lines 5757 to 5759 and 5779 to 5780. Severity: overreach. Reach: (i).

**H5.** Where: line 6477 (M-S66, the row "Roman-numeral and function accuracy"). Text: "save DCML's cadence labels, whose places and types M-S48 and M-S49 grade … ; the analysis publishes none either, DP-O being open". What is wrong: the G11 correction treats cadence labels as the function label the ground truth does write. But the row's "the analysis publishes none either" was kept, and the analysis does publish cadences and their types. M-S48 (a) grades the arrival positions of L3's principal cadences, and M-S49 compares "the analysis's type", way 1 being applied since 2026-12-12. With the exception made on the ground-truth side only, "none either" is now wrong. Evidence: this file, lines 3710 to 3711 and 3768 to 3770, 3800 to 3802; §0 lines 210 and 211. Severity: incoherence. Reach: (i).

**H6.** Where: line 6525 (M-S67 (b), C1). Text: "function accuracy has no ground truth (M-S66)". What is wrong: since the G11 correction, M-S66 says a function beyond the numeral is not graded *cadences apart*, and grades cadence places and types. M-S67 (b) still cites M-S66 for an unqualified "no ground truth", which is now wider than what M-S66 says. Evidence: lines 6468 and 6477. Severity: incoherence. Reach: (i).

**H7.** Where: line 237 (§0, *arm of a research comparison*). Text: "In §C6.7 to §C6.11, *arm* alone means an arm of a research comparison, save where M-S20 is cited". What is wrong:
- The one sentence of the portion that cites M-S20 is M-S65 (c), lines 6384 to 6385. There, "The choice among the arms …, as M-S20 (c) makes its choice among its ways of setting the combination weights" uses bare "arms" in the research sense. Read by the rule's exception, those "arms" would take M-S20's sense.
- After the correction, no bare "arm" in M-S20's sense is left in the portion, so the exception reaches nothing it was meant for and misleads where it does reach.

Evidence: lines 176, 237, 6384 to 6385 and 6444. Severity: unclear. Reach: (i).

**H8.** Where: lines 6366 to 6368 (M-S65 (b)). Text: "C0's bounded unfiltered segmental reference is the research's reference arm for C0, the row P-A0 (b) … [checked: `research_sorting.md` line 431 …]". What is wrong: the row says "the research's reference arm for its C0 comparison", in the singular, and does not say which one. C0 has two reference arms, the bounded unfiltered one and the strong non-segmental one (protocol lines 56 and 100). Matching the row to the unfiltered arm is plausible, since P-A0 (b) is a part of P-A0. But it is a reading, and the label says [checked]. Evidence: `research_sorting.md` line 431; protocol lines 56 and 100. Severity: overreach. Reach: (i) (the label in the clause).

**H9.** Where: lines 6373 to 6375 (M-S65 (b)). Text: "C5's arms are the eligible methods chosen on development data and their portfolio (the protocol's line 61)". What is wrong: C5 compares the portfolio with the *best single* eligible method chosen on development data. The protocol says so at line 61's decision target ("relative to the best eligible single path") and at line 127 ("against the development-selected single-path baseline"), and M-S67 (f) says the same ("against the best single method chosen on development data"). (b)'s wording makes every eligible method an arm. Evidence: protocol lines 61 and 127; this file, line 6550. Severity: incoherence. Reach: (i).

**H10.** Where: lines 6469 to 6470 (M-S66 heading). Text: "the illegal-factor, consistency and traceability values have a counterpart only where a B-statement states them". What is wrong: the table's row for line 84 holds three metrics, all with "Counterpart where a B-statement states it": traceability, L3 conditionality, and no silent re-ranking. The heading names only traceability. G10 was answered for one of the three. Evidence: line 6489; protocol line 84. Severity: omission. Reach: (i).

**H11.** Where: lines 6480, 6481 and 6499 (M-S66's passage and survival rows, and its defense), and line 6687 (OQ-M28). Text: "chapters 2 to 5 grade every moment …"; "no value of chapters 2 to 5 states that apart"; "which chapters 2 to 5 do not draw". What is wrong: G1's correction makes the heading and §C6.7 count counterparts in chapters 2 to 6. These "None" verdicts still give their ground over chapters 2 to 5 only. The verdicts hold, since chapter 6's values (M-S62, M-S64) also grade moment by moment. But the ground stated is now narrower than the claim it supports, and it leaves open whether chapter 6 has a passage value. Evidence: lines 6466 to 6467 and 6309; M-S62 (b), M-S64 (c). Severity: unclear. Reach: (i).

**H12.** Where: line 6723 (§C6.10 item 2). Text: "those lines do not say where the thresholds act, and that was not read further here [declared]". What is wrong: §C6.10's own reading note (lines 6708 to 6711) says the gate policy was read at lines 1 to 174 and 314 to 529. "Not read further" contradicts that, or at least does not say what was left unread. Also, the first half is checkable at gate policy lines 8 to 11, so it is a [checked] fact, not a declared bound. Evidence: gate policy lines 8 to 11; this file, lines 6708 to 6711. Severity: unclear. Reach: (i).

**H13.** Where: lines 6645, 6668 and 6678 (M-S69 heading, (e) and falsifier). Text: "on the excerpts of M-S68"; "the excerpts of M-S68 that show such a passage"; "its values on the excerpts of M-S68". What is wrong: the G9 correction rewrote M-S68 (a) to call the cases "diagnostics, fourteen of them named pieces or passages" plus test 3.3, a set of MIDI files. Several of the fourteen are whole pieces or movements (BWV 846, Op. 9/2, Op. 27/2 i, D.956 i, Op. 118/2, the Chaconne). M-S69 still points to "the excerpts of M-S68", a term M-S68 no longer uses. Evidence: lines 6596 to 6602; protocol lines 149 to 153. Severity: unclear. Reach: (i) (heading).

**H14.** Where: lines 6674 and 6675 (M-S69 source class). Text: "Derived from the row and from M-S13, … M-S62, M-S65 (g), M-S66 and M-S68, with OQ-M28 and OQ-M29". What is wrong: the G20 correction added the newly cited statements but left out M-S65 (b), which M-S69 cites at (c) and (f) (lines 6659 and 6670). Evidence: lines 6658 to 6670. Severity: omission. Reach: (ii) (source class, following the second reader's classing of G20).

**Count by severity:** error 2 (H2, H3); incoherence 4 (H1, H5, H6, H9); overreach 2 (H4, H8); omission 2 (H10, H14); unclear 4 (H7, H11, H12, H13). Total 14.

**Asked to check but could not, and why:**
- The G21 correction (the first answers file's count changed to twenty-three of twenty-five, and the matching line in §C6.12). The first answers file was not given, and §C6.12 is outside my ranges.
- Which of C0's two reference arms the row P-A0 (b) means (H8). The P-A0 configuration file (`PHASE6_PA0_C0_BASELINE_CONFIGURATION_REVISION_3…`, lines 58 to 65) was not given. I relied on the comparison file's pointer to it (its §8 item 2).
- Whether L3 calls its cadence types a "function" (bears on H5 and H6). The L3 specification was not given. I relied on M-S48 (a), M-S49 (e) and §0 lines 210 and 211.
- The parallel-paths and research-comparison ruling records and the L2 specification. I did not open them: no corrected passage cites them anew. Their earlier citations (Ruling 2, lines 44 to 48; L2-S29; L2-S36; L2-S42) were not re-checked.
- The gate policy beyond lines 1 to 20, and the draft beyond lines 135 to 189 and 295 to 374. Only the lines the corrections cite were opened.
- §C6.7 lines 6328 to 6349, the banner, §C6.12 and the status lines were excluded by the instructions.
