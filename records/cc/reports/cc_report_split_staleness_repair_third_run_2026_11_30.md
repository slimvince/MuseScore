# CC report — the split-staleness repair, third run (2026-11-30)

Instruction: `records/cc/instructions/cc_instruction_split_staleness_repair_2026_11_30.md`, run as its §0A (the third
run) directs. Every value below was read at its object in this session; the command or tool that produced it is named
beside it. No value is copied from the instruction as a result. Scratchpad files named below are in this session's
scratchpad directory.

## 1. First checks (§1), and §2

- **Check 0, the banner.** Read with Read: the banner records the first check (handoff entry 1337), the check of the
  first correction (handoff entry 1340), and **the check of the second correction by the sitting whose handoff entry is
  1343, which is not 1342, naming `<N>` = 1343 for §0A item 2** and adding no file to that list. Holds.
- **Check 1, the start time.** `date -Iseconds` → `2026-11-30T13:26:00+01:00`.
- **Check 2, the tip.** Read: `.git/HEAD` = `ref: refs/heads/master`; `.git/refs/heads/master` and
  `.git/refs/remotes/origin/master` both `c445ee9d57df9a09d82a4194a02f206613fb7bef` (H1, §0A item 1). Holds.
- **Check 3, the pin.** **Declared departure (the instruction's own route): this file was read from the working tree
  before it was pinned.** `git hash-object -w records/cc/instructions/cc_instruction_split_staleness_repair_2026_11_30.md`
  → `57b38afbf8d2f972d491bddc3db18d197c9f8af0`.
- **Check 4, the guard baseline.** `git rev-parse c445ee9d…:tools/audit/guard_state.json` and
  `git hash-object tools/audit/guard_state.json` both → `e824dc013d84fb66f068673f1087f232a0bdc292`. Its `summary` →
  `failing_tools` (Grep, then Read lines 1640–1729) holds thirteen pairs, H4:
  `gen_phase3_gate_partition.py --check`, `gen_filing_convention_application.py --check`,
  `gen_artifact_inventory.py --check`, `gen_artifact_inventory_surface.py --check`,
  `gen_test_construction_evidence.py --check`, `gen_retirement_caller_check.py --check`,
  `decisions/apply_soft_discard.py --check`, `decisions/apply_residue_discard.py --check`,
  `gen_epoch_write_path.py --check`, `gen_recognizer_establishment_sort.py --check`,
  `decisions/gen_cluster_dispositions.py --verify`, `decisions/gen_home_classification.py --check`,
  `decisions/gen_phase1p_delegation_bar.py --check` (all under `tools/audit/`).
- **Check 5, the working tree.** `python tools/audit/changed_paths.py` → `changed_1.txt`, 415 records.
  - Tracked modifications: the ten artifacts of §0A item 5, the two tracked files of §0A item 2, and
    `tools/audit/claude_md_finer_archive.json`. `git hash-object` on each of the ten printed exactly the blob §0A item 5
    gives (`session_start_read_size.json` `ad93a121…`, `defense_share.json` `d87c3493…`, `per_session_reading.json`
    `e69373c6…`, `derivation_boot_pack.json` `24bcb81e…`, `true_half_reach.json` `e46c4d5b…`,
    `true_half_reach_rows.json` `4afc12cf…`, `specification_document_set.json` `0257fa8e…`,
    `l0_l1_outgoing_population.json` `91cf1d18…`, `evidence_pin_membership.json` `f6525901…`,
    `l3_outgoing_population.json` `2722bf97…`). `claude_md_finer_archive.json`: `git hash-object` →
    `1df4f20771b6782cbb965c293db4d445bc7ec892`, and `git ls-tree c445ee9d… -- …` shows the same blob, so it is not a
    modification. `cowork_rules_and_plan_in_force.md` → `cbdf1fa63b58f63dae8f35e5acb02716698ddb0e`; the instruction →
    `57b38afb…`. `period_stratum_split.json`, `guard_state.json`, `guard_classification.json` and
    `changed_paths_establishment.json` were not listed.
  - Untracked: the six handoff files of entries 1341, 1342 and 1343 (§0A item 2), and only the paths §1 check 5 lists
    as reported earlier and not landed (`Claude outputs/`, `Codex research inventory/`, the three
    `docs/research_papers/` paths, the two PDFs under `external resarch summary/`, `scratch_artifacts/…`,
    `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`, and the duplicate
    `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`). No untracked
    path outside those. Holds.
- **Check 6** is retired by §0A item 4 and was not run.
- **§2 item 2.** `C:\s\MS\CLAUDE.md` is loaded in this session's context as a project memory file.
- **§2 item 3.** PowerShell `Get-Item` (declared): `STATUS.md` 12041 bytes, 1795856653795; `DECISIONS.md` 120603,
  1794081137207; `tools/audit/nongating_apparatus_rows.json` 178066, 1788814584416. All three equal H2, so none was read.
- **§2 items 4 and 5.** `DEFECT_TYPES.md` read whole; the probe report's §3 and §4 read. §2 item 6 was not read (§0A
  item 4).

## 2. Act 1, the landing commit

- Immediately before staging: `.git/refs/heads/master` and `.git/refs/remotes/origin/master` both read `c445ee9d…`;
  `git hash-object` on the instruction → `57b38afb…`, equal to the pin.
- Staged by name: the six handoff files of entries 1341 to 1343 and the two tracked files. Subject:
  `record: handoff entries 1341 to 1343 and the second correction of the split-staleness repair instruction landed`.
- **Landing commit `7971142109e2cf76e76996f2a4d38d400c9d79e8`**, parent `c445ee9d…` (`git log -1 --format="%H %P %s"`
  on the explicit hash). Push output: `c445ee9d57..7971142109  master -> master`; `.git/refs/remotes/origin/master` read
  `7971142109e2cf76e76996f2a4d38d400c9d79e8`.
- `changed_paths.py --commit 7971142109…` → `landing_paths.txt`: six `A` (the handoff files) and two `M`
  (the instruction, `cowork_rules_and_plan_in_force.md`), 8 records. Exactly §0A item 2's paths.

## 3. Act 2

Act 2 was not run in this run; its commit is `1550468dc52b012515a8e0ae224da977a0f1eb35`.

## 4. Act 3, as §0A item 6

**6.1, `tools/audit/gen_period_stratum_split.py`** — artifact `tools/audit/period_stratum_split.json`.
Writing form: exit 0; first line `wrote C:\s\MS\tools\audit\period_stratum_split.json`; last line
`  P1 specification-bearing every cell agrees: True`. Checking form: exit 0; its one line
`OK: the period split re-derives byte-identically.` Blob before (`git rev-parse c445ee9d…:…`)
`d2c57a3de67532ab4e6e31aa05900da2db437b58`; after (`git hash-object`) `872565e4c1b06cd4339e320212883112c3cb716e`.

**6.2, `tools/audit/gen_per_session_reading.py`** — artifact `tools/audit/per_session_reading.json`.
Writing form: exit 0; first line `wrote tools/audit/per_session_reading.json`; last line
`  settled spans: 2 by hash, 3 by opening only, 3 not found`. Checking form: exit 0; first line
`the per-session reading measurement re-derives`; last line the same `settled spans` line. Blob at H1
`6184ff08142c297e58b30a0465b128e0b18f22fd`; at §1 check 5 `e69373c622b83f24082f017ff19aa292d56b81e1`; after
`eb93aa228040d2d3f3bafe5b42cf0520ff255b6c`.

**6.3, the nine checking forms**, each in its own call, every one **exit 0**; last lines (Read on each output):
1. `gen_session_start_read_size.py --check` — `  vs 594074e1e1: 296832 [whole-file practice] -> 229735 [ruled membership]  (-67097, -22.60%)  <- CROSSES A REGIME BOUNDARY` (first line `the session-start read measurement re-derives`).
2. `gen_defense_share.py --check` — `  and the ends are AUTHORED (cowork_defense_clause_ends_2026_09_08.md).` (first line `the defense-share measurement re-derives`; 23 clauses).
3. `gen_derivation_boot_pack.py --check` — `  scoring-model: FROZEN — 7 file(s) at their recorded blobs`. Its `FROZEN SOURCES:` lines, copied whole:
   ```
   FROZEN SOURCES: harmony-boundary: the withheld passage opening '**Founding instance:** on 2026-07-28 Cowork reasoned' left CLAUDE.md for its archive. NOT COMPARED; sets no exit code.
   FROZEN SOURCES: harmony-boundary: the withheld passage opening 'Founding instances of the gap:' left CLAUDE.md for its archive. NOT COMPARED; sets no exit code.
   FROZEN SOURCES: l2: the withheld passage opening '**Founding instance:** on 2026-07-28 Cowork reasoned' left CLAUDE.md for its archive. NOT COMPARED; sets no exit code.
   FROZEN SOURCES: l2: the withheld passage opening 'Founding instances of the gap:' left CLAUDE.md for its archive. NOT COMPARED; sets no exit code.
   FROZEN SOURCES: l2: the withheld passage opening 'The instance that produced the rule:' left CLAUDE.md for its archive. NOT COMPARED; sets no exit code.
   FROZEN SOURCES: 19 of 39 frozen pack file(s) would render at a different length from the sources as they stand today. NOT COMPARED; sets no exit code.
   ```
   The sixth line is the tool's standing frozen-drift line, followed by its 19 listed files; the first five are the
   five passage lines the instruction expects. The output then lists the five frozen subjects (harmony-boundary 7,
   l0-l1 10, l2 10, l3 10, scoring-model 7 files, each `FROZEN — … at their recorded blobs`).
4. `decisions/gen_true_half_reach.py --check` — `the R1 application re-derives from the files`.
5. `decisions/gen_true_half_reach_rows.py --check` — `the D-639 row application re-derives from the files`.
6. `gen_specification_document_set.py --check` — `  seed misses 5 of 25`.
7. `gen_l0_l1_outgoing_population.py --check` — `l0_l1_outgoing_population.json re-derives`.
8. `gen_evidence_pin_membership.py --check` — `    tools/audit/gen_decisions_filter.py                  PINNED — by the route the tool's own pin constant records`.
9. `gen_l3_outgoing_population.py --check` — `l3_outgoing_population.json re-derives`.
Their writing forms were not run.

**Line counts**, `git diff --numstat <git rev-parse c445ee9d…:artifact> <git hash-object -w artifact>`
(`numstat.txt`; `-w` wrote loose objects, declared), added / removed:
| artifact | before | after | added | removed |
|---|---|---|---|---|
| `period_stratum_split.json` | `d2c57a3d` | `872565e4` | 1 | 1 |
| `per_session_reading.json` | `6184ff08` | `eb93aa22` | 458 | 496 |
| `session_start_read_size.json` | `f6887dc3` | `ad93a121` | 24 | 24 |
| `defense_share.json` | `62a7dcd8` | `d87c3493` | 113 | 279 |
| `derivation_boot_pack.json` | `cd4a10cf` | `24bcb81e` | 6 | 11 |
| `decisions/true_half_reach.json` | `a2ec32ef` | `e46c4d5b` | 1 | 1 |
| `decisions/true_half_reach_rows.json` | `c86073bd` | `4afc12cf` | 1 | 1 |
| `specification_document_set.json` | `ea8e05b8` | `0257fa8e` | 5 | 5 |
| `l0_l1_outgoing_population.json` | `d4a7a548` | `91cf1d18` | 53 | 77 |
| `evidence_pin_membership.json` | `762ad27a` | `f6525901` | 20 | 1 |
| `l3_outgoing_population.json` | `b79f531c` | `2722bf97` | 29 | 53 |

The nine artifacts of item 3 are at their §0A item 5 blobs (the "after" column).

**Enumeration** (`changed_paths.py` → `changed_2.txt`, 408 records): tracked modifications are the ten artifacts,
`period_stratum_split.json`, and `claude_md_finer_archive.json` (allowed, §1 check 5); untracked paths are check 5's
list less the six landed. No path under `tools/audit/derivation_boot_pack/`; no change to `CLAUDE.md`,
`CLAUDE_ARCHIVE.md`, `STATUS.md`, `DECISIONS.md`, `src/`, `tools/corpus/` or `tools/robust_stop/`. Causes are not
diagnosed here.

## 5. Act 4

- **Item 1.** `gen_guard_state.py --check` (background; exit code read from the task output: `exit:1`). First line
  `STALE vs the run: guard_state.json does not re-derive`; last line
  `83 guard(s) run, 13 failing, 5 not run, 20 historical record(s)`. Counts in `guard_check.txt`: 70 `[PASS]`,
  13 `[FAIL]`, 5 `[NOT RUN]`, 20 `[HISTORICAL]`. The 13 `[FAIL]` lines, in printed order:
  `gen_phase3_gate_partition.py --check`, `gen_filing_convention_application.py --check`,
  `gen_artifact_inventory.py --check`, `gen_artifact_inventory_surface.py --check`,
  `gen_test_construction_evidence.py --check`, `gen_retirement_caller_check.py --check`,
  `decisions/apply_soft_discard.py --check`, `decisions/apply_residue_discard.py --check`,
  `gen_epoch_write_path.py --check`, `gen_recognizer_establishment_sort.py --check`,
  `decisions/gen_cluster_dispositions.py --verify`, `decisions/gen_home_classification.py --check`,
  `decisions/gen_phase1p_delegation_bar.py --check`. **H4: all thirteen `[FAIL]`, none `[PASS]`. H5 (§0A item 3): all
  eleven `[PASS]`** (`gen_true_half_reach.py`, `gen_true_half_reach_rows.py`, `gen_period_stratum_split.py`,
  `gen_specification_document_set.py`, `gen_l0_l1_outgoing_population.py`, `gen_evidence_pin_membership.py`,
  `gen_session_start_read_size.py`, `gen_defense_share.py`, `gen_per_session_reading.py`,
  `gen_derivation_boot_pack.py`, `gen_l3_outgoing_population.py`). No `[FAIL]` outside H4; no
  `STOP: derived candidate(s) with no authored invocation` line. `gen_claude_md_split_2026_11_29.py` printed `[NOT RUN]`.
- **Item 2.** `gen_guard_state.py` (background; `exit:0`); first line `wrote tools\audit\guard_state.json`. Its
  `summary` (Grep): `run` 83, `failing` 13, `not_run` 5; `failing_tools` is exactly the thirteen pairs item 1 printed
  `[FAIL]`. New blob `db6c7f54fd402a4520f90fe09c8cadd61fb34930`.
- **Item 3.** `gen_guard_classification.py` → exit 2, one line:
  `STOP: tool(s) in the guard-state population with no authored verdict: ['tools/audit/gen_l0_l1_outgoing_population.py', 'tools/audit/gen_l2_withheld_documents.py', 'tools/audit/gen_l3_outgoing_population.py', 'tools/audit/gen_per_session_reading.py', 'tools/audit/gen_withheld_family_reading.py']`.
  `git hash-object tools/audit/guard_classification.json` before and after: `b51995248cfa4d4be42ccce19d4ac5dd4db5ce55`,
  not modified, not staged.
- **Item 4.** `gen_guard_state.py --check` (background; `exit:0`); first line `the guard state re-derives`.
- **Item 5.** Staged by name: the ten artifacts, `period_stratum_split.json`, `guard_state.json`. Subject
  `regenerate: the audit artifacts the CLAUDE.md split left stale, and the guard state`. **Regeneration commit
  `9e2295d3030412ce30a7ca1ac35c8d45d22a481a`**, parent `7971142109…`. Push output
  `7971142109..9e2295d303  master -> master`; `.git/refs/remotes/origin/master` read `9e2295d3…`.
  `changed_paths.py --commit 9e2295d3…` → `regen_paths.txt`: exactly the twelve paths, each `M`.

## 6. Act 5

`changed_paths.py` → `changed_3.txt`, 397 records. The only tracked modification is `claude_md_finer_archive.json`;
`git hash-object` → `1df4f207…`, and `git ls-tree 9e2295d3… -- …` shows the same blob, so it differs only in line
endings, which §1 check 5 allows. `changed_paths_establishment.json` was not listed, so nothing was restored. The
untracked paths are §1 check 5's list less the six act 1 landed (396 + 1 = 397). Holds.

## 7. The self-check after the work (order (ii), all five items)

This run edited no tool and no governing document. What it put on disk is a landing of Cowork-written records, eleven
regenerated artifacts written by their own tools, and the guard state. The repair commit's diff was not re-read line by
line in this run: `git show --stat 1550468dc5` confirms its five files (`cowork_defense_clause_ends_2026_09_08.md` +7,
`gen_defense_share.py` 99 lines changed, `gen_derivation_boot_pack.py` 72, `gen_guard_classification.py` +7,
`gen_guard_state.py` +6). That commit was made and self-checked by the second run (declared below).
1. **Guiding principles.** #6: one path per concern. Every artifact was regenerated by its own tool, none
   hand-patched. #11/#15: every guard was run on the whole output surface, 83 of them. #16: each artifact's
   before and after blobs are recorded. #17(f): no hand-transcribed figure; every value is quoted from tool output.
   #19: the guard state now re-derives, and its thirteen failures are the pre-existing H4 set, unchanged. #12: nothing
   was deleted. No surprise appeared (#3/#13): every expected result appeared as the instruction predicted.
2. **Conventions.** The report uses American English. It introduces no new labels: H1 to H5, `<N>` and the act numbers
   are the instruction's own. The music-theory words (*key*, *note*, *score*, *measure*, *register*, *root*) are not
   used in a non-musical sense, except "the open-items register", which is not used here, and *instrument*, which does
   not appear.
3. **Every value cited to its object (D-431).** Each value carries its command or file beside it.
4. **The file-tools rule (D-253).** Working-tree content was read with Read and Grep. Shell use was limited to git
   object queries by explicit hash, `git hash-object`, `changed_paths.py`, the tools the instruction orders, `git add`,
   `commit` and `push`. One shell read of scratchpad files (`wc` and `tail`) was refused by the guard and redone with
   Read (declared below).
5. **Uncertainty (#24).** This report makes no comparison between measured figures that would need a sampling bound.
   Every check here is byte-identity or exit-code identity, with no sampling.

`DEFECT_TYPES.md`: DT-11 is avoided, because no figure was hand-entered from memory; every number was copied from
output read in this session. DT-18 is avoided: after each commit, `changed_paths.py` showed the working tree in sync
with the commit (no staged leftovers). DT-26: act 3's enumeration covered the whole working tree, not a scoped file
set. No violation found.

## 8. Departures from the instruction, declared

1. The instruction was read before it was pinned (check 3's own declared route).
2. `git hash-object -w` wrote loose objects for the eleven artifacts (§0A item 6, declared there).
3. One combined Bash call using `wc` and `tail` on the scratchpad outputs was refused by the repository's shell guard.
   Each output was then read with Read. Nothing ran in that refused call.
4. The guard runner's three runs were run in the background (§2 item 7 permits this); exit codes were read from the
   background task output files.
5. Parents of the new commits were read with `git log -1 --format=... <explicit hash>`, an object query by hash.
6. The repair commit's diff was confirmed by `git show --stat` only, not re-read whole, because act 2 was not run in
   this run.
7. The commit messages carry a `Co-Authored-By` trailer after the exact subject line.

## 9. No recommendation

No recommendation is written anywhere: not in this report and not in any commit message.

## 10. The time

Start (§1 check 1): `2026-11-30T13:26:00+01:00`. Before writing this report (`date -Iseconds`):
`2026-11-30T13:54:28+01:00`. Difference: 28 minutes 28 seconds.
