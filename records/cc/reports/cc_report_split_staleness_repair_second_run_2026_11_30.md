# CC report — the split-staleness repair, second run: STOPPED at act 4 item 1

**Instruction:** `records/cc/instructions/cc_instruction_split_staleness_repair_2026_11_30.md`, as corrected by the
sitting whose handoff entry is 1339 and checked by the sitting whose handoff entry is 1340.
**Outcome:** the run reached act 4 item 1 and STOPPED there (§5, "a guard outside H4 fails"). Acts 1 to 3 completed;
the landing commit and the repair commit are pushed. The ten artifacts act 3 regenerated stand modified on disk and
are NOT committed. Act 4 items 2 to 5, act 5 and act 6's ordinary form were not run. Nothing committed was restored.

## 1. First checks (§1) and §2 item 3

- **Check 0, the banner.** It records the check by the sitting whose handoff entry is 1337, and the check of the
  correction of 2026-11-30 by the sitting whose handoff entry is 1340, naming H3's `<N>` = 1340 (Read, the
  instruction's lines 10–12 and 65–68). Holds.
- **Check 1, start time.** `date -Iseconds` printed `2026-11-30T12:35:51+01:00`.
- **Check 2, the tip** (Read): `.git/HEAD` = `ref: refs/heads/master`; `.git/refs/heads/master` and
  `.git/refs/remotes/origin/master` both `a7f276bfeaed4a016559d6abc7662f5dd2552ab6` = H1. Holds.
- **Check 3, the pin, declared departure route.** This file was read from the working tree (the session's first tool
  call) before it was pinned. `git hash-object -w` on it printed `ab79b8f069d06787451de88b214f058da3c92564`.
- **Check 4, the guard baseline.** `git rev-parse a7f276bf…:tools/audit/guard_state.json` and
  `git hash-object tools/audit/guard_state.json` both printed `e824dc013d84fb66f068673f1087f232a0bdc292`. Its
  `summary` (Read, lines 1644–1730) → `failing_tools`, the thirteen H4 pairs: `gen_phase3_gate_partition.py --check`,
  `gen_filing_convention_application.py --check`, `gen_artifact_inventory.py --check`,
  `gen_artifact_inventory_surface.py --check`, `gen_test_construction_evidence.py --check`,
  `gen_retirement_caller_check.py --check`, `decisions/apply_soft_discard.py --check`,
  `decisions/apply_residue_discard.py --check`, `gen_epoch_write_path.py --check`,
  `gen_recognizer_establishment_sort.py --check`, `decisions/gen_cluster_dispositions.py --verify`,
  `decisions/gen_home_classification.py --check`, `decisions/gen_phase1p_delegation_bar.py --check` (all under
  `tools/audit/`).
- **Check 5, the working tree** (`python tools/audit/changed_paths.py` to the scratchpad, read with Read): 411 path
  records. Tracked modifications: `records/cowork/handoff/cowork_rules_and_plan_in_force.md` (H3's) and
  `tools/audit/claude_md_finer_archive.json`, whose `git hash-object` printed
  `1df4f20771b6782cbb965c293db4d445bc7ec892` and whose `git ls-tree a7f276bf… --` showed the same blob, so it is not a
  modification. No other tracked modification. Untracked: the twelve handoff files for entries 1335 to 1340 with
  their logs, this instruction, and only the paths §1 check 5 expects (`scratch_artifacts/…`, `Claude outputs/`,
  `Codex research inventory/`, the three `docs/research_papers/` paths, the two PDFs under
  `external resarch summary/`, `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`, and the duplicate
  `…stretch_9_2026_11_24-1.md`). No untracked path outside those; no STOP. Recorded set of tracked modifications:
  the one H3 names.
- **Check 6.** (a) `git grep … a7f276bf… -- tools` exit 0, exactly five lines (Read): the three expected import lines
  at `gen_l2_outgoing_population.py:88`, `gen_l2_withheld_documents.py:69`, `gen_withheld_family_reading.py:39`,
  and the two non-import mentions at `gen_l2_outgoing_population.py:790` and `l2_outgoing_population.json:10`,
  character for character as the instruction gives them. (b) exit 0, exactly three lines, all in
  `gen_l2_withheld_documents.py`, at lines 30, 173 and 249, as expected. Holds.
- **§2 item 2.** `C:\s\MS\CLAUDE.md` is loaded as a project memory file.
- **§2 item 3** (PowerShell `Get-Item`, declared): `STATUS.md` 12041 bytes, 1795856653795; `DECISIONS.md` 120603,
  1794081137207; `tools/audit/nongating_apparatus_rows.json` 178066, 1788814584416. All three equal H2; none was read.
- **Immediately before staging act 1:** the tip re-read at `.git/HEAD` and both references (H1, unchanged); the
  instruction re-hashed `ab79b8f069d06787451de88b214f058da3c92564`, equal to check 3.

## 2. Act 1, the landing commit

`95c478e3bda749a0ba5a1d860b041750a74c7f6c` (read at `.git/refs/heads/master`; `git cat-file -p` shows parent
`a7f276bf…` and subject `record: handoff entries 1335 to 1340 and the split-staleness repair instruction landed`).
`.git/refs/remotes/origin/master` read the same hash after the push. `changed_paths.py --commit` listed 14 records:
the instruction and the twelve handoff files, each `A`, and `cowork_rules_and_plan_in_force.md` `M` (its
`git hash-object` before staging: `a58f2d3ed7dee7498f63e10b43d55e3cbf7b0d83`).

## 3. Act 2, the authored edits and the repair commit

- **E1** (`tools/audit/gen_defense_share.py`). E1.1: old text found once, replaced as written. E1.2: the eleven
  anchors were Grepped first, each found once (lines 160–226 then), and the eleven rows removed. E1.3: the anchor
  replaced and the comment inserted above `END_ANCHORS`. E1.4 (a) to (e): each old text found once and replaced or
  removed as written ((b) and (c) were made in one Edit, whose old text spanned both). **E1.4 (f)** Grep for
  `KNOWN_MISS|miss_line|miss_span`: line 66 (module docstring) and lines 231–232 (the new comment) only. E1.5 (a) to
  (d) found once and replaced. **E1.5 (e)** Grep: lines 255–257 only, all inside the comment (a) adds.
- **E2** (`tools/audit/gen_derivation_boot_pack.py`): E2.1 inserted after `withhold_passage`, before the extras
  comment; E2.2, E2.3, E2.4 and E2.5 each found once and replaced as written. (`subject` is `build_subject`'s
  parameter; `FROZEN` is module-level, line 369.)
- **E3** (`tools/audit/gen_guard_state.py`), **E4** (`tools/audit/gen_guard_classification.py`), **E5**
  (`cowork_defense_clause_ends_2026_09_08.md`): each old text found once; additions made as written.
- **The classification check:** `python tools/audit/gen_guard_classification.py --check`, **exit 2**, one line,
  exactly the expected one:
  `STOP: tool(s) in the guard-state population with no authored verdict: ['tools/audit/gen_l0_l1_outgoing_population.py', 'tools/audit/gen_l2_withheld_documents.py', 'tools/audit/gen_l3_outgoing_population.py', 'tools/audit/gen_per_session_reading.py', 'tools/audit/gen_withheld_family_reading.py']`
- **Enumeration after the edits:** the five edited files plus `claude_md_finer_archive.json` (blob equal to H1, as at
  check 5). Holds.
- `git diff --numstat 95c478e3… <staged tree b8b58c29…>`: `cowork_defense_clause_ends_2026_09_08.md` 7/0,
  `gen_defense_share.py` 45/54, `gen_derivation_boot_pack.py` 68/4, `gen_guard_classification.py` 7/0,
  `gen_guard_state.py` 6/0.
- **The repair commit:** `1550468dc52b012515a8e0ae224da977a0f1eb35`, subject `repair: three audit tools, the guard
  runner and its classification re-authored after the CLAUDE.md split`; `.git/refs/remotes/origin/master` read the
  same hash after the push; `changed_paths.py --commit` listed exactly the five files, each `M`.

## 4. Act 3, the writing runs

All twenty runs exited 0 (one Bash loop, each run's output to its own scratchpad file; exit codes as printed). Last
lines from the scratchpad files. Blob before = `git rev-parse a7f276bf…:<artifact>`; after = `git hash-object`.

| # | tool | write / check exit | last line, write · check | artifact | before → after |
|---|---|---|---|---|---|
| 1 | `gen_session_start_read_size.py` | 0 / 0 | both: `vs 594074e1e1: 296832 [whole-file practice] -> 229735 [ruled membership]  (-67097, -22.60%)  <- CROSSES A REGIME BOUNDARY` | `session_start_read_size.json` | `f6887dc3…` → `ad93a121…` |
| 2 | `gen_defense_share.py` | 0 / 0 | both: `and the ends are AUTHORED (cowork_defense_clause_ends_2026_09_08.md).` | `defense_share.json` | `62a7dcd8…` → `d87c3493…` |
| 3 | `gen_per_session_reading.py` | 0 / 0 | both: `settled spans: 2 by hash, 3 by opening only, 3 not found` | `per_session_reading.json` | `6184ff08…` → `e69373c6…` |
| 4 | `gen_derivation_boot_pack.py` | 0 / 0 | `rendered: 241 design-intent entries, 25 defect-type rows, 7 files` · `scoring-model: FROZEN — 7 file(s) at their recorded blobs` | `derivation_boot_pack.json` | `cd4a10cf…` → `24bcb81e…` |
| 5 | `decisions/gen_true_half_reach.py` | 0 / 0 | `fallback reached: False` · `the R1 application re-derives from the files` | `decisions/true_half_reach.json` | `a2ec32ef…` → `e46c4d5b…` |
| 6 | `decisions/gen_true_half_reach_rows.py` | 0 / 0 | `decided by a worked example: 2; by the fallback: 15` · `the D-639 row application re-derives from the files` | `decisions/true_half_reach_rows.json` | `c86073bd…` → `4afc12cf…` |
| 7 | `gen_specification_document_set.py` | 0 / 0 | both: `seed misses 5 of 25` | `specification_document_set.json` | `ea8e05b8…` → `0257fa8e…` |
| 8 | `gen_l0_l1_outgoing_population.py` | 0 / 0 | `wrote c:\s\MS\tools\audit\l0_l1_outgoing_population.json` · `l0_l1_outgoing_population.json re-derives` | `l0_l1_outgoing_population.json` | `d4a7a548…` → `91cf1d18…` |
| 9 | `gen_evidence_pin_membership.py` | 0 / 0 | both: `tools/audit/gen_decisions_filter.py  PINNED — by the route the tool's own pin constant records` | `evidence_pin_membership.json` | `762ad27a…` → `f6525901…` |
| 10 | `gen_l3_outgoing_population.py` | 0 / 0 | `wrote c:\s\MS\tools\audit\l3_outgoing_population.json` · `l3_outgoing_population.json re-derives` | `l3_outgoing_population.json` | `b79f531c…` → `2722bf97…` |

(All paths under `tools/audit/`.) Tool 2's check printed `TOTAL 6695 character(s) in 23 clause(s), at the AUTHORED
ends` and one marker row matching 23.

**The boot-pack tool's `FROZEN SOURCES:` lines, identical in both outputs before its other lines** (Read):
```
FROZEN SOURCES: harmony-boundary: the withheld passage opening '**Founding instance:** on 2026-07-28 Cowork reasoned' left CLAUDE.md for its archive. NOT COMPARED; sets no exit code.
FROZEN SOURCES: harmony-boundary: the withheld passage opening 'Founding instances of the gap:' left CLAUDE.md for its archive. NOT COMPARED; sets no exit code.
FROZEN SOURCES: l2: the withheld passage opening '**Founding instance:** on 2026-07-28 Cowork reasoned' left CLAUDE.md for its archive. NOT COMPARED; sets no exit code.
FROZEN SOURCES: l2: the withheld passage opening 'Founding instances of the gap:' left CLAUDE.md for its archive. NOT COMPARED; sets no exit code.
FROZEN SOURCES: l2: the withheld passage opening 'The instance that produced the rule:' left CLAUDE.md for its archive. NOT COMPARED; sets no exit code.
```
Its checking form also printed the pre-existing line `FROZEN SOURCES: 19 of 39 frozen pack file(s) would render at
a different length from the sources as they stand today. NOT COMPARED; sets no exit code.` with its nineteen file
lines, then `the derivation boot pack re-derives` and the five subjects, each `FROZEN — <n> file(s) at their recorded
blobs` (harmony-boundary 7, l0-l1 10, l2 10, l3 10, scoring-model 7).

**Enumeration after act 3** (`changed_paths.py`, 407 records): tracked modifications are exactly the ten artifacts
plus `claude_md_finer_archive.json` (blob equal to H1); the 396 untracked paths are the check-5 set less the 13 act 1
landed; nothing under `tools/audit/derivation_boot_pack/`, `src/`, `tools/corpus/` or `tools/robust_stop/`, and no
change to `CLAUDE.md`, `CLAUDE_ARCHIVE.md`, `STATUS.md` or `DECISIONS.md`.

**Added / removed line counts** (`git diff --numstat <blob at 1550468d> <blob written by git hash-object -w>`; see
departure 1): `session_start_read_size.json` 24/24; `defense_share.json` 113/279; `per_session_reading.json`
458/496; `derivation_boot_pack.json` 6/11; `decisions/true_half_reach.json` 1/1;
`decisions/true_half_reach_rows.json` 1/1; `specification_document_set.json` 5/5;
`l0_l1_outgoing_population.json` 53/77; `evidence_pin_membership.json` 20/1; `l3_outgoing_population.json` 29/53.
No causes are diagnosed.

## 5. Act 4, item 1 — THE STOP

`python tools/audit/gen_guard_state.py --check`, run in the background; exit printed `exit:1`. Output (Read,
`guard_check.txt`): first line `STALE vs the run: guard_state.json does not re-derive`; last line
`83 guard(s) run, 14 failing, 5 not run, 20 historical record(s)`. Counted from the Read: 69 `[PASS]`, 14 `[FAIL]`,
5 `[NOT RUN]` (including `tools/audit/gen_claude_md_split_2026_11_29.py`, E3's entry), 20 `[HISTORICAL]`. No line
beginning `STOP: derived candidate(s) with no authored invocation`.

**Every `[FAIL]` line, in printed order:** `gen_phase3_gate_partition.py --check`,
`gen_filing_convention_application.py --check`, **`gen_period_stratum_split.py --check`**,
`gen_artifact_inventory.py --check`, `gen_artifact_inventory_surface.py --check`,
`gen_test_construction_evidence.py --check`, `gen_retirement_caller_check.py --check`,
`decisions/apply_soft_discard.py --check`, `decisions/apply_residue_discard.py --check`,
`gen_epoch_write_path.py --check`, `gen_recognizer_establishment_sort.py --check`,
`decisions/gen_cluster_dispositions.py --verify`, `decisions/gen_home_classification.py --check`,
`decisions/gen_phase1p_delegation_bar.py --check` (all under `tools/audit/`).

- **H5:** all ten printed `[PASS]`.
- **H4:** all thirteen printed `[FAIL]`; none printed `[PASS]`.
- **Outside H4: one `[FAIL]` — `tools/audit/gen_period_stratum_split.py --check`.** It was not among the 23
  `[FAIL]` lines the probe recorded (probe report §3). Run by itself (departure 4):
  `python tools/audit/gen_period_stratum_split.py --check`, exit 1, one line:
  `FAIL: re-derivation differs from the committed artifact: C:\s\MS\tools\audit\period_stratum_split.json`.
  Under act 4 item 1 and §5 this is a STOP. No cause is diagnosed. The instruction's correction record names an
  unestablished possibility ("whether a committed report under `records/cc/reports/` turns any guard red was not
  established; the same act 4 STOP covers it"); this run neither confirms nor rules it out.

Act 4 items 2 to 5 were not run: `tools/audit/guard_state.json` was not rewritten, the classification's writing form
was not run, and no regeneration commit was made.

## 6. What stands on disk and what is committed

- **Committed and pushed:** the landing commit `95c478e3…` and the repair commit `1550468d…`, then this report's
  commit (named in the closing message).
- **On disk, uncommitted, left as they are:** the ten act-3 artifacts listed in §4, modified. Plus the pre-existing
  `claude_md_finer_archive.json` listing (blob equal to H1) and the untracked paths of §1 check 5 that act 1 did not
  land. `changed_paths.py` taken after the STOP showed the same set as after act 3.
- `git hash-object -w` (departures 1 and 3) also wrote loose objects for the ten artifacts and the instruction into
  the object database. No reference points to them.

## 7. The self-check after the work

I re-read this report, and the repair commit's diff by its numstat between explicit hashes and the Grep results
above, against the five items and `DEFECT_TYPES.md`:
1. **Guiding principles.** #6: E2 adds two functions that reuse `locate`, `_normalize`, `_WS` and `read_text` rather
   than copying them. #12: every removal keeps its former wording in a comment, as the instruction writes it. #13:
   the unexpected `[FAIL]` was surfaced as a STOP, not worked around. #14: three commits, each scoped. Nothing
   inference-affecting was touched (#8, #17).
2. **Conventions.** American English; no labels invented here (identifiers used are those of the instruction and
   the tools); no music-theory word used in a non-musical sense without qualification, as far as this re-read found.
3. **Every value cited to its object (D-431).** Each value above names the command or Read that produced it.
4. **File-tools rule (D-253).** Working-tree reads went through Read, Grep and Glob. The shell guard refused two
   commands (a `grep` and a working-tree `git diff`); both were replaced as departure 1 states. `wc` and `tail` were
   used on scratchpad files outside the repository (departure 2).
5. **Uncertainty (#24).** No comparison here is a measurement with sampling error; every comparison is an exact
   equality of blobs, lines or exit codes.
`DEFECT_TYPES.md`: DT-20 is relevant to the instruction's act 3 `git diff --numstat -- <artifact>` order, which this
repository's shell guard refuses (departure 1). That is recorded here, not rowed: this run writes no open-items row.
DT-26 does not apply; nothing here claims completeness beyond the guard runner's own population.

## 8. Values

Every number in this report was read at its object in this session, with the command or tool named beside it. None is
copied from the instruction as a result.

## 9. Departures from the instruction, declared

1. **Act 3's `git diff --numstat -- <artifact>`** (and a working-tree `git diff` in act 2) was refused by the
   repository's shell guard (D-253). Replacement: `git diff --numstat <blob of the artifact at 1550468d>
   <blob from git hash-object -w on the working-tree file>`, which uses explicit hashes. In act 2 the same check was
   made between the landing commit and the staged tree from `git write-tree`. The `-w` writes loose objects.
2. `wc -l` and `tail -n 1` were run on scratchpad output files (outside the repository) to collect last lines.
   Selected outputs were then read whole with Read.
3. The pin (§1 check 3) took the declared-departure route: the file was read before it was pinned.
4. After the act-4 STOP, the one failing guard outside H4 was run by itself to report its own output. It is a checking
   form and wrote nothing (the enumeration after it was unchanged).
5. Each commit message carries, after the exact subject, a blank line and a `Co-Authored-By:` trailer line.
6. The act-3 runs were made in one Bash loop that would break at the first non-zero exit, rather than one call per run.
7. Act 4 item 1's checking form was read from its scratchpad output file after the background task ended. That task's
   own output file recorded `exit:1`.

## 10. No recommendation

No recommendation is written anywhere: not in this report and not in any commit message.

## 11. The time

Start (§1 check 1): `2026-11-30T12:35:51+01:00`. Taken just before this report was written: `2026-11-30T12:48:55+01:00`
(`date -Iseconds`). Difference: 13 minutes 4 seconds. (The guard runner ran in the background and its finish fell
inside that interval.)
