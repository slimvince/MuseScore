# Reviewer 2, run 3: pieces W and T

Written 2026-12-22. Line numbers are those of `records/cc/reports/run3_wir/W.patch` (W.patch:N), `T.patch` (T.patch:N),
or the evidence file named. Everything I ran wrote only under this folder:

- `score_bars.py`: my own MusicXML reader. It does not use `dcml_parser`.
- `cmp_windows.py`: compares two passes note for note with my own reader → `cmp_out.txt`.
- `status_all.py`: runs W's `wir_placement_status` over every corpus score → `status_all.json`.
- `mutate.py`: mutation runs of W's unfold tests → `mutate_out.txt`.
- `sizes.py`: sums the fixture sizes.

Each point below says whether it changes what the change decides.

## A. W's stop: is the condition-(c) failure real on each of the three, and was W right to stop?

**A1. bwv245.40: real.** I checked it with my own reader (`bars_bwv245.40.txt`). The first pass's pickup (written
measure 0) has alto **B♭4**. The second pass's pickup (written measure 7, beat 4) has alto **G4**. Soprano, tenor and
bass are the same in both (E♭5, G4, E♭3). `cmp_windows.py` on [0,28) against [28,56) finds 2 differing notes, both in
part 2 at offset 0. This is exactly W's count (`W_probe_unfold_all2.txt:175`). Harmonically the beat is E♭ major both
times (the second time without its fifth), so the label `Eb: I` fits both passes. Strictly note for note, they differ.
*Does not change what W decides* (the stop stands).

**A2. bwv279: real.** The bass is an octave lower in the second pass at two places:

- offset 6 (bar 2, beat 2): **F♯3** in the first pass (written measure 2), **F♯2** in the second (written measure 6);
- offset 15 (bar 4, beat 3): **E3** in the first pass (written measure 4), **E2** in the second (written measure 8).

That makes 4 differing notes, as W reports (`W_probe_unfold_all2.txt:235`). The pitch classes are equal; the pitches
are not. The brief's (c) asks for "the same pitches" (instruction §4 W item 2), so the failure stands. *Does not change
what W decides.*

**A3. bwv190.7: real, and the cause is structural, not a note-level variant. W's evidence does not say this.** The
score is **A A B B C C D**:

| Section | Written measures |
|---|---|
| A | 0–8 and 8–16 |
| B | 16–18 and 18–20 (two bars) |
| C | 20–24 and 24–28 (four bars) |
| D | 29–32 |

The When in Rome file (Chorales/327) marks only two repeat signs: `m8 … :|| b4 V` and `m14 … :|| b4 b: V6`. At m10 it
writes a plain `||` (`m10 I b3 I || b4 I`), even though the score repeats B there. Under the brief's rule ("a passage
runs from the previous `:||`"), passage 2 therefore becomes B+C (m8 b4 to m14 b4). The unfolding then yields A A (B C)
(B C) D. That is wrong for bars 19–24.

- **Note-level evidence.** At passage-2 offset 0, the first pass has soprano **C♯5** (written measure 16, beat 4) and
  the second pass has **F♯5** (written measure 22, beat 4). `cmp_windows.py` finds 150 differing notes, as W reports.
- **The correct structure passes.** With the passages A = [0,32), B = [64,72), C = [80,96), each pair is identical
  note for note: **0, 0 and 0 differing notes** (`cmp_out.txt:8-11`).
- **The repeat-sign comparison confirms it.** The file's m9–m10 labels fit the score's B as written the second time.
  For example, m10 `b4 I` matches written measure 20, beat 4 (D-major chord), not written measure 18, beat 4 (A-major
  chord).
- **So the failure is the file's missing `:||` at m10 b4.** Conditions (a) and (b) held only because |B+C| = |B| + |C|
  (`W_probe_unfold_all2.txt:91-98`); they cannot detect a passage grouped wrongly. (c) is the only guard that caught
  it.

This changes **what the user is asked**, not W's stop:

- Relaxing (c) (octaves, lead-in beats) would not rescue bwv190.7. Only a passage boundary the file does not mark would
  rescue it.
- That boundary would be read by hand, which the brief forbids ("never read by hand").
- So bwv190.7's real choices are the leave-out list, or a ruled exception that adds the missing repeat sign. The report
  should give the user this cause, not "150 notes differ".

**A4. The root test cannot stand in for (c): it passes bwv190.7's wrong unfolding.** `W_stop_evidence.txt:2` gives
bwv190.7 at **86.7 %** with (c) not applied. That is above the 85 % threshold, yet labels are misplaced in bars 19–24
(A3). If (c) were ever relaxed on the strength of the root test, bwv190.7 would pass while misplaced. *This changes
what the user should decide* if a relaxation of (c) is put to them.

**A5. W was right to stop, on two grounds in the brief.**

- Item 2: "Firing … not on one of these [nine], is a STOP for W". It fired on 6 of the 9.
- Rule 5's "no third choice": a stem that can be neither placed nor found on the leave-out list is a STOP. The
  leave-out list is fixed at exactly seven (item 3), so W could not add the three.

The code does stop: `load_wir_regions` raises `WirPlacementStop` (W.patch:310-312), and a8 exits 3 naming the stem
(W.patch:131-137; `a8_W_stop.log:1`).

I ran W's own `wir_placement_status` over all 352 corpus scores (`status_all.json`):

| Outcome | Stems |
|---|---|
| placed plainly | 310 |
| unfolded | 6 (bwv110.7, bwv112.5, bwv20.7, bwv227.1, bwv277, bwv366) |
| stopped | 3 (bwv190.7, bwv245.40, bwv279) |
| left out | 7 |
| no When in Rome file | 26 |

The placed, unfolded, stopped and left-out stems add up to 326. The unfolding was tried on exactly the nine and on no
other stem, and no other stem stops. *Does not change what W decides.*

**A6. The a8 log names only the first stopped stem.** a8 ends on the first stop (bwv190.7, baroque preset;
`a8_W_stop.log`). The other two appear only in W's probe (`W_probe_unfold_all2.txt:328`) and in my `status_all.json`.
The report should name all three from the probe. *Does not change what W decides.*

**A7. "first:" in the stop text is ambiguous** (W.patch:977-979). `x = min(diff)` takes the earliest differing
(offset, pitch) from either pass. For bwv245.40, "MIDI 67" (G4) is the **second** pass's note; for bwv279, "MIDI 42"
(F♯2) is the **second** pass's note; for bwv190.7, "MIDI 73" (C♯5) is the **first** pass's. A reader will take "first:"
to mean the first pass. The reason should give both notes and their passes. *Does not change what W decides;* it
affects how the user reads the evidence.

## B. W's patch against its brief

**B1. The tie rule in (c) is W's own reading, and it decides bwv277** (W.patch:438-440, 810-812). "A tied continuation
is part of the note it continues" is not in the brief, which says "the same pitches at the same offsets".

- bwv277's alto writes a quarter D4 in the first pass (written measure 4) and two tied eighths D4–D4 in the second
  (written measure 8).
- Without the rule, (c) fails on bwv277 (`W_diag_c.txt:21-22`; my mutation `no_tie_rule` fails
  `test_bwv277_a_sign_at_the_end_of_its_line_and_a_tie`).
- With the rule, the sounding notes are identical (`cmp_out.txt:18-19`, 0 differing).

The reading is defensible: a tie writes one sounding note. But it is a choice the brief did not make, and the commit run
should put it to the user. **It changes what the change decides for bwv277** (unfolded rather than stopped).

**B2. (c) compares onsets and pitches only. Durations and rests are not compared** (W.patch:971-976). That matches the
brief's words ("the same pitches at the same offsets"). A note held longer in one pass than in the other would still
pass. *Does not change what is decided* on the six that fired; my reader agrees on all of them that I checked
(bwv277).

**B3. Where a `:||` that ends its line stands is inferred, not read** (W.patch:426-431, 867-869). It is taken as "where
the first pass began in its bar". The brief says only "where the `:||` stands". This applies to bwv227.1, bwv277,
bwv366 and bwv279. The inference is guarded by (c): on bwv277 and bwv279 the windows it implies are exactly where the
score's pickup copy is written (`bars_bwv279.txt`: written measure 4, beat 4 equals written measure 0). *Does not change
what is decided.*

**B4. A start-repeat sign (`|:` / `||:`) is refused** (W.patch:843-846). The brief does not name this. It can only stop
a stem, never place one, and none of the 326 has one (no stop carries this reason in `status_all.json`). *Does not
change what is decided.*

**B5. (a) uses the score's own last-bar length for the file's last bar** (W.patch:907-912). This is partly
self-referential, and (a) cannot catch a passage grouped wrongly (A3). (b) and (c) carry the weight. *Does not change
what is decided* on the nine.

**B6. Readers other than a8 count a left-out stem as "no regions" or a parse failure.** `load_wir_regions` returns `[]`
for a listed stem before looking for its file (W.patch:295-297). For example, `gen_fold_assignment.py`
(W.patch:1136-1142) counts `if not wir_regions` as `wir_parse_fail`, so its tally would class the seven as parse
failures. The brief named this only for a8, and forbade editing the readers. The `atexit` stderr line names the seven,
so nothing is graded silently. The commit run should note it with the #23 break. *Does not change what W decides.*

**B7. Extra outputs the brief does not name.** All are additive, and none is read by a gate:

- a8 records `wir_placed_from_score`, `wir_unfolded_stems` and an aggregate `wir_score_sha256` (W.patch:93-97), and
  prints two stderr lines per preset (W.patch:105-114).
- `dcml_parser` prints a second `atexit` line for stopped stems (W.patch:365-368).

*Does not change what is decided.*

**B8. Items 1, 3, 4, 7 and 8 are done as briefed:**

- **Item 1:** no fallback (W.patch:306-313).
- **Item 3:** the leave-out list with exactly the seven; `RULED` in `test_wir_placement_stops.py`, W.patch:7884-7897.
- **Item 3, a8:** a8 skips a listed stem before loading, and `no_wir = total − covered − left_out` with a comment
  (W.patch:39-41, 80-85).
- **Item 4:** `WirScoreMissing`; a8 exits 3; the per-stem score sha256 map; `robust_stop_diff.py` warns only and does
  not change `overall_pass` (W.patch:1315-1332).
- **Item 7:** the #23 comment sits at every call in the 10 `tools/joint_estimator` files with a call, and in
  `c1_reliability.py` and `theta_fit.py`. `git grep -l` lists 14 files at the landing; the other 4 (`adoption_measure`,
  `fit_run`, `gen_mode_marginal`, `search_direct`) only mention the name in text, which I checked.
- **Item 8:** `classify_key_disagreement.py:449` corrected; `cc_oi125` noted.
- **Fixtures:** 116,815 bytes in all, under the 300 KB cap.

*Does not change what is decided.*

**B9. W's tests are real checks.** I made four mutants of W's `dcml_parser`; each makes W's unfold tests fail
(`mutate_out.txt`):

| Mutant | Tests that fail |
|---|---|
| guard removed (W.patch:708) | 5, including `test_written_out_repeat_with_no_repeat_sign_is_refused`, reviewer 3's P2 |
| (c) disabled (W.patch:980) | `test_a_second_pass_that_differs_is_refused` |
| tie rule removed | the bwv277 test |
| time-order sort removed (W.patch:1023) | 2 |

On the code before W none of these functions exist, so the tests error. The changed-score tests would fail on
`robust_stop_diff.py` before W (no `SCORE CHANGED` line). The missing-score stop is tested at `load_wir_regions`
(W.patch:7826-7832, 7924-7942), **not** at a8's exit 3. That path is shown only live (`a8_W_stop.log`). *Does not change
what is decided.*

**B10. The two existing test files are changed** (`test_metric_primitives_l0l1.py`, `test_metric_scripts.py`;
W.patch:7556-7604). They patch `find_score_file` to a one-bar fixture, because a stem with no score now stops. This is a
necessary consequence of Q6 (b). The pinned values are unchanged because the fixture is one 4/4 bar from tick 0. *Does
not change what is decided.*

**B11. The check script's cause finder for the root test mis-assigns repeat misplacements to "analysis"**
(`wir_placement_check.py:835-855` in wt-W). A low share is given the cause "placement" only when music21's placement or
a **uniform** shift of 1–4 beats repairs it. Otherwise the cause is "analysis", by elimination. A written-out repeat
displaces only the labels after it, so it is never a uniform shift. In R1 (`checks_R1/wir_placement_checks.md`), these
are all classed "analysis":

| Chorale | Share in R1 | Share once unfolded (`W_stop_evidence.txt`) |
|---|---|---|
| bwv245.40 (:300) | 60.2 % | 97.5 % |
| bwv279 (:303) | 59.6 % | 97.2 % |
| bwv190.7 (:296) | 69.5 % | 86.7 % |

The other unfolded chorales are classed "analysis" in R1 too: bwv20.7 (:297), bwv277 (:302), bwv366 (:315), bwv112.5
(:292) and bwv227.1 (:298). I have no unfolded share for them. The cause of the three in the table is plainly
placement. In R1 this is reported, not judged. In R2/R3 (role `placement`), the
check judges that every chorale under 85 % is "examined … with its cause", and a non-uniform placement error would pass
as "analysis". **This changes what check 3 decides** in W's runs. The script is also unestablished in its `placement`
role (#19): it has run only as `same-placement` (R1).

## C. T's patch against its brief

**C1. The entry is as briefed** (T.patch:25-46):

- offset 3;
- `verification_by_preset` for Baroque, Jazz and Default, each modal 3, coverage 0.792, 77 aligned regions;
- `reverified: true`.

The figures come from a generated artifact (`T_verify_bwv226_2_before.json`: 61 of 77 at +3 = 0.792), computed by
`_piece_transposition` over the raw parse at the landing's placement, as the brief asks. After the change,
`T_verify_after.txt` gives offset 3 and a residual of 0 at 0.792. Coverage is at least 0.70 on every preset, so there is
no STOP. *Does not change what T decides.*

**C2. T's prediction missed on coverage.** `prediction_T.md:8` said "≥ 0.90"; the measurement is **0.792**. The offset
histogram (`T_verify_bwv226_2_before.json:18-28`) has 6 regions at +8 and 10 elsewhere. The evidence I read does not
establish a cause. A likely candidate is P's measure-anchor placement: R1 shows 9 of bwv226.2's 112 labels off
music21's place (`checks_R1/wir_placement_checks.md:91`), and `dcml_parser`'s own comment says this score numbers a
split bar "13"+"14" and then repeats them. Under #3 the report should quote the prediction, the measurement and the
cause, or record the cause as not found. *Does not change what T decides* (0.792 ≥ 0.70). The coverage recorded in the
file holds for the old placement only; the commit run should recompute it at W's placement.

**C3. One of the texts that say 12 is appended to, not changed** (T.patch:15-16). `artifact` now says 13. In
`independent_reverification`, "All 12 re-verified" stays, and a sentence about the 13th follows. This is accurate as
history, but it is not the brief's literal "update … to 13". The ruling line is a new top-level key
`amendment_2026_12_22` (T.patch:17). *Does not change what T decides.*

**C4. T's test is a real check** (T.patch:94-117). At the landing, `wir_transposition_offset("bwv226.2")` is 0
(`T_verify_bwv226_2_before.json:8`). So `test_offset_is_three` fails before T. Both region tests would leave the root at
7 or 2 and the keys at G, so they fail too. *Does not change what is decided.*

**C5. Nothing else moves under T (R1 held under its role).** The evidence:

- check 1: 17,644 hashes equal;
- check 2: 0 moved labels; root changed at an unchanged place on bwv226.2 only (112);
- check 4: every moved run (113 = 107 in variant (b), 6 in variant (a)) is in bwv226.2, classed "transposition (T)";
- `diff_T.txt`: PASS, with class (b) −34,800 on every preset.

Variant (a), music21's leg, rises by +4 runs (+1,200 ticks), all in bwv226.2. Check 4 names it, but nobody gave its
direction a reason. *Does not change what T decides.*

**C6. A note for the commit run: the manifest's pinned offsets hash goes stale.** `tools/robust_stop/manifest.json:15`
pins `offsets_file_sha256 f1bc3e…`. T changes the file to `9056ea…` (`checks_R1/...md:495`). Nothing checks that pin in
code (git grep), so the mismatch is silent until the re-baseline regenerates the manifest. *Does not change what T
decides.*

**C7. T's notes for the commit run.** The brief asks T to list `README.md:42` and `dcml_parser.py:744` and `:674`. These
are not in the evidence given to me; the session's report should confirm them. *Does not change what is decided.*

## D. A reading point for the table (affects how T's column is judged under #24)

**D1. The 95 % interval of a change confined to one chorale has a lower bound of exactly 0 by construction.** It is a
paired resample of 326 chorales: about (1 − 1/326)^326 ≈ 37 % of draws omit bwv226.2 and show a change of 0, so the
2.5th percentile is 0 (R1 table, `checks_R1/...md:355`: +0.4279 [+0.0000, +1.3006]). Under #24 ("a difference within
the uncertainty is not a finding"), a reader could wrongly call T's effect noise. The interval measures how much the
corpus figure depends on which chorales are drawn. It does not test whether T's change on bwv226.2 is real, and that
change is deterministic (1 → about 101 of 112 labels sounding). The report should say so beside T's column. **This
changes how T's result is read**, not T's code.
