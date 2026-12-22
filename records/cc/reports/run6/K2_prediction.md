# K2 — prediction (written 2026-12-22 before any change; not edited afterwards)

Piece K2 of run 6: `tools/compare_rn.py`, `tools/compare_analyses.py`, `tools/inject_m21_rn.py`.
Landing f2a87b67e19bff8a4795b5654c365bb6e9a02bae. 40 worklist rows.

Facts read before predicting (scratch scripts in this folder, read-only on the main tree's data):
- `survey.txt` (`survey.py`): the joint arm's numerals on all three presets use 117 suffix kinds, all
  slash-style (`6/5`, `4/2`, `ø6/5`, `o6/4`, applied targets `/V`, `/IV`); no `M7`, `maj`, `9`, `sus` or
  `[...]`. The When in Rome chorale labels (326 stems with a file) use 128 suffix kinds: `/o6/5` (251),
  `/o7` (144), `2` (502), `maj7` (88), `maj6/5` (40), `maj2` (20), `maj4/3` (1), `+maj7` (3), `9[b9]` (1),
  `9/V` (1); no `[no3]`/`[no5]`.
- `altcheck.txt` (`altcheck.py`): no `.ours.json` region in `tools/corpus/{baroque,jazz,default}` carries an
  alternative entry (0 alternatives), so `_matches_alternative` never runs on the gate corpus; 243 regions
  per preset have no `bassPitchClass` field.
- `m21check.txt` (`m21check.py`, music21 9.9.1, the reader the When in Rome guide names as its reference
  code): `V2` and `V4/2` read alike (third inversion); `V9`, `V11`, `V13` are built on the dominant
  seventh; `IVmaj7`/`IM7` in a minor key read as the diatonic seventh (a dominant seventh), and `iiiM7`
  in C as a minor seventh — so music21 does not read `M7`/`maj7` as a quality sign, while the DCML
  standard (M-S41 (c)) does.
- a8 imports `compare_rn.classify_pair` and publishes `agg.bucket_dur` (all five buckets) and its own
  `rn_agree = bucket in ("exact", "partial")` (a8_rebaseline_measure.py:176, K8's file). Any change to a
  `classify_pair` verdict moves a8's `bucket_dur`; a change only to compare_rn's report does not move a8.
- a8 reads `compare_analyses.classify` only as `category != "chord_disagree"` (batch_gate_cases), so the
  split between `chord_agree_rn_differs` and `chord_agree_key_differs` cannot move a8.

## Patches, in order (figure-neutral first)

### K2-1 — figure-neutral: wording, named constants, guards, one overlap search, report options
Predicted: **a8 byte-identical** (every changed path is either text, a constant with its value kept, a
guard that fires on no gate-corpus input — 0 alternatives, 0 unknown modes passed — or a refactor of
the overlap search with the same tie rule). No other grader's recorded figure moves: compare_analyses'
printed `bassIsRoot=x/total (pct)` line keeps its total and share (a no-bass count is printed beside);
compare_rn prints extra blocks only when `--quality-breakdown` / `--key-breakdown` are given.

| Row | What changes |
|---|---|
| F-7.9-4 | three_way_classify docstring, mode breakdown docstring and print_report labels/headers name the music21-filtered count as music21's and as a lower bound on our disagreement with the annotation, not "genuine error" / "we wrong". |
| F-7.9-12 | the mode flag `<- non-diatonic` becomes `<- not major or minor` (the church modes are diatonic). |
| H-7.9-2 | bass_is_root_breakdown counts a region with no bass (bass_pc None or < 0) as `no_bass`, not `bass_not_root`; the printed share keeps its denominator, the no-bass count printed beside. |
| H-7.9-10 | _matches_alternative refuses an unresolved root (-1) or an Unknown quality on either side, through the same `_unresolved_root` and Unknown rule the full-agreement path uses. |
| H-7.9-11 | an alternative entry without `rootPitchClass` or `quality` raises (BUILD_AND_TEST.md's output-schema floor) instead of reading -99 / "". |
| H-7.9-21 | _infer_ticks_per_beat's docstring states it returns ticks per quarter note and where each caller's reading as "per beat" holds. |
| H-7.9-23 | ALIGN_BEAT_DISTANCE_TOL's "DERIVED" stamp replaced by what the value is (a choice for the legacy beat-snap matcher; derivation not recorded). |
| H-7.9-24 | EXTRAPOLATION_BEATS_PER_MEASURE taken out from under the "ESTABLISHED" banner and labeled an assumption; a new test drives the branch it serves. |
| H-7.9-26 | the OI-125 header's stated reach adds theta_fit's fit objective. |
| H-7.9-29 | one largest-overlap search and one majority test, called by align_regions, _best_dcml_match_by_overlap and compare_dcml_anchored (same strict-greater tie rule). |
| H-7.9-32 | align_dcml_regions raises on a mode other than "time-overlap" or "beat-snap". |
| H-7.9-43 | the 20-row cap is one named constant. |
| H-7.9-44 | the low-margin threshold is one named constant used in the test and in the label. |
| H-7.10-16 | the "ratified key_confound.py driver" stamp is replaced by what the record holds (no such file; derivation not recorded). |
| H-7.10-51 | `--quality-breakdown` prints its tables in every mode, not only `--cross-corpus`. |
| H-7.10-52 | in `--cross-corpus`, `--key-breakdown` prints each corpus's breakdown beside the aggregate. |
| H-7.11-50 | inject_m21_rn reads music21_batch.TICKS_PER_QUARTER (the copy test_cross_language_constants checks) instead of its own 480. |
| (wording) | compare_rn's docstring and report labels for `partial` and `key_disagree` say what the code tests (no row closed by this alone; see F-7.10-8, H-7.10-30). |

### K2-2 — compare_analyses reads both key strings into a tonic (F-7.9-6, H-7.9-15)
Predicted: **a8 byte-identical** (by construction, above). Moves the split of compare_analyses'
`chord_agree_key_differs` into `chord_agree_rn_differs` on the gate corpus: today 0 regions can be
`chord_agree_rn_differs` (ours "Gmaj" vs music21 "G major"); after, every chord agreement with a numeral
difference whose two tonics agree moves there. full_agree, near_agree, chord_disagree, unaligned,
agreement_rate and chord_identity_agreement unchanged. Side figures that move: compare_analyses CLI
counts, run_validation's summary/HTML columns (K7's file), rerun_dcml_comparison.run_bach's
`m21_rn_diff`/`m21_key_diff`. Expected size: a large share of the chord agreements with a differing
numeral base (order of thousands of regions per preset) — direction certain, magnitude measured by the
session's before/after.

### K2-3 — extract_quality reading (F-7.10-18's remaining part)
Changes: bracketed RomanText additions `[...]` read as no quality (M-S41 (c)); the diminished sign `o`
read only where the quality sign stands (at the start of the suffix), not anywhere; `9`, `11`, `13` read
as the seventh chord they contain (M-S41 (d) for the ninth); `maj`/`M` with any seventh figure (`maj6/5`,
`maj2`, `M65`) read as the major-seventh family like `maj7`; `+` with `M7`/`maj7` read `AugMaj7`
apart from `+7` (`Aug7`).
Predicted: a8's `bucket_dur` may move only between `key_disagree` and `quality_disagree` (extract_quality
is read only where roots agree and the degree case differs); root, RN-agree, key figures unchanged by
construction. Expected size: 0 to a few cells per preset (the changed readings touch ~66 When in Rome
labels, and only those paired with our region on the same root with a different degree case move);
**I expect a8 byte-identical or nearly so**; if it moves, the patch is held, class (ii). Side figures:
compare_rn's key_disagree/quality_disagree counts and quality-breakdown tables; the count inventory's
`quality` token on its next run (tools/joint_estimator/gen_count_inventory.py; committed output not
regenerated).

### K2-4 — the label comparison reads notation the standards make equivalent; compare_rn's rn_agree counts only the whole label
Changes: in classify_pair's exact test (not in normalise_rn, which the joint-estimator tools share),
both labels are put in one notation before comparing: `/o` = `ø` (When in Rome guide, lines 54 and 90),
slashes between figures dropped (`6/5` = `65`, guide line 113), `42` = `2` (music21's reading, checked),
`°` = `o`, bracketed additions dropped and a ninth read as its seventh (M-S24 (e), M-S41 (c), (d)).
compare_rn's own `rn_agree` (region and duration reports) counts `exact` only (M-S24 (b), (d)); `partial`
is a disagreement there, as the pattern list already reads it.
Predicted: **a8 moves**: `bucket_dur` exact up, partial down by the same amount on every preset
(ours `iiø6/5` vs When in Rome `ii/o6/5`, ours `4/2` vs `2`, etc. — order of hundreds to a few thousand
cells per preset); a8's `b_rn_agree` and every root and key figure unchanged (a8 credits both buckets).
Held, figure-moving, class (ii). compare_rn's `--wir-bach` rn_agree falls from (exact+partial) to the new
exact share; its exact_match rises.

## Rows with no patch (verdicts in lines.csv)
- already-fixed: F-7.9-2's IV-as-I part and H-7.9-41 (111aa72df9), H-7.10-14 (2730e35f29), H-7.10-45 (3746d648e7).
- held, the M-S23 label reader (not established; M-S23's premise asks it checked against the When in Rome
  tables and each standard's examples before it carries load; the RomanText reading of `M7`/`maj7` is
  open, m21check.txt): F-7.9-2 (text part), F-7.10-7, F-7.S-26, F-7.16-4, H-7.9-4.
- held, a pinned expected value in an existing test (rule 1): F-7.17-4, H-7.10-30.
- held, N's D2 (unreadable labels / left-out duration by cause): F-7.2-4 (with a8:176, K8's file),
  H-7.10-35, H-7.9-34.
- held, fix lies outside the run's files: H-7.10-12, H-7.10-38 (rerun_dcml_comparison.py), H-7.10-41
  (a8_rebaseline_measure.py, mode_grading_adjudication_probe.py).
- held: H-7.9-22 (the legacy beat-snap leg; the graded path fixed by b47dee4afd).
