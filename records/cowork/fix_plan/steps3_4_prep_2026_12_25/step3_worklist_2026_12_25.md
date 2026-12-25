# Step 3 of 12, "an honest yardstick": the consolidated worklist (25 December 2026)

For the thread that writes the run instructions. It merges the readers J to O with their second readers; where they disagreed, the source was opened again. Code: `/tmp/ms`, commit `a8d1e704`. Plan: `/tmp/plan.md` (step 3 = lines 133-150).
Short names: **MD** = `cowork_derived_specification_measurement_design_2026_12_09.md`; **L2** = `cowork_derived_specification_l2_2026_10_10.md`; **log** = `/tmp/rulings_log.md`; **policy** = `docs/rules/gate_and_preset_policy.md`; **a8** = `tools/a8_rebaseline_measure.py`; **JE** = `tools/joint_estimator`. "From the record" means nobody measured it again today.

---

# 0. Summary in plain musical language

Step 3 does not make the analysis better. It makes the measuring honest, so that later steps can be judged. Five things are wrong with the yardstick today:

1. **It gives credit for half answers.** Of the 72.5 % of numerals called right on the chorales, 19 points are half right. The other 53.5 points are not safe either: V in C major counts as equal to V in C minor. A label must count as right only when key, borrowed key, degree, chord type and inversion all agree, and each part also gets its own figure.
2. **It overlooks what we leave unanswered.** Pieces for which the program gives no analysis at all (52 of 586 classical movements, from the record) are left out of the average. So are rests that a human has labeled.
3. **It misreads some human labels.** An Italian sixth is read as a tonic chord. A German or French sixth disappears, and the chord before it is stretched over it. A "no chord" label is treated the same way.
4. **It uses music that has already been studied.** Some music must be put away unseen, whole works at a time.
5. **It asks which notes were struck, not which are sounding,** when it decides whether a wrong root counts in the hard stop.

**What will happen to the figures.** The chorale numeral figure falls from 72.5 to about 53 %. The root falls by about 0.4 points. The home-key figure disappears, because no human wrote one. The hard stop's total falls by some 4 to 5 %. In the classical collections the root falls more, because empty movements now count as wrong. None of this means that the analysis got worse.

**What we learned from our own trial.** On chorales it had not learned from, the program is about half a point worse on roots and equal on the local key. Without the major/minor mark in the file, the total of wrong roots is unchanged and the local key loses 0.2 to 0.4 points. So the chorale figure is not much flattered by either. The doubt is how far chorales say anything about other music.

**How the rebuild will be judged** is settled in part 7. In short: by direction while it is built, by the wide "no fall beyond uncertainty" rule when new values are chosen, and by "no more wrong-root time on the chorales" when it lands. The July adoption rule (D-273) offers no way around the last one.

---

# 1. Corrections to the plan's text of step 3

## 1a. The order
The plan's items stand in an order that would measure several things twice. The right order is:

1. **Division of the music first** (item 1), before any table per collection is made and before anyone reads more wrong passages.
2. **The label reader and its check** (parts of items 4 and 8) before the re-baseline.
3. **The common time grid** (part of item 4) before empty movements can count as failures (item 3). Today's grader cannot do it.
4. **One re-baseline** (item 4), with every change to the ruler inside it. The ruler moves once.
5. **Then the published tables** (item 3): held-out chorales, hidden mark, classical collections.
6. **Then the ceiling** (item 5), graded in the same form as the program, and the text on judging (item 7) with figures.

The analyses for item 3 may be *run* at any time and kept. Only their *grading* waits, and that takes seconds.

**J against K on the five chorale groups.** J wants them redone before the regrading, because related chorales lie on both sides. K keeps them. K is right for step 3: the five committed sets of values were learned with the committed groups, so no other groups can be used without learning again. The leak is reported beside the figure. The new groups are used from step 7.

## 1b. Line by line
| Plan line | It says | What is true | Source |
|---|---|---|---|
| 134 | the closed part is cut from the 586 graded movements | 24 of the 40 DCML collections (551 movements at today's commits) have been marked "held-out" since July and are fresher. They were graded in total with the old analysis, and their notes were used in a study of voice-leading styles | `tools/score_census_registry.json`; `records/cc/reports/cc_vl_idiom_discovery_report.md:49-52, 153-163` |
| 134 | "opened only at milestones" | a test piece is graded **once**, and no choice is made on it. Each milestone needs its own closed part | M-S19 (b), MD:894-937, log:329-344 |
| 134-135 | says nothing on the chorales | they stay in use, all of them (part 3) | D-270; plan:211; log 22 Dec 17:28 Q5 (b) |
| 134 | no part for scaling the shares | step 7.5 needs music used neither for learning the weights nor for evaluation | L2:1774-1778 |
| 137 | grade the chorales "with today's grader" | grade after the re-baseline, or everything is graded twice | L sec. 5 |
| 137 | "once with the tag hidden" | one run cannot answer it. Without the mark the program also loses the key signature, so a second row with a signature table is needed | JE `tables_*.json`, table 5; part 4 |
| 138 | "empty movements counted as failures" | true for root, bass, numeral and whole label. For the key the time is left out of the share and published beside it. Today's grader cannot do it | M-S17, MD:830; a8:240, 414-416; `compare_rn.py:957` |
| 139 | "exact numerals apart from half-right ones" | the ruling asks for the whole label by value (local key, applied target, degree, quality, inversion) and a share for each part. Today's "exact" compares text and never looks at the key | M-S23, M-S24 (MD:1156, 1203), M-S41; log 22 Dec 17:28 |
| 139-140 | "the preset buttons are asked about separately" | answered on 25 December: the whole choice leaves the preferences in step 1 | log, 25 Dec 12:16-12:26, item 5 |
| 140-141 | "the no-chord labels" | they exist only in the Beethoven quartets: 99 rows, 501 quarter notes, 97 % of it over sounding notes | L 2.8, second reader's own count |
| 140-141 | "German and French sixths" | also Italian ones, read as the tonic. And there is no channel at all for "I could not read this" | `dcml_parser.py:577, 645-656` |
| 141 | struck against sounding notes "is still open" | the meaning is fixed ("pitch classes sounding"). It is a fault. Still owed: the check of the new instrument, the figure, the policy text and his yes to the new reference | `surface_run6_rulings_2026_12_22.md`, Q4; policy block (B), guardrail (1); OPEN_ITEMS.md:320 |
| 142 | "measure the ceiling, starting with music we hold" | the design is ruled (three groups, fixed roles). Only the building is owed. The chorale pair is agreement between two traditions and is not a ceiling | M-S31 to M-S39; log 11 Dec 11:30, 12:38 |
| 144-145 | the stop rule is dated 11 December 17:40; its list includes chords per bar and "certainty only reported" | ruled 9 December 17:25 (M-S20 (b)), widened 11 December 17:40 and 21:08, narrowed 13 December 13:15, which is where chords per bar and certainty come from. The list also lacks key changes, both boundary shares, each part of the label, the strict value, phrase ends, cadence places and sections | MD:944-1006, 2167-2176, 3605, 4545; log |
| 145 | "the figures from points 2 and 3" | only from point 3. Point 2 is the search for free music | plan:136-138 |
| 144-145 | D-603 and the hard stop appear as rivals | they govern different moments (part 7) | part 7 |
| 145 | "the effect of removing the tag" is open | that the mark goes is decided. Only the hard stop's reference is open, and only if the figures show a problem | L2-S17, L2:733-775 |
| 147 | the label-reader check stands among diagnosis material | it belongs at the front | O (d) |
| 147 | "15 constructed passages" | at least some are excerpts from real pieces, and the tests were never run | `algorithms_for_step5_2026_12_25.md:3898` |
| 147 | BPSD as new annotated music | it brings no new analyses, by its own page (v2; v3 was not seen) | O (c), group 5 |
| 148 | "with added octaves … must give the same analysis" | true only above the bass, or for the bass itself an octave lower. On 10 October Vincent chose a robustness check, and an outright rule of sameness was declined. So a change is a *finding* (that wording is marked "not ruled"), and a remedy needs its own ruling | `cowork_rulings_2026_10_10_l2_tail_scope_and_single_rows_sitting.md:131-170` |
| 148 | "halved or doubled note values" | only if the time signature changes with them | S-34, S-35 |
| 148 | "only transposition was listed (OI-243)" | octaves were also listed and measured (OI-277). Missing and worse today: tied notes and an added drum staff | N sec. 4 |
| 150 | the table shows "exact numeral, chord changes" | whole label, each part of it, key changes found and missed, both boundary shares, chords per bar, unanswered time, intervals, mean over pieces | M-S11 to M-S53; plan:401 |
| 397 (M025) | the mark is not removed before the signature has its own weight | right, and it also means that files without the mark get no help from the signature today | JE `tables_*.json` |

The plan's end-of-run check in plan section 14 (line 409: "the other collections the gate reads") must read only the open part.

---

# 2. Work items, in order

"Direction" means which way the published figures will move. Nothing in 3-01 to 3-15 needs newly learned values, and nothing in 3-01 to 3-14 changes the analysis. All ruler changes (3-03 to 3-13) are separate commits on one branch, measured once together and once per commit, shown to Vincent, and merged after his yes.

### 3-01. The division of the music
- **Why.** Later figures are only honest on music nobody used for a choice.
- **Required.** M-S19 (9 December 17:25; MD:894-937); D-270; D-292; the census rule "held-out never tuned against".
- **Today.** Five lists that do not agree: `tools/score_census_registry.json` (`split`, read by no grader), `JE/fold_assignment.json`, `tools/stage5_split_registry.json`, `compare_l6_oracle.py:211-218`, `compare_rn.py:102-113`.
- **Change.** One committed file `tools/music_division.csv`, one generator, one reader function `part_of(collection, movement)`, made by the rule in part 3. The other lists give way, except `fold_assignment.json`: it stays as the record of what the present values were learned on, until step 7. Its other readers (`probe_decoder.py`, `fit_run.py`, `search_run.py`, the `gen_*` scripts) change then.
- **Proof.** Every work and every group of the same music has one part. A planted split of a work makes the test fail. bwv274 and bwv62.6 are found as the same music by content. Two runs give the same bytes.
- **Direction.** None. **Depends on** nothing. **Beside:** everything.

### 3-02. No tool opens closed music by accident
- **Why.** `run_dlc_baseline.py` runs open and held-out collections alike (with `--all-new`, the 30 beyond the first ten). Since run 12 the batch tool uses the present analysis by default, so one ordinary run would grade it on the closed music.
- **Required.** M-S19 (b): graded once.
- **Today.** No grader or runner asks (`tools/run_dlc_baseline.py`; `tools/dcml_joint_grade.py`, `run_whole`).
- **Change.** Every grader and runner reads the division and refuses closed music unless given the part and the id of a recorded decision; the opening is logged; a second opening for a published value is refused. For closed music only totals per collection are printed, never passages or lines per piece.
- **Proof.** A folder with one closed movement and no permission gives an error and no figure. A learning run given a closed piece stops before counting.
- **Direction.** None. **Depends on** 3-01. **Beside** 3-05 to 3-08. *Until it lands, nobody runs `run_dlc_baseline.py --all-new`.*

### 3-03. Rewrite the gate's policy text first
- **Required.** The order is itself ruled: blocks (A) and (B) are rewritten before the code (log, 22 December 17:28, Q3 and Q4).
- **Today.** Block (A) still asks for both keys, leaves declined keys out and names three presets (policy:172-196, 256-275). Class (a) lists only symmetric chords (policy:445-465).
- **Change.** Home key "not covered" on When in Rome files. The five counting conventions C1 to C5. Class (a) extended to silence, and defined by the notes sounding in the graded stretch. The numeral column in M-S24's form. Intervals. One corpus. Plus a paragraph on the moments of judging (part 7). One distinction must be written out: a key we wrote but the grader cannot read is a *disagreement* (C3); a key deliberately not given is *left out, with its time published* (M-S17). This fits both rulings together; it is a reading, and no figure depends on it today.
- **Direction.** None. **Depends on** nothing. **Before** 3-04 to 3-13.

### 3-04. Presets and Jazz out of the gate
- **Required.** 24 December 20:08-20:11 and 25 December 00:41 (log).
- **Today.** Three identical result sets (`a8:77`; `wir_placement_check.py:88`; `wir_placement_dump.py:41`; `c1_reliability.py:65`; `adoption_measure.py:71`; `mode_grading_adjudication_probe.py:89`).
- **Change.** One corpus folder, one result block, no `--preset`. The musical ideas behind the Jazz values are written down first; scores labelled jazz stay, without the label. The old reference is converted once by script, because `robust_stop_diff.py` wants both sides in one form.
- **Proof.** The one block equals each of the old three, value by value.
- **Direction.** None. **Depends on** step 1's deletions and 3-03. **Alone:** before the other ruler changes, or every comparison becomes unreadable.

### 3-05. The label reader
- **Why.** What cannot be read today vanishes, and the chord before it is stretched over the hole.
- **Required.** M-S3, M-S5, M-S16, M-S23 to M-S26, M-S28 (f), M-S45, M-S46 (MD); OI-411, OI-412, OI-415.
- **Today.** `tools/dcml_parser.py`: the RomanText reader 571-581, 645-656, 686-785; the table reader 302-405.
- **Change.**
  1. Every token on a RomanText bar line is a label, a mark on a closed list, or an "unread" stretch with its text and cause. An unread stretch ends the label before it.
  2. `It`, `Ger` and `Fr` become the class "augmented sixth", without a root, with figure and target kept. The same class for these chords in the DCML tables.
  3. `@none` rows (when the numeral really says so, not merely an empty phrase-mark row) and `NC` become "no harmony".
  4. No invented home key on RomanText files: `global_key` is empty. This also ends the slip at 760-762, where a second key in the same first bar line is taken (chorale 175).
  5. Key names with two flats or sharps are read. An unreadable key makes the labels after it "key unread".
  6. The target `N` (as in `V7/N`) is understood; brackets after a target are kept; `#vii` in a *major* key or major target is read as DCML's own tool reads it (31 labels).
  7. Kept instead of dropped: DCML's alternative labels, the first reading at a pivot, `(64)`, marked suspensions and added notes, pedal spans.
  8. Mistyped beats such as `b1.66.5` are reported. Today such a label *replaces* the one on the previous beat.
  9. Copied bars (`m3-4 = m1-2`), endings (`m77a`) and `:||:` are read. This is needed for the ceiling and for new When in Rome music, not for the 316 chorales.
  10. A chorale's unreadable score raises an error instead of hashing empty bytes (`a8:473-476`, OI-413).
- **Do not disturb.** `JE/normalize.py` and `gen_count_inventory.py` read labels through `compare_rn`. Their results must stay the same until step 7, or the difference is added to the declared gap OI-422.
- **Proof.** In C major: `IV b2 Ger65 b3 V` gives three labels, the middle one without root. `V7/N` has root A♭. `It6/ii` keeps its target. `#viio7/V` in C minor has root F♯. `Bbb: I` has root A by sounding pitch. `m1 C: I b3 a: V` gives no home key. `I b1.66.5 V` reports one unread place and keeps the I. A pinned count of unread tokens over the graded chorales (today three: `Ger6/5` in bwv272, `Fr4/3` in bwv434, `:||:` in bwv328).
- **Direction.** Chorales: almost none, four labels; the home-key figure disappears. Quartets: up to about 1 point lower on chords, because our program always gives a chord over sounding music. Classical: 633 augmented sixths (0.7 % of the time) leave the root share.
- **Depends on** 3-03. **Beside** 3-01, 3-02, 3-07, 3-08.

### 3-06. Check our label reader against second readers
- **Required.** Plan:147 ("before anything is learned or graded"), SR-45; principle #19.
- **Today.** Only the *positions* of labels are checked (`wir_placement_check.py`). Our trial today: against music21, 1,645 files and 247,645 labels, all differences explained by the faults in 3-05; against DCML's own root column, 112,531 labels, 31 differences, all of one kind.
- **Change.** `tools/label_reader_check.py`: root, bass, notes and key, against music21 for RomanText and against the tables' own columns for DCML. It fails on any difference that is not on a short list with a reason. A third check asks whether the root really sounds there. Agreement with music21 on the sixth and seventh degrees in minor proves only consistency, because we copied that rule.
- **Direction.** None. **Depends on** 3-05. **Beside** 3-09.

### 3-07. One reader of the score's notes for the graders
- **Why.** The hard stop must know which notes sound, and where it is silent.
- **Required.** Class (a) and (b) by the notes sounding (surface of 22 December, Q4; policy block (B)); OI-420.
- **Today.** `a8:135-147` tests the notes *struck* in *our* stretch. Two near-copies read scores: `wir_placement_check.py:412-490` and `dcml_parser.py:1434`. They differ: the second leaves out tied continuations and has no note ends.
- **Change.** One reader in `dcml_parser.py` that keeps both kinds of fact. `cell_class` uses every pitched note sounding in the graded stretch, from the score and never from our output. Silence is class (a) **only** where the reader positively shows that nothing sounds; a failed or shortened reading stops the run.
- **Proof.** B D F struck over an A♭ held from the bar before: class (a), today (b). B D F A♭ struck together: (a). C E G over a held B♭: (b). Rest: (a). Before use, a check of the instrument: compare the class with the human chord type on the graded chorales and publish how often they disagree, since a passing note also "sounds" (class (b) is then the strict side).
- **Direction.** Hard stop about 4 to 5 % lower (run 6: 1,009,320 to 962,880 ticks; not measured on today's 1,007,640).
- **Depends on** 3-03. **Beside** 3-05 (same file, other functions: own worktree), 3-08.

### 3-08. One module for uncertainty
- **Required.** M-S18 (MD:859-892); log 22 December 17:28 Q5 (b).
- **Today.** Three copies, all resampling chorales, not works: `wir_placement_check.py:1226`, `JE/fit_run.py:117`, `JE/adoption_measure_b.py:222`. None in a8 or in the DCML grader.
- **Change.** One module: works drawn with replacement, 2,000 draws, fixed seed, paired for two versions, per collection. The three copies go. A collection that is one work gets no interval and says so.
- **Proof.** Two works, one with ten movements all right and one with a single movement all wrong, equal lengths: only 0, 91 and 100 % can occur. Two equal versions: difference 0, interval [0, 0]. First reproduce run 6's [85.98, 87.22] on chorales, then switch to works.
- **Direction.** No value moves. **Depends on** 3-01 (works). **Beside** 3-05, 3-07.

### 3-09. Compare labels by value, part by part
- **Required.** M-S14, M-S23, M-S24, M-S25, M-S27, M-S40, M-S41 (MD).
- **Today.** `compare_rn.classify_pair` (653-722) compares text; `a8:178` adds "exact" and "partial" together.
- **Change.** Each side's label becomes values: local key, target, degree, type, inversion, root, bass. One verdict per part; whole label (first five parts), chord share, type with sevenths reduced to triads, tonic alone, mode alone, the constant-key floor. The five old buckets go.
- **Read our side correctly.** Our numeral text writes `7` both for a dominant and for a major seventh, and drops the `7` when the bass is foreign to the chord. So our chord type is taken from the field `chordSymbol`, and the inversion from root, type and bass. When the bass is no chord note, the inversion counts as a disagreement and its time is published. `N` of ours has no inversion figure: take it from the bass, not as `N6` by default. No new output fields are needed for this (M thought they were).
- **Proof.** V in C major against V in C minor: root right, mode wrong, whole label wrong (today "exact"). Our `viio7` against DCML's `#viio7` in C minor: right (today half right). `IV7` with a major seventh against `IVM7`: right. V against V7: only the type is wrong. I against I6: inversion and bass wrong. Our `I` against a human `It6`: wrong (today half right). Pivot `vi` in F = `ii` in C, ours `ii` in C: right in full.
- **Direction.** Chorales 72.52 to about 53 %. The exact share today is 53.47 % (4,319,760 of 8,078,400 ticks); the ruled share may lie on either side of it. On DCML tables about 3,450 labels in minor and 880 major-seventh labels gain.
- **Limit.** Our output has no spelled root. The shares are published "by sounding pitch" until the rebuild; the human side keeps its spelling now.
- **Depends on** 3-05. **Beside** 3-07, 3-08.

### 3-10. One time grid, with silence, gaps and empties
- **Required.** M-S11, M-S16, M-S17; log 22 December 17:28 Q4 (a′).
- **Today.** The loop exists twice (`a8:234-275`, `compare_rn.py:944-976`). A stretch missing one side is dropped (`a8:261-263`, `compare_rn.py:992-994`). Both give nothing when one side is empty. The last human label ends where *our* analysis ends (`compare_analyses.py:751-782`). An empty chorale is skipped (`a8:414-416`), and the stop then fails with "COVERAGE SHRUNK". Empty classical movements land in `skipped` (`dcml_joint_grade.py:242-246`), and a missing output file is not noticed at all.
- **Change.** One loop, run over the division's list of pieces and built from the human labels alone where we have nothing. The end comes from the score. For each hole:

| Human | Ours | Root, bass, numeral, whole label | Key | Hard stop |
|---|---|---|---|---|
| chord | nothing, score silent | wrong | left out, time published | class (a), not counted |
| chord | nothing, notes sounding | wrong | left out, time published | class (b), counted |
| "no harmony" | nothing | right | left out | – |
| "no harmony" | a chord | wrong, shown as its own class | graded if a key is written | – |
| unread | anything | left out of that axis, with cause | the same | – |
| chord | cannot be read | wrong | wrong (C3) | by the notes sounding |

- **Proof.** 4/4, C E G for two beats, then rest, human `I` for the whole bar: 960 ticks right, 960 wrong in class (a). The same with notes sounding on beats 3-4: class (b). Two bars, I and V, no output: root 0 % of 3,840 ticks, key unanswered 3,840. The same with our C major in bar 1 only: root 50 %, not 100. Two movements listed, one output file: one named failure.
- **Direction.** Chorales: root 86.61 to about 86.18 %, graded time 8,078,400 to 8,118,720. Classical: a rough estimate on run 9's sample is 63.1 to 57.6 %, and more in the quartets, where 21 of 70 movements are empty.
- **Depends on** 3-05, 3-07, 3-09. **Beside** 3-08.

### 3-11. Key changes, chord boundaries, chords per bar
- **Required.** M-S13, M-S28 (as amended 13 December 13:15), M-S30, M-S52, M-S53; plan:401.
- **Today.** The matcher exists and follows the amended rule (`tools/key_change_matcher.py:175`), but only two old-analysis tools call it. **Do not let step 1 delete it as unused.**
- **Change.** Join neighbors with equal parts first. Then: key changes found, false, missed and wrong, at the exact place, within a beat and within a bar; two boundary shares (cut up too much, merged too much); the share of bars with the right number of chords.
- **Proof.** A change one beat late: missed exactly, found within a beat. `V6/5(4)` then `V6/5`: one chord. **Direction.** New figures. **Depends on** 3-09, 3-10. **Beside** 3-12.

### 3-12. The "accepted" value beside the strict one
- **Why.** Step 7 learns its weights on this value, so it must exist before then. It moves no strict figure, so it need not hold up the re-baseline.
- **Required.** D-352; M-S15; M-S20 (a); M-S26 (9 December 21:55); M-S28 (f) (11 December 12:33).
- **Change.** Credit any recorded reading, either form of the cadential 6/4, and either key at a pivot chord, for the key and the whole label. Publish the contested time. One importable function, which step 7 calls.
- **Proof.** G-C-E for a half note, then G-B-D, human `Cad64 V`: our V over the first half is wrong strictly and right as accepted; our IV is wrong in both. **Direction.** Accepted lies at or above strict. **Depends on** 3-05, 3-09. **Beside** 3-11.

### 3-13. Publishing, and one tool that compares two versions
- **Required.** M-S12, M-S18, M-S20 (b), M-S21, M-S51 (b), M-S59 (b).
- **Today.** `robust_stop_diff.py` judges one value. No tool compares two versions on all values.
- **Change.** a8, `robust_stop_diff.py` and `robust_stop_restamp.py` publish the new columns and sums per piece. One table, a line per collection: works, movements, empties, root, key with unanswered time, whole label, its parts, key changes, boundaries, each with interval and mean over pieces. One comparison tool: every value on the stop list, paired; faults and direction declared beforehand; a value that cannot be computed yet is printed as "not computable", never as passed.
- **Proof.** Two equal versions give no finding. A planted fall is reported. **Direction.** None. **Depends on** 3-08, 3-10, 3-11.

### 3-14. Side tools
- **Required.** C1 (log 22 December 17:28); M-S5.
- **Change.** `compare_rn.score_regions` (784-839) and the `compare_analyses` summaries count by duration. Readers of the invented home key move to the local key or go: `robust_stop_diff.py:140-146`, `robust_stop_restamp.py:179, 309, 327, 351`, `wir_placement_check.py:114, 165, 179, 1199`, `compare_rn.py:546-575`, `c1_reliability.py:338`, `calibration_fit.py:105`, `classify_key_disagreement.py:288`. Tools that step 1 deletes are not repaired.
- **Direction.** Side figures move by 0.6 to 2.7 points (run 6). **Depends on** 3-10. **Beside** 3-13.

### 3-15. The held-out and hidden-mark analyses
See part 4 for the rows. **Change:** a thin measuring script (or `JE/adoption_measure.py` with its fixed Windows path made an argument), a per-group chord count in `gen_mode_marginal.py`, and copies of the chorale files without `<mode>`. The raw analyses are kept; grading comes after 3-16. **Depends on** nothing for running. **Beside** everything.

### 3-16. The second re-baseline
- **Required.** Log 22 December 17:28 ("What follows"); the grader-change protocol (policy:193-218).
- **Do.** A fresh run at the parent commit, the stacked run and one run per commit. The five checks: our analyses unchanged by hash; every moved label explained; placement against music21; every moved wrong place explained; snapshot, intervals, generated manifest. Then the figures to Vincent, with three sentences: half-right answers no longer count; held notes are now heard; nobody wrote a home key. Nothing is committed before his yes.
- **Depends on** 3-03 to 3-14 (3-12 optional). No file under `src/` may change on this branch.

### 3-17. The published tables
- **Do.** Grade the stored analyses of 3-15. Make the ten classical collections a standing table on their open part, one line each, plus the six other open collections. Stored by commit; run once per version. It is *reported*: no ruling makes it a second hard stop.
- **Say beside it.** How fresh each part is (part 3). Older tables are not comparable.
- **Depends on** 3-01, 3-02, 3-15, 3-16.

### 3-18. How often two people agree
- **Required.** M-S31 to M-S39; ruled 11 December 11:30 ("C") and 12:38 ("A").
- **Today.** No tool reads a second human file.
- **Change.** The step-3 grader takes a human file in place of our output. Readers for BCMH's own `**harm` lines and TAVERN's originals (M-S32 (b) forbids conversions where originals are held). The three groups keep their roles: chorales (between two traditions), TAVERN (two independent encoders), Mozart and Beethoven sonatas (a reading aid).
- **What may be said now, from our own trial.** Two human readings of the same 95 chorales give the same root 96.7 % of the time as written, 97.5 % if either cadential 6/4 counts, and the same local key 92.5 %. This is **not** a ceiling and the two readers are **not** shown to be independent. The earlier 97.4 % came from a converted copy that hides one kind of disagreement. TAVERN: root 96.4 %. The Beethoven sonata figures are unusable (bars numbered differently). No error is ever called "irreducible".
- **Proof.** A file against itself gives 100 %. Two conversions of the same DCML analysis must give 100 % (today 96.4 % on numerals: that difference is the work list). `V(64)` against `I64`: strict differs, accepted agrees.
- **Say beside it.** Both sides place only under half of the key changes on the same spot, and almost nine in ten within a quarter note.
- **Depends on** 3-05, 3-12, 3-16. **Vincent's act:** asking the BCMH laboratory whether its reader had the other analyses in view.

### 3-19. Write down how the rebuild is judged
The text of part 7 goes into the policy (with 3-03) and into plan line 144. **After** 3-17: if hiding the mark raises class (b) time, one question to Vincent. **Depends on** 3-17 for the figures only.

### 3-20. Tests that need no human answers
See part 5. Drafts in `/mnt/project-files/ms_steps3_4_prep_2026_12_25/tools/` (`score_transforms.py`, `analysis_compare.py`). **Before committing:** open one altered score in MuseScore; compare the tool's note list with the program's own; let the comparer read real `batch_analyze` output. **Depends on** nothing. **Beside** everything.

### 3-21. Why each wrong answer is wrong (AR-03)
- **Required.** Plan:147.
- **Change.** An optional listing from the decoder itself: for a given stretch, key and chord, was it never made, removed by a limit (which), ranked lower (by how much), or impossible to express. "Ranked lower" is found by forcing the human label and scoring the best whole chain through it. Places: `jointdecoder.cpp:39, 476, 497, 822`.
- **Proof.** Held C, E and G struck, human I: removed, root not struck. A chord longer than four moments: removed, length. A human `Ger65`: cannot be expressed. A bar of G B D with human V: no outcome, it is right. The normal output stays byte for byte the same.
- **Depends on** 3-05. It touches `src/`, so it stays **outside** the ruler branch. Needed by step 5.

### 3-22. Named places and lists
One file `tools/named_places.json` (piece, bars, question, accepted readings, source), shown beside the table and **never as a percentage** (M-S63, M-S68). It holds AR-07; SR-44; PA-098, 124, 171 and 031; the key-signature mismatches; the places saved from the old analysis (**before** the deletion run); the Schulhoff bars, graded only on the parts the notes support and never in a main figure; and the five Schulhoff cadences, for step 9. Beside it two lists: suspected errors in human files (listed, never silently corrected or skipped: 11 December 10:40), and older measurements that used the 361 chorale files with unread fermatas. The Schulhoff table is not in the repository and must be fetched. **Depends on** nothing; checks against 3-01.

### 3-23. Freely licensed music
Already searched: `/mnt/project-files/ms_free_music_2026_12_25/free_music_summary_2026_12_25.md`. Two consequences here. A collection enters the division **before** anyone looks at its errors. And music that teaches can no longer test: When in Rome's songs contain Winterreise, which the census holds closed.

---

# 3. The division of the music

**`first/J_division_proposal.csv` must not be used.** Its counts and its draw are correct, but its list of closed works is not. This part gives the rule for making a right one.

## 3a. What is ruled
1. The unit is the **work**: all movements, all variations, on one side. The same music in two places goes together, a transposed copy with its original; it is found by content *before* the division (M-S19 (c)).
2. Test pieces are graded **once**, and no choice is made on them (M-S19 (b)).
3. A claim about new composers needs whole collections set aside, not only works (M-S19 (d)).
4. Values that ship are learned only from public-domain, CC0 or CC-BY(-SA) music (D-292). All 40 DCML collections may test and never teach, unless DCML answers otherwise.
5. The chorales are tested in five groups, each graded by values learned without it (D-270; repeated for step 7 in plan:211). The hard stop keeps "the gate's fixed chorales" (22 December 17:28).
6. The 24 held-out collections stay held out; a change needs a recorded decision (census registry).
7. The number that scales the shares is fitted on music used neither for learning the weights nor for evaluation (L2:1774-1778).

Nothing is ruled about sizes or strata. Those are technical.

## 3b. What fails in J's proposal
- **Closed chorales.** J closes 66 and takes them out of the hard stop. That contradicts 5 above. No chorale is closed for testing. The chorale figure carries the remark that these pieces have been used for choices all along.
- **Its own rule is not carried out.** Works named in tests or records were to stay open; a typed list of 27 chorales was used. 48 of its 66 closed chorales are named in our own files.
- **Studied classical works are closed.** The thread on causes of errors read passages from them today. Counted again for this file from `sample_dc.csv` and `classical_movements_used.csv`: 15 of J's closed works are affected: op. 59/3; BWV 807, 812; Chopin op. 17, 67; Corelli op. 4 nos. 2, 3; Wq 50/2, 55/3, 57/6; Grieg op. 38, 62; K. 282, 284, 330.
- **The same music is still split.** bwv274 and bwv62.6 are note for note the same after transposition, and J's new groups put them apart. J compared numerals only.
- **No part for scaling the shares** (3a, 7).

## 3c. The rule for a correct list
1. Take the movement lists from the PC's own copies. Record the commit of each.
2. Find the same music by **notes** (onsets and pitches, shifted to a common pitch, also shifted by an upbeat), across all collections, When in Rome included. Check the method on known pairs: bwv274/62.6, bwv414/253, bwv20.7/20.11, bwv227.1/227.11.
3. **Forced open**, by a script and not by a typed list: every work named in a test, tool, specification, register row, run record or `tools/proof_selection.json`; every work in the two files of the error thread in `/mnt/project-files/ms_step5_designs_2026_12_25` (passages and trial), and in the samples of runs 8 to 11; every named place of 3-22. Also BWV 1007, opened by a recorded decision because the plan names it (AR-07).
4. In each of the ten graded collections, close about a quarter of the works per period or opus, drawn by hash with a fixed seed, only among works not forced open. A stratum with nothing left closes nothing and says so. A collection that is one work stays open.
5. The 24 held-out collections (without BWV 1007) are divided between **closed 1** (graded once, at step 7) and **closed 2** (graded once, before shipping), as whole collections, by the same draw within periods. A collection that is to teach leaves this list first (3-23).
6. All 326 chorales stay in use. New groups for step 7 are made by work and same music, and by tune.
7. One set of chorale works is reserved for scaling the shares, drawn by the same rule, and is not used in the final learning of weights. The permission in D-270 to learn the final values from all 326 must give way for these pieces. If new free music arrives, it can take this role instead.
8. Write beside each part how fresh it is: the chorales (all used for learning and for choices), the open and closed works of the ten collections (never used for learning, graded many times in total), the 24 collections (totals with the old analysis only, notes used once in a style study).

**Is there enough left?** Yes, so far. After forcing open only what the error thread touched, 113 Corelli movements remain, 45 of the Bach suites, 42 C. P. E. Bach, 40 of the quartets, 33 Grieg, 32 Chopin and 27 Mozart. Step 3 will reduce this further; that count was not made.

**A warning on the tunes.** K and J's second reader call it free to keep every setting of a tune together. It is not quite. Tried today on the 326 chorales: the works alone give 280 groups, the largest with 11 chorales. Adding "same tune" (same first 10 or 12 melody steps) gives 206 to 212 groups, and one chain of 47 to 54 chorales, because the Passions and the Christmas Oratorio link many tunes. That still fits in one of five groups of about 65, but it nearly fills it. The ruling demands the same *music*, not the same tune. So: keep tunes together if the groups stay balanced; otherwise break the chain at the tune links only, never at a work or at the same music, and list which.

---

# 4. The measuring runs: chorales not learned from, and the hidden mark

## 4a. What to run
Use the committed values, which were learned with the committed five groups. **Do not run the counting scripts again:** they would silently use the corrected label positions and give other values. Use the project's Python copy of the analysis (`JE/probe_decoder.py`) on `JE/adapter_facts.json`; it can load each group's values without recompiling. No switch enters the program. `--ignore-declared-mode` steers only the old analysis and must not be used.

| Row | Values | Mark | What it tells |
|---|---|---|---|
| R0 | learned from all | shown | must equal the standing figures before any other row is believed (86.61 / 82.56 / 72.52 on 316, on the old ruler) |
| R1 | each chorale without its own group | shown | July's test under the new ruler |
| **R2** | as R1, and the chord frequencies also counted without the group | shown | **the headline figure** |
| R3 | as R2 | hidden | a file without a mark; mark **and** key signature are lost |
| R4 | as R2, plus a signature table | hidden | R4 − R2 is the price of the mark; R4 − R3 is what the signature is worth |
| R4w | as R4, weight chosen on the learning groups | hidden | whether the borrowed weight was right |
| R5 | learned from all, by the program itself, on file copies without `<mode>` | hidden | the user's real case, and proof that hiding in Python equals hiding in the file |

**Also publish:** class (b) wrong-root time for R0 and R3 to R5 (the hard stop needs it, and the trial did not compute it); intervals by **work**; major and minor pieces apart; how many readings were exact ties, because without the mark those are settled by rounding (OI-450); R2 without the chorales that have a twin in another group; H1 and H2 (mark hidden, without and with a signature table) on the open classical music, where thin texture may need the signature more.

**Details that bite.**
- The class frequencies are counted on all 326 whatever values are loaded (`probe_decoder.py:348-358`; `jointadapter.cpp:147-174`). The per-group count is the committed total minus the group's own pieces.
- The table row "no mark" reads `{"BASE": 1.0}` in five of the six sets and is missing in `fold4`; a script that reads it directly would stop there.
- The signature table must count the *opening* key for the opening. The trial's table counted every key in the piece and therefore leaned toward major. R4 judges that table, not the signature.
- All 13 weights are *not* learned again without the mark. It would cost over a hundred processor-hours, and 21 starts already end 2 to 5 points apart, far more than the effect sought. Step 7 answers it once.

## 4b. Trial figures
**Our own trial, outside the project's tools. Not a gate figure.** 315 chorales, today's public labels, scores exported by another version of music21, the old ruler. A second reader ran the Python part again on six chorales (90 results identical), compared it with the project's full analysis (24 of 24 identical), and corrected the comparisons to a fair partner. Levels are about 0.6 low; the differences are the useful part.

| Row | Root | Local key | Numeral, half-right counted | Difference, with 95 % range |
|---|---|---|---|---|
| R0 | 85.98 | 81.97 | 71.95 | – |
| R1 | 85.38 | 81.89 | 71.41 | to R0: root −0.61 [−0.92, −0.29] |
| **R2** | **85.43** | **81.91** | **71.43** | to R0: root **−0.57 [−0.89, −0.25]**; key −0.06 [−0.68, +0.53]; numeral about −0.5 |
| mark hidden, else as R1 | 85.40 | 81.71 | 71.29 | to R1: root +0.02 [−0.02, +0.06]; key −0.17 [−0.36, 0.00]; numeral −0.12 [−0.23, −0.01] |
| the same with signature table | 85.41 | 81.72 | 71.32 | to the row above: key +0.01 [−0.17, +0.19] |
| program's values, mark hidden | 86.00 | 81.59 | 71.69 | to R0: root 0.00 [−0.04, +0.04]; key −0.38 [−0.60, −0.18]; numeral −0.27 [−0.43, −0.12] |

**What may be concluded.** Learning from the same chorales flatters the roots by about half a point and the local key by nothing measurable. This covers only the learned values: the design itself was chosen on all 326. Hiding the mark costs no roots, a little local key and a little numeral.
**What may not be concluded.** That the hard stop would pass. With the program's values, the *total* wrong-root time is exactly the same with and without the mark (1,126,920 ticks: eight chorales worse by 3,120 together, nine better by 3,120). The stop allows no increase at all, and looks only at class (b), which was not computed.

---

# 5. Tests that need no human answers

"Guard" means: passes now and may stop a run from the start. "Count" means: fails now; the figure is recorded, may only fall, and names the step that must bring it to zero. "Finding" means: reported, not a failure. An empty analysis is always a failure.

| Change made to the score | What must stay the same | Today | Use |
|---|---|---|---|
| Nothing (read and write again) | everything | passes | Guard, run first |
| Everything an octave up or down | everything | passes | Guard |
| Parts in another order | everything | passes | Guard |
| Voices 1 and 2 numbered the other way, throughout | everything | passes | Guard |
| Voice 2 on its own staff, same part | everything | passes | Guard |
| Empty staff added | everything | passes | Guard |
| Silent bars added at the end | the sounding part | passes | Guard |
| Dynamics, slurs, lyrics, articulations, beams, stems | everything (fermatas, breaths and pedal marks are evidence and are not in this test) | passes | Guard |
| Another non-transposing instrument | everything, until step 5 gives instruments a decay | passes | Guard until then |
| Silent bars added at the start | spans and chords, moved; the opening key lean may change | passes | Count |
| Transposed, spelling moved along, tonics within F♭ to B♯ | spans, mode, numeral, type, figure; key, root and bass moved | **fails**: 811 of 1,224 stretches survive | Count, steps 5 and 6 |
| Same piano keys, other spelling (5 sharps for 7 flats) | everything, names respelled | **fails**: 0 of 40 on bwv10.7 | Count, steps 5 and 6 |
| A long note written as two tied notes | everything | **fails**: 60 of 114 changed | Count, step 4 |
| A drum staff added | everything | **fails**: 50 of 58 changed; two scores came out empty | Count, step 4 |
| Hidden or silent notes added | everything | **fails by the code** | Count, step 4; needs `batch_analyze` |
| Grace notes added | everything but the ornaments themselves | passes by the code | Guard after a run with `batch_analyze` |
| Triplet written 6:4 for 3:2, same lengths | everything | facts equal; analysis not run | Guard after one run |
| Note values doubled or halved **with** the signature | spans in proportion, labels, beat ranks | **fails**: 7 and 5 of 114 | Count, step 4. The tool refuses cases where a compound meter over 8 or 16 becomes one over 4 or 32 until step 4 has settled their beats |
| Voice 2 in a new **part** | everything | passed on two scores, can fail by the code | Count, step 4 |
| The major/minor mark removed | everything | can fail: the mark is read | Count, step 6 |
| Concert pitch switched | everything but the display | passes by the code | Guard after a run with the program |
| Saved, reopened, run twice | every byte | not run | Guard |
| An upper or inner line doubled an octave up, above the bass | spans, key, chord, figure | 13 and 6 of 114 changed | **Finding** until step 5 decides how much doubling counts |
| The lowest line doubled an octave lower | everything, figure included | passes on the one score that fits | Finding |

**Not tests of equality.** One note respelled; a new chord note under the bass; values doubled without the signature; repeated notes for a held one; 4/4 written as 2/2; a passage cut out into its own file (report the share).

**The pair with exchanged voices (AR-04).** Held G2–C3 in the bass and G4 above; then C5–B4–C5 with E4–D4–E4, against C5–D4–C5 with E4–B4–E4. The sounding notes, lowest note and beats must be equal; the steps and leaps of each voice must differ. Today the program does not see the difference when the voices share a part. It tests step 4 (facts) and step 5 (use), and cannot pass or fail in step 3.

The figures 60, 50, 13, 6, 7 and 5 come from four small scores: they show *that* a relation fails, not how often. The trial used the Python copy, not the program. The comparer sees keys as piano keys only, so a wrongly *spelled* tonic goes unseen until the program publishes a spelled key.

---

# 6. What can run side by side, by files

| Lane | Items | Files it alone may change |
|---|---|---|
| A. Music | 3-01, then 3-02; 3-22 lists; 3-23 | `tools/music_division.csv` and its generator and reader (new), `tools/named_places.json` (new), `run_dlc_baseline.py`, `compare_l6_oracle.py:211-218` if step 1 keeps it |
| B. Labels | 3-05, then 3-06 | `tools/dcml_parser.py` lines 302-405 and 571-785; `tools/label_reader_check.py` (new) |
| C. Notes | 3-07 | `tools/dcml_parser.py` from 1434; `wir_placement_check.py:402-498`; `a8:135-147` |
| D. Uncertainty | 3-08 | new module; `wir_placement_check.py:144-189, 1226-1262`; `JE/fit_run.py:117`; `JE/adoption_measure_b.py:222` |
| E. Held-out runs | 3-15 | new script in `JE`; `adoption_measure.py`; `gen_mode_marginal.py` |
| F. Tests without answers | 3-20 | new files under `tools/` |
| G. Grading core, **one lane, in this order** | 3-09, 3-10, 3-11 with 3-12, 3-13 with 3-14 | `compare_rn.py`, `a8`, `compare_analyses.py`, `dcml_joint_grade.py`, `robust_stop_diff.py`, `robust_stop_restamp.py` |
| H. Decoder listing | 3-21 | `jointdecoder.cpp`, `batch_analyze.cpp`; own branch, after or beside the run that owns `src/` |

**First and alone:** 3-03, then 3-04 (it touches nearly every file of lanes C, D and G).
**Then together:** A to F and H. B and C share one file and need their own worktrees; B is merged first.
**G starts** when B is merged; 3-10 also needs C. **3-02's refusals inside `compare_rn.py` and `dcml_joint_grade.py`** are written by lane G, not by A.
**Last:** 3-16, 3-17, then 3-18 and 3-19. The BCMH and TAVERN readers of 3-18 can be written beside G.
**Against other steps:** step 3 can run beside steps 1 and 2 except where step 1's deletion run removes tools: 3-04 waits for it, and `key_change_matcher.py` and `dcml_parser.parse_cadence_phrase_markers` (also read by `c1_reliability.py:408` and `l15_split.py:87`) must survive it. If step 2 or 4 changes the note facts, the analyses of 3-15 are made again.

---

# 7. The hard stop and its neighbors: which rule governs which moment

## 7a. The texts, read at their homes
| Rule | Words | Written for |
|---|---|---|
| **The hard stop** (R10-b, 6 July; policy:172-175) | "the class-(b) (pitch-class-decidable-root) root-disagree DURATION must be NON-INCREASING vs the committed reference … Any preset increasing ⟹ FAIL" | every change of the analysis |
| **Its clause on adoptions** (policy:188-192) | "Re-baseline discipline for future adoptions": "an adoption that changes a fitted value re-baselines …" with "the class-(b) duration non-increase proven per preset", and each moved place explained and ratified | every later landing of new values |
| **Grader changes** (22 December 00:22; policy:193-218) | the clause "Any preset increasing ⟹ FAIL" "is not applied to such a commit"; five checks and his yes instead | changes of the ruler |
| **D-603** (22 June; policy:296-305) | "While the pipeline is being rebuilt, a behaviour-changing increment is graded DIRECTIONALLY and not against a fixed bar"; "the comparison that means something is against the fully reconstructed pipeline" | steps *inside* a rebuild |
| **M-S21** (9 December; MD:1008) | the same, plus: faults and direction written beforehand; a move counts only outside its interval; every other fall reported | the same |
| **D-273** (19 July; `cowork_prefit_gates.md:98-145`) | "an architecture replacement moves runs in both directions by design. This is the pre-declared exceptional-event variant"; "(replacing zero-new-case for this one event): the class-(b) root-disagree DURATION shows a NET DECREASE on every preset. Added (new-failing) runs are permitted inside the net decrease", each diagnosed, and one that cannot be diagnosed "is a STOP"; also held-out local key better "beyond the piece-bootstrap CI", root and numeral not worse, key changes per piece within 0.75 to 1.25 of the human rate, and his ratification | the July landing of the present analysis, called "A" |
| **M-S20 (b)** (9 December 17:25; MD:944), **widened 11 December 17:40** | "a fall beyond its uncertainty stops the adoption of fitted weights; durations, classes and tables stop nothing" | choosing newly learned values |
| **Widened 11 December 21:08** (M-S51 (b)) | phrase ends, cadence places and sections join that list | the same |
| **Narrowed 13 December 13:15** (M-S59 (b), answer B) | of the later values "only the bar-count share" stops; the agreement at a stated certainty and all calibration values "are reported and stop nothing" | the same |
| **22 December 17:28**, Q5 (b) (log:4630-4668) | "the R10-b non-increase stop stays, as a regression test on the gate's fixed chorales; M-S18 and M-S21 apply in full to every claim and finding … A named departure from M-S21 (b) and #24 for the stop only" | the newest word on the stop |

## 7b. Does D-273 govern step 7? No, not by its own force.
**Against.**
- Its text is tied to one event: its heading says "before A's first measured decode", its second condition says "for this one event", its conditions name "A", and it ends "pending A's adoption event".
- That event took place on 26 July. OI-178 reads "RESOLVED … EXECUTED" (OPEN_ITEMS.md:150), and the register says "The event it governed is the OI-178 adoption" (`decisions/group_A.md`, D-273, Provenance).
- For *later* landings the policy has its own clause (policy:188-192), and that clause asks for the ordinary non-increase.
- The ruling of 22 December is later. It keeps the stop without an exception. Its surface even discusses the July landing as a measured example, but offers no separate rule for a next one.
- The plan adopted on 25 December names the rule of 11 December for step 7 and does not name D-273.

**For.** It is still marked LIVE, and was entered in the register on 2 August, after the event, in general words ("Adopting an architecture replacement …"). And principle #22 demands that every hard gate have a ready-made form "for the largest change it will face", written "before such a change is on the table"; it names "architecture-scale adoption" as the example.

**Settled reading.** D-273 is the model, not the rule in force. Principle #22 is in force, so **a form for step 7 is owed, and must be written and ratified before the rebuilt analysis is first measured**. D-273 cannot simply be reused: it demands three presets (gone) and a home-key column (no longer graded). `DECISIONS.md` should note at D-273 that its event is over and that a successor is owed.

**The dispute matters less than it seems.** `choices_for_vincent_2026_12_25.md`, no. 14, presents D-273 as a variant that "allows single new errors". Today's stop does that already: it counts total time and asks for each moved place to be explained (policy:179-182).

| At the landing | Today's stop | D-273 |
|---|---|---|
| wrong-root time rises | stops | stops |
| exactly unchanged | passes | stops (a decrease is required) |
| falls, with some new wrong places | passes, each explained | passes, each *diagnosed*; one without a diagnosis stops |
| local key not clearly better on unseen chorales | no rule of the stop | stops |
| too many or too few key changes | no rule of the stop | stops |

On wrong roots D-273 is therefore **stricter**. **It gives no relief if removing the major/minor mark raises wrong roots:** either rule would then stop the landing.

## 7c. Which rule at which moment
1. **The ruler changes (step 3).** The grader-change protocol: five checks and his yes. The duration rule is not applied.
2. **A change enters today's program on `master` (steps 2 and 4).** The hard stop applies in full. D-603 does not lift it; the later ruling of 22 December keeps it. Everything claimed beside it follows M-S18 and M-S21.
3. **A part of the rebuild is built on its branch (step 6).** D-603 and M-S21: judged on the faults named beforehand, everything else reported. The hard stop's figure is shown but does not decide, because nothing enters the program. *(The last clause is a reading; no ruling says it in words.)*
4. **The newly learned values are chosen (step 7).** M-S20 (b) with its widenings and its narrowing. A fall beyond uncertainty is a stop that goes to Vincent. Values that cannot be computed yet (figured bass, note roles, phrases before their steps) are named as such. Since closed 1 is opened only once, the whole comparison is first made on the development music.
5. **The rebuild lands on `master` (step 7).** Moment 4 **and** the hard stop on the fixed chorales, each moved place explained, the loss check, and his yes. This is where the owed successor to D-273 belongs.

## 7d. The major/minor mark
- **That it goes** is decided (L2-S17, 5 October). **When:** with the rebuild, together with the signature's own weight, never before (M025, plan:397).
- **What is open:** only the reference of the hard stop at the landing, and only if class (b) wrong-root time rises without the mark. The trial shows a total that is exactly balanced, so the case can go either way.
- **The question, if it arises,** should be put together with the successor of D-273, as one text with the figures from 3-17:
  - (a) *Compare like with like (recommended):* today's analysis **with the mark hidden** is the reference for this one landing. Values learned from all chorales are compared with values learned from all; values from the other groups with values from the other groups. This changes the policy's words "vs the committed reference", so it needs his yes.
  - (b) *Keep the present reference:* a better analysis could be refused because the old one read a hint that is now forbidden.
  - (c) *No hard stop at this landing, only the uncertainty rule:* a loss in one to three chorales would go unseen (run 6). It departs from 22 December.
- **For the successor text, to be proposed and not yet ruled:** keep D-273's demand for a diagnosis of every new wrong place, its guard on the number of key changes, and its better held-out local key; drop presets and home key.
- If nothing rises, the question about the mark falls away, but the successor text is still owed.

---

# 8. Not checked, or uncertain

1. **No gate figure was measured again.** Our `.ours.json` files are not in the repository. "About 53 %", "86.18 %" and "4 to 5 %" are arithmetic on committed totals or run 6's figures.
2. **Hard stop with the mark hidden:** the class (b) part is not computed. This is the most important missing number.
3. **The struck/sounding split** has never been checked as an instrument. A passing note also sounds.
4. **Scaling the shares** (3c, 7): that some chorales must be left out of the final learning is a conclusion from L2:1774-1778 set against D-270's permission; no ruling joins the two. Whether those chorales may stay in the hard stop is also unsaid. I read the stop as a regression test and not as an evaluation. Settle it before step 7.
5. **Closed classical works:** how many remain after *all* names in tests and records are forced open was not counted. The works were matched by name, not by notes, outside the chorales.
6. **Counts of movements** come from today's public copies. Three held-out collections differ from the census (Bach solo 65 against 68, Frescobaldi 45 against 48, Schütz 46 against 55).
7. **The tune chain** of 47 to 54 chorales was found with a simple melody comparison on our own note facts, nobody else has checked it, and it misses tunes that begin with a different upbeat.
8. **Independence of the two chorale readings** is unknown. Nothing suggests copying, and consultation cannot be excluded.
9. **When in Rome moves.** Any figure must name its commit. The fingerprint of the graded label files could not be reproduced from the public copy.
10. **The transform tool** was never opened in MuseScore, and its comparer has not seen the program's own output.
11. **The three-way rule for keys** in 3-03 (unreadable is wrong, not given is left out) is a reading that joins C3 and M-S17.
12. **The clause in 7c, moment 3,** and the verdict on D-273 are readings of the record, not rulings. If Vincent holds that D-273 stands for every replacement of the whole analysis, step 7 only becomes stricter.
13. **Licenses** of When in Rome and DCML: answers are awaited; they decide what may teach, not what may test.
14. **A slip in the decision register, to report:** D-450 and D-528 still read LIVE for the mark, although L2-S17 sets that part aside.
