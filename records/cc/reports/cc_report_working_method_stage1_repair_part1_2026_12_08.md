# CC report — the working method's stage 1, repair part 1: STOPPED at act 6, everything after R1 undone

> Run 2026-12-08 by Claude Code (`claude-opus-5-5`), executing
> `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_2026_12_08.md`. **Algorithm: none.**
> Nothing here changes the analysis. **The run stopped at act 6**: the trial end-state run Q-B2 showed four runs going
> from PASS to FAIL that act 6 does not allow. As the dispatch orders, everything acts 3 to 5 changed was undone, and
> nothing was committed after R1. Commits: R1 (the three Cowork files) and this report.

## 1. First checks

- **Start time:** 2026-12-08T16:31:19+01:00.
- **The tip:** `.git/HEAD` read `ref: refs/heads/master`; `refs/heads/master` and `refs/remotes/origin/master` both
  read `b1403bcadb41b620920faeccfea15a45fe736355`, as required.
- **Pin of this dispatch:** `5ada7407be9fb4eb829b52c4f180c6af78538798`.
- **Session-start read:** all three files unchanged since the start commit, so not read:

  | File | Blob at start commit = working tree | Blob size | Lines ending in CR | Sum | Expected |
  |---|---|---|---|---|---|
  | `STATUS.md` | `ff151de4e3ada8c213dc080e794438a093c357c1` | 12,041 | 0 | 12,041 | 12,041 |
  | `DECISIONS.md` | `262c97c150468dd674368ff5b53ebc98ac5762d0` | 119,831 | 772 | 120,603 | 120,603 |
  | `tools/audit/nongating_apparatus_rows.json` | `f398a27c8c380a1914e74898a9d627b75380a2ed` | 175,758 | 2,651 | 178,409 | 178,409 |

- **Working tree:** `changed_paths.py` listed 400 records. Each of the fourteen hashes of §2 check 6 was run in its own
  call, and each printed the value the dispatch gives. `tools/audit/claude_md_finer_archive.json` is modified with
  working tree and start commit both `1df4f20771b6782cbb965c293db4d445bc7ec892` (the permitted exception). No STOP-class
  entry.
- **One label in the dispatch's table did not match, and it is not a stop.** The table marks
  `CLAUDE_core_draft_2026_12_08.md` and `records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md`
  as untracked. They are tracked: `git rev-parse b1403bcadb:<path>` prints `492f5d86…` and `b50c2d9f…`, the blobs the
  table expects, so they landed in an earlier run and are unchanged. `changed_paths.py` therefore does not list them.
- **Listed, not landed, not a stop:** nothing new against the probe report's §1. The count is the same 400: the probe's
  dispatch and the check-sort ruling record left the list (landed in P1), and this dispatch and its edit list entered it.

## 2. Commits

| Name | Commit | `--stat` |
|---|---|---|
| R1 | `fd4072f4ff639b026eacd97670998260993f9855` | `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_2026_12_08.md` added, 346 lines; `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_edit_list_2026_12_08.md` added, 198 lines; `records/cowork/progress.md` modified, 67 lines changed; 3 files, 581 insertions, 30 deletions |
| R2, R3, R4, R5 | **not made** | the run stopped at act 6 |
| report | this file | this file only |

`changed_paths.py --staged` before R1 listed exactly the three paths. The push was verified: `refs/heads/master` and
`refs/remotes/origin/master` both held `fd4072f4ff…`.

## 3. Act 2 — Q-B1 against P-B1

Q-B1's `guard_state.json` blob is `a3826f08aff1c5e9c745551fbb5ac3e6cd75c60c` — **the same blob as P-B1**, so every run
is identical (a run-by-run comparison of `exit_code`, `verdict`, `stdout`, `stderr`, the summary and
`unclassified_candidates` confirmed it: 78 runs, 0 differences). The longer stderr list the dispatch thought possible
for `gen_filing_convention_application.py --check` did not appear. 78 runs, 64 passing, 14 failing, 5 not run, 25
historical. `guard_state.json` was restored afterwards. The two scripts of act 2 were written verbatim.

## 4. Act 3 — the re-home and the register

- `rehome.py`: exit 0. First line `moved 83 zero ['D-195', 'D-249', 'D-546', 'D-639'] multi []`; second line
  `blob c0b0c9844c2b9b6bb64ca12b377d81cd37e7185f`; `git hash-object` on the backbone printed `c0b0c984…`. The 83 move
  lines were compared mechanically with the probe report's §4 table: equal, line for line.
- `gen_decisions_register.py`: exit 0, `wrote 20 files: DECISIONS.md (the index, 772 lines) + 19 group files under
  decisions/ (477 decisions)`. The tracked modifications were then the backbone, `DECISIONS.md`, nine group files
  (`A`, `C`, `D`, `G`, `K`, `L`, `Q`, `S`, `T`) and the permitted archive file; nothing else.
- Shape checks, last line of each (all exit 0): `DECISIONS.md` `differing lines 83 bad 0`; `group_A` 2, `group_C` 15,
  `group_D` 1, `group_G` 1, `group_K` 15, `group_L` 1, `group_Q` 1, `group_S` 29, `group_T` 18, each with `bad 0` (the
  group files' differing lines add up to 83). `gen_decisions_register.py --check`: exit 0, `the register matches the
  data (20 files: the index + 19 group files)`.

## 5. Act 4 — the six checks and the three artifacts

**The applier** (`apply_edit_list.py`): exit 0, outcome `applied`, checks C1 to C4 all true, 13 edits, none combined.

| File | Before | After (applier = `git hash-object`) |
|---|---|---|
| `tools/audit/claude_md_rule_triage.py` | `6ab8a132…`, 62,918 bytes | `d035fc5490a71c68453a6ea0e51e4c7efef6aaa4`, 63,591 bytes |
| `tools/audit/decisions/gen_retired_subject_moves.py` | `5cd88044…`, 18,697 bytes | `83d0256188ab262e89eb160552a59c95870b686c`, 18,714 bytes |
| `tools/audit/local_patches_check.py` | `e0e31d6e…`, 17,465 bytes | `08799feeb0ba873ddd97c31833807e4f9cbbebe7`, 17,489 bytes |
| `tools/audit/decisions/gen_true_half_reach.py` | `ffc126d9…`, 13,819 bytes | `95b235f56b83fe439e9d804f5e7f523ba7f6144b`, 13,841 bytes |
| `tools/audit/gen_specification_document_set.py` | `9c03a652…`, 70,263 bytes | `fa2722e36da136b2eca70714c8e80130fa4a2c37`, 70,343 bytes |
| `tools/audit/gen_phase3_gate_partition.py` | `e4bb04a7…`, 60,459 bytes | `f4a05095d97642e2c4942ebde2d5996d3c95a5b8`, 60,976 bytes |

**The steps**, every one at its expected result:

| Step | Result |
|---|---|
| a | exit 0; `wrote tools\audit\claude_md_rule_triage.json: 87 rules` |
| b | exit 0; `differences 84 moves 83 text changes 1 bad 0` (the text change at `population_derivation`) |
| c | exit 0; `the CLAUDE.md rule triage re-derives` (equal to Q-B1's output) |
| d | exit 0; `retired_subject_moves.json` blob `d8f0f11c…` in the working tree and at `b1403bcadb` (equal to Q-B1's output) |
| e | both exit 0, output equal to Q-B1's |
| f | both exit 0, output equal to Q-B1's |
| g | exit 0; `wrote tools\audit\specification_document_set.json` |
| h | exit 0; `differences 5 moves 5 text changes 0 bad 0` |
| i | exit 0; output equal to Q-B1's |
| j | exit 1; output equal to Q-B1's |
| k | exit 0; `wrote tools\audit\rulings_sort_classification.json` and `wrote ratification_surfaces\cowork_rulings_sort_surface_2026_08_16.md` |
| l | exit 0 each; JSON `differences 127 moves 127 text changes 0 bad 0`; surface `differing lines 15 bad 0` |
| m | exit 0; `the rulings sort re-derives` |

## 6. Act 5 — the evidence pin

`gen_evidence_pin_membership.py`: exit 0; `ruling records read 340`; `members 8 — pinned 6, UNRESOLVED 0`. Old against
new, exactly two differences: `counts` → `ruling_records_read` 339 → 340, and the `ruling_records_read` list gained
`records/cowork/rulings/cowork_rulings_2026_12_08_check_sort_sitting.md` and lost nothing. No addition under
`named_in_a_ruling_record_but_not_generated`. `--check`: exit 0.

## 7. Act 6 — Q-B2 against Q-B1: the STOP

Q-B2's `guard_state.json` blob `c8b3ec75e0a54463c15503e2de4701b0c66b126b` (restored afterwards). 78 runs, 61 passing,
17 failing. **Seven runs differ from Q-B1. Three are the allowed ones; four are not.**

**The three allowed differences, each exactly as act 6 states:**

1. `gen_evidence_pin_membership.py --check`: FAIL → PASS.
2. `decisions/gen_cluster_dispositions.py --verify`: FAIL in both; `cited line numbers correct: 393/467` → `464/467`;
   the 71 `LINE DRIFT … CLAUDE.md` lines gone, no line added.
3. `decisions/reaim_home_anchors.py --check`: PASS in both; `anchors drifted: 74` → `3`; the same 71 lines gone, no
   line added.

**The four differences act 6 does not allow — each PASS in Q-B1 (and in the probe's P-B1 and P-B3), FAIL in Q-B2:**

| Run | Q-B1 | Q-B2 | Q-B2's output |
|---|---|---|---|
| `gen_period_stratum_split.py --check` | 0 PASS | 1 FAIL | `FAIL: re-derivation differs from the committed artifact: …\tools\audit\period_stratum_split.json` |
| `gen_session_start_read_size.py --check` | 0 PASS | 1 FAIL | `STALE vs the measurement: session_start_read_size.json does not re-derive` |
| `gen_defense_share.py --check` | 0 PASS | 1 FAIL | `STALE vs the measurement: defense_share.json does not re-derive` |
| `gen_derivation_boot_pack.py --check` | 0 PASS | 2 FAIL | `STOP: verdict(s) for entries the derivation does not return as candidates: ['D-168', 'D-170', 'D-171', 'D-172', 'D-180', 'D-182', 'D-185', 'D-190', 'D-660']` |

No other run differs.

**Why the probe did not see them, as far as a read of the four tools shows** (a read-only look after the undo, not a
measurement). The probe's P-B3 changed only the backbone. This run also regenerated the register and three artifacts,
and each of the four tools reads one of those:

- `gen_session_start_read_size.py` measures the size of `DECISIONS.md` (its source list names it at line 145). The
  regenerated index is longer, because 83 rows now carry a longer home (`docs/rules/…` in place of `CLAUDE.md…`), so the
  committed measurement no longer re-derives. `gen_defense_share.py` divides by that measurement's totals, so it fails
  with it.
- `gen_period_stratum_split.py` reads `tools/audit/specification_document_set.json` (line 136), whose five deciding-clause
  citations act 4 step g moved.
- `gen_derivation_boot_pack.py` reads `tools/audit/rulings_sort_classification.json` and the backbone (lines 230–231).
  Its cut no longer returns nine entries — all nine among the 83 moved — for which it carries authored verdicts.

None of the four is among the six tools act 4 edits. Three of them (`gen_session_start_read_size.py`,
`gen_defense_share.py`, `gen_derivation_boot_pack.py`) are on §4's list of part 2's tools; `gen_period_stratum_split.py`
is on no list in the dispatch.

## 8. The undo

`git restore --source=HEAD --staged --worktree` was run once, naming all 22 tracked modifications other than the
permitted archive file: the backbone, `DECISIONS.md`, the nine group files, the rulings-sort surface, the six tools,
`claude_md_rule_triage.json`, `specification_document_set.json`, `rulings_sort_classification.json` and
`evidence_pin_membership.json`. Afterwards `changed_paths.py` listed 397 records, and the only tracked modification
was `tools/audit/claude_md_finer_archive.json`. `guard_state.json` stands at the committed `61b61278…`.

Before the undo, every one of the 22 trial files was written to the object store with `git hash-object -w`, so the
trial end state can be rebuilt without re-running anything. Among them: backbone `c0b0c984…`, the six tools at the
blobs in §5, and `evidence_pin_membership.json` as regenerated in act 5.

Q-B3 was not run: act 7 was not reached.

## 9. Self-check

Against `docs/rules/self_check.md`: what this run leaves on disk is R1 (three files the Cowork side wrote, landed
unchanged at the blobs the dispatch gives) and this report. The six tool edits were applied only through the edit list
and have been undone, so no tool differs from the start commit. Their diff was still re-read, from the stored blobs
(`git diff <before> <after>` for each). It does what §4 act 4 says, and nothing else. **One thing to bring forward
when the edits are next applied:** in `local_patches_check.py`, `gen_true_half_reach.py` and
`gen_specification_document_set.py`, the edit points the variable named `CLAUDE_MD` (or `CLAUDE`) at a `docs/rules/`
file but keeps the name. That does not change any result, but someone reading the code would think it reads
`CLAUDE.md`. This is reported here and not given a register row, because nothing carrying it is on disk. The scratchpad
scripts did not touch the repository. One of them, the guard comparison, crashed on its first run on a print statement;
it was corrected and re-run, and its verdicts above come from the corrected run.
