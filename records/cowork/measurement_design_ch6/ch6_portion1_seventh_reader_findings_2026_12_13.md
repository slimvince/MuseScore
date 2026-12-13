# The seventh fresh reader's findings on the sixth correction to chapter 6's first portion, 2026-12-13

> Recorded word for word by the Cowork session started 18:22 on 2026-12-13 (`claude-opus-5-5`), under the user's ruling
> of 2026-12-13, 18:34 (the rulings log). The reader: a subagent on `claude-opus-5-5`, reading by the Read tool only,
> given the sixth correction's changes to §0 and §C6.1 to §C6.5 only
> (`ch6_portion1_seventh_reader_measurement_diff_2026_12_13.txt` beside this file, the hunks of `git diff d690667c69
> 272881a2c3` at new-file lines 100 to 6019), the sixth reader's report and its answers file, and, in the corrected file
> at blob `272881a2c3…`, the §0 rows at lines 222 and 223, M-S1 (243 to 270), M-S5 (361 to 388), M-S13 (733 to 763),
> M-S18 (890 to 924), M-S20 (975 to 1037), M-S26 (1347 to 1390), M-S28 (1426 to 1503), M-S44 (2858 to 2991), M-S45 (2992
> to 3177) and §C6.1 to §C6.5 (5552 to 6019), the ranges read at the object by this sitting; and `question-4-evidence.md`
> §2 and §11, `docs/rules/gate_and_preset_policy.md` lines 272 to 313 and `docs/rules/conventions.md` lines 40 to 95.
> Two slips of the brief, this sitting's: it gave the file's length as 6,249 lines (6,246 at the object), and it gave
> the sixth reader's report a path where it had not been staged (the reader found it at its working copy). Line numbers
> below are those of `cowork_derived_specification_measurement_design_2026_12_09.md` at blob `272881a2c3…`. The answers
> are in `ch6_portion1_seventh_reader_findings_answers_2026_12_13.md` beside this file.

---

Report of the seventh fresh reader on the sixth correction to §0 and §C6.1 to §C6.5. Line numbers are those of the corrected file at `/mnt/user-data/outputs/cowork_derived_specification_measurement_design_2026_12_09.md`.

The sixth reader's report was not at the path the brief gave (`/mnt/user-data/uploads/MS/records/cowork/measurement_design_ch6/…`). I read it instead at `/mnt/user-data/outputs/ch6_portion1_sixth_reader_findings_2026_12_13.md`.

M1. The new bracket in M-S60 (d) states something that is not always true.
(a) Lines 5661 to 5662: "[reading: the third pair's counterpart, which lies within the other two durations taken together but wholly within neither]".
(b) Checked against: M-S60 (a), lines 5632 to 5638, and (c), lines 5648 to 5650; the answers file, L6 (lines 61 to 64); the sixth reader's L6 (findings file line 47).
(c) What does not check out: The first half is true. Where rules (1) and (2) differ, the decided symbol cannot equal both, so every such moment lies in at least one of the other two durations. The second half, "wholly within neither", does not hold in general. Take a corpus where no moment is covered by two rivals giving one symbol over different stretches. There, by M-S60 (a), the two rules agree everywhere, so the third duration is empty, and an empty duration lies within both of the others. More generally, the third duration lies wholly within the second whenever the first lies within the second (and the same with the two swapped). Nothing in M-S60 rules that out on a given corpus. The answers file's L6 checked only the first half; the second half came from the sixth reader's suggested wording and was not derived. Suggested fix: "[reading: the third pair's counterpart, which lies within the other two durations taken together, though not necessarily within either one alone]".
(d) Class: Wording only. The fix corrects a claim inside a [reading] bracket; what M-S60 (d) publishes does not change.

M2. §C6.1's new wording gives "its pair" no single referent, and the count "three values" now counts kinds of value.
(a) Line 5570: "the chord share of each version over its pair's differing duration (M-S60 (d); M-S24 (c))". The count stays at line 5568 ("three values of earlier chapters are computed"), line 5579 ("the three restricted values") and line 5587.
(b) Checked against: M-S60 (c), lines 5648 to 5650 (three versions, three pairs); M-S60 (d), lines 5658 to 5659 ("For each of (c)'s three pairs, … with the chord share of each of its two versions over it"); the §0 row *differing duration*, line 223.
(c) What does not check out: Each of the three versions belongs to two of the three pairs. The decided symbol is in the first and second pairs, rule (1) in the first and third, and rule (2) in the second and third. So "its pair" does not say which pair's duration is meant. M-S60 (d) avoids this by counting from the pair, not from the version. Also, the first of "three values" is now six values per corpus (two versions in each of three pairs), while lines 5568, 5579 and 5587 still count it as one value. Suggested fix: at line 5570, "the chord share of each of a pair's two versions over that pair's differing duration (M-S60 (d); M-S24 (c))". At lines 5568, 5579 and 5587, write "three kinds of value" (or "three restricted kinds of value"), or say once at line 5568 that the first is given for each pair.
(d) Class: Wording only.

M3. The inserted sentence in M-S61 (c) cuts "A level between them is graded by neither" off from what "them" and "neither" refer to.
(a) Lines 5708 to 5711: "… against it. Where a built outermost level places key changes of its own, … (convention 9: *"never on the overall agreement percentage"*) [reading]. A level between them is graded by neither ((d))."
(b) Checked against: the same clause before the correction (diff lines 47 to 51), where "them" and "neither" followed straight after the innermost and outermost levels and the two key levels they are graded against.
(c) What does not check out: After the insertion, the nearest plural before "them" is "key changes", and the nearest pair before "neither" is gone. A reader has to reach back over the new sentence to find that "them" means the innermost and outermost levels, and that "neither" means neither the local key nor the global key. Suggested fix: "A level between the innermost and the outermost is graded against neither key level ((d))." Or put the new sentence after that one.
(d) Class: Wording only.

M4. M-S61 now carries the bar for the outermost level, but not the rule beside it that the outermost level's key changes are not graded at all.
(a) Lines 5708 to 5711, M-S61 (c): "its agreement with the global key is published as a key share and never judges a change of the analysis that decides where that level changes key, as M-S28 (h) keeps the local-key share from judging one". Lines 5736 to 5738, the falsifier.
(b) Checked against: §C6.5, lines 6000 to 6006 ("neither has ground-truth key changes, so their key changes are not graded (M-S1), and convention 9's measurement has nothing to run on there"); M-S28 (h), lines 1467 to 1468 ("judged on (b) to (g), never on the local-key agreement share"); M-S5, lines 361 to 371; the sixth reader's L3 (findings file line 32: "A reader who builds from M-S61 alone would not meet the rule").
(c) What does not check out: The new sentence draws its parallel to M-S28 (h). But M-S28 (h) also says what does judge such a change, namely M-S28 (b) to (g) against the ground truth's key changes. For the outermost level there is nothing to judge it against, because the global key never changes (M-S5). That fact is stated only in §C6.5. A reader who builds from M-S61 alone, which is the case L3 was written against, learns what must not judge an outermost-level change. That reader does not learn that nothing grades it, and could carry the parallel over and grade it by M-S28 against the local key. Suggested fix: after the new sentence in M-S61 (c), add "its key changes are not graded, the global key having none (M-S5; M-S1) [reading]", and keep §C6.5 pointing to it.
(d) Class: Changes a measurement statement. It makes M-S61 itself say that something is not graded. §C6.5 already says this, so no rule in the file as a whole changes.

M5. M-S61's source class and defense were not carried along with the new rule in (c).
(a) Lines 5727 to 5728: "*Source class.* Derived from the ruling and from M-S1, M-S4, M-S5, M-S6, M-S19, M-S27, M-S28, M-S29, M-S39, M-S47, M-S53, M-S58 and M-S59." Lines 5720 to 5726, the defense.
(b) Checked against: the new sentence in M-S61 (c), lines 5708 to 5711, which quotes convention 9 (`docs/rules/gate_and_preset_policy.md` lines 272 to 278; the quotation matches line 276); M-S28's source class, line 1495 ("Ruled (convention 9 …)"); §C6.4 item 6, lines 5981 to 5982, where an earlier correction carried its change into "the source class, status and falsifier".
(c) What does not check out: The correction carried the new rule into M-S61's falsifier, but not into its source class. The source class does not name convention 9, which the new sentence now rests on directly. The defense also gives no ground for the sentence beyond the inline citation. Suggested fix: in the source class, add "and convention 9 (`docs/rules/gate_and_preset_policy.md` lines 272 to 285)". Optionally, add to the defense: "(c)'s bar on the outermost level's share: convention 9, as M-S28 (h) applies it to the local-key share."
(d) Class: Wording only.

Algorithm: No change alters the analysis's algorithm as the specifications define it, and none adopts an input. Every change is one of four things: the wording of a measurement statement (M-S60 (d) and (e), the M-S64 defense), the rule on what the outermost level's global-key share may judge (M-S61 (c) and its falsifier, a measurement rule), §C6.1, §C6.4 and §C6.5 text that describes these, or a status line.

Not checked:
- In §C6.4 item 6 (lines 5979 to 5980), "As first written, (b) put a DCML cadential six-four whose sounding pitches spell the tonic chord in the ornament subset" describes the first-written text of M-S64 (b). That text is said to be kept in `ch6_portion1_as_checked_by_the_reader_2026_12_13.md`, which is not at the path I tried, so I could not check the sentence against it. In particular, I could not confirm that the first-written (b) already defined *spell* as exact equality. If it did not, the old wording "every" may have been accurate for that text.
- Whether "checked by six fresh readers" matches §C6.6, which was left out of this check.
- M-S1 and M-S20 were not opened. No changed line cites them in a way that differs from before the correction.
