# The fix plan's first two groups, reviewed: measurement and performance, 2026-12-21

> Cowork, Opus. Written after the user's ruling of 2026-12-21, 13:19 ("Yes, both groups at once": the measurement
> group and the performance group in one parallel Claude Code run, each proved on its own). Inputs: the fix plan's
> opening (`records/cowork/fix_plan/fix_plan_opening_2026_12_21.md`, §2 and §3), its draft inventory, the clusters of
> the portions 4 to 7 adjudication (`records/cowork/audit_bundle47/adjudication_bundle47_2026_12_20.md` §3 and its
> csv's `cluster` column), the pass-2 adjudication's §3 and §4, and OI-386 to OI-391 and OI-397. Every item of run 1
> below was read again at the code at `842df1d9f1`. The run that carries it:
> `records/cc/instructions/cc_instruction_fix_plan_run1_2026_12_21.md`.

## 1. What run 1 carries (run 1 of the fix plan; 10 pieces)

### Group 1, measurement (6 pieces: M0 measures the recorded figures before and after; M1 to M5 below)

| Piece | What is wrong (checked at the code) | The fix | Its proof | Expected effect, written before |
|---|---|---|---|---|
| **M1** DCML roots in minor | `tools/dcml_parser.py` `_compute_root_pc` (112-165) and the key resolvers `_resolve_dcml_key` (367-428) and `_resolve_effective_dcml_key` (431-448) apply music21's case rule (lower-case vi/vii in minor +1) and then the `#`. That is right for RomanText (When in Rome) and wrong for DCML TSV. ms3's `roman_numeral2semitones` (ms3 2.7.1, read 2026-12-21) roots every numeral on the natural-minor table `[0,2,3,5,7,8,10]` whatever its case, plus one semitone per `#` and minus one per `b`. Checked in the container: in C minor ours gives `vi` 9, `vii` 11, `#viio` 0; ms3 gives 8, 10, 11; music21 gives ours. | A required convention argument: the TSV path (`parse_abc_harmonies_file`, its key resolution, and `compare_l6_oracle.py`'s key track) uses the DCML rule (any number of accidentals, one level of applied numeral), and the RomanText path keeps today's values exactly. | A table test over every degree × case × accidental × the 24 keys against the ms3 rule (written out in the test) on the TSV path; the RomanText path pinned to today's values, and equal to music21 for plain numerals with at most one accidental (checked in the container on 28 keys); existing tests pass. | The When in Rome figures (the a8 headline: root 77.03, RN 64.12, key 56.14 / 78.42, the hard-stop duration) **do not move** (their path is unchanged). The DCML-TSV root figures and the L6 oracle's key track move wherever a minor-key vi or vii, or a key or applied target on them, occurs (about 11,381 rows, not recounted). |
| **M2** the numeral base | `tools/compare_analyses.py:176` `_RN_BASE_PATTERN`: the alternative `I{1,3}` comes first, so `IV`, `iv` and `It6` read as `I`. | Longest alternatives first (`VII`, `VI`, `IV`, `V`, `III`, `II`, `I`), the augmented sixths and `N` kept as their own tokens. | A table test (each numeral, each case, with and without figures and accidentals). | `rn_agree_pct` of the two DCML summaries falls (IV against I no longer agrees), and `classify`'s full-agree against RN-differs split moves; a8 unchanged. |
| **M3** the quality suffix | `tools/compare_rn.py:179` `suffix.split('/', 1)[0]` cuts `V6/5`, `V4/3` and `vii/o7` at their first slash, so their quality is lost. | Cut only at the slash that begins an applied target; read `6/5`, `4/3`, `4/2` as figures and RomanText's `/o` as half-diminished. | A table test: `V6/5` Dom7, `vii/o7` HalfDim7, `V7/V` Dom7, and so on. | The quality tokens of `--wir-bach` and anything that reads `extract_quality` change for slash figures; a8's key-against-quality split (`classify_pair`) can move; measured, not assumed. |
| **M4** When in Rome alignment, measured (no repair) | OI-390's note: `buildEventMeasMap` (`src/composing/analysis/joint/jointfactadapter.cpp:226-253`) keeps the later start of a split measure pair, so the first part of a split measure is written as the previous measure (beats ≥ 4); 188 files under `tools/corpus/baroque` carry beats ≥ 5.0. And H-7.9-22: RomanText beats are in the meter's beat unit (3/2, 12/8, 9/8), ours in quarters. OI-184's pickup displacement (207 anacrusis pieces) is known. | None in this run. | A measurement: for each graded piece, the duration whose label lands at the wrong tick under each of the three causes, and the a8 columns re-computed with each cause corrected in a scratch copy of the grader. | Three numbers per column, shown to the user before any repair. |
| **M5** reference files overwritten (OI-391) | Five joint diagnostic options and their Python generators write tracked files in `tools/joint_estimator/` with no record of the build that made them. | Each writer refuses to overwrite a tracked reference unless told `--update-reference`, and stamps the commit of the build or the tool. | A test per writer: refused without the option, written with it, stamped. | No value moves. |

**Kept out of run 1, on purpose:** re-baselining `tools/robust_stop/` or any ratified figure. A grader change that moves
a ratified gate figure is the user's act (CLAUDE.md #22; the opening's §3 item 3). Run 1 measures every recorded figure
the three grader fixes reach, before and after (piece M0), and the user rules the re-baseline.

### Group 2, performance (4 pieces, P3 being the concert-pitch fix)

| Piece | What is wrong | The fix | Its proof |
|---|---|---|---|
| **P1** OI-386 | `computeTieChainOffset` (`src/notation/internal/notationtuningbridge.cpp:170-200`) calls `analyzeNoteHarmonicContext`, which produces the whole-score record (`notationcomposingbridge.cpp:733`) once per tie chain; `applyRegionTuning` already holds the record (`:778`). | Keep the held record and give `computeTieChainOffset` the chord and key from the whole record (not the region-clipped section); no second produce in the loop. A count test (one produce per tuning call, record arm on); every note's tuning offset over the snapshot corpus compared before and after (the goldens hold no tuning); the time. A difference goes to the user (the loop edits the score while it runs, so the old per-chain decode may have read a partly edited score: OI-386's UNVERIFIED point). |
| **P2** OI-387 | A note click, the context menu and Tune as each call `analyzeHarmonicContextAtTick`, which produces the whole-score record per call (`:733`, "a record cache is a later, measured concern"). | One record cache for the note seam, keyed by score, excluded staves, Concert Pitch and an edit value that changes on every edit, undo and redo; bypassed while an undo command is open (region tuning); cleared when its score goes; a produce failure is not cached. | Snapshot goldens unchanged; a test that a second query reuses the record and an edit does not; timings. |
| **P3** OI-389 concert pitch | `note_model.cpp:54` and `:97` read `n->tpc()` (the displayed spelling) with the sounding `ppitch()`. | `tpc1()` at both lines. | A test: a transposing staff gives the same note model with Concert Pitch on and off. Goldens: the chorales have no transposing staves, so none should move. |
| **P4** OI-388 | `batch_analyze --joint-inference` exits 0xC0000409 on three large scores. | Diagnose first; fix only a plain local defect. | The three scores exit 0; regression script unchanged. |

**Why the concert-pitch fix is in this group:** P2's cache must not serve a record built under the other Concert
Pitch state. With `tpc()` the record changes when the user presses the button; with `tpc1()` it does not. It is a plain
bug (ruled to the fix plan 2026-12-21, 11:45), its fix is two lines, and its proof needs no grader.
**Why the split-measure point is in group 1, not group 2:** it is a grader-alignment question (which label meets which
of our regions). It is measured now (M4) and repaired after the user sees the numbers, with OI-184's pickup repair.

## 2. The rest of the measurement group, in proposed order (later runs)

Merged from the adjudication clusters M1-M9 (portion 7.1-7.9) and A1-A11 (7.10-7.S), and the pass-2 hits.

1. **Labels the shared parser drops or misreads** (A2): `It6` rooted on the tonic, `Ger`/`Fr`/`N`/`Cad64`/`NC`/`@none`
   dropped, the `special` column never read, one-level applied chains. Same file as M1, so after it.
2. **The global key invented for RomanText** (M1/A3): a gate change (#22), for the user with its numbers.
3. **The transposition correction bypassed** (M3/A4): 36 tool files call `parse_rntxt_file` without
   `load_wir_regions`. One mechanical sweep.
4. **Counting per region, not by duration; denominators** (M5/A5/A7): the OI-33/OI-155 convention moves only by the
   user's act.
5. **Numerals compared as text, partial credit** (A6).
6. **music21 as ground truth or as judge of "genuine"** (M2/A8): mostly wording; retire `compare_gatej.py` and
   `analyze_inversion_errors.py`.
7. **Fit, split and selection** (M8/A9): calibration mixes the joint and legacy arms (F-7.6-2), split by work.
8. **The batch render and the batch tool** (M6, M9, pass-2 hits): the joint corpus is one figure three times
   (H-7.6-29), silent incomplete decodes (H-7.5-38), `--joint-inference` ignores excludeStaves.
9. **Phrase, cadence and modulation matchers** (M7/A10): the matcher now; the rest waits on L3's builds.
10. **Single-tool defects** (A11), and the destructive defaults (pass-2 §3 item 3, beyond M5).

The fix-build lines of the measurement group (89) go with the builds (the opening's group 4).

## 3. The rest of the performance group (later)

Decode in the background; skip the decode when nothing is shown; precompute each note's emission inputs once per
decode; parallel content scoring with each compensated sum on one thread (OI-387's ordered remedies 3 to 5).
