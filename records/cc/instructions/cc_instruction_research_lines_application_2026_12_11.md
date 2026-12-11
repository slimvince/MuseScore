# CC instruction — the research lines written into the six specification files, 2026-12-11: this step's files landed, the applier form applied with both check scripts, the ms-antigravity repository's untracked files committed, guard runs at start and end

> Written 2026-12-11 by the Cowork session started 08:46 on `records/cowork/progress.md` ("Who does what", item 1),
> model `claude-opus-5-5`, effort medium, **for Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium**: a
> mechanical run with every result predicted below, so a stronger model would add nothing (R8 of the working-method
> redesign; the rulings log, 2026-12-09, 22:42). It carries out the ruling of 2026-12-09, 22:21 ("Claude Code applies
> the list in one run with the placement procedure's step 4 checking script") and the ruling of 2026-12-11, 09:05 in
> `records/cowork/rulings/cowork_rulings_log.md` (every untracked file of `C:\s\ms-antigravity` committed and pushed).
> **Checked before handover:** every blob in §2 was computed on the user's computer from the files as they stand; the
> applier, `reading_pass/tools/check_applied_research_lines.py` and `reading_pass/tools/research_pointer_check.py` were
> run by the Cowork side on copies of the six specification files at the start commit, outside the repository, and
> gave the results predicted in act 2; the ms-antigravity file list was read there with `git ls-files`. The script of
> act 0 was computed from this file's own code block. The Cowork side writes this file, never runs it, and does not
> touch it or any file it names while it runs. **Algorithm: none.** The inserted lines are documentation only:
> pointers from the specifications to the research rows, and open-question texts and §8.7 candidate listings the user
> ruled on 2026-12-10. **If any expected result does not appear, stop at that step and report it.** On a stop, never
> undo a commit.

## 0. What this run does, in plain words

1. **Act 0.** Runs the guard runner once at the start, keeps a copy of its result, and restores `guard_state.json`.
2. **Act 1.** Lands the Cowork side's files of this step in one commit (24 paths, this file among them).
3. **Act 2.** Applies `reading_pass/research_edit_list_2026_12_10_applier.md` (140 edits) to the six specification
   files with `tools/audit/stretch_verify/apply_edit_list.py`, runs both check scripts, and commits the six files.
4. **Act 3.** In the separate repository `C:\s\ms-antigravity` (its own git history, remote
   `https://github.com/slimvince/ms-antigravity.git`, branch `main`), commits every untracked file (236: the folders
   `academia_chat_2026_12_04`, `academia_chat_2026_12_09`, `academia_chat_2026_12_09_2` and 53 PDF files under
   `external_documents/`) and pushes to its `main`. Nothing tracked there changes.
5. **Act 4.** Runs the guard runner again and compares it with act 0's copy. Equal: commits `guard_state.json` if it
   differs from the committed one. Not equal: restores it, regenerates nothing, and reports the differences.
6. **Act 5.** Writes the report and lands it.

**What the application makes stale — established by the writing side, checked by act 4.** Of the tools the guard runs,
three name `FRAMEWORK.md` or a specification file in their source (a text search of the sources, not a reading of
every tool): `tools/audit/gen_derivation_boot_pack.py` (its member
7 takes `FRAMEWORK.md` §5 and §9 by four headings and removes three passages by anchor; on the copies after
application each heading and each anchor still occurs exactly once, and its subjects are frozen, as the run of
`records/cc/instructions/cc_instruction_coherence_review_application_run_resumed_2026_12_08.md` §0 states); `tools/audit/gen_withheld_family_reading.py` (reads
`FRAMEWORK.md` from a pinned git blob); `tools/audit/gen_status_batch_bound.py` (names `FRAMEWORK.md` once). The tools
the same search found walking the tree (`os.walk`, `glob`, `rglob`) walk the disk, where every landed file already
stands at act 0. **Expected: act 4 equals act 0.**
A difference is not regenerated here: which artifact moved, and whether its tool's writing form may run, is for the
Cowork side to establish (a writing form of a tool not checked for it can overwrite a frozen record, the reason given
in that same §0).

## 1. Rules for every act

Rules 1, 2, 3 and 5 of §1 of `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_2026_12_08.md`
apply, and rule 4's first three sentences (the guard runner's 600000 ms timeout; no tool listed under
`historical_records` in `tools/audit/guard_state.json`, in any form; a tool in writing mode only where an act below
names it). Rule 7 of §1 of `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fourth_run_2026_12_08.md`
(restoring `guard_state.json`) applies, and rule 8 of
`records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fifth_run_2026_12_08.md` applies. Read those
three §1 sections with the Read tool before act 0. **No tool is edited in this run**; the applier and both check
scripts are run, never edited.

**In the ms-antigravity repository** (act 3 and §2 check 6): every git command is `git -C "C:/s/ms-antigravity" …`;
never `git status` there either (use `git -C "C:/s/ms-antigravity" ls-files --others --exclude-standard` and
`git -C "C:/s/ms-antigravity" ls-files -m`, each into a scratchpad file read with the Read tool); stage by explicit
path only; the push is `git -C "C:/s/ms-antigravity" push origin main; echo "exit:$?"`. If the shell guard refuses a
command there, report it and STOP that act (act 4 and act 5 still run).

**Four orders from `cowork_audit_protocol.md`, carried because this run does not read it:** (i) this file is pinned
with `git hash-object -w` (§2 check 4) and read from that pin if read again; (ii) the report's self-check covers all
five items: the guiding principles touched and conformance; the conventions (American English, no self-invented
labels, music-theory words in their musical sense only); every number cited to its object; the file-tools rule; the
uncertainty of each comparison (#24; every comparison here is an exact equality); (iii) every number in the report is
read at its object in this session with the command named, never copied from this file; (iv) this file's banner
records its check (above).

## 2. First checks, before any act

1. **This file** is your first tool call, read alone. `CLAUDE.md` is loaded as project memory; do not read it again.
2. **Start time:** `date -Iseconds; echo "exit:$?"`.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `b9c67fe362628c10cce791f5826dfcdd89c5820c` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_research_lines_application_2026_12_11.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object <path>` on each path in the table, each in its own call; every one
   must print the blob shown. The status column is what `changed_paths.py` must list.

   | Path | Blob on disk | Status |
   |---|---|---|
   | `records/cowork/progress.md` | `b5b003ddd94f4681b34b9d18bfe310c4c3fe8ce4` | modified |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `30292529d2277abc288898c71bedc64f7608253f` | modified |
   | `records/cowork/rulings/cowork_rulings_log.md` | `fc71c2bae80560da54c6fae9bd6a873b98e610b7` | modified |
   | `cowork_research_placement_procedure_2026_12_02.md` | `c90510965e6206252568d92913d3f8ff8d6c4322` | modified |
   | `reading_pass/research_ledger.md` | `75603fb18383e31a76450b2c6462978f4f10b016` | modified |
   | `reading_pass/research_sorting.md` | `f27973c37985063a39dc7c980cef3c6fbc23def6` | modified |
   | `reading_pass/tools/gen_research_ledger.py` | `54dd4287f892880bc14ed73a1187f44daf8e0f11` | modified |
   | `records/cowork/progress_full_before_consolidation_2026_12_11.md` | `3db4fd8e7d6eb631fc46fb78ac97f1986585c000` | untracked |
   | `reading_pass/research_edit_list_2026_12_10.md` | `b4f63e120e25d5fa6462e6d22801e8e1ba50cf89` | untracked |
   | `reading_pass/research_edit_list_2026_12_10_applier.md` | `d96e0a1748144666b4f1bdcf6ed0d5e70a3ea84d` | untracked |
   | `reading_pass/research_edit_list_check_2026_12_10.md` | `d2c55e9477d7dd0202612385b39f8095c3b3b84e` | untracked |
   | `reading_pass/research_edit_list_hand_decisions.tsv` | `99f86c4f0d2a7956d077bb56b2a12dc6c11edf7b` | untracked |
   | `reading_pass/research_measurement_list_2026_12_10.md` | `462c4f1b86bb6f735d151af2293d6b791a63291b` | untracked |
   | `reading_pass/research_measurement_list_chapter5.tsv` | `b000cdbd7309a3a8b66288a69c161f8aa440ecc8` | untracked |
   | `reading_pass/research_measurement_list_check_2026_12_10.md` | `604be2531c52166feb16e4145813bff1ede27639` | untracked |
   | `reading_pass/research_sorting_recheck_2026_12_09.md` | `548965db5a15f476e43f6c954bcc6c1dc387f596` | untracked |
   | `reading_pass/research_sorting_spot_check_2026_12_09.md` | `670870d41464464a9e4cae07fe45531e595e9825` | untracked |
   | `reading_pass/tools/check_applied_research_lines.py` | `70fadc32dbd094af7d35373855a0cec74923e457` | untracked |
   | `reading_pass/tools/gen_research_edit_list.py` | `efc52e11d53d189d9aed09caa40e564711ea95ae` | untracked |
   | `reading_pass/tools/gen_research_measurement_list.py` | `7e13a9b900ec227e10e76721fcd1104bbddf1865` | untracked |
   | `reading_pass/tools/recheck_packet.py` | `63b9cd4909028eb8f668feede6050fd64716d784` | untracked |
   | `reading_pass/tools/research_pointer_check.py` | `b88b136dcc9c9da772e100763c98575768b240f9` | untracked |
   | `reading_pass/tools/spot_check_sample_2026_12_09.py` | `9141862c0eec5972e318d31c4400c079b70cd556` | untracked |
   | `records/cc/instructions/cc_instruction_research_lines_application_2026_12_11.md` (this file) | the pin of check 4 | untracked |

   For the seven rows marked *modified*, the start commit's blob differs (no check needed). The six specification
   files, each `git hash-object` and `git rev-parse b9c67fe362:<path>` in its own call, both printing:

   | Specification file | Blob at the start commit and on disk |
   |---|---|
   | `FRAMEWORK.md` | `7e982cde5ce6e12184a7864521e7b8e964c6d3ac` |
   | `cowork_derived_specification_l0_l1_2026_09_03.md` | `d5fb465418e0adf47965e23557365b2f101d8cee` |
   | `cowork_derived_specification_l2_2026_10_10.md` | `699436cf14e377fc0c67b2721c54f1efc6fc038c` |
   | `cowork_derived_specification_l3_2026_11_08.md` | `1971025450b5b165f223da26eeda47568a5f505f` |
   | `cowork_derived_specification_voice_leading_axis_2026_12_02.md` | `157413fabb74bfafdc7ffe74025fe2afe98a1fc2` |
   | `cowork_derived_specification_measurement_design_2026_12_09.md` | `52748629b8392b1b6c0970de232b71c5a14688a4` |

   - **STOP class:** any tracked modification other than the seven *modified* rows above and
     `tools/audit/claude_md_finer_archive.json`; that archive file at a blob other than
     `1df4f20771b6782cbb965c293db4d445bc7ec892`; any blob above that differs; any untracked file under
     `records/cowork/` or `records/cc/reports/` not in the table; any untracked file under `records/cc/instructions/`
     other than this file and
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (untracked,
     never touched, not a STOP).
   - **Listed, not landed, not a STOP:** every other untracked path (under `scratch_artifacts/`, `Claude outputs/` and
     the rest). Report their number; it has no expected value.
6. **The ms-antigravity repository:** `git -C "C:/s/ms-antigravity" rev-parse HEAD origin/main; echo "exit:$?"`: both
   `8ce517e56fa6b87f7151c21d50586b6301d78eec`; `git -C "C:/s/ms-antigravity" branch --show-current; echo "exit:$?"`:
   `main`; `ls-files -m` (as §1 says): empty; `ls-files --others --exclude-standard` into
   `<scratchpad>/ag_untracked.txt`: 236 lines, of which 80 begin `academia_chat_2026_12_04/`, 5
   `academia_chat_2026_12_09/`, 98 `academia_chat_2026_12_09_2/` and 53 `external_documents/` (count with the Grep tool,
   count mode, on the scratchpad file). Otherwise STOP before act 3 (acts 0 to 2 still run; act 3 is skipped).

## 3. The acts, in order

**Act 0 — the guard run at the start (nothing committed).**

1. Write with the Write tool, exactly, `<scratchpad>/cmp_guard.py` below (it ends with one line feed after its last
   line). `git hash-object "<scratchpad>/cmp_guard.py"` must print `ee0d0089cc41b0085657d42c91c9d65b3c664eff`;
   otherwise STOP.

```python
import sys, json
# python cmp_guard.py <start guard_state> <end guard_state>: exit 0 only if every run and every top-level field is equal
a = json.load(open(sys.argv[1], encoding="utf-8")); b = json.load(open(sys.argv[2], encoding="utf-8"))
def key(r): return (r["tool"], tuple(r["args"]))
bad = []
if [key(r) for r in a["runs"]] != [key(r) for r in b["runs"]]: bad.append(("run list", "differs"))
else:
    for x, y in zip(a["runs"], b["runs"]):
        if x != y: bad.append(("run differs", key(x), [k for k in sorted(set(x) | set(y)) if x.get(k) != y.get(k)]))
for k in sorted(set(a) | set(b)):
    if k != "runs" and a.get(k) != b.get(k): bad.append(("top level", k))
for x in bad: print("DIFF", x)
s = b["summary"]
print("runs", len(a["runs"]), "->", len(b["runs"]), "summary", s["run"], s["passing"], s["failing"], s["historical_records"], "differences", len(bad))
sys.exit(1 if bad else 0)
```

2. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_s_out.txt" 2>&1; echo "exit:$?"` (timeout 600000 ms):
   exit 0. Copy the result to `<scratchpad>/guard_s.json` (`git hash-object -w tools/audit/guard_state.json`, then
   `git cat-file -p <that hash> > "<scratchpad>/guard_s.json"`), record its blob as **the start-run blob**, then restore
   `guard_state.json` by rule 7. Read its `summary` with the Grep tool and report it. If
   `tools/audit/changed_paths_establishment.json` is now listed as modified, report it and never stage it.
3. `git cat-file -p b9b74ce522a88bed40fd03d021e1d24e1194f205 > "<scratchpad>/guard_committed.json"; echo "exit:$?"`
   (the start commit's `guard_state.json`), then
   `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_committed.json" "<scratchpad>/guard_s.json" > "<scratchpad>/cmp_s.txt" 2>&1; echo "exit:$?"`,
   read. **For the report only, not a STOP:** the start-run's differences from the committed state, which date from
   before this run (the guard state was last committed 2026-12-09, before the landings since).

**Act 1 — land the Cowork side's files.** Stage exactly the 24 paths of the table in §2 check 5 (rows marked
*modified* and *untracked*), in one `git add` naming them all. `python tools/audit/changed_paths.py --staged >
"<scratchpad>/staged_z1.txt" 2>&1; echo "exit:$?"`, read: exactly those 24. Commit, subject `record: the Cowork side's
files of the research-lines step, and its dispatch of 2026-12-11`. Push and verify. `git show --stat HEAD` into a
scratchpad file: 7 modified, 17 added, nothing else. **Commit Z1.**

**Act 2 — apply the research lines.** Each command in its own call.

1. The six files before, for the first check script: `mkdir -p "<scratchpad>/before"; echo "exit:$?"`, then for each
   specification file `git cat-file -p <its blob in §2 check 5> > "<scratchpad>/before/<file name>"; echo "exit:$?"`.
2. `python -I tools/audit/stretch_verify/apply_edit_list.py reading_pass/research_edit_list_2026_12_10_applier.md . "<scratchpad>/apply_report.json" > "<scratchpad>/apply_out.txt" 2>&1; echo "exit:$?"`:
   **exit 0**. Read the output: its last line `outcome applied`, the line before it
   `checks C1=True C2=True C3=True C4=True`, 140 edit lines, and six file lines whose *after* parts read:

   | File | After: blob, bytes, line feeds |
   |---|---|
   | `FRAMEWORK.md` | `7f10864529a37e189f8b149fc76d58713c5d695f` 207411 2626 |
   | `cowork_derived_specification_l0_l1_2026_09_03.md` | `b69421c1d639b772f6077e80d5ebea6d61516757` 151086 1818 |
   | `cowork_derived_specification_l2_2026_10_10.md` | `6336cf991168715a73b8de8692b6a51949c34eb2` 259444 2769 |
   | `cowork_derived_specification_l3_2026_11_08.md` | `b005e549e9083ef76525b8d5d6c3337a5d90a23c` 278038 2433 |
   | `cowork_derived_specification_voice_leading_axis_2026_12_02.md` | `81b9b90e6c9708ab1ef67f1644d194c4ae04790b` 198373 1576 |
   | `cowork_derived_specification_measurement_design_2026_12_09.md` | `72adf3865b51f0f5c1f5c42bb37beaee167793a3` 152579 1581 |

   With the Grep tool on `<scratchpad>/apply_report.json`: `"combined": []`. Then `git hash-object` on each of the six
   files, each in its own call: the blobs above. **Any miss in this step, or exit other than 0:** undo by rule 6 of the
   first dispatch (`git restore --source=HEAD --staged --worktree` naming the six specification files), confirm with
   `changed_paths.py` and with the Glob tool that no file named `*.apply_edit_list.tmp` is left at the repository root,
   then skip to act 3.
3. **The first check script** (the result against the readable list):
   `python -I reading_pass/tools/check_applied_research_lines.py reading_pass/research_edit_list_2026_12_10.md "<scratchpad>/before" . > "<scratchpad>/check1.txt" 2>&1; echo "exit:$?"`:
   **exit 0**, the last line `FAILURES 0`, and six lines, one per file, each with its expected non-blank count equal to
   its inserted non-blank count: 31, 11, 207, 40, 13, 12 in the order of the table above.
4. **The step 4 script** (pointers both ways between ledger, sorting and specifications):
   `python -I reading_pass/tools/research_pointer_check.py "$PWD" reading_pass/research_edit_list_2026_12_10.md > "<scratchpad>/check2.txt" 2>&1; echo "exit:$?"`:
   **exit 0**, exactly these six lines:

   ```
   ledger entries 459; placement rows 537; unsorted 0; labels written in the specifications 826; destinations checked 830
   P1 pass
   P2 pass
   P3 pass
   P4 pass
   P5 pass
   ```

   If `$PWD` does not expand in your shell, pass the repository root's absolute path instead; that is not a stop.
   **A miss in step 3 or 4:** undo as step 2 says, put the full output in the report, and skip to act 3.
5. Stage exactly the six specification files; `changed_paths.py --staged` into a scratchpad file: those six. Commit,
   subject `spec: the external research's sorted results written into FRAMEWORK.md and the L0/L1, L2, L3, voice-leading
   axis and measurement design specifications (ruling of 2026-12-09, 22:21; documentation only)`. Push and verify.
   `git show --stat HEAD`: the six files, insertions only. **Commit Z2.**

**Act 3 — the ms-antigravity repository** (skipped if §2 check 6 stopped).

1. `git -C "C:/s/ms-antigravity" add -- academia_chat_2026_12_04 academia_chat_2026_12_09 academia_chat_2026_12_09_2 external_documents; echo "exit:$?"`.
2. `git -C "C:/s/ms-antigravity" diff --cached --name-status 8ce517e56fa6b87f7151c21d50586b6301d78eec > "<scratchpad>/ag_staged.txt"; echo "exit:$?"`,
   read: 236 lines, every one beginning `A` followed by a tab, and the paths equal to `<scratchpad>/ag_untracked.txt`
   (count both with the Grep tool; check that no line begins `M` or `D`). Otherwise
   `git -C "C:/s/ms-antigravity" restore --staged -- academia_chat_2026_12_04 academia_chat_2026_12_09 academia_chat_2026_12_09_2 external_documents; echo "exit:$?"`
   (it changes only the index there, never a file) and STOP this act.
3. Commit: `git -C "C:/s/ms-antigravity" commit -q -m "research: the Academia chats of 2026-12-04 and 2026-12-09 and 53 papers under external_documents, committed on the ruling of 2026-12-11, 09:05 in the MS repository's rulings log"; echo "exit:$?"`.
   Push. Verify: `git -C "C:/s/ms-antigravity" rev-parse HEAD origin/main; echo "exit:$?"`: the same new hash twice;
   `ls-files --others --exclude-standard` (into a scratchpad file): empty. **Commit Z3** (in that repository).

**Act 4 — the guard run at the end.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_e_out.txt" 2>&1; echo "exit:$?"` (timeout 600000 ms):
   exit 0. Copy to `<scratchpad>/guard_e.json` as in act 0 and record **the end-run blob**.
2. `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_s.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_e.txt" 2>&1; echo "exit:$?"`:
   **exit 0**, one line ending `differences 0`, the end-run blob equal to the start-run blob.
3. **If it holds** and the end-run blob is not `b9b74ce522a88bed40fd03d021e1d24e1194f205`: stage
   `tools/audit/guard_state.json` alone, subject `record: guard state after the research-lines application of
   2026-12-11`, push, verify, `git show --stat`: that path alone (**Commit Z4**). If it holds and the blob equals that
   one, restore by rule 7 and commit nothing.
4. **If it does not hold:** restore by rule 7, commit nothing, and put in the report, tool by tool, the full stdout and
   stderr of every run that differs, from the two scratchpad copies.

**Act 5 — the report**, `records/cc/reports/cc_report_research_lines_application_2026_12_11.md`, plain English: the
first checks (each value read, with the command); act 0's summary and its comparison with the committed state; each
commit in both repositories with its `--stat`; the applier's output (outcome, checks, the six file lines), both check
scripts' full outputs; act 3's counts; act 4's comparison output and blobs; the number of untracked paths left in this
repository; and the self-check: the diff of Z2 (`git diff <Z1> <Z2> -- <the six files> > "<scratchpad>/z2_diff.txt"`,
read, not copied into the report) re-read against `docs/rules/self_check.md`, `docs/rules/conventions.md` and
`DEFECT_TYPES.md` read whole, with the five items of §1's order (ii). A finding is recorded for the Cowork side, not
fixed. Keep commit and blob hashes out of the report's last 25 non-empty lines (the filing-convention guard reads a
document's closing lines for a hash beside words of the kind *removed* or *retired*). Stage the report alone, subject
`report: the research-lines application of 2026-12-11`, push, verify.

Your closing message says in short: which commits landed in each repository; whether the applier and both scripts gave
every expected result; whether act 4 equalled act 0 and whether `guard_state.json` was committed; and, on a stop, at
which step and why.

## 4. What this run does not do

It changes no analysis code, test, golden, register, open-items row or tool, decides no algorithm and ratifies nothing.
It judges no inserted line; it reports what the applier and the scripts did. It runs no tool's writing form except the
guard runner, and regenerates no other artifact. It does not stage `tools/audit/claude_md_finer_archive.json`,
`tools/audit/changed_paths_establishment.json`, the untracked `-1.md` instruction, or anything under
`scratch_artifacts/`. It does not run the standing landing run. In `C:\s\ms-antigravity` it adds only untracked files
and changes no tracked file.
