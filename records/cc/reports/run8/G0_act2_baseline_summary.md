# Act 2 — the analysis baseline (summary; the outputs stay in the session's scratch)

**Binary:** `ninja_build_rel/batch_analyze.exe` at the landing `bc23390e63` (the start build; `ninja: no work to do`), copied with
`composing_tests.exe`, `notation_tests.exe`, `pipeline_snapshot_tests.exe` to `<scratchpad>/bin/` (no DLL lies beside them
in `ninja_build_rel`, so four files were copied). `--help` exit 0.

**Load:** every `run_bach_preset.py` pass ran with `PYTHON_CPU_COUNT=8`, so its process pool held 8 `batch_analyze.exe` at
once (K = 8, rule 10; the tool's own default is `multiprocessing.cpu_count()` = 24). Nothing else ran: no subagent had
started. The wall times are therefore **not comparable** with run 7's (163 s etc.), which ran 24 workers.

| pass | rc | wall s |
|---|---|---|
| Baroque, joint (`<scratchpad>/F/start/baroque`) | 0 | 451.4 |
| Baroque, joint, repeated (`F/start2/baroque`) | 0 | 447.7 |
| Baroque, legacy arm, no `--joint-inference` (`F/start_legacy/baroque`) | 0 | 249.1 |
| dumps on the 20 chorales, `--dump-cadence-anchor` | 0 | 29.4 |
| `--dump-tonicization` | 0 | 31.9 |
| `--dump-fullspine` | 0 | 16.8 |
| `--dump-l5` | 0 | 30.0 |
| `--dump-modulation` | 0 | 31.3 |
| `--dump-joint-key` | 0 | 31.9 |
| `--dump-fullspine --fullspine-no-override` | 0 | 16.6 |

Command: `python tools/run_bach_preset.py --preset Baroque --batch-analyze <scratchpad>/bin/batch_analyze.exe --output-dir <out>
--joint-inference C:/s/MS/tools/joint_estimator` (the manifest's reproduce note gives no further flag); the dump passes add
`--corpus-dir <scratchpad>/F/sample20_corpus` and the flag. After each pass the new `tools/reports/bach_*.json` was moved
into `<scratchpad>/F/moved_reports/` (10 moved in all).

**Against the committed corpus** (`tools/corpus/baroque/`, rule 12, `act2_cmp_committed.txt`): 705 files each side; all 704
`.ours.json` and `.music21.json` byte-identical after CRLF→LF. `corpus_manifest.json`, after removing `timestamp`,
`git_hash`, `batch_analyze` and every `inference_arm_*` field, still differs in one field: `joint_inference_dir`, `None` in
the committed manifest (written 2026-07-26, `git_hash` d615152c51, its arm fields back-stamped 2026-08-03) against
`C:/s/MS/tools/joint_estimator` now. It is invocation provenance of the same class as the back-stamped arm fields, not an
analysis output; the session judged the Baroque pass **not different** from the committed corpus for act 2's purpose, so
the Jazz and Default joint passes were not run here (D-003; first check 7 had passed, 352/352). Recorded as a departure
for the user's reading (report §8).

**Determinism:** the repeated Baroque pass equals the first, 705/705, strictly (`act2_cmp_repeat.txt`).

**The 20 chorales** (run 7's list, no new draw; `<scratchpad>/F/sample20.txt`): bwv164.6, bwv166.6, bwv244.10, bwv244.37,
bwv244.40, bwv245.37, bwv256, bwv263, bwv316, bwv336, bwv382, bwv383, bwv39.7, bwv40.3, bwv40.8, bwv412, bwv46.6, bwv7.7,
bwv80.8, bwv84.5; 40 files copied (each `.xml` and its `.music21.json`).

After act 2 the `.ours.json` fingerprints (17,644) and the listing of `tools/corpus/`, `tools/dcml/`, `tools/reports/`
(75,791 files) equal the start's.
