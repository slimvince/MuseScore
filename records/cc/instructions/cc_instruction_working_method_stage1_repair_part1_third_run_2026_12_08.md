# CC instruction — the working method's stage 1, repair part 1, THIRD RUN: six files back to their committed bytes, then the second run's acts 2 to 8 (no swap)

> Written 2026-12-08 by the Cowork sitting started on `records/cowork/progress.md` ("Next", item 2), model
> `claude-opus-5-5`. **Checked at the objects before handover:** commits `ec5ff71d63` (S1 of the second run) and
> `73b7ab67b2` (its report) were read from the loose git objects, each SHA-1 recomputed, parents in order from
> `4d7ae28d30`, and their trees compared down every changed path: S1 changes only `records/cowork/progress.md` and adds
> the second dispatch and its edit list; the report commit adds only the report. The landed report and `progress.md`
> equal their blobs. The report was read in full. Its diagnosis was checked at the code and the data:
> `gen_period_stratum_split.py` hashes `specification_document_set.json` with `path.read_bytes()` (its function
> `sha256_of`); the working-tree copy has 2,644 lines ending in a carriage return and a SHA-256 of `4589703b…`; with the
> carriage returns removed its SHA-256 is `b65a3932…`, the value `period_stratum_split.json` records. The repository's
> `.gitattributes` gives `*.py` `eol=lf` and leaves `*.json` under `* text=auto`, which is why `git restore` wrote the
> tools back with LF and the JSON artifacts with CRLF. The Cowork side writes this file and never runs it.
> **Algorithm: none.** Nothing here changes the analysis. **If any expected result does not appear, stop at that step
> and report it.** On a stop, never undo a commit.

## 0. What this run does, in plain words

The second run (`records/cc/reports/cc_report_working_method_stage1_repair_part1_second_run_2026_12_08.md`) stopped at
its act 2: in the baseline run, `gen_period_stratum_split.py --check` failed where it had passed in the first run's
baseline. Nothing in git caused it. The first run's undo used `git restore`, and with `core.autocrlf=true` that wrote
five JSON artifacts back to disk with CRLF line endings; both runs' restore of `tools/audit/guard_state.json` did the
same to that file. The blobs are unchanged, so git sees nothing, but the bytes on disk are no longer the bytes the
generators write, and the period-split check records a hash of the raw bytes of one of them.

This run first writes those six files back from their committed blobs, byte for byte (the blobs do not change). Then it
does acts 2 to 8 of the second dispatch
(`records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_second_run_2026_12_08.md`, **the second
dispatch**) with three changes: the start commit, the commit the old files are copied from, and the way a JSON artifact
is restored, so that no restore in this run leaves CRLF behind again. **It does not swap `CLAUDE.md` or the standing
file.** Part 2 does that after this lands.

## 1. Rules for every act

§1 of `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_2026_12_08.md` (**the first
dispatch**), rules 1 to 5, apply unchanged. Read that section with the Read tool before act 1. Rule 6 (the undo) is
replaced by rule 6 below, and rule 7 is added.

6. **The undo, wherever a step says "undo and STOP":** first, exactly rule 6 of the first dispatch (one `git restore
   --source=HEAD --staged --worktree` naming every tracked modification except `tools/audit/claude_md_finer_archive.json`).
   Then, for each of **the ten JSON files** below that was among the restored paths, one call each:
   `git cat-file -p HEAD:<path> > <path>; echo "exit:$?"`. Confirm with the Grep tool that each such file has no line
   ending in a carriage return (pattern `\r$`, count mode: 0), and with `changed_paths.py` that no tracked modification
   is left but the permitted archive file. Then write the report (act 8) and push it. Commits already made stand.

   **The ten JSON files:** `tools/audit/decisions/backbone_decisions.json`, `tools/audit/claude_md_rule_triage.json`,
   `tools/audit/specification_document_set.json`, `tools/audit/rulings_sort_classification.json`,
   `tools/audit/evidence_pin_membership.json`, `tools/audit/session_start_read_size.json`,
   `tools/audit/defense_share.json`, `tools/audit/derivation_boot_pack.json`, `tools/audit/period_stratum_split.json`,
   `tools/audit/guard_state.json`.

7. **Wherever the first or second dispatch says to restore `guard_state.json`** (after each guard run in acts 2 and 6,
   and in act 7 when Q-B3 differs from Q-B2), do instead:
   `git cat-file -p HEAD:tools/audit/guard_state.json > tools/audit/guard_state.json; echo "exit:$?"`, then confirm with
   the Grep tool that it has no line ending in a carriage return. Never `git restore` it.

   *Why rules 6 and 7:* `git restore` and `git checkout` pass a file through the line-ending conversion; `git cat-file -p`
   writes the blob's bytes unchanged. The markdown files (`DECISIONS.md`, the group files, the rulings-sort surface) are
   restored by `git restore` as before, because CRLF is their standing state on disk and the session-start size check
   expects it.

## 2. First checks, before any act

1. **This file** is your first tool call, read alone. **`CLAUDE.md`** is loaded as project memory; do not read it again.
2. **Start time:** `date -Iseconds; echo "exit:$?"`.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `73b7ab67b245b15ad22c000d9400c12bccbfb95b` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_third_run_2026_12_08.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The session-start read:** exactly as §2 check 5 of
   `records/cc/instructions/cc_instruction_working_method_stage1_landing_2026_12_08.md`, with `<the start commit>` =
   `73b7ab67b2…` and the same expected sizes (`STATUS.md` 12,041, `DECISIONS.md` 120,603,
   `tools/audit/nongating_apparatus_rows.json` 178,409).
6. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object` on each path below, **each in its own call**, each printing the
   value given:

   | Path | Blob | Status |
   |---|---|---|
   | `records/cowork/progress.md` | the blob of the file now on disk; no expected value (the Cowork side wrote it after the start commit) | modified |
   | `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_second_run_2026_12_08.md` | `cc5d2a37d5dc4fd6f27e62566a82821ef014d691` | unchanged |
   | `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_second_run_edit_list_2026_12_08.md` | `e1bf688f14d4dcfc85f8a2452d61fb11dab6003f` | unchanged |
   | `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_edit_list_2026_12_08.md` | `1258b9450d46e37801f041e5199de5aa642e5000` | unchanged |
   | `CLAUDE.md` | `60d00376c00d133e2b673982aacf8f95e48f4093` | unchanged |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `92c9db179a129f41ca57cfdb9051da0c2b684348` | unchanged |
   | `CLAUDE_core_draft_2026_12_08.md` | `492f5d865de3d49648e2bbe3dcc98e6ac0132161` | unchanged (tracked) |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md` | `b50c2d9fb0a23dc3ea0ffb0b433340d51706a525` | unchanged (tracked) |
   | `tools/audit/decisions/backbone_decisions.json` | `b2ecb8c56c35b097300ca0655c57ce0ef7e6d39d` | unchanged |
   | `DECISIONS.md` | `262c97c150468dd674368ff5b53ebc98ac5762d0` | unchanged |
   | `tools/audit/evidence_pin_membership.json` | `b4564d238cfdee44e16a9834ae9855c2e858161b` | unchanged |
   | `tools/audit/claude_md_rule_triage.json` | `0aa2f992be99a69e13b98cd85f63e1a3bba71744` | unchanged |
   | `tools/audit/specification_document_set.json` | `fd60fd281dfbb20b5df030f1960f7ab533688661` | unchanged |
   | `tools/audit/rulings_sort_classification.json` | `374b0e75b5a132e1fce7a22560444d4d7f9b22cd` | unchanged |
   | `tools/audit/guard_state.json` | `61b612780acb7e277dc91ddb8777800eb07d055c` | unchanged |
   | `tools/audit/gen_derivation_boot_pack.py` | `1d10efa56778bda4b8a863439aacfe24cfdb076e` | unchanged |
   | `tools/audit/derivation_boot_pack.json` | `b9546f0d331a93a84bc5ba8107f6eead24db6ff5` | unchanged |
   | `tools/audit/session_start_read_size.json` | `00cbcd3654d3a47f8ecac2b0953382231ca753c0` | unchanged |
   | `tools/audit/defense_share.json` | `4aeacf1f5f0a48d4295df3978485a3461ce8d72d` | unchanged |
   | `tools/audit/period_stratum_split.json` | `23f19ac89f6abbaadb797539997201406f3e816b` | unchanged |

   Also confirm the six tools of the first dispatch's act 4 table are at their "Before" blobs (one call each).

   - **STOP class:** as §2 check 6 of the first dispatch, except that the allowed untracked or modified files under
     `records/` are now `progress.md` (modified), this file (untracked), and
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (untracked:
     not landed, not a stop). The permitted exception `tools/audit/claude_md_finer_archive.json` stands as there
     (working tree and start commit both `1df4f20771b6782cbb965c293db4d445bc7ec892`).
   - **Listed, not landed, not a stop:** anything else. List it only if it differs from the second run's report §5
     (397 records there after its stop; 399 expected here, `progress.md` and this file added).

## 3. The acts, in order

**Act 1 — land the two Cowork files.** Stage exactly `records/cowork/progress.md` and this file.
`changed_paths.py --staged`: exactly those two. Commit, subject `record: progress.md and the stage-1 repair, part 1,
third run`. Push and verify. `git show --stat`: `progress.md` modified, this file added, nothing else. Record it as
**commit T1**.

**Act 1b — the six files back to their committed bytes.** First, with the Grep tool in count mode, pattern `\r$`, count
the lines ending in a carriage return in each of the ten JSON files of rule 6, and record the ten counts. **Expected,
from the second run's report §4:** `backbone_decisions.json` 22,560; `claude_md_rule_triage.json` 743;
`rulings_sort_classification.json` 9,433; `specification_document_set.json` 2,644; `evidence_pin_membership.json` 700;
`guard_state.json` 1,849; the other four 0. A different non-zero count: list it, not a stop. A non-zero count in one
of the four expected at 0: STOP (T1 stands).

Then, one call each, for the six with a non-zero count:

```
git cat-file -p HEAD:tools/audit/decisions/backbone_decisions.json > tools/audit/decisions/backbone_decisions.json; echo "exit:$?"
git cat-file -p HEAD:tools/audit/claude_md_rule_triage.json > tools/audit/claude_md_rule_triage.json; echo "exit:$?"
git cat-file -p HEAD:tools/audit/rulings_sort_classification.json > tools/audit/rulings_sort_classification.json; echo "exit:$?"
git cat-file -p HEAD:tools/audit/specification_document_set.json > tools/audit/specification_document_set.json; echo "exit:$?"
git cat-file -p HEAD:tools/audit/evidence_pin_membership.json > tools/audit/evidence_pin_membership.json; echo "exit:$?"
git cat-file -p HEAD:tools/audit/guard_state.json > tools/audit/guard_state.json; echo "exit:$?"
```

**Expected after:** each exit 0; the Grep count for each of the ten is 0; `git hash-object` on each of the six prints
the blob the table in §2 check 6 gives; `changed_paths.py` lists 397 records, the same as the second run's report §5
(no new tracked modification). Otherwise STOP (T1 stands; the six files hold their committed blobs
either way, so nothing needs undoing).

**Acts 2 to 8 — exactly acts 2 to 8 of the second dispatch**, each step with its expected result as there, with these
changes and no others:

1. Wherever the second dispatch names `4d7ae28d30` as the commit old files are copied from (act 3 steps 1 to 4 and 6,
   act 4 step 2, act 5), or the first dispatch steps it points at name `b1403bcadb` for that purpose, use
   **`73b7ab67b2`** instead. The files concerned are the same blobs at all three: between `b1403bcadb` and
   `73b7ab67b2` only files under `records/` changed (checked commit by commit, by this sitting and the one before).
2. Restoring `guard_state.json` (acts 2, 6 and 7) follows rule 7 above; the undo follows rule 6 above.
3. In act 2, **expected: no run differs** from the first run's Q-B1 (`guard_state.json` blob
   `a3826f08aff1c5e9c745551fbb5ac3e6cd75c60c`); in particular `gen_period_stratum_split.py --check` is PASS again. Any
   run that passes there and fails here: STOP (T1 stands). As in act 2 of the first dispatch, a longer stderr list for
   `gen_filing_convention_application.py --check` (FAIL in both) naming record files landed since is listed, not a stop;
   any other difference: list it.
4. The commits of act 7 keep the second dispatch's subjects and paths; record them as **T2** to **T5** in place of S2 to
   S5.
5. The report of act 8 is
   `records/cc/reports/cc_report_working_method_stage1_repair_part1_third_run_2026_12_08.md`, subject
   `report: the working method's stage-1 repair, part 1, third run`, with everything act 8 of the second dispatch lists,
   plus act 1b's twenty Grep counts (ten before, ten after) and the six `git hash-object` results.

Your closing message says in short: which commits landed; whether act 2 matched the first run's baseline; whether every
act 6 difference was one allowed; and, on a stop, at which step and why.

## 4. What this run does not do

Exactly §4 of the second dispatch, and in addition: it changes no blob by act 1b; it does not touch `.gitattributes`
or `core.autocrlf`; and it does not rewrite any markdown file's line endings.
