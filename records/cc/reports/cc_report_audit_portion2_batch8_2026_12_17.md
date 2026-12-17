# CC report — the audit's blind pass over its second portion, run 8 of 9: batch 8 (the region and section folders, 257 rows)

Instruction: `records/cc/instructions/cc_instruction_audit_portion2_batch8_2026_12_17.md`. Claude Code on Opus
(`claude-opus-5-5`); no subagent was used, and every verdict and finding was written by this session.

## 0. Start

- Start time (`date -Iseconds`): `2026-12-17T22:42:19+01:00`.
- Python (`python --version`): `Python 3.14.3`.

## 1. The first checks of §2

| # | Check | Result |
|---|---|---|
| 0 | start time and Python version | as §0; not a STOP |
| 1 | the banner records a fresh reader's check | yes: "RECORDED, 2026-12-17" |
| 2 | `git rev-parse HEAD` / `git rev-parse origin/master` / subject | both `f7a0ac5150b6e369838950ab03e5c901fb2145b1`; subject `record: the second portion's run-6 withholding record, the progress file, and run 7's dispatch`. **The start commit is `f7a0ac5150b6e369838950ab03e5c901fb2145b1`.** |
| 3 | `git hash-object -w` on this instruction | `87e2eed59de273e5eaf03c5234259fbd94272109` |
| 4 | `tools/audit/specaudit/portion2_rows.csv` | `git rev-parse HEAD:<path>` and `git hash-object <path>` both `1a8b205142ffeb1a10b481cba766a1dc2582f888`, as required |
| 4 | `records/cowork/audit_portion2/p2_batch_check.py` | both `4107e606d520f38d239362cfe75707de4a80981f`, as required |
| 5 | `git ls-files -m -- src/` and `git ls-files -o --exclude-standard -- src/` | both list nothing (exit 0) |
| 6 | the two `git ls-files` commands on `tools/audit/specaudit/portion2/batch8/` | both exit 0 and list nothing; the second warns the folder cannot be opened (expected) |
| 7 | the check script against an empty folder outside the repository | exit 2, `[Errno 2] No such file or directory: …\verdicts.csv` — it runs |

No check failed; no STOP.

## 2. What the session held at its start, declared

The harness loaded `CLAUDE.md` (a §2 boot read) and, beside it, the user's auto-memory index (`MEMORY.md`). I did not
act on the index and opened no file it names. It named 45 memory files, each with a one-line hook: feedback
files on working method (commits held for Cowork, build commands, never stopping long runs, a git check at session
start for a session cut by a usage limit, architecture priorities and others), backlog items (tone weight, a chord panel, invisible split, the chord-track
flag, the chord-staff rename, mode restriction, cadence translation, extended harmonic functions, a MusicXML sus export
bug, key/mode improvements, drift reset, the iteration-98 root-continuity item, the B1 mMaj7 template), project notes
(the chord analyzer, the HookTheory data, the layer-3 key measurement, the K279 key regression, format-symbol bugs, the
AI assistant's home, the DCML baseline, the zero-region regression, the rejected wDim and absent-root guards, the Δ=+7
mechanisms, the Baroque partial-signature key fix, the precision-headroom re-grounding, the functional residual, and
**J-key-iii, "wires joint key into production"**), and a reference to the inversion-error metric scripts. The J-key-iii
line touches this batch's `jointkeydecision` unit; its file was not opened, and my reading of that unit's reach rests
on the code alone (§7 point 1). The harness also attached the git status and recent commits; I used neither for a
verdict.

## 3. Reads, and what was opened outside §2's list

The §2 reads were made as listed: `CLAUDE.md`, `STATUS.md`, this instruction, `cowork_audit_protocol.md` lines 1–176,
`docs/rules/bash_rules.md`, `FRAMEWORK.md` lines 353–857, the L2 specification whole, `docs/implementation_roadmap.md`
lines 180–187, the batch's rows of `portion2_rows.csv`, the batch's 15 files and further files under `src/` that a row's
question led to. The L0/L1 specification was read only at S-6 (lines 351–356) and searched for the S-3, S-5, S-6, S-23
and S-50 headings. The L3 specification was searched for its statement headings and read at L3-S7 (lines 341–375), for
the mixed rows of `sectionanalyzer.h`. The voice-leading axis specification was not needed and not opened.

**One departure, declared.** For rule 2's tag check, three Grep calls (after the start at 22:42:19 and before the freeze
commit at 23:03:25; their exact times were not recorded) ran with their path set to the folder `tools/audit/specaudit` and a glob of `*tag_table.csv`, not to the tag
tables one by one. §1 item 3 asks for a path set to `src/`, a §2 specification file, or (by §2's list) the tag tables
themselves. The glob confines the search to files named like the three tag tables, and every hit came from
`tag_table.csv` or `unit_tag_table.csv`; no other file's content reached the session. No folder outside `src/` was
listed. No other file under `tools/` or `records/` was opened before the freeze; the check script was run and never
read. The Grep output that the harness saved to its own tool-results folder (the batch's rows, and a tag-table search)
was read there; it is this session's own output, not a repository file.

## 4. The check script

The final run's lines, verbatim (the last line first as §3 of the instruction asks, then the `COUNT` lines):

```
p2 batch 8 check: rows 257 of 257, statements 0 of 0, searches 0, remainder 0, findings 14, problems 0
```

```
COUNT verdict code RETIRES(R3) 1
COUNT verdict code SURVIVES 15
COUNT verdict constant DEAD 89
COUNT verdict constant ESTABLISHED 12
COUNT verdict constant UNFIT 3
COUNT verdict derived - 3
COUNT verdict derived DUPLICATED 1
COUNT verdict derived PUBLISHED 95
COUNT verdict premise ASSUMPTION 4
COUNT verdict premise FACT 32
COUNT verdict premise RULED 2
COUNT tag_check CONFIRMED 254
COUNT tag_check WRONG:measurement 3
COUNT disagreement CODE-WRONG 24
COUNT disagreement NONE 233
COUNT finding DISAGREEMENT 12
COUNT finding TAG 2
```

The first run already exited 0 with the same counts. One reason was then corrected before the freeze (the `RETIRES(R3)`
line for `cadencekeyanchor.h:156` was given the `legacy arm only:` opening the instruction requires), and the script was
run again with the result above.

## 5. The freeze commit

`f0a80c8c82eb295a356d2a8b468deb5dc49cb64b` — `audit: the blind pass over the second portion, run 8 of 9, batch 8 (the
region and section folders, 257 rows), frozen before the self-check`, holding exactly
`tools/audit/specaudit/portion2/batch8/verdicts.csv` and `…/findings.csv`. Pushed; `git rev-parse HEAD` and
`git rev-parse origin/master` then both gave `f0a80c8c82eb295a356d2a8b468deb5dc49cb64b`.

## 6. How reach was settled, and the findings, in brief

Reach was read at the code by Grep over the whole of `src/` (§1 item 1's rule 3). In `src/`, `analyzeRegions` and
`analyzeSection` are reached only through the flag-false branches of the notation bridges (and the batch tool's default
pipeline, as their comments say). The whole region orchestrator, `sparsechordrefinement`'s triad-quality passes,
`jointkeydecision`, `localmodulationdetector` and `cadencekeyanchor` are therefore legacy-arm or diagnostic code. That
is why 89 of the 104 constants are `DEAD`. The production record arm runs `sectionrecordadapter`, `groupKeyAreas`, the
cadence and pivot detectors, and `diatonicDegreeForRootPc` (through the implode emitter's pivot block, which is not
gated on the arm).

The fourteen findings, as frozen:

- **F-8-1** (CODE-WRONG): the record adapter hands consumers content scores and a key-axis content-score gap where
  L2-S40 and L2-S45 have masses and bar intermediate scoring quantities.
- **F-8-2** (CODE-WRONG): the handed-on bass is the first event's lowest sounding pitch, given to every rival as well,
  against L2-S28.
- **F-8-3** (CODE-WRONG): the quality is passed through the grading-form coarse map, so an augmented sixth reaches
  consumers as Major (L2 §0, L2-S4 (iv)).
- **F-8-4** (CODE-WRONG): the adapter re-collects sounding tones from the notated record (L2-S47; principle 6).
- **F-8-5** and **F-8-6** (TAG): includes of the default-off counter scaffolding and of the Stage-5 override registry
  answer to measurement.
- **F-8-7**, **F-8-8**, **F-8-9**, **F-8-10**, **F-8-11**, **F-8-13** and **F-8-14** (CODE-WRONG): comments the code
  contradicts.
- **F-8-12** (CODE-WRONG): the production pivot label needs a confirmation within eight regions and names a chord the
  pivot, against L3-S7.

## 7. The self-check (act 5), after the freeze

`docs/rules/self_check.md` and `DEFECT_TYPES.md` were read whole after the freeze, and the two tables were re-read on
disk. **No table was changed.** What the check finds, row by row:

1. **The reach claims are complete about `src/` only (the shape of DT-26).** `tools/` was barred, so whether the batch
   tool's `--joint-inference` branch, or one of the joint estimator's own diagnostic options (its `main`, lines
   5215–5243), reaches `decideJointKey`, `detectLocalModulations`, `aggregateGlobalAnchor`, `detectAndDecideModulations`
   or `analyzeRegions` was not checked. I treated `--dump-joint-key` and `--dump-modulation` as the batch tool's other
   diagnostics on the strength of comments in `src/` (`jointkeydecision.h:73-74`, `localmodulationdetector.h:47-48`).
   If any of them is a production path, these rows lose their `DEAD`: `jointkeydecision.cpp:72`–`:87` (52 rows),
   `cadencekeyanchor.cpp:115`–`:118`, `localmodulationdetector.cpp:47`–`:48`, and the `legacy arm only:` rows of
   `regionanalyzer.cpp`. The interval and member-count literals would then be `ESTABLISHED` by definition, and the
   weights and thresholds `UNFIT` unless a cited measurement settles them.
2. **Comments that state a wrong arm (DT-27), met and not written as findings.** `regionanalyzer.h:81-84`, `:96` and
   `:180-181` call analyzeRegions' default "the production default", "the live path" and "production whole-score
   build", though analyzeRegions is reached only on the legacy arm. `jointkeydecision.h:212-213` calls the J-key wiring
   "the FIRST intentional production behavior change", though that wiring runs only inside analyzeRegions.
   `harmonicrhythm.h:116-117` speaks of "the live analyzeRegions key path". `sectionanalyzer.h:67-73` says analyzeSection's
   preference threading is "byte-identical on every live path". I would now write each as a DISAGREEMENT of class
   CODE-WRONG on rows `regionanalyzer.h:47`, `jointkeydecision.h:214`, `harmonicrhythm.h:118` and `sectionanalyzer.h:44`.
   (`cadencekeyanchor.h:43-45` and `localmodulationdetector.h:47-51` say production never calls them; that holds at the
   default flag, so it is not wrong.)
3. **Duplication not recorded (DT-3, DT-6, principle 6).**
   - `distinctPitchClassCount` at `sparsechordrefinement.cpp:92-105` is a verbatim copy of `sectionanalyzer.cpp:98-111`.
     Row `sparsechordrefinement.cpp:92` says `SURVIVES` with no finding; I would now add a finding naming both sites.
   - The 0.8 bar is held twice, as `kAnnotateKeyConfidenceThreshold` (`sectionanalyzer.h:110`) and
     `kLegacyAssertiveKeyExposureThreshold` (`sectionanalyzer.cpp:85`).
   - `jointkeydecision.cpp:68-71` says `kJkdTemplates` is identical to a Python tool's table, which is a value copy
     across files.
   All three are on the legacy arm, which leaves the word of each row unchanged.
4. **Hand-typed measurement values (DT-11, #17(f)).** `kAssertiveKeyExposureGap` (1.055757) and
   `kTentativeKeyExposureGap` (0.975911) are copied into the code from a JSON artifact ("Value verbatim from the
   artifact's chosen_gap_nats"), and their comments carry the rates by hand. Rows `sectionrecordadapter.cpp:70` and `:80`
   are `ESTABLISHED` under the cited-not-opened rule; whether they equal the artifact is for the adjudication. The
   percentages in comments at `cadencekeyanchor.cpp:113-114` and `localmodulationdetector.cpp:40-41` are the same shape,
   on rows already `DEAD`.
5. **Fields with no reader (DT-5's signature).** `harmonicrhythm.h:118` and `:119`, and the `ChordTemporalExtensions`
   fields at `:42`–`:47` and `:50`, have no reader in `src/` outside tests. DT-5's mechanical signature flags them; I
   gave `PUBLISHED` under P2's rule that a fact not yet read is not by that alone a defect. The `ChordTemporalExtensions`
   fields are the legacy chord scorer's context inputs carried onto the section output. On an in-scope arm that would
   meet L2-S45's bar on intermediate quantities; they are legacy-arm only, so no finding was written.
6. **An L2 unit that includes an L3 grouping (DT-19).** Row `sectionrecordadapter.cpp:40` is the record adapter's
   include of `sectionanalyzer.h`, which it needs for `groupKeyAreas`, the L3 key-area grouping. I confirmed L2 and noted
   that the grouping reads the adapter's output after the decision. DT-19's signature would flag it as an upward
   dependency, and I would now put it to the adjudication as a tag question: the include answers to L3 as much as to L2.
7. **The two tag tables disagree (DT-21).** `tag_table.csv` tags `sectionrecordadapter.cpp` and `.h` "mixed L0,L3", while
   `unit_tag_table.csv` tags their units L2 (and `analyzeSectionFromRecord` "mixed L1,L2,L3"). I followed the code and
   confirmed L2 for every row of those units. The disagreement between the tables is worth the adjudication's look.
8. **One consumers cell is wrong in part.** Row `sparsechordrefinement.cpp:109` lists `sectioncadencedetection.cpp:242
   251` under "legacy". Those lines are in `detectPivotChords`, which the shared emitter runs on the record arm too
   (`notationcomposingbridge.cpp:1111`). The function's production reach is wider than the cell says. Its verdict
   (`SURVIVES`) does not change.
9. **The identity of literals at lines that carry several numbers was inferred.** The row list gives a literal's
   ordinal, not its value. At `harmonicrhythm.h:49`, `sectionrecordadapter.cpp:96`, `jointkeydecision.cpp:74`–`:87` and
   `sparsechordrefinement.cpp:49`–`:64` I matched the n-th row to the n-th number on the line, leaving out 0, 1 and −1:
   lines holding only those numbers have no literal rows, so the inventory appears not to count them. If that is wrong,
   those rows' `publishes` cells name the wrong number. No word would change: each such row is `DEAD` or `ESTABLISHED`
   by definition.
10. **Legacy-arm matters left alone as out of scope.**
    - `applyTonicPriorToSparseChord` overwrites a committed quality, the shape of DT-4.
    - `jointkeydecision` reads a declared-mode hint (`jointkeydecision.h:133-135`, `jointkeydecision.cpp:265-271`). If
      that hint is the record file's declared mode tag (not checked), it meets L2-S17's last sentence.
    Both are reached only on the legacy arm, which the scope ruling leaves out, so neither was written as a finding.

None of these points would go to an open-items row from this run (§1 item 2); they are recorded here for the Cowork
side.

## 8. Act 7's blobs, checked before this report

| Path | Required blob | `git hash-object` | Match |
|---|---|---|---|
| `records/cowork/progress.md` | `f5f0b941360ee0e2abfffbb92fd5a2ff331c8b7f` | `f5f0b941360ee0e2abfffbb92fd5a2ff331c8b7f` | yes |
| `records/cowork/audit_portion2/withholding_settlement_batch7_2026_12_17.md` | `3f8550398925551ceb45fb166dc2641d15d128e6` | `3f8550398925551ceb45fb166dc2641d15d128e6` | yes |
| `records/cc/instructions/cc_instruction_audit_portion2_batch8_2026_12_17.md` | first check 3's blob | `87e2eed59de273e5eaf03c5234259fbd94272109` | yes |

None of the three was opened.

## 9. What did not happen

- No statement of the L2 specification was located in the code; that is run 9's work.
- No branch's fire rate was counted.
- No build, test, golden or measurement of the analysis was run.
- No file under `src/`, no specification, no tool and no record was edited; this run's new files are its two tables and
  this report.
- `STATUS.md` was not updated.
- No open-items row and no decisions-register entry was written, and the open-items index was not read.
- `tools/audit/claude_md_finer_archive.json` and every other path that was modified or untracked at the start were left
  alone and not opened.
- No verdict was changed after the freeze commit.
