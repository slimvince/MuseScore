# CC report — the audit's inventory gap: the generator's fix landed, the missed header rows listed, and the 86 of the first two portions audited (verdicts, then the catalogue)

> Claude Code, Opus (`claude-opus-5-5`), effort high, no subagent. Instruction:
> `records/cc/instructions/cc_instruction_audit_gap_rows_2026_12_18.md`. Not blind: the blind passes' tables, the
> adjudications and the catalogue were read (§2 of the instruction).

## 1. Start, and the first checks

- Start time: `2026-12-18T14:07:28+01:00` (`date -Iseconds`). Python: `Python 3.14.3` (`python --version`).
- The harness loaded the auto-memory index (`MEMORY.md`, project and feedback notes on the chord analyzer, the build,
  the batch tool and earlier audit work) into the session at its start. Nothing in it was acted on.

| Check | Result |
|---|---|
| 1. Fresh reader's check in the banner | RECORDED, 2026-12-18. Pass. |
| 2. `git rev-parse HEAD` / `origin/master` | both `af59513131564db118cca1f0bbebe84c4d5f2ac2`; `upstream` push URL `disabled`. Pass. |
| 3. `size_cap_check.py` / `upstream_push_disabled_check.py` | `SIZE CAPS: PASS`, exit 0 / `DISABLED: ...`, exit 0. Pass. |
| 4. `git hash-object -w` on this instruction | `1fbf2978e0ab04af55411ed1fd2a116a59d4a06e` |
| 5. The nine blobs of the table | each equal to the table's blob, each in its own `git hash-object` call; states (via `tools/audit/changed_paths.py`, `git status` being refused by the hook) four `M`, five `??`, the instruction `??`. Pass. |
| 6. `src/` modified/untracked; `gap_rows.csv` and `gap/` | all four `git ls-files` lists empty. Pass. |
| 7. `gap_check.py` on an empty folder | `gap_check: git show HEAD:tools/audit/specaudit/gap_rows.csv: fatal: path ... does not exist in 'HEAD'`, exit 2. Pass. |

## 2. The commits

| Commit | Hash (`git rev-parse`) | Paths (`changed_paths.py --commit`) |
|---|---|---|
| Landing (act 1) | `439ef920faebd90f477a8192e52f0cc7aa629b14` | the ten paths of check 5's table, nothing else |
| Row list (act 2) | `032b32bf4bf8cf1105d8afd10485ada7b30f7428` | `tools/audit/specaudit/gap_rows.csv` |
| Freeze (act 6) | `aeecd6f95b48a6c7358c60155b748be9141eba64` | the four tables |

After each push `git rev-parse HEAD` and `git rev-parse origin/master` agreed.

## 3. Act 2's output, verbatim, and the row list's blob

```
gap rows: 359 (first portion, batch 1: 21; second, batch 2: 65; later portions, batch -: 273); dropped as exempt 105; unplaced 0; already listed 0
  by portion and kind: -/decls 223, -/fields 50, 1/decls 5, 1/fields 16, 2/decls 27, 2/fields 38
reconciliation of the fixed generator: added 463 (scan 463), lost 37 (expected 37), files differing 0: ok
```

Exit 0; identical line for line to `expected_gap_rows_stdout_2026_12_18.txt`. `git hash-object
tools/audit/specaudit/gap_rows.csv`: `b3ce8e6b18b6722fa62f7a69b8ca1a00bc978916`, as expected. Check 7's command
re-run after the row-list commit: exit 2, `No such file or directory: ...\verdicts.csv`.

## 4. The check lines, verbatim (re-run at the freeze commit, `gap_check.py`)

Batch 1:
```
COUNT verdict code SURVIVES 5
COUNT verdict derived DUPLICATED 1
COUNT verdict derived PUBLISHED 15
COUNT tag_check CONFIRMED 8
COUNT tag_check WRONG:L0 1
COUNT tag_check WRONG:L1 12
COUNT disagreement CODE-WRONG 7
COUNT disagreement NONE 14
COUNT finding ABSENT 1
COUNT finding DISAGREEMENT 15
COUNT finding TAG 2
gap batch 1 check: rows 21 of 21, statements 0 of 0, searches 0, remainder 0, findings 18, problems 0
```

Batch 2:
```
COUNT verdict code RETIRES(R6) 2
COUNT verdict code SURVIVES 25
COUNT verdict derived - 1
COUNT verdict derived DUPLICATED 1
COUNT verdict derived PUBLISHED 32
COUNT verdict derived UNCLEAR 4
COUNT tag_check ADD:L3 2
COUNT tag_check CONFIRMED 62
COUNT tag_check WRONG:measurement 1
COUNT disagreement BOTH-RIGHT-DIFFERENTLY 1
COUNT disagreement CODE-WRONG 33
COUNT disagreement MISSING 1
COUNT disagreement NONE 30
COUNT finding ABSENT 1
COUNT finding DISAGREEMENT 34
COUNT finding TAG 2
gap batch 2 check: rows 65 of 65, statements 0 of 0, searches 0, remainder 0, findings 37, problems 0
```

Both exit 0. The counts of each verdict and tag check per batch are the `COUNT` lines above.

## 5. How the rows were judged

- **Act 3.** A declaration takes the answer the blind pass gave its definition (verdict, tag, disagreement); the
  definition's findings are restated as findings of this table, because a disagreement must name one here. A field takes
  the answer of its accessor or of the unit's like rows where the blind pass judged one; otherwise its writers and
  readers were found by Grep over `src/` and `tools/batch_analyze.cpp`. The arm follows rule 8; where the row list's
  `settled` says `live` or `file-scope` and the trace says otherwise, the reason says so.
- **Act 4.** Every one of the 86 rows was read against each type `catalog.csv` classes REVIEW or MECHANICAL (DT-1, 2,
  3, 4, 5, 6, 8, 9, 10, 12, 16, 17, 19, 21, 22, 26, 27) and against DT-28 to DT-31. A row's code is its declaration
  (with its own comment and default arguments), or its field with its comment, writers and readers. An instance found
  there is filed even where an earlier hit recorded the same mechanism elsewhere; the text cites that hit. A class or
  module banner that is not a row's own comment was not filed again where the blind pass had attached it to a row of
  the same unit (§8).

## 6. Every finding

### 6.1 DISAGREEMENT (49)

| Finding | Class | Where (first) | In short |
|---|---|---|---|
| G-1-2 | CODE-WRONG | note_model.h:270 | `m_notated` span-restricted (F-34 restated) |
| G-1-4 | CODE-WRONG | note_model.h:190 | DT-27, DT-12: class comment calls the region analyzer the live path; stale anchors |
| G-1-5 | CODE-WRONG | metricweights.h:78 | `safeBeatType`'s classes against S-34 to S-36 (F-22) |
| G-1-6 | CODE-WRONG | metricweights.h:78 | DT-6: three homes of the metric class (F-39) |
| G-1-7 | CODE-WRONG | metricweights.h:124 | DT-22: pedal marks dropped; 'soft pedals are skipped' not borne out (F-38) |
| G-1-9 | CODE-WRONG | metricweights.h:117 | DT-12: comment names callers that do not exist |
| G-1-10 | CODE-WRONG | jointdecoder.h:48 | DT-6: `NoteRec::mc`, a second metric-class home (F-39, F-8) |
| G-1-11 | CODE-WRONG | jointdecoder.h:48 | DT-28: `pc` from ppitch, `lof` from the displayed spelling |
| G-1-12 | CODE-WRONG | jointdecoder.h:48 | `ap`/`dp` per part, not per voice (F-32) |
| G-1-13 | CODE-WRONG | jointdecoder.h:48 | `measure` from a rebuilt grid; pickup dropped (F-26, F-7) |
| G-1-14 | CODE-WRONG | jointfactadapter.h:94 | the six findings at `buildAdapterFacts` (F-4, F-5, F-6, F-11, F-23, F-32) |
| G-1-15 | CODE-WRONG | sectionrecordadapter.h:106 | key areas against K2 (F-33) |
| G-1-16 | CODE-WRONG | sectionrecordadapter.h:102 | DT-8: a nats gap in a field documented [0,1] |
| G-1-17 | CODE-WRONG | sectionrecordadapter.h:97 | DT-6: notes over each span re-collected (F-8-4, H-9-8) |
| G-1-18 | CODE-WRONG | jointdecoder.h:47 | DT-19: the L1 note record declared in the L2 decoder header |
| G-2-1 | CODE-WRONG | jointadapter.h:108 | DT-22: the even-division arm kept (H-4-4) |
| G-2-2 | CODE-WRONG | jointadapter.h:53 | DT-17: `loaded` true on a marginal or tables of another schema (H-4-2, H-3-37) |
| G-2-3 | CODE-WRONG | jointadapter.h:77 | DT-22: the declared mode read (F-3-2) |
| G-2-4 | CODE-WRONG | jointadapter.h:106 | DT-6: the tables parsed twice per decode (H-4-58) |
| G-2-5 | CODE-WRONG | jointtables.h:79 | DT-17: the header's 'loaded false on any failure' not kept (H-3-37) |
| G-2-6 | MISSING | jointtables.h:93 | DT-9: the record's corpus hash from a constant (H-4-62) |
| G-2-7 | BOTH-RIGHT-DIFFERENTLY | jointtables.h:100 | counted key-transition table against L2-S34 (i) (F-3-17) |
| G-2-8 | CODE-WRONG | jointtables.h:102 | DT-22: entry term in place of a cross-key pair (F-3-18) |
| G-2-9 | CODE-WRONG | jointtables.h:105 | DT-22: table 5 keyed by the declared mode (F-2-1, F-3-2) |
| G-2-10 | CODE-WRONG | jointdecoder.h:106 | DT-22: vocabulary from the tables, not L2-S4 (F-3-19) |
| G-2-12 | CODE-WRONG | jointdecoder.h:127 | DT-8, DT-9: the slice's content scores cross as masses (F-3-12) |
| G-2-13 | CODE-WRONG | jointdecoder.h:43 | DT-27: DORMANT banner; 'diagnostic' on a production call (F-3-1) |
| G-2-14 | CODE-WRONG | jointdecoder.h:164 | DT-22: the root pitch class published (F-3-14) |
| G-2-15 | CODE-WRONG | jointdecoder.h:162 | DT-2: 'the ratified top-K key prune (K=6)' (H-4-13) |
| G-2-16 | CODE-WRONG | jointdecoder.h:162 | DT-22: 'the full 24-key set', unspelled (F-3-6) |
| G-2-17 | CODE-WRONG | labelclass.h:72 | DT-17: the figure always empty (F-2-13) |
| G-2-18 | CODE-WRONG | forwardoverride.h:91 | DT-22: the forward override, no site in L2 (F-5-3); unreached |
| G-2-19 | CODE-WRONG | forwardoverride.h:80 | DT-2: hand-set bar seeds (F-5-12); unreached |
| G-2-20 | CODE-WRONG | functionresolver.h:303 | the extension's stop rule against L2-S22 (F-5-15); unreached |
| G-2-21 | CODE-WRONG | functionresolver.h:261 | DT-10: 'never re-opens a closed decision' (H-6-20); unreached |
| G-2-22 | CODE-WRONG | regiontonecollector.h:163 | DT-6: `weightedPcView` re-derives L1 facts (F-7-1) |
| G-2-23 | CODE-WRONG | regiontonecollector.h:139 | DT-31, DT-12: identity claimed with a computation that no longer exists |
| G-2-24 | CODE-WRONG | regiontonecollector.h:142 | DT-2: the 0.3 and 1.5 multipliers (F-7-5) |
| G-2-25 | CODE-WRONG | regiontonecollector.h:190 | DT-22: the detectors split before the reading (F-7-11); legacy |
| G-2-26 | CODE-WRONG | regiontonecollector.h:185 | DT-22: 'onset-only' comment, ties counted (F-7-12); legacy |
| G-2-27 | CODE-WRONG | regiontonecollector.h:190 | DT-16: raw Score walk re-applying eligibility (first portion's F-29); legacy |
| G-2-28 | CODE-WRONG | regiontonecollector.h:194 | DT-2: default threshold and gap (F-28, H-8-4); legacy |
| G-2-30 | CODE-WRONG | sparsechordrefinement.h:56 | DT-22: promised tone test not made (F-8-13); legacy |
| G-2-31 | CODE-WRONG | sectionrecordadapter.h:77 | DT-22, DT-28: first-event bass; root fallback with no spelling (F-8-2) |
| G-2-32 | CODE-WRONG | sectionrecordadapter.h:77 | DT-30: the grading coarse quality map makes an augmented sixth Major (F-8-3) |
| G-2-33 | CODE-WRONG | sectionrecordadapter.h:75 | DT-12: 'CSV row 37' (H-9-30) |
| G-2-35 | CODE-WRONG | sectionrecordadapter.h:86 | DT-8, DT-9: content scores and the nats gap handed on (F-8-1) |
| G-2-36 | CODE-WRONG | analysistypes.h:543 | DT-3: predecessor-channel sentinels typed in three places; legacy |
| G-2-37 | CODE-WRONG | regiontonecollector.h:73 | DT-19: the engravingbridge grab-bag |

### 6.2 ABSENT (2)

| Finding | Class | Where | In short |
|---|---|---|---|
| G-1-3 | MISSING | note_model.h:275 | DT-17: 'the OUTPUT span' borne out by no code; inert on production |
| G-2-11 | MISSING | jointdecoder.h:106 | DT-17: inversion-free vocabulary, no figure decided (F-3-9) |

### 6.3 TAG (4)

| Finding | Where | In short |
|---|---|---|
| G-1-1 | note_model.h (12 rows) | DT-21: tagged L0, answer to L1 (as F-16) |
| G-1-8 | metricweights.h:128 | DT-21: tagged L1, answers to L0 (as F-17) |
| G-2-29 | harmonicrhythm.h:130 | DT-21: `fanout` answers to measurement (as F-6-3); verdict `-` |
| G-2-34 | sectionrecordadapter.h:77, :90 | DT-21: ADD:L3 (as H-9-18, H-9-19, accepted) |

### 6.4 By catalogue type (act 4; every type read at all 86 rows)

| Type | Batch 1 | Batch 2 |
|---|---|---|
| DT-1 | 0 | 0 |
| DT-2 | 0 | 4: G-2-15, G-2-19, G-2-24, G-2-28 |
| DT-3 | 0 | 1: G-2-36 |
| DT-4 | 0 | 0 |
| DT-5 | 0 | 0 |
| DT-6 | 3: G-1-6, G-1-10, G-1-17 | 2: G-2-4, G-2-22 |
| DT-8 | 1: G-1-16 | 2: G-2-12, G-2-35 |
| DT-9 | 0 | 3: G-2-6, G-2-12, G-2-35 |
| DT-10 | 0 | 1: G-2-21 |
| DT-12 | 2: G-1-4, G-1-9 | 2: G-2-23, G-2-33 |
| DT-16 | 0 | 1: G-2-27 |
| DT-17 | 1: G-1-3 | 4: G-2-2, G-2-5, G-2-11, G-2-17 |
| DT-19 | 1: G-1-18 | 1: G-2-37 |
| DT-21 | 2: G-1-1, G-1-8 | 2: G-2-29, G-2-34 |
| DT-22 | 1: G-1-7 | 12: G-2-1, G-2-3, G-2-8, G-2-9, G-2-10, G-2-14, G-2-16, G-2-18, G-2-25, G-2-26, G-2-30, G-2-31 |
| DT-26 | 0 | 0 |
| DT-27 | 1: G-1-4 | 1: G-2-13 |
| DT-28 | 1: G-1-11 | 1: G-2-31 |
| DT-29 | 0 | 0 |
| DT-30 | 0 | 1: G-2-32 |
| DT-31 | 0 | 1: G-2-23 |

Findings with no type (act 3 restatements only): G-1-2, G-1-5, G-1-12, G-1-13, G-1-14, G-1-15; G-2-7, G-2-20. Counts
read from the frozen findings by `python -c` over `git show aeecd6f95b:...findings.csv`. No act-4 finding met a row
already carrying another class, so no row keeps a first class over a second.

## 7. Rows whose answer differs from their unit's listed rows, and why

- **note_model.h:275, :276** (`m_selectionStart`, `m_selectionEnd`): the blind pass named "the bounded-context
  callers" as `selectionStart()`'s and `selectionEnd()`'s consumers. Grep over `src/` and the batch tool finds tests
  only. The verdict is the same; the ABSENT G-1-3 is added.
- **note_model.h:279** (`m_boundaryReached`): legacy arm only by the trace (its reader is settled exempt), and
  CODE-WRONG by the act-4 finding G-1-4, where the blind pass's `extend()` row had NONE.
- **metricweights.h:128**: G-1-9 is added beside the definition's F-38 and F-17.
- **jointdecoder.h:48** (`NoteRec`'s multi-declarator line): no listed row covers this statement. It follows EventRec's
  like line (DUPLICATED, for the metric class), with DT-28 and DT-19 added.
- **sectionrecordadapter.h:106**: DT-8 and DT-6 are added beside F-33.
- **jointadapter.h:54, :60** (`load`, `loadEmbedded`): CODE-WRONG by act 4 (G-2-1, G-2-2), where the definitions had
  NONE.
- **jointadapter.h:106** (`m_tables`): DUPLICATED. The blind pass noted the producer's second copy in a consumers cell
  at `tables()` without a finding.
- **jointtables.h:100, :102, :106** (`t2`, `t3`, `t5`): no listed row covers these fields. They take their readers'
  disagreements (F-3-17, F-3-18, F-2-1 and F-3-2).
- **labelclass.h:72** (`m_inversion`): CODE-WRONG, as its accessor `inversion()` (F-2-13).
- **regiontonecollector.h:175** (`collectRegionTones`): CODE-WRONG by act 4 (G-2-23, G-2-37), where the definition had
  NONE.
- **analysistypes.h:543, :547, :551, :555**: UNCLEAR, as the blind pass gave `regionMetricWeight` (also copied and read
  by no decision), not CODE-WRONG F-1-29 as the struct's other fields. The committed neighbor these fields carry reaches
  no decision. CODE-WRONG then comes from DT-3 (G-2-36).
- **harmonicrhythm.h:130** (`fanout`): WRONG:measurement, verdict `-`, as the blind pass placed `RawFanoutSummary`'s
  fields (F-6-3).
- **sectionrecordadapter.h:77, :90**: ADD:L3 where the blind pass had CONFIRMED. These follow the second pass's
  H-9-18 and H-9-19, which the adjudication of 2026-12-18 (§4) accepted.
- **jointdecoder.h:151, :158, :164**: the act-4 findings G-2-15 and G-2-16 are added at :164 beside the definition's
  findings.

## 8. What would go to open-items rows (not written: rule 1)

1. **DT-23 is outside this run's type list.** DT-23 was widened to analysis code on 2026-12-18, but run 1's
   `catalog.csv` classes it NOT-APPLICABLE, so this run did not file it as a type. Its shape is met at the loaders' flags
   (G-2-2, G-2-5 name it). The third portion's second pass should class it afresh.
2. **A certifying word left unchecked.** `priorTerms`' comment calls its two parts "fitted features"
   (`jointadapter.h:75-76`). The declared-mode weight is exactly 1.0 in the selected vector (F-2-1). DT-2's widened
   signature asks for a check against the fit records, which this run did not open, so no finding was filed.
3. **DORMANT banners met but not filed again.** These banners describe units whose gap rows this run judged; each is
   already recorded:
   - `jointadapter.h:41` (F-3-1, attached at `jointadapter.h:71`; H-1-32);
   - `jointtables.h:44` (F-2-19 at `jointtables.h:81`; H-1-35);
   - `labelclass.h:39` (F-2-18 at `labelclass.h:45`; H-1-36);
   - `jointfactadapter.h:68` (DT-27's founding record).
4. **A void row cited.** The reason at `forwardoverride.h:139` cites the blind pass's row at `forwardoverride.h:140`.
   `gap_rows.py` (line 67) lists that row as a statement, not a declaration, and its verdict is void (the adjudication's
   §5).

## 9. The self-check (act 7), on the diff of the four tables. No table was changed.

1. **G-1-12** restates F-32 with its L2-S47 ground. `ap` and `dp` are computed by the joint fact adapter, an L1 unit,
   for which the ground is Ruling 49 beside S-39 alone; L2-S47 bears on the decoder that reads them. The wording was
   inherited, not re-derived.
2. **G-1-7** says neither skipped glyph is named for the soft pedal. That rests on the glyph names `keyboardPedalSost`
   and `keyboardPedalS`; SMuFL's description of `keyboardPedalS` was not opened. The finding stands on F-38.
3. **Ids from other tables in reasons.** Some reasons name findings and hits of other tables (F-3-16, H-4-8, H-4-1,
   F-1-29) that are not in this table's `finding` column. The rule ("a finding a row's reason names is also named in its
   finding column") is read as covering this table's findings, as the blind passes cited one another's.
4. **An unclear phrase.** `regiontonecollector.h:190`'s reason says "its one live-looking caller is the region
   analyzer". It means the only one of its two callers that is itself called; the region analyzer is legacy, as the same
   reason states.
5. **The void-row citation** of §8 item 4.

Principles: nothing was built and nothing measured. Every verdict cites the code it rests on. Wording is American
English; a Grep of the four tables for British forms found none. Every identifier was read at its declaration.
`DEFECT_TYPES.md` was read after act 1; no new problem type was met.

## 10. What did not happen

The run audited none of the 273 rows of later portions, regenerated none of the inventory's outputs and ran no build,
test or measurement. It changed no code or specification and wrote no open-items row and no decisions-register entry.
`STATUS.md` was not updated. It decided no class (each is a proposal) and certified nothing.
`tools/audit/claude_md_finer_archive.json` was not staged.
