# CC instruction — the working method's stage 1, repair part 1, FIFTH RUN: the fourth run's acts with step n's expected output corrected (no swap)

> Written 2026-12-08 by the Cowork sitting started on `records/cowork/progress.md` ("Next", item 2), model
> `claude-opus-5-5`. **Checked at the objects before handover:** commits `aa430fa722` (U1 of the fourth run) and
> `c9c6cd1b0c` (its report) were read from the loose git objects, each SHA-1 recomputed, parents in order from
> `639a7cbb27`, and their trees compared down every changed path: U1 changes only `records/cowork/progress.md` (blob
> `7c2aaa22…`) and adds the fourth dispatch (blob `37587520…`); the report commit adds only the report (blob
> `4630cdb3…`). The landed `progress.md`, dispatch and report equal their blobs. The report was read in full.
> **Its diagnosis was checked at the tool and the data.** In `tools/audit/gen_derivation_boot_pack.py` (blob
> `1d10efa5…`, the start state), the two kinds of `FROZEN SOURCES:` notice about sources (the withheld-passage notice in
> `build_subject`, which `build()` calls, and the section notice in `_cut_spans`) are printed while `build()` runs,
> and `build()` runs before both the writing mode and `--check`; `main` prints the `wrote` line only
> after `build()` and `write_all()`. The first run's Q-B1 (`guard_state.json` blob `a3826f08…`) records the `--check`
> run's stdout opening with exactly seven such notices (five withheld passages that left `CLAUDE.md` for its archive, two
> on the McLeod and Rohrmeier extract), before the file-length notice that only `--check` prints. So the second
> dispatch's step n predicted a first line the tool cannot print while those notices fire; the report records every other step the run
> reached as predicted. The comparison
> script of act 2 below was run by the writer on Q-B1's own lines: it passes on the predicted output (with either
> slash, and with the seven notices reordered) and fails on the old expectation, on six notices, and on one changed
> character. The Cowork side writes this file and never runs it. **Algorithm: none.** Nothing here changes the
> analysis. **If any expected result does not appear, stop at that step and report it.** On a stop, never undo a
> commit.

## 0. What this run does, in plain words

The fourth run (`records/cc/reports/cc_report_working_method_stage1_repair_part1_fourth_run_2026_12_08.md`) refreshed
the six stale index entries, matched the baseline exactly, and did every step up to act 4 step m as predicted. At step
n it stopped because the instruction expected `gen_derivation_boot_pack.py` to print the `wrote` line first, while the
tool first prints seven `FROZEN SOURCES:` notices that the baseline already records. It undid everything.

This run does the same acts again, from the same tree, with that one expected result corrected. The six index entries
were refreshed by the fourth run, so its act 1b is not repeated; a check confirms they are still clean. **It does not
swap `CLAUDE.md` or the standing file.** Part 2 does that after this lands.

The earlier instruction files, named here once and below by these names:

- **the first dispatch:** `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_2026_12_08.md`;
- **the second dispatch:** `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_second_run_2026_12_08.md`;
- **the third dispatch:** `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_third_run_2026_12_08.md`;
- **the fourth dispatch:** `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fourth_run_2026_12_08.md`.

## 1. Rules for every act

§1 of the fourth dispatch applies unchanged: rules 1 to 5 of the first dispatch (read that section with the Read tool
before act 1), and rules 6 (the undo, with `git cat-file -p` and then `git add` for each of the ten JSON files) and 7
(restoring `guard_state.json`) of the fourth dispatch. Read §1 of the fourth dispatch with the Read tool before act 1.

**In addition, rule 8:** run each `git hash-object` and `git rev-parse` of §2 in its own call, and write every
`changed_paths.py` listing to a scratchpad file read with the Read tool (no `grep` or other filter on its output). The
fourth run did both differently once; neither changed a value, but this run keeps to the letter.

## 2. First checks, before any act

1. **This file** is your first tool call, read alone. **`CLAUDE.md`** is loaded as project memory; do not read it again.
2. **Start time:** `date -Iseconds; echo "exit:$?"`.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `c9c6cd1b0c498107140ed91abbc277adda4299ac` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fifth_run_2026_12_08.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The session-start read:** exactly as §2 check 5 of
   `records/cc/instructions/cc_instruction_working_method_stage1_landing_2026_12_08.md`, with `<the start commit>` =
   `c9c6cd1b0c…` and the same expected sizes (`STATUS.md` 12,041, `DECISIONS.md` 120,603,
   `tools/audit/nongating_apparatus_rows.json` 178,409).
6. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object` on each path below, **each in its own call**, each printing the
   value given:

   | Path | Blob | Status in `changed_paths.py` |
   |---|---|---|
   | `records/cowork/progress.md` | the blob of the file now on disk; no expected value (the Cowork side wrote it after the start commit) | modified |
   | `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fourth_run_2026_12_08.md` | `3758752040cc254f0254402c4a97ff291d54146e` | unchanged |
   | `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_third_run_2026_12_08.md` | `f71b2b71d7c0ff4f58d2b8685238d89d40aa0e58` | unchanged |
   | `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_second_run_2026_12_08.md` | `cc5d2a37d5dc4fd6f27e62566a82821ef014d691` | unchanged |
   | `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_second_run_edit_list_2026_12_08.md` | `e1bf688f14d4dcfc85f8a2452d61fb11dab6003f` | unchanged |
   | `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_edit_list_2026_12_08.md` | `1258b9450d46e37801f041e5199de5aa642e5000` | unchanged |
   | `CLAUDE.md` | `60d00376c00d133e2b673982aacf8f95e48f4093` | unchanged |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `92c9db179a129f41ca57cfdb9051da0c2b684348` | unchanged |
   | `CLAUDE_core_draft_2026_12_08.md` | `492f5d865de3d49648e2bbe3dcc98e6ac0132161` | unchanged (tracked) |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md` | `b50c2d9fb0a23dc3ea0ffb0b433340d51706a525` | unchanged (tracked) |
   | `tools/audit/decisions/backbone_decisions.json` | `b2ecb8c56c35b097300ca0655c57ce0ef7e6d39d` | unchanged |
   | `tools/audit/claude_md_rule_triage.json` | `0aa2f992be99a69e13b98cd85f63e1a3bba71744` | unchanged |
   | `tools/audit/rulings_sort_classification.json` | `374b0e75b5a132e1fce7a22560444d4d7f9b22cd` | unchanged |
   | `tools/audit/specification_document_set.json` | `fd60fd281dfbb20b5df030f1960f7ab533688661` | unchanged |
   | `tools/audit/evidence_pin_membership.json` | `b4564d238cfdee44e16a9834ae9855c2e858161b` | unchanged |
   | `tools/audit/guard_state.json` | `61b612780acb7e277dc91ddb8777800eb07d055c` | unchanged |
   | `DECISIONS.md` | `262c97c150468dd674368ff5b53ebc98ac5762d0` | unchanged |
   | `tools/audit/gen_derivation_boot_pack.py` | `1d10efa56778bda4b8a863439aacfe24cfdb076e` | unchanged |
   | `tools/audit/derivation_boot_pack.json` | `b9546f0d331a93a84bc5ba8107f6eead24db6ff5` | unchanged |
   | `tools/audit/session_start_read_size.json` | `00cbcd3654d3a47f8ecac2b0953382231ca753c0` | unchanged |
   | `tools/audit/defense_share.json` | `4aeacf1f5f0a48d4295df3978485a3461ce8d72d` | unchanged |
   | `tools/audit/period_stratum_split.json` | `23f19ac89f6abbaadb797539997201406f3e816b` | unchanged |

   Also confirm the six tools of the first dispatch's act 4 table are at their "Before" blobs (one call each). Also
   count, with the Grep tool in count mode (pattern `\r$`), the lines ending in a carriage return in each of the ten
   JSON files of the fourth dispatch's rule 6: **all ten 0** (the fourth run's report §7). A non-zero count: STOP.

   - **STOP class:** as §2 check 6 of the first dispatch, except: the allowed untracked or modified files under
     `records/` are now `progress.md` (modified), this file (untracked), and
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (untracked:
     not landed, not a stop). **No tracked modification under `tools/` is allowed except the permitted exception**
     `tools/audit/claude_md_finer_archive.json` (working tree and start commit both
     `1df4f20771b6782cbb965c293db4d445bc7ec892`).
   - **Listed, not landed, not a stop:** anything else. List it only if it differs from the fourth run's report §7
     (397 records there after its undo; **399 expected here**, `progress.md` and this file added).

## 3. The acts, in order

**Act 1 — land the two Cowork files.** Stage exactly `records/cowork/progress.md` and this file.
`changed_paths.py --staged`: exactly those two. Commit, subject `record: progress.md and the stage-1 repair, part 1,
fifth run`. Push and verify. `git show --stat`: `progress.md` modified, this file added, nothing else. Record it as
**commit V1**. `changed_paths.py`: 397 records, the only tracked modification the permitted archive file.

There is no act 1b in this run.

**Acts 2 to 8 — exactly acts 2 to 8 as the fourth dispatch's §3 gives them** (the second dispatch's acts, with the
third dispatch's items 1 to 5 and the fourth dispatch's items 1 to 5), each step with its expected result as there,
amended as follows and with no other change:

1. The commit the old files are copied from is **`c9c6cd1b0c`** in place of `639a7cbb27`. The files concerned are the
   same blobs at both: between `639a7cbb27` and `c9c6cd1b0c` only `records/cowork/progress.md`, the fourth dispatch and
   the fourth run's report changed (checked by this sitting at the two commits' trees).
2. **In act 2, also write with the Write tool, exactly, `<scratchpad>/boot_n_check.py`:**

   ```python
   import sys, json
   # python boot_n_check.py <guard_qb1.json> <step n output file>
   # Passes only if the output opens with exactly the seven "FROZEN SOURCES:" notices that Q-B1's record of
   # gen_derivation_boot_pack.py --check opens with (the same seven lines; their order is printed, not required),
   # and the line after them is the "wrote" line, with either kind of slash.
   q = json.load(open(sys.argv[1], encoding="utf-8"))
   runs = [r for r in q["runs"]
           if r["tool"] == "tools/audit/gen_derivation_boot_pack.py" and r["args"] == ["--check"]]
   if len(runs) != 1:
       print("FAIL: Q-B1 records", len(runs), "runs of that tool with --check"); sys.exit(1)
   want = [ln for ln in runs[0]["stdout"]
           if ln.startswith("FROZEN SOURCES: ") and "frozen pack file(s) would render" not in ln]
   out = open(sys.argv[2], encoding="utf-8").read().splitlines()
   head = out[:len(want)]
   nxt = out[len(want)] if len(out) > len(want) else None
   same_set = sorted(head) == sorted(want)
   ok_wrote = nxt in ("wrote tools/audit/derivation_boot_pack.json", "wrote tools\\audit\\derivation_boot_pack.json")
   print("notices in Q-B1", len(want), "same seven", same_set, "same order", head == want)
   print("next line", repr(nxt), "is the wrote line", ok_wrote)
   sys.exit(0 if (len(want) == 7 and same_set and ok_wrote) else 1)
   ```

3. **Act 4 step n is replaced by this, each in its own call; any miss: undo and STOP:**
   1. `python tools/audit/gen_derivation_boot_pack.py > "<scratchpad>/n.txt" 2>&1; echo "exit:$?"`: **exit 0.**
   2. `python "<scratchpad>/boot_n_check.py" "<scratchpad>/guard_qb1.json" "<scratchpad>/n.txt"; echo "exit:$?"`:
      **exit 0**, with the lines `notices in Q-B1 7 same seven True same order …` (record whether the order is the
      same; either is a pass) and `next line '…' is the wrote line True`.
   3. Read `<scratchpad>/n.txt` in full with the Read tool, and record in the report the per-subject lines after the
      `wrote` line.
   4. `python tools/audit/changed_paths.py > "<scratchpad>/paths_n.txt" 2>&1; echo "exit:$?"`, read with the Read tool:
      no file under `tools/audit/derivation_boot_pack/` is modified or added (as the second dispatch's step n states).

   Steps o and p follow as before. (The fourth run's report §6 records that, run read-only after its stop, step o gave
   exactly its predicted result and step p's output equalled Q-B1's. That is evidence for the writer, not a result of
   this run: both are run and checked here as written.)
4. The commits of act 7 keep the second dispatch's subjects and paths; record them as **V2** to **V5** in place of S2
   to S5.
5. The report of act 8 is
   `records/cc/reports/cc_report_working_method_stage1_repair_part1_fifth_run_2026_12_08.md`, subject
   `report: the working method's stage-1 repair, part 1, fifth run`, with everything act 8 of the second dispatch
   lists, plus the ten Grep counts of §2 check 6, the two output lines of `boot_n_check.py`, and the record count after
   act 1.

Your closing message says in short: which commits landed; whether act 2 matched the first run's baseline; whether step
n passed; whether every act 6 difference was one allowed; whether Q-B3 equalled Q-B2; and, on a stop, at which step and
why.

## 4. What this run does not do

Exactly §4 of the fourth dispatch, except that this run has no act 1b and runs `git add` only where its rules 6 and 7
and act 7's commits name a path. It does not `git add` `tools/audit/claude_md_finer_archive.json`. It does not edit
`gen_derivation_boot_pack.py` beyond the second dispatch's edit list, and it does not change what the tool prints.
