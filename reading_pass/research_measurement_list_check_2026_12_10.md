# The fresh-reader check of the measurement list, 2026-12-10

> The check of rule 24 (a check that needs judgment goes to a fresh reader given only the artifact and the question) on
> `reading_pass/research_measurement_list_2026_12_10.md` as first generated (SHA-256 `37e089af9bb1ab8f…`, hand
> decisions `8dafab16c7ac6ec2…`, 88 rows marked). The reader was a fresh subagent given the list, its hand decisions,
> its generator, the sorting file (`4f5a859d4cf40e25…`) and the ledger, with four questions: completeness, marks that
> should not stand, marks that are missing, and the list's own prose. Its report is below unchanged, followed by what
> was done with each point. The regenerated list: SHA-256 `bea130283acca55c…`, generator `593be6cec2e60e2a…`, hand
> decisions `b4bbfd0000a67c38…`; 387 row parts, 84 marked. Each change was confirmed by script on the regenerated list.

## What was done with each point

**Question 1 (completeness).** Nothing to fix. The reader could not verify that the copied functions match
`gen_research_edit_list.py`, because that file was not given to it. The writer checked this by script on the computer
before the check: the copied block, `CLASSES`, `OURS` and `END` are identical. The reader's other near-variants
(NC-10 (b), I-08 (b), N-32, N-252, N-256, N-259, N-268) name statements of the measurement-design specification or the
Owed list, not the measurement list; left out, as the reader agrees.

**Question 2 (marks that should not stand).**
1. N-88 (b): upheld. The mark contradicted the per-voice reading. Removed.
2. BS-4 (d): upheld. Its reason is a voice-exchange penalty, not a cadence or the bass as a graded fact. Removed.
3. C0 and P-A0 (b): upheld. C0 measures whether readings survive filtering, not boundaries. Both removed. The header now
   says that a method comparison is marked only when its own row says it grades a chapter 5 fact.
4. The restatement reading: upheld. The similarity measure of L1's restatement relation (OQ-L3-5) is a fact of
   another layer, routed like the per-voice phrase boundaries. Removed from N-29, N-30, N-31, N-237, N-52 (a),
   N-52 (b), N-54, N-85, N-273 and N-275. Kept, with its reason restated: N-7 (b), because its boundary votes are
   published as boundary evidence (its destination, read at sorting line 1156). N-276 and N-91 (b) stay marked, as
   the reader says. The four rows of the reader's question 3 item 4 stay unmarked under the same reading.
5. N-238: kept as "sections". Its reason places it beside L3-S22, where sections nest. The header's GTTM reading is
   narrowed to grouping annotations used as boundary ground truth (N-274), so the two no longer conflict.
6. GTTM's grouping reaching from motive to section: upheld as a caveat, written into the header.

**Question 3 (marks that are missing).**
- Upheld and marked: L2-19a/b and P-H0 (harmonic rhythm); N-130 (harmonic rhythm); N-132 (harmonic rhythm and
  calibration); C1, L2-05a/b and P-AF (quality and bass note, in part); N-209 (phrase ends); N-94 (b) (quality and
  bass note, in part); L2-12 (bass note, in part).
- Item 4 (N-278, N-295, NC-09, N-99): not marked, because the restatement reading was withdrawn (question 2, point 4).
- Declined, with the reason read at the row:
  - N-44 (sorting line 2027): its measurement is the simpler competitor to P-J0. A phrase cue is an input there, and
    what is graded is the harmonic reading. N-19, N-249 and N-61 are graded on phrase ends.
  - N-175: the row is about exchanged voice links. How the cadential six-four is graded was ruled in chapter 3
    (M-S26, the rulings log, 2026-12-09, 21:55). The BS-4 (a) and (c) marks rest on their cadential seam token and
    bass factorization, not on the six-four.
  - T34 (sorting line 388): the vocabulary difference it names is the Neapolitan, the augmented sixths and the chain of
    applied targets, which are Roman-numeral matters of chapter 3, not chord quality.
  - PM-03 (a): its question is a brief modulation against an applied chord, a local-key matter of chapter 3.

**Question 4 (the list's prose).**
1. Upheld. The header now says that [reading] marks a decision read from its row. It names three general readings,
   and the two kinds of row that are routed elsewhere, instead of claiming that every [reading] rests on four stated
   readings.
2. Upheld. The chapter 5 definition is now quoted whole, with "for each, whether any held corpus annotates it". The
   rule for corpus and reference rows is stated.
3. Answered under question 1.
4. Upheld. Batches 27 to 31 are now described as not Identifier or New item tables, so not read.
5. Covered by the changes above.

## The reader's report, unchanged

Completeness (question 1): no failures found. I wrote an independent parser (/home/claude/check/c1.py) that scans every Identifier and New item table above "## Corrections of 2026-12-05" and searches the whole Destinations cell (case-insensitive) for "measurement list", "standing file §4", "standing file §6", "measurement-design input". 377 sorting lines name it; the document's table has exactly the same 377 lines. Splitting by part letters (a)-(d) (c2.py), every part that names the list is in the document under its own label and no listed part fails to name it. No row names the list only in its Reason/Claim traced/Class column; no Batch 27-31 table contains the phrases. Near-variants (NC-10 (b), I-08 (b), N-32, N-252, N-256, N-259, N-268) name measurement-design specification statements or the "Owed list", not the list — correctly excluded. Re-running the generator on the uploaded inputs reproduces the document byte for byte except the hash of gen_research_edit_list.py, which was not supplied (so that hash, and the "copied unchanged" claim, could not be verified).

Question 2 — rows marked that should not be:
1. N-88 (b), line 4836: marked "phrase ends — [reading] with N-61". Its destination part (b) is "beside MP-4 (i) of the voice-leading axis specification, where row 62's prediction error … stands as a recorded rival" — i.e. the per-voice melodic boundary of the voice-leading axis, which the header's fourth reading says is NOT chapter 5. The mark contradicts the document's own reading.
2. BS-4 (d), line 824: marked "cadence; bass note — as part (a)". Its reason: "transition penalties on root movement where the bass and soprano make a linear voice-exchange pattern (10-8 or 6-6), to filter contrapuntal sonorities" — nothing about a cadence or the bass as a graded fact; the mark is inherited from the row name only.
3. C0 (line 674) and P-A0 (b) (line 431), marked harmonic rhythm "C0 grades its spans' boundaries". C0's own reason defines what it measures: "whether filtered segmental decoding loses permissible readings" — survival of readings, not boundary grading. If the mark stands, T7 (c), L2-04 (b), L2-04a, L2-04a/b, N-17 (all "with ledger entry C0") are inconsistently unmarked.
4. The restatement reading (header reading 2) is doubtful and drives N-7 (b), N-29, N-30, N-31, N-237, N-52 (a)/(b), N-54, N-85, N-273, N-275. What these rows measure is the similarity measure of an L1-published relation (OQ-L3-5: "L1 publishes a restatement relation … its similarity measure is measured"); N-237 is graded against "listeners' similarity ratings", not sections. The header excludes per-voice phrase boundaries because they are an axis fact that only feeds chapter-5 facts; by the same logic an L1 relation that merely feeds section evidence is excluded. Readings 2 and 4 are inconsistent. Rows actually graded against boundaries (N-276, N-91 (b)) are rightly marked.
5. N-238, line 1848: Temperley's Motivic Similarity *grouping* rule — grouping in Temperley's sense, which reading 3 assigns to phrase ends — tagged "sections". Inconsistent assignment of fact.
6. Reading 3 is narrower than GTTM: GTTM grouping is hierarchical (motive up to section); equating it with phrase ends holds for N-274's eight-bar melodies but not in general. (Caveat, not a wrong mark.)

Question 3 — rows not marked that should be (by the document's own readings and its marks on sibling rows):
1. L2-19a/b, line 588: "one joint search over duration-bearing harmony and key" — L2-19 is marked "a chord's own length is the harmonic rhythm"; this row should match.
2. P-H0 (line 441), N-130 (line 1279), N-132 (line 1281): the explicit-duration method and its duration-factor comparisons; by reading 1 (chord durations = harmonic rhythm) they belong to harmonic rhythm. N-132 additionally reports "boundary survival … and calibration" and "long stable spans", so calibration applies too.
3. C1 (line 675), L2-05a/b (line 574), P-AF (line 432): all are "factored chord fields vs whole chord labels" — exactly the ground on which L2-05 (a)/(b) are marked quality and bass ("a factorized vocabulary is graded per field").
4. N-278 (line 4624), N-295 (line 8722), NC-09 (line 755), N-99 (line 7530): restatement-relation references/measures ("candidate reference for the restatement relation", "candidate for the restatement relation's similarity measure", "beside L3-S23 (iv)", restatement relation in reason). Under the document's reading 2 they must be marked like N-29–N-31; under my objection to reading 2, all of these come off instead.
5. N-209, line 7110: a boundary-strength weight tested "on known phrase annotations", with L3-S14 ("fits every phrase-model weight on held-out annotated boundaries") — graded on phrase ends; N-53 is marked on the same L3-S14 ground.
6. N-44, line 2027: "An observed phrase cue used once supplies conditional evidence"; reason also covers L1's cadence cues. Compare N-19/N-249/N-61 marked as phrase-end evidence.
7. N-175, line 2357: the cadential six-four, "whether the five-three arrives" — BS-4 (a)/(c) are marked cadence+bass for the cadential six-four; same case.
8. N-94 (b), line 5711: substitution weights "distinguish changes of root, bass, consonance and mode", "with N-203" — N-203 is marked quality+bass on the same point.
9. T34, line 388: "The chord vocabulary"; N-151 is marked quality "with T20 and T34" for chord kinds — weak candidate.
10. PM-03 (a), line 764: "A half cadence read either as a brief modulation or as a tonicized applied chord" — Kosar #155 is marked on "competing local keys and cadences"; weak candidate.
11. L2-12, line 522: same shared-field mapping as L2-12a, which is marked bass; either both or neither.
Rows I set aside as incidental: N-146/N-83 (b) key boundaries (chapter 3), N-33, N-161, N-152, N-215, N-46, N-114, N-253, N-197, N-81 (b), N-34 (names BCFB but for fitting key costs).

Question 4 — header prose:
Counts verified correct by independent count: 387 listed, 88 marked, 299 not; classes Confirmation 8, Our current 106, Alternative 67, Candidate answer 11, New question 2, Measurement input 193; facts quality 7, bass 14, phrase ends 18, cadence 22, sections 25, figured bass 1, harmonic rhythm 18, calibration 6.
Failures:
1. "those marked [reading] rest on these readings" — too wide: several [reading] marks rest on none of the four readings (L2-05 (a)/(b), L2-12a, N-62, N-151, N-231, N-207, I-03 (b), N-201), and N-88 (b) contradicts reading 4.
2. The quoted chapter-5 definition omits "for each, whether any held corpus annotates it"; the stated marking rule ("what it proposes to measure … is one of those facts or is graded on one") does not cover the corpus-annotation marks (S1 "the stratum names BCFB", NC-01, NC-04 (a), NC-06 (a), NC-08, N-155, N-160, N-248, N-250), which rest on the omitted clause.
3. "the row-reading functions are copied unchanged" — unverified here (file not supplied); the generator's selection also adds its own pattern match beyond the copied classify() (the header does state this).
4. "'Outside our layers' rows name no measurement list" and "Batches 27 to 31 … are not read" both hold on these inputs (confirmed by script), but the generator does not skip those batches by rule — only because their tables are not Identifier/New item tables.
5. "A row is marked when what it proposes to measure … is one of those facts" is not applied evenly (see Q2 items 3, 5; Q3 items 1–4).
Scripts are in /home/claude/check/ (c1.py, c2.py, c4.py completeness; c3.py builds rows.json of every listed row with name/destination/reason).
