# Report: the pre-audit run, 2026-12-15

Run by Claude Code on `claude-sonnet-5-5`, following `records/cc/instructions/cc_instruction_pre_audit_run_2026_12_15.md`.
Every act gave its expected result. No STOP was reached. Seven commits landed before this report (Z1 to Z7), and this
report is the eighth.

## 1. First checks (§2)

| Check | Command or object | Value read |
|---|---|---|
| 0 | the banner of the instruction | records a check by a later Cowork sitting that wrote none of the file, after the file's latest correction |
| 2 | `date -Iseconds` | `2026-12-15T23:18:02+01:00`, so the run's date is 2026-12-15 |
| 3 | `.git/HEAD`, `.git/refs/heads/master`, `.git/refs/remotes/origin/master` (Read tool) | `ref: refs/heads/master`; both refs `8f4c24d687ec12b15764d6c774f321b7c673d82d` |
| 4 | `git hash-object -w` on the instruction | pin `b6d7a4d1d367baf92332fee417e5d08b8013eae1` |
| 5 | `size_cap_check.py`; `upstream_push_disabled_check.py` | both exit 0; `SIZE CAPS: PASS`; `DISABLED: every pushurl of the remote "upstream" is "disabled".` |
| 6 | `STATUS.md`, `DECISIONS.md`, `nongating_apparatus_rows.json`: `git rev-parse 8f4c24d687:<path>` equals `git hash-object <path>` | equal for all three. Size plus carriage-return lines: 12041 + 0, 121681 + 772 = 122453, 175758 + 2651 = 178409. All three equal the expected 12041, 122453, 178409, so none was read. This route does not read modification times. |
| 7 | `changed_paths.py`, then `git hash-object` on all 35 paths of the first table and the archive; start-commit blob and disk blob on all 36 paths of the second table | every blob equal to the table; the archive file at `1df4f20771…`; the five modified rows listed as modified; no untracked file under the STOP folders other than the table's, the `-1.md` file and the `.mscx` file; `open_items/OI-385.md` absent (Glob) |
| 8 | `python -I -c "import music21; print(music21.__version__)"` | `9.9.1`, exit 0 (the expected file was made with 9.9.2; the instruction declares this bound) |

## 2. Act 0: the guard run at the start

- `gen_guard_state.py` exit 0. Summary read with the Grep tool: 76 runs, 63 passing, 13 failing, 27 historical records.
- Start-run blob `56c9c5706d79a4ae3bc5cf21ffff0595d07b3048`, equal to the committed blob. `cmp_guard.py` against the
  committed state: `runs 76 -> 76 summary 76 63 13 27 differences 0`. No difference, so the possible drive-letter
  difference of Owed item 17 (B) did not occur in this run.
- `guard_state.json` was restored by rule 6 and has no line ending in a carriage return.
- `changed_paths_establishment.json` was not listed as modified.
- R-9's condition: `gen_status_batch_bound.py --check` and `gen_evidence_pin_membership.py --check` both have
  `"exit_code": 0` in the start run.

## 3. The commits

| Commit | Hash | Subject starts | `git show --stat` |
|---|---|---|---|
| Z1 | `af575508a4` | record: the Cowork side's files of the pre-audit run | 35 files changed, 8215 insertions, 117 deletions; 30 added, 5 modified |
| Z2 | `9878b3fb1e` | tools: upstream push check reads an entry on a section's header line … | 3 files changed, 21 insertions, 5 deletions |
| Z3 | `8409830204` | docs: gathered fixes of 2026-12-15, third list … | 12 files changed, 131 insertions, 95 deletions |
| Z4 | `1bf219abc8` | record: the decisions register's data file re-aimed … | 7 files changed, 43 insertions, 43 deletions |
| Z5 | `7ab86d72cc` | record: claude_md_rule_triage.json, the rulings sort with its generated surface, and derivation_boot_pack.json regenerated … | 4 files changed, 37 insertions, 37 deletions |
| Z6 | `b83affe9c1` | record: OI-385, the ground-truth parser's reading of a sixth or seventh degree in minor, Owed item 7 | 5 files changed, 364 insertions, 8 deletions; `OI-385.md` and the check's output added |
| Z7 | `8c251e5337` | record: guard state after the pre-audit run … | 1 file changed, 68 insertions, 47 deletions |

Each push was verified by reading `.git/refs/heads/master` and `.git/refs/remotes/origin/master` with the Read tool:
both held the new commit after every push. Z1b was not made.

## 4. Act 1: the evidence pin

`gen_evidence_pin_membership.py --check` exited 0 and its first line is `the evidence pin's class membership
re-derives` (second line: `generated ratification documents 7; ruling records read 342`). Step 3 was skipped and
nothing was committed for it.

## 5. Act 2: the tool fixes

- The five replacements were each found once. Blobs after: `upstream_push_disabled_check.py` `33ac32ceb6…`,
  `gen_retirement_caller_check.py` `38ea9f63fe…`, `remaining_words_count.py` `d083f570b9…`, each equal to the expected.
- `upstream_push_disabled_check.py` on the repository's own configuration: exit 0, `pushurl values of the remote
  "upstream": ['disabled']`. `size_cap_check.py`: exit 0.
- `test_upstream.py` (hash `78dc4cf12d…`, as expected) on the fixed check: exit 0, 13 rows each ending `agree`, last
  line `copies 13 disagreements 0`. Git version: `git version 2.53.0.windows.1`.
- `gen_retirement_caller_check.py --check`: exit 2; `rcc_out.txt` has 44 lines, the first beginning `STOP: 43
  member(s) of the live population have no base name in the tracked tree at b6134f41ff721fecfa319a663393cc6ec3c29415`,
  the second `  EMPIRICAL_FINDINGS_LEDGER.md`; `rcc_err.txt` is empty (Grep count 0).

## 6. Act 3: the applier

- All twelve target files gave `noCR` and their start blobs before the run.
- Applier exit 0. Its last line is `outcome applied`; the line before it `checks C1=True C2=True C3=True C4=True`.
- File lines (after blob, bytes, line feeds): `backbone_decisions.json` `d30724b971…` 2760143 bytes 22560 lines;
  `measurement_design` spec `4eb69cd225…` 710627, 6778; `cowork_rules_and_plan_in_force.md` `0c1e1885eb…` 49792, 495;
  `conventions.md` `219041f866…` 42168, 449; `CLAUDE.md` `31925e319e…` 13412, 177; `cowork_engage_arc_plan.md`
  `44319b7695…` 16458, 190; `bash_rules.md` `0bfe5ccfd3…` 3749, 54; `FRAMEWORK.md` `9d594e954d…` 207903, 2629;
  l0-l1 spec `e0e8450ac2…` 151126, 1818; l2 spec `d89d710dde…` 260570, 2778; l3 spec `2f05f79b2a…` 291261, 2526;
  voice-leading spec `97698719fa…` 200473, 1592. All twelve equal the list's H4, and `git hash-object` on each gave
  the same blob after the run.
- `cmp_apply3.py` (hash `dab43ca196…`): `edits 86 edit lines 86 mismatches 0`. `apply_report.json`: `"combined": []`.

## 7. Act 4: what the edits made stale

1. `engage_reaim.py` (hash `6970cd5d38…`): `re-aimed 5 coordinates`.
2. The anchors check (`--check`) equals the 15-line expected file (`cmp_text.py`: `equal`).
3. The re-aim written: last line `re-aimed 14 anchor(s); run gen_cluster_dispositions.py --verify to confirm zero
   drift`; then `--check`: `anchors drifted: 0`.
4. The decisions register: `wrote 20 files: DECISIONS.md (the index, 772 lines) + 19 group files under decisions/ (477
   decisions)`; `--check`: `the register matches the data (20 files: the index + 19 group files)`. (I started this
   step in the same call as step 3 by mistake, then ran it again after step 3 had finished. The second run is the one
   whose output is cited and checked.)
5. Blobs after: backbone `a7289b8ac4…`, group_A `f59d140879…`, group_C `7a64d8a2f9…`, group_I `204ca5f545…`, group_J
   `91bb09785a…`, group_S `84e8d38f63…`, group_T `8322ed13ba…`, `DECISIONS.md` `f12b0e2d20…` (unchanged). All equal the
   table. Tracked files listed as modified: those seven plus the archive file only.
6. `gen_cluster_dispositions.py --verify`: exit 1, `verbatim quotes found at their cited home: 473/477`, `cited line
   numbers correct: 467/467   (6 cited to a file with no line number, by design)`, and four `MISS` lines for D-195, D-249,
   D-546 and D-639, each cited to `CLAUDE.md`.
7. `gen_specification_document_set.py --check`: exit 0, `the specification document set re-derives`.
   `gen_period_stratum_split.py --check`: exit 0, `OK: the period split re-derives byte-identically.`
8. Z4 staged the seven files.
9. The three derived files, in order, each with `--check` exit 1, the writing form exit 0, `--check` exit 0:
   - triage: `STALE: claude_md_rule_triage.json does not re-derive`; `wrote tools\audit\claude_md_rule_triage.json: 87
     rules`; `the CLAUDE.md rule triage re-derives`; blob `740b72b382…`.
   - rulings sort: `FAIL: the rulings sort does not re-derive: …` (and the surface line); `wrote
     tools\audit\rulings_sort_classification.json` and `wrote ratification_surfaces\cowork_rulings_sort_surface_2026_08_16.md`;
     `the rulings sort re-derives`; blobs `6091edaa0b…` and `719a189e87…`.
   - boot pack: last two check lines `STALE: the derivation boot pack does not re-derive` and `  - derivation_boot_pack.json
     does not re-derive`; `wrote tools\audit\derivation_boot_pack.json`; `the derivation boot pack re-derives`; blob
     `3c808fbec4…`.
   - Diffs read (`git diff -U0` against Z4): in the triage file, five `home` fields moved as in step 2; in the rulings
     sort's JSON, 22 fields (`home` and `the_home_it_names`) of the 14 re-aimed entries moved as in step 2; in the surface,
     four `Recorded at` lines moved; in the boot pack, the `verbatim` of D-180 and of D-182 twice each (the third list's
     Edits 1 and 2) and two `means` fields moved. Nothing else moved. Z5 shows 37 and 37 lines.

## 8. Act 5: item 7 and OI-385

- Identity and precondition (Grep and Glob): `^\| OI-384 \|` one hit, at line 284; no row OI-385 or higher in
  `OPEN_ITEMS.md` or `OPEN_ITEMS_ARCHIVE.md`; no `open_items/OI-385.md`; line 285 blank and line 286 `## E. User
  adjudication / ratification pending`; the minor-degree search found no hit; `dcml_parser` has exactly one hit, line 200, on
  the row beginning `| OI-271 |`.
- The check ran with music21 9.9.1 under `-I`, exit 0, and equals the expected file on every line but the first
  (`equal`, exit 0). Bound declared: the expected file was made with music21 9.9.2 on Linux, and the comparison was
  settled on this computer.
- Before the row: `gen_nongating_apparatus_rows.py --check` pass over 248 open rows; `index_status_lint.py --check` pass;
  `register_lint.py` 384 row IDs, pass; `open_items_split_check.py` exit 0 (`living mode: index=384 detail=384
  baseline=200 post-baseline=184`). `register_check.json` was not listed as changed.
- The row (Block R, with `<DATE>` as 2026-12-15 and `<DISPATCH>` as this instruction's path) and `open_items/OI-385.md`
  (Block D) were written with line feeds only (Grep count of carriage returns 0 in both).
- After the row: `register_lint.py` 385 row IDs, pass; `index_status_lint.py --check` pass; `open_items_split_check.py`
  exit 0; `register_check.json` has `overall_ok` true, `bijection_ok` true, `index_item_count` 385, `detail_file_count` 385,
  and the `per_item` entry for OI-385 with `ok` true; its blob `f8ab3337f7…` equals the expected.
- Gating derivation: `--check` exit 1 (`FAIL: nongating_apparatus_rows.json differs from what the generator now
  produces`); the writing form exit 0 (`open rows 249, first-cut candidates 49`; `NON-GATING 25, GATES 24`); `--check` exit
  0 (`PASS: … (25 non-gating / 24 gates of 49 candidates over 249 open rows)`). Diff read: only the admitted changes
  (population 384 to 385 and 248 to 249; gating rows 223 to 224 and open rows; OI-385 added to `gating_ids`, to the
  ruled-default list, to `the_gating_rows` with the ruled-default placement, to the frozen comparison's live count 224 and
  to the list of rows gating live but not in the frozen record). Blob `027987421d…` equals the expected. The session-start
  read measurement was not run (correction (a)).
- Z6 committed the five paths.

## 9. Act 6: item 8's test

The shell hook refused the command. Its text, word for word: ``PreToolUse:Bash hook error: `powershell` carries a command
that is itself denied: `get-item` is aimed at a path inside this repository (STATUS.md). Working-tree content, existence,
line counts and searches go through the file tools (Read / Grep / Glob) — `CLAUDE.md` Conventions, register entry D-253.
Shell reads are for read-only git OBJECT queries by explicit hash.`` The command itself did not run.

## 10. Act 7: the guard run at the end

- `gen_guard_state.py` exit 0; end-run blob `7f520974fb0a98e9a114ea143fd82ad224be352c`.
- `cmp_guard.py` start against end: exit 1, exactly the seven expected DIFF lines in the expected order
  (`register_lint.py`, `gen_nongating_apparatus_rows.py --check`, `gen_retirement_caller_check.py --check` with
  `exit_code`, `stderr` and `stdout`, `gen_derivation_boot_pack.py --check`, `gen_cluster_dispositions.py --verify`,
  `reaim_home_anchors.py --check`, `open_items_split_check.py`), and the last line `runs 76 -> 76 summary 76 63 13 27
  differences 7`. The summary equals act 0's.
- `cmp_predicted.py` (hash `00bf886e5b…`): exit 0, `predicted runs 7 mismatches 0`.
- The disk blob of `guard_state.json` (`7f520974fb…`) differs from the committed blob (`56c9c5706d…`), so Z7 was made.
  Both values were read in separate calls.
- Every check that passed in act 0 also passes at the end. No check passed at the start and failed at the end.

## 11. For the next Cowork sitting

- `DECISIONS.md` after act 4: size 122453 bytes, modification time 2026-12-15 23:33:05.645301700 +0100 (`stat`).
- `tools/audit/nongating_apparatus_rows.json` after act 5: size 178752 bytes, modification time 2026-12-15
  23:36:32.296952400 +0100 (`stat`).
- Paths left in the working tree after the run: `changed_paths.py` prints 412 records. Of these one is the
  modified archive file `tools/audit/claude_md_finer_archive.json` (never staged), and 411 are untracked, among them the
  `-1.md` instruction and the `.mscx` file of rule 7. The other 409 are under `scratch_artifacts/`, `Claude outputs/`,
  `Codex research inventory/`, `docs/research_papers/` and `external resarch summary/`.

## 12. Findings, for the Cowork side (recorded, not fixed)

- **Block R's wording.** The row says the parser agrees with `QUALITY` "on every figure tried". *Figure* is on the
  known-collisions list (`docs/rules/conventions.md`, the list of known collisions), whose bare musical sense is
  figuration; here it means a Roman numeral as written, a third use. The text was carried exactly as the instruction gives
  it, as ordered, and not changed.
- **Shell hook refusals.** Four of my own commands were refused by the hook before they ran: a `tail` aimed at a scratchpad
  file, a second `tail` after a commit command, and two `git diff` calls with no commit hash. Each was redone with a file
  tool or with a named commit. The fifth refusal was act 6's ordered command. No refusal changed a result.
- **One ordering slip, corrected.** In act 4, step 4 (register generation) was started in the same call as step 3 (the
  re-aim) instead of after it. I ran step 4 again after step 3 had finished and checked its output and blobs; those are
  what step 5 compares.

## 13. The self-check

Each commit Z2 to Z6 was re-read in its diff (`git diff <parent> <commit>`, written into the scratchpad and read with
the Read tool, not copied here), and the files were read whole: `docs/rules/self_check.md`, `docs/rules/conventions.md` and
`DEFECT_TYPES.md`. The five items of the instruction's order (ii):

1. **Principles touched.** #6 (one path per concern): the new check in `gen_retirement_caller_check.py` adds one STOP in
   the one place that builds the population, no second path. #10 and #16: act 3 and act 4 keep the specification and its
   decisions-register coordinates in step, and every commit is one provenance-stamped, revertible commit (#14). #12: no
   file's earlier wording was dropped; the commits are additive or one-for-one replacements named by the lists. #17(f):
   no measured number was typed into a document; the counts in the OI-385 row text and in this report were read at their
   objects. #19: the one instrument newly relied on, item 7's check, was compared with its expected file before the row
   was written, and the fix of the upstream check was established by the 13-copy test against git itself. #24: every
   comparison here is an exact equality (blob, line, count), so none carries a sampling uncertainty; the one bound is
   music21 9.9.1 against 9.9.2, declared in §8. No principle was found violated.
2. **Conventions.** American English throughout this report. No label of my own invention: every name is a file, a
   tool or a section the instruction gives. Music-theory words: *register* appears only as *the decisions register* and
   *the open-items register* in full; *figure* in §12 is quoted from Block R and flagged as a finding.
3. **Every number cited to its object.** Each count and blob above was read in this session with the command named in the
   same section (git, `changed_paths.py`, `stat`, the Grep and Read tools). None was copied from the instruction. Where the
   instruction predicted a value, the value above is the one I read and it equals the prediction.
4. **The file-tools rule.** Working-tree files were read with the Read and Grep tools. Shell calls on repository paths
   were the orders of the instruction (`git hash-object`, `git rev-parse` with the start-commit hash, `stat`, the tools of
   `tools/audit/`, `changed_paths.py`) and git object queries with a named commit. The refusals are recorded in §12.
5. **Uncertainty of each comparison.** Every comparison is an exact equality of a blob, a line or a count, so none has
   sampling noise (#24). One bound is declared: the music21 version in §1 and §8.

Violations found: none in the diffs themselves. The two items for the Cowork side are in §12.
