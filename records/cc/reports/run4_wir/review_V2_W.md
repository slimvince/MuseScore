# Reviewer 2, run 4: piece W's patch and the evidence in `records/cc/reports/run4_wir/`

Read-only review, 2026-12-22. Reviewed: `records/cc/reports/run4_wir/W.patch`, which is against `9f66c4c228`. I compared
it with run 3's `run3_wir/W.patch`, and read W's code as patched in the worktree `wt-W` (HEAD `9f66c4c228`). I also
read the evidence files in `run4_wir/`, the protocol bullet (block (A) of `docs/rules/gate_and_preset_policy.md`,
lines 166–191), the rulings-log entry of 2026-12-22 at 11:33 (lines 4576–4604), and W's brief (§4 `### W —` of the
run 4 instruction, lines 293–318) together with act 5 (lines 179–257).

Scripts and outputs I wrote (all in this folder):
- `compare_patches.py`: compares run 3's and run 4's `W.patch` file section by file section, ignoring `index` lines
  and hunk line numbers. Output: `patch_cmp.txt`.
- `mutation_root_test.py`: runs W's new test file against run 3's `wir_placement_check.py` (taken from run 3's
  patch), against W's version, and against a mutant of W's version that adds a `cause` key back. Output:
  `mutation_root_test.txt`.
- `hash_files.py`: hashes each file twice, once as raw bytes and once with CRLF turned into LF. I used it on the
  worktree's diff, regenerated as `wt_W_diff.patch`, on `W.patch`, and on the script copies.
- `mdhead.py` and `line_of.py`: extract parts of the check reports.

## Verdict

W does what its brief says. The difference from run 3's patch touches exactly the three things the brief names:
- the leave-out list (ten entries)
- the tests that pin the list
- the root test's automatic cause, which is dropped

It also adds one new test file. The other 41 file sections of the patch are byte-identical to run 3's (`patch_cmp.txt`),
so `dcml_parser.py`, the dump, a8 and `robust_stop_diff.py` are unchanged from run 3. That includes the tie rule and
the reading of a repeat sign at the end of a line, both ruled kept at 11:33 (Q3, Q4). The new test fails on run 3's
code and on a "cause re-added" mutant. In R2 and R3 every judged check held, and in R4 every judged check held with no
label moved. W's prediction of the a8 figures matched exactly.

I found nothing that changes what the change decides. The points below are notes: one gap in test coverage, two
wording points, two reproducibility points and one point about intervals.

## The integrity of what was measured (checked, holds)

- **The worktree equals the patch.** I regenerated `git -C wt-W diff --binary 9f66c4c228` and its sha256 equals
  `run4_wir/W.patch`'s (`9d0da73ce71fc6f8…`, 331,381 bytes).
- **The scripts run equal W's code.** `scratchpad/W/wir_placement_check.py`, `run4_wir/W_copies/wir_placement_check.py`
  and `wt-W/tools/wir_placement_check.py` all hash to `87f72caf9f6b5519…`. The three copies of `wir_placement_dump.py`
  all hash to `c456d8f84e168518…`. So the copies that ran R2, R3 and R4 are W's code.

## Points, each with its line

### 1. The leave-out list: as the brief says (does not change what is decided)

In `W.patch` lines 10004–10010 (`tools/wir_placement_exclusions.json` lines 4–15 in `wt-W`):
- **The three new entries.** bwv190.7, bwv245.40 and bwv279 are added. Each reason matches the brief word for word,
  each has `"open_item": "OI-405"`, and each entry has exactly the two fields `reason` and `open_item`.
- **The `ruled` text** gains the 11:33 rulings: Q1 (a) for bwv245.40 and bwv279, and Q2 (d) for bwv190.7.
- **One edit the brief does not name.** The 06:29 clause's words "for the other five" became the five stems named
  (bwv140.7, bwv324, bwv374, bwv48.3, bwv62.6). This is documentation only. `git grep` over `tools/` shows that the
  only reader of the file is `dcml_parser.wir_left_out_stems` (`dcml_parser.py:837-845`), which reads only
  `data["stems"][…]["reason"]`. No code reads `ruled`.
- **The rule is not loosened and no exception file is added.** The `dcml_parser.py` section is identical to run 3's
  (`patch_cmp.txt`, "identical sections").

### 2. The test that pins the list: a real check (does not change what is decided)

Lines 7977–7983 of `W.patch` (`test_wir_placement_stops.py`):
- `RULED` becomes the ten stems.
- The test asserts `len(RULED) == 10`, that `set(data["stems"]) == RULED`, and that every entry's fields are exactly
  `{"reason", "open_item"}`.
- On run 3's file, which lists seven stems, the set-equality assertion fails. The new field check pins "the entries
  keep their two fields".
- No other test names the three stems: `git grep` over `tools/**/*.py` finds them only in this test and in the
  unrelated `iter97_categorize_birfalse.py:16`. So no test that pinned them as stops is left stale.

### 3. The automatic cause is dropped, and the listing is as specified (does not change what is decided)

**The new root test.** `root_test(dump, sa, corpus_root)` is at `W.patch` 9100 (`wt-W/tools/wir_placement_check.py`
794–821).
- It counts a label as sounding exactly as run 3 did. Run 3's `share(ticks, 0)` and the new `sounds(L)` both skip a
  `None` root, a `None` tick and a negative tick, and both test `root_pc in sounding(notes, t)`. So the `sounding`,
  `labels` and `share` values are unchanged for the same dump.
- Below 85 % it adds `not_sounding` (line 817) with exactly the brief's fields: stem, measure, beat, pass, label,
  root pitch class, tick.
- I read the declarations of the fields it uses. `LABEL_FIELDS` in `wir_placement_dump.py:43` includes `pass`, and
  `read_dump` (554–569) supplies `pass` for older dumps.

**Nothing stops on a cause any more.** Check 3's verdict is now `h3 = not outside` (`W.patch` 9479, file line 1173).
In run 3 it was `not outside and not placement_cause`.
- `placement_cause`, `best_transposition`, `music21_placement`, `best_uniform_shift`, `an_eighth_later` and
  `m21_ticks` are gone from the code: `git grep` in `wt-W/tools` finds no remaining use (`grep_cause.txt`).
- The session's `make_table.py` reads none of them.

**The docstring and the Markdown.** The docstring (lines 20–22) and the Markdown (1372–1397) no longer speak of a
cause found. The Markdown now prints the table of labels whose root does not sound, which R2 and R3 show.

**The role rules are unchanged.** `judged` (line 1228) and check 2's same-placement rule (710–711) are the same as in
run 3.

**The runtime evidence agrees.** In R2, bwv226.2 is at 0.9 % (1 of 112) and check 3 still **held**. Under run 3's code
a placement cause could have refused that.

### 4. The new test file is a real check, but it does not cover the verdict (test gap; does not change what is decided)

The new file is `tools/tests/test_wir_placement_check_root_test.py` (`W.patch` from line 7847).
`mutation_root_test.txt` shows:
- **On run 3's `wir_placement_check.py`:** exit 1. The two listing tests error (`root_test() missing … 'm21_ticks'`)
  and `test_the_root_test_takes_no_music21_placement` fails.
- **On W's version:** exit 0, all three tests pass.
- **On a mutant of W's version that sets `rec["cause"]` for a chorale under 85 %:** exit 1, because
  `set(rec) == {"sounding","labels","share","not_sounding"}` fails.

So the test is real for "lists, and assigns no cause".

Two limits:
- **The third test is a signature test.** `test_the_root_test_takes_no_music21_placement` (line 7923) only checks
  that a fourth argument raises `TypeError`. It pins the removal of the `m21_ticks` input, not behavior.
- **No test covers "nothing in the script stops on a cause".** That is line 1173, `h3 = not outside`. I searched the
  tests with `git grep` for `wir_placement_check`, `held[` and `every_judged_check_held`: only this new file imports
  the script, and it calls `root_test` alone. A regression to `h3 = not outside and not under` would pass every test.

R2's live run is the only evidence for that line, and it does show it holding. A test of `main` or of the `held`
logic would close the gap. This is for the commit run's consideration; it does not change any figure or verdict here.

### 5. Diagnostics dropped along with the cause (wording point; does not change what is decided)

The brief names "assigns no cause". The patch also drops the diagnostic shares behind the cause: the best
transposition, the share at music21's placement, the best uniform shift and the share an eighth after the label
(patch hunk at run 3's root_test, `patch_cmp.txt` lines 75–131).

This does not breach #12: every dropped number can be recomputed from the kept dump and scores. Check 3's table still
gives `root_sounds_music21` for labels that differ from music21. The examiners of act 5 lose a hint, not information.
I record it because the brief does not name it.

### 6. The summary line still names "the root test" under check 3 (wording point; does not change what is decided)

The Markdown summary prints `check 3 (music21's whole-file placement and the root test): held` (file line 1259,
`W.patch` 9565; R2 and R3 line 9). Since Q6, the root test lists and never judges, so "held" covers only music21's
comparison. The section text itself (line 1376–1378) says each chorale is examined and no cause is assigned, so the
record is not wrong. But a reader of the summary alone could take the root test as passed. A label such as
"music21's whole-file placement (the root test listed, not judged)" would match the ruling.

### 7. The evidence: checks R2, R3 and R4 hold under act 5's rule (does not change what is decided)

**R2** (P→W, role placement; `checks_R2/wir_placement_checks.md`):
- Checks 1, 2, 3 and 4 and the replica all held, and `every judged check held: yes`.
- Check 2: 1,955 moved labels in 243 chorales, 0 UNEXPLAINED.
- Against run 2's `ticks_after.json`: the six unfolded chorales are re-placed and the ten left-out chorales' labels
  are gone, as act 5 step 4 expects.
- Check 3: 0 outside the expected.
- Root test: 2 chorales under 85 %, bwv226.2 and bwv364, listed with 111 + 6 labels whose root does not sound.

**R3** (P→WT, placement):
- Every check held.
- Under 85 %: bwv364 only (32 of 38).
- bwv226.2's 112 root changes are classed `transposition (T)`.

**R4** (W→WT, same-placement; `checks_R4/run.log`):
- Checks 1, 2 and 4 and the replica held.
- 0 labels moved.
- 112 root changes, all bwv226.2, all `transposition (T)`.
- 106 moved runs, all in bwv226.2.

**Where D is.** R2's and R4's after side and R4's before side differ in whether D is applied: `wt-W` has no D. The
replica held on both sides, so D's absence in `wt-W` changes no a8 figure, as act 5 assumes.

**The examination.** `bwv364_WT_vs_run2.txt` shows bwv364's 38 rows equal to run 2's, and its share is 32 of 38. So
run 3's `E_bwv364.md` is quoted and no examiner was due. This is consistent with there being no `X<k>` findings in
`run4_wir/`.

**The diffs.** `diff_W.txt` and `diff_WT.txt` end `OVERALL: FAIL`. The only FAIL lines are `COVERAGE SHRANK by 10`
(lines 5, 44, 82), which the brief says to expect. The `WiR SOURCE DRIFT` warning was foreseen in run 3's report
(line 166). `diff_P.txt` passes with delta 0.

**W's prediction (`prediction_W.md`) against the result:**
- Root agreement: 77.0341 → 86.0859 predicted, R2 gives 86.0859.
- Hard-stop duration: 1,049,640 predicted and measured.
- Scored duration: 8,078,400 predicted and measured.
- Unscored duration: 40,320 predicted and measured.
- Root-failing runs, variants (b) and (a): 3,178 and 1,694 predicted and measured.
- Check 2: 1,955 labels in 243 chorales, left out 547 in 10, unfolded 287 in 6, all as predicted.
- Root test: the two chorales predicted, then one in R3, as predicted.
- T on top of W: "about +0.4 to +0.5" predicted, +0.5051 measured. That is 0.005 points above the range, and it
  matches Cowork's "about half a point". This is not a surprise in the sense of #3.

**The test counts.** The suite has 227 tests at state W: 198 after D, plus run 3's 26, plus W's 3. W's own tests are
29, at W and again at WT, and all passed.

### 8. Two leave-out-list hashes for one content (reproducibility point; does not change what is decided)

R4's inputs line (`checks_R4/wir_placement_checks.md`, line 278) gives two hashes for the same list:
- the before side's (`wt-W`): `dac4f092…`
- the after side's (main tree): `d7f75057…`

The content is the same: `run4_wir/W_leave_out_list_line_endings.txt` shows LF against CRLF, the same JSON and the
same git blob `a58ba72b…`. The cause is `sha256_file`, which hashes working-tree bytes. That code is unchanged from
run 3. The session already recorded the explanation.

For the commit run's manifest (#16), a hash of the git blob or of LF-normalized bytes would keep a checkout setting
from looking like a changed input.

### 9. The interval on T's change includes zero (for the user's ratification of T, not W)

In `table.md` line 11, the W→WT change in root agreement is `+0.5051 [+0.0000, +1.5721]`. Run 3's T-alone figure has
the same shape. Only one chorale moves, and resampling 316 chorales leaves bwv226.2 out of about 37 % of the draws, so
the 2.5th percentile is 0 by construction.

Under #24 a difference within the uncertainty is not a finding. T's figure should therefore be read as one chorale's
correction, which checks 2 and 4 attest at the object level, and not as a sampled improvement. W's own change P→W,
+9.0518 [+7.5196, +10.7510], is well clear of zero.

## Summary of the points

| # | concerns | line | changes what the change decides? |
|---|---|---|---|
| 1 | the leave-out list matches the brief; the `ruled` text also names the 06:29 five | `W.patch` 10004–10010 | no |
| 2 | the list test is real (fails on seven) and pins the two fields | `W.patch` 7977–7983 | no |
| 3 | the cause is dropped; the listing has the brief's fields; check 3 is judged on music21 only | `W.patch` 9100–9125, 9479 | no |
| 4 | the new test fails on run 3 and on a cause mutant; no test covers `h3 = not outside` | `W.patch` 7847–7930; file 1173 | no (test gap) |
| 5 | the diagnostic shares are dropped with the cause; recomputable, so #12 holds | run 3 root_test hunk | no |
| 6 | the summary still labels check 3 "and the root test" | file 1259 | no (wording) |
| 7 | R2 and R3 held, R4 held with 0 moves; the prediction was met; the diffs fail only on coverage, as expected | `checks_R2/3/4`, `table.md` | no |
| 8 | one list content, two hashes (LF against CRLF) | `checks_R4` md 278 | no (reproducibility) |
| 9 | T's interval has a lower bound of 0 by construction | `table.md` 11 | no (for T's ratification) |
