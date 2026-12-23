# Piece R — prediction (written before any change; #17b)

Landing: `002bda6af78dccbe13925a6bc26494ca8c3daff2`. Worktree `C:/w7/R`.

## R-1 — K7-5 re-made on the landing, with the two stale comments (OI-409, OI-419; Part B item 3)

Files: `tools/run_bach_preset.py`, `tools/characterise_bir_false.py`, `tools/tests/test_metric_scripts.py`,
new `tools/tests/test_run_bach_preset_report.py`.

| Row / item | What changes | Moves a8? an analysis output? a golden? another tool's recorded figure? |
|---|---|---|
| OI-409 | `run_bach_preset` keeps its own `MANIFEST_NAME`, `ARM_*` and `MANIFEST_SCHEMA` (no import of `characterise_bir_false`; K7-5's import dropped); `characterise_bir_false` keeps importing them from `run_bach_preset` (K3-2, as at the landing). No import cycle in either order. | none |
| OI-419 | `run_bach_preset.py:39` comment says the name's one home is this module and readers import it from here; `characterise_bir_false.py` lines 42-45 say a module that needs the names imports them from `run_bach_preset`, not through this module. Comment-only. | none |
| H-7.14-15 | the schema line's comment says the writer's schema is its own and is not a copy of `MANIFEST_SCHEMA_WITH_ARM` (K3-2's point, V2's second problem); the manifest name's copy is gone since K3-2; the preset list is compared with the C++ by the new test (H-7.17-12). The value 2 is unchanged. | none |
| H-7.14-18 | an unreadable score head is named on stderr with a running count (K7-5's code). | none: stderr only; `music21_version` the same value as before on every readable corpus |
| H-7.14-21 | the aggregate report `bach_<preset>_<ts>.json` is written through `_write_report` after the manifest, before the two stops, and carries `corpus_complete` and the three arm fields. | none of a8, outputs, goldens; the report JSON gains four keys and is written later in `main` (a run stopped by the arm check now still leaves its report, marked) |
| H-7.14-23 | `--diag-out` help text. | none |
| H-7.14-24 | `--fullspine-no-override` without `--dump-fullspine` is a usage error (exit 2). | none (a refusal of a flag that did nothing) |
| H-7.17-12 | new test compares `PRESET_CHOICES` with `modePriorPresets()` + `applyPreset()`'s names read from the C++. | none |
| H-7.17-13 | `test_metric_scripts.py` docstring. | none |

Expected tests: the three behavior tests of the new file fail on the landing (no `_write_report`; no warning on
stderr; no usage error) and pass after; the import-guard test passes on both (no cycle at the landing; it would
have caught run 6's K7-5). `tools/tests` passes after with the same failures as before (if any) plus the new tests.
No pinned value changes.

## R-2 — `BUILD_AND_TEST.md` (Part B item 4)

| Item | What changes | Moves anything? |
|---|---|---|
| the quoted "Three-way music21_dcml_agree genuine errors" line | becomes what `analyze_inversion_errors.py` prints now: "Three-way music21_dcml_agree (a lower bound on disagreement with the annotation, M-S1)" | none (document) |
| the Corpus Regression Check's legacy commands | the `characterise_bir_false.py` lines state `--expect-arm legacy` (the default `main` applies since K3-2); a note and a command say that the joint-arm production corpus is refused without `--expect-arm joint` (or `any`) | none (document) |

Neutral: no a8, analysis output, golden or recorded figure moves under either patch.
