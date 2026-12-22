# Run 6 of the fix plan: the held fixes and the gate's three questions (a decision for you)

Phase 5 of 5 (the fix plan), group 1 of 5 (measurement), run 6 of the fix plan. Written by the Cowork side on
2026-12-22 from the report `records/cc/reports/cc_report_fix_plan_run6_2026_12_22.md` (commit `ff475d1b45`) and its
evidence in `records/cc/reports/run6/`, checked against the repository: HEAD equals GitHub, nothing under `src/`,
`tools/robust_stop/` or `tools/corpus/` changed, and the only change under `tools/joint_estimator/` is the
fold-assignment guard you had already settled.

**Fresh reader's check:** done 2026-12-22: three readers (facts, decision quality, consistency), then two corrections
readers; every first-kind point is corrected.

## What run 6 did

- 32 of 37 fixes to the Python measurement tools are committed. Each one left the gate's a8 output byte-identical and
  our analysis untouched. Seven of them change a side tool's own figures, each measured before and after
  (`run6/figures/`).
- Five are held. Four would change the gate's committed reference: three move figures (K1-3, K1-4, K2-5) and one only
  a title line in three of the gate's files (K8-6). The fifth broke the tools because two pieces clashed (K7-5, a plain
  repair, Part B).
- The three gate questions were measured, not decided.

None of the recommended answers changes the analysis (Q2 (b) would change its confidence figures). Q1, Q3, Q4 and Q5
change how precisely we measure it, and through that, how reliably later changes to the analysis are judged; Q2
decides when the fitted records follow the corrected code.

## The figure that falls from 72.5 % to 53.5 % (K2-5)

**What it measures.** compare_rn, a side tool, publishes a "Roman-numeral agreement": the share of the music where its
label matches the human label. Until now it counted two kinds of match as agreement:
- an **exact** match: the whole label is the same (`V6/5` against `V6/5`);
- a **partial** match: the same root note and the same major/minor case of numeral, but the whole label differs: the
  inversion, the seventh, the applied target, or the numeral itself when the local key differs (`V6/5` against `V7`,
  `ii` against `ii6`, `V` in C against `I` in G). A pair where one label
  cannot be read but the roots agree was also counted as partial.

**Why it falls.** K2-5 counts only exact matches as agreement, as the measurement design you ratified on 2026-12-09
requires (M-S23 and M-S24: partial credit is not agreement). By duration, 72.5 % of the music matched exactly or
partially; 53.5 % matches exactly; the other 19 points were partial matches. (53.5 % includes K2-5's second part, below;
exact matches alone are 52.9 %.) Counted by label instead of duration, it falls from 74.5 % to 61.2 %.

**Why the gate's column does not move.** The gate's own Roman-numeral column, 72.53 %, counts the same two kinds of
match, which is why it equals compare_rn's old figure. K2-5 does not touch that column (it lives in a8, another
piece's file), so run 6 left it for later. Only K2-5's second part reaches a8, and only its exact/partial split.

**Which number is right.** Neither one alone. 72.5 % treats a partial match as full agreement, so it overstates how
often the whole label agrees. 53.5 % is the honest whole-label figure, but taken alone it hides how much of the label
is right. The design asks for both: the whole-label share, and a share for each part of the label, instead of two
exclusive buckets (M-S24). compare_rn keeps printing the partial share on its own line.

**K2-5's second part** treats spellings the two standards define as the same as equal (`V65` and `V6/5`). It moves
compare_rn's exact figure by 0.6 points and the gate's exact/partial split by 47,040 ticks (exact up, partial down;
interval [36,000, 58,080]). Root, Roman numerals and key do not move.

## The questions

### Q1. The re-baseline for the parser and comparison fixes

Four held fixes would change the gate's reference:
- **K1-3:** the parser now reads the When in Rome Neapolitan (`N`, `N6`), which it used to skip. Six Neapolitan
  labels in five chorales are now graded (N counted 8 Neapolitan tokens in the files; these six are the ones K1-3's
  run moved). At two pivots the Neapolitan becomes the graded label in place of the pivot's first
  numeral, so the local key there changes.
- **K1-4:** applied chains such as `V/V/III` are rooted through the whole chain: three roots change.
- **K2-5's spelling part** (above).
- **K8-6:** the title line of three gate files reads "a lower bound on disagreement with the human annotation"
  instead of "genuine". Wording only.

Together they change the reference by: root agreement +0.021 points [0.000, +0.044]; Roman numerals +0.018 [+0.003,
+0.038]; local key −0.015 [−0.045, 0.000]; the exact/partial split +46,080 ticks [+35,040, +57,360]; hard-stop duration
1,009,320 → 1,007,640; 3 root-failing runs added and 6 removed, each named in the held-patch files. K2-5's exact-only
part moves no gate figure, so splitting it off (Part B item 1) leaves these figures as they are. K1-3's protocol
checks hold as written (Part B item 2).

- **(a) Ratify these figures now. The next run commits the four fixes, with a snapshot of the outgoing reference and
  the re-baseline, only if the protocol's checks hold and its figures equal these; otherwise it stops and comes back
  to you (recommended).**
  - Objective: the gate grades six Neapolitans and three chained applied chords as written. A small, measured gain in
    measurement precision: among the agreement figures only the Roman-numeral change is outside its uncertainty; the
    exact/partial split also moves beyond it. No effect on the analysis.
  - Principles: block (A)'s re-baseline discipline and #14 (you ratify, one revertible commit per fix); #9 (we grade
    against an accurate reading of the human labels) and #10 (a code defect is worth fixing).
  - Meta: the gate's reference.
- **(b) Wait, and re-baseline once more parser fixes have gathered (the German and French sixths are still skipped).**
  - Objective: the same measured gain, later; the gate keeps grading against a slightly wrong reading meanwhile.
  - Principles: fewer re-baselines, but known parser errors are kept longer (#9).
  - Meta: as (a), later.
- **(c) Drop the four fixes.**
  - Objective: the measured gain is forgone; the parser's known misreadings stay in the gate for good.
  - Principles: against #9 and #10.
  - Meta: nothing changes.

### Q2. K4's fixes and the fitted records

K4 corrected the fitting and calibration tools (the ratified design's split and direction rules), but no fit was
re-run (your ruling of 06:29, Q4 (b): fitted tables, weights and calibration maps stay the fit-time record until group
3). The committed records now differ from what the corrected code would write in four ways: the calibration maps' gap
direction has the opposite sign; the fit ledgers' rows would carry their provenance; the audit's default rule list
drops four gates the loader already rejects; theta_fit's loader now skips pieces with no regions or a failed
alignment (no figure changed on today's data). The 06:29 ruling declared such a gap (#23) for the new placement only.
If you choose Q3 (a), the L3 calibration's label moves from the home key to the local key, a fifth difference.

- **(a) Widen the declared gap to cover these four (and the fifth, if Q3 (a)), bounded to the committed fit-time records and retired at group 3's
  refit (recommended).**
  - Objective: no effect on the analysis now; the analysis keeps running on the records it was fitted with. At group 3
    the refit uses the corrected code. No effect on inference or measurement precision until group 3; what the corrected code
    does to the calibration's precision is unmeasured (measured at group 3's refit).
  - Principles: #23 (a gap declared, bounded and ratified, with its retirement named); consistent with 06:29 Q4 (b).
  - Meta: the fitting tools' committed records.
- **(b) Regenerate the affected records now.**
  - Objective: the calibration maps would change before group 3, and the analysis's confidence figures with them,
    from tables group 3 will redo anyway. Effect unmeasured.
  - Principles: closes the gap at once (#16), but refits ahead of the order you ruled (00:33, 06:29).
  - Meta: the calibration maps, the fit ledgers, the analysis's confidences.

### Q3. The home key of a When in Rome file (D1)

When in Rome files write no home key. The gate's "home key" column (56.44 %, ratified at 13:18 as part of the
reference) is graded against a guess: the first key of each file. The guess is usually sensible: it is the
annotator's most-used local key in 275 of 316 chorales. But it is not an annotation, and the one other source N tried
gives no chorale a home key. (For bwv365 the parser's guess is not even the first key.) The local-key column, 82.57 %,
is the same under every option. The design you ratified on 2026-12-09 (M-S5) says such a file has no home key and is
counted "not covered".

- **(a) Do as M-S5 says: the home-key column reads "not covered" on When in Rome files; the local-key column stays
  (recommended).**
  - Objective: no figure is graded against a guess. On the chorales the gate loses its home-key figure (measured: it
    covers 0 of 316). Side readers lose their ground truth there too: stage5's key share, the key-disagreement
    classifier, compare_rn's S1/S2 split, a8's variant-(a) key figure, and the label the L3 calibration learns from
    (moving that label to the local key changes it on 37 % of the graded time; what that does to the calibration is not
    measured; it waits for group 3's refit and is declared with Q2's gap). Seven older probes that read it were not
    measured.
  - Principles: follows M-S5 and #19 (no instrument without established ground truth). It also withdraws, on these
    files, block (A)'s rule that key agreement is reported against both the home and the local key (OI-143), whose
    reason rested on the guessed home key; block (A) is rewritten before the change (#22).
  - Meta: the gate's published columns and the side readers.
- **(b) Keep the first key, renamed "first key of the file", not ground truth.**
  - Objective: no change in precision: the same measured 56.44 %, honestly named. It measures agreement with a
    sensible guess, not with an annotation.
  - Principles: honest naming, but it keeps a figure the ratified M-S5 says has no ground truth; bwv365 needs its own
    settling.
  - Meta: names only.
- **(c) Keep it as it is.**
  - Objective: no change: a measured 56.44 % graded against a guess, published as home-key agreement.
  - Principles: against M-S5 and #19.
  - Meta: nothing changes.

### Q4. How disagreement is counted (D2)

**Today.** The gate follows two July rulings. OI-33: when our analysis gives no root, that counts as a disagreement;
when it declines a key, that time is left out of the key share. OI-155: a key mode we do not recognize counts as
declined. In practice today's code already counts a declined key as a disagreement, against OI-33's wording; nothing
shows because no key is declined today.

**The design (M-S11, M-S16, M-S17)**, grouped by the run into five conventions:
- **C1:** side tools count by duration, not by region. It changes only side tools, by 0.6 to 2.7 points each
  (unmeasured for three tools for want of inputs).
- **C3:** our unreadable key counts as a disagreement; **C4:** an unreadable human key is left out of the key
  denominator; **C5:** left-out time is published by cause. These change no number today.
- **C2:** annotated time where our analysis publishes nothing is charged as disagreement. Today that is 40,320 ticks
  in 42 chorales, **and all of it is silence**: a human label that begins on a rest, where no note sounds. It lowers
  root agreement by 0.43 points and Roman numerals by 0.36, and it adds that time to the graded time (8,078,400 →
  8,118,720).

**Where silence goes.** The hard stop counts only class-(b) disagreement: time where the root can be decided from the
pitch classes sounding. Where nothing sounds, no root can be decided that way. But block (B) (ratified 2026-06-22) puts
anything not proven class (a) in class (b), and its class (a) lists only symmetric chords; silence is in neither list.

- **(a′) All five conventions, in the gate and every tool, with the silent time charged to root and Roman-numeral
  agreement but classed (a), so the hard stop does not change (recommended).**
  - Objective: the published root figure counts what the analysis leaves unsaid, as the design says (measured −0.43
    points). The hard stop keeps measuring only decidable errors. Whether charging silence makes the root figure a
    better measure of harmonic error is not measured.
  - Principles: follows M-S16 and M-S17, and keeps class (b) to decidable roots; it extends block (B)'s class (a) to silent time, so block
    (B) is rewritten too (#22). Today's rules OI-33 and OI-155
    are replaced by your ruling, and block (A) is rewritten before the change (#22). C2 changes the graded time, so
    the commit is judged by block (A)'s grader-change protocol and comes back to you to ratify (#14).
  - Meta: the gate's reference and every grading tool.
- **(a) As (a′), but the silence goes to class (b) by the tool's default.**
  - Objective: as (a′), and the hard stop gains a fixed 40,320 ticks of silence (measured), which judges no change
    differently.
  - Principles: follows M-S17 and block (B)'s default-to-(b) rule, though no pitch decides a root there.
  - Meta: as (a′).
- **(b) All five in the side tools; the gate keeps today's rules.**
  - Objective: side tools follow the design; the gate's figures unchanged, its root figure 0.43 points higher
    (measured) because the rests stay outside its graded time.
  - Principles: two counting rules side by side (against #6).
  - Meta: side tools only.
- **(c) C1, C3, C4 and C5 everywhere, without C2.**
  - Objective: every gate number stays as today. Silence is published as its own cause, not charged.
  - Principles: a departure from M-S17 on one point, defensible musically (nothing sounds there), but it reverses a
    ratified statement, which needs your reason.
  - Meta: the gate's publication and every tool.
- **(d) As today everywhere.**
  - Objective: as measured today: side tools keep counting regions (up to 2.7 points off); left-out time stays one
    unexplained total.
  - Principles: against M-S11 and M-S16.
  - Meta: nothing changes.

### Q5. The form of the hard stop (D3)

**Today's rule** (ratified 2026-07-06, R10-b): the class-(b) root-disagreement duration must not rise, plus a fixed
9,600-tick warning for class (a). **The design's rule** (M-S18, M-S21, ratified 2026-12-09): every figure carries an
interval from resampling pieces; each change declares beforehand which defects it should move and in which
direction; a move counts only where its paired interval excludes zero; a fall in any other figure beyond its
uncertainty is reported; no fixed warning. Both are ratified, so this is yours to settle.

**What N found.** Our analysis is deterministic, so on the gate's chorales any rise under today's rule is a real change
on those chorales. Measured: the design's rule can never detect a change confined to one to three chorales (run 4's
bwv226.2 correction, −40,320 ticks, reads "no finding"). With nothing else moving it detects a few ticks once four or
more chorales move. With other chorales moving both ways as much as in the large OI-178 adoption (N's added test,
beyond its brief; a smaller background lowers the threshold), it detects only net changes of about 14 to 29 % of
today's duration. Today's rule passes all three test changes; the design's rule counts W and OI-178 and gives "no
finding" for T. Separately, the class (a)/(b) split rests on a proxy (the pitch classes attacked) that is not
validated; on the notes actually sounding, the hard stop would read 962,880 instead of 1,009,320 (Part B item 5).

- **(a) The design's rule.**
  - Objective: judges whether a change would carry over to music like these chorales, and reports falls elsewhere
    (it would have reported W's +226 variant-(a) runs [+161, +286]). But a change confined to one to three chorales is
    never seen, and when other chorales move a lot, only large changes are (measured).
  - Principles: follows M-S18, M-S21 and #24; replaces the ratified R10-b stop.
  - Meta: the gate's rule.
- **(b) Today's stop kept as a regression test on these fixed chorales; the design's rule applied in full to every
  claim and finding (defects declared beforehand, a move counts only outside its interval, a fall elsewhere beyond
  its uncertainty reported) (recommended).**
  - Objective: every rise on these chorales still stops the gate, including a one-chorale change (a) cannot see; and
    every claimed gain and every side effect is judged as the design says. The cost: a rise inside the noise still
    stops the gate even when everything else improves; how often that happens is not measured.
  - Principles: keeps R10-b's stop and #11 (a regression test on fixed inputs); meets M-S18 and M-S21 for claims and
    findings. A named departure from M-S21 (b) and #24 for the stop only (a decision rests on a rise inside the
    interval), which is why it needs your ruling.
  - Meta: the gate's report gains intervals and findings; its stop is unchanged.
- **(c) Today's rule as it is.**
  - Objective: as (b) for stopping, with no view of uncertainty and no report of side effects.
  - Principles: the same departure from #24 as (b), and M-S18 and M-S21 not applied at all.
  - Meta: nothing changes.

**What follows if you answer as recommended.** Two re-baselines, each brought to you. **First**, the next run commits
Q1's four fixes with the outgoing reference snapshotted, only if the checks hold and the figures equal Q1's. **Second**,
a later run rewrites block (A) for Q3, Q4 and Q5, measures the new reference with Q3 (a), Q4 (a′), Q5 (b)'s intervals
and the gate's Roman-numeral column in the design's form (Part B item 1), each in its own commit, and brings you the
combined figures to ratify before anything is committed. Q2 (a) is recorded at once. Q3, Q4 and Q5 decide the
conventions now, not those figures.

## Part B: settled by earlier rulings or standing rules (done unless you object)

1. **Exact matches only (K2-5).** compare_rn counts only exact matches as agreement (ratified M-S23, M-S24). K2-5 is
   split into its two parts (#14): the exact-only part is committed in the next run after its own proof (no gate figure
   moves; compare_rn then reads 52.9 % until the spelling part lands); the spelling part goes with Q1. Until the gate's
   column is re-measured in the design's form (the whole-label share plus a share per part, M-S24; it would fall
   about 19 points) in the second re-baseline, with its figures brought to you, compare_rn's figure is labeled "whole label (exact)" so the two tools do not publish one name
   with two meanings (a bounded transition, #23).
2. **K1-3's checks.** The protocol's check (2) asks that every moved label be "explained", and check (4) that every
   moved run be. All eight moves (six labels appearing, two pivot numerals replaced) and six runs are explained by the
   one cause, so the checks hold as written. The checking tool only lacked the categories. It gains "a label now read"
   (K1-3) and "a root changed at an unchanged place" (K1-4) as a tool fix with tests. The protocol is not loosened.
3. **K7-5's clash.** Two pieces each made the other's file the one home of the same constants, so the two files import
   each other and the tools stop. Settled by #6 (the reader takes the names from the writer; reviewer V1): the committed home stays `run_bach_preset` (the writer of the
   manifest), K7-5 is re-made to import from it, its schema stays its own (#6), and the two stale "kept in sync"
   comments are corrected. Next run.
4. **Stale side records.** The corpus registry, the count inventory's quality tokens, the four calibration maps and
   four reports now hold figures from before run 6's fixes. Each is regenerated with the run that completes it, the
   calibration maps with group 3's refit. This extends the pattern of your rulings of 2026-12-21 23:37 (Q3 (b)) and
   2026-12-22 06:29 (Q4 (b)) to these records; open to objection. `BUILD_AND_TEST.md` (the old "genuine" line; its
   legacy commands now need `--expect-arm`) is corrected in the next run (#10).
5. **The register.** OI-391's rule now covers four more writers; OI-406's `compare_gatej.py` is retired; run 5's
   proposed #6 row is done. The next run writes every new row the report proposes (§8), plus two found in this check:
   the class (a)/(b) split's unvalidated proxy (H-7.2-5, #19), and today's key arithmetic drifting from OI-33's
   wording.
6. **The next run** also carries the C++ work held back from run 6 (76 worklist lines: the batch tool and the joint
   arm) and the performance group's later remedies (background decoding, skipping the decode when nothing is shown,
   precomputing each note's inputs once per decode, parallel scoring).

## Questions

1. The re-baseline for the parser and comparison fixes: (a), (b) or (c)? *Recommended: (a).*
2. K4's fixes and the fitted records: (a) or (b)? *Recommended: (a).*
3. The home key of a When in Rome file: (a), (b) or (c)? *Recommended: (a).*
4. How disagreement is counted: (a′), (a), (b), (c) or (d)? *Recommended: (a′).*
5. The form of the hard stop: (a), (b) or (c)? *Recommended: (b).*
6. Part B: any objection? *Recommended: none.*
