# CC report — the audit's blind pass over its second portion, run 6 of 9: batch 6 (the chord and decode folders, 273 rows)

Instruction: `records/cc/instructions/cc_instruction_audit_portion2_batch6_2026_12_17.md`. Claude Code on Opus
(`claude-opus-5-5`). No subagent was used: every verdict and finding was written by this session.

## 1. Start

- Start time (`date -Iseconds`): `2026-12-17T21:24:19+01:00`.
- Python (`python --version`): `Python 3.14.3`.

## 2. The first checks

| # | Check | Result |
|---|---|---|
| 1 | The banner records a fresh reader's check | Yes: "RECORDED, 2026-12-17". Passed. |
| 2 | `git rev-parse HEAD` and `git rev-parse origin/master` | Both `07090f9b7e7e612362e3abca9d9b62ab8ac47b9d`; `git log -1 --format=%s` reads `record: the second portion's run-4 withholding record, the progress file, and run 5's dispatch`. Passed. **Start commit: `07090f9b7e7e612362e3abca9d9b62ab8ac47b9d`.** |
| 3 | `git hash-object -w` on this instruction | `6c5e4f2a644005901cd7f43cc5c8d9b65d86ecdd` |
| 4 | `tools/audit/specaudit/portion2_rows.csv` | `git rev-parse HEAD:<path>` and `git hash-object <path>` both `1a8b205142ffeb1a10b481cba766a1dc2582f888`. Passed. |
| 4 | `records/cowork/audit_portion2/p2_batch_check.py` | both `4107e606d520f38d239362cfe75707de4a80981f`. Passed. |
| 5 | `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` | Both list nothing (exit 0). Passed. |
| 6 | `git ls-files` and `git ls-files -o` on `tools/audit/specaudit/portion2/batch6/` | Both exit 0 and list nothing; the second warned that the folder could not be opened (expected). Passed. |
| 7 | The check script on an empty folder outside the repository | Exit 2 (`No such file or directory: …\verdicts.csv`): it runs. Passed. |

No STOP fired.

## 3. The check script's result (act 3)

The tables were checked by
`python -I records/cowork/audit_portion2/p2_batch_check.py --repo . --commit HEAD --batch 6 --out tools/audit/specaudit/portion2/batch6`,
which exited 0 on its first run. Its output, verbatim:

```
COUNT verdict code - 2
COUNT verdict code SURVIVES 29
COUNT verdict constant DEAD 100
COUNT verdict constant ESTABLISHED 40
COUNT verdict derived - 15
COUNT verdict derived PUBLISHED 50
COUNT verdict derived TRAPPED 4
COUNT verdict premise ASSUMPTION 5
COUNT verdict premise FACT 28
COUNT tag_check CONFIRMED 256
COUNT tag_check WRONG:L3 4
COUNT tag_check WRONG:measurement 11
COUNT tag_check WRONG:outside 2
COUNT disagreement CODE-WRONG 65
COUNT disagreement NONE 208
COUNT finding DISAGREEMENT 16
COUNT finding OUTSIDE-UNIT 1
COUNT finding TAG 6
p2 batch 6 check: rows 273 of 273, statements 0 of 0, searches 0, remainder 0, findings 23, problems 0
```

## 4. The freeze commit (act 4)

`c75da1569e854f527f580bd863ae399c51c3f61f`, subject `audit: the blind pass over the second portion, run 6 of 9, batch 6
(the chord and decode folders, 273 rows), frozen before the self-check`. It holds exactly the two tables
(`git diff --cached --name-status` before committing: `A` for `findings.csv` and `verdicts.csv`, nothing else). It was
pushed to `origin`; after the push `git rev-parse HEAD` and `git rev-parse origin/master` both gave
`c75da1569e854f527f580bd863ae399c51c3f61f`.

## 5. Files opened outside §2's reads, and what the harness loaded

- **No repository file outside §2's reads was opened.** Every read before the freeze was one §2 names, a file under
  `src/` that a row's question led to (readers, writers, callers, types), or a Grep over `src/`, over the three
  derived specifications, or over the row list and the tag tables. The L0/L1 specification was read only by Grep for
  statement headings, plus six lines at S-3 (lines 233 to 238). `tag_table.csv` was read only for its header line and
  for its row on `analysisutils.h` (the basis of F-6-1).
- Two shell commands were refused by the repository's hook before running: `head -1` on the row list (before the freeze, during §2's reads) and a
  `python -I -c` spelling scan that named the table paths (after the freeze, during act 5). Neither read anything; the
  same reads were then done with Read and Grep.
- The harness saved two large Grep results to its own tool-results files outside the repository
  (`C:\Users\vince\.claude\projects\c--s-MS\…\tool-results\`), and they were read back: one held the batch's rows,
  the other the writers and readers of the `Extension` flags under `src/`. They are this session's own Grep output, not
  repository files.
- **What the harness loaded at the session's start, not acted on and no pointer followed:** `CLAUDE.md` (a boot read);
  a git-status snapshot; the user's account context; and the auto-memory index `MEMORY.md`, which named these memory
  files: `feedback_carry_contract_surprise_stop`, `feedback_held_for_cowork`, `feedback_build_cmd`,
  `feedback_build_dir`, `feedback_batch_analyze_windows`, `feedback_never_stop_long_running`,
  `project_chord_analyzer`, `project_hlsd_full_pending_hf`, `project_layer3_tpc_keymeasure`,
  `project_k279_key_regression_diagnosis`, `feedback_housekeeping`, `backlog_tone_weight`, `backlog_chord_panel`,
  `feedback_architecture`, `feedback_architecture_review`, `feedback_test_coverage_contextmenu`,
  `backlog_invisible_split`, `backlog_chord_track_flag`, `backlog_tuning_preference`, `backlog_chord_staff_rename`,
  `backlog_mode_restriction`, `backlog_cadence_i18n`, `backlog_extended_harmonic_functions`,
  `backlog_musicxml_sus_export_bug`, `feedback_musescore_sus_naming`, `backlog_key_mode_inference_improvements`,
  `backlog_drift_reset`, `feedback_cc_usage_limit_corruption`, `project_format_symbol_per_quality_bugs`,
  `feedback_ground_truth`, `project_ai_assistant_deploy`, `project_dcml_baseline_head`,
  `project_zero_region_regression`, `backlog_iter98_rootcontinuity_sparse`, `project_iter98_wdim_alpha_rejected`,
  `project_key_detection_baroque_partial_signature`, `backlog_b1_mmaj7_template`, `project_absent_root_guard_rejected`,
  `project_deltaseven_b_mechanism`, `project_deltaseven_a_mechanism`, `reference_bir_metric_scripts`,
  `project_precision_headroom_regrounding`, `project_functional_residual_oq1`, `project_j_key_iii_wiring`,
  `feedback_composing_tests_mscx_fixtures`. None of those files was opened.

## 6. The self-check (act 5)

`docs/rules/self_check.md` and `DEFECT_TYPES.md` (whole) were read after the freeze, and the committed diff of both
tables was re-read against the principles, the conventions and the catalog. **No table was changed.** What the
self-check finds, row by row, with what I would now say:

1. **American English: ten cells break the convention** (found by Grep after the freeze). "colour" at
   `chordanalyzer.cpp:71:literals:1` and `chordanalyzer.cpp:86:literals:1` (assumes); "neighbour" at
   `chordslicedecoder.h:165:fields:1`, `chordslicedecoder.h:196:fields:1`, `chordslicedecoder.h:219:fields:1`,
   `chordslicedecoder.h:242:fields:1` and `chordslicedecoder.cpp:1293:functions:1`; "behaviour" at
   `chordslicedecoder.cpp:680:functions:1` (consumers); and in `findings.csv`, "disfavours" in F-6-17 and
   "neighbour" in F-6-18. I would now write color, neighbor, behavior and disfavors. Several echo the code's own
   comments, but the cells are mine.
2. **Missed comment findings (DT-27, wrong-arm comment).** The instruction makes a comment the code contradicts a
   finding wherever it is met under `src/`. I filed only one (F-6-7, `postscoringgates.cpp:43`). I read, and did not
   file, these comments, which call the legacy pipeline "production":
   - `chordanalyzer.h:337-349` and `:770-775` (diagnoseChord "replays the production pipeline"; "finalWinner is the
     production winner BY CONSTRUCTION");
   - `chorddiagnose.cpp:43-50` ("Replay the EXACT production pipeline"; "the production winner BY CONSTRUCTION");
   - `chordanalyzer.h:728` ("Must be called … at every production site", of `applyIter8691Pedal`);
   - `keycollectionprobe.h:52` (the three OI-170 sites "all on the live region path").

   Every call path they describe runs only on the legacy arm (and in diagnostics), not on the record arm that is
   production with `useJointNotationRecord` at its default. I would now write one DISAGREEMENT, CODE-WRONG, naming
   those places, carried by `chorddiagnose.cpp:23:crosslayer:1` and `:24` and, for the header comments, by the
   S-unit's `chordanalyzer.h` include rows. `chordanalyzer.h:296-299` ("Populated by the harmonic rhythm bridge") is
   a weaker candidate. The only writer I found is the legacy `regionanalyzer.cpp:283-292`, and I did not establish
   whether a bridge calls it. On the record arm the field is never written.
3. **Duplication I named in reasons without a finding (DT-3 / DT-6 shape).** The legacy template intervals
   (`chordanalyzer.h:79-98`, rows `:81` to `:97`) are tabled again for the record arm at `jointprimitives.cpp:65-67`,
   and `FocalNote::pc()` (`chordslicedecoder.h:481`) repeats `normalizePc`. The constant and code families have no
   duplication word, and principle 6 was not among the statements §2 has a row compared with. So I recorded both only
   in the rows' reasons. I would still not change the rows' words; the catalog's pass 2 should sweep them.
4. **Candidates for the fire-count batch (DT-7 / DT-14, never-fires).** On the record arm these never fire:
   - the formatter's and voicing's tests of every `Extension` flag but the three sevenths (F-6-8);
   - the formatter's applied-label branch on `nextRootPc` (row `chordanalyzer.h:300`);
   - the bridge's pedal block (rows `:280`, `:281`; its own comment at `notationcomposingbridge.cpp:1310` says so);
   - the formatter's augmented-sixth branch (F-6-11).

   These are reading results, not counts; P4 should count them.
5. **Include direction (DT-19).** `chordanalyzer.cpp:26` includes `harmonicfunctionlayer.h`, which includes
   `chordanalyzer.h` back, with a forward declaration breaking the cycle (`chordanalyzer.h:38-45`). Under
   `FRAMEWORK.md` §5 both are L2, so there is no layer crossing, and I would keep PUBLISHED. The mutual dependency
   between the chord scorer and the competition is worth naming beside the row.
6. **Judgments the adjudication may want to weigh** (not errors I can show):
   - the four ChordIdentity root and bass fields tagged `WRONG:L3` (F-6-10), which rests on reading the field's
     meaning under the present charter rather than its legacy role;
   - `endsWith` tagged `WRONG:outside` (F-6-2), where L3 (the chord symbol's display) is the nearest alternative;
   - the chord path decoder's four functions given SURVIVES although their only caller is the region pipeline R6
     names, by the map's "nothing retires by silence";
   - every "tests and diagnostics only" DEAD on the slice decoder, which rests on `src/` having no caller and on two
     comments (`chordslicedecoder.h:135-140`, `keycollectionprobe.h:47-48`). The batch tool's options under `tools/`
     were not read (§2 bars them), so where `--decode-chords` sits among them is a declared bound, not a checked fact.
7. **DT-26 (scope-assumed enumeration).** Every claim about who reads or writes a field or calls a function was made by
   Grep over the whole of `src/`, with tests excluded only where a production claim was being made. The one scoped
   remainder is `tools/`, declared at point 6.
8. **Nothing in the self-check would send anything to the open-items register** beyond the points above, which this
   report carries in its place, as the instruction directs.

## 7. Act 7's blobs, checked before the report

| Path | Expected | `git hash-object` | Match |
|---|---|---|---|
| `records/cowork/progress.md` | `4a12e9c0176a3cb7d8c542a871461973200c2bc5` | `4a12e9c0176a3cb7d8c542a871461973200c2bc5` | yes |
| `records/cowork/audit_portion2/withholding_settlement_batch5_2026_12_17.md` | `57ebf3fde75badea23c6bada94b44a9702e474c8` | `57ebf3fde75badea23c6bada94b44a9702e474c8` | yes |
| `records/cc/instructions/cc_instruction_audit_portion2_batch6_2026_12_17.md` | first check 3's blob, `6c5e4f2a644005901cd7f43cc5c8d9b65d86ecdd` | `6c5e4f2a644005901cd7f43cc5c8d9b65d86ecdd` | yes |

None of the three was opened beyond this instruction itself.

## 8. What did not happen

- No statement of the specification was located (run 9's work), and no branch's fires were counted.
- No build, test or measurement was run.
- No source file, test, golden, tool, specification or record was edited; `STATUS.md` was not updated.
- No open-items row and no decisions-register entry was written, and the open-items index was not read.
- No verdict was changed after the freeze commit.
- Nothing was ratified.
- `tools/audit/claude_md_finer_archive.json` and every other modified or untracked path that is not this run's was
  left alone and not opened.
