# Chapter 5 of the measurement-design specification: the records of its fresh-reader checks

> Moved here, words and bytes unchanged, from `cowork_derived_specification_measurement_design_2026_12_09.md` at blob `16d20a6b0129c49620f11c695a0879f3fb85f71a` by
> `records/cowork/edit_lists/move_checking_records_out_of_measurement_design_2026_12_14.py`, under the ruling
> of 2026-12-14, 16:56 in `records/cowork/rulings/cowork_rulings_log.md`. Each section below keeps the heading it
> has in the specification, where the heading stands with a pointer line to this file. In the text below, *this
> file* means the specification, *above* means the specification's text before the section's heading, and a
> line number cites the specification as it stood when the passage was written, unless a blob is named with it.

### C5.6 The fresh-reader check of the first portion, and what was done with it

A fresh subagent was given only this portion, the ratified statements and L3 statements it cites, and the staged
sources, and asked to check correctness at the sources, coherence with the ratified chapters, completeness, overstatement,
the reserved words and any change of algorithm. It returned 23 findings. The deriving sitting (started 14:57 on
2026-12-11) fixed the local wordings it could check; the next sitting (started 15:20 the same day) checked the rest at
their objects and reworked M-S40 to M-S43. Every finding is answered; none changes an algorithm of the analysis.

- **Fixed by the deriving sitting:** 1 (§C5.4 item 1: in `compare_rn.py` a pair whose root and case match is `partial`,
  which `rn_agree` counts as agreement, so today credits a seventh-only difference [checked: lines 155 to 157 and 479 to
  489]); 4 (§C5.1's paraphrase of L3-S25's pedal clause dropped its condition on the lowest sounding pitch); 5
  (Couperin's README credits a named person with the figures of the *Concerts Royaux* only, and names no edition
  [checked: lines 112 to 118]); 7 (M-S43's source class cites principle #20); 8 (M-S43 (b) cites M-S16 (c)); 9
  (M-S40 (e): the bass-note share and the inversion also diverge for one inversion under two qualities); 12 (the Ju and
  others evaluation is the one Academia found, MD5-Q4-C74 being inferred); 13 (Ju and others say "partly because");
  23 in part (a missing "which is"; bare *measure* replaced by *show*).
- **2, answered by following the ratified statements.** M-S41 (c) had kept a DCML quality outside L2-S4's vocabulary
  in the strict share as a disagreement, against M-S24 (a) item 4 and M-S16 (d). It now applies them: such a label is
  left out of the strict quality share, the chord share and the whole label, its duration published with its cause, and
  is graded on the triad-reduced share and on every other component. No amendment is put to the user: the duration
  published with its cause keeps the information (#12), the label's triad is still graded, and a moment no weight can
  make the analysis agree on does not change which weights M-S20's fit prefers [reading]. Its size: 436 of the held
  DCML label rows.
- **3 and 20, answered in M-S40 (b) and (c).** The DCML reference defines each augmented sixth by an equivalent with a
  changed chord tone and states its bass degree (♭6 in the standard positions, ♯4 for `Ger7`, 2 for `Fr7`); the
  ground-truth bass is read through that equivalent [checked: *Augmented sixth chords*]. A changed bass member is spelled
  as changed; a member replaced by a suspension or retardation, or marked missing, stays the ground-truth bass, as the
  standard's labels name the chord the change resolves into [checked: *Suspensions and retardations*, *Added and
  missing notes*], and those moments are published as a class.
- **6, answered in M-S42 (b) and (c).** M-S9 (a) and (e) are applied to figures as requirements: Peri's figures and
  the 58 Couperin files outside concerts 1 to 4 have no named writer and are not a reference until OQ-M11 is answered;
  BCFB's kern and MEI files are conversions of its MusicXML master [checked: Ju and others p. 3] and are not the
  reference; Corelli's figures were added after the KernScores conversion, so (e) does not reach them [reading: the
  README].
- **10 and 11, answered by a rewritten census.** `census_figures.py` now counts, per DCML corpus, the files with the
  columns and the files holding a figure apart, and searches the folders under `corpora/` and the *When in Rome*
  clone for a figure encoding; its output `census_figures_2026_12_11.tsv` was regenerated in segments, as its docstring
  says. The counts of the DCML corpora and BCFB are unchanged; elsewhere it found one song with continuo figures
  (Gambarini, in ChoCo) and hits that are not figures, as M-S42 (c) records. The reader's "exemplar 3" is a Corelli
  file. *When in Rome*'s row in §C5.1 still rests on its format for the bass and quality; the census found no figures
  in its 1,174 score files.
- **14, answered in M-S41's defense.** Masada and Bunescu's labels carry one generic added seventh [checked: p. 4].
- **15, answered in M-S41 (c).** The twelve types are the DCML reference's own tables; ms3 gives the same list, and its
  `chord_type` column also carries `Ger`, `It` and `Fr` [checked].
- **16, answered in M-S43 (f).** M-S15 and M-S13, with M-S30 (a)'s refinement, apply to the figure shares.
- **17, answered in M-S43 (a) and (c).** A repeated bass pitch with no figure is unfigured; a tied note is not an onset;
  the declared rule set states each written form the held figures use, and a form it does not cover is counted under
  M-S16 (d); the effect of leaving octaves out on the 8-rule and on 9 against 2 is stated.
- **18, answered in M-S43 (d).** A stretch where the continuo-grain figure stands over another note than the figured
  bass line is published as a class.
- **19, answered in M-S43 (b).** The cost is sized: 35.7 % to 56.4 % of the bass line's duration is unfigured
  [checked: `size_unfigured_bass_2026_12_11.tsv`, cross-checked on one file of each kind against its figure count].
- **21, answered in M-S41 (c).** RomanText qualities outside L2-S4 follow M-S16 (d); its added, altered and removed
  notes change no component (M-S24 (e)).
- **22** is answered by this section's existence. **23's remainder:** BCFB is expanded at its first use in §C5.1 and
  M-S42 (c); M-S42 (f) now names the input contract's wider sense of *annotation* and explains IC-L1 S-2 and S-8.
- **Verified as standing by the reader:** the [checked] claims at the ms3 manual, the DCML reference and tutorial, Chen
  and Su p. 3, `expand_dcml.py` lines 353 to 364, `eval_utils.py` and `data_types.py`, Masada and Bunescu p. 7, Ju and
  others pp. 3 and 4 (footnote 20), Gerhardt and others p. 6, the BCFB, Corelli and Peri READMEs, the census of chord
  types, the L3 statements other than L3-S25's pedal clause, today's design at the lines cited, the conventions passage,
  and the research-row lists.

### C5.12 The fresh-reader check of the elaborations, and what is done with it

A fresh subagent was given only §C5.7 to §C5.11, the ratified statements and the L2 and L3 statements they cite, and the
staged sources, and asked to check correctness at the sources, coherence with the ratified chapters, completeness,
overstatement, the reserved words and any change of algorithm. It confirmed at their objects the [checked] claims at the
DCML reference and tutorial, the ms3 manual, the *When in Rome* guide, Ju and others p. 3, McLeod and Rohrmeier p. 6,
Takahashi and others pp. 2 and 3, OQ-L2-13's interim, `compare_rn.py` and `dcml_parser.py`, and recomputed the census
values quoted. It found no change of algorithm. It returned 31 findings. **The deriving sitting (started 16:00 on
2026-12-11) fixed the local wordings listed first and handed the remainder to the next sitting**, for capacity and
because two of its own errors were of the kinds the degradation rule names (finding 20, an identity asserted unchecked;
finding 23, a count described as something it does not count). Numbers are the reader's.

- **Fixed by the deriving sitting:** 5 (the Classical NCT Dataset labels every note as a chord tone or with one of seven
  non-chord-tone types, not every note with a type); 6 (§C5.10 item 2 and §C5.11: the harness reads the human label
  through a program, an M-S23 (c) matter, not convention 1's filtered count; its precision and recall are at lines 316 to
  322); 20 (`Early_Choral` is named as a folder, not as Bach's chorales); 23 in part (102 is the census's "other" class);
  24 (one study says its derived labels are unvalidated; the remainder is Academia's inference); 25 (only Ju and others'
  precision, recall and F1 is checked); 26 (M-S16 (c) no longer cited beyond uncovered stretches); 27 (bare *note* for a
  remark; *part* as a verb); 28 (*"Many"*; Ju's 8 % is of voices in slices); 29 (the unknown rate is in L2-S8's premise
  and the cost beside it); 30 (this section now exists).
- **Answered by the rework (the sitting started 16:34), each checked at its object; the rework is §C5.7 to §C5.9:**
  - *The four errors of design.* **1** and **3**, in M-S45 (b) and (c) and M-S46 (b): a ground-truth marked tone is
    matched by any elaborated tone of the analysis, whatever its relation, while precision counts the analysis's marked
    tones, now a set from which a pedal point in the bass is removed and graded under M-S46 alone, so that no
    pedal-point event is counted twice against a DCML corpus. **2**, in M-S44's headline, (a) and (c), and M-S45 (b):
    the DCML standard's neighboring motion (`I I(64) I`, *"the upper neighbours"*, `V6(+6)`) is stated, the headline now
    says that no label names a relation of L2's other than the pedal point, and the neighbor relation is kept out of
    precision's set for a reason that no longer contradicts the source. **4**, in M-S45 (c): stated as a named
    refinement of M-S11.
  - *The gaps.* **7**, in M-S45 (c) and its *Premise*: the reading is labeled, grounded in the standard's principle and
    the review's inconsistencies, set beside M-S24 (d)'s pattern, and Solution 3 is a false-negative path. **8**, in
    M-S46 (c) and its *Premise*: the mark is prescribed, not stated as obligatory, and the reading is labeled. **10**,
    in M-S45 (a) and M-S44 (b): `V9`'s ninth is a marked tone under M-S41 (d); `54` on another numeral and figures of 11
    or 13 are labels the measurement cannot read on these values; the census now counts both (337 figures holding 9,
    none holding 11 or 13; one `54` on another numeral). **11**, in M-S44 (d). **12**, in M-S45 (f): the case where the
    analysis's chord is neither reading, the contested share, M-S15 (a)'s second source and the widening named. **13**,
    in M-S45 (a) and (b): no octave; one tone per spelled pitch on each side. **14**, in M-S46 (a) and (c). **15**, in
    M-S45 (c). **16**, in M-S45 (h). **17**, in M-S44 (Batch 32's three points, stated and answered) and M-S45 (g) (no
    segmentation values for these values). **18**, in the chapter's banner: a named widening of M-S20 (b), ratified with
    the chapter, under which every value of chapter 5 is reported for a fitted model and can stop the adoption of fitted
    values; no value enters M-S20 (a)'s objective, so no algorithm changes. **19**, in M-S44 (f): the record's words
    bear two readings, which are the rework's, and the record chooses neither, so it is **a question for the user at
    ratification**. **21**, in §C5.7's banner. **22**, in M-S45 (a).
  - *Wording.* **9**, in M-S46 (a). **23's remainder**, in M-S44 (a) and M-S45 (a): what the reference defines (`b3`,
    `b5`; `+b8`) is stated, and the carrying of its one use to the census's "member" class is labeled as a reading.
    **31**, in M-S45 (e), rewritten; Batch 32's points stated in M-S44; "graded duration" now names only M-S11's
    denominator, the values' own denominators being named in M-S45 (c).
- **Found by the rework.** The census's *When in Rome* count lost 205 of the clone's 1,663 analysis files, every one
  whose path holds a non-ASCII character, because the file list was read without `-z`; the script was corrected and run
  again, the DCML count coming out unchanged (§C5.7). The deriving sitting had checked the script by hand on one quartet
  movement, which could not show the loss. Its class: a measurement tool trusted before its file list was established
  against the full population (#19). M-S44 (b)'s pedal count and the count of `[no…]` that finding 16 quotes moved with
  it; nothing else rested on the lost files.
- **Errors of the deriving sitting, classed** (the degradation rule's record): an identity asserted unchecked (finding
  20) and a count described as something it does not count (finding 23), the two tells it handed over for; a reading
  contradicted by the very source cited (finding 2); a source misread (finding 5); a convention misapplied (finding 6);
  three incoherences of design (findings 1, 3, 4); a measurement tool trusted before it was established (the census,
  above).
- **Not verifiable by the reader** (not given to it): `docs/nct_detection_design.md`, the measurement list,
  `reading_pass/research_sorting.md`.
- **The second fresh reader's check of the rework.** A fresh subagent was given only §C5.7 to §C5.12 as reworked, the
  chapter's banner, the earlier reader's 31 findings, the statements cited at their places, and the sources, and asked
  the same questions. It confirmed the DCML census sums, found no change of algorithm, and judged findings 1, 4, 7, 8,
  11, 12, 14, 15, 16, 19, 22, 23's remainder and 31 answered. It returned 12 findings, each checked at its object and
  answered in §C5.7 to §C5.9 by the sitting started 16:34, as follows. (1) A pedal point in the bass was still counted
  in M-S45's recall, and a pedal doubled at the octave or crossed by a lower voice could be counted in both statements:
  M-S45 (b) now leaves such tones out of both its sets against a DCML corpus. (2) M-S44's headline said no mark names a
  relation, though the DCML `[ ]` and the RomanText `Pedal:` line name the pedal point, and *"upper neighbours"* and
  `V6(+6)` name a position, not the neighbor relation: headline, (a), (c) and the answers to Batch 32 corrected. (3) A
  tone whose events hold different relations had none defined: it holds every relation of its events (M-S45 (b), (e);
  M-S44 (e)). (4) M-S45 (f) chose the recorded reading by precision's set for both values: it now chooses for each value
  apart, by full match. (5) The census's "member" class was graded nowhere and described too widely: the class is stated
  as its script defines it, and how an altered member enters the chord's components is pinned with the reader, its
  duration published. (6) The M-S20 (b) sentence was an unnamed widening: it is named as one, ratified with the chapter.
  (7) §C5.12 said the record holds two readings: they are the rework's; the Status lines of M-S45 and M-S46 now name the
  dependence. (8) A headline wider than its reading, a folder said to mark nothing on one count, and "exactly" narrowed.
  (9) Five citations: `Cad64` at line 119; the DCML counting rule at *Suspensions and retardations*; the pedal example's
  `V43`; M-S24's defense no longer cited for a reason it does not give; Batch 32's points stated, not quoted, with the
  row's own citation kept. (10) `V9`'s ninth rests on M-S41 (d)'s unratified reading, now labeled; the census now counts
  9 apart from 11 and 13, and no figure of 11 or 13 is written after a numeral in the held clone (as bracketed notes,
  `[add11]` and `[add13]` are). (11) M-S13 added to the rework's read list. (12) Bare *part* in the new text removed.
  Left as they were: *reconciliation notes* in the banner, older text, with the reserved-word finding carried for
  chapters 1 to 4. The fixes were checked by that sitting at the objects named.
- **The third fresh reader's check** (the sitting started 17:03 on 2026-12-11, model `claude-opus-5-5`). A fresh
  subagent was given only the chapter's banner, §C5.7 to §C5.12, the statements of this file and of L2 and L3 that they
  cite, Batch 32's row MD5-Q1 and the saved sources, with read-only access to the *When in Rome* clone for the census,
  and asked to check the 12 answers above for correctness, coherence and completeness and to sweep for overstatement. It
  judged answers 1, 8, 9, 10, 11 and 12 met and 2 to 7 met in part; found no change of algorithm beyond the effect on the
  adoption of fitted weights it names (N6); reproduced every *When in Rome* value of the corrected census; and returned
  23 findings (N1 to N23). This sitting checked each at its object and fixed it in place: N1 (a RomanText pedal line
  stands outside the chord labels, so M-S46's RomanText half stands under neither reading of M-S44 (f) unless the
  interim is widened to it); N2 (the reference's `Ger6(+7)` counts from the bass, not from its equivalent's root: pinned,
  M-S45 (a)); N3 and N4 (M-S45 (f): the reading added at a cadential six-four adds to M-S15's readings and takes none
  away, and the choice among several fully met readings is fixed); N5 (each analysis pedal point in at most one
  statement, in neither within M-S46 (b)'s class); N6 (the banner's widening reaches agreement values with an
  uncertainty range only, and says it can stop the adoption of fitted weights); N7 (a RomanText bracket changes no
  component, M-S41 (c)); N8 (M-S46 (d) counts distinct chords, as the reference counts `i i(64) i` as two events); N9,
  N15 and N19 (counts and claims narrowed to their objects); N10 and N20 (M-S44's headline; *marked tone* explained at
  its first use); N11, N12, N17 and N22 (labels and citations); N13 and N18 (the overlap in M-S45 (e)'s first table; a
  moment weighing once per tone); N14 (the status lines); N16 (the reference's third route for a pedal in another
  voice); N21 (*remainder*); N23 (a `9` figure on a numeral other than `V`, 18 of 337 [checked: a count on the clone]).
  No further reader was run on these fixes.

### C5.18 The fresh-reader checks of the second portion, and where their findings stand

**The first reader.** A fresh subagent was given only §C5.13 to §C5.17 with the two status sentences, the ratified
statements they cite, L3-S8 to L3-S24 with OQ-L3-2, OQ-L3-11 and OQ-L3-12, Academia's answers 2 and 3 with their saved
sources, the censuses and their script, the ten conventions and `tools/compare_l6_oracle.py`, and asked to check
correctness at the sources, coherence, completeness, overstatement, wording and any change of algorithm. It returned 15
findings, recorded word for word in `records/cowork/measurement_design_ch5/portion2_reader_findings_2026_12_11.md`;
each was checked at its object by the sessions started 18:14 (finding 2) and 18:44 (the others), the answers in
`records/cowork/measurement_design_ch5/portion2_reader_findings_answers_2026_12_11.md`. Finding 1 partly upheld
(*"constant"* was wrong; that L3 already fixes the instant was not upheld); findings 2 to 14 upheld; finding 15 upheld
but for its last point. The corrections stand at the statements.

**The second reader.** A subagent given only §C5.13 to §C5.18 as corrected, both records of the first reader and the
sources, reading by the Read tool only, returned 9 findings, recorded word for word in
`records/cowork/measurement_design_ch5/portion2_second_reader_findings_2026_12_11.md` (its line numbers refer to the
file at blob `f348a73243…`). Each was checked at its object by the session started 19:01 on 2026-12-11, the answers in
`records/cowork/measurement_design_ch5/portion2_second_reader_findings_answers_2026_12_11.md`:
- **Finding 1, upheld.** At an elision the onset reading puts the closing phrase's end before the arrival, which
  L3-S10's falsifier forbids; the end reading in turn needs L3-S10's arrival read in the last slice and makes its
  defense sentence on exemplar 3 wrong. So neither reading agrees with L3 as written, and either answer is an L3 act.
  M-S47's premise, OQ-M13 and §C5.13's paragraph on documentation and algorithm are rewritten.
- **Finding 2, upheld.** K025 read whole: the last block has no `||`; the two files' `Form:` lines and `||` agree at
  every measure; the first `Form:` line of the theme and of each variation also opens it. §C5.13's TAVERN paragraph,
  M-S47 (b) (the conversion's barline `||`) and M-S50 (f) (those lines read as section beginnings, a reading listed for
  ratification) are corrected; Academia's MD5-Q3-C45 is recorded as not borne out by the held conversion.
- **Finding 3, upheld:** M-S49 (d) states that the root axis's form is a reading, both forms' values published.
- **Finding 4, upheld:** the status lines of M-S47 to M-S51.
- **Finding 5, upheld:** M-S47 (c) names the annotation per value and grades the other on its own (M-S15 (c)).
- **Finding 6, upheld:** §C5.13's candidate cause of the count differences, with the clone's commit read.
- **Findings 7 to 9, upheld:** M-S47 (a), (c), (f) and (h); M-S47's defense; M-S49 (d) and (e) 2; M-S50 (c).

**Ratified** "A" on 2026-12-11, 21:08 (the rulings log). **OQ-M13** was ruled "A" on 2026-12-11, 19:32, and applied to M-S47 and §C5.13 to §C5.15. The wordings of its L3 act
were adopted on 2026-12-11, 21:01, as alternative B of the ratification surface
(`ratification_surfaces/cowork_measurement_design_chapter5_portion2_ratification_surface_2026_12_11.md`; the rulings
log), and entered by the edit list `records/cowork/edit_lists/edit_list_measurement_design_chapter5_portion2_2026_12_11.md`,
which also moved this portion's terms to §0. **Counted since:** the TAVERN reading on all 27 pairs, with the two classes of `Form:` line, and BCMH's
`||` per source, by `records/cowork/measurement_design_ch5/census_tavern_pairs_chorales_2026_12_11.tsv`, with the
listing `listing_tavern_pairs_2026_12_12.txt` beside it. The counts did not bear out three descriptions written from
K025: that the two files of a pair are the same, that every block but a piece's last ends at a `||`, and that the
`Form:` lines stand one to one with the phrase files. The user saw them on 2026-12-12 and said to continue (the
rulings log, 2026-12-12, 09:50); the edit list
`records/cowork/edit_lists/edit_list_measurement_design_chapter5_portion2_census_2026_12_12.md` corrects them in
§C5.13, M-S50 (f) and M-S51 (d), enters the counts, and changes none of the portion's decisions [reading].

### C5.24 The fresh-reader checks of the third portion, and where their findings stand

**The first reader.** A fresh reader was given only §C5.19 to §C5.23, the statements they cite, Academia's answer to question
5 with its saved sources, the census of alternatives with its script and the ten conventions (the standing file §1
item 24). It returned 27 findings, recorded word for word in
`records/cowork/measurement_design_ch5/portion3_reader_findings_2026_12_12.md`. Each was checked at its object by the
Cowork sessions started 20:42 (findings 1 to 7) and 20:48 (findings 8 to 27) on 2026-12-12, the answers in
`records/cowork/measurement_design_ch5/portion3_reader_findings_answers_2026_12_12.md`, all on this file at blob
`fb0e784a48…`. Findings 1, 5, 6 and 12 partly upheld; finding 24 upheld but for its fourth point, partly; the others
upheld. The corrections were written into the statements by the session started 20:56 on 2026-12-12
(`claude-opus-5-5`), each as its answer gives it. That session added four things beyond the answers: the paragraph
*Weighed with the corrections* below, (i) to (iii); M-S54 (c)'s withheld mass at a moment; M-S54's defense on L2-S40's
falsifier; and §C5.19's count of phrase marks in alternatives. The rules that the answers derived stand marked
[reading] where they were written: at findings 1 (that the agreement at each declared coverage stops a fit), 2, 4, 6
(the order of a reliability map's fit), 7 (the matched-event table as the main form), 8, 9, 10 (the share of the
duration where the highest value mass exceeds the principal value mass, now M-S55 (d)), 13 to 16, 19 and 23; with them
stands M-S54 (c)'s rule, which that session derived beyond the answers.

**The second reader.** A subagent on `claude-opus-5-5`, given only §C5.19 to §C5.24 as corrected, both records of the
first reader, the statements cited, the censuses with their scripts, Academia's answer to question 5 with its saved
sources and the ten conventions, reading by the Read tool only, returned 19 findings, recorded word for word in
`records/cowork/measurement_design_ch5/portion3_second_reader_findings_2026_12_13.md` (its line numbers refer to this
file at blob `cdb5c65579…`). Each was checked at its object by the session started 06:06 on 2026-12-13, the answers in
`records/cowork/measurement_design_ch5/portion3_second_reader_findings_answers_2026_12_13.md`; finding 6 partly upheld
(the premise's present false-negative path was not wrong), the others upheld; that session found one staleness more,
(iii)'s label below. The corrections were written by the session started 06:53 on 2026-12-13 (`claude-opus-5-5`),
each as its answer gives it:
- **Finding 1:** M-S52 (d) gives the no-harmony stretch two ways, (A) M-S16 (a)'s treatment kept and (B) left out,
  named as a departure from ratified M-S16 (a); choice (4) below.
- **Finding 2:** M-S52 (a), every edge of the counted duration counted on neither side [reading].
- **Finding 3:** the short form of the choices below.
- **Finding 4:** the chapter's banner, its former wording kept.
- **Finding 5:** M-S59 (b) states the banner's test and why M-S51 (b)'s wording picked the same values; OQ-M23 names
  the values one by one; choice (1) gains two points.
- **Finding 6, partly upheld:** M-S54 (a)'s sentence labelled with what it rests on, after L2-S35 with its entries,
  L2-S36 and L2-S43 were read; its premise gains a second false-negative path, a moment in two working spans'
  publications, with the rule that the publication grading it is declared [reading].
- **Finding 7:** M-S59 (a) and OQ-M21, what a map would map.
- **Finding 8:** M-S54 (d), the elaborations' value, mass, outcome and table [reading]; the continuo-grain figure,
  after L3-S28 and L3-S32 were read: neither states its mass, so no table is formed (OQ-M26 (2)).
- **Finding 9:** §C5.19, M-S56 (d) and its defense, and M-S59 (d) bounded to the DCML standard as read.
- **Finding 10:** M-S58 (h) formed over M-S52 (d)'s counted bars, the ground truth's count published both ways
  [reading].
- **Finding 11:** M-S58 (a), the principal reading included and the remainder stated per form; OQ-M26 (1).
- **Finding 12:** M-S52 (e) and its premise, the definition one and the implementations two, and the direct check
  [reading].
- **Finding 13:** `records/cowork/measurement_design_ch5/census_alternatives_checks.py` and its output
  `census_alternatives_checks_2026_12_13.txt`, written and run by the session started 06:53; they reproduce every
  figure of §C5.19 that rested on the scripts not kept, and add the opposite count, 2. §C5.19 cites them, and the
  sentence on *Solution 2* applies to the 278 only.
- **Finding 14:** the first paragraph of this section; M-S52 (a)'s sentence labelled.
- **Findings 15 to 18:** §C5.19's terms; M-S53 (e); M-S56's premise; M-S55 (d) and its falsifier.
- **Finding 19:** M-S59 (c), a zero ratio [reading] and the orientations (M-S33 (c) read); M-S59 (a), L3's weights;
  M-S59 (f), conventions 1 (iii), 5 and 6 (the conventions read); M-S58's alternative (2), MD5-Q5-C54 read at the
  claims file; *"divided by the number of positions"*; §C5.19's label range; M-S52 (b) checked at L3-S4; M-S56's label
  at the entries beside L2-S35.
- **The staleness:** (iii)'s label cites the tutorial page, checked there.

Beyond the answers, the session started 06:53 added: in M-S54 (a), *"within one working span's publication"*, and in
its premise, that the value masses of two publications are not summed, both parts of finding 6's rule; OQ-M26 (2),
since the answer to finding 8 left the continuo-grain figure's mass for (d) to state and L3's text states none; in
OQ-M23, that M-S58 gives its calibration gap and expected-count ratio no uncertainty range (the answer to finding 5 had
counted the ratio among the values with one); §C5.19's line on what is in git, a staleness fix; and §C5.19's paragraph
*What the second reader's corrections changed*.

**The third reader.** A subagent on `claude-opus-5-5`, given the diff of the second correction
(`records/cowork/measurement_design_ch5/portion3_second_correction_diff_2026_12_13.diff`, against blob `cdb5c65579…`),
this file at blob `a8884ddbad…` at §C5.19 to §C5.21 and this section in full, the banner and the ratified statements
cited, both records of the second reader, L2-S35 to L2-S43, L3-S4 and L3-S28 to L3-S35, the ten conventions, Academia's
claims file with its saved DCML tutorial page, and `census_alternatives_checks.py` with its output, reading by the Read
tool only, returned 17 findings, recorded word for word in
`records/cowork/measurement_design_ch5/portion3_third_reader_findings_2026_12_13.md` (its line numbers refer to blob
`a8884ddbad…`). Each was checked at its object by the session started 07:05 on 2026-12-13, the answers in
`records/cowork/measurement_design_ch5/portion3_third_reader_findings_answers_2026_12_13.md`; all 17 upheld. The
corrections were written by the session started 07:50 on 2026-12-13 (`claude-opus-5-5`), each as its answer gives it,
after the reads the answers owed: `FRAMEWORK.md` §8.7 (lines 1021 to 1062), M-S38 (a), M-S56 whole, and the first
answers file at findings 6, 8, 9 and 10; it also read M-S20's defense (lines 964 to 970) and M-S51 (b) (lines 3843 to
3847). *Former wording of the list, kept:* "`FRAMEWORK.md` §8.7 (lines 1021 to 1062), M-S38 (a), M-S56 whole, and the
first answers file at findings 6, 8 and 9."
- **Finding 1:** M-S52 (e) and its premise: the direct check compares the two implementations; a disagreement is read
  at the score's notated time signature and bar lines; the tool is established without L1's output [reading].
- **Finding 2:** M-S52 (e) names the departure from #6 (two implementations of S-35's rule), its reason (convention 1
  (iii)), and the way that keeps one implementation; §8.7 was read and does not lift the departure, since it reads #6
  for methods of inference behind the one entry, which the measurement tool is not; the defense's *(#6)* is bounded to
  the definition. Choice (2) below gains the point.
- **Finding 3:** M-S59 (b) states the banner's test as M-S51 (b) read it [reading], *"in M-S11's unit"* kept as a
  description only. *Checked value by value* that the set of stop values is unchanged: of M-S53, the boundary ratio
  compares totals and the two overlaps compare distributions, so none grades agreement at a place or over a duration,
  and the bar-count share does (the count per bar); of M-S55, the table, the calibration gap, the direction, the log
  score and the share of (d) grade masses, not the published value's agreement; of M-S56, the two means of (c) are
  masses; of M-S57, the agreement at coverage meets the test, the means of (c) are masses and rival recall does not
  meet it; of M-S58, the matched shares meet it but are cells of a table, which the banner says stop nothing, and the
  values of (h) are counts; the values of M-S59 (c) are these same values formed on the pairs, a ceiling and not the
  analysis's figure. So the stop values are, as before, the bar-count share and the agreement at each declared
  coverage.
- **Finding 4:** M-S52 (d) way (A) gains its edge rule: the edges of a no-harmony label are ground-truth boundaries of a
  class of its own, *no harmony*, and the duration and the analysis's boundaries over the stretch are published
  [reading]; M-S52 (a) points to it. Choice (4) below carries (A) with this rule.
- **Finding 5:** M-S58 (h): the boundary ratio published again over the counted bars; the edges of the counted duration
  that begin a counted bar added to the exclusions present on the analysis's side only, their number published; the
  ratio formed with M-S52's count; *"included in it"* narrowed to the count of all boundaries for M-S52 (c)'s
  boundaries [reading].
- **Finding 6:** M-S54 (a)'s label says what L2-S36's defense, the tie order beside L2-S43 and the entry beside L2-S35
  each say. The premise's first sentence, *"A whole reading's spans cover the music it is scored over once"*, added by
  the second correction beyond answer 6 of the second reader, is consistent with it and is named here (finding 17).
- **Finding 7:** M-S58 (a): L3-S35's statement attaches the remainder to the marginal, the record beside it and L3-S34
  can be read as covering both masses; OQ-M26 (1) asks which holds.
- **Finding 8:** M-S59 (d) bounded to the DCML annotations and the formats not searched; M-S56 (d)'s *"not formed"*
  stated as the statement's rule with the bounded premise as its present reason.
- **Finding 9:** M-S56's premise read per axis, as its (c) reads M-S15 (a).
- **Finding 10:** M-S58 (i), an uncertainty range for each value of (b), (c) and (h) [reading]; M-S56 read whole: it
  has no item on uncertainty and gives no reason for none, so (c)'s two means are given a range in the same way
  [reading: #24]; OQ-M23's sentence on M-S58 goes, and the list there gains M-S56 (c)'s means and M-S58's values.
- **Finding 11:** M-S59 (c): the piece with no logarithm published apart and in the summed ratio; the piece where
  neither side has a boundary; neither enters M-S38 (a)'s paired differences, checked at M-S38 (a); M-S52 (a), a label
  the measurement cannot read treated as a passage left out [reading].
- **Finding 12:** M-S53 (c), a stretch cut by an edge of the counted duration other than a piece's start or end.
- **Finding 13:** M-S54 (d), the elaborations' table formed over the duration of the analysis's marked tones, each
  marked spelled pitch apart [reading; §0's precision read].
- **Finding 14:** M-S54 (d), the continuo-grain figure: neither statement states its mass; L3-S32's defense forms L3's
  masses in two ways and the figure rests on neither.
- **Finding 15:** §C5.19's census sentence bounded to the two ways checked, with the ways not searched named.
- **Finding 16:** the count below, after the first answers file was read at findings 6, 8, 9 and 10.
- **Finding 17:** §C5.19's list of what the second correction changed completed; the banner and §C5.19's status say
  *"answered, and corrected where upheld"*; M-S59 (b)'s label as wide as OQ-M23; each bare *withheld mass* names its
  figure (M-S54 (c) and falsifier, M-S57 (d), premise and falsifier); M-S54's premise named under finding 6 above.

Beyond the answers, the session started 07:50 added: in M-S52 (e) and its premise, that an agreement of the two
implementations does not show that neither misreads, since both may share a misreading (from answer 1's own account of
what holds); in M-S52's defense, *(#6, as far as the definition goes; …)*, so that it no longer reads as if #6 were met;
in M-S52 (a), the pointer to (A) for the edges of a no-harmony stretch; in M-S54 (c), M-S57 (d) and the two falsifiers,
that both withheld figures are meant, as (c) already published both; in M-S58 (h), the three kinds of edge named; in
OQ-M23, the mean difference of (h) and the boundary ratio over the counted bars beside the two values answer 10 named;
in M-S59 (c), that a piece enters M-S38 (a)'s pairing only where both sides' logarithms are formed, and the number left
out is published, which covers the mixed case answer 11 did not name; in M-S56 (c), the range on the second mean,
where answer 10 named one mean; in M-S59 (b), M-S51 (b) checked at its lines;
§C5.19's sentence *"So none holds …"* narrowed with the census sentence; §C5.19's paragraph *What the third reader's
corrections changed*; and, as staleness fixes, the status lines of M-S52 to M-S59 and §C5.19's line on what is in git.

**Five choices the corrections leave for the ratification surface** (short form; the ways derived here change no
algorithm of the analysis; choice (2)'s other way would change what L1 publishes, and choices (1) and (4) bear, through
M-S20 (b), on which fitted weights are adopted): (1) whether the agreement at each declared coverage stops the adoption
of fitted weights, with OQ-M23 (M-S59 (b)), with two points: whether a fall stops the adoption of a fitted divisor as
well as of the weights (the banner's *fitted values*), and the cost that every declared coverage, axis, corpus and
class becomes a value that can stop a fit, so that one may fall by chance; (2) who computes the metric strength class
of the ground truth's boundaries, the measurement or L1 at any position the measurement asks for, the second being an
L1 change (M-S52 (e)), with the point that the way derived here has two implementations of S-35's rule, a named
departure from #6 for the reason of convention 1 (iii), and that L1's way is the one that keeps one implementation;
L1's way would take the ground truth's metric class from L1, which convention 1 (iii) as M-S52 (e) reads it, and
M-S52's falsifier, bar; it could be chosen only if the user rules that the convention does not reach a value read off
the score's notated meter by a fixed rule (whether (2) then remains a choice, or the record already settles it, is for
the surface sitting to judge); (3) whether Duc's fraction form is published beside the matched-event table (OQ-M25);
(4) whether a no-harmony stretch stays in the counted duration of the harmonic rhythm as M-S16 (a) treats it, its
edges then being ground-truth boundaries of the class *no harmony* (way (A) with its edge rule), or is left out as a
named departure (way (B)) (M-S52 (d)), with its cost: under (A), the analysis's changes of harmony over sounding
no-harmony music count against the boundary ratio, the bar-count share and both overlaps, for all boundaries and per
class, and the bar-count share is a value that can stop a fit (M-S59 (b)); this follows M-S16 (a)'s *"disagrees by
construction"*; the analysis carrying one chord through a sounding no-harmony stretch lacks the ground truth's
boundaries at its edges, in the values for all boundaries; at a no-harmony stretch's edges no change class is read on
the ground truth's side, and at the analysis's silent-span edges none on the analysis's side (M-S52 (b), under either
way), so where the analysis publishes a silent span over a no-harmony stretch and agrees (M-S16 (a)), those boundaries
agree in the values for all boundaries and per class, and a change of key or of chord across a no-harmony stretch is
counted per class on the analysis's side only, and across a silent span on the ground truth's side only; under (B)
the analysis's changes of harmony over the stretch count in no value of M-S53 or of M-S58 (h); (5) whether
the values of M-S53 formed on M-S34's pairs keep ratified M-S33 (c)'s asymmetry for a label the measurement cannot
read (and then a count-form of *"counted as disagreement"* is stated: for the bar-count share one exists, a bar
holding such a label counted as a bar where the two numbers of boundaries are not equal; for the boundary ratio and
the two overlaps none is stated), or adopt the symmetric rule of M-S52 (a), as M-S59 (c) now derives it, a named
departure from M-S33 (c), with its cost: on a paired piece the analysis's figure and the ceiling's then stand on
different counted durations, where under ratified M-S38 (a)'s pairing with M-S33 (c)'s asymmetry they stand on one,
and, for a compared-side label readable on some values only, differ in which boundaries and classes are counted
(M-S59 (c)); the remedy that would
remove the cost, the analysis's value on a paired piece formed over the ceiling's counted duration, the compared
side's unreadable stretches left out there too and their duration published, and the same classes, in the same bars,
not read in the analysis's value, is not adopted, since it decides part of this choice. OQ-M20, OQ-M21, OQ-M26 and OQ-M27 go to the same surface as questions for the user, with (iii) below.

**Weighed with the corrections** [reading]; added by the session started 20:56 on 2026-12-12, beyond the answers to the
first reader. (i) L2-S40's defense says that a marginal over labels at a moment would
merge a boundary rival and a label rival, and its falsifier forbids publishing such a merged mass. M-S54 (a)'s value
mass is a sum of that kind, formed by the measurement and not published by L2, so L2-S40's falsifier is not reached;
the value masses grade the values at a moment and not where boundaries stand, which M-S58 (h) grades (M-S54's
defense). (ii) L2-S42 publishes the withheld total mass per span, and a moment can lie under withheld span-rivals of
other extents than the principal span; M-S54 (c) forms the withheld mass at a moment from the published masses and
publishes L2-S42's figure beside it. (iii) The DCML tutorial's *Solution 2* asks that every side of the dash be a
fully valid reading, *"which is why the phrase annotations should be repeated"* [checked: the tutorial page, *Solution
2*, *Indeterminacy*, saved as `ch5-q5\sources\q5-dcml-standards-7b85a06-tutorial-detail.html`, read by the session
started 06:53 on 2026-12-13]. In the held tables, of the 4,353 label rows with an alternative label, 299 write a phrase
mark (`{`, `}` or a backslash) in the alternative; in 278 of them the main reading writes the same marks, and in 21
only the alternative writes one; in 2 the main reading writes a mark the alternative leaves out [checked:
`census_alternatives_checks.py`, its output `census_alternatives_checks_2026_12_13.txt`, item C]. So ratified M-S47 (c)'s clause that the
DCML reference's phrase marks *"carry no alternative"* is wider than the held tables. Its decision, positions graded
strictly against the named annotation's main reading, is not changed by it, and M-S58 grades on it (§C5.19). The count
and the clause go on the ratification surface; M-S47 is not edited here. *Ruled 2026-12-13, 13:15 (question 5, "B"):
the clause reworded and the count published, entered in M-S47 (c) by the edit list
`records/cowork/edit_lists/edit_list_measurement_design_chapter5_portion3_2026_12_13.md`.*

**Whether a third reader is needed.** The first correction (about 50 edits, 15 derived rules) drew 19 findings from
the second reader, seven of them at rules the first answers had derived: findings 1, 2, 5, 8 and 12; finding 11 at
M-S58 (a)'s phrase-event mass, the rule answer 9 derived [checked: the first answers file, finding 9]; and finding 18 at
the share now in M-S55 (d), the rule answer 10 derived. Findings 6 and 7 stand in the passages where answers 8 and 6
wrote their rules (M-S54 (a) and its premise; M-S59 (a)), but by the entries for them above they bear on other
sentences there, not on the rule (*no value on this axis*; the order of the map's fit) [checked: the first answers
file, findings 6, 8 and 10]. *Former wording of the count, kept:* "five of them (findings 1, 2, 5, 8 and 12) at rules the
first answers had derived". The second correction derives eight rules of the same kind (finding 2's edges, finding
6's declared publication, finding 8's elaborations and continuo-grain figure, finding 10's counted bars, finding 12's
direct check, finding 19's zero ratio, and M-S54 (a)'s premise that a whole reading's spans cover the music once) and
gives choice (4) its two ways. A third fresh reader is given only the passages the second correction changed, with
what they cite, before any ratification question is put [reading: derived rules carried seven of the second reader's
findings; the rest of the portion has now been read by two readers]. *Former wording of the number of rules, kept:*
"seven rules".

**Whether a fourth reader is needed** [reading]. Of the third reader's 17 findings, nine stand at rules the second
correction derived: finding 1 (the direct check), 2 (the definition one and the implementations two), 4 (the edges
rule, read under way (A)), 5 (the counted bars), 6 (M-S54 (a)'s premise), 11 (the zero ratio), 12 (the edges rule, its
consequence for M-S53 (c)), 13 (the elaborations) and 14 (the continuo-grain figure). *Former wording of the count,
kept:* "six stand at rules the second correction derived: finding 1 (the direct check), 4 (way (A)), 5 (the counted
bars), 11 (the zero ratio), 13 (the elaborations) and 14 (the continuo-grain figure); seven, counting finding 6, which
stands at the label of M-S54 (a)'s rule that a whole reading's spans cover the music once." The third correction
derives seven rules of the same kind (findings 1, 3, 4, 5, 10, 11 and 13) and, beyond the answers, two more (the range
on M-S56 (c)'s second mean; M-S59 (c)'s pairing), and adds a point to
choices (2) and (4). By the same reasoning as before, the rules a correction derives are where the next reader's
findings stand, so a fourth fresh reader is given only the passages this correction changed, with what they cite,
before the ratification surface. The passages are those §C5.19's paragraph *What the third reader's corrections
changed* lists, besides the status lines of M-S52 to M-S59 and this section, most of them a sentence or two. *Former
wording, kept:* "The passages are 34 places". If the fourth reader's findings stand at wording only and at no derived
rule, the portion goes to the surface without a fifth reader; if one stands at a rule, that is weighed then.

**The fourth reader.** A subagent on `claude-opus-5-5`, reading by the Read tool only and asked the third reader's
five checks, returned 15 findings, recorded word for word in
`records/cowork/measurement_design_ch5/portion3_fourth_reader_findings_2026_12_13.md` (its line numbers refer to this
file at blob `3858b9a48c…`). Each was checked at its object by the session started 08:11 on 2026-12-13, the answers in
`records/cowork/measurement_design_ch5/portion3_fourth_reader_findings_answers_2026_12_13.md`; all 15 upheld, findings
7 and 9 in part (their [checked] labels are true by the record of the session started 07:50; the lists of reads above
were what was wrong). The corrections were written by the session started 08:28 on 2026-12-13 (`claude-opus-5-5`),
each as its answer gives it, after the read answer 2 owed: L3-S30, L3-S5 (iii), L2-S44 with the rulings beside it, and
L2's §0 *Boundary*. Their diff against blob `3858b9a48c…` is
`records/cowork/measurement_design_ch5/portion3_fourth_correction_diff_2026_12_13.diff`.
- **Finding 1:** M-S52 (a), a ground-truth label the measurement cannot read on some of its values or on all of them
  [reading]; M-S59 (c), on the pairs a label of either side treated by that rule in either orientation, a named
  departure from ratified M-S33 (c) [reading], and the sentence on orientations corrected; choice (5) below.
- **Finding 2:** M-S52 (d) way (A): the sixth class *no harmony*, the classes of the boundaries at a stretch's edges, a
  label start between two no-harmony labels not a boundary, no value formed for the class *no harmony*, what is
  published over the stretch [reading]; M-S52 (a), (b) and the falsifier point to it; choice (4) gains its cost. The
  read answer 2 owed was made: the analysis publishes no class *no harmony* (L3-S30's classes are the five), but it
  does publish a boundary at each edge of a span published as *silent*, with classes L3-S30 does not state; M-S52 (b)
  and (c) gain the rule for those boundaries [reading], and OQ-M27 records the question at L3-S30.
- **Finding 3:** M-S54 (d), the elaborations' table formed over the duration precision divides by, for M-S46 the
  analysis's pedal points, the outcome a ground-truth pedal point of M-S46 (a) [reading].
- **Finding 4:** M-S52 (e) and its premise: the direct check shows a disagreement at the analysis's boundary positions;
  at other label starts the tool's reading is shown only by its establishment; the establishment by an oracle
  cross-check or a derivation, a reproduce-check alone showing no misreading [reading].
- **Finding 5:** M-S52 (e) and choice (2): L1's way would take the ground truth's class from L1, which convention 1
  (iii) as M-S52 (e) reads it, and the falsifier, bar.
- **Finding 6:** M-S58 (i) gains (e)'s table [reading]; OQ-M23's list gains its calibration gap.
- **Finding 7, partly upheld:** M-S52 (e) states the three things #6 is applied to in this file; the list of the 07:50
  session's reads above gains M-S20's defense and M-S51 (b).
- **Finding 8:** M-S59's heading bounded to the annotations searched so far.
- **Finding 9, partly upheld:** both lists above name the first answers file at findings 6, 8, 9 and 10.
- **Finding 10:** the count of the third reader's findings at derived rules, nine, its former wording kept.
- **Finding 11:** the range on M-S56 (c)'s second mean named as beyond the answers, here and in the paragraph *Beyond
  the answers* above.
- **Finding 12:** the labels at the third reader's findings 7, 14 and 15 (M-S58 (a), M-S54 (d) and §C5.19's census
  sentence) are written as relayed, where the answers had [checked], since the correcting sitting (started 07:50) did
  not read those objects.
- **Finding 13:** M-S59 (b)'s sentence on M-S51 (b) and its labels.
- **Finding 14:** M-S53 (c), the old clause on a left-out stretch dropped.
- **Finding 15:** §C5.19's paragraph *What the third reader's corrections changed* names the paragraph on the second
  reader's corrections, the status lines of M-S52 to M-S59 and OQ-M26's heading; the count of 34 places replaced.

Beyond the answers, the session started 08:28 added: in M-S52 (b), the rule for the analysis's boundaries at a silent
span's edges, and in (c) the exception for them, both from the read answer 2 owed and both [reading]; OQ-M27; the
former wordings kept above; §C5.19's paragraph *What the fourth reader's corrections changed*; and, as staleness
fixes, the status lines of M-S52 to M-S59, §C5.19's status and its line on what is in git, and the chapter's banner.

**Whether a fifth reader is needed** [reading]. Of the fourth reader's 15 findings, five stand at rules the third
correction derived (findings 1, 2, 3, 4 and 6), and finding 5 at the surface wording of one; two of them conflict with
ratified statements (findings 1 and 5). The checking is therefore not out of proportion to the work. The fourth
correction derives rules at findings 1, 2, 3, 4 and 6, and one more beyond the answers (the silent spans' edges). So a
fifth fresh reader is given only the passages where the fourth correction derives a rule: M-S52 (a), (b) (its silent
spans), (c)'s exception, (d) (A), (e), its premise and its falsifier; M-S54 (d)'s elaborations; M-S58 (i); M-S59 (c)'s
sentence on orientations; OQ-M27; and choices (2), (4) and (5), with what they cite, and asked the five checks. The
corrections at wording only (findings 7 to 15) were checked by the correcting sitting against the answers file, not
by the fifth reader. If the fifth reader's findings stand at wording only, the portion goes to the surface; a finding
at a derived rule is weighed then.

**The fifth reader.** A subagent on `claude-opus-5-5`, reading by the Read tool only and asked the five checks (put in
the words of the headings of the fourth reader's report, since their prompt wording stands in no file found), returned
10 findings, recorded word for word in
`records/cowork/measurement_design_ch5/portion3_fifth_reader_findings_2026_12_13.md` (its line numbers refer to this
file at blob `aaa1ea26d0…`). Each was checked at its object by the session started 08:35 on 2026-12-13, the answers in
`records/cowork/measurement_design_ch5/portion3_fifth_reader_findings_answers_2026_12_13.md`; all 10 upheld, finding
8's second point and finding 10 in part. The corrections were written by the session started 08:49 on 2026-12-13
(`claude-opus-5-5`), each as its answer gives it, after the read answer 8 owed, M-S54 (a); it also read M-S16, M-S38
(a) and M-S58 (h). M-S13, which answer 5 did not read, was not read either. Their diff against blob `aaa1ea26d0…` is
`records/cowork/measurement_design_ch5/portion3_fifth_correction_diff_2026_12_13.diff`.
- **Finding 1:** M-S52 (d) way (A): at a boundary where a no-harmony stretch begins or ends, and at the analysis's
  boundary at a silent span's edge, no change class is read, on either side, as at augmented sixths; such boundaries
  counted in the values for all boundaries and their number published per side; what this gives up named; until
  OQ-M27 is answered; the comparison across the stretch dropped; the reason for forming no value of *no harmony*
  restated [reading]; M-S52 (b) points to it; OQ-M27 gains the point; choice (4)'s cost gains the silent, agreeing
  case. With no class read across the stretch, the question whether that grades the stretch as a neighbouring chord
  (M-S16's falsifier) no longer arises. One departure from the answer's words, named: the answer keeps the sentence on
  sounding no-harmony music for the analysis's boundaries at the stretch's edges too; since no class is read at an
  edge on either side, the text says instead that there a chord the analysis publishes in place of a silent span shows
  on the chord axes only (M-S16 (a)) [reading].
- **Finding 2:** M-S59 (c) states that under the symmetric rule the analysis's figure and the ceiling's stand on
  different counted durations, where under ratified M-S38 (a)'s pairing with M-S33 (c)'s asymmetry they stand on one
  [checked: M-S38 (a), lines 1922 to 1924]; choice
  (5) gains it as a cost, with the remedy, not adopted.
- **Finding 3:** M-S59 (c)'s reason narrowed (the boundary ratio and the two overlaps have no stated form of
  disagreement; the bar-count share has one), its second reason kept; choice (5)'s first way names the bar-count
  share's form.
- **Finding 4:** M-S52 (a), a label readable on some values only: such a label start is a boundary in the values for
  all boundaries only where a readable value differs, and an analysis boundary at that position is counted with its
  readable classes only, both numbers published; on the analysis's side the classes are not read at its boundaries at
  the same positions as the label's edges; the label's duration is published with its cause, and keeping it in the
  counted duration is named as this file's reading of M-S16 (d) for counts of boundaries [reading]. Point (iv) falls
  away after finding 1.
- **Finding 5:** choice (4)'s cost: the boundary ratio, the bar-count share and both overlaps, for all boundaries and
  per class; under (B), no value of M-S53 or of M-S58 (h); the silent, agreeing case added.
- **Finding 6:** M-S52 (a): a no-harmony label begins after a chord label or ends before one; an edge of the counted
  duration that coincides with a no-harmony stretch's edge is counted as (a) says, a boundary on neither side
  [reading].
- **Finding 7:** M-S52 (c)'s exception: a silent span's edge where the span on the other side is not silent [reading].
- **Finding 8, its second point in part:** M-S52 (b) and OQ-M27 cite the note carried beside L2-S44's Ruling 2, marked
  unsettled; OQ-M27 cites L3-S5 (iii) for *no root* and M-S54 (a), this file's reading, for *no quality or inversion*,
  checked at M-S54 (a) by the correcting sitting, where the answer had it relayed.
- **Finding 9:** M-S52 (e): the oracle cross-check against S-35's class read by hand off the score's notated time
  signatures and bar lines at declared positions.
- **Finding 10, in part:** §C5.19's paragraph *What the fourth reader's corrections changed* names §C5.19's line on what
  is in git and its paragraph *What the third reader's corrections changed*.

Beyond the answers, the session started 08:49 added: in M-S52 (a), that an analysis boundary at a partly readable
label's edge enters the values for all boundaries only where it carries a readable class, which answer 4's *"with its
readable classes only"* implies [reading]; in M-S52 (b), finding 7's condition (the span on the other side not silent)
carried into the rule it qualifies, so that (b) and (c) agree; in M-S52 (b), finding 1's rule scoped to way (A), as
answer 1 scopes it, the fourth correction's rule standing under way (B); in M-S58 (h), a fourth thing present on the
analysis's side only, its per-class boundary mass at the boundaries where way (A) reads no class [reading]; the
departure from answer 1's words named above; §C5.19's paragraph *What the fifth reader's corrections changed*; and, as
staleness fixes, the status lines of M-S52 to M-S59, §C5.19's status and its line on what is in git, the chapter's
banner, and the file's banner, whose clause on the third portion still read *"not yet checked by a fresh reader"* (its
former wording kept).

**Whether a sixth reader is needed** [reading]. Of the fifth reader's 10 findings, six stand at rules the fourth
correction derived (findings 1, 2, 3, 4, 7 and 9), and finding 6 has a gap in completeness at one. The findings at
derived rules were 9 for the third reader, 5 for the fourth and 6 for the fifth, so they did not fall between the last
two rounds; but three of the six (4, 7 and 9), with finding 6's gap, complete rules at edge cases (the answers file
counts four, finding 6 among them, which is not one of the six), and the two of substance (1; 2 with 3)
are corrected mostly by narrowing (no class read at no-harmony and silent edges) and by naming costs on the surface.
Finding 1 would have put a by-construction error into a value that can stop a fit (the per-class bar-count share,
M-S59 (b)), so this round's checking was worth its cost (#10 (a)). So a sixth fresh reader is given only the passages
where the fifth correction derives a rule: M-S52 (a)'s rule for a label readable on some values only and its sentence
on an edge of the counted duration at a no-harmony stretch's edge, (b)'s silent spans, (c)'s exception, (d) (A) and
(e)'s establishment; M-S58 (h)'s fourth thing; M-S59 (c) with choice (5); choice (4); and OQ-M27, with what they cite,
and asked the five checks. The corrections at wording only (findings 8 and 10) were checked by the correcting sitting
against the answers file, not by the sixth reader. If the sixth reader's findings stand at wording only, the portion
goes to the surface; a finding at a derived rule is weighed then.

**The sixth reader.** A subagent on `claude-opus-5-5`, reading by the Read tool only and asked the five checks in the
words of the headings of the fourth reader's report, returned 12 findings, recorded word for word in
`records/cowork/measurement_design_ch5/portion3_sixth_reader_findings_2026_12_13.md` (its line numbers refer to this
file at blob `61dde553cf…`). Two line ranges in its brief were wrong, one estimated and not read, one miscounted; both
are recorded in that file's header. Each finding was checked at its object by the session started 08:58 on
2026-12-13, the answers in `records/cowork/measurement_design_ch5/portion3_sixth_reader_findings_answers_2026_12_13.md`;
all 12 upheld, finding 11's third point in part (the banner's chain did not run backwards: its second former wording
is the second portion's clause, which stood there at commit `7a50bc0c57`, before the third portion was written). The
corrections were written by the session started 09:13 on 2026-12-13 (`claude-opus-5-5`), each as its answer gives it,
after reading the objects its edits rest on: §0's row for terms of `FRAMEWORK.md` and the L0/L1 specification, M-S16,
M-S20's defense, M-S33 (c), M-S38 (a), M-S47 (c), M-S51 (b), and the passages of the third portion it changes. M-S25
(c), which answer 2 cites, was not read, and no edit rests on it; M-S13 and M-S54 (a) were not read either. Their diff
against blob `61dde553cf…` is `records/cowork/measurement_design_ch5/portion3_sixth_correction_diff_2026_12_13.diff`.
- **Finding 1:** M-S52 (d) (A): a chord the analysis publishes over the stretch instead of a silent span shows on the
  chord axes and, where the analysis has no boundary at an edge of the stretch, in the values for all boundaries as a
  boundary it lacks [reading]; choice (4)'s cost gains that case.
- **Finding 2:** M-S52 (b) and (d) (A): each side's withholding confined to its own side. At a no-harmony stretch's
  edges the five classes are not read on the ground truth's side and the analysis's are kept; at the analysis's
  boundaries at a silent span's edges no class is read on the analysis's side, and a ground-truth boundary in the same
  bar keeps its classes; the three cases (a silent span over the stretch, a silent span where the annotation carries a
  chord, a chord change at the stretch's edge) and what (A) gives up are restated [reading]; choice (4)'s cost restated.
  The rule this removes ran against ratified M-S16 (d)'s asymmetry; the correction removes it, and does not keep it as
  a named departure.
- **Finding 3:** M-S52 (b): the analysis-side rule holds under both ways and replaces way (B)'s clause (classes by those
  L3-S30 publishes, their number published per class) [reading]; OQ-M27 restated; choice (4) gives (B) no cost for it.
- **Finding 4:** M-S52 (a): the fifth reader's wider form taken, the analysis's boundaries in the bars that hold a
  partly readable label's edges read with the label's readable classes only, the reason given as M-S53 (e)'s grain;
  the cost named and the number of such bars published [reading].
- **Finding 5:** M-S59 (c) and choice (5): the partly readable case added to the cost and to the remedy; the remedy
  stays not adopted.
- **Finding 6:** M-S58 (h): "these things" without a number; the partly readable label added; the silent-span edges
  restated for both ways; the ground truth's count without exclusions names M-S52 (a)'s, (b)'s, (c)'s and (d) (A)'s.
- **Finding 7:** the condition *where the span on the other side is not silent* stated in M-S52 (b), which (d) (A) and
  M-S58 (h) point to and repeat.
- **Finding 8:** M-S52 (a): *a label start at either of the label's edges*; what is published named (the label starts
  left out of the values for all boundaries, and the analysis's boundaries counted there with the readable classes
  only).
- **Finding 9:** the line citations into this file in §C5.19 to §C5.24 that a search of that range for *line* or
  *lines* followed by a number found, each checked at its object and fixed: §0's row (now
  171), M-S51 (b) (now 3843 to 3847, in two places), M-S47 (c)'s range (now 3537), M-S33 (c) (now 1804 to 1807), M-S38
  (a) (now 1922 to 1924, in two places) and M-S20's defense (now 964 to 970). Line citations in the ratified chapters
  are not touched; whether they are stale is not established here.
- **Finding 10:** M-S52 (d) (A): the analysis's boundaries over the stretch published *per class as each is read*.
- **Finding 11:** choice (4)'s *they* replaced by *the analysis's changes of harmony over the stretch*; *on either side
  of the comparison* written where the two sides of the comparison are meant, in the passages this correction rewrote;
  the banner's second label reads *Former wording of the clause on the second portion, kept*.
- **Finding 12:** two departures of the fifth correction from its answers' words, named here. At the fifth reader's
  finding 6, M-S52 (a) and the list above say *a boundary on neither side* where answer 6 said *an edge on neither
  side*; the text's form is kept. At its finding 4, the answer's clause was replaced by the answer's reason for not
  taking the wider form; that reason falls away with finding 4's correction above.

Beyond the answers, the session started 09:13 added: in M-S52 (d) (A), *in the bars that hold the stretch's edges*
where answer 2 wrote *in the stretch's bars*, which could be read as any bar of the stretch; in M-S52 (b), that the
withholding does not reach a ground-truth boundary *in the same bar*, the bar being M-S53's grain, and that (b)'s rule
is the one for an analysis boundary at a silent span's edge wherever this file names one; in M-S58 (h), the second part
of the partly readable thing, the mass of the analysis's boundaries in such a bar that carry only the classes not read
there, in the count of all boundaries (the sixth reader's finding 6 names it; answer 6 did not carry it) [reading];
OQ-M27's line on which correction restated its point; §C5.19's paragraph *What the sixth reader's corrections
changed*; and, as staleness fixes, the status lines of M-S52 to M-S59, §C5.19's status and its line on what is in git,
the chapter's banner and the file's banner. The two banners were edited without changing their number of lines, so
that the line citations fixed under finding 9 stay true.

**Whether a seventh reader is needed** [reading]. Of the sixth reader's 12 findings, seven stand at derived rules
(findings 1 to 7), most of them at rules the fifth correction itself wrote (1, 2, 4, 5, 6 and 7). The findings at
derived rules were 9, 5, 6 and 7 over the last four rounds: they are not falling, and each correction has made new edge
cases about as fast as it closed old ones. Two of this round's carried real weight: finding 1 (a value that can stop a
fit, the bar-count share, would have differed by construction while the text called the analysis's figure unaffected)
and finding 2 (a rule under which the analysis's output could thin the per-class values it is graded on, against
ratified M-S16 (d)'s asymmetry). So this round's checking was worth its cost (#10 (a)). The sixth correction is chosen
to narrow rules rather than add them: finding 2's makes each side's withholding its own side's only, which drops the
matching by position at no-harmony and silent edges (findings 2, 3 and 12), and finding 4's replaces matching by
position with the bar M-S53 already grades at; it still changes rules at findings 1 to 6. The corrections at wording
only (findings 8 to 12) were checked by the correcting sitting against the answers file. By the rule of the paragraph
above on the sixth reader, a finding at a derived rule is weighed, so the portion does not go straight to the surface.
Two ways remain: (1) a seventh fresh reader given only the passages the sixth correction changes at a rule (M-S52
(a)'s rule for a partly readable label, (b)'s silent spans, (d) (A); M-S58 (h); M-S59 (c) with choice (5); choice (4);
OQ-M27), with what they cite, and asked the five checks; or (2) the portion to the ratification surface with the sixth
correction checked by the correcting sitting only. Whether a seventh round is worth its cost when the counts are not
falling is a question about the checking process itself; it is left to the user and not decided here. *The user
ruled (2), 2026-12-13, 09:21 (`records/cowork/rulings/cowork_rulings_log.md`): no seventh reader; the portion goes to
the ratification surface.* *The surface was ruled 2026-12-13, 13:15 (the same log): question 1 "A2", questions 2
to 5 "B", question 6 "A", the portion ratified; the rulings entered by the edit list
`records/cowork/edit_lists/edit_list_measurement_design_chapter5_portion3_2026_12_13.md`.*
