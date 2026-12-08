# CC instruction — the working method's stage 1, repair part 1, FOURTH RUN: refresh six index entries, then the second run's acts 2 to 8 (no swap)

> Written 2026-12-08 by the Cowork sitting started on `records/cowork/progress.md` ("Next", item 2), model
> `claude-opus-5-5`. **Checked at the objects before handover:** commits `6d81c04776` (T1 of the third run) and
> `639a7cbb27` (its report) were read from the loose git objects, each SHA-1 recomputed, parents in order from
> `73b7ab67b2`, and their trees compared down every changed path: T1 changes only `records/cowork/progress.md` and adds
> the third dispatch (blob `f71b2b71…`); the report commit adds only the report (blob `95a17ae5…`). The landed report,
> dispatch and `progress.md` equal their blobs. The report was read in full. **Its diagnosis was checked at git's
> source** (`read-cache.c`, function `ie_modified`): when only a file's content is flagged as changed and the size
> stored in its index entry is not zero, git reports the file modified **without reading it**; it compares content only
> when the stored size is zero. The index still holds the CRLF sizes that the earlier `git restore` recorded, and the
> files now have the blobs' LF sizes, so git reports them modified though their content is the committed blob. The same
> path is taken by `git update-index --refresh`, so that would not clear it; `git add` re-hashes the file and records
> its present size. The repository's `.git/config` sets neither `core.autocrlf` nor `core.safecrlf` (both come from the
> user-level or system configuration), so act 1b checks `core.safecrlf` before any `git add`. The Cowork side writes this
> file and never runs it. **Algorithm: none.** Nothing here changes the analysis. **If any expected result does not
> appear, stop at that step and report it.** On a stop, never undo a commit.

## 0. What this run does, in plain words

The third run (`records/cc/reports/cc_report_working_method_stage1_repair_part1_third_run_2026_12_08.md`) wrote six
JSON files back from their committed blobs, which worked: each now hashes to its committed blob and has no carriage
return. But git's index still holds the size each file had when it was CRLF, so `changed_paths.py` lists the six as
modified (403 records, not 397), and the run stopped as told.

This run first runs `git add` on exactly those six paths. That stores the same blob (nothing is staged against the
current commit) and records the files' present size in the index, after which git no longer lists them. Then it does
acts 2 to 8 of the second dispatch
(`records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_second_run_2026_12_08.md`, **the second
dispatch**), with the changes the third dispatch
(`records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_third_run_2026_12_08.md`, **the third
dispatch**) made to them, and one more: **every JSON restore is followed by `git add` of that path**, because the third
dispatch's own undo (a `git restore`, then `git cat-file -p`) would leave the same stale size behind. **It does not swap
`CLAUDE.md` or the standing file.** Part 2 does that after this lands.

## 1. Rules for every act

§1 of `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_2026_12_08.md` (**the first
dispatch**), rules 1 to 5, apply unchanged; rule 3 permits `git add` on an explicit path. Read that section with the
Read tool before act 1. Rules 6 and 7 below replace rule 6 of the first dispatch and rules 6 and 7 of the third.

6. **The undo, wherever a step says "undo and STOP":** first, exactly rule 6 of the first dispatch (one `git restore
   --source=HEAD --staged --worktree` naming every tracked modification except `tools/audit/claude_md_finer_archive.json`).
   Then, for each of **the ten JSON files** below that was among the restored paths, two calls, in this order:
   `git cat-file -p HEAD:<path> > <path>; echo "exit:$?"`, then `git add <path>; echo "exit:$?"`. Confirm with the
   Grep tool that each such file has no line ending in a carriage return (pattern `\r$`, count mode: 0), with
   `changed_paths.py --staged` that nothing is staged, and with `changed_paths.py` that no tracked modification is left
   but the permitted archive file. Then write the report (act 8) and push it. Commits already made stand.

   **The ten JSON files:** `tools/audit/decisions/backbone_decisions.json`, `tools/audit/claude_md_rule_triage.json`,
   `tools/audit/specification_document_set.json`, `tools/audit/rulings_sort_classification.json`,
   `tools/audit/evidence_pin_membership.json`, `tools/audit/session_start_read_size.json`,
   `tools/audit/defense_share.json`, `tools/audit/derivation_boot_pack.json`, `tools/audit/period_stratum_split.json`,
   `tools/audit/guard_state.json`.

7. **Wherever the first or second dispatch says to restore `guard_state.json`** (after each guard run in acts 2 and 6,
   and in act 7 when Q-B3 differs from Q-B2), do instead, two calls:
   `git cat-file -p HEAD:tools/audit/guard_state.json > tools/audit/guard_state.json; echo "exit:$?"`, then
   `git add tools/audit/guard_state.json; echo "exit:$?"`. Confirm with the Grep tool that it has no line ending in a
   carriage return, and with `changed_paths.py` that it is not listed. Never `git restore` it.

   *Why the `git add`:* `git cat-file -p` writes the blob's bytes unchanged, but leaves the index entry with whatever size
   the file had before; where that was the CRLF size, git reports the file modified without reading it. `git add`
   re-hashes the file (the same blob) and records its present size. The markdown files (`DECISIONS.md`, the group files,
   the rulings-sort surface) are restored by `git restore` alone, as before: CRLF is their standing state on disk, git
   writes and records them consistently, and the session-start size check expects it.

## 2. First checks, before any act

1. **This file** is your first tool call, read alone. **`CLAUDE.md`** is loaded as project memory; do not read it again.
2. **Start time:** `date -Iseconds; echo "exit:$?"`.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `639a7cbb277be27d5918730b41bc18dc4d61578f` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fourth_run_2026_12_08.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The session-start read:** exactly as §2 check 5 of
   `records/cc/instructions/cc_instruction_working_method_stage1_landing_2026_12_08.md`, with `<the start commit>` =
   `639a7cbb27…` and the same expected sizes (`STATUS.md` 12,041, `DECISIONS.md` 120,603,
   `tools/audit/nongating_apparatus_rows.json` 178,409).
6. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object` on each path below, **each in its own call**, each printing the
   value given:

   | Path | Blob | Status in `changed_paths.py` |
   |---|---|---|
   | `records/cowork/progress.md` | the blob of the file now on disk; no expected value (the Cowork side wrote it after the start commit) | modified |
   | `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_third_run_2026_12_08.md` | `f71b2b71d7c0ff4f58d2b8685238d89d40aa0e58` | unchanged |
   | `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_second_run_2026_12_08.md` | `cc5d2a37d5dc4fd6f27e62566a82821ef014d691` | unchanged |
   | `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_second_run_edit_list_2026_12_08.md` | `e1bf688f14d4dcfc85f8a2452d61fb11dab6003f` | unchanged |
   | `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_edit_list_2026_12_08.md` | `1258b9450d46e37801f041e5199de5aa642e5000` | unchanged |
   | `CLAUDE.md` | `60d00376c00d133e2b673982aacf8f95e48f4093` | unchanged |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `92c9db179a129f41ca57cfdb9051da0c2b684348` | unchanged |
   | `CLAUDE_core_draft_2026_12_08.md` | `492f5d865de3d49648e2bbe3dcc98e6ac0132161` | unchanged (tracked) |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md` | `b50c2d9fb0a23dc3ea0ffb0b433340d51706a525` | unchanged (tracked) |
   | `tools/audit/decisions/backbone_decisions.json` | `b2ecb8c56c35b097300ca0655c57ce0ef7e6d39d` | modified (stale index size) |
   | `tools/audit/claude_md_rule_triage.json` | `0aa2f992be99a69e13b98cd85f63e1a3bba71744` | modified (stale index size) |
   | `tools/audit/rulings_sort_classification.json` | `374b0e75b5a132e1fce7a22560444d4d7f9b22cd` | modified (stale index size) |
   | `tools/audit/specification_document_set.json` | `fd60fd281dfbb20b5df030f1960f7ab533688661` | modified (stale index size) |
   | `tools/audit/evidence_pin_membership.json` | `b4564d238cfdee44e16a9834ae9855c2e858161b` | modified (stale index size) |
   | `tools/audit/guard_state.json` | `61b612780acb7e277dc91ddb8777800eb07d055c` | modified (stale index size) |
   | `DECISIONS.md` | `262c97c150468dd674368ff5b53ebc98ac5762d0` | unchanged |
   | `tools/audit/gen_derivation_boot_pack.py` | `1d10efa56778bda4b8a863439aacfe24cfdb076e` | unchanged |
   | `tools/audit/derivation_boot_pack.json` | `b9546f0d331a93a84bc5ba8107f6eead24db6ff5` | unchanged |
   | `tools/audit/session_start_read_size.json` | `00cbcd3654d3a47f8ecac2b0953382231ca753c0` | unchanged |
   | `tools/audit/defense_share.json` | `4aeacf1f5f0a48d4295df3978485a3461ce8d72d` | unchanged |
   | `tools/audit/period_stratum_split.json` | `23f19ac89f6abbaadb797539997201406f3e816b` | unchanged |

   Also confirm the six tools of the first dispatch's act 4 table are at their "Before" blobs (one call each). Also
   count, with the Grep tool in count mode (pattern `\r$`), the lines ending in a carriage return in each of the ten JSON
   files of rule 6: **all ten 0** (the third run's report §3, "After"). A non-zero count: STOP.

   - **STOP class:** as §2 check 6 of the first dispatch, except: the allowed untracked or modified files under
     `records/` are now `progress.md` (modified), this file (untracked), and
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (untracked:
     not landed, not a stop); and the six JSON files marked "stale index size" in the table above are allowed as
     tracked modifications under `tools/`, **only** if each hashes to the blob given. The permitted exception
     `tools/audit/claude_md_finer_archive.json` stands as there (working tree and start commit both
     `1df4f20771b6782cbb965c293db4d445bc7ec892`).
   - **Listed, not landed, not a stop:** anything else. List it only if it differs from the third run's report §5
     (403 records there after its stop; **405 expected here**, `progress.md` and this file added).

## 3. The acts, in order

**Act 1 — land the two Cowork files.** Stage exactly `records/cowork/progress.md` and this file.
`changed_paths.py --staged`: exactly those two. Commit, subject `record: progress.md and the stage-1 repair, part 1,
fourth run`. Push and verify. `git show --stat`: `progress.md` modified, this file added, nothing else. Record it as
**commit U1**. `changed_paths.py`: 403 records.

**Act 1b — refresh the six index entries.**

1. `git config --get core.safecrlf; echo "exit:$?"`. **Expected:** no value and `exit:1` (unset), or the value `warn`
   or `false`. If the value is `true`: STOP (U1 stands) — with it, `git add` refuses a file whose line endings the
   configured conversion would change, and this act's method does not apply.
2. Then, one call each:

   ```
   git add tools/audit/decisions/backbone_decisions.json; echo "exit:$?"
   git add tools/audit/claude_md_rule_triage.json; echo "exit:$?"
   git add tools/audit/rulings_sort_classification.json; echo "exit:$?"
   git add tools/audit/specification_document_set.json; echo "exit:$?"
   git add tools/audit/evidence_pin_membership.json; echo "exit:$?"
   git add tools/audit/guard_state.json; echo "exit:$?"
   ```

   Each exits 0. A warning that LF will be replaced by CRLF the next time git touches the file is expected and is not
   a stop (it describes a checkout, not this act); record it.

**Expected after:** `changed_paths.py --staged` lists nothing (the same blobs as the current commit, so nothing is
staged); `git hash-object` on each of the six prints the blob the table in §2 check 6 gives; the Grep count for each of
the ten JSON files is 0; `changed_paths.py` lists **397 records**, the six no longer among them. Otherwise STOP (U1
stands; the six files hold their committed blobs either way, so nothing needs undoing).

**Acts 2 to 8 — exactly acts 2 to 8 of the second dispatch**, each step with its expected result as there, with the
changes the third dispatch's §3 makes to them (its items 1 to 5), amended as follows and with no other change:

1. The commit the old files are copied from is **`639a7cbb27`** in place of `73b7ab67b2` (third dispatch, item 1). The
   files concerned are the same blobs at both: between `73b7ab67b2` and `639a7cbb27` only files under `records/`
   changed (checked by this sitting at the two commits' trees).
2. Restoring `guard_state.json` (acts 2, 6 and 7) follows rule 7 of this file; the undo follows rule 6 of this file.
3. In act 2, **expected: no run differs** from the first run's Q-B1 (`guard_state.json` blob
   `a3826f08aff1c5e9c745551fbb5ac3e6cd75c60c`); in particular `gen_period_stratum_split.py --check` is PASS again
   (third dispatch, item 3, unchanged, including what is listed rather than a stop).
4. The commits of act 7 keep the second dispatch's subjects and paths; record them as **U2** to **U5** in place of S2
   to S5.
5. The report of act 8 is
   `records/cc/reports/cc_report_working_method_stage1_repair_part1_fourth_run_2026_12_08.md`, subject
   `report: the working method's stage-1 repair, part 1, fourth run`, with everything act 8 of the second dispatch
   lists, plus act 1b's `core.safecrlf` output, the six `git add` outputs, the `--staged` listing, the six
   `git hash-object` results, the ten Grep counts and the record count after.

Your closing message says in short: which commits landed; whether act 1b cleared the six; whether act 2 matched the
first run's baseline; whether every act 6 difference was one allowed; and, on a stop, at which step and why.

## 4. What this run does not do

Exactly §4 of the second dispatch, and in addition: act 1b changes no blob and stages no change; it does not touch
`.gitattributes`, `core.autocrlf` or `core.safecrlf`; it does not rewrite any markdown file's line endings; and it does
not `git add` `tools/audit/claude_md_finer_archive.json` (listed as modified with its working tree and committed blob
equal, which may be the same stale-size effect; that is not established here and is left as it stands).
