# The third fresh reader's findings on the corrections to chapter 6's first portion, 2026-12-13

> Recorded word for word by the Cowork session started 17:04 on 2026-12-13 (`claude-opus-5-5`), on
> `records/cowork/progress.md` ("Next", item 1). The reader: a subagent on `claude-opus-5-5`, reading by the Read tool
> only, given the diff `git diff 296911113b 1566704fe4` (`ch6_portion1_third_reader_diff_2026_12_13.txt` beside this
> file), the corrected file at blob `1566704fe4…`, the second reader's report and its answers file, the text the second
> reader checked, the first reader's answers file, `docs/rules/conventions.md` (lines 40 to 95 as the word rules; lines
> 175 to 313 as cited by §C6.5), and the sources the changed lines cite: the granularity surface, the research
> protocol (the blob at the research repository's commit `ebc0cf452d…`), Academia's `question-4-evidence.md`, the
> coherence review group A surface and the group A and group B ruling records, `cowork_voiceleading_axis_design.md`,
> the axis voicing surface of 2026-12-06, `docs/precision_metric_design.md` and `docs/rules/gate_and_preset_policy.md`.
> Line numbers below are those of `cowork_derived_specification_measurement_design_2026_12_09.md` at blob
> `1566704fe4…`. The answers are in `ch6_portion1_third_reader_findings_answers_2026_12_13.md` beside this file.

---

H1. Lines 5580 to 5581: "lists eight comparisons, C0 to C7, each with its strata". Checked against the protocol's §4 table, lines 54 to 63. The "Primary strata" cell of C6 reads "Design review before experiment" (line 62). The cell of C7 reads "Blocked pending fresh review of Revision 1, then amended matched comparison" (line 63). Neither names a stratum, and §6.4 (lines 129 to 135) gives C7 none either. "each with its strata" is wider than the table. The next sentence of the same line, which calls C6 a design review and C7 blocked, contradicts it.

H2. Lines 5575 to 5577: "none depends on an unratified statement [reading]". Checked against this file. The five terms are defined in M-S60 (a) and (d) and M-S64 (b) to (d), whose status is "not ratified" (lines 5663 and 5868 to 5869). The ornament subset also depends on the choice among ways (A) to (C), which has not yet been put to ratification (line 5801). The matched change set depends on a selecting rule that is declared only at build (line 5829 to 5830; §C6.3, line 5883). The claim holds only for statements outside this portion, and the line does not say so.

H3. Lines 5565 to 5566 and 5574: "five terms defined here" and "This portion defines the five terms above". Checked against M-S64 (c), lines 5824 to 5826, and M-S13, lines 733 to 736. The corrected (c) defines an over-segmentation "summed over those spans and divided by their duration". M-S13 divides by the graded duration, so this is a value of a new form, and it is not among the five. G3's third point said that such values are not counted among the five. The correction fixed how the value is normalized but not the count, nor the departure paragraph, which accounts only for the five.

H4. Lines 5593 to 5596: "the texture classifier of VL-C (the outgoing design's §5.3, as Ruling 1 … cites it; that ruling notes its code stands dormant, owned by no object of the derived architecture)". Checked against `cowork_voiceleading_axis_design.md`, line 161 ("Texture classification [VL] (component VL-C)") and line 364 (§5.3, "VL-C — texture classification"); and the group B record, lines 22 to 28. `cowork_voiceleading_axis_design.md` is the outgoing design, and its §5.3 is VL-C. In it, VL-C is the texture-classification component itself.
- The changed line still names neither that file nor what VL-C is. G17's second point (neither VL-C nor the outgoing design is explained) is therefore not fixed.
- The ruling's condition, "until texture is an object, the dormant VL-C code is owned by no object" (record line 27), is dropped.

H5. Lines 5966 to 5971: "convention 9 binds a built grouping wherever its levels decide where the music changes key, and M-S61 (c) grades those changes by M-S28", and "M-S61 meets them rather than setting them aside". Checked against M-S61 (c) and (d), lines 5686 to 5697, and convention 9, gate policy lines 272 to 276.
- After the G4 correction, M-S28 grades only the innermost level's key changes.
- The outermost level is graded only by agreement with the global key.
- A level between the two is "not graded" ((d)).
So for those levels, convention 9's binding metric is not applied. By this sentence's own reading that is a convention set aside, and that contradicts "None from the conventions passage".

H6. Line 5966: "Three conventions bear on key areas". Checked against the gate policy:
- convention 2 (lines 193 to 202): an exotic mode is graded against its parent collection's minor key;
- convention 4 (lines 208 to 218): abstentions on the key axis are left out of the denominator;
- convention 8 (lines 258 to 271): a modal reading the major/minor ground truth cannot represent is a limitation of the ground truth.
Each states a rule on grading the key, which bears on a nested grouping's levels graded as key readings (M-S61 (c)) as much as convention 3 does. The count "Three" is not established.

H7. Lines 5981 to 5982: the first reader "was given this portion …, the statements and sources it cites and the ten conventions". Checked against the text as the second reader checked it, lines 399 to 401 (old 5930 to 5932): "neither having been staged for it" (the granularity surface and the research protocol). Also checked against G2 (second-reader findings, line 32): "The first reader could not check this". G1 upheld only that the label "[relayed: its report]" had no recorded source. Its answer (answers file, lines 27 to 30) does not establish that the two were staged. With the clause dropped, the sentence claims that every cited source was given, which the record does not support.

H8. Lines 6038 to 6039: "reserved and defined words at M-S60 (a) and (c), §C6.1, M-S63 (e), M-S64 (b) and §C6.4 items 1, 5 and 6". Checked against the diff, lines 144 and 130. M-S60's premise (line 5667, "rests on" changed to "is taken on", a G14 correction) is changed but not listed. So is the spelling change "maximizes" in M-S60's defense (line 5655), which the G14 answer reports as part of the same sweep (answers file, line 166).

H9. Lines 5872 to 5873 (premise): "under (A) and (B), a simultaneous passing or neighbor tone the annotator left as an ornament is outside the subset, by the DCML standard's rule (M-S44 (a))". Checked against M-S44 (a), lines 2866 to 2867, and (b), lines 2904 to 2907. The DCML rule governs DCML labels only. For a RomanText annotation under (B), a tone is left out because RomanText names no form for passing or neighbor tones and its marks are optional (M-S44 (b)), not by the DCML standard's rule. The attribution is wider than its object.

H10. Line 223 ("*form* meaning that the sonority's spelled pitch classes are exactly that chord's members") and lines 5796 to 5799 (M-S64 (b)) make *form* a defined word. The same word stands in other senses:
- the adjacent §0 row, line 222: "For each form of the greatest-mass symbol";
- M-S60 (a), lines 5620 and 5629: "two forms", "whatever form";
- §0 line 203: RomanText's `Form:` line, the musical sense;
- inside M-S64 itself: "with the bass they form the tonic in second inversion" (lines 5820 to 5821, inversion included, unlike (b)'s *chord*) and "a sonority they form with a third voice" (line 5871).
Under `docs/rules/conventions.md` lines 42 to 43, a term that coincides with music theory is used only in its musical sense, and here the new defined sense of a music-theory word sits beside other senses in adjacent text.

H11. Line 5915 ("at its rung L1") and line 6029 ("the draft's rung L1"). Checked against `docs/precision_metric_design.md` line 279 ("L1 — Stage 4") and this file's own use of L1 for the spine layer (line 5790, "L1's change points"; line 177, "the L0/L1 specification"). The draft's rung name is brought into chapter 6 without saying that it is not the layer L1. It is a new collision of an identifier the file already uses.

H12. Lines 5852 to 5854: "since no held annotation marks each note's role or writes those apart (M-S44 (c), (d); OQ-M12)". Checked against M-S44 (c), lines 2912 to 2918, and (d), lines 2919 to 2932. Both concern note roles only. Neither addresses surface and enriched labels, which the new text adds to item 4. M-S44 (a), lines 2868 to 2873, describes the DCML standard writing a label's changes in parentheses after the numeral. "writes those apart" is not established at the cited objects.

H13. Lines 5639 to 5640: "Adopting the candidate is a selection between two rules for choosing the principal symbol". Checked against M-S60 (a) and (c), lines 5619 to 5625 and 5636. The candidate is graded in two forms, (1) and (2), each against the decided symbol, so the selection can be among three rules: the decided rule, form (1) and form (2). "two rules" does not fit the statement's own two forms.

H14. Lines 5663, 5707, 5746, 5781 and 5868 ("checked by two fresh readers and corrected (§C6.6)") against the unchanged banner, lines 22 to 23: "chapter 6's first portion … is DERIVED, compared with today's measurement design (§C6.4), not yet checked by a fresh reader, and NOT RATIFIED". The banner is stale and contradicts the corrected Status lines.

Algorithm: no change alters the algorithm of the analysis as the specifications define it, and none adopts an input. Each changes a measurement definition, a comparison or a wording.

Not checked: the first reader's findings file, `records/cowork/measurement_design_ch6/ch6_portion1_reader_findings_2026_12_13.md` (cited at line 5983; not given), and the standing file (§1 item 24, cited at line 5982; not given).
