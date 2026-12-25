# What the deletion of the old analysis would lose

2026-12-25. Asked for by Vincent at 13:00 Stockholm time: "Have you REALLY done a check so we do not lose anything useful?" Read from the pushed code, master `c737f8e795`. Nothing was changed, built or run, and nothing has been deleted.

## The answer

No, the earlier check was not good enough. The whole deletion list has now been read again in the code itself. That reading found 19 groups of musical ideas that exist only in the code to be deleted and that deserve a place in the plan, 13 groups of test cases, data and methods worth saving, and 9 things that must be replaced, moved or corrected before anything is deleted. Two of the ideas had been promised a place by an earlier decision (D-580) and had none.

Everything here is now saved as a description, so the ideas survive the deletion. What remains is to write each into its step of the plan, and to do section C first.

## How complete the check is

- The deletion list and its inventory were divided into 17 parts. Every file, function, table, script and test in them, 2,854 pieces in all, was read in the code, about 81,200 lines including the parts of shared files that stay. `coverage_every_file_and_function_2026_12_25.csv` shows for each piece which idea came from it, or why nothing did.
- The readers were told not to open the earlier harvests or audits. One opened a page of an old report on duplicated code by mistake; no idea came from it.
- Two further readers read a drawn sample of 16 files (8,302 lines) without seeing the first result. All 71 ideas they noted were already in the first reading. All readers are the same model with the same instructions, so a blind spot they share would not show.
- Without relying on the readers, a word search listed every kind of mark that only the old code reads from the score, and every named piece in the old code. Both lists were covered by ideas already found. The named values in the program files and scripts, 1,435 of them with the comment beside them, are saved in full in `all_named_values_2026_12_25.csv`, together with 295 lines where a decimal number stands inside a formula. Test files are not in that table. Corrected 2026-12-25 14:00: the first version cut two long tables short and missed tables written over several lines, among them the chord templates and the texture centre values.
- The 425 noted ideas contain duplicates, because the same idea often appears in the code, its tests and a script. 2 were rated high, 50 medium, 202 low and 171 not worth keeping.

## Read this before using the values

- "High", "medium" and "low" are judgements about likely value for the inference, not measurements.
- Figures describe the old analysis unless the text says otherwise. No idea here has been shown to improve the present analysis. Step 5's trials decide that.
- "Not in the specification" and "not in the present analysis" rest on word searches and on reading the places found, not on reading every specification from start to end.
- Some old measurements were made under the Baroque and Jazz settings. They are kept as history only; those settings are no longer used as a measure.


## A. Musical ideas that exist only in code to be deleted, sorted by likely value

Saved as descriptions. Each needs its line in the plan step named here. The lead text is mine; the detail lines are the readers' own words, unshortened.


### A1. A chord made only of the key's own notes is not a secondary dominant

In C major, an E minor or A minor chord should be read as iii or vi, not as a borrowed dominant of something else. A secondary dominant normally shows itself by a note that does not belong to the key, such as the F sharp in a D7 chord in C major. The old analysis asked for that foreign note. The present analysis does not: on the graded music it gives such labels for 8.62 % of the time, while the human analysts do so for 4.11 %, and the two overlap in only a small part. The largest excess groups are V/IV (a plain tonic chord) and vi/IV. To be kept as a learned influence, not a ban, because in minor a V of III (V7/III in D minor, L2-S18's third example) contains only the key's own notes. The gain on the present analysis has not been measured, and it concerns the numeral, not the root. The companion case is I against V/iv in minor, where 16 named bars are listed.

- Value: high
- Place in the plan: step 5.1 and 5.5 (measure), 6.7 (build), 9.1 (numerals)
- Known before this check? New: not in the fix-plan thread's re-read, not in any earlier harvest item.

Details to rebuild from:

- **R05-01: An applied chord needs a note foreign to the home key** (high)
  - What it is: A chord is called "V of something" or "vii° of something" only if at least one of its notes lies outside the home key. A plain C chord going to F in C major stays I, not V of IV; G7 going to C in A minor stays VII, not V of III; B° going to C in A minor stays ii°.
  - To rebuild: Chord X, next chord root d. d must be a diatonic degree of the prevailing key and not the tonic. Dominant function: X major-type (triad or minor seventh) with root = d+7 semitones. Leading-tone function: X diminished or half-diminished, with or without seventh, root = d+11. Then require: sounding pitch classes of X minus the seven of the key signature is not empty. The foreign tone may be the raised leading tone of d (V/V), the lowered seventh of the home key (V7/IV) or the diminished chord's own foreign tone (viio/IV, viio7/ii): one test, not a list. Order in the code: first the narrower labeller (d+11 foreign to the signature AND sounding), then this wider test, whose text path yields labels only for dominant sevenths and diminished chords. Collection = the signature's seven notes, i.e. natural minor in a minor key. KNOWN GAP: a major chord on the home tonic going to iv in minor passes the test (its major third is foreign) and is labelled V/iv, although it may simply be a major (Picardy) tonic; the notes cannot decide, only the context can. Killing every applied chord rooted on the tonic would wrongly remove genuine V/IV. For the rebuild: a feature or count split (applied reading with / without a foreign note), a cost and not a ban, because human analysts do sometimes write diatonic chords as applied (IVM7/III, I/III in the specification's exemplar 3).
  - Place in the code: src/composing/analysis/function/functionrelationallabel.cpp:215-315; src/composing/analysis/function/functionrelationallabel.h:52-72; src/composing/analysis/function/tonicizationlabeler.cpp:103-142; src/composing/analysis/function/tonicizationlabeler.h:50-58
  - Evidence: Step M, 2026-06-29 (STATUS_ARCHIVE.md, sessions 15-16): where this guard and the unguarded label differed, the DCML human analysis sided with the guard in 72/78, 103/114 and 76/82 cases; numeral agreement +2.48/+1.91/+2.32 points on the OLD analysis; the V/iv over-trigger hit 62/29/56 units, 12/6/13 of them made worse. Present analysis: applied labels on 8.62 % of scored chorale time against 4.11 % in the human analysis, overlapping on only 130,680 of our 715,920 ticks; the commonest are V/IV (101,160), vi/IV (94,080), V6/IV (54,120), which as plain triads in major hold no foreign note (tools/joint_estimator/applied_chord_stake_2026_08_02).
  - Present analysis: no (searched: foreign, chromatic, diatonic, collection, applied in joint/*.cpp). Applied classes come from counted tables with a "resolves / elsewhere" relation (joint/jointadapter.cpp:367-404, joint/jointprimitives.cpp relationCell); nothing asks whether the chord has a note outside the home key.
  - Specification: L2-S18 (applied reading and new-key reading both admitted, score decides) and L2-S3 (foreign pitches cost more): partly. The converse, that a wholly diatonic chord speaks against an applied reading, is in no statement (searched: foreign, applied, V/IV, V7/IV).
  - Tried before: Yes, on the old analysis, with the good result given under evidence; never tried in the present one. D-291 keeps the labeller unwired because it can mask a missed key change (92.7 % of its affected cases were cadence-confirmed local keys). OI-267 rates applied labels low by the ceiling on human-applied places (+1.62 points), but does not count our surplus applied labels elsewhere.
- **R08-01: A chord made only of the key's own notes is not a secondary dominant** (high)
  - What it is: If every note of a chord belongs to the prevailing key, the chord should not be named as borrowed from another degree: a plain seventh chord on the flat seventh degree before III in minor is VII7, not V7 of III. The annotators side with this rule about nine times in ten.
  - To rebuild: Before giving a chord an applied name X/Y: if all its chord tones lie in the prevailing key's scale, keep its ordinary degree in that key. Only a chord with at least one note foreign to the key (e.g. the flat seventh in V7/IV, the raised fourth in V/V) may be named as applied. In rebuilt form: let this be a strong learned influence (is any chord tone foreign to the key? yes/no) on applied versus plain reading, not an absolute ban, since annotators break it about 1 time in 10. Count both the time where we name applied and the annotator does not, and the reverse.
  - Place in the code: tools/cc_stepM_l5_measure.py:1-60 (docstring and classification), tools/cc_stepM_l5_measure.py measure_preset and _has_applied
  - Evidence: records/cc/reports/cc_phase5c_stepM*: annotators side with the guard 72/78 (92 %), 103/114 (90 %), 76/82 (93 %) in the three settings. The remaining cases were real applied chords, e.g. bwv16.6@960 (vii°6/III)
  - Present analysis: no rule found. The present analysis learns applied relations from counts (src/composing/analysis/joint/jointadapter.cpp:367-406) and still over-names: tools/joint_estimator/applied_chord_stake_2026_08_02/ measures applied names on 715,920 ticks (8.62 % of time), of which only 130,680 are applied for the annotator; its most frequent names include V/IV 101,160 and vi/IV 94,080 ticks, which without a seventh are I and ii in major. (searched: diatonic, foreign tone, over-label in jointadapter.cpp and jointprimitives.h)
  - Specification: partly: L2-S18 keeps the applied reading and the change-of-key reading side by side; no statement separates applied from plain diatonic (searched: 'fully diatonic', 'foreign tone', 'V/IV', 'applied' in the L2, L3 and measurement specifications)
  - Tried before: Tried in the old analysis with the result above; it does not cure the major tonic before iv in minor (R08-02). OI-267 (dated note 2026-08-02) ranked applied names low, but its ceiling (+1.62 points) counts only places where the ANNOTATOR writes an applied name, not our 585,240 ticks (7.05 % of time) of applied names where the annotator writes none
- **R13-17: When is a chord a secondary dominant? The foreign-note rule and its false friends** (medium)
  - What it is: D7 to G in C is V7 of V because F sharp is foreign to C; C7 to F is V7 of IV because B flat is. But G7 to C in A minor uses only notes of the key, so it is VII7 to III, not a secondary dominant; the same goes for B diminished to C in A minor.
  - To rebuild: Chord X before chord Y in key K is applied to Y when: (1) Y's root is a degree of K and not the tonic; (2) X is a major or dominant-seventh chord a fifth above Y's root (+7), or a diminished, half-diminished or diminished-seventh chord a semitone below Y's root; (3) X contains at least ONE note outside K's scale (key signature collection). The scale is the key signature's seven notes, so in minor the raised 6th and 7th count as foreign. A plain major TRIAD is labelled only if its own third (Y's leading tone) is the foreign note; a triad foreign for another reason keeps its plain numeral. Label V, V7, vii-dim, vii-half-dim7 or vii-dim7 of the degree, small numeral for minor targets. The chord's seventh must be carried along, else V7/V shrinks to V/V. Yes: D-G, D7-G, A7-Dm, F#dim-G, F#dim7-G, F#half-dim7-G, C7-F, Edim-F, Edim7-F in C. No: C-F in C (no foreign note), G7-C (tonic target), G-Am (V-vi), target outside the key, G7-C and Bdim-C in A minor.
  - Place in the code: src/composing/tests/decode_chord_tests.cpp:1441-1485; src/composing/tests/functionprogression_tests.cpp:79-96; src/composing/tests/functionrelationallabel_tests.cpp:60-251,398-412; src/composing/tests/tonicizationlabeler_tests.cpp:42-204; src/composing/analysis/function/functionrelationallabel.cpp:215-318; src/composing/analysis/function/tonicizationlabeler.cpp
  - Evidence: Requiring only a raised leading tone wrongly dropped V7/IV and vii-dim/IV (corrected 2026-06-26, generalised 2026-06-29; the comment says DCML annotations agree). VII-III in minor is called the trap that fooled the cadence detector.
  - Present analysis: src/composing/analysis/joint/jointadapter.cpp:367-410 and jointprimitives.cpp:216-262 know applied chords as learned classes; no foreign-note condition
  - Specification: L2-S5, L2-S18 partly: applied chords, chains, and applied against new key as rivals; no statement asks for a foreign note or names VII7-III in minor
  - Tried before: D-337; OI-122
- **R07-08: A borrowed dominant must contain a note foreign to the key** (low)
  - What it is: A chord is only called "dominant of another step" when it sounds at least one note outside the key. In a minor key the seventh-step chord moving to the third step is built entirely of the key's own notes, so it stays an ordinary chord and is not written V7/III.
  - To rebuild: Next chord = next stretch that has a root (skip unread ones). Its root must be a diatonic step of the key, not the tonic. The chord must be major or dominant seventh with root a fifth above that target, or diminished/half-diminished with root a semitone below it. At least one sounding pitch class must lie outside the signature's seven notes; otherwise not applied. The leading tone of the target need not be the foreign note: V7/IV has the lowered seventh. Label V, V7, viio, viio7 or half-diminished over the target numeral, upper case if the target's diatonic triad is major. An earlier, stricter version required the target's leading tone to be foreign and to sound, and so missed V7/IV and viio/IV.
  - Place in the code: tools/batch_analyze.cpp:1236-1283, 1286-1398; src/composing/analysis/function/tonicizationlabeler.cpp:64-179; src/composing/analysis/function/functionrelationallabel.cpp:213-315
  - Evidence: Comment: the unguarded formatter "would write V7/III"; tonicizationlabeler.cpp says DCML agrees that VII to III in minor is not applied.
  - Present analysis: partly: the joint analysis chooses applied chords from its counted vocabulary (joint/labelclass, joint/jointprimitives.cpp:355-385) with no such guard; the kept formatter chordsymbolformatter.cpp:900-945 also has none
  - Specification: partly: L2-S18 keeps applied and diatonic readings as rivals and lets the score decide; the foreign-note clue is not stated. Its own exemplar 3 writes V7/III for a whole passage in D minor, so it cannot be a hard rule.
  - Tried before: D-291 is related; the raised-leading-tone form was amended 2026-06-29 (comment). No measurement of the foreign-note clue as a fitted term found (searched: foreign tone, V7/III, applied guard).
- **R08-02: A major tonic in minor before iv: I or V of iv?** (medium)
  - What it is: In a minor key, a major chord on the keynote that moves to the subdominant has exactly the notes of V of iv. The old analysis always called it V/iv; in many chorale places the annotators wrote I. Only the surroundings can tell.
  - To rebuild: In minor, a major triad on the tonic followed by a chord on the fourth degree: keep BOTH readings, I (raised third) and V/iv, and decide by context: does the music really lean to iv (cadence to it, a flat seventh added, staying there), or is the chord an arrival (phrase end, preceded by the dominant)? Do not decide by foreign notes: the raised third is always foreign to the minor key. Do not forbid applied chords on the tonic: V/IV and V7/IV are real.
  - Place in the code: tools/cc_stepM_l5_measure.py measure_preset (cases where the old name was right and the new one wrong)
  - Evidence: records/cc/reports/cc_phase5c_stepM_followup_report.md: 62/29/56 places in the three settings, 12/6/13 of them previously named exactly right. Named bars: bwv26.6@11040 (D major in D minor), bwv301@3840, bwv40.8@25920, bwv120.6@22560, bwv176.6@30720, bwv47.5@6720, bwv119.9@10560; also bwv265@7200, bwv279@3360, bwv323@17280, bwv345@11040, bwv358@19200, bwv403@8640, bwv412@22560, bwv425@30240, bwv87.7@19200
  - Present analysis: partly: src/composing/analysis/joint/jointadapter.cpp:367-406 weighs the succession from learned counts; no special treatment found
  - Specification: partly: L2-S18 holds applied against new key; this pair (raised tonic against applied) is not named (searched: V/iv, applied)
  - Tried before: cc_phase5c_stepM_followup_report.md: a foreign-note rule was shown to do nothing here; left open as a matter of context


### A2. The way the bass moves tells whether a chord is inverted

When the bass walks by step, the chord over it is more likely an inversion than a new chord on every bass note. When the root stays while the bass moves, it is the same chord turned over.

- Value: medium
- Place in the plan: step 5.5 and 7.1 (OQ-L2-3, OQ-L2-24), 6.3
- Known before this check? Partly in the fix-plan re-read (its item 1 covers which note is the bass, not what the bass's movement says).

Details to rebuild from:

- **R03-22: A stepwise bass line is evidence for an inversion** (medium)
  - What it is: Composers use inversions mainly to make the bass move by step, or to move the bass while the chord stays. So when the bass moves by step, or the previous chord had the same root, an inverted chord becomes much more believable than usual.
  - To rebuild: For a major, minor, augmented or half-dim chord with its third sounding and root not in the bass: +0.50 if the bass came by step (1-2 semitones), +0.50 if it goes on by step to the next bass, +0.40 if the previous chord had the same root; +0.45 more if exactly 3 different notes form the whole inverted triad (dim also allowed) and either step occurs; total capped at 2.0. Jazz: 0.20/0.20/0.15/0.20. Not given when R03-13 applies. Rebuild as a fitted term: inversion given how the bass arrives and leaves (step, leap, same) and whether the root stays. (A weight here is a note name's summed duration x beat strength in the span; "sounds" means weight >0.05 unless another threshold is given. All constants are hand-set unless said otherwise.)
  - Place in the code: src/composing/analysis/chord/chordanalyzer.cpp:829-870; src/composing/analysis/function/harmonicfunctionlayer.cpp:148-179
  - Evidence: Iter 46: without it for augmented and half-dim, correct inversions were lost; Stage 5: the same-root part was the third strongest constant (0.279), raising it cut hard errors in one step
  - Present analysis: no (searched: stepwise, bass motion in joint/): the inversion is read off afterwards
  - Specification: open question: OQ-L2-24 (whether the progression sees the inversion at all) and OQ-L2-3 (bass degree "with or without the direction of the bass's approach"); L2-S28 decides the inversion without mentioning bass motion
  - Tried before: D-302 forbids more hand corrections for inversions; D-585 admits a bass-degree prior softly; Stage 5: 0.475 fitted for the same-root part; the code still ships 0.40
- **R10-07: A bass moving by step favours an inversion** (medium)
  - What it is: When the bass moves by step from the chord before, or by step to the chord after, a chord standing in inversion becomes more likely. Composers use inversions to make smooth bass lines.
  - To rebuild: If the bass note is a semitone or whole tone from the previous region's bass, add 0.50 to major or minor candidates whose root is not the bass; the same amount, separately, if the bass goes by step to the next region's bass. Complete triads only in the tests: {C, Eb, Ab} becomes Ab/C, {Ab, C, F} becomes Fm/Ab; also with only the look ahead. Related amounts: 0.40 for keeping the previous root while the bass changes. A clear structural bass was required (not a thin upper passage).
  - Place in the code: src/composing/tests/chordanalyzer_tests.cpp:301-353; constants docs/scoring_model.md:723-727
  - Evidence: hand-written cases; amounts set by hand. A neighbouring rule (root-position chord whose bass steps) was fitted on Bach chorales at 0.125, docs/scoring_model.md:570
  - Present analysis: no (searched: stepwise, prevBass, bassMotion, step in src/composing/analysis/joint; only melodic approach and departure of single notes, jointfactadapter.cpp:320)
  - Specification: partly: OQ-L2-3 will measure a bass-scale-degree term "with or without the direction of the bass's approach" (after D-585); that motion by step, before or after, raises the chance of an inversion is not stated, nor is the look ahead
  - Tried before: OI-236 lists the old bonuses as constants; no measurement of their effect found (searched: stepwise in ledger, DECISIONS.md, OPEN_ITEMS.md, cowork_candidate_lever_register.md)
- **R11-16: A bass that moves by step as evidence for the chord** (medium)
  - What it is: A bass approached or left by a semitone or whole tone lends support to a reading: to a root-position chord on that bass when nothing else is at stake, but also to a first inversion when a minor chord on the bass competes with the major chord a third below.
  - To rebuild: Root position only: +0.125 if the bass is 1 or 2 semitones (either way) from the previous bass (0.10 in Jazz), +0.10 likewise to the next bass; repeated bass or leap: none. Withhold it when (a) the candidate is not in root position (otherwise bwv430 went wrong: G#m7/F#), (b) a half-diminished, diminished or minor SEVENTH chord a minor third below the bass scores within the two bonuses + 0.01 (0.235; Jazz 0.21), e.g. Dm6 against Bo7/D; a plain minor triad there does not block, (c) the candidate is a bare fifth (5 of 6 Jazz errors), (d) boundaries are still being sought. In the opposite sense, one step of the bass licenses R11-03 (2), two consecutive ones R11-02 (b) and R11-06 (c).
  - Place in the code: src/composing/tests/functionlayer_tests.cpp:190-358; src/composing/tests/postscoringgates_tests.cpp:370-416,481-498,1068-1080,1304-1317
  - Evidence: 0.125 is a fitted value adopted 2026-07-05 from Bach chorales (was 0.10). Each of the four exceptions prevents a documented regression.
  - Present analysis: no (searched joint/ for step, previousBass, nextBass, bassStep). The bass table reads one moment at a time (jointdecoder.cpp:376-387); step or leap is used per note, not for the chord on the bass (:313-321). The only bass MOVE used is the one from fifth to first degree, as a cadence sign for the key (:471).
  - Specification: Partly: OQ-L2-3 lists a prior on which chord a bass scale degree carries "with or without the direction of the bass's approach" (D-585); OQ-L2-24 leaves open whether chord moves see the inversion. The step or leap BETWEEN adjacent basses as evidence for root position against inversion is not stated.
  - Tried before: Tried and kept in the old analysis with a fitted value (docs/scoring_model.md section 4); D-585. Not tried in the new one.
- **R03-21: A bass moving by step supports a chord rooted on it** (low)
  - What it is: When the bass moves by step into or out of a chord, that gives slight support to the reading with the root in the bass, unless a seventh chord in first inversion fits as well.
  - To rebuild: Root-position candidates, not bare fifths: +0.125 if the bass came by 1-2 semitones from the previous bass (0.10 before fitting, still used for the jazz, standard, modal and contemporary settings), +0.10 if it leaves by step to the next. Withheld when a min7, half-dim or dim chord rooted a minor third below the bass scores within 0.235 (Dm6 against Bdim7/D). (A weight here is a note name's summed duration x beat strength in the span; "sounds" means weight >0.05 unless another threshold is given. All constants are hand-set unless said otherwise.)
  - Place in the code: src/composing/analysis/function/harmonicfunctionlayer.cpp:80-111,304-353; src/composing/analysis/function/harmonicfunctionlayer.h:109-129
  - Evidence: 0.125 fitted in Stage 5, ratified 2026-07-05; bwv430 (G#m7/F# in jazz settings) limits it to root position
  - Present analysis: no (searched: stepwise, bass motion in joint/)
  - Specification: OQ-L2-3 open question ("with or without the direction of the bass's approach"); OQ-L2-24 open question (does the progression see the inversion)
  - Tried before: D-585 (bass scale-degree prior admitted as a soft tie-breaker); Stage 5: small gain from 0.10 to 0.125
- **R02-28: Signs that a chord is an inversion** (low)
  - What it is: An inverted chord is likelier when the bass moves by step, when all three chord notes sound, or when the bass has just moved within the same chord.
  - To rebuild: Added to a non-bass root: bass arrived by step 0.5; bass leaves by step 0.5; exactly three pitch classes forming a complete major, minor or diminished triad 0.45; same root as before with another bass 0.4. Total limited to 2.0, a limit never reached (largest sum 1.85 Baroque, 0.75 Jazz). The facts at hand: previous root, type and bass, next root and bass, count of stepwise bass moves, three last roots, beat weight.
  - Place in the code: src/composing/analysis/types/analysistypes.h:228-287,489-556
  - Evidence: none given
  - Present analysis: partly: src/composing/analysis/joint/jointfactadapter.cpp melodic step/leap per note; bass figure chances src/composing/analysis/joint/jointdecoder.cpp:380-387
  - Specification: Partly: L2-S28 (figure decided); a bass-degree prior "with or without the direction of the bass's approach" is an arm of OQ-L2-3
  - Tried before: nothing found as a measured result (searched: stepwise bass)
- **R01-26: Neighbouring chords and a stepwise bass help name a chord** (low)
  - What it is: A bass moving by step often means inversions or passing chords, and the chords before and after make some readings likelier.
  - To rebuild: Give the reading: previous chord's root, quality, bass; next chord's root and bass (read without context, also across bar lines); whether the bass came by step and goes on by step (1 or 2 semitones, octaves ignored); number of stepwise bass moves in a row; last three roots; beat strength. When a stretch is divided, use the neighbours' bass at the undivided level but the next PART's root (reading the coarse next chord "blunted the signal", Iteration 95).
  - Place in the code: src/composing/analysis/engravingbridge/regiontoneprimitives.cpp:451-592; src/composing/analysis/decode/chordpathdecoder.h:69-134; src/composing/analysis/region/regionanalyzer.cpp:74-87, 560-1515
  - Evidence: Iterations 94, 95; effect sizes only in the chord scorer's history
  - Present analysis: partly: fitted chord-to-chord table (src/composing/analysis/joint/jointdecoder.cpp); no stepwise-bass term (searched: stepwise, bass motion)
  - Specification: L2-S30, L2-S34 (iii), OQ-L2-24, OQ-L2-3 (bass degree "with or without the direction of the bass's approach") -> partly
  - Tried before: OI-165
- **R17-23: A bass moving by step makes a root-position chord slightly likelier** (low)
  - What it is: If the bass moves by step into or out of a chord whose root is in the bass, that chord gets a small bonus. Fitting the bonus changed almost nothing.
  - To rebuild: Only root-position chords. Bass a semitone or whole tone from the previous chord's bass: +0.125 (was 0.10); to the next: +0.10. Total bonus capped at the sum + 0.01; recompute the cap whenever a part changes. Applied only in the last scoring round.
  - Place in the code: tools/batch_analyze.cpp:7425-7520
  - Evidence: fitting: correct root 63.5026 -> 63.5391%; removing the bonus was seen at bwv244.32 tick 5760; raising it for jazz made bwv430 worse, so jazz kept 0.10
  - Present analysis: no: only dominant-to-tonic bass at cadences, src/composing/analysis/joint/jointdecoder.cpp:467-470 (searched: bass in jointdecoder.cpp, jointadapter.cpp)
  - Specification: L2-S34(iii) partly (successions of degrees; missing: the bass line as such; open question near spec line 313 on passing notes in the bass)
  - Tried before: fitted as above
- **R12-33: A chord whose bass moves by step to its neighbour may be passing** (low)
  - What it is: If the bass comes from or goes to the next chord by step, the chord in between may be an inversion or a passing one.
  - To rebuild: Find the chords before and after, note root, quality and bass; flag bass motion of 1 or 2 semitones on either side. No previous chord at the start, none after the end.
  - Place in the code: src/composing/analysis/engravingbridge/regiontoneprimitives.cpp:452-594; tests src/composing/tests/engravingbridge_branch_tests.cpp:713-737,742-759,763-780
  - Evidence: tests
  - Present analysis: no as chord evidence (searched: stepwise bass in joint/)
  - Specification: fully: L2-S28 (bass and inversion), L2-S34 (neighbouring chords), S-50, voice motion facts
  - Tried before: nothing found (searched: stepwise bass)


### A3. The leading tone as the sign of minor, and which cadence signs may vote on the key

In A minor, G sharp is foreign to the signature, and that is exactly why it points to minor. The old analysis was tried on 1,452 passages where a major key and its relative minor compete. With the basic cadence rule the key was right in 60.3 %. Adding the fermata alone made it worse, 57.0 %. Adding a leading tone foreign to the signature gave 67.7 %, and the whole rule, which also counts the Picardy third, gave 75.2 %. A fermata alone therefore misleads; together with the leading tone it helps. The simpler cue, any leading tone at all, has been tried and is nearly worthless, which is what the harvest of 18 December recorded. This sharper form is not the one that was rejected.

- Value: medium
- Place in the plan: step 5.5, 6.6
- Known before this check? New in this form; the fix-plan re-read lists leading-tone presence as ruled out, which is the simpler cue. That raising the leading tone's general weight does harm is already on record.

Details to rebuild from:

- **R12-22: A leading tone foreign to the signature is the best sign of minor** (medium)
  - What it is: With no sharps written, E major to A minor needs a G sharp, while G to C needs only a plain B. The added accidental shows a deliberate cadence to the minor key; the other may just be a passing cadence to the relative major.
  - To rebuild: Find the seven notes of the written signature. In a V-I or V-i pair, if the third of the first chord lies outside them, mark the cadence and give it extra weight (+1.0 beside a base of 1.0). Read only signature and notes, never a chosen key. Examples: signature 0, E to Am marked, G to C not; one sharp, B to Em (D sharp) marked.
  - Place in the code: src/composing/analysis/section/cadencekeyanchor.cpp:37-107,115-160; tests src/composing/tests/cadencekeyanchor_tests.cpp:91-106,212-229,234-245,250-264
  - Evidence: cc_stage4c_iii_report.md 3.2: this cue alone raised right tonic in relative-key regions from 60.3 % to 67.7 %, the largest single gain; recovers BWV 33/6 (A minor)
  - Present analysis: partly: leading-tone cue src/composing/analysis/joint/jointadapter.cpp:139 does not compare with the signature (searched: chromatic, outside signature)
  - Specification: partly: S-46 and L2-S37 have a leading-tone cue, L2-S20/S21 spelled degrees; none separates leading tones inside and outside the signature
  - Tried before: measured in that report. C42: a leading tone already in the scale does not tell a lasting from a passing change; OI-190: the plain cue has a learned weight near zero
- **R02-19: Which cadences tell the home key: a raised leading tone counts, a fermata alone misleads** (medium)
  - What it is: To find the key of the whole piece, let its cadences vote. Closes whose leading tone needs an accidental tell most about a minor home. Phrase endings by themselves mislead, because phrases in minor chorales often close in the relative major.
  - To rebuild: Vote per (tonic, major/minor): 1.0 per authentic cadence, +2.0 if it ends a phrase, +1.0 if the leading tone is outside the written signature, +1.0 x position (0 first, 1 last cadence). Highest sum wins; ties go to the lower pitch class, major first. Then the Picardy rule (R02-20). Confidence = winner's share of all votes. Proposed and never built: a guard against closes on the dominant or subdominant.
  - Place in the code: src/composing/analysis/section/cadencekeyanchor.cpp:100-205; src/composing/analysis/section/cadencekeyanchor.h:23-59,109-116
  - Evidence: Right on 1452 relative-key passages: plain count 55.7 %; base weights 60.3; fermata only 57.0 (bwv365); accidental leading tone only 67.7; that with Picardy 71.6; all 75.2, so the fermata adds 3.6 only once the other two are there. Clear contradictions fell from 34 to 25.3 %. At confidence 0.6 or more: 9.8 % wrong, covering 15 %. bwv33.6 mended, bwv365 not; 47 of the 63 remaining contradictions are closes on V or IV (bwv64.2, 65.2, 65.7, 289) (records/cc/reports/cc_stage4c_iii_report.md)
  - Present analysis: partly: src/composing/analysis/joint/jointdecoder.cpp:434-473 weighs leading tone and fermata per arrival, but does not ask if the leading tone needs an accidental; no key for the whole piece
  - Specification: As open questions: OQ-L2-33 (a key for the whole piece, suggests summed duration, not cadences) and the cue-term arm of OQ-L2-3 with the fermata as covariate. "Leading tone outside the signature" is not named; C42 covers only the diatonic one
  - Tried before: Measured, used only as a hint; as a hard override it failed (records/cc/reports/cc_j_key_ii_redux_report.md)
- **R12-21: How much each cadence should count for the main key, and a trap at phrase ends** (medium)
  - What it is: In a tally of cadences for the main key, later cadences and those with a raised leading tone deserve more. Phrase-end cadences deserve more only in combination: in minor chorales inner phrases often close in the relative major, so counting phrase ends alone made things worse.
  - To rebuild: Each V-I votes 1.0 for its tonic and mode; +2.0 if it arrives at a fermata/phrase end or the piece's end; +1.0 if the leading tone lies outside the signature; + k/(n-1) for the k-th of n cadences. Heaviest tonic+mode wins; sureness = its share. Flat plateau around these numbers (e.g. 2.5,1.5,2.0 is as good).
  - Place in the code: src/composing/analysis/section/cadencekeyanchor.cpp:109-207; tests src/composing/tests/cadencekeyanchor_tests.cpp:171-184,187-196,250-264,295-305
  - Evidence: records/cc/reports/cc_stage4c_iii_report.md 3.1-3.3, Bach chorales without tag, 1452 relative-key regions: plain with recency 60.3 %, phrase ends only 57.0 %, raised leading tone only 67.7 %, both plus Picardy 75.2 %; it contradicts the right key in 25.3 % of clean pieces. BWV 365 (A minor) fails through phrase ends in C; BWV 64/2 reads G for C
  - Present analysis: no (searched: finality, recency, phrase end in joint/); fermata place only, src/composing/analysis/joint/jointadapter.cpp:139
  - Specification: partly: L2-S34 confirms keys by cadential progressions, L3-S9/S16 treat phrase ends; no main-key tally, and beside L2-S31 a piece-level key term is only a named remedy
  - Tried before: measured in the report above; not in DECISIONS or the ledger (searched: Picardy, chromatic leading, structural)
- **R07-05: The piece's tonic found from its cadences alone, with weights** (low)
  - What it is: Collect every dominant-to-tonic step where the leading tone really sounds and let each vote for its key. Phrase-end cadences count most, a raised leading tone that is not in the key signature counts extra, and later cadences count a little more. The winner is the home key.
  - To rebuild: Cadence = chord A of major quality (a seventh allowed), root a fifth above chord B, B major or minor triad, and pitch class rootA+4 sounding in A. Vote = 1.0 + 2.0 if B ends a phrase + 1.0 if the leading tone is outside the signature's seven notes + 1.0 x (index in time order / (n-1)); with one cadence the last term is 1.0. Sum per (tonic, major/minor); ties go to the lowest pitch class, major first. Picardy rule: if the winner is major but the same tonic also has any minor votes, the mode is minor and both sums join. Confidence = winner's share of all votes. It reads chords and notes only, never an inferred key, so no circle arises. Apply it over a whole section or piece, never as one more local term.
  - Place in the code: tools/batch_analyze.cpp:1023-1064, 1171-1176; src/composing/analysis/section/cadencekeyanchor.cpp:35-207
  - Evidence: Weight sweep: 75.2 % of the relative-pair floor recovered against 25.3 % contradiction on clean pieces, stable around that point (cadencekeyanchor.cpp:100-118). Comment in batch_analyze.cpp:1173-1175: about 44 % of its pins wrong, because it takes passing emphases for the home key; D-567 corrects that memory figure to 27.6 % measured.
  - Present analysis: partly: the same cues (leading tone, dominant-tonic bass, tritone, fermata) act locally in joint/jointdecoder.cpp:438-472; no home key of the piece from accumulated cadences (searched joint/: anchor, global, recency, picardy)
  - Specification: partly: L2-S34 (iii) cadential progressions confirming a tonality; L2-S21 the Picardy third is a chord of the minor key. A key for the whole piece is only the open question OQ-L2-33; vote weights by phrase end and by finality are not there.
  - Tried before: D-290: deciding the key from cadences found without the key is falsified at its ceiling, about 50-58 % precision at 18-22 % recall. D-616: a home-key anchor belongs at section scope, not in local scoring. C42: a leading tone does not separate real from passing key changes.
- **R05-05: A cadence votes for its tonic, more loudly at a strong place** (low)
  - What it is: Each cadence counts as a vote for a key. The vote grows with the bass falling from 5 to 1, a resolved leading tone, a dominant seventh, a strong beat, a phrase end or fermata, and the final bar; half, plagal and evaded cadences count for less.
  - To rebuild: vote = 1.0 + 1.0(bass 5-1) + 1.0(leading tone resolves) + 1.0(genuine dominant) + 1.0 x beat weight(0.5 to 1.0) + 2.0(phrase end) + 1.0(final bar) - 0.5 for half, Phrygian, plagal, evaded; floor 0. More evidence never lowers it. A seventh does not strengthen a half cadence. All values are unfitted seeds, phrase end largest by assumption.
  - Place in the code: src/composing/analysis/function/functioncadence.cpp:159-197; src/composing/analysis/function/functioncadence.h:187-209
  - Evidence: none given: "NOT tuned"
  - Present analysis: partly: a fermata-place cadence feature exists but its shipped weight is 0 (joint/jointembeddedartifacts.cpp:139); no final bar, no beat weight on a cadence.
  - Specification: L2-S34 (iii), L2-S37 and OQ-L2-3 (cue term "and the fermata's written position and metric class as covariates"): partly; the last bar is missing there. By-rule discounts per cadence type are ruled out at L3 (L3-S19).
  - Tried before: Fermata location weight 0.082 +/- 0.051 in one fit, 0.000 in all five folds in the other (OI-190). Final bar: not tried.
- **R13-13: How strongly a cadence speaks for its key** (low)
  - What it is: A cadence weighs more as evidence for its tonic when it has bass 5 to 1, a resolving leading tone, a seventh, a strong beat, a phrase end or the last bar, and less when it is a half, plagal or evaded cadence.
  - To rebuild: Vote = 1 (base) + 1 (bass 5-1) + 1 (leading tone resolves) + 1 (genuine dominant: seventh or resolving tritone) + 1 x metric weight of the arrival + 2 (phrase end) + 1 (final bar) - 0.5 if half, Phrygian, plagal or evaded; never below 0. The vote belongs to the arrival chord only. OI-119: a seventh ought to weaken a half cadence, which this formula does not do.
  - Place in the code: src/composing/tests/functioncadence_tests.cpp:146-159,349-368; src/composing/tests/functionoutput_tests.cpp:234-248; src/composing/analysis/function/functioncadence.cpp:159-200
  - Evidence: none given; all weights are hand-set seeds
  - Present analysis: src/composing/analysis/joint/jointdecoder.cpp:467-471 (four cadence signs: leading tone, tritone, dominant-tonic bass, fermata, with fitted weights); no seventh, metric or final-bar sign
  - Specification: L2-S34 (iii) and L2-S37 partly; weights to be fitted by L2-S38
  - Tried before: OI-190 (dominant-tonic bass 0.610 +/- 0.626, tritone pair 0, leading tone about 0); OI-119


### A4. Notes foreign to a key count clearly against it

A key should lose support when notes sound that do not belong to it, not only gain support from those that do. Sharpening this penalty improved the old key reading on both sets it was tried on. One of the two sets ran under the Jazz setting, which is no longer used as a measure; the figure is recorded only as history.

- Value: medium
- Place in the plan: step 5.1 and 7.1 (OQ-L2-3)
- Known before this check? New.

Details to rebuild from:

- **R02-10: A sounding note foreign to a key should count clearly against that key** (medium)
  - What it is: When a C-sharp is heard, D major gains, but G major should also lose clearly. Raising this loss improved both steady passages and passages that change key.
  - To rebuild: Per weighted note: in the candidate scale and in the written signature's scale +1.00; candidate scale only +0.25; written scale only -0.20; neither -0.05. Better values found: -0.60/-0.30 and -0.90/-0.50 for the last two.
  - Place in the code: src/composing/analysis/key/keymodeanalyzer.cpp:235-261; src/composing/analysis/types/analysistypes.h:613-622
  - Evidence: Sharpened: net +57 and +73 passages Baroque, +38 and +68 Jazz; stable 83.87 to 84.45 and changed 29.53 to 31.49 % at the stronger value. Raising the leading-tone weight 0.4 to 1.2 instead: -483/-601 (records/cc/reports/cc_layer3_sweep_report.md 3)
  - Present analysis: yes in kind: src/composing/analysis/joint/jointdecoder.cpp:362-370, notes are chord member, within the key or outside it, with fitted chances
  - Specification: As an open question: OQ-L2-3 arm "elaboration's contribution split by whether its spelled pitch lies in the span's spelled tonality's collection"; L2-S32 stands without the split until measured
  - Tried before: Measured without wiring, never adopted (records/cc/reports/cc_layer3_sweep_report.md 3)
- **R17-02: Notes foreign to the key should count more strongly against it** (medium)
  - What it is: In long passages that stay in one key, the old analysis often named the key a fifth away, although the one note that tells the two apart (C sharp for D against G) was clearly sounding. Counting such foreign notes harder against a key helped in stable passages and in modulations alike; giving the leading tone more weight did great harm.
  - To rebuild: Class every sounding note four ways against a candidate key: in both the written signature's scale and the candidate's; only the signature's; only the candidate's; neither. Old scores: signature-only -0.20, neither -0.05. Better: signature-only -0.60 with neither -0.30, or -0.90 with -0.50. Do not reach the same end by raising the leading-tone weight (0.40 to 1.2 was tested). In a fitted model: let the score contain a term for notes outside the candidate key's scale and let the data set its size.
  - Place in the code: tools/batch_analyze.cpp:7205-7230 (--key-in-neither, --key-in-keysig-only, --key-in-candidate-only, --key-in-both, --key-leading-tone)
  - Evidence: records/cc/reports/cc_layer3_sweep_report.md, sections 1, 3 and 3-SPEC: Baroque 60.83 -> 61.75 (+57) / 62.00 (+73), jazz +38 / +68; stable and modulating passages both improved. Leading-tone weight 1.2: -483 Baroque, -601 jazz. Of 242 clear misses in stable Baroque passages, 85% named a key a fifth away and in 86% the telling note was strongly present (10 of 10 checked in the scores). With a wider context the same weights chose the right key in 17 of 25 cases, so short moments without the telling note were part of the cause. In jazz many remaining cases are modes sharing one set of notes, which no weight can settle.
  - Present analysis: no: src/composing/analysis/joint/jointadapter.cpp:285-324 scores a key against the signature, and notes are scored against the chord (searched: scaleScore, contrast in joint/)
  - Specification: L2-S20 partly (keys are judged through the chords proposed; missing: a direct term for notes foreign to the key, and this measurement)
  - Tried before: swept on the old decoder (above), not adopted; leading-tone ablation barred, OI-141; ledger C42 agrees that the leading tone does not separate real from passing changes


### A5. If a full chord already sounds at the start, later notes are probably passing

When at least three different notes sound together at the start of a stretch, the notes that arrive later are more likely ornaments than new chord members. A comment in the old code records that switching this off raised the cases where the bass was wrongly taken as the root from 25 to 47 in one set and from 13 to 18 in the other. It is not free of cost: on the notation path it was left off because it hurt the dominants in Corelli.

- Value: medium
- Place in the plan: step 5.5, 6.4
- Known before this check? New.

Details to rebuild from:

- **R01-02: A full chord at the start: notes entering later left out of the evidence** (medium)
  - What it is: If at least three different notes already sound when a stretch begins, that chord is judged from them alone, and notes that enter later (passing and neighbour notes) do not blur it. If the start is thinner, everything in the stretch is read.
  - To rebuild: At the start of the stretch count: the distinct pitch classes held over from before, plus each note struck exactly at the start whose pitch class is not among the held ones. (Quirk: notes struck at the start are counted per note, so an octave doubling counts twice; a clean version counts distinct pitch classes.) If the count is >= 3, ignore every note, and its pedal tail, whose onset is strictly later than the start. Otherwise use all. In a rebuild offer it as fitted evidence ("this note enters after a complete chord is already sounding in this stretch"), never as a rule.
  - Place in the code: src/composing/analysis/engravingbridge/regiontonecollector.cpp:~175-215; src/composing/analysis/region/regionanalyzer.h:135-147
  - Evidence: Measured: turning it off on the batch route raised wrong-bass-as-root errors from 25 to 47 (Baroque) and 13 to 18 (Jazz) (src/composing/analysis/region/regionanalyzer.h:135-147). On the notation route it was deliberately off because turning it on regressed Corelli dominants (ARCHITECTURE.md:2312, 2412; STATUS_ARCHIVE.md:861).
  - Present analysis: no (searched: src/composing/analysis/joint/jointfactadapter.cpp, jointdecoder.cpp: notes carry metric class, how approached, tied or not; nothing about entering after a complete chord or place within the stretch)
  - Specification: nearest L2-S23, L2-S25, L2-S32 (duration and metric weight) -> not as such
  - Tried before: OI/ledger: nothing found as a fitted term (searched: lookahead, look-ahead, dense start, excludeLookAhead). cowork_layer1_tone_collection_design.md:167 lists it as a legacy branch to remove, not as an idea to test.
- **R07-01: Full chord already sounding at its start: ignore notes that enter later** (medium)
  - What it is: If at least three different notes already sound when a chord begins, that opening sonority is trusted as the chord. Notes that enter later inside the same stretch are then treated as probable passing notes and left out of the choice of chord.
  - To rebuild: For a candidate stretch, count distinct pitch classes held into its start, plus notes struck exactly at the start whose pitch class is not among the held ones (the old code did not remove duplicates here, so an octave doubling at the start counted twice; count distinct ones in a rebuild). If the count is 3 or more, skip every note whose onset is strictly after the start when weighing the chord. If the stretch then has too few pitch classes to name a chord, retry with sparse admission (minimum 1). As evidence in a rebuilt model: a fitted term lowering the chord-tone chance of a note that enters after a complete sonority. The caller switched it on for whole-score batch analysis only.
  - Place in the code: tools/batch_analyze.cpp:614 (the switch); src/composing/analysis/engravingbridge/regiontonecollector.cpp:168-222 (rule); src/composing/analysis/region/regionanalyzer.h:133-147 (measurement)
  - Evidence: Measured: turning it off gave a severe regression, bass-is-not-root errors Baroque 25 to 47, Jazz 13 to 18 (regionanalyzer.h:140-146).
  - Present analysis: no: the joint analysis weighs every note onset in the span alike, whatever sounded at the start (searched in joint/: lookahead, already sounding, dense, start; read candidateStates and the cadence part of jointdecoder.cpp)
  - Specification: partly: L2-S23, L2-S24, L2-S25 make duration, beat position and voice motion terms of the chord-note decision; none names completeness of the sonority at the span start as evidence.
  - Tried before: Measured as useful in the old analysis (above). Not found as a register entry (searched: excludeLookAhead, dense start, look-ahead).
- **R12-30: If a full chord sounds at the start, later notes do not redefine it** (low)
  - What it is: When three or more different notes already sound as a stretch begins, that is the chord; notes entering later in it are passing. With fewer, listen on, so that broken chords are gathered.
  - To rebuild: Count different pitch classes sounding at the region's start, held notes included, octave doublings once. If 3 or more, ignore later onsets. Otherwise add them. Held notes take the beat weight of the region's start; repeated notes x(1+0.3(n-1)); two or more voices entering together on a pitch class x1.5.
  - Place in the code: src/composing/analysis/engravingbridge/regiontonecollector.cpp:45-395; tests src/composing/tests/engravingbridge_branch_tests.cpp:336-355,391-410; src/composing/tests/note_model_tests.cpp:339-359,404-416
  - Evidence: tests; hand-set
  - Present analysis: not as a rule (searched: dense, lookahead in joint/)
  - Specification: fully, in better form: L2-S23 to L2-S25 judge each note as chord note or ornament
  - Tried before: D-467 (do not rely on the repetition bonus)


### A6. The sustain pedal prolongs what sounds

With the pedal down, struck notes go on sounding. The old code counts them on at 0.3 of their weight until the pedal is lifted, only on the staff that carries the mark, and it ignores the middle and left pedals. The staff limit is a fault: the pedal holds both hands.

- Value: medium
- Place in the plan: step 1.2 (reader), 4.3, 6.5, and the chord track (section C)
- Known before this check? Already known since 12:59 today; this gives the working rule and its weaknesses.

Details to rebuild from:

- **R01-01: Notes held by the damper pedal ring on past their written end** (medium)
  - What it is: When a pedal mark is written, a note released under it keeps sounding until the pedal comes up. A bass note struck on beat 1 and pedalled is still the bass on beat 3. The sostenuto and soft pedals do not do this.
  - To rebuild: Units: 480 ticks = a quarter. Read the pedal lines in the score; skip those whose begin text is the sostenuto symbol (keyboardPedalSost) or soft-pedal symbol (keyboardPedalS). Keep lines with end > start that overlap the stretch, grouped by the staff the mark is attached to (eligible staves only), sorted by (start, end). For each note on that staff whose onset lies between 4 whole notes (7680 ticks) before the stretch and the end of the stretch, and whose written release is before the end of the stretch: among pedal lines with start < written release and end > written release, take the EARLIEST pedal release. Tail = [max(written release, stretch start), min(pedal release, stretch end)). Add weight = tail/stretch length x beat weight at the note's attack x 0.3 (flat, no fading; 0 = off, 1 = as strong as written). The tail also adds to duration and may set the lowest pitch, so a pedalled bass can remain the bass. Applied after the repetition and doubling boosts (R01-03) and before normalising to sum 1. Notes excluded by R01-02 get no tail. Limits to avoid: only the staff carrying the mark is prolonged although a damper pedal holds both hands; no fading, so a long pedal smears one harmony into the next.
  - Place in the code: src/composing/analysis/scoreharvest/metricweights.cpp:130-181; src/composing/analysis/engravingbridge/regiontonecollector.cpp:44-394 (pedal part ~95-150, 262-285, 318-345); src/composing/analysis/types/analysistypes.h:340-344 (0.3)
  - Evidence: Test CollectRegionTonesAddsPedalTailOnlyInsidePedaledRegion (src/notation/tests/notationimplode_tests.cpp:632, score implode_pedal_tail_support.mscx). ARCHITECTURE.md "Milestone B1 Status": a pedalled dyad plus a completing upper note no longer makes a false chord change (jaccard_pedal_support_same_harmony.mscx). ARCHITECTURE.md:2796ff and 2577: known gap, no decay, affects Romantic piano. No evidence for the value 0.3.
  - Present analysis: no for inference (searched: pedal, sustain in src/composing/analysis/joint/, notemodel/). weightedPcView still runs, but only to choose chord-track notes (src/composing/analysis/section/sectionrecordadapter.cpp:355)
  - Specification: S-7 and S-54 (Ruling 59: pedal span published, PEDAL-HELD attribute, written release unchanged); L2-S47: "no L2 statement says whether or how L2 uses the damper-pedal span" -> partly. Not in any specification: leaving out sostenuto/soft pedal; both hands being held; how much a pedalled note counts; fading.
  - Tried before: OI-58 (5): no decay, open; OI-54/OI-4: needs a pedal-dense corpus (OI-38). No measured calibration found.
- **R02-31: Notes held only by the sustain pedal count less** (low)
  - What it is: A note that rings on only because of the pedal still belongs to the harmony, but weaker than a note being held.
  - To rebuild: Multiply the weight of the part of a note that sounds past its written end under the pedal by 0.3.
  - Place in the code: src/composing/analysis/types/analysistypes.h:340-344
  - Evidence: none given
  - Present analysis: no (searched joint/: pedal)
  - Specification: Partly: L0/L1 S-54 (pedal published) and L2-S47 (the consumer builds the pedal-extended set); a weaker weight is not stated
  - Tried before: nothing found on the value (searched: pedalTail)
- **R12-31: Notes held by the damper pedal go on sounding, faintly** (medium)
  - What it is: With the damper pedal down, a note sounds past its written end until the pedal lifts, and still belongs a little to the harmony. The soft and middle pedals do not do this. A broken chord over a held pedal is one harmony.
  - To rebuild: Per staff, read damper pedal lines, sorted by start then end; skip sostenuto, una corda, zero-length lines and staves that do not count. For a note under a pedal add the time from its written end to the first pedal lift on that staff, inside the region, x beat weight of its attack x 0.3 (0 = off). Look back 4 whole notes for attacks. Notes entering later are still ignored if 3 different notes sounded at the start.
  - Place in the code: src/composing/analysis/scoreharvest/metricweights.cpp:131-183; src/composing/analysis/engravingbridge/regiontonecollector.cpp:45-395; tests src/composing/tests/engravingbridge_branch_tests.cpp:362-385,391-410,432-456,461-498,503-525
  - Evidence: tests; 0.3 hand-set, no measurement
  - Present analysis: no for chords and keys (searched: pedal in joint/: only a comment). Yes for the chord track, through src/composing/analysis/engravingbridge/regiontonecollector.cpp from sectionrecordadapter.cpp:355
  - Specification: partly: S-7 and S-54 read the marks and spans; a note beside L2-S47 says no statement tells whether or how the chord choice uses them; OQ-3
  - Tried before: OQ-3; no measurement found (searched: damper, pedal tail, sustain)
- **R14-01: Notes held by the sustain pedal: a pair of small scores, with and without the pedal** (medium)
  - What it is: A bass note played on beat 1 with the pedal down still belongs to the chord on beat 2; the same music without the pedal does not have that bass. A second small score holds C and E under the pedal on beat 1 and adds G on beat 2: that is one C major chord, not two harmonies.
  - To rebuild: FACT: damper-pedal line with start and end; sostenuto lines (begin text keyboardPedalSost / keyboardPedalS) are not damper pedal and are skipped. RULE of the kept-for-now reader: a note is prolonged only by a pedal on its own staff that is down when the written note ends (pedal start < written end < pedal end); it then rings to the earliest such pedal lift, clipped to the span; added weight = (tail length / span length) x beat weight of the note's attack x 0.3 (hand-set); it can become the lowest note; notes are searched back 4 whole notes. TEST A (implode_pedal_tail_support.mscx, 4/4, two staves): bar 1 bass C3 quarter with pedal from bar start to bar 2, upper E4 G4 on beat 2: on beat 2 the notes must include C (weight > 0, length > 0) and E. Bar 2 bass D3 quarter without pedal, upper F4 A4 on beat 2: on beat 2 D must be absent, F present. TEST B (jaccard_pedal_support_same_harmony.mscx): bar 1 pedal throughout, C3 E3 quarter on beat 1 in staff 1, G3 quarter on beat 2 in staff 2, bar 2 silent: one harmony, no boundary at beat 2. Keep both files as tests of the rebuilt note facts.
  - Place in the code: src/notation/tests/notationimplode_tests.cpp:632-662; src/notation/tests/notationtuning_data/implode_pedal_tail_support.mscx; src/notation/tests/notationtuning_data/jaccard_pedal_support_same_harmony.mscx; reader: src/composing/analysis/engravingbridge/regiontonecollector.cpp:98-150,316-342; src/composing/analysis/scoreharvest/metricweights.cpp:131-181
  - Evidence: STATUS_ARCHIVE.md:3398-3415: reading the pedal in boundary finding cut Chopin BI16-1 from 11 regions to 7 (23 to 14 before merging) and removed a false split at tick 4320. The 0.3 has no evidence. Opposite warning: ARCHITECTURE.md:2803-2809, a long pedal can smear old notes over later harmonies in Romantic piano music; a decay model is missing.
  - Present analysis: no for the chord and key choice (searched pedal, damper, sustain in analysis/joint and notemodel). Only the chord track's own note collection reads pedals: regiontonecollector.cpp:98-342 via notationimplodebridge.cpp:642, removed in step 2.
  - Specification: partly: S-54 publishes the pedal span and a PEDAL-HELD mark but keeps written note ends; L2-S47 lets L2 build the prolonged notes; 'no L2 statement says whether or how L2 uses the damper-pedal span' (carried, not decided).
  - Tried before: Tried in the old analysis with the result under evidence (STATUS_ARCHIVE.md Milestone B1); no rejection found (searched pedal tail, damper, sustain pedal in DECISIONS.md, decisions/, ledger, OPEN_ITEMS.md). OI-58 holds the missing decay model.
- **R16-12: The chord track writes held and pedalled notes from the old note collector** (low)
  - What it is: The notes on the chord track include tones held over from before and tones kept ringing by the damper pedal. They come from the old note reader, which is the only place that looks at the pedal marks.
  - To rebuild: For each piece between attacks: collect notes sounding in [start, end) including held-in notes; add pedal tails: written end inside a pedal span on the same staff, continuing to the earliest pedal release after it, weight = tail share x beat weight of the attack x 0.3. The collector returns one tone per pitch class, at its LOWEST sounding octave (so the code comment 'original pitches' is not quite true: upper octave doublings vanish and a melody note can drop an octave). If this local collection is empty, fall back to the tones of the whole harmony. Excludes the two target staves.
  - Place in the code: src/notation/internal/notationimplodebridge.cpp:642-651,1083-1116; src/composing/analysis/engravingbridge/regiontonecollector.cpp:85-345; src/composing/analysis/section/sectionrecordadapter.cpp:355
  - Evidence: Test CollectRegionTonesAddsPedalTailOnlyInsidePedaledRegion (notationimplode_tests.cpp:632). ARCHITECTURE.md records the known gap: a long pedal smears later harmonies, a decay model is missing.
  - Present analysis: no in the chord and key choice (searched joint/: pedal, damper; 0 hits). Yes in the chord track's notes through the old collector.
  - Specification: S-54 and S-7 publish pedal marks with spans; L2-S47 lets the consumer build the pedalled sound. Whether chord choice uses it is 'carried, not decided' beside L2-S47.
  - Tried before: nothing found on the chord track; 0.3 is hand-set


### A7. A move to the subdominant is usually passing, a move to the dominant usually real

When the old analysis believed the music had moved to the key a fourth up, it was right only 28 % of the time; for the key a fifth up, 66 %. The telling note for the subdominant is the flat seventh of the home key: it can merely be the seventh of V/IV.

- Value: medium
- Place in the plan: step 5.5, 6.6
- Known before this check? New.

Details to rebuild from:

- **R02-22: A move to the subdominant is usually only passing, to the dominant usually real** (medium)
  - What it is: When the old finder announced a change to the key a fourth above home, it was wrong nearly three times in four; to the key a fifth above, right two times in three. The sign that should separate a true close in the subdominant is its dominant seventh: C7 to F, not plain C to F.
  - To rebuild: Relation of announced key to voted home, with share right in 414 cases: dominant 49/74 (66 %), subdominant 17/60 (28 %), relative 63/101 (62 %), parallel 1/8, other 36/89 (40 %), home 51/82. Guard: drop a change to home+5 semitones when home confidence is about 0.5 or more, unless the cadence's dominant contains the flat seventh of the new key's dominant (home + 10 semitones; B-flat in C to F). Do not guard the dominant. NOTE: the dossier's formula gives (home+3) semitones, which contradicts its own example of B-flat over C; home+10 is the right note. The seventh test was proposed, never measured.
  - Place in the code: src/composing/analysis/section/localmodulationdetector.cpp:180-208 (where the home comparison is made); src/composing/analysis/section/localmodulationdetector.h:62-92; tools/cc_b_guard_separability.py
  - Evidence: records/cc/reports/cc_b_guard_scoping_dossier.md 3.2-3.5: guard on subdominant 47.0 to 51.0 % right, 33.4 to 31.1 % found; on dominant 45.2/26.8. Mozart K.279/1 and BWV 806 gigue mended; Corelli op01n08a (C minor read as G minor) cannot be
  - Present analysis: partly: src/composing/analysis/joint/jointadapter.cpp:338-372 charges by distance and mode, the same for up a fifth and down a fifth
  - Specification: Partly: L2-S18 cites C39 (separable for subdominant, not dominant). L2-S34 grades change by distance only, which treats V and IV alike; the seventh can enter through its progression term. The direction and the figures are missing
  - Tried before: Scoped and measured; guard never built. Ledger C39


### A8. A cadence is heard over three chords, and the seventh separates V to I from I to IV

G to C is V to I in C but also I to IV in G. The chord before, and a seventh whose tritone resolves, tell the two apart.

- Value: medium
- Place in the plan: step 5.5, 9.2
- Known before this check? New for the inference. Cadence types themselves are in the L3 specification.

Details to rebuild from:

- **R05-02: A dominant seventh or a resolving tritone proves the dominant; a plain V-I and I-IV look alike** (medium)
  - What it is: C to F may be V-I in F or I-IV in C: with plain triads the two are the same music transposed, even down to E rising to F. What tells them apart without knowing the key is a minor seventh on the first chord, or its tritone resolving (leading tone up, fourth degree down to the third).
  - To rebuild: For arrival root t: genuine dominant if (a) the approach chord sounds the note 10 semitones above its own root, or (b) it sounds both t+11 and t+5, and in the same voices t+11 moves to t and t+5 moves to the third of the arrival (t+3 if minor, else t+4). It strengthens a cadence (weight 1.0, unfitted) and is never required: requiring it lost the ordinary plain-triad chorale phrase end (amended 2026-06-26). Presence of the "leading tone" alone is worthless, since every major triad contains its own third. Remaining confusion is reduced by demanding a phrase end (a passing I-IV is mid-phrase).
  - Place in the code: src/composing/analysis/function/functioncadence.cpp:72-75,126-157,250; src/composing/analysis/function/functioncadence.h:33-65
  - Evidence: Comments name an earlier detector that false-fired on I-IV and I-V through mere presence; amendment dated 2026-06-26.
  - Present analysis: partly: four cadence features exist (leading tone, tritone pair, dominant-tonic bass, fermata place; joint/jointweights.cpp:33, jointadapter.cpp:139), but the shipped weights are 0.017, 0, 0, 0 (jointembeddedartifacts.cpp:139), so they hardly act; the approach chord's own seventh is not one of them, nor the same-voice fall to the third.
  - Specification: S-46 (leading tone resolving, same voice), S-47 (fourth and seventh in the approach), S-45, S-49, L2-S34 (iii): partly. Not held: the explicit statement of the I-IV / V-I ambiguity, and the fourth degree falling to the third as a resolution.
  - Tried before: OI-190: two fits disagree on which cadence feature matters (tritone pair 0.314 +/- 0.046 in one, exactly 0 in the other; leading tone 0.007 +/- 0.029). C42: a leading tone does not separate real from passing key changes. The resolving form with the fall to the third was not measured.
- **R05-03: Approach chord, dominant, tonic: a cadence is heard over three chords** (medium)
  - What it is: V-I counts as a cadence only when a preparing chord (IV, ii, Neapolitan or bVI) comes before the dominant. A 6/4 chord over the dominant's bass is skipped when looking for that preparing chord.
  - To rebuild: Preparing chord relative to tonic t: root at t+5, t+2, t+1 or t+8, any quality; otherwise any chord other than tonic and dominant whose root motion into the dominant is licensed by the progression list. Missing preparation = no authentic, half, deceptive or evaded cadence (plagal needs none). Skip rule, authentic only: previous chord is a major/minor triad on t with its fifth in the bass, dominant in root position, same bass note: then test the chord before it. Consequences to improve on: I-V-I and I6/4-V-vi give no cadence. Use as graded evidence, not as a gate.
  - Place in the code: src/composing/analysis/function/functioncadence.cpp:82-96,261-281,322-328,360-362,460-466
  - Evidence: none given in the comments beyond "requires the sequence"; the literature is cited (Caplin).
  - Present analysis: no (searched: predominant, pre-dominant, preparation in joint/; the transition table reads adjacent pairs, joint/jointadapter.cpp:369). The kept display detector also reads pairs only (section/sectioncadencedetection.cpp:80-140).
  - Specification: L3-S16 (2) publishes "the pre-dominant span" as a cadence feature: held for naming cadences. For choosing chord and key: only as the unmeasured "cadential-formula term" named at DP-O (OQ/open; L2-S49, catalog-key Ruling 2). L3-S20 covers the 6/4 without collapsing it.
  - Tried before: nothing found as a measurement (searched: cadential-formula, predominant, DP-O in DECISIONS.md, OPEN_ITEMS.md, open_items/)
- **R13-10: The leading tone must actually resolve in its own voice, not merely be present** (low)
  - What it is: A cadence is heard when the leading tone moves up to the tonic in the same voice. Finding a note a semitone below the arrival is not enough: C to F has one too, the E, and may be no cadence at all.
  - To rebuild: In the chord before the arrival some voice sounds the note a semitone below the tonic, and the SAME voice sounds the tonic at the arrival. Stronger sign (a genuine dominant): the dominant has its minor seventh, OR it has both the 7th and 4th degrees and in the same voices 7 goes to 1 and 4 goes to 3 (minor third if the arrival is minor). A plain V triad has no 4th degree, so this second sign separates V7-I from I-IV.
  - Place in the code: src/composing/tests/functioncadence_tests.cpp:257-297; src/composing/analysis/function/functioncadence.cpp:49-157
  - Evidence: Header notes that testing mere presence gave false cadences on I-IV and I-V; no figures in the tests.
  - Present analysis: partly: src/composing/analysis/joint/jointdecoder.cpp:467-471 (leading tone then tonic, by presence, not in one voice); src/composing/analysis/section/sectioncadencedetection.cpp:109-119 uses chord degrees only
  - Specification: L0/L1 S-46 fully (LEADING-TONE-RESOLVES, same voice), read by L2-S37 and L3-S21; the 4-to-3 half is not in S-46
  - Tried before: D-336 (presence rejected); OI-190 (the leading-tone feature got weight about 0: 0.007 +/- 0.029, measured for presence); C42
- **R13-11: By its chords alone, V-I in one key is the same as I-IV in another** (low)
  - What it is: G to C is V-I in C and equally I-IV in G. The two chords cannot tell which; only a seventh, the end of a phrase or the surrounding key can.
  - To rebuild: Any cadence test that looks at two plain triads without knowing the key gives the same score to V-I in T and I-IV in the key a fifth above T. Separate them with (a) the dominant's seventh or resolving tritone, (b) the arrival being a phrase end, (c) the key around it. Tests: C-F mid-phrase is no cadence; the same pair at a phrase end does pass the pair test and must be settled by the key; V-I and I-IV transposed get identical votes.
  - Place in the code: src/composing/tests/functioncadence_tests.cpp:237-253,388-443; src/composing/analysis/function/functioncadence.cpp:214-286
  - Evidence: Proved by transposition in the test.
  - Present analysis: src/composing/analysis/section/sectioncadencedetection.cpp:109 and joint/jointdecoder.cpp read chords inside a chosen key
  - Specification: L3-S15 and L3-S16 mostly (cadence only at a decided phrase end, chords read in the arrival's key); the fact itself not stated
  - Tried before: D-336; C36, C42


### A9. A well-known progression helps a doubtful chord, and a sequence signals a moving key

If one chord in a circle of fifths is unclear, the pattern around it can decide it. It may help only where the notes leave doubt: letting it overrule a clear chord was measured and did great harm (see section D).

- Value: medium
- Place in the plan: step 5.5 (as a candidate method, DP-O)
- Known before this check? Partly known: the plan saves harmonic sequences and keeps the catalogue, but no step tries either as evidence.

Details to rebuild from:

- **R05-17: A known progression helps to choose a doubtful chord** (medium)
  - What it is: If the surrounding chords fit a known pattern such as ii-V-I, a doubtful chord is more likely the one that completes the pattern. It may only pick among readings already in play, never invent one. If a settled chord contradicts the pattern, that is evidence against it, stronger for clearer patterns.
  - To rebuild: Match catalogue entries exactly against the chord row (doubtful places use their top reading). Doubtful place inside a match: support the first candidate with the matching root and quality, weight = the match's strength. Settled place whose root or triad type differs from the entry's step (tonic + step offset): objection of that strength, unless the difference is a recognised substitution. Only chord-degree entries count, not bass or melody patterns. NB with exact matching the objection can never occur; it needs tolerant matching.
  - Place in the code: src/composing/analysis/progression/progressionrecognizer.cpp:121-156,300-359; src/composing/analysis/progression/progressionrecognizer.h:145-171,203-244
  - Evidence: 718 movements: matches cover 5.4 % of the music, precision/recall on cadence spans about 17/15 %, objections 0 (STATUS_ARCHIVE.md, session 21q)
  - Present analysis: no (searched: vocabulary, progression, schema in joint/)
  - Specification: Open: catalogue term is a named candidate at DP-O (catalog-key Ruling 2, 2026-11-06); L3 publishes the matches only.
  - Tried before: Exact matching built and measured as above; its effect on chord choice never measured. D-509.
- **R05-18: A progression repeated at another pitch signals a moving key** (medium)
  - What it is: When the same chord pattern returns step by step at another pitch, the key is moving, even with no cadence. More repetitions say it more strongly.
  - To rebuild: Among matches of the SAME catalogue entry, ordered by start: a run of 2 or more, not overlapping, whose first roots differ by a constant shift (1 to 11 semitones, never 0; the first gap fixes it). Gaps between the matches are allowed. Output: name, shift, extent, number of statements, strength = highest in the run. One match of an entry that is sequential inside (circle of fifths, Monte, Fonte) is not a sequence. Always publish. Intended use: supports or tempers a cadence's key vote; stands in for the cadence where there is none, weighing less than a cadence.
  - Place in the code: src/composing/analysis/progression/progressionrecognizer.cpp:360-420; src/composing/analysis/progression/progressionrecognizer.h:246-262
  - Evidence: user correction 2026-07-02: evidence is never discarded (replacing "only where no cadence exists"); D-494: music that avoids cadences otherwise stays in the old key
  - Present analysis: no (searched: sequence, transpos in joint/)
  - Specification: Open: beside L2-S49 (Ruling 1, 2026-10-07) as "the named remedy to try", belongs to DP-O; details in D-504, D-505.
  - Tried before: never measured against key accuracy
- **R13-24: Recognising named progressions, sequences and style in a finished analysis** (low)
  - What it is: The program finds progressions such as ii-V-I, also with a tritone substitute (Dm, D flat 7, C), sees a sequence when the same pattern returns at other pitches (ii-V in C, D and E), and estimates from this which musical style the piece leans to.
  - To rebuild: Match catalogue entries, exact and whole, at every position; longer match first; the numeral itself is never rewritten, a substitution is only noted. SEQUENCE: at least 2 statements of the same entry one after another at a constant transposition; report step, span and count (ii-V in C, D, E = step +2, count 3); one statement alone gives none. STYLE: seed each of the idioms 0.2; E = sum of match strengths; a = E/(E+1); weight = (1-a) x seed + a x share of the evidence. Strength of a match = the LARGEST weight among the entry's idioms (not the sum) x 0.5 if the mode contradicts x 0.5 if the entry is defined by its bass or melody line (such as the Prinner, bass 4-3-2-1) but only its chords were matched. An unsettled chord inside a match gets a hint for one of the readings already listed; an exact match changes nothing.
  - Place in the code: src/composing/tests/progressionrecognizer_tests.cpp:58-379; src/composing/analysis/progression/progressionrecognizer.cpp
  - Evidence: none given; numbers hand-set
  - Present analysis: partly: src/composing/analysis/vocabulary/harmonicvocabulary.cpp (recognise: ii-V-I, tritone substitute, bass-line entry, longer first); no sequence and no style estimate
  - Specification: partly: beside L2-S49, Ruling 1 names transposed repetition as a remedy to try if sequential passages fall short; L3-S37 allows the catalogue
  - Tried before: D-502 to D-507, D-509, D-542; never measured as evidence for the key
- **R17-26: Recognise named progressions and sequences, using rival chords too** (low)
  - What it is: Known progressions, and patterns repeated at other pitches, are searched in the decided chords; a rival chord may fill a gap in the pattern, but no chord is invented for it.
  - To rebuild: Search the catalogue over decided chords in the local key; at a member that differs, accept a kept rival with the required root and quality. Sequence = at least 2 transposed statements of one pattern; may count as evidence for a passing key (D-494).
  - Place in the code: tools/batch_analyze.cpp:4092-4160
  - Evidence: none given in this code
  - Present analysis: src/composing/vocabulary/harmonicvocabulary.* (the catalogue stays; no recogniser in joint/)
  - Specification: L2-S34(iii) partly (successions scored; missing: recognition of named progressions); D-504, D-505, D-507, D-509
  - Tried before: D-504 to D-509; compared with a reference by tools/compare_progressions_oracle.py
- **R05-19: The score shows its own harmonic language; the setting is only a first guess** (low)
  - What it is: Which kinds of progression a piece uses is counted from the piece itself. The user's choice is only the starting point and fades as evidence gathers. Patterns of a language the piece speaks then count more.
  - To rebuild: Five idioms (diatonic functional, chromatic functional, seventh-chord functional, triadic modal, chromatic coloristic). Count each match's score for every idiom of its entry; E = total; a = E/(E+1.0); weights = (1-a) x starting weights + a x counted shares, both normalised; equal start = 0.2 each. Strength of a match = score x LARGEST weight among its idioms (not the sum) x 0.5 if the entry's mode contradicts the local mode x 0.5 if the pattern is really defined by its melody or bass but only the chords were matched. Accept if > 0. Forward only: the weights never influence their own count. Values unfitted, only directions fixed.
  - Place in the code: src/composing/analysis/progression/progressionrecognizer.cpp:28-119,181-184,218-272; src/composing/analysis/progression/progressionrecognizer.h:79-136
  - Evidence: D-503 ratified; no measurement
  - Present analysis: no (searched: idiom in joint/)
  - Specification: Not in L2/L3 as a rule; travels as an open candidate with DP-O (catalog-key Ruling 2).
  - Tried before: D-503, D-507, D-293; never measured


### A10. A misspelled diminished seventh or augmented chord is named by where it goes

The same four keys on the piano can be four different diminished sevenths. When the spelling is wrong, the chord that follows shows which note was the leading tone and so names the root.

- Value: medium
- Place in the plan: step 5.4
- Known before this check? New. L2-S10 does not reach the case.

Details to rebuild from:

- **R04-02: When spelling fails, the resolution names the root of a symmetric chord** (medium)
  - What it is: Composers and engravers often write a diminished seventh for convenience, so the written notes can point to the wrong root. Then the next chord tells: the right root is the one that lies a half step below the root of the chord it resolves to (or is confirmed as leading-tone chord by a cadence). If several or no roots fit, it should be left as undecided, not guessed.
  - To rebuild: Only for a symmetric chord whose spelling is absent, mixed or contradictory. Pool all rotations (distinct root+quality, not only the best two). (1) Test each against the next decided chord: diminished root a semitone below a major/minor target; major a fifth above its target; half-diminished a fourth below a major target. If exactly ONE rotation fits, take it. (2) Else, if exactly one rotation has its root a semitone below the tonic of a cadence found in the stretch, take it. (3) Else carry all as equal rivals. In the rebuild: a rotation reached only by enharmonic respelling must be admissible, with a cost, so that the progression term can choose it.
  - Place in the code: src/composing/analysis/function/functionresolver.cpp:282-341; src/composing/analysis/function/functionprogression.cpp:91-123; src/composing/analysis/chord/chordslicedecoder.h:391
  - Evidence: Design text cowork_layer5_function_design.md section 5.5; none measured in the code. D-608 shows most such chords stayed undecided on the notes alone.
  - Present analysis: partly: chords are compared by sounding pitch, so any rotation can win and the counted table of chord moves (jointtables t1, e.g. VII Dim7 -> I) favours the resolving one; no explicit rule or tie report
  - Specification: partly, and there is a gap: L2-S34 (iii) reads the progression, but L2-S10 admits as chord tone only a note whose SPELLING is in the chord, so the resolving root of a misspelled diminished seventh is not reachable at all. Allowing enharmonic equivalents is an open question (share of OQ-L2-1); enharmonic pivots OQ-L2-17. The words symmetric, diminished seventh and rotation do not occur in the L2 file
  - Tried before: built, never effective: the arm fired 0 of 29080 times (OI-104), because the chords never reached it as rotations. An enharmonic cost was declined for now beside L2-S10 (2026-10-07) for lack of evidence that misspelling is common
- **R13-01: Root of a diminished seventh or augmented triad read from how it is written** (medium)
  - What it is: A diminished seventh or an augmented triad sounds the same whichever note is the root; the written note names say which it is. G sharp-B-D-F is rooted on G sharp, but F-A flat-C flat-E double flat on F; C-E-G sharp is rooted on C, but E-G sharp-B sharp on E.
  - To rebuild: Applies only if ALL pitch classes of the symmetric chord sound: full diminished seventh (4 pcs a minor third apart) or augmented triad (3 pcs a major third apart). A plain diminished triad is not symmetric and is excluded. Put each written name on the line of fifths (C=0, +1 per fifth up, G#=+8, Ab=-4). Diminished seventh: sorted positions must have adjacent gaps of exactly 3; root = the SHARPEST-spelled note (largest position). Augmented triad: adjacent gaps exactly 4; root = the FLATTEST-spelled note (smallest position). If a spelling is missing, if one pitch class is written two ways, or if the gaps are wrong (contradictory spelling): give no verdict and leave the choice to the other evidence. When it does give a verdict, it replaces a rotation preferred by the key, and the other rotations of the same chord are no longer counted as rivals when confidence is measured. Test cases: G#-B-D-F -> G# dim7; F-Ab-Cb-Ebb -> F dim7; C-E-G# -> C aug; E-G#-B# -> E aug; C major untouched; B-D-F untouched.
  - Place in the code: src/composing/tests/decode_chord_tests.cpp:109-114,1038-1200; src/composing/analysis/chord/chordslicedecoder.cpp:556-760 (spelling pin)
  - Evidence: Synthetic tests only; decisions D-608 records the rule itself desk-checked as sound.
  - Present analysis: partly: src/composing/analysis/joint/jointprimitives.cpp:452 weighs each note's spelling against the key, so it helps the right key win, but membership is by pitch class (jointprimitives.cpp:238-277) and the root of a symmetric chord is never read from the chord's own spelling
  - Specification: L2-S10 partly (membership by spelled pitch class implies it; no statement names symmetric chords or this root rule)
  - Tried before: D-608: the pin almost never fired in the old decoder, because that scorer rarely chose diminished chords and had no four-note diminished-seventh type; never measured in the joint analysis
- **R03-09: Which of the four roots a diminished seventh has** (low)
  - What it is: A diminished seventh chord divides the octave evenly, so any of its four notes could be the root. A clue: the seventh of the true chord is usually the note that lies outside the key signature's notes, or the spelling tells.
  - To rebuild: Diminished shape: if root, minor 3rd, dim 5th and dim 7th are all >0.20 and the 7th is outside the key signature's seven notes, +0.75. Do not apply when the notes are explained by a dominant 7th (counterexample {C#,E,F#,A#} = F#7). (A weight here is a note name's summed duration x beat strength in the span; "sounds" means weight >0.05 unless another threshold is given. All constants are hand-set unless said otherwise.)
  - Place in the code: src/composing/analysis/chord/chordanalyzer.cpp:546-585,1456-1465
  - Evidence: comment, counterexample above; docs/scoring_model.md B3
  - Present analysis: no direct cue (searched: Dim7, symmetric in joint/); it can only choose by key and progression tables
  - Specification: L2-S1, L2-S10 fully for spelled scores (spelled root), L2-S30 rivals; the key-signature cue for respelled scores is not stated
  - Tried before: trial 2026-06-05: suppressing it broke 6 Jazz catalogue entries and one Bach chorale snapshot; OI-14, D-638 (proper cure is a spelling-aware root), D-191
- **R04-01: Spelling names the root of a diminished seventh or an augmented triad** (low)
  - What it is: A diminished seventh or augmented chord sounds the same from every one of its notes, so ear and keyboard cannot name its root, but the written notes can: G sharp-B-D-F is a chord on G sharp, F-A flat-C flat-E double flat is the same sound on F. The lowest note of the written stack of thirds is the root. If one pitch is written two ways at once, or the stack is not clean, the spelling is not trusted.
  - To rebuild: Trigger: all notes of the symmetric set sound in the stretch: r,r+3,r+6,r+9 (a plain diminished triad without the seventh is NOT symmetric and is left alone) or r,r+4,r+8. Take each pitch class position on the line of fifths (C=0, G=+1, F=-1). Give up if any has no valid spelling or two notes of one pitch class are spelled differently. Sort; neighbours must be exactly 3 apart (diminished seventh) or 4 apart (augmented). Root = sharpest end for the diminished seventh, flattest end for the augmented triad. The bass note does not move when the root is renamed. The other rotations then count as the SAME reading: leave them out of the runner-up comparison and of the list of rivals. Otherwise the ordinary (key-dependent) choice stands. DETECT the set from the sounding notes, not from an already chosen diminished/augmented quality (the old gate).
  - Place in the code: src/composing/analysis/chord/chordslicedecoder.cpp:556-689,716-745; src/composing/analysis/chord/chordslicedecoder.h:88-103,265-285
  - Evidence: Worked cases in comments: G sharp-B-D-F is G sharp; A flat-C flat-E double flat-G double flat is A flat. Rule checked by hand on bwv272 (F=-1,D=2,B=5,G sharp=8).
  - Present analysis: partly: joint reads each note's spelling only against the key (jointdecoder.cpp:300-369, spellingBin in jointprimitives.cpp:452); chord members are matched as sounding pitch classes (memberPcs), so no direct "stack of thirds" test inside the chord
  - Specification: fully in effect: L2-S10 and L2-S32 (membership by spelled pitch; term may not read an unspelled pitch where the spelling exists), L3-S2 (spelled root). Not named: the sibling rotations as one reading, and what to do if the spelling contradicts itself (see R04-02)
  - Tried before: D-608 (cowork_eg1_premise_checks.md PC-1): the pin practically never fired, because it waited for the chord to be called diminished first: of 324 diminished-seventh places 278 were left undecided by the chord step, and of the 214 that ended with a name only 4 were called diminished (Major 121, Minor 49, half-diminished 29); 0 re-rootings in the corpus (cc_phase5b_step4_report.md). The spelling rule itself was sound where reached. OI-14 and OI-15 still open
- **R13-19: Two chords with the same notes, settled by what comes next** (low)
  - What it is: A-C-E-F sharp can be A minor sixth or F sharp half-diminished; choose the one that leads normally into the next chord. C or A minor: the one that gets the cadence. A diminished seventh: the root that resolves up a semitone into the next chord. If that does not decide, say so.
  - To rebuild: Same notes: if exactly one reading makes a normal root motion (R13-14) into the next chord, take it; both or neither -> bass lean (R13-20) -> open. Relative pair: larger sum of cadence votes (R13-13) for each root as tonic; equal -> bass lean -> open. Close readings: points = 1 (normal from previous) + 1 (normal into next) + 1 (its root receives a cadence); take the higher if the difference > 0.5; else lean; else open. Symmetric chord: the ONE rotation resolving as leading-tone or applied chord into the next (G# dim7 to A minor); else the one rotation a semitone below a cadence's tonic; else open. Cases: Am6/F#half-dim7 before Eb -> F# half-dim7; before a chord both can reach -> open.
  - Place in the code: src/composing/tests/functionresolver_tests.cpp:52-183,257-377,589-598; src/composing/analysis/function/functionresolver.cpp:238-345
  - Evidence: none given; weights hand-set
  - Present analysis: src/composing/analysis/joint/jointadapter.cpp:367-410 and jointdecoder.cpp (succession weighed over the whole passage)
  - Specification: L2-S34 and L2-S41 to S43 fully for the principle (succession weighed, rivals and ties published)
  - Tried before: D-383 (deciding chords from progression did harm where the chord was already clear); C11


### A11. When the bass part rests, the lowest note is not the bass

If only one or two high notes sound, the lowest of them is an upper voice. It should not be read as the bass of an inverted chord.

- Value: medium
- Place in the plan: step 5.5, 6.3
- Known before this check? Already in the fix-plan re-read (its item 1d).

Details to rebuild from:

- **R03-13: No real bass when the bass part is resting** (medium)
  - What it is: When the bass part rests and only two different notes sound high up, the lower of them is just a melody note. It should not be taken as the bass, so the chord should not be called an inversion because of it.
  - To rebuild: If at most 2 different note names sound (>0.05) and the lowest pitch is above middle C (MIDI 60): (1) try each sounding note as the bass; (2) give no credit for an inversion from bass motion or a kept root. With 3 or more different notes, leave as usual. A better rebuild would ask whether the part that normally carries the bass is silent, instead of the fixed middle C. (A weight here is a note name's summed duration x beat strength in the span; "sounds" means weight >0.05 unless another threshold is given. All constants are hand-set unless said otherwise.)
  - Place in the code: src/composing/analysis/chord/chordanalyzer.cpp:1231-1253,1308-1320
  - Evidence: Corelli op01n08d bar 2 beat 3: G5+B4 with the continuo resting; the annotators write V in root position, not V6
  - Present analysis: no (searched: register, middle c, lowest, 60 in joint/): bass is always the lowest struck note
  - Specification: L2-S28 partly: the bass is a decision with fitted weights, but only against the lowest sounding pitch; nothing says that pitch counts less when the bass part rests or the register is high
  - Tried before: D-221 (recorded as living, legacy only); no measurement of its size found


### A12. A thin downbeat belongs to the full chord that follows within the beat

In a waltz the left hand gives a single bass note on beat one and the chord on beat two. They are one harmony.

- Value: medium
- Place in the plan: step 5.5
- Known before this check? New.

Details to rebuild from:

- **R06-04: A thin bar opening belongs to the full chord that follows within a beat** (medium)
  - What it is: When a bar opens with only one or two different notes, such as a bass note, and a full chord enters within one quarter note, the bar is read as beginning with that chord. Typical case: bass on beat 1, chord on beat 2, as in a waltz or mazurka accompaniment.
  - To rebuild: Per bar, after its spans are set: if there are at least two spans, the first starts at the bar start, the first has fewer than 3 different pitch classes, the second has 3 or more, and the second starts no later than 1 quarter note (480 ticks, whatever the meter) after the bar start: delete the first, move the start of the second to the bar start and collect its notes over the whole stretch. Unconditional: it does not check that the opening notes fit the chord, and it keeps the chord name already found.
  - Place in the code: src/composing/analysis/section/sectionanalyzer.cpp:729-742
  - Evidence: none given (no comment). The quarter-note limit is hand-set.
  - Present analysis: partly: a span may cover both moments if the score is best, at most 4 moments (src/composing/analysis/joint/jointdecoder.cpp); nothing states that a thin downbeat leans forward
  - Specification: partly: L2-S11, S12 (boundaries favoured by metric strength, fitted), L2-S28 (structural bass), L2-S32 (coverage). The case itself is not named.
  - Tried before: nothing found (searched: opening bass, measure opening, carried opening, oom, broken chord). Related: C32, C38 and D-319, D-328 on arpeggios (collecting notes and deciding again does not recover the root).
- **R14-08: Chopin Mazurka BI 16 no. 1: the opening bar is one G major chord** (low)
  - What it is: Bass note on beat 1 and chords on beats 2 and 3 form one harmony, G major, not three. Repeating slices with the same chord must be joined.
  - To rebuild: BI16-1.mscx from 1/8 to 7/8: exactly one harmony, root G, major. Adjacent slices with the same root and quality are joined, their notes united and the bass taken again from the union.
  - Place in the code: src/notation/tests/notationimplode_tests.cpp:744-763
  - Evidence: ARCHITECTURE.md:4643-4650,4700-4711: bass and chord have no notes in common, so the comparison split them; confirmed by looking at the score. Note: STATUS_ARCHIVE.md:3412-3415 reports the wider opening (480-4800) as one 'Dadd11', so only bar 1 was checked.
  - Present analysis: no test on the present analysis (searched BI16 in src and tools: this file and a registry only). Joining: neighbours with the same chord may still occur (plan section 2.B.6).
  - Specification: fully: L2-S14 (no two equal neighbours); accompaniment patterns under L2-S28.
  - Tried before: Old analysis: solved by joining; nothing against it found (searched BI16).
- **R06-03: One or two notes on their own are read with the neighbouring chord, the next chord first** (low)
  - What it is: When only one or two different notes sound between two clear chords and they all belong to a neighbouring chord, they are heard as part of it. The chord that follows is tried before the chord that came before. But a single note that is just the root of the neighbour does not count as proof: then the key decides. A suspended chord never lends itself in this way.
  - To rebuild: Stretch not yet given a chord, with fewer than 3 different pitch classes. A neighbour supports it when: neighbour is not sus2/sus4; every note is a chord tone of it; and at least one note is its root or its bass. Extra condition with exactly 1 pitch class: it must not be the root (a lone third or fifth does count). Order: (1) next chord if it supports; (2) previous chord if it supports; (3) analyse the notes alone in the previous span's key, then in the next span's key, using the two-note rules (R06-05) if the chord analyser gives nothing; (4) previous then next if it supports without the lone-root exception; (5) see R06-07. With 3 or more pitch classes start at (3).
  - Place in the code: src/composing/analysis/section/sectionanalyzer.cpp:253-285, 431-477, 505-579
  - Evidence: Comment 526-531: a lone root "carries no quality information - the diatonic shape from the key context is more reliable"; a third or fifth identifies the quality. Related human-checked places: Corelli op. 1 no. 8/iv, bars 1, 6, 8, 10, 11 (test CorelliOp01n08dOpeningAndSparseLateBeatsDoNotSmearPreviousChord: the lone G in bar 1 beat 3 is V, not a continuation of i).
  - Present analysis: partly: the joint choice covers thin events with chords from the context, but the root must be struck in the span (src/composing/analysis/joint/jointdecoder.cpp:517), and no direction (next before previous) or lone-root rule exists
  - Specification: partly: L2-S30 (chord terms read neighbouring spans), L2-S10 (root or third may be missing), L2-S32. Missing: preference for the following chord, and that a lone third or fifth says more than a lone root.
  - Tried before: Not measured on its own. ARCHITECTURE.md D-GAP: 3 real regressions with the Baroque setting were put down to bar-splitting and gap-insertion as a whole, not to its settings. D-215: a root-continuity bonus gated on a thin predecessor is a dead end.


### A13. The chord is more likely to change where most voices attack together

When nearly all parts strike a new note at the same moment, a new chord is more likely than when one inner voice moves alone. No measurement was found.

- Value: medium
- Place in the plan: step 5.5, 6.8
- Known before this check? New.

Details to rebuild from:

- **R01-14: A chord change is likelier where most voices move or attack together** (medium)
  - What it is: When most voices strike a new note at the same moment, a new chord is likely there; when only one voice moves, it is more likely a passing note. The old reader asked that a sure chord start on a beat, last a beat and be struck by most staves.
  - To rebuild: Old rule: a sure chord needs (a) start on a beat, (b) length at least the scaled beat of R01-13, (c) at least max(1, round(0.75 x mean active staves)) staves taking part, (d) enough score (R01-13). A candidate stretch is simply the span between two neighbouring points where any note starts or stops; every candidate meeting all four is placed, and no stretch is lengthened despite the name "greedy expand". (Quirk: the comment says staves that sound, but the count effectively takes staves that STRIKE a note in the stretch.) Rebuild as fitted boundary evidence, not a gate: at each candidate point, share = voices striking there / voices sounding there; feed it to the boundary factor beside beat strength and fermata, with a hold-out test; normalise by voices so solo writing is not favoured.
  - Place in the code: src/composing/analysis/harmony/harmonicsegmenter.cpp:81-143, 575-937; src/composing/analysis/harmony/harmonicsegmenter.h:57-72
  - Evidence: no isolated measurement of the participation condition
  - Present analysis: no: the boundary factor reads beat class and fermata only (src/composing/analysis/joint/jointdecoder.cpp; searched: staves, voices, simultaneous, participat)
  - Specification: L2-S12 covers metre only -> not (searched in L0/L1 and L2: number of voices, how many voices, voices move/attack/begin, participat)
  - Tried before: nothing found (searched: participat, voices attack in open_items, ledger, DECISIONS)


### A14. A passing chord is heard against the harmony of the last strong beat

On a weak beat, comparing with the last strong beat's chord tells more than comparing with the passing chord just before.

- Value: medium
- Place in the plan: step 5.5 (DP-O)
- Known before this check? New.

Details to rebuild from:

- **R04-13: Hear a passing chord against the harmony of the last strong beat** (medium)
  - What it is: A chord between two beats is heard inside the harmony set by the last strong beat, not only as the successor of whatever sounded just before. In I - passing chord - I in first inversion, the reference stays I.
  - To rebuild: Strong moment = beat weight at least as high as both neighbouring moments (edges count as lower outside; equal weights all count as strong; no threshold). Prevailing harmony of a moment = the decided chord at the nearest strong moment at or before it that has a decided chord. Judge an unsure moment by motion from that harmony, or as staying in it, and by motion into the next decided chord, skipping undecided moments. In a joint model: a term linking a chord on a weak position to the last chord on a strong position as well as to the direct neighbour, or allowing the link to skip a weak chord.
  - Place in the code: src/composing/analysis/function/functionprogression.cpp:145-188; src/composing/analysis/function/functionprogression.h:203-242; src/composing/analysis/function/functionresolver.cpp:174-181,217-229
  - Evidence: "the harmony a passing/neighbour figure is heard against"; no measurement of its own. Used in 1038 tie-breaks (Baroque, STATUS_ARCHIVE session 22w), accuracy not reported
  - Present analysis: no: each chord is linked only to the one directly before it (jointdecoder.cpp decodePiece; tables keyed on the previous class). Searched joint/: prevailing, strong, skip
  - Specification: no, only as an open question: L2-S31 allows terms on directly adjacent chords only; its note records that longer flat chains are unmeasured, under FRAMEWORK.md DP-O (open). S-34/S-35 supply the beat classes. The strong-beat reference is not named. Searched: prevailing, passing chord, prolong, skip
  - Tried before: nothing found for a strong-beat link (searched DECISIONS, OPEN_ITEMS, ledger: prevailing harmony, passing chord, skip). Ledger C29 warns against rewarding the mere continuation of a root; C32 that one continuity rule cannot serve all accompaniment figures
- **R13-16: The prevailing harmony is the last chord on a locally strong beat** (low)
  - What it is: To know what harmony a weak moment belongs to, look back to the last chord that fell on a beat stronger than its neighbours, skipping places without an answer.
  - To rebuild: Prevailing chord at i = nearest slice at or before i that has a definite chord and whose metric weight is >= both neighbours' weights; none = no prevailing chord. Next function = the first later slice with a definite chord.
  - Place in the code: src/composing/tests/functionprogression_tests.cpp:209-271; src/composing/analysis/function/functionprogression.cpp
  - Evidence: none given
  - Present analysis: src/composing/analysis/joint/jointdecoder.cpp (whole passage; beat strength enters the boundary weight)
  - Specification: L2-S12 and L2-S7 fully by weighing
  - Tried before: nothing found (searched: prevailing harmony, local maximum)


### A15. A lone fifth degree in minor means V, not a minor v

When only the note E, or E and B, sounds in A minor, a musician supplies G sharp. The present analysis' behaviour at the two named places has not been checked. They are Corelli op. 1 no. 8, bar 1 beat 3, and Chopin op. 30 no. 2 at tick 23040.

- Value: medium
- Place in the plan: step 5.5 (passages with few notes)
- Known before this check? New.

Details to rebuild from:

- **R09-02: A lone fifth degree in a minor key: V rather than v, when the key is sure** (medium)
  - What it is: When only one note name sounds, and it is the fifth degree of a minor key, there is no third to say major or minor. Common practice means the major dominant, but the old program wrote the minor one. The survey was made to find how sure the key must be before the major dominant may be assumed.
  - To rebuild: Survey filter: at least 1 note; exactly 1 distinct pitch class; labelled Minor or Power; key in a minor-type mode (min, mel, harm, dor, aeo, phr), with natural minor the target of the fix; root 7 semitones above the tonic. Tabulate key confidence over 11 collections in 0.05 buckets. Reference cases: Corelli op01n08d bar 1 beat 3 (C minor, G alone, confidence 0.9615): expected V. Chopin op. 30/2 (file bi105_op30_2) tick 23040 (B minor, 0.6273): promoting there split an unrelated F sharp minor stretch at ticks 4800-6240 into Bm + F#m, against the human analysis. The threshold was never chosen. Alternatives recorded: require at least 2 pitch classes, or the leading tone in the music just ahead. In a fitted model: let an incomplete dominant in minor be explained by V and by v, let the learned progression and a nearby leading tone decide, and test on these two places.
  - Place in the code: tools/survey_1pc_dominant_slices.py:1-14,48-59,116-137,250-276
  - Evidence: Docstring names the two bars and their confidences. STATUS_ARCHIVE.md, known issue 3, records the Chopin side effect and parks the notation test at "Gm". No result of the survey itself was found in the repository.
  - Present analysis: partly: the joint model has both V and v in minor with learned transition weights (tools/joint_estimator/tables_all.json, table1); nothing addresses a chord with its third missing (searched: thirdless, sparse, leading_tone in analysis/joint)
  - Specification: Partly. L2-S21 allows raised and unraised degrees, L2-S30 has the context decide a chord its notes cannot, L2-S43 names a bare fifth as a case of ties. That a thirdless dominant in minor leans to V, and the two test places, are not there.
  - Tried before: The direct promotion was tried and deferred for the Chopin side effect (STATUS_ARCHIVE.md, known issue 3). OI-172: the old scale-degree rule overwrote 172/183/172 chord qualities; its design question is open.
- **R06-06: The key fills in the missing third, except for a lone tonic or dominant in natural minor** (low)
  - What it is: When the notes do not say whether a chord is major or minor, the chord that naturally stands on that step of the scale is used, if the sounding notes fit it. One exception: a single tonic or dominant note in natural minor stays open, because it is too ambiguous. For written Roman numerals the filling-in is done even there, so a numeral always appears.
  - To rebuild: Applied after key smoothing to every span, and to every clicked-note candidate: if quality is open, find the root's scale degree in the key (none: stop); stack thirds in the mode's scale (degree, +2, +4) to get major, minor, diminished or augmented; stop if exactly one pitch class sounds, the triad is minor, the degree is 1 or 5 and the mode is natural minor; require every sounding note to be root, third or fifth of that triad; then set the quality. For the written numeral only: if it came out empty with open quality and degree 1-7, take the scale triad with no note check and no exception. Sibling rule described in the same helper header (Iter 75/76): a bare fifth, sus2 or sus4 with at most 2 pitch classes on any scale degree is also renamed to the scale triad (first only on the tonic, then widened to all degrees, so that a bare fifth on V or iv reads as a triad); spans with 3 or more pitch classes are never changed.
  - Place in the code: src/composing/analysis/section/sectionanalyzer.cpp:181-184; src/notation/internal/notationcomposingbridge.cpp:808-813, 1402-1412; src/notation/internal/notationcomposingbridgehelpers.cpp:105-128 (bodies in src/composing/analysis/region/sparsechordrefinement.cpp:122-240)
  - Evidence: Comment: a lone tonic or dominant "is too ambiguous to harden into a minor triad". Related place: Corelli op. 1 no. 8/iv bar 1 beat 3, a lone G in C minor is G major by the human analysis; the natural minor scale gave Gm.
  - Present analysis: partly: chords are chosen as degrees in the key, so key and chord habits fill the quality; no exception for the lone minor fifth degree
  - Specification: partly: L2-S34 (ii),(iii), L2-S21 (raised sixth and seventh are part of minor), L2-S10. That a lone fifth degree in minor should not be read as a minor chord is not stated.
  - Tried before: OI-167 / OI-171: the exception fired 0 times over 352 scores under three settings. OI-172: the sibling rule overwrote quality 172 / 183 / 172 times; no accuracy result.
- **R16-10: A chord too thin to name gets the quality its place in the key implies** (low)
  - What it is: If only a root was found, the chord track assumed the plain triad on that degree of the key: a lone D in C major became ii, minor. The status bar was more careful: a lone tonic or dominant note in natural minor was left open, because the dominant may well be major there.
  - To rebuild: Only when quality is unknown and the root is a degree 0-6 of the key. Stack thirds on the degree from the mode's scale: 4+7 major, 3+7 minor, 3+6 diminished, 4+8 augmented; anything else leaves it unknown. Chord-track version (goes here): applied without any check of the notes, and only after the ordinary Roman numeral came out empty. Careful version (helper file): additionally every sounding pitch class must be root, third or fifth of that triad, and if just one pitch class sounds, the mode is natural minor and the degree is 1 or 5 with a minor triad, leave it unknown.
  - Place in the code: src/notation/internal/notationimplodebridge.cpp:1200-1214; helpers src/composing/analysis/region/sparsechordrefinement.cpp:30-75,122-190,226-240
  - Evidence: Comments only: 'e.g. lone tonic/dominant in Aeolian'; 'a lone tonic or dominant pitch is too ambiguous to harden into a minor triad'. Test: PopulateChordTrackKeepsRomanAtLowConfidence... on Dvorak op08n06.
  - Present analysis: In another form: the present analysis always chooses a full chord, weighing how usual each chord is in the key (jointadapter.cpp:330-334 and the chord-succession tables), so quality is never unknown. No special treatment of a lone dominant in minor (searched joint/: Aeolian, lone, sparse, thin).
  - Specification: Partly: L2-S3 (key and chord coupled by cost), L2-S11 (a chord may lack sounding members), L2-S30 and L2-S32 (missing notes cost; neighbours help). The remark that a lone 5th degree in minor is truly open is not stated, but L2-S21 (variable sixth and seventh degree) and carried rivals give it.
  - Tried before: OI-167 / OI-170: the natural-minor exception was measured dead in the old analysis (0 firings).


### A16. Suspended and altered chords, and how to name added notes

The old chord table recognises sus2, sus4, altered fifths, and added sixths to thirteenths. It uses the spelling to tell a sharp ninth from a minor third. It also separates look-alikes such as C6 and Am7, or Bb6 and Gm7, by bass and context. The present analysis has none of these chords.

- Value: medium
- Place in the plan: step 10c
- Known before this check? Partly in the fix-plan re-read (its item 5). The saved list for 10c names neither suspended chords nor the seventh with a flat five.

Details to rebuild from:

- **R07-17: Chord catalogue with suspended and altered chords the new list lacks** (medium)
  - What it is: The old list of 17 chord types includes sus2, sus4 with a seventh, sus4 with a major seventh, sus4 with lowered or raised fifth, "sus sharp 4", a dominant seventh with lowered fifth, and the bare fifth. In pop, jazz and modern music these are chords in their own right, not suspensions waiting to resolve.
  - To rebuild: Intervals above the root: major 0 4 7; maj7 0 4 7 11; dom7 0 4 7 10; dom7b5 0 4 6 10; minor 0 3 7; min7 0 3 7 10; dim 0 3 6; sus4b5 0 5 6 10; half-dim 0 3 6 10; aug 0 4 8; aug dom7 0 4 8 10; sus2 0 2 7; sus4 (with 7th) 0 5 7 10; sus4+maj7 0 5 7 11; sus4#5 0 5 8 10; sus#4 0 6 7; power 0 7. The plain triad sus4 (0 5 7), dim7 and minor-major seventh are not templates here; the first is the inversion of sus2. Rule to add: a fourth or second that never resolves is a chord note, one that steps to the third is a suspension.
  - Place in the code: tools/batch_analyze.cpp:1664-1750; src/composing/analysis/chord/chordanalyzer.h:80-98
  - Evidence: none given
  - Present analysis: no for the sus, dom7b5 and power types: joint/jointprimitives.cpp:61-69 lists 13 types with none of them. (Augmented triad and augmented seventh are there.)
  - Specification: partly: L2-S4 covers triads, sevenths, Neapolitan and augmented sixths. Its named jazz increment lists ninths, elevenths, thirteenths with alterations and the power chord, but NOT suspended chords or the lowered-fifth seventh; suspended chords appear only in a quoted outside vocabulary. OQ-L2-1 (which readings cannot be expressed) is open.
  - Tried before: nothing found (searched DECISIONS, OPEN_ITEMS, ledger: sus2, sus4, suspended, 7b5)
- **R11-18: Catalogue of 17 chord types, including suspended chords and dominants with altered fifth** (medium)
  - What it is: The list of chord shapes the old analysis knew: besides triads and sevenths also sus2, sus4 with minor or major seventh, 7sus4 with flat or sharp fifth, dominant sevenths with flat or sharp fifth, a triad with sharp fourth instead of third, and the bare fifth.
  - To rebuild: Semitones above the root, in tie order: 0 major 0 4 7; 1 maj7 0 4 7 11; 2 dom7 0 4 7 10; 3 7b5 0 4 6 10; 4 minor 0 3 7; 5 min7 0 3 7 10; 6 dim 0 3 6; 7 7sus4b5 0 5 6 10; 8 half-dim 0 3 6 10; 9 aug 0 4 8; 10 7#5 0 4 8 10; 11 sus2 0 2 7; 12 7sus4 0 5 7 10; 13 maj7sus4 0 5 7 11; 14 7sus4#5 0 5 8 10; 15 sus#4 0 6 7; 16 bare fifth 0 7. Hazards: with only 0 6 10 sounding, 7sus4b5 and half-diminished are indistinguishable (old tie went to the sus chord); 7#5 needs BOTH third and raised fifth sounding or it beats plain sevenths; bare fifths must not gain from bass steps.
  - Place in the code: src/composing/tests/gater_tests.cpp:41-138; src/composing/tests/functionlayer_tests.cpp:449-472; src/composing/tests/synthetic_tests.cpp:153-182
  - Evidence: Counter-check table written independently of the program. C D G -> Csus2, C F G -> Csus4 expected. 7#5 hazard: Schumann D major and Corelli G major pieces (docs/scoring_model.md section 4).
  - Present analysis: Partly: major, minor, dim, aug, dom7, maj7, min7, minmaj7, dim7, half-dim7, aug7, augmaj7 (jointprimitives.cpp:60-70). No suspended, 7b5, sus#4 or bare fifth (searched joint/ and vocabulary/ for sus, power, b5).
  - Specification: L2-S4 lists triads, sevenths, Neapolitan, augmented sixths. Its named jazz increment lists 9th, 11th, 13th, altered 9/11/13 and the bare fifth (D-334). Suspended chords as chords and the dominant with flat fifth are NOT listed (searched: sus4, sus2, suspended chord in all six specifications and the register); OQ-L2-1 leaves completeness open.
  - Tried before: D-334 (bare fifth stays in the catalogue), D-422 (jazz fit deferred). Nothing found on sus chords (searched: sus4, suspended chord, 7b5).
- **R03-01: The catalogue of chord shapes, with spelling** (low)
  - What it is: A list of 17 chord shapes, each with the exact spelling its notes should have above the root. It includes suspended chords, bare fifths and the dominant seventh with a flat fifth, which today's newer analysis does not name.
  - To rebuild: Shapes in semitones above the root: major 0 4 7; maj7 0 4 7 11; dom7 0 4 7 10; dom7(b5) 0 4 6 10; minor 0 3 7; min7 0 3 7 10; dim 0 3 6; sus4(b5) 0 5 6 10; half-dim 0 3 6 10; aug 0 4 8; aug7 0 4 8 10; sus2 0 2 7; sus4+min7 0 5 7 10; sus4+maj7 0 5 7 11; sus4(#5) 0 5 8 10; sus(#4) 0 6 7; bare fifth 0 7. Spelling, in steps on the line of fifths from the root: P5 +1, M3 +4, m3 -3, P4 -1, A5 +8, d5 -6, m7 -2, M7 +5, M2 +2, A4 +6. List order breaks ties. Deliberately NOT separate shapes: minor with major 7th {0 3 7 11} and the dim7 {0 3 6 9}; both were tried and caused wrong readings. (A weight here is a note name's summed duration x beat strength in the span; "sounds" means weight >0.05 unless another threshold is given. All constants are hand-set unless said otherwise.)
  - Place in the code: src/composing/analysis/chord/chordanalyzer.h:79-98; src/composing/analysis/chord/chordanalyzer.cpp:418-441, 1357-1378
  - Evidence: docs/scoring_model.md section 9: a bare minor-major-7th shape misread a Baroque V-i as i(maj9); a four-note dim7 shape broke the choice among the four dim7 roots (6 Jazz catalogue entries)
  - Present analysis: src/composing/analysis/joint/jointprimitives.cpp:61 qualTemplates, 13 qualities; no sus, bare fifth or dom7(b5); it does have min(maj7), dim7, aug7, augmaj7
  - Specification: L2-S4 partly (sus read as an elaboration; extended chords and power chord named as a jazz increment, D-334); OQ-L2-1 open question on min(maj7), dom7(b5), aug7
  - Tried before: D-334 (jazz increment); scoring_model section 9 (two shapes tried and removed)
- **R03-05: E flat or D sharp above C: minor third or sharp ninth** (low)
  - What it is: Over a chord with a fourth and no third, E flat above C suggests a minor chord, while D sharp suggests a sharp-nine colour. The spelling decides which.
  - To rebuild: In a sus4 shape, a note three semitones above the root: if spelled as a minor third (-3 fifths) its weight as colour is x0.10 (nearly ignored, so the minor chord wins); if spelled as a raised ninth (+9 fifths) x0.45; if spelling is unknown the ordinary rule applies. (A weight here is a note name's summed duration x beat strength in the span; "sounds" means weight >0.05 unless another threshold is given. All constants are hand-set unless said otherwise.)
  - Place in the code: src/composing/analysis/chord/chordanalyzer.cpp:91-99,473-534
  - Evidence: none given; Stage 5 screen: both factors dead
  - Present analysis: no (searched: sus, ninth in joint/)
  - Specification: L2-S10 partly (spelling decides identity; raised ninth only with the jazz increment D-334)
  - Tried before: Stage 5 screen: no measurable effect
- **R03-06: When a suspended chord may be named at all** (low)
  - What it is: A fourth in passing does not make a suspended chord. The fourth must sound strongly, altered suspended chords also need their seventh, and a bare fifth is not a chord when three different notes sound.
  - To rebuild: Penalties: sus4 shapes (except sus4 b5) with fourth weight <0.50: -0.70; sus4(b5) and sus4(#5) without minor 7th: -0.70; sus4+maj7 without perfect 5th: -0.50; bare-fifth shape when 3 or more different notes sound: -0.30. Observation behind it: passing fourths routinely exceed 0.20 but rarely 0.50. (A weight here is a note name's summed duration x beat strength in the span; "sounds" means weight >0.05 unless another threshold is given. All constants are hand-set unless said otherwise.)
  - Place in the code: src/composing/analysis/chord/chordanalyzer.cpp:106-118,656-743
  - Evidence: comment with example {C,F#,Bb,D}; bare-fifth penalty was the second largest effect in the Stage 5 screen (0.308); missing-fourth 0.116
  - Present analysis: no (searched: sus, power in joint/): such chords are not in the list
  - Specification: L2-S4, L2-S8 partly (suspensions are elaborations; named sus chords wait for the jazz increment)
  - Tried before: OI-17: wrongly rooted Xsus readings were 43% of new errors in one probe (e.g. bwv87.7@9600)
- **R03-07: Dominant seventh with flat fifth must be spelled so** (low)
  - What it is: C E G flat B flat is a dominant seventh with a flat fifth; with F sharp instead it is usually something else. The chord is accepted only if the spelling and the seventh support it.
  - To rebuild: Shape 0 4 6 10: -0.55 unless the tritone is spelled as a diminished fifth (-6 fifths); -0.50 if the minor 7th is missing. (A weight here is a note name's summed duration x beat strength in the span; "sounds" means weight >0.05 unless another threshold is given. All constants are hand-set unless said otherwise.)
  - Place in the code: src/composing/analysis/chord/chordanalyzer.cpp:714-734
  - Evidence: none given; Stage 5 screen: both dead
  - Present analysis: no (searched: Dom7b5, French in joint/)
  - Specification: OQ-L2-1 open question (chord kinds); L2-S10 spelling; French sixth L2-S5
  - Tried before: Stage 5 screen: no measurable effect
- **R03-08: How to name added notes: 6 or 13, sharp 11 or flat 5, sharp 5 or flat 13** (medium)
  - What it is: The same extra note has different names depending on spelling and on what else sounds. A is a sixth on a plain C chord but a thirteenth once the seventh is there; F sharp is a sharp eleventh if G also sounds, otherwise a flat fifth.
  - To rebuild: Only for notes outside the chosen shape. Thresholds: sevenths >0.12 (jazz sevenths were seen at 0.12-0.19), others >0.20, #11 and b13 >0.30. Minor 7th only if no major 7th; if spelled +10 fifths it is a #13 instead. Dim7 only on a diminished triad. Nine semitones: added 6 without a 7th, 13 with a 7th, 9th or 11th context; 6 and 9 without a 7th = 6/9. Three semitones: #9 only on a chord that is not minor or diminished; a major chord must also have its major 3rd sounding (>0.20), a sus chord need not. Six semitones: #11 if the perfect 5th sounds or it is spelled as a sharp, else b5. Eight semitones: b13 if a fifth (perfect or b5) sounds, or on a minor chord if spelled flat; else #5. A b13 also needs a 7th, or a minor chord with the perfect 5th >0.20: {C,Eb,G,Ab} is Cm(add b13), but {G,Bb,Eb} is Eb/G and not a G minor b13. b9 = 1 semitone, 9 = 2, 11 = 5 on a chord with a third. (A weight here is a note name's summed duration x beat strength in the span; "sounds" means weight >0.05 unless another threshold is given. All constants are hand-set unless said otherwise.)
  - Place in the code: src/composing/analysis/chord/chordanalyzer.cpp:249-408,1084-1102
  - Evidence: comments with the two counterexamples above; moving the general threshold by 0.05 had the largest effect of all constants in the Stage 5 screen (0.349)
  - Present analysis: only sevenths are set: src/composing/analysis/section/sectionrecordadapter.cpp:140-144
  - Specification: L2-S4 partly (the extended chords are named as a later increment; no rule for telling the names apart is stated); L3-S5 keeps added notes out of today's symbol
  - Tried before: D-334 (increment, deferred); Stage 5 screen
- **R03-33: Repairing suspended-chord names** (low)
  - What it is: A chord with second, fourth and fifth is called sus4, not sus2. If a major seventh sounds with neither third nor strong fourth, it is a major seventh chord with its third left out.
  - To rebuild: sus2 result with the 4th >0.20: rename sus4 (with 9). Sus result with a major 7th and no third (>0.20): major quality, mark "third omitted". (A weight here is a note name's summed duration x beat strength in the span; "sounds" means weight >0.05 unless another threshold is given. All constants are hand-set unless said otherwise.)
  - Place in the code: src/composing/analysis/chord/chordanalyzer.cpp:929-998
  - Evidence: none given
  - Present analysis: no (searched: sus, omit in joint/)
  - Specification: L2-S4, L2-S10 partly (a chord may lack its third; sus names wait for the jazz increment)
  - Tried before: nothing found (searched: omitsThird, sus2)
- **R13-03: Added sixth, ninth or major seventh against a mere ornament** (medium)
  - What it is: Whether C-E-G plus D is C with an added ninth or plain C depends on what the D does: held and unresolved it belongs to the chord, moving on by step it is an ornament. Likewise a B that only brushes C as a lower neighbour does not make the chord C major seventh.
  - To rebuild: Charge both ways when comparing two chord readings of the same notes. (a) Each sounding note outside the plain chord that the reading must accept as a chord tone costs 0.6 x its weight (weight as in R13-02), so the plain triad pays when the extra note is a real held chord tone and the larger chord wins. (b) Each tone the larger chord REQUIRES that in fact behaves as a suspension, passing or neighbour note also costs 0.6 x its weight, so the larger chord loses. Test pairs: C-E-G + strong, sustained, unresolved D -> Cadd9 over C; C-E-G + D moving by step to a chord tone -> C; C-E-G with B as lower neighbour of C -> C, not Cmaj7; same for A (C6).
  - Place in the code: src/composing/tests/decode_chord_tests.cpp:625-684; src/composing/analysis/chord/chordslicedecoder.cpp:433-508, chordslicedecoder.h:227-238 (membership penalty)
  - Evidence: Factor 0.6 hand-set; constructed cases only.
  - Present analysis: partly: src/composing/analysis/joint/jointdecoder.cpp:371 charges notes a chord needs but that are missing and jointprimitives.cpp:279 charges notes outside it; no cost for a required seventh that behaves as an ornament, and no added-sixth or added-ninth chord (jointprimitives.cpp:60)
  - Specification: L2-S10 and L2-S24 partly; whether the added-sixth and added-ninth chords exist at all is open in OQ-L2-1 and L2-S4
  - Tried before: C26 ("Duration weight cannot separate a long non-chord tone from a genuine added tone"); nothing found for the required-tone charge (searched: spurious seventh, implausible, required tone, Cadd9)
- **R10-13: When a note is a sharp ninth, a thirteenth or an added sixth** (low)
  - What it is: The same key on the piano gets a different chord name depending on what else sounds. A minor third is a sharp ninth only if the major third sounds too, and an added sixth becomes a thirteenth as soon as there is a seventh.
  - To rebuild: Major chord: the note three semitones above the root is #9 only if the major third also sounds; without it no #9. Diminished chord: never #13 (that sound is the ordinary seventh). Sixth above the root: "6" when no seventh, "13" with minor or major seventh, and with a diminished seventh it is the seventh itself. Half-diminished with a major seventh drops the minor seventh. "b5" mark does nothing on a diminished chord, "#5" nothing on an augmented one.
  - Place in the code: src/composing/tests/chord_branch_tests.cpp:262-330,356-430
  - Evidence: comments in the tests; none measured
  - Present analysis: the chord-tone half stays in chordvoicing.cpp; the reading rules: no (searched: ninth, thirteenth in src/composing/analysis/joint)
  - Specification: partly: L2-S4 names b9, #9, #11 and b13 for the jazz increment; these naming conditions are missing
  - Tried before: nothing found (searched: SharpNinth, #9 in OPEN_ITEMS.md, DECISIONS.md)
- **R17-21: B flat sixth or G minor seventh: jazz and classical read it differently** (medium)
  - What it is: The notes B flat, D, F, G are a B flat sixth chord to a jazz player and usually G minor seventh in first inversion in classical music. The style setting decided which name won.
  - To rebuild: Same notes (major triad + sixth = minor seventh on the note a third below): in tonal and modal style prefer the minor seventh; in jazz keep the sixth chord on the bass. In jazz also reduce what favours inversions: stepwise bass 0.20 (else 0.50), look-ahead 0.20 (0.50), same root as before 0.15 (0.40), complete triad 0.20 (0.45).
  - Place in the code: tools/batch_analyze.cpp:7409-7490
  - Evidence: none given beyond the comment that C6 and Bb6 are idiomatic; D-293, D-422, D-497 concern the settings
  - Present analysis: no (searched: sixth, add6, Add6 in joint/; its chord kinds come from the chorales)
  - Specification: L2-S4 with OQ-L2-1 open question (whether an added-sixth class is needed)
  - Tried before: hand-set, no measurement; no jazz ground truth (OI-7)
- **R02-27: Added sixth or minor seventh: B-flat 6 or G minor 7 over B-flat** (low)
  - What it is: The same four notes can be B-flat with added sixth or G minor seventh in inversion. In classical music take the minor seventh, in jazz the added sixth.
  - To rebuild: When a major-with-sixth reading on the bass and a minor seventh a minor third below have the same notes: Standard and Baroque choose the minor seventh always; Jazz keeps the sixth chord.
  - Place in the code: src/composing/analysis/types/analysistypes.h:319-331
  - Evidence: none given
  - Present analysis: no added-sixth class (searched joint/: sixth, add6); reads the seventh chord
  - Specification: Partly: L2-S30 (content does not decide, context does), C6; whether an added-sixth class is needed is OQ-L2-1
  - Tried before: Ledger C6
- **R03-25: C6 or Am7 over C: classical and jazz answer differently** (low)
  - What it is: C E G A over C is an added-sixth chord in jazz but an A minor seventh in first inversion in classical music. The notes are identical; the style decides.
  - To rebuild: Winner major on the bass with an added 6th, and the minor chord a minor third below the bass completes a min7 from the same notes: classical styles choose the min7 in first inversion; jazz keeps the sixth chord. (A weight here is a note name's summed duration x beat strength in the span; "sounds" means weight >0.05 unless another threshold is given. All constants are hand-set unless said otherwise.)
  - Place in the code: src/composing/analysis/chord/postscoringgates.cpp:249-283
  - Evidence: switching it off adds a hard error at bwv227.7@18000
  - Present analysis: no (searched: sixth, Maj6 in joint/): the added sixth is not in the chord list, so min7 always wins
  - Specification: L2-S4 / OQ-L2-1 open question (added-sixth class); L2-S30 keeps both as rivals; style dependence not stated
  - Tried before: OI-365 (open: does the new design owe this); D-580 (this gate was to survive); Stage 5: retain
- **R10-02: Chord names that the notes cannot tell apart** (low)
  - What it is: Several pairs of jazz chord names stand for exactly the same notes over the same bass, so no analysis can choose between them by listening to the notes. Either name should count as right.
  - To rebuild: Treat as equal when notes and bass are equal: Cm+ = Cm#5; C9+ = C9#5; C13+ = C13#5; C7 = Cadd#13 (a sharp thirteenth sounds as the minor seventh); C7#11 = Cadd#11#13; C9b5b13 = C9#5#11; C7b5b9 = C7alt; C7b5b9b13 = C7#5b9#11; C7b5#9b13 = C7#5#9#11; C7sus#9 = Cm7add11; Csus(add9)b5b13 = Csus(add9)#5#11; Csus = Csus4; C7susb5#9 = Cm11b5 (C Eb Gb Bb D F, bars 296 and 297). Named exceptions in the test: bar 60 Cm9b5, 164 C7alt, 316 CMaj7#9, 329 Cm7b9, 333 CPhryg, 340 Csus#4 (numeral only).
  - Place in the code: src/composing/tests/chordanalyzer_musicxml_tests.cpp:191-226,598-640; src/composing/tests/data/chordanalyzer_catalog_jazz.musicxml bars 60,164,296,297,316,329,333,340
  - Evidence: Found by comparing the note sets of all bars of the catalogue; exceptions explained in the test comments and docs/musescore_parser_special_notations_recon.md
  - Present analysis: no (searched: equivalent, alt, sus in src/composing/analysis/joint)
  - Specification: partly: L2-S30 says notes alone do not decide a chord, M-S23 says values are never compared as text; the list of equal jazz names is missing
  - Tried before: docs/musescore_parser_special_notations_recon.md: C7alt, CTristan, CPhryg accepted by MuseScore but not produced by the chord-name writer


### A17. Two chord tests that decision D-580 says must survive

First, C6 against Am7. Second, a diminished triad over a sounding dominant note is the dominant seventh: B-D-F over G is G7. D-580 ruled that both concerns must survive, OI-365 records them as input to this plan, and neither is named in it.

- Value: medium
- Place in the plan: step 5.5 and 5.6; the plan does not name them today
- Known before this check? A ruled promise that has no place in the plan.

Details to rebuild from:

- **R11-01: C6 or Am7: same four notes, the style decides** (low)
  - What it is: C-E-G-A is both a C chord with added sixth and an A minor seventh chord with C in the bass. In classical music it should be read as the minor seventh chord; in jazz the added-sixth chord is idiomatic and should be kept.
  - To rebuild: If the leading reading is a major triad with added sixth on root R and the style is classical, replace it by the minor (seventh) chord on R+9 semitones (a minor third below), without any condition on score distance or on neighbouring chords. The minor reading may come from the short list of 3 or, failing that, from the full candidate list provided its score is at or above the inclusion threshold. Never flip a plain major triad (no sixth sounding) just because its relative minor is a candidate. Jazz: no flip. If two chords carry the same notes, the displaced one must remain visible as the alternative (not a copy of the winner). All corrections in this family ran only when at least 3 different pitch classes sound and at least 2 candidate chords exist. "Sounding" = duration/beat weight of the pitch class > 0.20.
  - Place in the code: src/composing/tests/postscoringgates_tests.cpp:280-368,1021-1051,1572-1619
  - Evidence: Fixture Bb-D-F-G in F major: Bb6 -> Gm7/Bb. Switching the rule off adds the error bwv227.7 at tick 18000 (docs/scoring_model.md section 6). A first unification changed the alternatives in 36 Baroque scores and was undone for that reason.
  - Present analysis: Partly by construction: the chord list has no added-sixth chord, so only the seventh chord can be chosen (jointprimitives.cpp:60-70; searched joint/ for add6, sixth). No style dependence.
  - Specification: L2-S4 with OQ-L2-1 (whether an added-sixth class is needed: open), L2-S30 (same notes, so context must decide), ledger C6. The style-dependent preference itself: partly, as the jazz increment beside L2-S4.
  - Tried before: D-580 (this rule reads the notes alone and must survive), OI-365 (whether the new analysis owes it: open, not decided). Style thresholds: gate policy in docs/scoring_model.md section 8.
- **R11-05: Diminished triad with the note a third below also sounding is a dominant seventh** (low)
  - What it is: If A#-C#-E sounds and F# sounds too, the chord is F#7 in first inversion, not a diminished chord. This holds for secondary dominants as well. A true diminished seventh chord is left alone.
  - To rebuild: Winner is a diminished TRIAD on R in root position without diminished seventh; pitch class R-4 sounds with weight > 0.20 (0.15 not enough); a candidate major chord with minor seventh on R-4 exists: take it, whatever the score distance, with no test that it belongs to the key. Not if the diminished chord is inverted, not if the rival lacks the seventh or is minor. Last of all corrections.
  - Place in the code: src/composing/tests/postscoringgates_tests.cpp:663-724,873-889,1275-1286,1346-1357,1748-1766
  - Evidence: bwv110.7 bar 10 (A#2 C#4 E4 F#4 in B minor -> F#7/A#). Switching it off costs 0.45 on roots in the Jazz run; at its firing places the human analysis agrees 33 against 20.
  - Present analysis: Partly: four-note seventh chords compete; a sounding F# is a foreign note to the triad and is penalised as such (jointdecoder.cpp:322-332,361-367). Whether the result is always right is not established (OI-365).
  - Specification: L2-S32 (foreign notes and missing notes both count), L2-S5 (applied chords): fully. Counter-reading: L2-S25/S8 allow the F# to be an elaboration.
  - Tried before: D-580 (must survive), OI-365 (open).
- **R03-29: Diminished triad over the sounding dominant is V7** (low)
  - What it is: If B D F sounds and a G is also heard, the chord is G7 and not B diminished.
  - To rebuild: Winner diminished triad on the bass without a dim7, and the note a major third below its root is >0.20: read as dominant seventh on that note, first inversion. {C#,E,F#,A#} = F#7/A#. (A weight here is a note name's summed duration x beat strength in the span; "sounds" means weight >0.05 unless another threshold is given. All constants are hand-set unless said otherwise.)
  - Place in the code: src/composing/analysis/chord/postscoringgates.cpp:581-613
  - Evidence: 133 Baroque and 248 jazz uses; where annotators write a dominant, right 33 against 20; off in jazz: -0.45 points root agreement
  - Present analysis: G7 and B dim are ordinary rivals with a penalty for foreign notes in src/composing/analysis/joint/jointprimitives.cpp
  - Specification: L2-S32 fully (a chord that explains all notes wins)
  - Tried before: OI-365 (open); D-580; Stage 5: retain


### A18. Say what kind of doubt it is

An unclear chord can be unclear because two chords fit the notes equally, because the key is undecided, or because too little sounds. These are different answers for the person reading the score.

- Value: medium
- Place in the plan: step 8
- Known before this check? New.

Details to rebuild from:

- **R17-18: Say what kind of doubt there is, not only how much** (medium)
  - What it is: Tell the reader why a passage is uncertain: too few notes, passing or real change, a chord that could be named from any of its notes, two chords sharing their notes, relative keys, or simply two close readings. Also say whether the root, the quality or a note's role is in doubt.
  - To rebuild: Labels: open question = root / quality / role of a note. Reason = insufficient evidence; transition or continuation; symmetric chord; shared tones; relative keys; close reading. Order of tests on an undecided moment: no reading at all -> root, insufficient. Too few chord tones -> root; transition if the next chord differs from the one in force, else insufficient. Then compare the best reading with the best one of different root or quality: none -> quality, close. Same root -> quality; shared tones if both explain the same sounding notes, else close. Different roots -> root; both augmented -> symmetric (extend to dim7); same sounding notes -> shared tones (Am6 / F sharp half-dim7); roots a minor third apart, one major one minor -> relative; else close. Old certainty = margin x share of chord tones present x share of notes that fit. Also show on what the final choice rested (progression, cadence, neighbour chord, bass degree).
  - Place in the code: tools/batch_analyze.cpp:3310-3357; rule in src/composing/analysis/chord/chordslicedecoder.cpp:925-985
  - Evidence: none given for the usefulness of the labels
  - Present analysis: no (searched: ambiguity, reason, open question in joint/; shares and rivals only)
  - Specification: L2-S40 to L2-S42 partly (how much weight each rival has and the rival list; missing: the named reason)
  - Tried before: D-212, D-602 touch uncertainty; nothing found on testing the labels (searched: ambiguity kind)
- **R04-08: Name the kind of doubt, not only its size** (low)
  - What it is: When two readings compete, it helps to say why: the same notes under two names (A minor sixth or F sharp half-diminished), relative major against minor, a rotation of a symmetric chord, a thin moment between two chords, or simply two close readings. Each kind is settled by different evidence.
  - To rebuild: Compare best reading A with the best reading B of different root/quality. Fewer than 3 members sound: "root open", kind = transition if the next chord differs from the prevailing one, else too few notes. Same root: "quality open", kind = shared notes or close. Different roots: "root open"; test in order: both augmented -> rotation; every sounding pitch class is in A or B and each covers >= 3 of them -> shared notes; roots a minor third apart (3 or 9 semitones), one major one minor -> relative pair; else close reading. Empty: root open, too few notes.
  - Place in the code: src/composing/analysis/chord/chordslicedecoder.cpp:101-135,919-987; src/composing/analysis/chord/chordslicedecoder.h:371-424
  - Evidence: Am6 / F sharp half-diminished 7 and C / Am named as models; a unit test pins the first
  - Present analysis: no (searched joint/: ambiguity, openQuestion, relativePair, shareTone)
  - Specification: not: rivals carry their mass and extent (L2-S41, L2-S42) but no kind; ledger C2, C6, C8, C11 hold the musical facts
  - Tried before: built and populated; kinds counted in dumps (OI-104: rotation 0 of 29080, note-membership never filled). No accuracy effect claimed
- **R13-06: Confidence as the weakest of three checks, and naming what kind of doubt it is** (low)
  - What it is: An answer is only as sure as its weakest support: how far it beats the next chord, how many of its notes sound, and how many sounding notes belong to it. When it is unsure, the program says why, for example A minor sixth against F sharp half-diminished, or C against A minor, and names both.
  - To rebuild: Confidence = MINIMUM of: min(1, margin / (2 x 0.5)); template tones sounding / template tones needed; distinct sounding pitch classes judged chord tones / all distinct sounding pitch classes. Kinds of doubt, each with both readings: too few notes; transition or continuation; rotations of a symmetric chord; two chords with the same notes (Am6 / F#m7b5); relative pair (C / Am: roots a minor third apart, major and minor); otherwise 'close readings'.
  - Place in the code: src/composing/tests/decode_chord_tests.cpp:843-862,888-960,980-1015,1361-1401; src/composing/analysis/chord/chordslicedecoder.cpp:107-141, 532-640 (doubt kinds, confidence)
  - Evidence: none given
  - Present analysis: no (searched: ambiguity, ShareTone, RelativePair, open question in joint/, section/); src/composing/analysis/section/sectionrecordadapter.cpp:63 has only a gap measure for the key
  - Specification: L2-S40 to L2-S43 partly: rivals with their share and ties are published; the kind of doubt is not named
  - Tried before: D-609 for the margin; nothing found for the kinds of doubt (searched: ambiguity kind, share-tone)


### A19. Written phrase marks are a weak sign

A written slur, fermata or breath matched a real phrase end only about four times in ten. Written marks and the signs taken from the voices should be weighed separately, not on one scale.

- Value: medium
- Place in the plan: step 5.5, 9.2
- Known before this check? New as a warning for the new boundary reader.

Details to rebuild from:

- **R17-12: A written phrase mark is right only about four times in ten** (medium)
  - What it is: Fermatas and similar signs agree with the human phrase ends only about 40% of the time, whatever their strength. Breaks heard in the voices are far more numerous and grow slowly more reliable as they get stronger; the two must be graded apart, or the signs swamp the rest.
  - To rebuild: Voice cue per voice: 0.50 x silence + 0.30 x time between attacks + 0.20 x leap, each scaled 0 to 1; written mark = 1.5 x number of voices. So any strength above 1.0 x voices is a written mark. Grade marks and voice cues in separate tables; never divide both by the piece's highest value.
  - Place in the code: tools/batch_analyze.cpp:3490-3500, 3895-3930
  - Evidence: records/cc/reports/cc_stage5_phase3_report.md section 3: 717 movements; 7,415 marks (1.6%) 0.384 right overall, no useful gradient; 467,438 voice cues rising 0.129 -> 0.458. On bwv227.7 beginnings and ends were pooled and the final barline counted.
  - Present analysis: no (searched: phrase boundary in joint/; only a fermata cue at cadences, src/composing/analysis/joint/jointdecoder.cpp:467)
  - Specification: L3-S9, L3-S14, M-S47, M-S58 partly (separate families, fitted weights, beginnings and ends apart; missing: this measured precision)
  - Tried before: D-478, D-481, D-485
- **R08-22: Written phrase marks and changes on the surface are separate signs** (low)
  - What it is: A fermata, double bar or caesura marks a phrase end about equally often however many voices carry it (about 40 %). A change of texture instead becomes a better sign the stronger it is. The two should not be put on one scale.
  - To rebuild: Keep two learned signs: (1) written mark present or not (old value 1.5 per voice; precision flat near .40); (2) strength of surface change, scaled apart (precision rising .13 to .46). Put together, 97.7 % of the values fell in the lowest tenth. Annotated phrase ends: }, }{ and \\ are ends; { alone is a beginning. Accept within one quarter note.
  - Place in the code: tools/c1_reliability.py measure_devbeds, squash
  - Evidence: records/cc/reports/cc_c1_reliability report: 478,863 places, 521 of 717 movements
  - Present analysis: partly: the fermata is one sign in src/composing/analysis/joint/jointdecoder.cpp:434 and in the boundary table; no surface-change strength and no phrase finding there
  - Specification: partly: L3-S9, L3-S14 (evidence kinds learned), M-S47(b) (what the brackets mean, fully); keeping the two scales apart is not stated
  - Tried before: result above
- **R09-10: Nine cadences in ten fall at a marked phrase end** (low)
  - What it is: In the human analyses, 91.5 percent of the cadences lie within a quarter note of a marked phrase boundary. The rest stand inside a phrase, so a cadence is a strong sign that a phrase ends but not a proof.
  - To rebuild: Over the 16 development collections: match the set of human cadence positions to all human phrase marks (starts and ends pooled) one to one within 480 ticks: 5911 of 6463. Repeat with phrase ends only before using it. An old cadence inside a phrase was shown as such, never moved to the boundary.
  - Place in the code: tools/compare_l6_oracle.py:354-371,496-507,594-601
  - Evidence: cc_l6_build_report.md:138-141. The six inside-phrase cadences of the old detector: Beethoven op. 18/2 iv tick 234240, BWV 809 Courante 56400, sonatas 08-3 (114000 and 227280), 18-4 (111360), 23-1 (43920).
  - Present analysis: no (searched: phrase in analysis/joint and sectioncadencedetection.cpp; the present cadences are read without phrases)
  - Specification: Partly: L3-S15 publishes a cadence only at a phrase end and names a cadence inside a phrase as its known weak point, without a figure.
  - Tried before: Measured 2026-07; no decision rests on it (searched: 91.5 in the specifications and the ledger).


## B. Test cases, data and methods worth saving


### B1. Corelli op. 1 no. 8, last movement, beat by beat

A list of beats that once went wrong, with the right and the wrong chord. One caution: the program's test expects no cadences there, while the human analysis has four authentic cadences and a half cadence. That expectation is wrong and must not be saved as truth.

- Place in the plan: step 3 (test set), 5.2, 6

- **R14-02: Corelli op. 1 no. 8, last movement: beats that once went wrong, with the right and the wrong chord** (medium)
  - What it is: In this thin trio-sonata movement in C minor, a list of beats was checked one by one after a user reported wrong chords. For several it says both the right chord and the wrong one the program used to give, usually the previous chord smeared over a new, thinly scored beat.
  - To rebuild: Score tools/dcml/corelli/MS3/op01n08d.mscx (3/4, 1440 ticks a bar, 480 a quarter; C minor written with TWO flats). Bar.beat: right chord (wrong one seen). 1.1 Cm; 1.3 G (Cm; also Gm) lone G, no third; 2.1 Cm; 2.3 G (G/B, and nothing) only G5+B4 with the bass resting; 3.1 Cm; 3.3 G, a separate chord ending at 4.1; 4.3 G major; 6.3 G (Fm), full triad with B natural; 8.1 G (Ddim/Ab), full triad; 9.3 thin beat: the chord track may write at most ONE note per staff; 10.3 Gm = i of the tonicized dominant (D; G was an earlier wrong expectation), symbol may be omitted; 11.3 Gm (D/A); 13.3 Gm (D; G5; Gsus4/7); 14.3 Cm (D); 18.1 and 18.3 must differ (Cm=vi/III then Ddim=viio/III; once swallowed by bar 17's Gm); 24.1 and 24.3 Fm (Dm, F, Gm/D): thirdless F, minor only because of the key; 26.3 Cm (G). Require the numeral too at 2.3, 10.3, 13.3, 14.3, 21.1, 24.1, 24.3, 26.3. Use as named diagnostic passages, first for the few-notes trial. Take the truth from the DCML labels again where available: only 1.3, 6.3, 8.1, 10.3 are stated in the test itself as DCML-checked, 2.3 and 18 elsewhere in the code; the rest is a user-reported list.
  - Place in the code: src/notation/tests/notationimplode_tests.cpp:795-830,895-936,1120-1144,1146-1283,1462-1564
  - Evidence: Comments at 1184-1207; docs/iter97_delta_characterization.md:18-37 gives the old wrong readings and notes per beat and finds that all of these are errors of WHERE the chord changes, not of chord type; docs/key_detection_baroque_partial_signature.md:223-243 separates the causes: bar 24 key, bar 2 inversion, bar 18 boundary.
  - Present analysis: unknown: the present analysis has no test on these beats (searched op01n08d in src/composing/tests and joint: none; the snapshot test uses movement a, op01n08a). Which analysis these tests run on today depends on test order (OI-436); with the switch gone they always run on the present one.
  - Specification: partly: M-S68 admits diagnostic cases, but its cases do not name this movement (they include an unidentified 'Corelli suspension chain', BS-4); the principles are L2-S30 (context decides thin content), L2-S28 (structural bass) and L2-S7.
  - Tried before: Old analysis: fixed case by case (STATUS_ARCHIVE.md:696-722; D-221 for bar 2); a prior on diatonic quality for thin chords was rejected as it did not address boundaries (docs/iter97, Part C). Not measured on the present analysis.
- **R01-18: Dominants written as bare unisons or thirds (Corelli)** (low)
  - What it is: In trio sonatas a real dominant may be written as G alone or G with B. Such one- or two-note moments are chords, not noise.
  - To rebuild: Rule: allow one or two different pitch classes as a chord. Test passages, Corelli op. 1 no. 8 (corelli_op01n08d): m1 beat 3, m6 beat 3, m8 beat 1, m10 beat 3, m11 beat 3 (written as G alone, G+B or G+Bb): expect a chord on G there, not a continuation of the chord before; the existing test expects G major, not G minor, at m1 beat 3 and m10 beat 3. Also m2 beat 3 (V6 while the bass rests, STATUS_ARCHIVE.md:705).
  - Place in the code: src/composing/analysis/region/regionanalyzer.h:~150-180; src/composing/analysis/harmony/harmonicsegmenter.cpp:575-937; src/notation/internal/notationharmonicrhythmbridge.cpp:69-134
  - Evidence: Iterations 72 and 75; net fewer errors on both corpora when allowed (header comment); tests CorelliOp01n08dOpeningAndSparseLateBeatsDoNotSmearPreviousChord, CorelliOp01n08dUserReportedChordTrackAudit
  - Present analysis: yes: no minimum of notes (src/composing/analysis/joint/jointdecoder.cpp); correctness on these bars not checked
  - Specification: L2-S2, L2-S10, L2-S30 -> fully for the rule; the bars are not listed
  - Tried before: STATUS_ARCHIVE.md:696-710, 861
- **R14-05: Corelli op. 1 no. 8 d, cadences: real places known, but the test expects none** (low)
  - What it is: The movement has real cadences: a half cadence in bar 8 and full cadences in bars 13, 21, 30 and 39. The old program found one false plagal cadence in bar 38, because it heard the closing C minor as if G were the home key. The test, however, demands zero cadences, which is not what the music has.
  - To rebuild: Truth to keep: HC bar 8, PAC bars 13, 21, 30, 39 (DCML, as listed in the skip message). False marker: plagal at bar 38 beat 1 (tick 53280), from reading Cm-G as iv-I in G instead of i-V in C minor. The expected value 0 only pinned that the old finder needs key confidence >= 0.8 on BOTH of two neighbouring chords in one key. Rebuilt test: these five and no plagal at bar 38. Trap: the piece is C minor written with two flats, one short (Baroque habit), which first led to G minor.
  - Place in the code: src/notation/tests/notationimplode_tests.cpp:1734-1788
  - Evidence: Skip message and history comment; OI-148.
  - Present analysis: present cadence finder: sectioncadencedetection.cpp:73-160, still requires the key to be clearly shown on both chords; no test of these five places (searched PAC with op01n08d).
  - Specification: partly: L3-S15 to S19 define cadences; M-S48/M-S49 grade place and type against DCML; the written-one-flat-short fact is in L2-S17.
  - Tried before: OI-148 calls it an acceptance test that must go green, i.e. 0. OI-357 and OI-363: the one-flat-short correction leaves a large minority of such pieces wrong; open for the present analysis.
- **R10-08: Corelli passage: a sixth chord with only two real notes** (low)
  - What it is: In a Corelli trio sonata in C minor, only E flat in the bass and C above it really sound, with two very short passing notes. The right reading is C minor in first inversion, not E flat major.
  - To rebuild: Key C minor (three flats), previous chord F minor, bass by step on both sides. Notes with weights: Eb3 1.283 (bass), C4 0.606, D4 0.045, F4 0.066. Expected: C minor over Eb.
  - Place in the code: src/composing/tests/chordanalyzer_tests.cpp:355-381
  - Evidence: taken from a real Corelli score (weights from the passage); the comment gives no bar number. Probably op. 1 no. 8, movement d, which the project used at that time; not confirmed
  - Present analysis: not tested (searched: Corelli in joint tests)
  - Specification: fully as a principle: L2-S10 (root or third may be absent), L2-S28, L2-S30
  - Tried before: nothing found for this passage (searched: 1.283, Corelli in OPEN_ITEMS.md, ledger)
- **R14-03: A thinly scored beat gets its own chord from the key and its surroundings, not a copy of the chord before** (low)
  - What it is: When only one or two notes sound, the chord should still be judged anew: a lone G after C minor is the dominant, a bare F in C minor is F minor. The previous chord must not simply be carried on, nor should the bare note be called a 'power chord'.
  - To rebuild: For a span with one or two different notes: propose the chord anew; let the key supply the missing third (lone 5th degree in minor before or after the tonic = major dominant; bare 4th degree in minor = minor), but where the 5th degree is itself tonicized (V/v before it) the bare note is its minor tonic. A gap holding only the neighbour chord's root says nothing about chord type, so it is no reason to extend that chord; a non-root chord note does support extending it. If the only notes lie above middle C and there are at most two, their lowest note is not a structural bass: do not read an inversion from it.
  - Place in the code: src/notation/tests/notationimplode_tests.cpp:795-830,1184-1207; STATUS_ARCHIVE.md:696-707; ARCHITECTURE.md:5157-5172
  - Evidence: Corelli op. 1 no. 8 d bars 1, 2, 10, 13, 24 (R14-02). The change of bar 10 from G to Gm was made against the DCML label i/v.
  - Present analysis: partly: chords are proposed as degrees of a key, so the third comes from the key, with a cost per missing note (jointdecoder.cpp:365-398); but a chord whose root is not struck is thrown out and the lowest struck note is taken as bass (jointdecoder.cpp:74-117).
  - Specification: fully in principle: L2-S30 (no chord from content alone), L2-S28 (structural bass is not simply the lowest note), L2-S18 (applied chord against tonicization). The special case 'at most two notes above middle C' is not named.
  - Tried before: D-221 (thin high lowest note earns no inversion bonus): old analysis, one passage, no measured gain. Repeated on the present one: nothing found (searched sparse, bare, lone in OPEN_ITEMS.md and ledger).


### B2. Four scores with chord readings checked by a person

Three of the readings are still wrong in the program's stored result today.

- Place in the plan: step 3, 5.2

- **R15-01: Human-checked readings of four snapshot scores** (medium)
  - What it is: A person compared the program's chords with the printed page in four short pieces (three Bach chorales and the first of Schumann's Scenes from Childhood) and wrote down the right chord at the doubtful beats. The new analysis gets several right that the old one missed, but still misses a dominant chord in the first bar of "Ach Gott", gets an inversion in its second bar wrong, and reads the D minor chorale in A minor.
  - To rebuild: Fixed expected readings (ticks as in the snapshots, 480 per quarter). Chorale 003, A minor, one-beat upbeat: bar 1 beat 2 (960) = G#dim7 over B or rootless E7/B, not Am; bar 2 beat 1 (2400) = E/G# (V6); bar 2 beat 2 (2880) = Am; bar 2 beat 3 fermata (3360) = E; bar 3 (5280) = F; the chord spelled B-D-F-A over D before a dominant reads functionally as E7b9. Chorale 001, G major: bar 2 beat 1 G (the D in the bass passes), beat 2 (2400) D, beat 3 (2880) Em; bar 3 beat 1 (3360) C and not Am7; bar 4 (4800) D, half cadence. Schumann op.15/1, G major: beat 2 (480, 2400, 13920) = C#dim7 = viio7/V. Chorale 137 = BWV 301, D minor: opening chord is D minor root position as tonic (the C in the bass passes); a D-F-A-B chord may be Dm6 or Bm7b5/D (bars 2, 4, 14). Named error patterns: passing bass taken as chord bass; interior beats not given their own chord; surface chord named where a dominant is meant; wrong enharmonic spelling; symbol and Roman numeral disagreeing. State at c737f8e795: the new analysis is right on all five of chorale 001, all three of Schumann, and 2880/3360/5280 of 003; it is wrong at 960 of 003 (Am), wrong inversion at 2400 (E/B), and reads chorale 137 in A minor (first chord iv) where D minor is right.
  - Place in the code: src/notation/tests/pipeline_snapshot_tests/pipeline_snapshot_tests.cpp:201-245,766-806; src/notation/tests/pipeline_snapshot_tests/snapshots/*.json; docs/quality_observations_iter76.md
  - Evidence: docs/quality_observations_iter76.md (review against the scores by the user); compared by me with the current snapshots
  - Present analysis: no as a test: snapshots freeze whatever the program says; nothing asserts these human readings (searched: quality_observations, iter76, C#dim in tests)
  - Specification: partly: M-S68 admits hand-picked diagnostic cases ("cases, not a sample"); this list is not named (searched: human-checked, adjudicat, regression set)
  - Tried before: ARCHITECTURE.md:7716 refers to the document; no register entry found (searched: iter76, quality_observations, K279, kinderszenen)


### B3. Bars where the home key was mistaken for the key a fifth away

Thirteen named bars.

- Place in the plan: step 5.2, 6.6

- **R17-03: Bars where the home key was mistaken for the key a fifth away** (medium)
  - What it is: Ten chorale passages, checked in the score, where a long-held key was read as the key a fifth away (once as the parallel major) although its telling note sounds. Three further passages show harder cases.
  - To rebuild: Check the local key at: expected key (wrong key read; telling note): bwv190.7 m22 D major (G; C sharp), bwv277 m3 D minor (A minor; B flat), bwv372 m5-6 G minor (D minor; E flat), bwv40.3 m9-10 G minor (D minor; E flat), bwv304 m12-13 D major (G; C sharp), bwv56.5 m4 G minor (G major; E flat), bwv227.11 m12 E minor (A minor; F sharp), bwv346 m7 C major (F; B natural, weak), bwv418 m14 A minor (E minor; F natural; the key changes on beat 4, so a doubtful case), bwv9.7 m9 E major (A; D sharp). Harder: bwv11.6 m2 (D major read, A major annotated, G sharp held: notes alone cannot say passing or real), bwv277 m5 D minor (A minor read; diminished seventh G sharp-B-D-F, no B flat), bwv11.6 m10 E minor (G major read; relative minor lasting 16 beats, held back only by the price of changing).
  - Place in the code: tools/batch_analyze.cpp:2792-2877 (the dump these were found with)
  - Evidence: records/cc/reports/cc_layer3_sweep_report.md section 1 (ten bars) and cc_layer3_error_decomposition_report.md (three harder ones)
  - Present analysis: no (searched: bwv190.7, 372, 40.3, 304, 56.5, 346, 418 in src/composing/tests, tools/tests, tools/joint_estimator: no key check at these bars)
  - Specification: not (a specification lists no such bars)
  - Tried before: nothing found on the joint decoder (searched: OI, D, reports named above)


### B4. Chorales whose key signature does not match the key

About 56, with the look-alikes that must not be corrected.

- Place in the plan: step 4.3, 6.6

- **R02-02: Chorales whose signature does not match the key, and their look-alikes** (medium)
  - What it is: About 56 Bach chorales, some 17 % of the stable passages, are in a key whose signature is not the one written, for example D minor with no flats. A few correctly written chorales look the same to the ear of a key finder, so any cure must be tested on both groups.
  - To rebuild: Definition: a chorale belongs to the set when at least one passage where the analyst's local key equals the global key has a global key whose signature differs from the written one (56 of 325 aligned chorales; 269 not). Must recover: bwv254 and bwv265 (D minor, no flats). Must stay unharmed: bwv176.6 (B-flat major, two flats, mistaken for C minor), bwv62.6 (A minor, mistaken for G minor from one wrong cadence), bwv289. Outside Bach: Corelli op01n08d. Report these groups separately when the signature term is fitted. Tested override: cadence-voted key has another signature, the best-fitting collection agrees, and its margin over the written pair is at least a threshold. When it fired on true cases its target was always right, but no threshold separated the groups: bwv176.6 beats bwv265 on all signals (fit margin .095/.031, vote confidence .435/.368, cadences 15/6). At margin 0.10 it recovers 9 of 56 and still harms bwv62.6 in the Jazz setting.
  - Place in the code: src/composing/analysis/section/jointkeydecision.h:23-90; src/composing/analysis/section/jointkeydecision.cpp:147-397; tools/cc_j_key_ii_redux_step1.py; tools/cc_j_key_ii_safety.py
  - Evidence: records/cc/reports/cc_j_key_i_report.md section 0; records/cc/reports/cc_j_key_ii_redux_report.md section 0 (325 chorales aligned)
  - Present analysis: no (searched joint/: bwv254, bwv265, partial)
  - Specification: Partly: L2-S17 names the fact. The measurement design names no such group (searched "signature").
  - Tried before: The override gate was measured and stopped as not separable (records/cc/reports/cc_j_key_ii_redux_report.md); OI-357 open


### B5. Twenty-four chorale places with A minor sixth or F sharp half-diminished

The list exists only in tools/analyze_diag20.py. No decision about that file was found.

- Place in the plan: step 5.4

- **R09-07: Twenty-four chorale places: minor chord with added sixth, or half-diminished seventh in first inversion** (low)
  - What it is: A-C-E-F sharp over A can be called A minor with a sixth, or F sharp half-diminished in first inversion. These bars are where the old program chose the first and the comparison expected the second.
  - To rebuild: Stems run: BWV 11.6, 254, 26.6, 268, 291, 295, 301, 327, 334, 350, 381, 391, 397, 40.3, 40.8, 407, 424, 425, 46.6, 48.7, 64.8 (21; the docstring says 19). Bars, chords, margin and key for all 24 are in tools/analyze_diag20.py:26-51, for example BWV 11.6 bar 11 beat 1 Am6 against F#m7b5/A in D major; BWV 334 bar 1 beat 1 Cm6 against Am7b5/C in G minor. Test: the reading should be the half-diminished chord on the lower root, normally ii half-diminished 6/5 or vii half-diminished in the key; check each with the human analysis first.
  - Place in the code: tools/run_diag20_targeted.py:1-49
  - Evidence: docs/prompts/iteration_20 and 21: the correcting rule worked for 21 of 24 in the look-ahead only, because a bonus for keeping the previous root lifted the minor chord and the half-diminished rival had already been dropped from the list. In BWV 40.3, 40.8 and 407 its root lies on none of the 7th, 2nd or 3rd degrees the rule accepts. Margins 0.08-0.20.
  - Present analysis: partly: the joint vocabulary has no added-sixth chord (searched: add6 in analysis/joint), so this pair cannot be confused; the bars are not a test there
  - Specification: Fully as an idea: L2-S30 cites ledger C6 on exactly this pair and lets context decide; L2-S43 forbids early dropping. The bars are not listed.
  - Tried before: Fixed in the old program in iterations 20-21 (27 cases fixed in all, iteration_22).


### B6. Named chorale places with a known error

Places in Bach chorales where one particular kind of error once occurred.

- Place in the plan: step 5.2, 6.10

- **R11-29: Places in Bach chorales where a particular error once occurred** (low)
  - What it is: A list of bars that defeated earlier versions, each with the right answer and the reason. They make a quick check of the rebuilt analysis.
  - To rebuild: bwv110.7 bar 10: F#7/A#, not A# dim. bwv187.7 bar 14: inverted half-diminished with short bass G. bwv103.6 bar 3 beat 2 and bwv293: bass G, not passing F#. bwv310 bar 8 beat 3 (also 283, 319): C, not Em/C. bwv245.28, bwv296, bwv320: E/G#, G/B, C/E, not the previous root continued. bwv102.7: Eb over Ab doubtful. bwv144.6 B not B+, bwv245.15 E not E+. bwv227.7 tick 18000: minor seventh, not added sixth. bwv355 bar 15: B minor/D, no split. bwv279 bar 10 beat 1: G major. bwv430: G#m7/F#. Also mozart k280-1: Alberti bass, chord changes under broken chords.
  - Place in the code: src/composing/tests/postscoringgates_tests.cpp:200-206,628-633,663-685,869-955,978-992; src/composing/tests/gater_tests.cpp:112-129; src/composing/tests/functionlayer_tests.cpp:453-508
  - Evidence: Named in the tests' comments, docs/scoring_model.md sections 4-6 and docs/iter90*, iter92*.
  - Present analysis: Not as a test (searched joint tests for these numbers: none; bwv110.7 occurs only in the training list, jointembeddedartifacts.cpp).
  - Specification: M-S68 (diagnostic cases are cases, not a sample): form only, not these places.
  - Tried before: Each error corrected in the old analysis; whether the present one reads them right was not checked here.
- **R08-09: Hard bars where root, inversion or suspension was misheard** (low)
  - What it is: A list of named chorale bars where the old analysis chose a wrong root: minor against major a third apart, leading-tone chord against dominant, and a plain minor triad heard as a suspension on its fifth.
  - To rebuild: Positions are ticks (480 per quarter note). bwv227.7@18000 half-diminished in first inversion; bwv286@2760, bwv355@17640, bwv386@9480, bwv388@12360, bwv428@18000 first-inversion minor/major; bwv379@11520, bwv392@17520 inversion grabbing the bass (Dm/F over G minor); bwv60.5@30960, bwv301@1440, bwv74.8@13440 caused by over-correction; bwv87.7@9600 the notes D F A named A suspended, also bwv227.1@9600, bwv410@24960; bwv10.7@36000, bwv352@1440, bwv272@4320, bwv174.5@6240, bwv416@10080 and @10320. Applied: bwv10.7@4320 V7/III against annotated V6/5. Test: does the rebuilt analysis give the annotated root there?
  - Place in the code: tools/stage5_fit_driver.py audit mode output; tools/cc_eg2_probe.py; tools/cc_stepM_l5_measure.py
  - Evidence: cc_stage5_phase2_2b_report.md, cc_eg2_probe report (43 % of new errors were suspension or fifth-apart roots: 1059 runs a fourth, 706 a fifth, 605 suspensions), cc_phase5c_stepM report
  - Present analysis: not checked bar by bar (the analysed corpus is not on this disk)
  - Specification: no bar list found; error families in M-S25, L2-S10
  - Tried before: OI-17 (open, bwv87.7@9600), OI-185 (some of these bars), OI-192 (fifth-apart roots in the present analysis)
- **R07-02: A thin chord before a full one pulls its root over (BWV 320, bar 27, beat 1)** (low)
  - What it is: A two-note G minor sonority was accepted as a chord. The rule that likes to keep the same root then pulled the next chord, clearly C major with E in the bass, to a G chord over E, by a margin of only about 0.02. Thin music should not steer its neighbours as strongly as clear music.
  - To rebuild: Case: bwv320 m27 b1; thin slice at ticks 36960-37440 (Gm, two pitch classes), full window 37440-37920 is C but read G6/E because the same-root bonus was +0.40 with no step-motion condition; it then fails to merge with the following C. Test: the reading must be C. Counter-cases that must also stay right: thin dominant entries in Corelli trio sonatas; Mozart K.280 bar 9, IV must not be absorbed into V65; K.280-1 IV to V65 over Alberti bass. The proposed remedy (no same-root bonus after a sparse or uncertain predecessor) FAILED. A narrower remedy worked in the old analysis ("Gate R"): withhold the same-root bonus when the present bass note is not a member of the kept-root chord and earns no credit as its inversion (E is not in G major). Tests: previous root G, notes E G C over E must give C. In a rebuild the general remedy is to weigh all chords of the passage together, so an uncertain neighbour carries only its own share.
  - Place in the code: tools/batch_analyze.cpp:615-623; src/composing/analysis/region/regionanalyzer.h:149-175
  - Evidence: Comment names bwv320 m27 b1; also Corelli and mozart_k280 m9 in regionanalyzer.h.
  - Present analysis: yes in principle: the joint decoder chooses the whole sequence together (src/composing/analysis/joint/jointdecoder.cpp), so no committed predecessor exists. The case is tested only in files to be deleted (tests/postscoringgates_tests.cpp:891, tests/diagnose_tests.cpp:89)
  - Specification: fully in principle: L2-S35 and L2-S43 (whole readings weighed, nothing committed early); the case is not listed.
  - Tried before: D-215: gating the same-root bonus on a sparse predecessor is a dead end (both variants regressed mozart_k280-1). OI-70 keeps the caution. D-327 records the remedy that was kept (the guard on the bass, Gate R). The comment in the batch tool still says "queued", which is out of date.
- **R10-15: Bach chorale 320: C major sixth chord, not G major continued** (low)
  - What it is: After a G major chord, Bach writes E in the bass with G and C above. The right reading is C major over E. Assuming that G major simply goes on gives a wrong answer.
  - To rebuild: Previous chord G major. Next notes with weights: E 1.0 (bass), G 2.2, C 0.8, E 0.5. Expected C major over E, not G major over E. Rule: credit for keeping the previous root (0.40) is refused when the bass does not belong to the continued chord and no other sign of an inversion was found.
  - Place in the code: src/composing/tests/diagnose_tests.cpp:96-139
  - Evidence: BWV 320, one of three chorales with this pattern (also BWV 245.28 and 296); STATUS_ARCHIVE.md:503. The comment also connects it with BWV 14.5
  - Present analysis: no such credit exists; same chord may continue only as one segment (searched: continuity in src/composing/analysis/joint)
  - Specification: fully: L2-S34 gives no reward for keeping the root (ledger C29)
  - Tried before: fixed in the old analysis (three chorales corrected and one more, BWV 349)
- **R01-19: A thin moment misleads the next chord (Bach, Mozart)** (low)
  - What it is: Two notes misread as G minor made the next chord come out as G instead of C. Ignoring thin moments as context cured that but broke real thin dominants elsewhere.
  - To rebuild: Tests: bwv320 m27 beat 1 must be C, not G6/E (the thin slice before, ticks 36960-37440, reads Gm and gave a +0.40 same-root bonus against a margin of about 0.02). Mozart K. 280 m9: the IV must not be absorbed into V65. The remedy "never let thin chords be context" is REJECTED: it broke four Corelli dominant tests and the Mozart case. Letting the bonus depend on certainty was also a dead end.
  - Place in the code: src/composing/analysis/region/regionanalyzer.h:124-183
  - Evidence: Iteration 98; figures in the header comment; STATUS_ARCHIVE.md:855-871
  - Present analysis: yes: no same-root bonus, whole-passage decoding
  - Specification: L2-S34; ledger C29 -> fully for the rule
  - Tried before: D-215, OI-70 (dead ends recorded)


### B7. Small hand-checked chords and pieces

Minimal examples with the reading any musician would give, including small score files used only by tests on the deletion list.

- Place in the plan: step 3, 4 (test scores)

- **R11-20: Small hand-checked pieces and chords with the reading any musician would give** (medium)
  - What it is: A set of tiny examples, a few bars or a single chord, for which the right chord and key are beyond dispute. The present analysis has no such test: its tests compare it with its own reference or check the plumbing.
  - To rebuild: PIECES (key signature; content -> expected). 1) no sharps: half notes C-E-G, G-B-D | A-C-E, F-A-C -> four chords C, G, Am, F, one per half note, C major. 2) C, C | C, C minor in half notes -> C major lasting 3 half notes across the bar line, then C minor. 3) C (dotted half) then eighths D-F-A and E-G-B | G (whole) -> C for the whole first bar, G (eighths are not harmonies). 4) 2 flats: whole notes Cm | Ab | Fm | G -> C minor, not G minor. 5) 2 flats: Gm | Cm | D major (F#) | Gm -> G minor. 6) 3 flats: Cm | Cm -> C minor. 7) none: C | G -> C major. 8) none: Am, E minor, Am (whole notes, A in the bass) -> ambiguous, C major and A minor both to be offered. 9) single C twice -> no certain key. 10) C F G C G C | Am Em Am, whole notes, file wrongly tagged A minor: bar 7 alone -> A minor; bar 7 with what precedes -> C major, and the same whatever the step by which the context grows. 11) C x4 | G D G G (8 bars) -> C, then G major. 12) G7 | C -> C major. CHORDS. All 12 major triads in root position; on C: minor, dim, aug, half-dim, sus2, sus4, maj7, min7, dom7; G7; B-D-F-Ab = diminished seventh (do not test the root without spelling); C/E, C/G, G/B, G/D, Am/E = same chord as in root position (Am/C deliberately not tested: C-E-A is ambiguous with C6). In key: I V ii V7 vii(dim) vi7 in C; I in G, Bb, F, E; i in A minor; i in D Dorian. VOICINGS: A#2 C#4 E4 F#4 in B minor -> F#7/A#; G2 (beat) with F#2 passing, B3 D4 -> G over G; C3 E4 G4 -> C, not Em/C; E2 G3(long) C4 E4 after a G chord -> C/E; Am over G -> Am7/G; B or D held softly under C-E-G -> C over a pedal.
  - Place in the code: src/composing/tests/regionanalysis_tests.cpp:112-489; src/composing/tests/synthetic_tests.cpp:93-486; src/composing/tests/reachback_tests.cpp:22-146; src/composing/tests/postscoringgates_tests.cpp:869-955; data files src/composing/tests/data/s1c_*.mscx and reachback_anchor.mscx
  - Evidence: Theory; two of the voicings stem from real errors (bwv110.7, bwv103.6). Weak spots of the old set: the three "C# = Db" tests feed identical pitches twice and prove nothing; the pieces are declared major/minor in the file, which the new analysis must not read.
  - Present analysis: no: no joint test feeds notes and states an expected chord and key (searched joint_*_tests.cpp for expected tonic and class: jointly only record assembly from a hand-built reading, joint_record_tests.cpp:275-330; parity with the reference, joint_decoder_tests.cpp:63; a Dorian count, joint_modal_tests.cpp:127).
  - Specification: Partly: M-S22 checks general statements, M-S68 diagnostic cases as cases. A set of minimal musical examples is not specified.
  - Tried before: OI-148 (four key tests on real music, not these).
- **R12-01: Catalogue: which key a chord or scale names under a key signature** (low)
  - What it is: If the notes are a tonic chord or a full scale and the key signature fits, the key must be the obvious one: C major against A minor, G against E minor, D against B minor, F against D minor, B flat against G minor.
  - To rebuild: Ten chord-and-scale cases (C, Am, G, Em, D, Bm, F, Dm, Bb, Gm) each under its own signature (0,0,1,1,2,2,-1,-1,-2,-2), tonic in the bass; and three full-scale cases (D major, Bb major, E minor) with a weighted tonic. First answer must have that tonic and mode. Exact notes, weights at the cited lines.
  - Place in the code: src/composing/analysis/key/keymodeanalyzer.cpp:542-836; tests src/composing/tests/keymodeanalyzer_tests.cpp:78-87,89-99,101-111,113-123,125-135,137-147,149-159,161-171,173-184,186-197,493-503,505-515,517-527
  - Evidence: music theory; tests pass at the commit
  - Present analysis: the behaviour partly: src/composing/analysis/joint/jointdecoder.cpp decides major/minor keys; no such isolated catalogue found in joint tests (searched: relative, triad, scale)
  - Specification: partly: L2-S6, L2-S17, L2-S20 cover the rules; no test list
  - Tried before: nothing found (searched: relative pair, triad, full scale in DECISIONS, ledger, OPEN_ITEMS)
- **R12-11: Passing visit or real key change: a small set of scenarios** (low)
  - What it is: One short leaning toward another key must not change the key; a lasting move must. With equal evidence the nearer key wins.
  - To rebuild: Scenarios: one key throughout gives no change; C with one short slice favouring G stays C; C then lasting G changes once, at the seam; when G and F sharp are equally supported after C choose G. Score fixtures: all C major; a C progression without false key change; a relative-pair passage read consistently; a move from C to G.
  - Place in the code: src/composing/analysis/key/keymodesequence.cpp:242-398; tests src/composing/tests/decode_keymode_tests.cpp:129-142,165-180,184-201,205-218,296-313,318-334,338-354,359-377
  - Evidence: constructed; none given
  - Present analysis: partly: joint tests cover decoding, no matching set found (searched: tonicization, modulation in tests/joint*)
  - Specification: fully as behaviour: L2-S18, L2-S34
  - Tried before: D-337, D-348, C39, C42
- **R10-03: Catalogue of plain chords in every inversion** (low)
  - What it is: A second self-made score with the ordinary triads and seventh chords, suspended chords and the power chord, and with all inversions of six chords. It is a quick check that simple isolated chords are read correctly.
  - To rebuild: File chordanalyzer_catalog_standard.musicxml: 58 bars, 31 written symbols, 28 graded: major, minor, diminished, augmented, all common sevenths, Cm+/Cm#5, C5, Csus2, Csus4, and every inversion of C, Cm, C7, CMaj7, Bm7b5 and Bdim7, key C major. Hand-written unit cases to the same end: C E G; C Eb G; C Eb G Bb = Cm7; B D F Ab = dim7; B D F A = half-diminished; major triads on Ab, Gb, Db, Eb, Bb; Ab C Eb G = AbMaj7. Root, kind, bass and seventh must equal the written name.
  - Place in the code: src/composing/tests/data/chordanalyzer_catalog_standard.musicxml; src/composing/tests/chordanalyzer_tests.cpp:92-172,1358-1430,2598-2631
  - Evidence: chord_mismatch_report.txt: 0 root/kind mismatches, 1 difference in level of detail
  - Present analysis: src/composing/analysis/joint/jointprimitives.cpp:60-67 has the chord types; joint_primitives_tests.cpp:46-86 tests their note sets, but no joint test decodes isolated written chords in all inversions
  - Specification: partly: L2-S4 and L2-S28 (vocabulary and inversion); no test case given
  - Tried before: nothing found (searched: catalog_standard in OPEN_ITEMS.md, DECISIONS.md, ledger)
- **R10-04: Short resolution cases: diminished, half-diminished and augmented chords** (low)
  - What it is: Small examples in which the next chord is what identifies the present one. A diminished chord leads up a semitone, a half-diminished chord leads to the dominant a fourth higher, and an augmented triad falls back to the plain triad on the same root.
  - To rebuild: File chordanalyzer_context.musicxml, 17 bars, 13 graded: C-Bdim7-C; in A minor Am-Bm7b5-E; C-C+-C; G7-Bdim7-C; in D major the opening of "Tillagnan": bars 13 and 15 A2 F#3 D4 E4 A4 (thought of as Dadd9/A), bars 14 and 16 A2 G3 D4 E4 C5 (Cmaj9/A), both deliberately ungraded, bar 17 DM7. Rule: with the previous chord known, a candidate gets credit 0.35 if previous diminished and candidate major a semitone above; previous half-diminished and candidate a perfect fourth above (Bm7b5 to E); previous augmented and candidate on the same root. No credit if the previous root is unknown.
  - Place in the code: src/composing/tests/chordanalyzer_musicxml_tests.cpp:1209-1330; src/composing/tests/chordanalyzer_tests.cpp:514-600; src/composing/tests/chord_branch_tests.cpp:500-530; src/composing/tests/data/chordanalyzer_context.musicxml
  - Evidence: comments in the tests; the value 0.35 has no measurement behind it
  - Present analysis: yes in general form: fitted chord-to-chord tables and leading-tone feature, src/composing/analysis/joint/jointadapter.cpp:139 and jointtables.h:38; these cases are not tested
  - Specification: fully: L2-S34 (iii) progression on degrees, fitted
  - Tried before: Iter 96 leading-tone tie-break 0.15 kept in docs/scoring_model.md:629 (only with four or more different notes, to choose among the four spellings of one dim7)
- **R13-27: Roman numeral examples** (low)
  - What it is: In C major, G is V, G7 is V7, G over B is V6, G7 over B is V65, B flat major is flat VII, D7 to G is V7 of V, F sharp half-diminished to G is vii half-diminished 7 of V.
  - To rebuild: Expected strings: V, V7, V6, V65, bVII, V7/V, viiø7/V; a chord without a root gives an empty numeral. The wrapper adds nothing to the formatter.
  - Place in the code: src/composing/tests/functionromannumeral_tests.cpp:49-162; src/composing/analysis/function/functionromannumeral.cpp
  - Evidence: none given
  - Present analysis: src/composing/analysis/chord/chordsymbolformatter.cpp (formatRomanNumeral), which stays with its own tests
  - Specification: L2-S28 and L2-S21 cover the parts
  - Tried before: nothing found (searched: functionromannumeral)


### B8. Catalogue of 183 written chord symbols with their notes

Kept as data about chord names. Its label says jazz; whether the purely jazz ones stay is covered by your ruling of 24 December that chords shared with other music stay.

- Place in the plan: step 10c

- **R10-01: Catalogue of 183 written jazz chord symbols with their notes** (medium)
  - What it is: A self-made score that writes out 183 different jazz chord names, each with notes on the staff, the chord symbol and a Roman numeral. It covers ninths, elevenths, thirteenths, altered fifths and ninths, suspended chords and the inversions of six basic chords.
  - To rebuild: File chordanalyzer_catalog_jazz.musicxml: 376 bars, C major, a chord bar then a rest bar. 183 distinct symbols; 175 chord events are graded, 168 of them on C. Graded kinds: sus4 50, dominant 27, dominant-13th 16, major-7th 11, major 8, minor 8, dominant-9th 8, minor-7th 6, half-dim 6, major-9th 5, major-sixth 4, augmented-7th 4, dim-7th 4, augmented-9th 3, major-13th 2, minor-major7 2, minor-sixth 2, and one each of augmented, minor-9th, minor-11th, minor-13th, diminished, power, sus2, dominant-11th, major-11th. Distinct notes per chord: 2 (1 chord), 3 (13), 4 (43), 5 (47), 6 (42), 7 (28), 8 (1). A further 26 entries only prove that the symbol exists and are not graded. Test: read the notes at each chord symbol (equal weight, lowest note = bass, written spelling kept, key C major); require root, triad kind, and the seventh and extension marks to equal the symbol. Last recorded mismatch counts: 0 on root/kind; 130 text differences in symbol/numeral, of which 127 are only a different degree of detail (13: 3, 11: 3, 9: 5, 7: 116) and 3 are real (bars 164, 333, 340). Bars 344-374 are inversions of C, Cm, C7, CMaj7, Bm7b5, Bdim7.
  - Place in the code: src/composing/tests/chordanalyzer_musicxml_tests.cpp:420-795,1124-1206; src/composing/tests/data/chordanalyzer_catalog_jazz.musicxml; src/composing/tests/chord_mismatch_report.txt
  - Evidence: 0 root/kind mismatches in chord_mismatch_report.txt. The catalogue was made by the project itself, so it proves the vocabulary and the spelling of chord names, never accuracy on real music (cowork_corpus_audit.md C2).
  - Present analysis: partly: src/composing/analysis/joint/jointprimitives.cpp:60-67 has triads and sevenths only; no ninth, eleventh, thirteenth, suspended or power chord (searched: sus, 9, 11, 13 in jointprimitives.cpp). No joint test uses the catalogue.
  - Specification: partly: L2-S4 names the extended jazz chords as a later increment; no statement names this catalogue or any ready set of voicings for it
  - Tried before: OI-7 (no jazz ground truth); cowork_jazz_realization_qa_instrument.md proposes making chords from lead-sheet symbols, not built; OI-346 (jazz constants never validated)


### B9. Places where the old analysis is right and the new one wrong

Two lists: 26 places where the old reading and the single-moment reading agree against the new one, and the old-right, new-wrong places in the ten classical collections. The second list can only be made while the old code still runs, or later from the tagged version.

- Place in the plan: step 1.4, 5.2

- **R15-02: Places where the old reading and the single-moment reading agree against the new one** (medium)
  - What it is: In the eleven test scores there are 26 sampled moments where the old analysis of the passage and the reading of that one moment alone name the same chord root, and the new analysis names another. They are a ready list of suspicious places to check by ear and score, among them the openings of several pieces.
  - To rebuild: Compare the chord ROOT of three stored layers at the sampled moments (two per bar, first 16 bars): old region in force, single-moment reading, new region in force. Of 275 moments: all agree 138; new alone against the other two 26; single-moment = new against old 66; old = new against single-moment 19; none agree 26. The 26 by score and tick: gigue 0, 2400, 18960; prelude (BWV 806) 2880, 4320, 17280, 38880; chorale 001 1200, 16320; chorale 003 0, 15840; chorale 137 1920; Chopin op30/2 0, 9120, 20640; Corelli 4800, 5760, 12480, 27840; Mozart K279 29760; K280 3600, 6480, 7200; Schumann 480, 2400, 13920. At the Schumann three the human reading sides with the NEW analysis, so the list means "look here", not "new is wrong". Most doubtful by ear: gigue 0 (E sus / E against F#m), chorale 003 0 (E against Am), Corelli 4800-5760 (held G major, V of C minor, against an Eb augmented "III+6" for six beats) and, outside the vote, Corelli 0 (an Italian sixth over C as the first chord of a C minor movement). Op30/2 also differs in opening key (new D, old B minor).
  - Place in the code: src/notation/tests/pipeline_snapshot_tests/pipeline_snapshot_tests.cpp:342-382,549-584,750-806; src/notation/tests/pipeline_snapshot_tests/snapshots/*.json (layers P1 and P4)
  - Evidence: my count with /home/user/chk/out/R15/vote.py; no human labels for these moments except the Schumann three
  - Present analysis: no (the snapshots hold both layers side by side, nothing compares them)
  - Specification: partly: M-S68 diagnostic cases; no statement names this list
  - Tried before: partly on record: tools/notation_seams/dualarm_classified_report.json lists old/new differences for these scores (all called inference-driven) but not the third, single-moment vote
- **R15-03: List of old-right / new-wrong places for the classical collections** (medium)
  - What it is: For the Bach chorales there is a saved list of places where the old analysis had the right root and the new one has not. For the ten classical collections (piano sonatas, quartets and so on) no such list exists, and once the old analysis is gone it cannot be made.
  - To rebuild: Before the old analysis is deleted: run both analyses over the ten collections with human labels; per moment grade the root (and local key) of each; keep every run of moments where old is right and new is wrong, with movement, position, both readings, the human label, whether the local key was right, and the interval between the wrong and right root. Group by interval and by key right/wrong as the chorale list does (chorales: about 1,470 runs, about 670,000 ticks, 70 % with local key right, 46 % a fifth or fourth apart). Known totals: old root about 57.1 % against new 62.48 % over 534 movements; 52 movements come out empty in the new analysis; all 66 old outputs for C.P.E. Bach are empty.
  - Place in the code: src/notation/tests/pipeline_snapshot_tests/pipeline_snapshot_tests.cpp:2711-2798,3483-3527 (old against new comparison in the small); tools/joint_estimator/adoption_setdiff.json (chorale list)
  - Evidence: OI-192; root figures from the stored grading reports
  - Present analysis: no (searched: setdiff, OI-192, root_wrong; only the chorale file exists)
  - Specification: partly: the measurement design knows violation counts and diagnostic cases (M-S22, M-S68), not a list against the deleted analysis
  - Tried before: OI-192 (OPEN, chorales); nothing found for the collections


### B10. Explaining one place: why did this chord or key win?

The present analysis cannot show what each influence contributed at one bar. The old one can, and step 5 needs it to find causes.

- Place in the plan: step 5.1, 5.2

- **R03-36: Show for every candidate chord why it won or lost** (medium)
  - What it is: For any place in the music, print each candidate chord with every contribution to its score, and which later step changed the winner. Take these from the real run, never from a separate copy.
  - To rebuild: Per span: note weights, key used, every candidate (root, type, bass) with each term, base and final totals, rank; then the winner before and after every later step, and how many candidates were close. Produced by the same code that decides. Lesson: an earlier separate diagnostic scorer drifted and misled two investigations.
  - Place in the code: src/composing/analysis/chord/chorddiagnose.cpp:33-186; src/composing/analysis/chord/chordanalyzer.h:335-423,574-614
  - Evidence: file comment on the two misled investigations
  - Present analysis: no per-term printout for the joint decoder (searched: dump options in tools/batch_analyze.cpp; --joint-posterior-slice gives totals per reading, not terms)
  - Specification: not in the L2 statements (searched: term by term, contribution, diagnostic); OQ-L2-29 touches showing evidence
  - Tried before: nothing found (searched: diagnose, breakdown)
- **R07-11: Show every clue behind a key choice at one place** (medium)
  - What it is: For any moment, list all candidate keys and show how many points each got from each kind of evidence: scale fit, tonic triad, characteristic notes, leading tone, distance from the signature, mode preference. One sees why a wrong key won.
  - To rebuild: For each requested position give: notated and corrected signature, window ahead in beats, whether the previous key was kept by inertia, final and local winner, and per candidate (tonic x mode) the terms scale, triad, characteristic pitch, leading tone, signature distance, prior, tag penalty, relative-pair adjustment, weights of tonic, third and fifth, whether the triad is complete. A position in no region must return an explicit "not found". Old term values for reference: scale 1.0 in both scales, 0.25 candidate only, -0.20 signature only, -0.05 neither; tonic 1.6, third 0.7, fifth 0.5, leading tone 0.4, complete triad +2.5, tonic absent -2.5; characteristic note +1.8/-0.6; semitone below tonic +1.2; -0.6 per fifth from the signature; window 16 beats back with factor 0.7 per 4 beats, 8 beats ahead growing by 2 to 24 while confidence is below 0.60; a change of mode needs a lead of 2.0. In the rebuild, print the terms of L2-S31 for each rival.
  - Place in the code: tools/batch_analyze.cpp:881-982, 2176-2187; src/composing/analysis/types/analysistypes.h:600-900; src/composing/analysis/key/keyresolver.cpp:255-372
  - Evidence: none given; all values marked empirical in the types file
  - Present analysis: no: the joint tools dump tables, decodes and shares but not the points per factor at a bar (searched joint/ and the joint modes in batch_analyze.cpp: breakdown, contribution, per-factor, dump)
  - Specification: not: L2-S45 publishes rivals and masses, not contributions. The key evidence itself is covered by L2-S20, L2-S32, L2-S34.
  - Tried before: Used for the old key work (Stage 4); no rejection found (searched: key candidate, emission breakdown).
- **R07-12: Explain one bar: what won, what came second, and which rule changed it** (medium)
  - What it is: For a chosen bar, show the notes and their weights, every plausible chord with its points from each clue, and then at which stage the winner changed. It also states plainly whether the neighbouring chords were taken into account, so nobody misreads an isolated check.
  - To rebuild: Blocks in order: context banner (isolated, or with previous root and bass, next root, number of stepwise bass moves, metric weight); notes with weight, length, bass flag; weight per pitch class; final winner; chords by the notes alone down to 75 % of the best, with each part of the score; the competition with neighbour clues (same root kept and whether withheld, resolution, inversion context, sequence, diminished, bass step in and out); winner before and after later corrections; added notes. Produce it by replaying the real analysis, never a copy. If several bars bear the number, give one block for each.
  - Place in the code: tools/batch_analyze.cpp:1752-2041, 2164-2175
  - Evidence: Comment (Stage 2.3): an isolated dump was once at risk of being read as an in-context verdict.
  - Present analysis: no (searched joint/ and joint modes: diagnose, explain, breakdown, contribution)
  - Specification: not: M-S57 grades rivals in general; no per-passage explanation is asked for (searched measurement design: diagnos, contribution).
  - Tried before: nothing found against it (searched: diagnose-measures, diagnoseChord, oracle_top)
- **R02-25: Show each key's score part by part, and sort the misses by cause** (low)
  - What it is: For every key considered, list what each kind of evidence added. Then sort wrong keys by whether the notes, the change cost or the short list was to blame.
  - To rebuild: Per candidate print scale fit, triad, telling note, leading tone, mode preference, signature distance, declared hint, tie rule and total, plus window and look-ahead used. Sorting: true key best locally but lost on the path = change cost; true key not best locally in a steady passage = note evidence; in a changed-key passage = passing key or real change; true key not kept = short list. Compare gains and losses separately for steady and changed-key passages.
  - Place in the code: src/composing/analysis/key/keymodeanalyzer.h:117-147; src/composing/analysis/key/keyresolver.h:55-79; tools/cc_layer3_sweep_grade.py
  - Evidence: records/cc/reports/cc_layer3_error_decomposition_report.md: only 7-12 % of misses were plain local errors, most lay at key changes
  - Present analysis: partly: src/composing/analysis/joint/jointdecoder.h segmentContentScore and the per-segment rivals
  - Specification: Partly: OQ-L2-3 asks to report steady, passing and changed keys separately; a per-term breakdown is for the measurement design to settle
  - Tried before: Used in four stage reports, never rejected
- **R10-20: Showing why a chord won, term by term** (low)
  - What it is: For any passage, a view lists every rival chord with each reason for and against it, and marks credits that were refused. A test makes sure that this view and the real analysis never differ.
  - To rebuild: Run the same code as production, with a recorder: for each candidate (root, kind, bass) store every score part, the total, and flags for credits withheld; also the winner and the reason when there is no result (too few notes). Test over all catalogue and context events: the winner and score in the view must equal those of the normal run. Never write a second copy of the scoring for diagnosis.
  - Place in the code: src/composing/tests/chordanalyzer_musicxml_tests.cpp:700-795; src/composing/tests/diagnose_tests.cpp:96-155
  - Evidence: comments: an earlier separate copy of the scoring drifted away and led to wrong diagnoses
  - Present analysis: partly: rivals with probabilities, jointdecoder.h:133-159; separate score parts per rival are not published in C++. The Python probe can read raw factor values (tools/joint_estimator/probe_decoder.py:232-236)
  - Specification: partly: L2-S40 to L2-S42 publish rival readings with their share; a term-by-term account of each is not stated
  - Tried before: nothing found (searched: diagnoseChord, breakdown in OPEN_ITEMS.md, DECISIONS.md)


### B11. Sorting wrong keys by cause

A method that puts each wrong-key passage under a cause, such as relative key, dominant, or too late.

- Place in the plan: step 5.2

- **R09-03: Sorting every wrong-key passage by its cause** (medium)
  - What it is: Each stretch where the program's key differs from the human one is put in exactly one class: right local key but the piece's home key was used for grading, relative key, parallel key, a boundary slightly misplaced, or a key never considered. It also says how far off the wrong key is: a fifth away, or distant.
  - To rebuild: Cut time at every boundary of both analyses; K = our key, G = human home key, L = human local key, as (tonic, major/minor). Merge touching wrong cells with the same K,G,L into runs weighted by duration. First match wins: 1 same pitch, other spelling (structurally 0); 2 K=L and L not G: tonicization/modulation label gap; 3 same scale collection (minor tonic +3 = major tonic): relative; 4 same tonic, other mode: parallel; 5 segmentation edge: shorter than one bar (median gap between bar starts, 1920 ticks if unknown), right on both sides, and a human local-key change within one bar either way; 6 wrong neighbourhood: reference key not among the carried candidates nor a relative/parallel of any; else unclassified, counted and never forced. Run it twice, reference = G and = L (the L view explains). Also tabulate K against L: equal, relative, parallel, a fifth away (+7 or +5), distant; whether the true key was carried but outranked or absent. Before reading any share, check that the class durations add up exactly to the official wrong-key duration.
  - Place in the code: tools/classify_key_disagreement.py:1-73,119-138,249-514,573-758
  - Evidence: records/cc/reports/cc_key_mode_inference_diagnosis_report.md (old analysis, Baroque/Jazz/Default, share of wrong duration): right local key 43.1/37.8/42.1 %; a fifth off 21.0/27.7/20.4; distant 17.8/21.3/18.1; relative 16.2/11.2/16.4; parallel 1.6/1.7/1.8; boundary 0.2-0.3; true home key carried but outranked about 77 %. Six of eight written predictions failed.
  - Present analysis: no (searched: relative, parallel, dominant_or_subdominant in tools; the kept graders, e.g. dcml_joint_grade.py, give agreement shares only; cc_layer3_keymode_baseline.py has a partial relative/tonicization split tied to the old key decoder)
  - Specification: Partly: M-S27 grades local key, tonic alone, mode alone and home key; M-S29(c) gives the tonicization-against-modulation class; M-S57(d) gives whether the true key was a rival. Missing: relative / parallel / fifth-off / distant as classes, the misplaced-boundary class, and one cause per passage that sums to the whole error.
  - Tried before: Run once on the old analysis (OI-141, delivered 2026-07-12). Never rerun on the present analysis as far as found. OI-425: its example lists follow arrival order.
- **R17-01: Sort every wrong key by its cause** (medium)
  - What it is: For each moment where the key is wrong, ask first whether the right key was among the runners-up, then whether the notes there spoke for the wrong key or whether the notes were right and the reluctance to change key overruled them. This tells you what to repair instead of only how often the key is wrong.
  - To rebuild: For each wrong moment: (1) right key among the kept candidates? No -> separate 'was scored but cut' from 'never surfaced'. (2) Yes -> compare the LOCAL fit score of the right and the picked key (never the margin of the whole sequence). Right > picked = the change cost overruled the notes; then true key lasting >=4 beats = over-smoothed modulation, <4 = brief tonicization. (3) Otherwise the local evidence failed: take the notes that belong to the right key's scale and not to the picked one's; one of them sounding within +-4 beats = present but underweighted; absent and the two keys are relatives = needs a cadence; absent and the chord AT that moment (not in the window) is symmetric (dim7, augmented) = chord/spelling problem; else undetermined. Needs per moment: local score of every kept key, and the kept list.
  - Place in the code: tools/batch_analyze.cpp:2792-2877 (keyEmission and alternatives in the dump)
  - Evidence: records/cc/reports/cc_layer3_error_decomposition_report.md: Baroque 2444 misses, right key carried in 77.1%; change cost overruled 204, local evidence failed 1680; note present but underweighted 54.5%, needs cadence 7.5%, cut 14.8%, never surfaced 8.1%. About 82% of the underweighted group lies inside modulations. Clean headroom only 11.5% (Baroque), 7.4% (jazz). Testing symmetry on the window instead of the moment gave 112 false cases instead of 4.
  - Present analysis: no (searched: oracle, ablation, decompos, 'search error' in tools/joint_estimator and tools/*.py that stay)
  - Specification: M-S57(d) partly (tells whether the right reading was carried; missing: the split between local evidence and change cost, and the split by whether the telling note sounds)
  - Tried before: done once on the old key decoder (report above); nothing found for the joint decoder (searched: decompos, OI, D)


### B12. Grading note by note: chord note or passing note

A scoring method for a judgement that step 6 builds and that nothing else grades.

- Place in the plan: step 3, 6.4

- **R09-01: Scoring, note by note, whether a sounding note was rightly called chord note or non-chord note** (medium)
  - What it is: For each short moment, take every note name sounding and ask whether the human-named chord contains it, and whether the program treated it as belonging to the chord. This shows how often the program swallows passing notes into its chords, and how often it wrongly throws out true chord notes.
  - To rebuild: Per slice aligned to a human Roman numeral: get the chord's pitch classes by parsing the numeral with music21 (RomanNumeral.pitchClasses, root()), keyed by (bar, beat rounded to 3 decimals), shifted by the piece's known transposition offset. For each distinct sounding pitch class: truth = in the chord set; call = not in the program's nonChordTones list (an unlisted note counts as chord tone). Tally tp/fp/fn for both classes; report precision and recall of non-chord notes and of chord notes, plus the over-read rate (share of sounding pitch classes outside the human chord). Report on held-out pieces. Improvement owed: weight by duration (the old one counts pitch classes per slice), use spelled pitch and per-note roles.
  - Place in the code: tools/cc_layer4_chord_baseline.py:57-94,155-213,310-328
  - Evidence: Docstring: a program calling no note foreign has recall 0 and its chord-note precision is exactly the headroom. records/cc/reports/cc_phase5b_step0_report.md:146-148: non-chord precision 50.4 %, recall 34.5 %, chord-note precision 82.9 %, recall 90.3 %, over-read rate 22.2 % (test split).
  - Present analysis: no (searched: NCT, membership, non-chord, struck in analysis/joint and jointdecoder.cpp; the joint record publishes no note roles, OI-194)
  - Specification: M-S44 to M-S46 partly, and by choice not this: section C5.10 item 2 of the measurement specification describes this very tool and says M-S44(c) does not admit a role derived from the label by a program as ground truth. M-S45 grades only the notes a label marks, with no precision on RomanText (the chorales). OQ-L2-13 records that no annotated corpus for note roles was found.
  - Tried before: Used as the measure of the old per-slice decoder: raising recall 4.7 to 11.8 % was a wash on roots (cc_phase5b_step2_report.md:20). Not rejected as a measure; set aside as ground truth by M-S44(c).


### B13. Forty annotated collections, twenty-four of them never used for fitting

The register lists 40 collections: 16 used in development and 24 held out with 566 annotated pieces. The licence is unclear for 28 of the 40, so without permission they can serve for testing only.

- Place in the plan: step 3.1

- **R08-03: Thirty more annotated collections for a wider test** (medium)
  - What it is: Besides the ten classical collections there are thirty more with chord annotations, from Frescobaldi, Monteverdi and Scarlatti to Mahler and Ravel, already divided into some to develop on and some kept closed.
  - To rebuild: Run every collection of the 40, one line each, in root and in numeral, with failed or empty movements shown. Development beds (16): ABC, bach_en_fr_suites, beethoven_piano_sonatas, chopin_mazurkas, corelli, cpe_bach_keyboard, dvorak_silhouettes, grieg_lyric_pieces, liszt_pelerinage, monteverdi_madrigals, mozart_piano_sonatas, rachmaninoff_piano, schulhoff_suite_dansante_en_jazz, schumann_kinderszenen, tchaikovsky_seasons, wagner_overtures. The other 24 closed: they may be measured but not used to tune. Not to be mixed in: bach_chorales and when_in_rome (the regular test's own music). 90 s limit per movement.
  - Place in the code: tools/run_dlc_baseline.py:1-60 and main (all 30: _all_new)
  - Evidence: records/cc/reports/cc_corpus_wave1_report.md table of baselines (old analysis), e.g. root agreement 84.9 % kleine_geistliche_konzerte, 81.0 % monteverdi, 49.8 % bach_solo; couperin_clavecin and scarlatti_sonatas gave no analysis at all (two-voice texture under a three-note minimum)
  - Present analysis: no: the kept grader lists ten collections (tools/compare_rn.py:102-113). The list of forty with its division stays in tools/score_census_registry.json
  - Specification: partly: M-S19 (division by work after finding the same music across collections; which collections go where is open), M-S36 (values per collection)
  - Tried before: OI-38 (directive to use as many scores as possible, open), OI-39 (single-composer risk, open). Licence unclear for 28 of 40: test only


## C. What must be replaced, moved or corrected BEFORE the deletion

A description is not enough for these, because something in the program, a test or a document depends on them.

1. **The chord track's held and pedalled notes.** The old note collection is still what fills the chord track, and it is the only code that reads the sustain pedal. It feeds `sectionrecordadapter.cpp:355` and `notationimplodebridge.cpp:642`, and the "as written" voicing at `:1078-1120`. Run 12 replaces it. Its comparison should include music with pedal marks (`implode_pedal_tail_support.mscx`, `jaccard_pedal_support_same_harmony.mscx`), otherwise a lost pedal would not be seen.
2. **The reader of fermatas, breaths, bar lines and slowing-down words.** Already planned. Two additions: the specification names only "ritardando" and "rallentando", while the old code also knows allargando, calando, lentando, morendo and smorzando. The inventory (A.4) says that only the batch tool and tests use the slicer, but `phraseboundaryview.cpp:33` uses it too, so the slicer must stay until the new reader is in.
3. **Tests that protect code that stays.** They run through the old analysis, or sit in files to be deleted, and must be moved first:
   - chord names: D sharp written as E flat, sharps in flat keys, unknown spelling, German H, Csusb9, Csus#4, C5b, and no chord name in the bass [R10-17]; coverage of chord endings [R10-19];
   - seven chord-voicing tests, `chord_branch_tests.cpp:262-346` [R10-13];
   - the check that every progression in the catalogue follows the rules of root movement, which the staying file `harmonicvocabulary.h:71-101` promises [R13-15, R04-11];
   - harpsichord parts must be read and chord tracks must not, `test_batch_analyze_B1.py` [R15-12];
   - the program and the grading script name chord kinds alike [R15-14]; the key menu agrees with the reading [R15-16]; BWV 227.7 bar 9 [R15-17].
4. **Scripts that stay but use scripts that go.** They would stop working, and the inventory does not name them:
   - `c1_reliability.py` is used by `calibration_fit.py` and the tests `test_c1_phrase_end_targets`, `test_calibration_family_reads`, `test_reliability_direction`, `test_theta_fit_reads`;
   - `cc_eg2_probe.py` by `test_eg2_oi125_probe_inputs`, `test_x3_merge_runs`;
   - `cc_layer4_chord_baseline.py` by `test_layer3_layer4_wir_calls`, `test_wir_transposed_pc`;
   - `classify_key_disagreement.py` by `test_x3_wir_source_stamp`;
   - `compare_l6_oracle.py` by `l15_split.py`, `test_dcml_root_conventions`, `test_key_change_matcher`;
   - `compare_progressions_oracle.py` by `test_compare_progressions_oracle_matcher`;
   - `stage5_fit_driver.py` by `calibration_fit`, `conformal_check` and six `stage5_2_2*` scripts;
   - `theta_fit.py` by `test_theta_fit_admissibility`, `test_theta_fit_reads`, `test_theta_fit_squash_note`;
   - `measure_joint_probe.py` is read as text by `test_run_bach_preset_score_files`.
   Old options are also still called by `run_bach_preset.py`, `test_batch_analyze_span_study.py`, `test_run_bach_preset_report.py`, `gen_term_inventory.py` and some scripts in `tools/audit`. For each: does it go too, or is it changed?
5. **A wrong expected answer.** The Corelli cadence test (`notationimplode_tests.cpp:1740-1788`, skipped today) expects no cadences. The human analysis has a half cadence at bar 8 and authentic cadences at bars 13, 21, 30 and 39. Correct it when it is saved.
6. **Pieces that must stay or move.** The mode and scale tables, the staff rule, `groupKeyAreas`, `diatonicDegreeForRootPc`, `docs/scoring_model.md`, `records/cc/reports`, and the score files that staying tests share.
7. **The code that follows each voice.** `voiceleading/voicelinearview.*` and `voiceleading/voiceleadingprofiles.*` record the steps, leaps and motion of each voice. The inventory already keeps them. They must stay until step 4 has taken over their content, and the old copy goes in that same step. The texture thread found that steps and leaps within the voice clearly help to tell chord notes from others (its own simplified test, 1,277 movements).
8. **The four-way texture label.** `voiceleading/textureclassifier*` is off the deletion list for now. The texture thread recommends that it need not stay in the program, because the label adds only 0.1 to 0.2 points in roots, at the border of what can be told from zero. Vincent has not ruled on this. Before any deletion, save the definitions of its 20 quantities, their averages and spreads, the four sets of centre values, the three default limits, the study, and a named place in git. Report: `/mnt/project-files/ms_texture_2026_12_25/does_texture_help_2026_12_25.md`.
9. **A correction to the inventory.** All twelve Tonicization tests use only the chord-name writer, so none of them goes with the old analysis.

**Later, at step 9**, two visible things would disappear unless the plan names them: the words that tell how a new key relates to the old one [R16-06], and the star with source key on borrowed chords [R16-07]. Three faults were seen there by reading only: the borrowed-chord mark always names the minor key; C major to E minor is called "dominant key"; and the chord track joins equal chords without looking at the bass.

## D. Measured as harmful or without effect: do not bring back

- Changing a clear chord because the progression argues against it: 1,043 changes, 53 better, 809 worse (D-383) [R08-12, R17-08].
- Raising the leading tone's general weight in the key choice: 483 and 601 fewer passages right [R02-13].
- A fermata alone as evidence for the key: 60.3 down to 57.0 % on relative-key passages [R02-19].
- Always carrying the old chord on through a thin moment: about 79 % of the newly continued time was wrong [R04-05].
- Reading the chords again under each rival key: 0.1 point [R17-16].
- Rereading a chord with its neighbours but the same notes: no difference in 49,549 places [R09-15].
- A minimum chord length on chorales: measured as harmful in the harvest of 18 December.
- Taking more cadence signs as a surer cadence: not confirmed [R08-21].
- One positive result supports step 6.4: labelling passing notes after the chord is chosen changed nothing (45.8 % of roots right); letting the labels take part in the choice gave 58.4 % on that decoder [R04-04].

## E. Compared with the earlier checks

### Why the earlier harvest missed these

1. It asked its question of the audit's findings and of the old code marked as unused. Code marked as in use was asked only when it had a finding. The pedal reader, the secondary-dominant rule and the count of voices that attack together were in use and so never got a yes or no.
2. The pedal reader was seen (findings F-38 and F-79) but was filed as a fault in the code, not as something only that code can do.
3. A subject that the specification mentions was counted as saved, even when the rule itself or its evidence was not there.
4. Tests, scripts and reports were treated as tools. The right answers and measured results inside them were not counted as knowledge.

### Compared with the fix-plan thread's re-read of today

My reading was finished before I opened that list. Every item in it was also found here, but not always judged alike.

| Their item | Here | Difference |
|---|---|---|
| 1. The bass is the lowest sounding note; the bass-rest rule | A11, R01-05, R03-13 | Held bass is already in the specification and in the plan (steps 4.3, 6.3), so I did not list it as at risk. The bass-rest rule: agreed. |
| 2. Pedal points | R02-33, R03-32, R11-10, R17-17, all low | Same rule. I rated it low because step 5.5 names it. Their fuller description is the one to use. |
| 3. Length and beat weights | R01-03, R01-06 | Agreed. No evidence was found for the numbers. |
| 4. Passing-note shapes | R04-03, R13-02, rated not worth keeping because specification and plan have the idea | **Rating it as covered was too lenient.** Three things are missing in the present analysis: it does not know whether a step goes up or down (their finding, not raised here), it does not ask whether the step leads to a chord note (both), and it takes the nearest note in the part, not in the voice (here). All three belong in step 6.4. |
| 5. Suspended and added-note chords | A16, A17 | Agreed. New here: the two tests that D-580 says must survive. |
| 6. Beat strength in the meter in force | R01-06, R12-29, rated not worth keeping | Not an idea at risk but a known fault (OI-248, OI-249) in step 4. Same facts. |
| 7. The key signature in force, church modes | R06-14, R12-08 | Agreed; low, since steps 4.3 and 10c have it. |
| 8. The bass counts double for the key | R12-04, not worth keeping | The specification replaces it on purpose: the key is read from chords (L2-S20). |
| 8. A new bass starts a chord | R01-22, low | Agreed. |
| 8. Texture | R05-21, R15-10, low | Settled as a recommendation by the texture thread; see C8. |

**Not in their list:** A1 to A5, A7 to A10, A12 to A15, A17 to A19, everything in B, and points 3 to 5 and 9 of C.

**In their list and not here:** one detail, that the direction of a step is not known (their item 4).

## What was not covered

- Nothing was built or run. The named bars were not compared with the scores or with what the present analysis says there, because the chorale and classical collections are not in the pushed repository.
- Faults mentioned here were found by reading, not by hearing or running them.
- The preference pages were read only where they touch the old analysis. The two unused score files (Poulenc and BWV 525) were counted, not studied. `tools/fit_ledgers/rule_dissolution_audit` was not opened.
- Reports outside the deletion list were read only where the code pointed to them.
- The texture label's worth was studied by its own thread, not here (C7 and C8).


## F. The 144 smaller ideas

Each is saved in full, with rebuild description and code place, in `all_ideas_2026_12_25.csv`. The step is the reader's proposal. "No step" means that nothing in the plan covers it yet; those are listed for the fix-plan thread to place or strike.

| Id | Idea | Step in the plan |
|---|---|---|
| R01-03 | Repeated and doubled notes weigh more | step 5.5: "what may count twice (a held note in two chords, octave doublings, repeated notes...)"; bug A15 |
| R01-05 | A brief low passing note is not the bass | step 6.3; bug B1 |
| R01-07 | Key evidence fades with distance, and upcoming notes count half | steps 6 and 7 in general; not named |
| R01-08 | Written signs that end a phrase, with the full list of slowing-down words | step 1.2: "a new reader of fermatas, breaths, bar lines, tempo marks and key-signature changes"; 4.3; 6.6; bug A29 |
| R01-10 | Only a silence of an eighth or more in all voices ends a phrase | step 5.5 on silence; bug A25 (the topic, not the length) |
| R01-13 | Thresholds scaled to how thick and how fast the music is | step 7.2 |
| R01-15 | A different chord between two equal ones must not be smeared away | steps 6.8, 6.10 |
| R01-16 | A thin opening leans towards the home chord | step 5.5: "the start and end of the piece (OI-443)" |
| R01-20 | A bare note or fifth takes its third from the key | step 5.5: passages with few notes |
| R01-21 | A clear change of struck notes divides a long stretch | step 5.1 |
| R01-22 | A new bass note divides the harmony | step 6.3 |
| R01-23 | Several short chords on one root are one harmony (Corelli m18) | step 6.9 |
| R01-25 | A minor seventh in the bass makes it a seventh chord | steps 6.3 and 6.4 |
| R01-32 | Compare each chord with and without its neighbours, before and after joining | step 5.1 (trials one change at a time) |
| R02-01 | Detect a Baroque signature written one accidental short | Step 6.6 "The key signature leans gently at the start and at each change"; the detector itself: no |
| R02-04 | Weigh notes by length, beat and nearness, and look further ahead only when unsure | Step 6.5 (length and beat) and step 6.8 |
| R02-06 | A key change must pay for itself, more for distant keys, with an extra charge between relatives | Step 6.6 "A change of key costs more the farther it goes, rising step by step with the distance" |
| R02-08 | Tell a key heard here from a key carried over | Step 8 (certainty); the separate mark: no |
| R02-12 | The telling note of each mode | Step 10 "modes first, then extended chords, when there is annotated music for them" |
| R02-14 | Relative major or minor: ask which tonic triad is complete | Step 6 (chord and key together) |
| R02-15 | How likely each mode is, by style | Step 1.4 "Save: ... mode preferences"; step 1.5 "The preset choice leaves the preferences"; step 10 |
| R02-17 | "Altered" key on plain diatonic music is a wrong key, and its scale is easily miscounted | Step 10 modes; the trap itself: no |
| R02-21 | A real key change needs a cadence and some length | Step 1.4 "Save: ... key-area length"; step 5.5 "very short keys"; step 9.1 |
| R02-26 | When a bass-note root is probably an inversion | Step 6.3 "A chord is decided with its inversion, over the sounding bass" |
| R02-30 | Jazz ninths are played lightly | Step 10 "then extended chords, when there is annotated music for them" |
| R02-33 | Pedal point: read the upper voices without the bass | Step 5.5 "chords over a pedal point" |
| R03-02 | A foreign note can contradict a chord, not merely be foreign to it | No step (nearest: 6.4 "Each note is judged as chord note, passing note, suspension") |
| R03-03 | Root counts most, then the third, and one note cannot swamp the rest | 5.5 "what may count twice (a held note in two chords, octave doublings, repeated notes, one fact in several terms" |
| R03-10 | A bass note is believed as root only as far as the other notes support it | 6.3 "A chord is decided with its inversion, over the sounding bass" |
| R03-11 | Four-note chords not rooted on the bass need full spelling support | 6.3 |
| R03-15 | Augmented seventh only if both third and raised fifth sound | No step (searched: augmented, raised fifth) |
| R03-16 | A complete plain triad in root position is a strong case | No step (searched: complete, triad) |
| R03-24 | Do not trust the bass as root when it wins only narrowly | 6.3 |
| R03-26 | Minor sixth chord or half-diminished in first inversion: ask the scale degree | 5.4 |
| R03-27 | Minor chord on the bass, or first inversion of the major chord a third below | 6.3 |
| R03-28 | Augmented chord: three possible roots, and often really a plain major chord | 6.2 and 6.4 |
| R03-32 | Pedal point: take the held bass away and read what is above | 5.5 "chords over a pedal point"; 6.4 "neighbor note or pedal" |
| R03-34 | Strong beats favour root position; a sure previous chord counts more | No step for inversions by beat (searched: beat, inversion) |
| R03-37 | Change any number or switch off any rule without rebuilding | 5.1 "each limit lifted; each influence switched off"; 6 "each of the ten parts is measured" |
| R04-04 | A chord is suspect if one of its own notes only passes through | step 6 point 4 (as in R04-03); the passing seventh is not named |
| R04-05 | A thin moment that moves by step may belong to the next chord, not the last | step 5 point 5: "Passages with few notes ... are graded as a group of their own in the trials: whether the key, the neighbouring chords, the beat and the held notes name the chord" |
| R04-07 | Doubt has three separate sources, and the weakest one counts | step 8: "the shares are tested as a measure of certainty" |
| R04-11 | The list of normal root movements | No step named step; step 7 point 1 deals with the leftover rule for uncounted moves (OI-189) |
| R04-19 | A note's place on the line of fifths, and how to tell that it is missing | step 4 point 1 (one list of notes); the trap is not named |
| R05-06 | The chord before a half cadence tells the mode | step 6 point 6 in general; no named step |
| R05-07 | Passing lean or real key change: cadence as gate, length and cadence weight as price | step 5 point 5: "very short keys"; step 6 point 6: "A change of key costs more the farther it goes" |
| R05-11 | Order of names for altered chords: sixth, Neapolitan, applied, borrowed | step 6 point 7 (chord list); no step for a "borrowed" label |
| R05-20 | Substituted chords are recognised, but the numeral stays | step 1 point 6 and step 9 (catalogue) |
| R05-21 | Four textures from how voices move and how far they leap | step 12: "The other voice-leading facts" in general; the classifier is not named |
| R05-24 | The user may lean the analysis toward each of 21 modes | step 1 point 4 saves "mode preferences"; step 1 point 5 removes the presets; step 10 c: "modes first" |
| R06-01 | A key change that lasts only one chord is not believed | step 6.6 "A change of key costs more the farther it goes"; step 5.5 "very short keys" |
| R06-05 | Naming a chord from two notes | step 5.5 "Passages with few notes" |
| R06-07 | Music before the first chord and after the last takes the nearest chord | step 4.2 "upbeats (their notes are read ...)"; step 5.5 "the start and end of the piece (OI-443)" |
| R06-14 | The key signature is read on the clicked staff, or the first usable staff, at that place | step 4.3 "each key signature where it stands" |
| R07-06 | A new key counts only if it lasts and is confirmed by a cadence | step 5, point 5 names "very short keys"; step 6, point 6 makes a key change cost more with distance; no length rule |
| R07-10 | Baroque key signatures with one sharp or flat too few | step 6, point 6 "The key signature leans gently at the start and at each change"; the convention is not named |
| R07-18 | How often a note returns on different beats, and in how many voices at once | step 5, point 5 "what may count twice (a held note in two chords, octave doublings, repeated notes ...)" |
| R07-19 | One printed bar number can mean several bars | step 4, point 2 "One map of the bars: ... upbeats ... split bars"; printed numbers not named |
| R07-20 | Independent check that the music is cut at every note start and end | step 4 "the facts agree exactly with the written scores in a set of test scores" |
| R08-04 | Two-voice keyboard music gives no analysis at all | partly: step 3 'empty movements counted as failures'; the table of the plan names 52 empty movements in the ten collections only |
| R08-05 | Catalogue of the hand-set chord weights | partly: step 5 names the influences and says their strengths are learned |
| R08-06 | Which hand-set influences moved the result, and which never did | partly: step 5 switches each influence off and grades; the small-step versus large-step lesson is not written |
| R08-07 | Adjust a number only if no clear chord becomes wrong | partly: step 3 'open part and closed part'; step 7 learns the values |
| R08-08 | Take one correction away at a time and list what breaks | fully: step 5 'each influence switched off' |
| R08-10 | Bass-led inversion counts less in jazz | fully in kind: section 5 'Values per idiom before step 10' and step 10 'idioms' |
| R08-11 | Keep pieces apart evenly in major and minor | partly: step 3.1 divides 'by work and by collection'; mode is not mentioned |
| R08-13 | How strong a cadence must be before a change of key is believed | fully in kind: step 5 'cadence evidence' |
| R08-14 | For a sixth of the music two chord readings follow equally well | fully in kind: step 6.10 |
| R08-18 | Silence is judged: was the first guess right? | partly: step 3 (empty movements), step 8 (certainty) |
| R08-20 | The lead over the runner-up tells certainty best | fully: step 8 |
| R08-21 | More votes for a cadence did not mean a surer cadence | partly: step 9 (cadences) |
| R09-04 | Is the raised seventh sounding where minor was mistaken for its relative major? | yes for the evidence: step 6 point 6, "The leading tone as a sign of a cadence enters only if it proves itself (L2-S37)"; no for this count |
| R09-05 | Spotting a score printed in another key than its analysis | No step: step 3 point 2, "Look for freely licensed, analyzed music outside the chorales", will bring in new pairs of score and analysis but names no such check |
| R09-06 | Would another key have changed the chord? | yes: step 5 point 1, "gives the analysis the human key, or the human chord boundaries, or the human chords, and sees what still goes wrong" |
| R09-09 | Grading where phrases end and cadences fall, with the first baseline | partly: step 9 point 2 builds "phrase ends, cadences and sections"; their grading is not named |
| R09-12 | How much music a catalogue of named progressions explains | partly: step 1 point 6, "The catalogue of progressions stays, because step 9 needs it"; step 10b "idioms"; no measure of its use is named |
| R09-13 | Chord over a pedal note: compare with the pedal, not with the lowest note of the upper voices | yes: step 5 point 5, "chords over a pedal point", and step 6 point 4 |
| R09-14 | Explaining every changed reading when one analysis replaces another | partly: step 7 point 4, "Adoption needs your yes, with the figures", and step 1, "every present chord, key, key-area and cadence reading is unchanged"; no sorting of differences is named |
| R10-05 | A sounding perfect fifth rules out "diminished" | step 6.4 "Each note is judged as chord note, passing note, suspension, neighbor note or pedal while the chord is chosen" |
| R10-06 | How strongly the bass counts as root depends on its fifth and third | partly: step 6.3 "A chord is decided with its inversion, over the sounding bass" |
| R10-09 | A very short lowest note is not the bass | step 6.3 "A chord is decided with its inversion, over the sounding bass" |
| R10-10 | Pedal-point cases: what is a pedal and what is not | step 5.5 "chords over a pedal point, 6/4 chords…"; step 6.4 names pedal |
| R10-11 | Jazz ninths and sevenths are played lightly | step 10c "then extended chords, when there is annotated music for them" |
| R10-12 | No "sus4" unless the fourth really sounds | step 6.4 (suspension) |
| R10-14 | C minor 7 over F, or F suspended? | No step (step 10c only names extended chords) |
| R10-16 | Scale degrees in the church modes | step 10c "modes first, then extended chords" |
| R10-17 | Which written name a black-key chord gets, in English and German | step 9.1 (writing the symbol); step 10a "misspelled-note measurement" |
| R10-18 | Comparing chord names in steps of detail | No step (measurement is specified separately) |
| R10-19 | Checking chord names with MuseScore's own reader | No step |
| R10-21 | Odd input that must not break the analysis | partly: step 5.5 "Passages with few notes" and "No chord here" over sounding music |
| R10-22 | Self-check of a written chord track against its own notes | No step (searched: check, consistent, cadence) |
| R10-23 | Two complete real scores: Poulenc and Bach organ | partly: step 4 "a set of test scores" could use them |
| R11-02 | Dm6 or half-diminished B7 over D: the degree in the key decides | Step 6.7/6.9 in general ("Chords are linked across key changes..."); no step names it. |
| R11-04 | Inverted half-diminished seventh must show all four notes; a short bass note still counts | Step 6.3 and 6.5 "Notes count by length and beat." |
| R11-06 | Augmented triad: three possible roots, the surroundings choose | Step 6.2 "Keys and chords are spelled". |
| R11-10 | Pedal point: a foreign bass under a complete upper chord | Step 5.5 "chords over a pedal point"; step 6.4 "...or pedal" |
| R11-21 | Old scores with one flat or sharp too few | Step 6.6 "The key signature leans gently at the start and at each change."; bug A5 |
| R11-26 | The seven church modes told apart by their keynote alone | Step 10c "modes first" |
| R12-02 | Relative keys decided by whose tonic chord is complete (chorale BWV 227 no. 7) | step 5.2 reads wrong passages; no named step for this case |
| R12-08 | The church modes recognised by one telling note | step 10c "the increments already named in the specification, modes first" |
| R12-09 | Fourteen modes of melodic and harmonic minor, each with its telling notes | No step; step 10c "modes first" means church modes |
| R12-13 | Check: re-reading a stretch with its ends held gives the same keys | step 2 "a test over every caller"; not this check |
| R12-15 | Home key pair as backbone, few other keys allowed in | step 6.8 "The limits of six keys ... go" |
| R12-19 | How likely each of 21 modes is, for five styles | step 1.4 "mode preferences"; step 10 "A choice can return in step 10 if idioms prove useful" |
| R12-24 | A new key holds for at least five chords and has its own cadence | step 1.4 "key-area length"; step 5.5 "very short keys" |
| R12-27 | Written signs that a phrase ends, with a chorale as check | step 1.2 "a new reader of fermatas, breaths, bar lines, tempo marks and key-signature changes"; step 4.3 |
| R12-34 | A very short low note is not the bass | step 6.3 "over the sounding bass"; step 6.4 |
| R13-04 | Too few notes: do not name a chord whose own tones are not heard | step 5 partly: "Passages with few notes" are graded as a group of their own; 2.4: "A failed reading is reported as failed" |
| R13-05 | Thin passage: does the chord carry on or is a new one arriving? Look at the next full chord | step 5 partly: "Passages with few notes" are graded as a group of their own |
| R13-07 | Confidence compares with the best different chord, never with an inversion of the same one | 6.10 partly: "each its share"; 6.3: "with its inversion" |
| R13-08 | Widen the listening window until three different notes have sounded | 6.3 and 6.4 judge whole chord stretches; no window |
| R13-09 | Analysing a selection: ask for more music at the edges, and get the same answer as from the whole piece | No step |
| R13-12 | Rules for each cadence type, with test cases | 9.2: "phrase ends, cadences and sections"; also names the fault that every V to I is marked perfect, even when inverted |
| R13-14 | Which root movements between chords are normal | 6.5 chord succession is learned; the interval list is not named |
| R13-18 | Augmented sixth, Neapolitan or borrowed chord: spelling and order of tests | 6.7: "German and French sixths, the Neapolitan with its root, and secondary dominants of any degree"; 6.2 |
| R13-20 | Which scale degrees in the bass lean to tonic, subdominant or dominant | No step |
| R13-22 | A short visit to another key keeps the home key; undecided chords stay visible | 6.10; 7 publishes key and chord together |
| R13-23 | Grouping into phrases: codetta, cadence near a phrase end, key areas on their own | 9.2: "phrase ends, cadences and sections" |
| R13-25 | Reading sharps and flats on the line of fifths, and the trap at the flat end | 6.2: "Keys and chords are spelled, so the same music gives the same answer in any key or spelling" |
| R13-26 | Cutting the music into slices: the set of cases | 4.1: "ties joined, voices kept"; 4.3: every sounding note, silences, grace notes, fermatas |
| R14-06 | Same notes, different bass: the harmony changes on beat 3 | step 6.3: 'A chord is decided with its inversion, over the sounding bass'. The test score is not named. |
| R14-07 | Small scores for chord rhythm: changes on the half bar, and over a held bass | steps 4.3 ('every sounding note'), 5.5 ('chords over a pedal point') and 6.3. |
| R14-09 | Dvorak op. 8 no. 6, bar 4 beat 2: a truly ambiguous chord | step 8: 'The runner-up readings ... are published'. Passage not named. |
| R14-11 | Completeness check: every struck moment must have a chord, and the chord track no leftover rests | step 3.3 'empty movements counted as failures'; step 6.8 'One stretch that cannot be read never empties the readings around it'; A32 tuplets. |
| R15-04 | Small window beats whole score where harmony moves fast | step 2 (passage reading; growth settings chosen) covers the use, without the figure |
| R15-05 | Setting a display threshold by matching how often it lets something through | step 7.4 (these limits "would mean nothing with the new ones") and step 8 (shares "in place of today's raw gap between scores") |
| R15-07 | Very short chords hidden from the page, with a count of what is hidden | No step (searched: half a beat, sub-beat, hidden symbols) |
| R15-08 | Sorting every difference between two analyses into named causes | partly: step 1 "Done when: every present chord, key, key-area and cadence reading is unchanged"; the step 7 replacement names no such listing |
| R15-10 | Recognising the texture of a passage from how its voices move | partly: step 5.5 deferred candidate methods; step 12 generic |
| R15-12 | What must be read and what must not, judged by part name | step 4.1 "our own chord track, even when renamed" (A34); harpsichord case not named |
| R15-14 | The program and the grading script must name chord kinds alike | No step (searched: quality map, names) |
| R15-16 | The key menu must agree with the reading | step 8 (runner-up readings published); check not named |
| R15-17 | Two small known-answer cases: BWV 227.7 bar 9 and Dm7-G7-Cmaj7 | step 1.1 switches the tests to the present analysis; the jazz case goes in step 3 |
| R15-18 | Which styles the eleven test scores cover, and which they do not | step 3 ("make the classical collections a standing test") covers styles more widely |
| R16-07 | From which key a borrowed chord comes: the nearest key that holds all its notes | No named step for the source key. Step 6.7 covers secondary dominants; step 9 removes 'key-area rules'; step 11 'display' in general. |
| R16-09 | How likely each of 21 modes is, per style | Step 1.4 'Save: ... mode preferences'; step 1.5 'The preset choice leaves the preferences'; step 10 'settings, hints and idioms ... modes first'. |
| R17-04 | How easily the key may change: the measured trade-off | step 6.6: "A change of key costs more the farther it goes, rising step by step with the distance" |
| R17-07 | Look for cadences between decided chords, not between every moment | step 6.9: "Chords are linked across key changes, repeats and silences" |
| R17-09 | Switch one rule off and list every reading that changes, near and far | step 5.1: "each influence switched off" |
| R17-17 | Over a held bass, is the upper chord among the rivals? | step 5.5: "chords over a pedal point"; step 6.4 "pedal" |
| R17-19 | Leaving a chord open hides as many right answers as wrong ones | step 8: "the shares are tested as a measure of certainty" |
| R17-22 | Jazz ninths are played softly or briefly: accept them at a lower weight | step 10.c: "modes first, then extended chords, when there is annotated music for them" |
| R17-24 | Without the major/minor tag, wrong-key passages tripled | step 3.3: "once with the major/minor tag hidden"; step 4: "The major/minor tag is not read" |
| R17-27 | Measure the settings musicians really get, and stamp them on the result | step 10.a (see which settings move the answers) |

## G. Judged not worth keeping: 171

For each, the reason in one line. The full text is in the same table file.

| Id | What | Why not |
|---|---|---|
| R01-04 | A note counts by how long it sounds and how strong the beat it starts on is | Specification and plan have it. |
| R01-06 | Beat-strength tables for chord and key | Specification, plan and present code all have beat strength; weights are to be fitted, these are unproven. |
| R01-09 | Phrase ends heard from the notes themselves | Fully in specification, decisions and plan. |
| R01-11 | The harmony may change wherever a note starts or stops | Present, specified and planned. |
| R01-12 | No chord change in the middle of a tuplet | For inference the off-grid class covers it better; the writing need is saved by the plan. |
| R01-17 | No stretch may stay without a reading | Specification and plan have it. |
| R01-24 | Chords shorter than a quarter are absorbed | Deliberately replaced by a cost. |
| R01-27 | A chord's key is the key that holds for most of it | Superseded and specified. |
| R01-28 | Read back from a selection until the key settles | Present, specified, planned. |
| R01-29 | Changing the key afterwards must not silently rename chords | Joint decision removes the problem. |
| R01-30 | Which staves and notes count as music | Specified and planned; the units stay. |
| R01-31 | An applied dominant is known by what follows | Specified and planned. |
| R02-03 | Signature and declared major/minor as a gentle hint; the tag-hidden test | Specification and plan have it, and go further by barring the tag. |
| R02-05 | Too few different notes: keep the written key | Deciding over the whole passage makes the special case unnecessary. |
| R02-07 | Decide the key over the whole piece and mark where the runner-up is close | Specification and plan have a fuller form: the share of each rival over all readings. |
| R02-09 | Redo one stretch with the keys at both ends held fixed | A question of speed. The staying analysis already has its own way of reading a span. |
| R02-11 | The key's own triad as evidence, with a limit on long notes | Reading key from chords as degrees replaces it. |
| R02-13 | The leading tone as a sign of the key, and why it must not be raised | Specification and plan already treat it with this caution. |
| R02-16 | Name the key with the spelling nearest the written signature | Present now, and to be replaced by reading the spelling. |
| R02-18 | Find a full cadence without knowing the key | Specified with the flaw stated. |
| R02-20 | A major last chord does not make a minor piece major | The specification states it as part of the minor mode. |
| R02-23 | Let only a few keys compete: home pair and keys the piece cadences in | The new design forbids such a short list, and the failures are on record. |
| R02-24 | Let chord and key help each other only where both are in doubt | The whole method now decides both together everywhere. |
| R02-29 | Small leans for a chord's root: in the key, spelled consistently, or resolving as expected | Fitted progression and spelling terms contain these; the root-staying reward is rejected on evidence. |
| R02-32 | A very brief low note is not the bass | The structural bass of the specification covers it. |
| R02-34 | Written chord symbols, Roman numerals and Nashville numbers as evidence (never built) | Ruled out on purpose, and there was no rule to lose. |
| R02-35 | Thin textures: one or two notes on a strong beat still need a chord | No minimum exists in the new design. |
| R03-04 | Notes spelled as the chord requires count for it | Specified and planned in full; the measurement above confirms its importance. |
| R03-12 | Choose bass note and chord together when the bass moves | Specified and planned in a better form. |
| R03-14 | Do not be sure of a big chord from few notes | Covered by the coverage term. |
| R03-17 | Chord roots within the key signature's notes | Chord given key is a fitted table in the new design, much finer than this. |
| R03-18 | The same root tends to continue, except over a bass foreign to it | The new design has decided against this and replaces it by spans and a boundary decision. The cases remain good tests. |
| R03-19 | A chord whose root falls a fifth to the next is likelier | Contained in the fitted progression table. |
| R03-20 | A diminished chord points to the note a semitone above | Contained in the fitted progression table. |
| R03-23 | How diminished, half-diminished and augmented chords resolve | Contained in the fitted progression table. |
| R03-30 | A seventh in the bass belongs to the chord | Covered in full. |
| R03-31 | E minor over C or C: ask where the bass goes next | The new method weighs neighbouring chords in both directions. |
| R03-35 | Do not let assumed progressions decide where chords begin | The new design removes the cause. bwv355 bar 15 is a good test. |
| R03-38 | Fixed order for ties, and near-ties to watch | Specified. A tie order by pitch class would even break the demand for the same answer in every key. |
| R03-39 | Always keep a rival with another root | Rivals with their weights are specified in a better form. |
| R04-03 | Is this note a chord note? Movement first, beat and length last | Specification and plan both hold it, in a better form. |
| R04-06 | No new chord from fewer than three of its own notes | Decided against as a rule, with the open remainder already named in the plan. |
| R04-09 | Each kind of doubt is settled by its own evidence | The rebuild weighs all this evidence at once instead of afterwards; the sequential form was measured and failed. |
| R04-10 | Overturning a confident chord because the progression looks odd does harm | A closed line whose figures are safe in the decision register. |
| R04-12 | How applied and leading-tone chords resolve | Covered by applied chords in the vocabulary with counted resolutions. |
| R04-14 | The bass degree leans towards a function | Named in the specification's list of comparisons and in the plan step that settles them. |
| R04-15 | Both rivals often move normally: a preference among normal moves is needed | Counted probabilities are exactly the missing preference. |
| R04-16 | Widen the view only until a harmony is in sight | Deciding the length of each harmony together with the chord makes a viewing window unnecessary. |
| R04-17 | Keep the previous chord and every serious rival alive | Held more completely by specification and plan. |
| R04-18 | Ask for more music only where the edge could change the answer | The present growth rule tests the answer itself, which is stronger. |
| R04-20 | Average spelling of a passage shows the direction of modulation | The spelling of each note against each key contains the average and more. |
| R05-04 | Cadence type rules | Specification and plan hold it in a better form. |
| R05-08 | A later strong cadence may overturn a confident earlier key, once | The one-decision design reaches the aim directly. |
| R05-09 | How sure is a chord's function: cadence, lawful step, margin | Shares of whole readings replace a hand-added score. |
| R05-10 | Spelling separates the German sixth from the dominant seventh | Specification and plan hold it fully. |
| R05-12 | Roman numeral read off chord, key and next chord | Held everywhere. |
| R05-13 | A written boundary cuts the piece; a cadence does not have to be there | Held; the off-boundary cadence was decided on record. |
| R05-14 | Codetta: a strong ending followed closely by a weak one | Specification holds it better. |
| R05-15 | Say when a phrase is cut off by the selection, and that more music would complete it | Held. |
| R05-16 | Key areas cross phrases, and their sureness is the length-weighted average | Held. |
| R05-22 | Ask for more music until the answer stops changing | Held; the point that two empty answers do not count as agreement is in the plan too. |
| R05-23 | A harmony can change only where a note begins or ends | Specification and plan hold it, silences included. |
| R06-02 | A silence keeps the harmony before it | Specification and plan hold it fully, and as weighed evidence instead of a fixed rule. |
| R06-08 | The chord is stated anew in every bar; inside a bar equal chords are joined | A display habit that harmed the reading. The specification rules the opposite. |
| R06-09 | A chord counts as belonging to the key only if every sounding note does | The chord-based definition is better: passing notes should not make a chord foreign. Nothing is lost. |
| R06-10 | Only a confident key opens a new key area, and numerals follow the governing key | Ruled away knowingly and planned. The key-area numerals are a display choice on record in D-472. |
| R06-11 | Grow the passage bar by bar until the answer stops changing | Specification and plan hold it, including the detail that the shown text must also be stable. |
| R06-12 | Measured: reading a small window beat reading the whole score with the old analysis | Safe in D-286 and its own document. The cause was the old analysis' coarse regions, so the figures do not carry over. |
| R06-13 | Fallback: read only what sounds at the clicked moment | Never used in practice, and the rebuild removes the empty answers it guarded against. |
| R06-15 | Simple cadence rules from chord pairs | The specification replaces every part. |
| R06-16 | Pivot chord: the last chord that fits both keys, if the new key is confirmed | Knowingly replaced by the ratified form; key confirmation is handled by the cost of changing key. |
| R06-17 | A held bass under changing chords is marked "G ped." | The musical fact is specified more broadly, and OI-194 keeps the label itself. |
| R07-03 | Accept one- and two-note sonorities as chord candidates | Specification and plan hold it fully. |
| R07-04 | Phrase ends from fermatas make cadences weigh more | Held in the present analysis, the specification and the plan. |
| R07-07 | Key path that sums soft clues and couples chord and key only where both are unclear | Fully replaced by the joint decision in the present analysis, specification and plan. |
| R07-09 | Order of special chord roles: augmented sixth, Neapolitan, borrowed dominant, mode mixture | Specification and plan hold it; a fixed order of tests is replaced by weighing. |
| R07-13 | Hide the file's major/minor tag to see how much the analysis leans on it | Plan and specification hold it fully. |
| R07-14 | Two kinds of certainty about the key: this moment, and the whole sequence | The rebuilt shares over whole readings replace both measures. |
| R07-15 | A third possible root is often in play | Recorded with its figures in the register, and held by specification and plan. |
| R07-16 | Decide the chord again under each other possible key | Result is on record and the plan has a stronger trial. |
| R07-21 | Preference table for major, minor and 19 other modes, per style | The plan already saves it by name, and the values are hand-set. |
| R08-12 | Changing an earlier chord because of what follows did more harm than good | Rule rejected and finding kept in the specification. |
| R08-15 | Chords whose root the notes cannot tell are graded apart | A better version stays. |
| R08-16 | Numerals graded at three levels of strictness | Kept in the remaining grader, the specification and the plan. |
| R08-17 | The slash in V6/5 is not the slash in V/V | The remaining reader does it, with tests. |
| R08-19 | Two versions compared on exactly the same moments | The remaining tools place annotations from the score already. |
| R09-08 | How many chords really compete at one moment | Specification, plan and decisions register hold the idea and the figures. |
| R09-11 | Grading key changes: right place, wrong key | Held by the specification and the kept matcher. |
| R09-15 | Re-reading a chord with its neighbours but the same notes changed nothing | A finished finding whose report stays, about a step the rebuild does not have. |
| R09-16 | Checking that two routes to the analysis give the same chords | With one analysis there is nothing to compare; it holds no musical rule. |
| R09-17 | Comparing chord roots fairly on music kept apart | Specified better and planned. |
| R10-24 | How sure we were of the last chord should weigh on the next | Weighing whole chains of chords contains this automatically. |
| R10-25 | Joining repeated notes: keep the lower one and the known spelling | The new analysis does not merge notes. |
| R11-03 | Do not mistake the third in the bass for the root (F# minor against D/F#) | Principle fully in the specification and the plan; the thresholds only had meaning on the old score scale. |
| R11-07 | Augmented or major on the same root: prefer major | Exactly what judging chord notes against passing notes is for; in specification and plan. |
| R11-08 | A minor over G is A minor seventh | Covered by deciding the inversion with the chord. |
| R11-09 | The next chord tells whether the bass is the root | The specification rests on the very finding (ledger C2, C41); a whole-sequence choice contains it. |
| R11-11 | A passing eighth lower than the bass is not the bass | Fully specified and planned; passage kept in R11-20. |
| R11-12 | A complete triad on its root beats an incomplete chord over the same bass | Purity plus coverage is exactly this. |
| R11-13 | A chord does not continue if its root cannot carry the new bass | The specification removes the cause. |
| R11-14 | Falling fifth to the next chord supports the root | Superseded by the better form in the specification. |
| R11-15 | A diminished chord points a semitone upward to the next root | Spelling and learned moves replace it. Side finding carried by ledger C33: a rule demanding 4 notes misses the hard 3-note cases. |
| R11-17 | Evidence from neighbouring chords was kept out of the search for boundaries | An artefact of deciding in two steps; the specification removes it. |
| R11-19 | What to do when two readings score exactly alike | Counting up from C is itself listed as a bug; the specification has the better rule. |
| R11-22 | A new key must win clearly; and a reading promoted by a rule must not keep its old certainty | Whole-reading choice with shares removes both the margin and the flaw. |
| R11-23 | Fewer than three different notes: no key can be known | Named in the plan and covered by shares; the fixed count of three is explicitly not wanted ("never a rule on the number of notes"). |
| R11-24 | A chord change where most sounding notes change | Notes that change without harmony (arpeggio, passing notes) defeat it; the joint choice supersedes it. |
| R11-25 | Chords shorter than a quarter are absorbed; equal neighbours are merged | Merge rule specified; the fixed limit would erase true quick changes. The examples stay in R11-20. |
| R11-27 | An unsettled opening of a selection looks back until the key settles | Built, specified and planned. Only the musical answer (A minor alone, C major in context) is not tested any more; it is saved in R11-20. |
| R11-28 | Switch off one rule at a time and look at every change | The method lives in the specification and plan; the old switchboard serves only the old constants. |
| R11-30 | Every stretch carries the other keys it might be in | Fully specified and planned. |
| R12-03 | The written key signature pulls the key toward itself | Held by both specification and plan. |
| R12-04 | Long, bass and strong-beat notes speak louder for the key | Replaced on purpose by reading keys from chords weighted by length and beat. |
| R12-05 | A long stay on the tonic hides the key: Mozart K. 279 opening heard as F, not C | Lesson and test are both already saved by name. |
| R12-06 | Notes foreign to the scale count against a key, in degrees | Learned, spelled evidence replaces it. |
| R12-07 | Sureness of the key from the lead over the runner-up | Measured shares replace the hand curve. |
| R12-10 | Changing key costs more the farther it goes, and extra between relative keys | Distance is planned; the relative-key term is already on the list of forms to compare. |
| R12-12 | A near-tie of keys is reported, with the runners-up in order | Held in better form. |
| R12-14 | A "major" or "minor" tag in the file as a hint only | Decided: the tag is not read. |
| R12-16 | Only a note set matching exactly one chord is certain without a key | Joint choice everywhere makes the split unnecessary. |
| R12-17 | Look further ahead only while unsure of the key | Growth until stable is ratified and planned. |
| R12-18 | Which signature belongs to each mode, and which spelling to show | Standard theory; spelling comes from the score in the rebuild. |
| R12-20 | A cadence can be recognised before the key is known | Specified and planned. |
| R12-23 | A minor piece ending on a major chord is still minor | Ratified in the specification and covered by the acceptance condition of step 6. |
| R12-25 | A lean to another key is passing until length, cadence and spelling outweigh it | The whole-sequence weighing of both readings is ratified. |
| R12-26 | Finding phrase ends from pauses, long notes and leaps in every voice | Ratified and planned. |
| R12-28 | Which notes count: no drums, hidden staves, silent, invisible or grace notes, nor our own chord track | Specified and planned. |
| R12-29 | In compound time the main inner beat is strong | Specified and planned; numbers are to be learned. |
| R12-32 | A new harmony where the set of struck notes or the bass changes | Boundary and chord are chosen together in the rebuild. |
| R12-35 | Tied and long notes as one, doubled voices kept, grace and cue notes marked | These tests and the note reader stay. |
| R13-02 | Chord note or ornament, decided by how the note is approached and left | Specification and plan carry the whole idea with weighed evidence, and forbid the fixed cuts used here. |
| R13-21 | Overruling a clear chord from the progression, with a bar that rises with confidence | Measured to do harm and excluded by the specification. The lesson, that a progression should not overrule clear notes, is recorded in D-383. |
| R14-04 | Mozart K. 279, opening: C major, once read as F because the leading tone fell just under a hard limit | Saved by name in the plan and the principle is specified. |
| R14-10 | The opening key must come from the notes, not from a label in the file | Ruled, specified and planned. |
| R14-12 | How certain the key must be before it is written into the score | Display only; the present values stay until step 7 replaces them. |
| R14-13 | Written chord symbols, and our own chord track, never influence the analysis | Ruled, specified, present and planned; the test stays. |
| R14-14 | One analysis everywhere: click, menu, written symbol and chord track agree | This is the plan's standing condition; the tests stay. |
| R14-15 | Chord symbols and Nashville numbers for each chord type, including exceptions | Display only; code and tests stay. |
| R14-16 | Tuning: a held note may be split and retuned when the harmony changes | Uses the analysis, does not inform it; code, tests and scores stay. |
| R15-06 | Speed baselines for clicking a note | Speed only; the kept latency test does the same for the new path. |
| R15-09 | Written marks that divide a piece, and how much music lies between them | The test stays and the specification and plan hold the facts; note only that step 1.2's shorter list omits rehearsal marks, repeats and silence. |
| R15-11 | Widen the passage until the answer stops changing | Specified and planned with ruled settings, including the special case of empty answers. |
| R15-13 | Bar numbers do not identify bars | Specified and planned; the test concerns a deleted diagnostic option. |
| R15-15 | A settled reading is overturned only by enough contrary evidence, with a trace | Tried, found harmful, and replaced by a better principle; BWV 284 survives as a modulation case in the chorale test. |
| R16-01 | A new key must hold for eight beats before it is shown; the opening key is exempt | Specification has the idea in a better, fitted form and the plan saves the key-length mechanism by name. |
| R16-02 | A key is shown as certain, as doubtful with a question mark, or not at all | Display only; certainty is rebuilt in steps 7 and 8. |
| R16-03 | The same chord is written again when it returns or continues two beats or more later | A matter of where symbols are repeated for the reader; it changes no reading. |
| R16-04 | Which harmony covers a moment that no harmony covers | The specified analysis has no gaps, so nothing is left to repair. |
| R16-05 | The chord common to the old and new key, looked for backwards from the change | Read off after the choice; ruled and planned. The backward search is only a display convenience. |
| R16-06 | The relation between the old and the new key put in words | The musical distance is in the specification; the label can be computed from any two keys. |
| R16-08 | If unsure of the mode, say only major or minor | The same-tonic reduction is already in the specification; without mode names there is nothing to fall back from. |
| R16-11 | Very short harmonies are heard but not labelled | Display threshold; the analysis must not use one. |
| R16-13 | The program's own chord track, hidden staves and percussion are not music to analyze | Named in the plan and mostly in the specification. |
| R16-14 | How the reduction is voiced and spelled | Writing out, not analysis. |
| R16-15 | Chord-track symbols: no root means no symbol, and suspended chords with a raised fifth are rewritten | Display. The rewrite matters again only if extended suspended chords are added in step 10c. |
| R16-16 | Notes of triplet length must not leave tiny rests or damage the tuplet | Engraving repair, no influence on chords or keys. |
| R16-17 | Cutting harmonies where the set of notes changes enough: threshold and why it failed | The specification has the better method, and the failure is on record. |
| R16-18 | Retuning a chord: from the root, with an average of zero, or drifting freely | Uses the analysis, does not feed it. |
| R16-19 | A held or tied note under a changing harmony: one tuning, or cut and slurred | Playback matter; the related analysis idea is in L2-S9. |
| R17-05 | Does hearing the earlier music change the reading of a selected bar? | The present code, the specification and the plan all have it. |
| R17-06 | Judge each note as chord note or passing note, then read the chord again | Specified and planned in a better form, decided jointly. The old constants are hand-set. |
| R17-08 | Letting the expected progression overrule a chord does harm | The finding is on record in the decisions and the design already obeys it. |
| R17-10 | A key change is accepted only if a cadence outweighs trust in the home key | Replaced by a ruled statement that quotes the old measurement. |
| R17-11 | Cadences only at phrase ends, in seven kinds, weighed by strength | Specified more fully and planned; the weights are hand-set. |
| R17-13 | Keep the seventh with the chord all the way to the numeral | In the specification, and the remaining gap is a planned repair. |
| R17-14 | German sixth or dominant seventh, told by the spelling | Specified, planned and partly present. |
| R17-15 | In a new key, move tonic, mode and signature together | The present record already carries these together, and the specification goes further by spelling the key. |
| R17-16 | Trying each rival key for the chords gains almost nothing | Recorded in the decisions and ledger; the design supersedes it. |
| R17-20 | Separate errors nobody could avoid from the notes from real ones | The method survives in a tool that stays, and in the specification and plan. |
| R17-25 | Mark a phrase cut by the selection, and its codetta | Specified fully and planned. |
| R17-28 | A player who switches from drums to a pitched instrument | The part that stays already does it correctly; only the old main routine decides at the first moment. |
