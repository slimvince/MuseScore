# CC report — the working method's stage 1, repair part 2b

> Run of `records/cc/instructions/cc_instruction_working_method_stage1_repair_part2b_2026_12_08.md` (pinned at blob
> `3950250750e17c7cc23fe188c1ea03ea5e188a29`, written to the object store before any act), 2026-12-08, model
> `claude-opus-5-5`. Started `2026-12-08T19:50:14+01:00` at the start commit `09214b695a`. **Outcome: every act ran
> to its expected result; no stop.** Three commits landed (X1 to X3), plus this report.

## 1. First checks

- **The tip.** `.git/HEAD` read `ref: refs/heads/master`; `.git/refs/heads/master` and
  `.git/refs/remotes/origin/master` both read `09214b695a0a7f1ad73bdceac3a1adb040349969`.
- **Rules read before act 1.** §1 of the first dispatch (rules 1 to 6), §1 of the fourth dispatch (rules 6 and 7), §1
  of the fifth dispatch (rule 8), and §2 check 5 of the landing instruction, each with the Read tool.
- **The session-start read.** Each file has the same blob at the start commit and on disk, and its size plus its
  carriage-return count equals the expected sum, so none of the three was read:

  | File | Blob | Size | Lines ending in CR | Sum | Expected |
  |---|---|---|---|---|---|
  | `STATUS.md` | `ff151de4e3…` | 12,041 | 0 | 12,041 | 12,041 |
  | `DECISIONS.md` | `f12b0e2d20…` | 121,681 | 772 | 122,453 | 122,453 |
  | `tools/audit/nongating_apparatus_rows.json` | `f398a27c8c…` | 175,758 | 2,651 | 178,409 | 178,409 |

- **The working tree.** `changed_paths.py` listed **400 records**, as expected. Under `records/` the only entries were
  `progress.md` (modified), this run's instruction file and edit list (untracked), and the not-landed stretch-9
  instruction. The only tracked modification under `tools/` was `tools/audit/claude_md_finer_archive.json`, at
  `1df4f20771b6782cbb965c293db4d445bc7ec892` both on disk and at the start commit. Nothing differs from the 2a report
  §2 beyond the three files named, so nothing more is listed.
- **The 18 blob checks**, one call each, all as given: `progress.md` `aef10b96a3949ceb31649d15607f05940a4750ba` (no
  expected value); the edit list `d68d1a27…`; `CLAUDE.md` `60d00376…`; the core draft `492f5d86…`;
  `claude_md_rule_triage.py` `d035fc54…`; `gen_phase1p_delegation_bar.py` `592d47a1…`; `gen_reads5_repack.py`
  `1e52d8ee…`; `prune_at_amendment_lint.py` `38617627…`; `gen_home_classification.py` `12f0ce15…`;
  `gen_retired_subject_moves.py` `83d02561…`; `reads5_repack.json` `a7ac8d1c…`; `phase1p_delegation_bar.json`
  `57ba1b29…`; `guard_state.json` `0aef6ed0…`; `guard_classification.json` `83b849c0…`;
  `docs/rules/guiding_principles.md` `c7068b95…`; `docs/rules/scoring_model_rules.md` `b0d8de40…`;
  `docs/rules/conventions.md` `f6981483…`; `docs/rules/open_items_register.md` `3e9270b5…`.
- **The Glob listing** of `docs/rules/*.md`: exactly the thirteen files named — `autonomous_operation.md`,
  `bash_rules.md`, `build_and_test.md`, `conventions.md`, `decisions_register.md`, `gate_and_preset_policy.md`,
  `guiding_principles.md`, `local_patches.md`, `open_items_register.md`, `project_context.md`, `score_corpora.md`,
  `scoring_model_rules.md`, `self_check.md`.
- **The six Grep counts** (pattern `\r$`, count mode): `guard_state.json` 0; `claude_md_rule_triage.py` 0;
  `gen_phase1p_delegation_bar.py` 0; `gen_reads5_repack.py` 0; `prune_at_amendment_lint.py` 0; `reads5_repack.json`
  577.

## 2. The commits

Each one was pushed with `git push origin master`, then verified by reading both refs. Each `git show --stat` lists
exactly its own paths.

| Commit | Hash | `--stat` |
|---|---|---|
| **X1** `record: progress.md and the stage-1 repair, part 2b, with its edit list` | `4d1471281e578c6b1f6e47cef09632258a391749` | the instruction file (added, 299), its edit list (added, 229), `records/cowork/progress.md` (modified, 103); 3 files, +583 −48 |
| **X2** `tools: the delegation bar, the reading re-pack and the prune check read CLAUDE.md's ruled text in docs/rules` | `2beb4c5f67230239d5544457c657f36e9ce4bc02` | `claude_md_rule_triage.py` (10), `gen_phase1p_delegation_bar.py` (13), `gen_reads5_repack.py` (7), `reads5_repack.json` (2), `prune_at_amendment_lint.py` (32); 5 files, +52 −12 |
| **X3** `record: guard state after the stage-1 repair, part 2b` | `069572cc0ae6e127a1712553c3e919ec8f8c9949` | `tools/audit/guard_state.json`, +13 |

Before X1, `changed_paths.py --staged` listed exactly the three files. After X1, `changed_paths.py` listed
**397 records**, and the only tracked modification was the archive file. After X2 the same held (397 records, only the
archive file). The committed `reads5_repack.json` at X2 is blob `a760144431ab4fc414a351cc9e12aac66addf459`.

## 3. Act 2 — the baseline (Q-B1)

- **The guard runner** exited 0 (`76 guard(s) run, 13 failing, 5 not run, 27 historical record(s)`).
- **Q-B1's `guard_state.json` was blob `0aef6ed0fd117e16506a8744d1415e836faca1ca`, equal to the 2a end state**, so no
  run-by-run comparison was needed. It was copied to the scratchpad, and `guard_state.json` was restored by rule 7:
  `cat-file` from HEAD, `git add`, 0 CR lines, and not listed by `changed_paths.py` (397 records).
- The three scratchpad files were written exactly as given: `predict_reads5.py`, `exp_lint_stdout.txt` (nineteen
  lines) and `cmp_2b.py`.

## 4. Act 3 — the edit list

`apply_edit_list.py` exited 0 with outcome `applied`, checks C1 to C4 all true, 14 edits, and none combined:

| Edit | File | Lines (current → new) | At line |
|---|---|---|---|
| 1 | `claude_md_rule_triage.py` | 1 → 11 | 647 |
| 2 | `gen_phase1p_delegation_bar.py` | 3 → 10 | 93 |
| 3 | `gen_phase1p_delegation_bar.py` | 2 → 2 | 150 |
| 4 | `gen_phase1p_delegation_bar.py` | 2 → 2 | 225 |
| 5 | `gen_reads5_repack.py` | 1 → 2 | 104 |
| 6 | `gen_reads5_repack.py` | 1 → 1 | 157 |
| 7 | `gen_reads5_repack.py` | 1 → 3 | 231 |
| 8 | `prune_at_amendment_lint.py` | 1 → 8 | 42 |
| 9 | `prune_at_amendment_lint.py` | 2 → 12 | 91 |
| 10 | `prune_at_amendment_lint.py` | 1 → 1 | 139 |
| 11 | `prune_at_amendment_lint.py` | 1 → 3 | 192 |
| 12 | `prune_at_amendment_lint.py` | 3 → 4 | 261 |
| 13 | `prune_at_amendment_lint.py` | 1 → 1 | 271 |
| 14 | `prune_at_amendment_lint.py` | 1 → 1 | 303 |

The per-file lines, each "after" blob also confirmed by `git hash-object` in its own call:

| File | Before | After |
|---|---|---|
| `claude_md_rule_triage.py` | `d035fc54…` 63,591 bytes, 778 LF | `f4ca68d647f986796f4f0cea62bd86b298e0ff2b` 64,202 bytes, 788 LF |
| `gen_phase1p_delegation_bar.py` | `592d47a1…` 73,531 bytes, 1,088 LF | `d4d8e6cdde9ab1d5708c12ed7992afd36efaf6e8` 74,049 bytes, 1,095 LF |
| `gen_reads5_repack.py` | `1e52d8ee…` 23,303 bytes, 402 LF | `644ba1fe7b889d4a9e681075b9c7716d85b8a5d5` 23,549 bytes, 405 LF |
| `prune_at_amendment_lint.py` | `38617627…` 16,515 bytes, 302 LF | `9d944b45e57b36f89ff148340f9ad3e327670214` 17,788 bytes, 322 LF |

## 5. Act 4 — the re-pack artifact

| Step | Result |
|---|---|
| a | The old artifact was copied from `09214b695a`; `predict_reads5.py` exited 0 with `committed-form blob a7ac8d1c714943c197c175800600533b54439c47 23087` and `reads5 predicted blob a760144431ab4fc414a351cc9e12aac66addf459 23208` |
| b | `gen_reads5_repack.py` exited 0. It printed `remaining owed: 27 documents / 87346 est tokens; terciles still owed: medium, short`, the two wave lines (wave 5: 14 docs, 45418 tok; wave 6: 13 docs, 41928 tok) and `ordering key flips if the regime is regenerated: True (document_length_lines -> named_in_a_user_ratified_surface_count)` |
| c | `git hash-object` gave `a760144431ab4fc414a351cc9e12aac66addf459`, **equal to the prediction** |
| d | `--check` exited 0 with `reads5_repack.json re-derives` |
| e | `changed_paths.py` (402 records): the tracked modifications were exactly the archive file, the four tools and `reads5_repack.json` |

## 6. Act 5 — the trial run (Q-B2) and the classification

1. **The guard runner** exited 0. Q-B2's `guard_state.json` was blob `ca1131870e2198c29746494f243e2ad2260f96cc`. It was
   copied to the scratchpad, then restored by rule 7 (0 CR lines).
2. `cmp_2b.py` exited 0 with the one line `runs 76 -> 76 summary 76 63 13 27 bad 0`. So every run is equal in exit
   code, verdict, stdout and stderr, except the prune check, whose stdout is exactly the nineteen expected lines; the
   delegation bar and the home classification fail as before with the same output, and `gen_retired_subject_moves.py`
   and the re-pack pass as before.
3. `gen_guard_classification.py --check` exited 0 with the one line `the guard classification re-derives`.

## 7. Q-B2 against Q-B3

After X2 the guard runner exited 0. Q-B3's `guard_state.json` was blob `ca1131870e2198c29746494f243e2ad2260f96cc`,
**equal to Q-B2**. A run-by-run comparison script (`cmp_runs.py`, in the session scratchpad, not the repository) gave
`runs 76 76 same order True` and `runs differing 0 top-level differences []`. X3 then committed it.

## 8. The self-check

I re-read the X2 diff (`git show 2beb4c5f67 -- <the four tools and reads5_repack.json>`) against
`docs/rules/self_check.md`. That meant checking it against the guiding principles, the conventions, and
`DEFECT_TYPES.md` (DT-1 to DT-26 and the notes beneath the table). The diff contains exactly the fourteen edits the
edit list describes and the one regenerated sentence, nothing else:

- `claude_md_rule_triage.py` gains `governing_rules_files()`, which lists the `docs/rules/*.md` files in the tree,
  sorted. It is the one place both other tools take the file set from (#6).
- The delegation bar's `RATIFIED_SURFACES` becomes `ARCHITECTURE.md`, the thirteen files, and
  `cowork_engage_arc_plan.md`. The two live grades locate their delegation in `docs/rules/scoring_model_rules.md` and
  `docs/rules/guiding_principles.md`, by the quoted string as before, not by line number (DT-12 does not arise).
- The re-pack takes the surfaces from the delegation bar instead of the historical `gen_phase1m_measurements.py`. That
  module is still imported for `unresolved_by_file()` and `file_facts()`, which the re-pack still uses, so the import
  is not left unused. The historical module itself is not edited.
- The prune check scans the thirteen files at `CLAUDE.md`'s finer unit and counts their breaches in the `CLAUDE.md`
  scope. Its docstring says so and says the scope is not widened.

No figure was typed by hand (DT-11); the one regenerated artifact came from its tool and equalled the prediction
(#17f). No result moved except the prune check's report lines, which is what the instruction predicted (#3/#13: no
surprise). No historical tool was run.

**Two points I note for the Cowork side, without acting on them.**

1. **The prune check's artifact `prune_at_amendment_lint.json` was not regenerated** (as §0 item 4 and §4 instruct). It
   now describes the tool's state before X2: it lacks the thirteen `docs/rules/` files and the new
   `the_files_the_scope_covers` field. The instruction records that no check reads it, so this is stated here and not
   rowed.
2. **`governing_rules_files()` reads the folder as it stands.** A file later added to or removed from `docs/rules/`
   changes the delegation bar's surfaces and the prune check's enrolled scope with no other edit. That is the design
   (one home for the set), but it means a new rules file is enrolled silently. Nothing needs doing in this run.

Neither is a violation of a principle or a convention, so neither is an `OPEN_ITEMS.md` row (and §4 of the
instruction rules out any register change).
