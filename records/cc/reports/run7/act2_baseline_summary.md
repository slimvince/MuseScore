# Act 2 — the analysis baseline (summary; the outputs themselves stay in the session's scratch)

**Binary:** the start build of `ninja_build_rel/batch_analyze.exe` at the landing `002bda6af7`, copied to
`<scratchpad>/bin/` (size 51,169,280). `--help` exit 0.

**Passes** (`run_bach_preset.py --preset <P> --batch-analyze <bin> --output-dir <scratch> --joint-inference
C:/s/MS/tools/joint_estimator`, one after the other; wall time each):

| pass | rc | wall s |
|---|---|---|
| Baroque | 0 | 163 |
| Jazz | 0 | 184 |
| Default | 0 | 187 |
| Baroque, repeated (determinism) | 0 | 194 |
| Baroque, legacy arm (no `--joint-inference`) | 0 | 57 |

The Jazz, Default, repeat and legacy passes ran while act 3's first ten subagents had started (they read and ran light
Python), so their wall times carry some load; the Baroque pass ran before any subagent started.

**Against the committed corpus** (`tools/corpus/<preset>/`, bytes after CRLF->LF): on every preset, all 704 `.ours.json`
and `.music21.json` files byte-identical; `corpus_manifest.json` differs only in provenance (the binary's path, size
and mtime — the manifest's `batch_analyze` field —, git hash, timestamp, and the committed manifest's back-stamped
`inference_arm_*` fields). **Determinism:** the repeated Baroque pass equals the first, 705/705.

**The 20 chorales** (seed 20261222 from the baseline's 352 stems): bwv164.6, bwv166.6, bwv244.10, bwv244.37, bwv244.40,
bwv245.37, bwv256, bwv263, bwv316, bwv336, bwv382, bwv383, bwv39.7, bwv40.3, bwv40.8, bwv412, bwv46.6, bwv7.7,
bwv80.8, bwv84.5. **Dump passes** on them (joint arm), one per dump flag `run_bach_preset` passes, and
`--dump-fullspine --fullspine-no-override` as a seventh: all rc 0.

**Finding:** the `--dump-fullspine` output carries two wall-time keys (`wallTimeLegacyMs`, `wallTimeDecodeMs`) that
differ between two runs of the same binary (measured: a repeat of that pass differs in exactly those keys, and in the
manifest's per-file sha256 and size that fingerprint them). The fullspine dumps were therefore compared in act 7 with
those keys removed; every other comparison stayed strict.

After act 2 the `.ours.json` fingerprints (17,644) and the listing of `tools/corpus/`, `tools/dcml/`, `tools/reports/`
(75,791 files) equal the start's.
