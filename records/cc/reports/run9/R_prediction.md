# Piece R, run 9: prediction (written before any script is written or anything is run)

Written 2026-12-23, on the worktree C:/w9/R at the landing c38c69fcb2271e6083b9a0dd8ac5c35f7ef3f8a5.
Up to this point only git object queries were run, plus Read/Grep on the code and on the 20 chorale inputs.
Nothing has been built, run or measured yet.

## What I will make and what I will measure

1. **The old state and the commit list** (item 1): git object queries only.
2. **The command** (item 2): `R_legacy_dump.py` in my scratch folder. It runs `batch_analyze.exe` without
   `--joint-inference`, with `--preset Baroque --dump-cadence-anchor --dump-tonicization --dump-l5 --dump-modulation
   --dump-joint-key`, one run per score, over the 20 chorales of `F/sample20.txt` (scores read from
   `F/sample20_corpus/`). It launches through `run_bach_preset._run_batch_analyze` (the Git Bash launch and the
   offscreen Qt platform), imported read-only from the main tree, so the launch has one home. It takes an
   executable, an output folder and a process count. It names the timing fields to remove and writes, per section,
   how many outputs carry it non-empty.
   **My one measurement:** the command run once on 2 chorales (bwv164.6, bwv166.6), with one process, using
   `<scratchpad>/bin/batch_analyze.exe`.
3. **The reach** (item 3): from reading the nine diffs; written to `R/reach.md`.
4. **The comparison script** (item 4): `R_compare_dumps.py`, given two output folders.

## Premises

| # | Premise | Status | Evidence |
|---|---|---|---|
| P1 | Run 7's nine commits are the five `fix (run 7, B1)` (f12bf6efc3, c882f2a785, 7adf257ca0, bc2f85900b, 28b050e76d), the one `fix (run 7, B2)` (19bc455a36) and the three `fix (run 7, B5)` (54cdc0575d, 480ea71a76, a83614ca86), all between ff475d1b45 and 1778418a7d | verified | `git log --reverse ff475d1b45..1778418a7d` |
| P2 | The old state is f12bf6efc3^ = bb9bb1dae7efcc5e9a44724f5324a96f99a68897 (`fix (run 7, L): measure_joint_probe's pedal owed-P1 check reads the pedal note, pedalBassPc`) | verified | `git rev-parse f12bf6efc3^` |
| P3 | The five flags combine in one run and each writes its own top-level key: `cadenceAnchor` (object), `modulation` (object), `jointKey` (object), `tonicizations` (array), `l5` (array), in that order, after `regions` | verified | `tools/batch_analyze.cpp` at the landing: `writeJson` lines 1615-1651; flag parsing 5930-5941; the five flags are read nowhere else except line 6508 (phrase ticks and notated signature for three of them) and the two `writeJson` calls 6533/6568; none of the five starts an early-return path |
| P4 | Under `--joint-inference` the five flags add nothing (the joint branch returns before `writeJson`) | verified | lines 6449-6470 |
| P5 | The legacy `writeJson` output, and the five section writers, write no timing field, at the landing and at the old state; so the list of timing fields to remove is empty | verified | `git grep` for `wallTime`, `Ms\": `, `chrono` at c38c69fcb2 and bb9bb1dae7: the timing fields (`sliceMs`, `offMs`/`onMs`, `wallTimeLegacyMs`/`wallTimeDecodeMs`, the joint arms' seconds) belong to other dump paths |
| P6 | The legacy analysis is deterministic, so two runs of the command with one binary give the same bytes (CRLF->LF) | unverified (act 4a step 3 checks it) | D-011's "deterministic" half, kept by the user (Q2 (a)) |
| P7 | No file besides `<stem>.ours.json` is written per score, unless `MU_KEY_COLLECTION_PROBE` is set (then `<stem>.ours.json.probe.json`) | verified | lines 6583-6589; the command removes that variable from the child's environment |
| P8 | The 20 chorales' staves are all eligible under both the old local rule and `engravingbridge::staffIsEligible` | partly verified: the 80 part names are Soprano/Alto/Tenor/Bass (none contains "chord"); visibility and drumset not read | Grep of `<part-name>` in `F/sample20_corpus/` |
| P9 | `deriveBaseRomanNumeral` (old state) builds exactly the function context the removed inline code in `writeL5Json` built (degree, diatonicToKey, keyTonicPc, keyMode, nextRootPc, identity) | verified | `functionromannumeral.cpp` lines 28-46 at bb9bb1dae7 vs the removed lines of c882f2a785 |
| P10 | `cadenceRegionInputs` builds the same stream the three writers each built before | verified | c882f2a785's diff: field-for-field the same assignments and the same phrase rule |
| P11 | c40f5a4e65's preset change is value-preserving for Baroque: `bassNoteRootBonus` struct default 0.70; `kWStepIn` initializer 0.125 | verified | `analysistypes.h:196`, `harmonicfunctionlayer.h:127` at bb9bb1dae7 |

## What I expect

- **Item 1:** the commit list from bb9bb1dae7 to 215d336a73 touching `tools/batch_analyze.cpp` or a source under
  `src/` that `batch_analyze` links (composing_analysis, notation, engraving, iex_musicxml): 18 commits (the nine, the
  three B3, P2, two P4, P5, run 8's T and run 8's B). Test-only files under `src/*/tests/` are not compiled into
  `batch_analyze`.
- **Item 2 check (2 chorales):** both runs exit 0; each output parses as JSON and carries all five sections;
  `cadenceAnchor.cadences` non-empty on 2/2; `jointKey.decisions`, `tonicizations` and `l5` non-empty on 2/2 (one entry
  per region); `modulation.spans` non-empty on 0 to 2 of 2 (I cannot predict it closer). Each output's text before the
  appended keys equals the same chorale's file in act 2's Baroque legacy pass (`F/start_legacy/baroque/`), as run 7
  piece L measured; the comparison script with `--only-common-sections` shows 0 differences there.
- **On all 20 (the session's runs, my prediction for them):** `cadenceAnchor` cadences non-empty on 19-20 of 20;
  `jointKey`, `tonicizations`, `l5` non-empty on 20/20; `modulation.spans` non-empty on roughly 3-12 of 20; at least one
  applied tonicization label on roughly 10-18 of 20.
- **Act 5 (old state vs the legacy dump baseline):** 0 differences in all 20 files and all sections. Reason: every
  changed line of the nine that R's command executes is a value-preserving refactor (P9, P10, P11, the cap 3 kept as
  `kBatchAlternativesCap`, the staff rule on SATB parts P8); the other list commits change only other flag paths, the
  joint decoder, the notation bridge, comments, or the write check of the same bytes.
- **Reach (item 3):** most of the nine commits' changed lines are NOT executed by R's command: B2 (19bc455a36) runs only
  under `--decode-keymode`, `--decode-chords`, `--reach-back-ab`, `--dump-fullspine`; most of B5 only under
  `--dump-param-defaults`, `--dump-fullspine` (+ `--fullspine-fire-trace`, `--param-override` θ), `--dump-manifest`,
  `--dump-joint-probe --joint-probe-key-menu`; parts of B1 only under `--diagnose-measures`, `--dump-key-candidates`,
  `--dump-region-keymargin`, `--help`. Those are reached by `tools/test_batch_analyze_B1.py` and
  `tools/test_batch_analyze_B5.py` (behavior checks, not before/after byte proofs) or by nothing. What R's command
  reaches: c882f2a785's `cadenceRegionInputs`, the `writeL5Json` inline-RN baseline, `kBatchAlternativesCap`;
  bc2f85900b's staff rule; 28b050e76d's region-in-no-measure counter; 54cdc0575d's `registerFullSpineOverrideBar`
  call and the dump-param-defaults guards; the argument-parse branches 480ea71a76 and a83614ca86 add, and their
  refusal checks (all false on this command).
