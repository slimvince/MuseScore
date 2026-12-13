# The fourth fresh reader's findings on the third correction to chapter 6's first portion, 2026-12-13

> Recorded word for word by the Cowork session started 17:37 on 2026-12-13 (`claude-opus-5-5`), on
> `records/cowork/progress.md` ("Next", item 1). The reader: a subagent on `claude-opus-5-5`, reading by the Read tool
> only, given the diff `git diff 1566704fe4 faa6ce886a` (`ch6_portion1_fourth_reader_diff_2026_12_13.txt` beside this
> file), the corrected file at blob `faa6ce886a…` at the ranges its brief named (the banner, the §0 rows 222 to 226,
> chapter 6 whole, M-S1, M-S13, M-S19, M-S20, M-S24, M-S26, M-S28, M-S44, M-S45, M-S46 and §C5.24's lines 5304 to
> 5333), the third reader's report and its answers file, `docs/rules/conventions.md` lines 40 to 95, the gate policy's
> conventions at lines 175 to 313, `cowork_voiceleading_axis_design.md` §5.3, the group B ruling record, the granularity
> surface §1 item 3, the research protocol's lines 54 to 63 and 86 to 135, `question-4-evidence.md` §2 and §11,
> `docs/precision_metric_design.md` lines 270 to 284, the first reader's findings file lines 1 to 4 and the standing
> file §1 item 24. Line numbers below are those of `cowork_derived_specification_measurement_design_2026_12_09.md` at
> blob `faa6ce886a…`. The answers are in `ch6_portion1_fourth_reader_findings_answers_2026_12_13.md` beside this file.

---

Findings on the correction (diff `1566704fe4` to `faa6ce886a`). Line numbers are the corrected file's.

J1. Lines 5988–5991 (§C6.5): "Whether the outermost level's key changes can be graded by M-S28's matching against changes of the global key the DCML standard writes is not settled here; it is settled at that grouping's build". Lines 5899–5901 (§C6.3): "So is what M-S61 (c) leaves for a built grouping's outermost level: whether its key changes are graded by M-S28's matching against changes of the global key".
Checked against: the §0 row *global key* (line 142: "The one key a DCML annotation names for the whole piece, written once at its start"); M-S5 (lines 361–371: the DCML standard "writes a global key once"); M-S28 (a) (line 1430: a ground-truth key change is an edge where the *local* key changes); M-S61's falsifier (line 5726).
What does not check out: under the file's own definitions, the DCML standard writes no changes of the global key. So the question that the derived rule H5 hands to the build is already answered by the record. There is nothing to match against, so the outermost level's key changes have no ground truth (M-S1), just as a middle level has none under (d). Matching them against the global key would also need a new definition of a key change beyond M-S28 (a). Separately, M-S61 (c), which this correction did not change, leaves nothing open. The point stands only in §C6.3 and §C6.5, so "what M-S61 (c) leaves" is not in M-S61 itself. Suggestion: say that the outermost level's key changes are not graded because no ground truth exists, and that convention 9's measurement therefore has nothing to run on there.

J2. Lines 5568–5571 (§C6.1): "each the earlier statement's value with its graded duration restricted to the stretch: … the chord share and the over-segmentation over the ornament subset (M-S64 (c); M-S24 (c) and M-S13)".
Checked against: M-S64 (c), lines 5836–5838; M-S13, lines 733–736.
What does not check out: M-S64 (c) computes the over-segmentation "over the ground-truth spans that hold any moment of the subset", summed over those spans and divided by their duration. Those spans reach beyond the subset. So the third restricted value is not taken "over the ornament subset", and its stretch is not the subset. The H3 correction misstates the value it was written to account for.

J3. Lines 5887–5889 (M-S64's premise): "under (B), in a RomanText label, such a tone is in the subset only where the annotator marks it in brackets".
Checked against: M-S45 (a), lines 2996–2999 (RomanText marked tones: each `[add…]`, the fourth of `V54`, and the ninth of a `9` figure); M-S64 (b) way (B), line 5820.
What does not check out: a tone named by `V54` or by a `9` figure is also a marked tone under (B), and it carries no brackets. "Only … in brackets" is narrower than M-S45 (a), the object the H9 correction rests on.

J4. Lines 5865–5868 (M-S64's defense, item 4): "no statement here grades surface and enriched labels or the level of segmentation apart … whether a held standard writes those apart was not looked for here".
Checked against: Academia's §2, lines 26–32 (surface enrichment means whether a continuing chord gets a suspension, added-note or alteration label); M-S45 and the §0 rows at lines 192–194 (tones a label marks beyond its chord are graded apart from the chord); M-S41 (b) and the §0 row at line 187 (the triad-reduced quality share is published beside the strict share); M-S44 (a) lines 2869–2874 and (b) line 2901; the answers file on H12, which checked only M-S44 and the report's line 333.
What does not check out: "no statement here" is a claim over the whole file, but the answers file shows it was checked only at M-S44. It is also arguably contradicted by M-S45, which grades the enrichment marks apart from the chord. And "was not looked for here" sits beside M-S44 (a) and (b) of this same file, which already describe each standard writing those marks apart from the numeral (DCML in parentheses, RomanText in brackets).

J5. Lines 5650–5652 (M-S60 (c)): "a selection among three rules for choosing the principal symbol, the decided rule and the candidate's rules (1) and (2)". Also lines 6106–6108 (§C6.6): "This correction derives four rules of the same kind".
Checked against: M-S60 (c)'s heading and first sentence (line 5647: "How the two are compared. Each rule's symbol against the decided symbol, as two versions"); the falsifier (line 5681: "the two versions compared unpaired"); M-S20 (c), lines 986–988, where the arms are compared with each other.
What does not check out: only each candidate rule against the decided rule is compared. No comparison of rule (1) with rule (2) is defined, so the statement does not say how the three-way selection is made, for example when both beat the decided rule. The heading and the falsifier still speak of "the two". This three-way selection is itself a new measurement rule from the correction (H13), yet §C6.6's count of "four rules" leaves it out.

J6. Lines 5998–6000 (§C6.5): "[checked: … and conventions 2, 3, 4, 8, 9 and 10 again by the sitting that answered the third]".
Checked against: the answers file, lines 53–54 (H5: gate policy lines 272 to 285) and line 64 (H6: lines 193 to 218 and 258 to 271).
What does not check out: convention 10 (gate policy lines 287–313) is not in any range the answers file records as checked. The record supports a re-read of conventions 2, 3, 4, 8 and 9 only.

J7. Line 5601 (§C6.1): "VL-C (the texture-classification component of the outgoing voice-leading design". Also line 6088 (§C6.6's H4 entry): "texture-classification component".
Checked against: the §0 row *component* (line 168: "One of the six values a label is graded on"); M-S60's heading (line 5628: "the chord's components", in that defined sense); conventions.md lines 42–49 and 74–75.
What does not check out: conventions.md allows *component* as a non-musical word. But in this file it is a defined term, and the change puts it to a second sense (a part of a software design) about 25 lines from its defined use. That is a new collision. Suggestion: "VL-C, the outgoing design's texture classifier".

J8. Lines 5832–5833 and 5965: "with the bass they spell the tonic chord". Line 5885: "a chord they spell with a third voice".
Checked against: the definition of *spell* at lines 5808–5809 and in the §0 row at line 224: a relation of the whole sonority, whose set of spelled pitch classes equals the chord's members exactly.
What does not check out: in these three places the subject is a few named tones, not the sonority. That is a looser second sense of the newly defined word, right next to its definition.

J9. Lines 6007–6009 (§C6.6, first reader): "the ten conventions (the standing file §1 item 24), with sources it cites; which sources were staged for it is not recorded".
Checked against: the first reader's findings file, lines 1–4 (it names only the file it checked); the standing file, §1 item 24, lines 101–104 (a judgment check goes to a fresh reader given only the artifact and the question; item 24 does not name the ten conventions).
What does not check out: "with sources it cites" says that some sources were given, but the record the H7 answer relies on shows none. Placed after the conventions, the item-24 reference now reads as the source for them, which item 24 is not.

J10. Line 6017 (Finding 1 entry: "under two rules") and line 6056 (G6 entry: "the draft's rung named *L1*").
Checked against: line 6058 (the G7 entry: "the word *spell* since H10").
What does not check out: these entries describe what the earlier corrections wrote ("in two forms", "rung L1"). They now silently carry the third correction's wording, while the G7 entry marks its later rename. The marking is inconsistent.

J11. Lines 5627 and 5631 (M-S60): "is graded under two rules", "the greatest-mass symbol under two rules, each graded".
Checked against: how this file uses "graded under" for a measurement statement (for example, M-S44's heading, line 2861: "graded under M-S46").
What does not check out: here "rules" means rules for choosing the principal symbol, not grading rules, so "graded under" reads two ways. This is minor and wording only.

J12. Line 6085 (§C6.6's H1 entry): "the protocol names strata for C0 to C5 only".
Checked against: §C6.1, line 5589 ("the table names strata for C0 to C5"); the protocol, lines 54–63 and 86–135.
What does not check out: the check reached the §4 table and §6, not the whole protocol. "The protocol … only" is wider than that check and than §C6.1's own wording, "the table".

Algorithm: no change alters the algorithm of the analysis as the specifications define it, and none adopts an input. Each change is to a measurement definition, a comparison, a record entry or a wording. The new three-way selection in M-S60 (c) still leaves any adoption to a ruling of its own.

Not checked: whether the dropped banner clause ("not yet checked by a fresh reader") was ever landed, which the answers file gives as the reason no former wording is kept (no git access); the second reader's report and answers, on which §C6.6's "five stand at rules the second correction derived" rests; Ruling 3 of the L3 face (a) record and L3-S6; the copy of the text the third reader checked; a search of the whole file for other uses of *spell*, *component* and *form* (the file was not read whole, by instruction).
