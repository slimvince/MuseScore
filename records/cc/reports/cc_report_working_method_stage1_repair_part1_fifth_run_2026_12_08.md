# CC report — the working method's stage 1, repair part 1, fifth run: COMPLETED

> Run 2026-12-08 by Claude Code (`claude-opus-5-5`), executing
> `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fifth_run_2026_12_08.md`.
> **Algorithm: none.** Nothing here changes the analysis.
>
> **What happened.**
> - Every act ran, and every step gave the result the dispatches predict, including the corrected step n.
> - The baseline (Q-B1) was byte-identical to the first run's Q-B1.
> - Every difference between Q-B1 and the trial run (Q-B2) was one of the five allowed.
> - The end-state run (Q-B3) was byte-identical to Q-B2.
>
> **Commits:** V1 to V5 and this report. `CLAUDE.md` and the standing file were not swapped.

## 1. First checks

- **Start time:** 2026-12-08T18:07:13+01:00.
- **The tip:** `.git/HEAD` read `ref: refs/heads/master`. `refs/heads/master` and `refs/remotes/origin/master` both
  read `c9c6cd1b0c498107140ed91abbc277adda4299ac`, as required.
- **Pin of this dispatch:** `11fb4543885812dd08d160a4395c9a3ae4c57010`.
- **Session-start read.** All three files are unchanged since the start commit, so none was read. Each command ran in
  its own call:

  | File | Blob at start commit = working tree | Blob size | Lines ending in CR | Sum | Expected |
  |---|---|---|---|---|---|
  | `STATUS.md` | `ff151de4e3ada8c213dc080e794438a093c357c1` | 12,041 | 0 | 12,041 | 12,041 |
  | `DECISIONS.md` | `262c97c150468dd674368ff5b53ebc98ac5762d0` | 119,831 | 772 | 120,603 | 120,603 |
  | `tools/audit/nongating_apparatus_rows.json` | `f398a27c8c380a1914e74898a9d627b75380a2ed` | 175,758 | 2,651 | 178,409 | 178,409 |

- **Working tree:** `changed_paths.py` listed **399 records**, as expected.
  - Under `records/`, the only entries were:
    - `progress.md` (modified);
    - this dispatch (untracked);
    - the `…_stretch_9_2026_11_24-1.md` instruction (untracked, not landed).
  - The only tracked modification under `tools/` was the permitted archive file. It was at `1df4f20771…` in both the
    working tree and the start commit.
  - No entry was in the STOP class.
  - Apart from the two Cowork files, the listing is the same as the fourth run's report §7.
- **The hash table.** Each of the twenty-two paths in §2 check 6 was hashed in its own call.
  - `progress.md` gave `712fe5323acde6f066b6f0c4694fac1b3498033b` (there is no expected value for it).
  - The other twenty-one each gave the blob the table states.
- **The six act-4 tools** were at their "Before" blobs, each hashed in its own call.
- **The ten Grep counts** (lines ending in a carriage return, before any act). Each was 0:
  - `backbone_decisions.json`, `claude_md_rule_triage.json`, `specification_document_set.json`;
  - `rulings_sort_classification.json`, `evidence_pin_membership.json`, `session_start_read_size.json`;
  - `defense_share.json`, `derivation_boot_pack.json`, `period_stratum_split.json`, `guard_state.json`.

## 2. Commits

| Name | Commit | `--stat` |
|---|---|---|
| V1 | `660b7bfd4aad156d88e14b58c31ce08de3d24c8a` | this dispatch added, 178 lines; `records/cowork/progress.md` modified, 80 lines changed; 2 files, 220 insertions, 38 deletions |
| V2 | `f9679a8747571cbadbca3588a5b0718c0e174950` | `DECISIONS.md` 166; `decisions/group_A.md` 4, `group_C.md` 30, `group_D.md` 2, `group_G.md` 2, `group_K.md` 30, `group_L.md` 2, `group_Q.md` 2, `group_S.md` 58, `group_T.md` 36; `tools/audit/decisions/backbone_decisions.json` 166; `tools/audit/defense_share.json` 4; `tools/audit/session_start_read_size.json` 16; 13 files, 259 insertions, 259 deletions |
| V3 | `3421df18ef8d710353f78e21be1e37a7e04179bc` | `ratification_surfaces/cowork_rulings_sort_surface_2026_08_16.md` 30; `claude_md_rule_triage.json` 168; `claude_md_rule_triage.py` 14; `decisions/gen_retired_subject_moves.py` 2; `decisions/gen_true_half_reach.py` 2; `derivation_boot_pack.json` 61; `gen_derivation_boot_pack.py` 6; `gen_phase3_gate_partition.py` 13; `gen_specification_document_set.py` 11; `local_patches_check.py` 2; `period_stratum_split.json` 2; `rulings_sort_classification.json` 254; `specification_document_set.json` 10; 13 files, 299 insertions, 276 deletions |
| V4 | `1147932b847c134777c3445d7161eae0acddfe08` | `tools/audit/evidence_pin_membership.json`; 1 file, 2 insertions, 1 deletion |
| V5 | `53eebb6fd025097bc3aad56e069181f2d4c13932` | `tools/audit/guard_state.json`; 1 file, 9 insertions, 151 deletions (the committed blob is `9c52cbb6…`, the Q-B2 = Q-B3 state) |
| report | this file | this file only |

Each commit was checked in the same way:
- Before committing, `changed_paths.py --staged` listed exactly the commit's paths: 2 for V1, 13 for V2, 13 for V3,
  1 for V4.
- Each push was verified: `refs/heads/master` and `refs/remotes/origin/master` both held the new commit.
- Each `git show --stat` listed exactly the commit's paths.

Record counts:
- After V1, `changed_paths.py` listed **397 records**, and the only tracked modification was the archive file.
- After V4, it again listed 397 records with only the archive file modified.

## 3. Act 2 — the baseline (Q-B1)

`gen_guard_state.py` exited 0 and reported 78 guards run, 14 failing, 5 not run and 25 historical records. The
`guard_state.json` it wrote hashes to **`a3826f08aff1c5e9c745551fbb5ac3e6cd75c60c`**. That is byte-identical to the
first run's Q-B1. A scratchpad comparison, run by run, printed `runs a 78 runs b 78 differences 0`. **No run differs.**
In particular, `gen_period_stratum_split.py --check` passes.

`guard_state.json` was then restored under rule 7: `git cat-file -p HEAD:… >`, then `git add`. Both exited 0. Its Grep
count was 0, and `changed_paths.py` listed 397 records with only the archive file modified.

The scratchpad files were written as follows:
- **Exactly as the dispatches give them:** `rehome.py`, `shape_check.py`, `value_check.py`, the three expected-value
  files and `boot_n_check.py`.
- **Two helpers of my own:**
  - `cmp_step.py` compares one step's exit code and merged output with Q-B1's record of the same tool and arguments.
  - `cmp_guard.py` compares two guard records run by run.

## 4. Act 3 — the re-home, the register and the session-start measurements

1. **The re-home** exited 0.
   - First line: `moved 83 zero ['D-195', 'D-249', 'D-546', 'D-639'] multi []`.
   - Second line: `blob c0b0c9844c2b9b6bb64ca12b377d81cd37e7185f`.
   - The 83 lines after them were compared with the probe report's §4 table by a scratchpad script, which printed
     `probe rows 83 rehome rows 83 equal True`.
   - `git hash-object` on the backbone printed `c0b0c984…`.
2. The old register (`DECISIONS.md` and the twenty `decisions/group_*.md` files) was copied from `c9c6cd1b0c`.
3. **The register regeneration** printed `wrote 20 files: DECISIONS.md (the index, 772 lines) + 19 group files under
   decisions/ (477 decisions)` and exited 0. The tracked modifications were then:
   - the backbone;
   - `DECISIONS.md`;
   - the group files A, C, D, G, K, L, Q, S and T;
   - the archive file.
4. **The shape checks** each exited 0. The last lines were:
   - `DECISIONS.md`: `differing lines 83 bad 0`;
   - groups A 2, C 15, D 1, G 1, K 15, L 1, Q 1, S 29 and T 18 differing lines, each with `bad 0`.

   `gen_decisions_register.py --check` exited 0 and printed `the register matches the data (20 files: the index + 19
   group files)`.
5. `git hash-object DECISIONS.md` printed **`f12b0e2d209ad80da26d715209682f1b80897a56`**, as predicted.
6. The start artifacts were copied from `c9c6cd1b0c`.
7. Steps a to f:

   | Step | Result |
   |---|---|
   | a | exit 0; first line `wrote tools/audit/session_start_read_size.json`; it prints `total at the tree 231825` |
   | b | exit 0; `differences 8 expected 8 bad 0` |
   | c | exit 0 |
   | d | exit 0; first line `wrote tools/audit/defense_share.json`; it prints `of the whole session-start read (231825): 2.89%` |
   | e | exit 0; `differences 2 expected 2 bad 0` |
   | f | exit 0 |

## 5. Act 4 — the two edit lists and steps a to s

**The first edit list.** Exit 0, outcome `applied`, checks C1 to C4 all true, 13 edits, none combined. Each "After"
blob was also confirmed by `git hash-object` in its own call:

| File | Before | After |
|---|---|---|
| `tools/audit/claude_md_rule_triage.py` | `6ab8a132…` (62,918 bytes) | `d035fc5490a71c68453a6ea0e51e4c7efef6aaa4` (63,591) |
| `tools/audit/decisions/gen_retired_subject_moves.py` | `5cd88044…` (18,697) | `83d0256188ab262e89eb160552a59c95870b686c` (18,714) |
| `tools/audit/local_patches_check.py` | `e0e31d6e…` (17,465) | `08799feeb0ba873ddd97c31833807e4f9cbbebe7` (17,489) |
| `tools/audit/decisions/gen_true_half_reach.py` | `ffc126d9…` (13,819) | `95b235f56b83fe439e9d804f5e7f523ba7f6144b` (13,841) |
| `tools/audit/gen_specification_document_set.py` | `9c03a652…` (70,263) | `fa2722e36da136b2eca70714c8e80130fa4a2c37` (70,343) |
| `tools/audit/gen_phase3_gate_partition.py` | `e4bb04a7…` (60,459) | `f4a05095d97642e2c4942ebde2d5996d3c95a5b8` (60,976) |

The edits landed at these lines: 1 at 647, 2 at 639, 3 at 704, 4 at 250, 5 at 61, 6 at 42, 7 at 110, 8 at 128, 9 at
824, 10 at 72, 11 at 85, 12 at 546 and 13 at 553.

**The second edit list.** Exit 0, outcome `applied`, checks C1 to C4 all true, 1 edit, at line 4704.
`tools/audit/gen_derivation_boot_pack.py` went from `1d10efa5…` (694,889 bytes) to
**`54a3c16922ee9bf3741f482e3b27504858af6c0b`** (695,407 bytes), confirmed by `git hash-object`.

**Step 2.** The start versions of six files were copied from `c9c6cd1b0c`:
- `claude_md_rule_triage.json`;
- `specification_document_set.json`;
- `rulings_sort_classification.json`;
- the rulings-sort surface;
- `derivation_boot_pack.json`;
- `period_stratum_split.json`.

`spec_pairs.txt` was written with its five lines. `boot_pairs.txt` was written by a scratchpad script: the whole of
`rehome_out.txt`, then the line `m CLAUDE.md docs/rules/`.

**Steps a to s.** In steps e, f, j and p, "equal to Q-B1" means `cmp_step.py` found the exit code and the output lines
equal to Q-B1's recorded run for the same tool and arguments.

| Step | Result |
|---|---|
| a | exit 0; `wrote tools\audit\claude_md_rule_triage.json: 87 rules` |
| b | exit 0; `text change at ['population_derivation']`; `differences 84 moves 83 text changes 1 bad 0` |
| c | exit 0 |
| d | exit 0; `retired_subject_moves.json` is `d8f0f11c…` in both the working tree and the start commit |
| e | both runs exit 0, each equal to Q-B1 (4 lines, and 1 line) |
| f | both runs exit 0, each equal to Q-B1 |
| g | exit 0; `wrote tools\audit\specification_document_set.json` |
| h | exit 0; `differences 5 moves 5 text changes 0 bad 0` |
| i | exit 0 |
| j | exit 1, equal to Q-B1 |
| k | exit 0; `wrote …rulings_sort_classification.json` and `wrote …cowork_rulings_sort_surface_2026_08_16.md` |
| l | JSON: exit 0, `differences 127 moves 127 text changes 0 bad 0`; surface: exit 0, `differing lines 15 bad 0` |
| m | exit 0 |
| n | see below: **passed** |
| o | exit 0; `text change at ['subjects', 'l2', 'the_candidate_criterion', 'the_home_documents']`; `differences 31 moves 30 text changes 1 bad 0` |
| p | exit 0; equal to Q-B1 (34 lines) |
| q | exit 0; `wrote C:\s\MS\tools\audit\period_stratum_split.json` |
| r | exit 0; `differences 1 expected 1 bad 0` |
| s | exit 0; `OK: the period split re-derives byte-identically.` |

**Step n, as this dispatch replaces it.**
1. `python tools/audit/gen_derivation_boot_pack.py` exited 0.
2. `boot_n_check.py` exited 0 and printed:

   ```
   notices in Q-B1 7 same seven True same order True
   next line 'wrote tools\\audit\\derivation_boot_pack.json' is the wrote line True
   ```

   The seven notices came in **the same order** as Q-B1's.
3. The output was read in full. Lines 1 to 7 are the seven `FROZEN SOURCES:` notices, and line 8 is the `wrote` line.
   The per-subject lines after it are:

   ```
     harmony-boundary: design-intent 244 · candidates 75 · IN 16 / OUT 59 / UNPLACED 0
       withheld 33 (16 authored + 17 derived) · documents 1 · passages 2 · leaks 3
       rendered: 208 design-intent entries, 25 defect-type rows, 7 files
     l0-l1: design-intent 244 · candidates 0 · IN 0 / OUT 0 / UNPLACED 0
       withheld 0 (0 authored + 0 derived) · documents 0 · passages 0 · leaks 3
       rendered: 241 design-intent entries, 25 defect-type rows, 10 files
     l2: design-intent 244 · candidates 244 · IN 111 / OUT 133 / UNPLACED 0
       withheld 113 (111 authored + 2 derived) · documents 21 · passages 6 · leaks 2
       rendered: 129 design-intent entries, 25 defect-type rows, 10 files
     l3: design-intent 244 · candidates 244 · IN 22 / OUT 222 / UNPLACED 0
       withheld 23 (22 authored + 1 derived) · documents 5 · passages 0 · leaks 3
       rendered: 218 design-intent entries, 25 defect-type rows, 10 files
     scoring-model: design-intent 244 · candidates 0 · IN 0 / OUT 0 / UNPLACED 0
       withheld 0 (0 authored + 0 derived) · documents 0 · passages 0 · leaks 3
       rendered: 241 design-intent entries, 25 defect-type rows, 7 files
   ```

4. `changed_paths.py` listed 422 records. No file under `tools/audit/derivation_boot_pack/` was modified or added. The
   tracked modifications were exactly the files acts 3 and 4 had changed, plus the archive file.

## 6. Act 5 — the evidence pin

The start version was copied from `c9c6cd1b0c`. `gen_evidence_pin_membership.py` exited 0 and printed:
- `generated ratification documents 7; ruling records read 340`;
- `members 8 — pinned 6, UNRESOLVED 0`.

A scratchpad comparison of the old and new artifact found exactly two differences:
- `counts` → `ruling_records_read` went from 339 to 340;
- the `ruling_records_read` list gained exactly
  `records/cowork/rulings/cowork_rulings_2026_12_08_check_sort_sitting.md` and lost nothing.

Nothing was added under `named_in_a_ruling_record_but_not_generated`. `gen_evidence_pin_membership.py --check` exited 0.

## 7. Act 6 — the trial run (Q-B2), and act 7's end-state run (Q-B3)

**Q-B2.** `gen_guard_state.py` exited 0. The `guard_state.json` it wrote hashes to `9c52cbb606fc95318f8fd172bbe9a779772b8d98`.
It was restored under rule 7: both calls exited 0, the Grep count was 0, and the file was no longer listed.

**Q-B1 against Q-B2, run by run** (`cmp_guard.py`). 78 runs in each, and eight differing fields, all within the five
allowed differences:

1. **`gen_evidence_pin_membership.py --check`:** exit code 1 → 0, verdict FAIL → PASS. The stdout changed from the
   one-line `STALE vs the derivation…` to `the evidence pin's class membership re-derives` and the membership listing.
   This is allowed difference 1.
2. **`decisions/gen_cluster_dispositions.py --verify`:** FAIL in both runs, exit code and verdict unchanged.
   - In stdout, `cited line numbers correct: 393/467` became `464/467`.
   - 71 `LINE DRIFT … cited CLAUDE.md:…` lines were removed (35 + 20 + 16 in three hunks), and no line was added.
   - This is allowed difference 2.
3. **`decisions/reaim_home_anchors.py --check`:** PASS in both runs.
   - In stdout, the same 71 entries' `CLAUDE.md` drift lines were removed, and `anchors drifted: 74` became
     `anchors drifted: 3`. No other line was added.
   - This is allowed difference 3.
4. **`gen_session_start_read_size.py --check`:** PASS in both runs. stdout differs in exactly four lines:
   - the `DECISIONS.md` member line, `118132` → `119982`;
   - `total at the tree 229975` → `231825`;
   - the `vs 1760d9a4a8` line, `-> 231825` and `(-135296, -36.85%)`;
   - the `vs 594074e1e1` line, `-> 231825` and `(-65007, -21.90%)`.

   This is allowed difference 4.
5. **`gen_defense_share.py --check`:** PASS in both runs. stdout differs in exactly one line:
   `of the whole session-start read (229975): 2.91%` → `(231825): 2.89%`. This is allowed difference 5.

The record's `summary` also changed: passing 64 → 65 and failing 14 → 13, and the evidence pin left `failing_tools`.
This is not a run. It follows directly from difference 1.

`gen_period_stratum_split.py --check` and `gen_derivation_boot_pack.py --check` were **equal** in both runs.
`the_population` → `unclassified_candidates` was equal. **No other run differed** in exit code, verdict, stdout or
stderr.

**Q-B3**, after V2 to V4, with only the archive file modified:
- `gen_guard_state.py` exited 0. Its `guard_state.json` hashes to `9c52cbb6…`, **byte-identical to Q-B2**.
- `cmp_guard.py` printed `runs a 78 runs b 78 differences 0`.
- It was therefore committed as V5, and `HEAD:tools/audit/guard_state.json` is `9c52cbb6…`.

## 8. Self-check

I re-read the diff of every tool changed (`git diff c9c6cd1b0c 53eebb6fd0` over the seven tools) against
`docs/rules/self_check.md`.

- **The diff on disk is exactly the 14 edits of the two edit lists, and nothing else:**
  - `claude_md_rule_triage.py` gains `is_governing_rules_home` and uses it for its population and its
    `population_derivation` text.
  - `gen_retired_subject_moves.py` imports that predicate.
  - `local_patches_check.py` reads `docs/rules/local_patches.md`.
  - `gen_true_half_reach.py` reads `docs/rules/conventions.md`.
  - `gen_specification_document_set.py` locates and cites its five deciding clauses in
    `docs/rules/decisions_register.md`.
  - `gen_phase3_gate_partition.py` looks for its two quotes at `docs/rules/conventions.md` lines 207 and 212.
  - `gen_derivation_boot_pack.py` adds `docs/rules/` to the L2 home-documents term.
- **No tool's printing was changed.** No specification, analysis code, `CLAUDE.md` or standing file was touched.
- **`tools/audit/claude_md_finer_archive.json` was never staged.**
- **One known leftover, unchanged by this run:** the variables `CLAUDE_MD` and `CLAUDE` in three tools now name
  `docs/rules/` files. The first run's report §9 noted this, and the second dispatch §4 leaves it for later. It changes
  no result.

**Deviations in form.** None changes a value.
- The twenty `decisions/group_*.md` copies (act 3 step 2) were made in one shell loop.
- The six start-artifact copies (act 4 step 2) were also made in one shell loop.
- Rule 8 governs only the §2 `git hash-object` and `git rev-parse` calls, and those were each run in their own call.
- Every `changed_paths.py` listing went to a scratchpad file read with the Read tool.

No new issue was found that needs an `OPEN_ITEMS.md` row.
