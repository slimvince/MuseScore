# CC instruction — the *figure* edit list of 2026-12-14 and 2026-12-15 (route C): this step's records landed, `CLAUDE.md` made line feeds only, 189 documentation edits applied to ten files with the established applier, the specification document set regenerated, guard runs at start and end

> Written 2026-12-15 by the Cowork session started 10:09 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, **for Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium**: a mechanical run whose results
> are predicted below wherever they have an expected value, so a stronger model would add nothing (R8 of the
> working-method redesign; the rulings log, 2026-12-09, 22:42). It carries out the edit list
> `records/cowork/edit_lists/edit_list_reserved_word_figure_2026_12_14.md` (189 documentation edits to ten files; the
> rulings log, 2026-12-14, 22:39, and 2026-12-15, 08:58; two staleness fixes under the user's ruling of 2026-09-22) with
> the list's one-off act H8, and lands the files of this step that are not in git: the rulings log, the standing file,
> the progress file, the list, the folder `records/cowork/reserved_words/` (13 files) and this file. It follows, act for
> act, the checked dispatch `records/cc/instructions/cc_instruction_gathered_specification_fixes_second_run_2026_12_14.md`,
> whose run landed (commits `f978eba6f8` and `7714418649`, report `70537e5271`, verified at the git objects), with these
> changes: 18 paths landed instead of five; act 2 starts with H8 and applies ten files' edits; act 2 ends by
> regenerating `tools/audit/specification_document_set.json`, which the edits make stale, and
> `tools/audit/period_stratum_split.json`, which records the first one's SHA-256 (step 5); act 3 compares the
> end run with the start run by a second script that knows the two predicted differences, and commits the end run's
> guard state when the differences are exactly those.
>
> **Checked before handover** by the writing session. Every blob in §2 was computed on the user's computer from the
> files as they stand, after the last of them was written. `size_cap_check.py`, `upstream_push_disabled_check.py` and
> `gen_evidence_pin_membership.py --check` were run on the user's computer with the files as they stand on disk and gave
> the results predicted in §2 check 5 and act 1 step 2. `cmp_guard.py` below is byte for byte the script of the
> dispatch named above, its hash `ee0d0089…` recomputed. **The whole run, acts 0 to 3, was rebuilt** by the writing
> session in its own workspace (Linux, Python 3.13), on a clone of the central repository at the start commit with the
> full history, its working tree given the user's line endings where they were listed (1,740 files that `git ls-files --eol` shows as
> `w/crlf` on the user's computer, `CLAUDE.md` among them, from listings of the Markdown files and of the folders and
> file types the guard tools read; a listing of the whole tree did not finish) and `core.autocrlf true`, with this step's files copied in from the
> user's computer: H8 and the applier gave every value predicted in act 2, the two regenerations gave step 5's values, the
> evidence pin re-derived, and the end run differed from the start run exactly as act 3 predicts (`cmp_predicted.py`
> exit 0). That rebuild's last pass used this file and the progress file as handed over.
> **How far the rebuild reaches** [checked]: the clone's start run reproduced the committed guard state
> (`70537e5271`) exactly on 60 of the 76 runs. Of the 56 runs of the 47 tools whose source names an edited file
> (`records/cowork/reserved_words/figure_run_guard_readers.txt`), 47 reproduced exactly; 3 differed only in the
> spelling of a path (`changed_paths.py --establish`, `gen_artifact_inventory_surface.py --check`) or in the boot pack's
> three lines that the committed state is known to lag (`gen_derivation_boot_pack.py --check`); 6 could not be
> reproduced there (no `muse` submodule, no corpus; for `shell_read_guard.py` the cause was not established), and
> each was settled at its source instead:
> `local_patches_check.py` (both runs) reads `docs/rules/local_patches.md`, not an edited file; `shell_read_guard.py
> --establish --check` opens only its own establishment file and tests whether paths exist, which no edit changes;
> `corpus_arm_stamp.py` (both runs) and `instrument_arm_declaration_effect.py --check` name `CLAUDE.md` only in comments
> and output strings. A tool reaching an edited file under another spelling was not searched for; the rebuild covers
> that for every run it reproduced.
> **Not checked by a fresh reader:** the list's banner and §3 say what its two fresh readers checked; this file was not
> given to one. The Cowork side writes this file, never runs it, and does not touch it or any file it names while it
> runs.
> **Algorithm:** none. Every edit is documentation (which word names a number, two citations brought to where their
> items stand). This run applies ruled wordings and staleness fixes and decides nothing. No code changes. **If any
> expected result does not appear, stop at that step and report it, unless the step itself says what to do instead**
> (§2 checks 6 and 7, act 1 step 2, act 2 steps 1 and 3, act 3 step 4). On a stop, never undo a commit.

## 0. What this run does, in plain words

1. **Act 0.** Runs the guard runner once at the start, keeps a copy of its result, and restores `guard_state.json`.
2. **Act 1.** Lands the Cowork side's files in one commit (18 paths, this file among them), then checks the evidence
   pin, which reads the rulings log, and commits its artifact only if the check finds it moved (not expected).
3. **Act 2.** Rewrites the working copy of `CLAUDE.md` with line feeds only (the list's H8), applies the edit list (189
   edits to ten files) and commits the ten files; then regenerates `tools/audit/specification_document_set.json`, which
   quotes three of the edited lines, and `tools/audit/period_stratum_split.json`, which records the first one's
   SHA-256, and commits the two.
4. **Act 3.** Runs the guard runner again and compares it with act 0's copy. Different in exactly the two predicted
   ways: commits `guard_state.json`. Otherwise: restores it, regenerates nothing, and reports the differences.
5. **Act 4.** Writes the report and lands it.

**What the run makes stale, and what act 3 will show** [checked: the rebuild named in the banner]. Three things:
- `tools/audit/specification_document_set.json` stores the text of each line that names a specification document;
  three such lines are edited (`ARCHITECTURE.md` line 1311, *"the figures live"*, and the version line 8264, quoted
  twice). Its `--check` would fail after act 2 (`STALE`); its counts do not move. Act 2 step 5 regenerates it, and
  then `tools/audit/period_stratum_split.json`, whose `--check` fails once the first file changes, because it records
  that file's SHA-256 (one line moves). `gen_july_screen.py`, which reads the period split, still re-derives after both
  regenerations [checked: the rebuild].
- `tools/audit/gen_derivation_boot_pack.py --check` (passing) prints how many characters today's sources would render
  for each frozen pack file; nine of those numbers move with the edits to `docs/rules/guiding_principles.md`,
  `FRAMEWORK.md` and the L2 specification. It still passes.
- `tools/audit/decisions/gen_cluster_dispositions.py --verify` (failing at the start commit, failing at the end) finds
  five more decision-register quotes no longer verbatim at their cited homes, D-180, D-182, D-183, D-187
  (`docs/rules/guiding_principles.md`) and D-607 (`ARCHITECTURE.md`), whose quoted passages carry edited rows. What
  becomes of those quotes is the standing file's Owed item 20 and is not part of this run.
**Expected: act 3 differs from act 0 in those last two runs' stdout only, exactly as `cmp_predicted.py` in act 3 holds
them**, and act 3 commits the end run's guard state, which also brings the committed state level with the live run
(the boot pack's three lines the progress file records as lagging). The stderr of
`tools/audit/gen_retirement_caller_check.py --check` has differed between guard runs only in the case of the drive
letter (a standing finding); if it differs here, `cmp_predicted.py` fails and act 3 step 4 handles it.

## 1. Rules for every act

1. Every shell command ends with `; echo "exit:$?"`. Long output goes to a file in your session scratchpad
   (`<scratchpad>` below) and is read with the Read tool.
2. Working-tree files are read with the Read and Grep tools, never with shell text utilities (no `git grep` either, and
   no `cat` of a scratchpad file: the repository's shell hook refuses it). Use `python tools/audit/changed_paths.py`
   instead of `git status`.
3. Stage by explicit path only. Never `git add -A`, `git add .`, `git commit -a`, a rebase, a reset, or a force push.
4. Run the guard runner with a 600000 ms timeout. Never run a tool that `tools/audit/guard_state.json` lists under
   `historical_records`, in any form. Run no tool in writing form except the guard runner, the applier in act 2,
   `tools/audit/gen_specification_document_set.py` and `tools/audit/gen_period_stratum_split.py` in act 2 step 5, and
   `tools/audit/gen_evidence_pin_membership.py`
   only where act 1 step 3 says so. Edit no tool and none of the files act 1 lands; the ten target files change only by act 2 steps 1 and 2.
5. Every push is `git push origin master; echo "exit:$?"`, verified by reading `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` with the Read tool: both must hold the new commit.
6. **Restoring `guard_state.json`**, wherever an act says so, is two calls:
   `git cat-file -p HEAD:tools/audit/guard_state.json > tools/audit/guard_state.json; echo "exit:$?"`, then
   `git add tools/audit/guard_state.json; echo "exit:$?"`. Confirm with the Grep tool that it has no line ending in a
   carriage return, and with `changed_paths.py` that it is not listed. Never `git restore` it.
7. Never stage `tools/audit/claude_md_finer_archive.json`, `tools/audit/changed_paths_establishment.json`, the
   untracked `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`, the
   untracked `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`, anything under a `__pycache__/` folder,
   or anything under `scratch_artifacts/`.
8. **The three scripts below** (`cmp_guard.py`, `cmp_apply.py`, `cmp_predicted.py`) are each written with the Write
   tool, exactly as shown, into `<scratchpad>` (each ends with one line feed after its last line), and checked with
   `git hash-object "<scratchpad>/<name>"; echo "exit:$?"` against the hash given; a different hash is a STOP. So is
   `lf_only.py` in act 2 step 1.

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
   `.git/refs/remotes/origin/master` both read `70537e52715a3f0f95234c34bebb8a503518c493` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_reserved_word_figure_run_2026_12_15.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The two standing checks** (R10 and R9; the rulings log, 2026-12-09, 08:09 and 08:05), each in its own call:
   `python tools/audit/size_cap_check.py; echo "exit:$?"` and
   `python tools/audit/upstream_push_disabled_check.py; echo "exit:$?"`. Each must exit 0; otherwise STOP and report
   its whole output.
6. **The session-start values** (ruling 2 of 2026-11-27): for `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json`, each command in its own call: `git rev-parse 70537e5271:<path>` and
   `git hash-object <path>` must print the same blob; `git cat-file -s <that blob>` gives its size; the Grep tool, in
   count mode, with the pattern `\r$` on the file gives the lines ending in a carriage return; the size plus that count
   must equal 12041, 122453 and 178409 respectively (the list's H3). All holding: none is read. Otherwise read the one
   that differs in full and report it; not a STOP. Declare that this route does not read modification times.
7. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object <path>` on each path in the table, each in its own call; every one
   must print the blob shown. The status column is what `changed_paths.py` must list. (`rw/` below stands for
   `records/cowork/reserved_words/`; write the full path in every command.)

   | Path | Blob on disk | Status |
   |---|---|---|
   | `records/cowork/rulings/cowork_rulings_log.md` | `feea7c7ef4ca2493295e31050f9ccf520b20baa4` | modified |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `f01e9705d0fa79ce14708c21e3c4dad24ba641fa` | modified |
   | `records/cowork/progress.md` | `499a86dd1087f23475cc6c8ffdf4f8dcc37fb7fe` | modified |
   | `records/cowork/edit_lists/edit_list_reserved_word_figure_2026_12_14.md` | `a63c96e93cfb6b9a8b5bf62f97c310b14f45c134` | untracked |
   | `rw/figure_edit_list_check.py` | `fe32042a93267cba925092b8f3f5557f31262ca2` | untracked |
   | `rw/figure_edit_list_gen.py` | `15944e0025a32c82086b010c6428a85ca32fac34` | untracked |
   | `rw/figure_inventory.py` | `aaacfc7bcdfc9da6f3c53baa4e3424cf7ff94e01` | untracked |
   | `rw/figure_inventory_reader_view.txt` | `ab4db663871c7e01aa453ef494b42975a9a5043d` | untracked |
   | `rw/figure_inventory_rows.tsv` | `9b83e085ee83a340085fa2baca95749bfb877278` | untracked |
   | `rw/figure_inventory_sort.py` | `d7d1974fdb8ad5bf1a660b32c422b0582da026cf` | untracked |
   | `rw/figure_inventory_sorted.tsv` | `c499b93956149901105c9bb8f35ef40fb5d20b2d` | untracked |
   | `rw/figure_inventory_view.txt` | `b141ae0c17f1299312efba5016b4d596efafd0fd` | untracked |
   | `rw/figure_reader_findings.md` | `031e5149a699c34121d286bc8eacda220d284646` | untracked |
   | `rw/figure_reader_findings_answers.md` | `5b908aca95e6f89ea678cdd9568a9c1759397494` | untracked |
   | `rw/figure_ruled_wordings.tsv` | `7649c0eda73d5d752d54448ef688fd0b46220829` | untracked |
   | `rw/figure_run_guard_readers.txt` | `7de394f72e6f260dc018c79df735ec863ca91c1e` | untracked |
   | `rw/figure_value_neighbors.py` | `b6733cf7aec244c51dd327877c51be9cf26ad4dc` | untracked |
   | `records/cc/instructions/cc_instruction_reserved_word_figure_run_2026_12_15.md` (this file) | the pin of check 4 | untracked |

   Also, each in its own call: `git rev-parse 70537e5271:<path>` and `git hash-object <path>` both print the blob
   shown, and `changed_paths.py` does not list the path:

   | Path | Blob at the start commit and on disk |
   |---|---|
   | `CLAUDE.md` (target, act 2) | `8d7d00d4930de7762113200ff03674d38f11942e` |
   | `ARCHITECTURE.md` (target) | `2ba5fd00f1afc133b20109fa337b4895a91f39f1` |
   | `docs/rules/gate_and_preset_policy.md` (target) | `744272343154916217b540e43788c8396782b867` |
   | `docs/rules/guiding_principles.md` (target) | `c7068b95b72906bb23f58f37f8353683d9a36504` |
   | `FRAMEWORK.md` (target) | `76a468411dae40702db19790e0fdb21432c4a3b8` |
   | `cowork_derived_specification_l0_l1_2026_09_03.md` (target) | `b69421c1d639b772f6077e80d5ebea6d61516757` |
   | `cowork_derived_specification_l2_2026_10_10.md` (target) | `0040d3818771c6a4b7072fd82482aa716b2fe13a` |
   | `cowork_derived_specification_l3_2026_11_08.md` (target) | `6b1d31e333f76f906c5a551cff46c271f6450deb` |
   | `cowork_derived_specification_voice_leading_axis_2026_12_02.md` (target) | `1c84767508f9ffba5c2688238566f0e9cec5c824` |
   | `cowork_derived_specification_measurement_design_2026_12_09.md` (target) | `fc48147d97a7c53332d967cbb79b8a15da55247e` |
   | `tools/audit/specification_document_set.json` (act 2 step 5) | `9c0741f0192415e16fddbba31967a6514bcb3b3a` |
   | `tools/audit/period_stratum_split.json` (act 2 step 5) | `0611e21586318963593d06572b1bd03c56e7db2c` |
   | `tools/audit/guard_state.json` | `e8b05d8fd852ecf65f28621482c20e7345359a0d` |
   | `tools/audit/evidence_pin_membership.json` | `1c0f9fd7608db138b15a68ab3c7f92d53229697b` |
   | `tools/audit/stretch_verify/apply_edit_list.py` | `03821fa3e2b5da524c17707bf609aa3dbe1fa69f` |
   | `tools/audit/stretch_verify/blobhash.py` | `fb45e467cc3ffb57004c7accaf86dc80e0e36ae5` |

   - **STOP class:** any tracked modification other than the *modified* rows above and
     `tools/audit/claude_md_finer_archive.json`; that archive file at a blob other than
     `1df4f20771b6782cbb965c293db4d445bc7ec892`; any blob above that differs; any untracked file under
     `records/cowork/`, `records/cc/reports/`, `ratification_surfaces/` or `reading_pass/` not in the table, other than
     a file under a `__pycache__/` folder (rule 7; one is expected under `records/cowork/measurement_design_ch5/`) and
     the four report files git ignores (below); any untracked file under `records/cc/instructions/` other than this
     file and the `-1.md` file of rule 7 (untracked, never touched, not a STOP).
   - **Listed, not landed, not a STOP:** `records/cc/reports/cc_e2d_architecture_review_report.md`,
     `cc_e2d_investigation_report.md`, `cc_e2d_v3c_investigation_report.md` (ignored by `.gitignore` line 116) and
     `cc_foundation_stage0_report.md` (ignored by `.git/info/exclude` line 20), if `changed_paths.py` lists them at
     all; and every other untracked path (under `scratch_artifacts/`, `Claude outputs/`,
     `Codex research inventory/`, `docs/research_papers/`, `external resarch summary/`, the `.mscx` file of rule 7 and
     the rest). Report their number; it has no expected value.

## 3. The acts, in order

**Act 0 — the guard run at the start (nothing committed).**

1. Write `<scratchpad>/cmp_guard.py` below by rule 8; its hash must be `ee0d0089cc41b0085657d42c91c9d65b3c664eff`.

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
   `guard_state.json` by rule 6. Read its `summary` with the Grep tool and report it. If
   `tools/audit/changed_paths_establishment.json` is now listed as modified, report it and never stage it.
3. `git cat-file -p e8b05d8fd852ecf65f28621482c20e7345359a0d > "<scratchpad>/guard_committed.json"; echo "exit:$?"`
   (the start commit's `guard_state.json`), then
   `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_committed.json" "<scratchpad>/guard_s.json" > "<scratchpad>/cmp_s.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. **For the report only, not a STOP:** the start run's differences from the committed state
   (expected [reading]: `gen_derivation_boot_pack.py --check` in its stdout, the lag the progress file records).

**Act 1 — land the Cowork side's files, then check the evidence pin.**

1. Stage exactly the 18 paths of the first table in §2 check 7, each file by its own full path (never a folder), in
   one `git add` naming them all. `python tools/audit/changed_paths.py --staged > "<scratchpad>/staged_z1.txt" 2>&1; echo "exit:$?"`,
   read: exactly those 18. Commit, subject `record: the Cowork side's files of the figure edit list's run: rulings log of 2026-12-14 and 2026-12-15, standing file, progress file, the figure edit list, the reserved-words folder and this dispatch`.
   Push and verify. `git show --stat HEAD` into a scratchpad file: 3 modified, 15 added, nothing else. **Commit Z1.**
2. `python tools/audit/gen_evidence_pin_membership.py --check > "<scratchpad>/pin_check.txt" 2>&1; echo "exit:$?"`:
   **expected exit 0**, the output's first line `the evidence pin's class membership re-derives`. Exit 2: STOP. Exit
   0: skip step 3 and commit nothing.
3. **Only on exit 1** (not expected; report it): run the writing form once,
   `python tools/audit/gen_evidence_pin_membership.py > "<scratchpad>/pin_write.txt" 2>&1; echo "exit:$?"`, then
   `--check` again into `<scratchpad>/pin_check2.txt`: it must exit 0, with the first line `the evidence pin's class
   membership re-derives`; otherwise STOP. Read `git diff -- tools/audit/evidence_pin_membership.json` (into a
   scratchpad file) and report every added and removed line. Stage that file alone; `changed_paths.py --staged`: that
   path alone. Commit, subject `record: evidence_pin_membership.json regenerated after the rulings log's entries of
   2026-12-14 and 2026-12-15 entered the tree in <Z1's short hash>`. Push and verify. **Commit Z1b.**

**Act 2 — H8, the edit list, and the two artifacts that move with it.** Each command in its own call.

1. **H8: `CLAUDE.md` with line feeds only.** The applier refuses a file that holds a carriage return, and `CLAUDE.md`
   is checked out with them (`i/lf w/crlf`). Write `<scratchpad>/lf_only.py` below by rule 8; its hash must be
   `84bc8859c5940ed731da1daf030899c0c4c8e98a`.

```python
import sys
# python -I lf_only.py <file>: remove each carriage return that is followed by a line feed, and nothing else
p = sys.argv[1]; d = open(p, "rb").read(); n = d.count(b"\r\n")
if b"\r" in d.replace(b"\r\n", b""): sys.exit("STOP: a carriage return not followed by a line feed; nothing written")
open(p, "wb").write(d.replace(b"\r\n", b"\n")); print("removed", n, "carriage returns")
```

   Then, each in its own call:
   - `python -I tools/audit/stretch_verify/blobhash.py CLAUDE.md; echo "exit:$?"` prints
     `7fb07b863de56faf2340a0d2a6c74239d5fa77d0 13354 175 CR CLAUDE.md` (the raw bytes as checked out);
   - `python -I "<scratchpad>/lf_only.py" CLAUDE.md; echo "exit:$?"` prints `removed 175 carriage returns`, exit 0;
   - `python -I tools/audit/stretch_verify/blobhash.py CLAUDE.md; echo "exit:$?"` prints
     `8d7d00d4930de7762113200ff03674d38f11942e 13179 175 noCR CLAUDE.md`;
   - `git hash-object CLAUDE.md; echo "exit:$?"` prints `8d7d00d4930de7762113200ff03674d38f11942e`;
   - `python tools/audit/changed_paths.py > "<scratchpad>/paths_h8.txt" 2>&1; echo "exit:$?"`: report whether
     `CLAUDE.md` is listed (no expected value; not a STOP).
   Any other value in the first four: STOP. If the second printed a STOP line, nothing was written.
2. `python -I tools/audit/stretch_verify/apply_edit_list.py records/cowork/edit_lists/edit_list_reserved_word_figure_2026_12_14.md . "<scratchpad>/apply_report.json" > "<scratchpad>/apply_out.txt" 2>&1; echo "exit:$?"`:
   **exit 0**. Read the output: its last line `outcome applied`; the line before it
   `checks C1=True C2=True C3=True C4=True`; ten file lines whose *after* parts read:

   | File | After: blob, bytes, line feeds |
   |---|---|
   | `CLAUDE.md` | `01c0d5bc0a79ed2c9c98f60c7c734da2e4539c8b` 13183 175 |
   | `ARCHITECTURE.md` | `9a0db7bbee21e6daa91bb7661b6a230c59a276af` 533169 8266 |
   | `docs/rules/gate_and_preset_policy.md` | `56737d5ff998eb71563551cae948f6dd62584b06` 47957 529 |
   | `docs/rules/guiding_principles.md` | `5e4506ac1f038ffe08f7a56c1c6395daaca5abc2` 25654 287 |
   | `FRAMEWORK.md` | `f5d7f5bbd690223a5aa4c6c008e1dbed9bf6ca68` 207791 2630 |
   | `cowork_derived_specification_l0_l1_2026_09_03.md` | `6a36d8a8869e91a8891b799b06c5cb6cbb336f92` 151085 1818 |
   | `cowork_derived_specification_l2_2026_10_10.md` | `6687e7115ff4ab587586404e54bdb86287b0852e` 260480 2778 |
   | `cowork_derived_specification_l3_2026_11_08.md` | `782e8290aad600ca5d726b44c7c515703659f0e0` 286463 2500 |
   | `cowork_derived_specification_voice_leading_axis_2026_12_02.md` | `73afcd8cfdb9cac0527cf04e1e1e6a3b5f48dbf3` 200399 1592 |
   | `cowork_derived_specification_measurement_design_2026_12_09.md` | `d47c4f2c929f9b7676478fc27007a9a00e2d92e8` 709923 6792 |

   and 189 edit lines, numbered 1 to 189, each with `occurrences 1`, each at the file and line its edit's heading in
   the list's §2 names. Check those with `<scratchpad>/cmp_apply.py` below (rule 8; hash
   `a6013c26b40ff04dea2add169a325b9b59406eb1`):
   `python -I "<scratchpad>/cmp_apply.py" records/cowork/edit_lists/edit_list_reserved_word_figure_2026_12_14.md "<scratchpad>/apply_out.txt" > "<scratchpad>/cmp_apply_out.txt" 2>&1; echo "exit:$?"`:
   exit 0, one line `headings 189 edit lines 189 mismatches 0`. With the Read tool on `<scratchpad>/apply_report.json`:
   its `combined` field is empty. Then `git hash-object` on each of the ten files: the blobs above.

```python
import sys, re
# python cmp_apply.py <edit list> <applier output>: exit 0 only if the output has one edit line per edit heading of the
# list, in order, each with the heading's number, file and line, and occurrences 1
H = re.compile(r"^### Edit (\d+) — `([^`]+)` line (\d+)")
A = re.compile(r"^edit (\d+)\s+(\S+)\s+lines \d+ -> \d+\s+occurrences (\d+)\s+at line (\d+)")
heads = [m.groups() for m in (H.match(l) for l in open(sys.argv[1], encoding="utf-8")) if m]
edits = [m.groups() for m in (A.match(l) for l in open(sys.argv[2], encoding="utf-8")) if m]
bad = [(h, e) for h, e in zip(heads, edits) if (h[0], h[1], h[2]) != (e[0], e[1], e[3]) or e[2] != "1"]
for x in bad: print("MISMATCH", x)
print("headings", len(heads), "edit lines", len(edits), "mismatches", len(bad))
sys.exit(1 if bad or len(heads) != len(edits) else 0)
```

3. **Any miss in step 2, or exit other than 0:**
   `git restore --source=HEAD --staged --worktree CLAUDE.md ARCHITECTURE.md docs/rules/gate_and_preset_policy.md docs/rules/guiding_principles.md FRAMEWORK.md cowork_derived_specification_l0_l1_2026_09_03.md cowork_derived_specification_l2_2026_10_10.md cowork_derived_specification_l3_2026_11_08.md cowork_derived_specification_voice_leading_axis_2026_12_02.md cowork_derived_specification_measurement_design_2026_12_09.md`,
   confirm with `changed_paths.py` and with the Glob tool that no file named `*.apply_edit_list.tmp` is left beside
   any of them, then skip step 4 and step 5 and go to act 3.
4. Stage exactly those ten files; `changed_paths.py --staged` into a scratchpad file: those ten. Commit, subject
   exactly the list's H7: `spec: value for figure where it names a number, measured value on 27 rows, works out for the one verb, two stale citations of M-S33 (c) and M-S38 (a) (the rulings of 2026-12-14, 22:39 and 2026-12-15, 08:58; OI-229 cleanup; documentation only)`.
   Push and verify. `git show --stat HEAD`: the ten files, modified, `10 files changed, 187 insertions(+), 187
   deletions(-)`, nothing else. **Commit Z2.**
5. **The specification document set and the period split.** First the document set, each command in its own call:
   - `python tools/audit/gen_specification_document_set.py --check > "<scratchpad>/sds_check0.txt" 2>&1; echo "exit:$?"`:
     exit 1, its first line `STALE: specification_document_set.json does not re-derive` (any other result: report it
     and go on);
   - `python tools/audit/gen_specification_document_set.py > "<scratchpad>/sds_write.txt" 2>&1; echo "exit:$?"`: exit
     0, its first line `wrote ` followed by the artifact's path;
   - `python tools/audit/gen_specification_document_set.py --check > "<scratchpad>/sds_check1.txt" 2>&1; echo "exit:$?"`:
     exit 0, these four lines exactly:
     ```
     the specification document set re-derives
       targets named 71; namings 202; admitted 25
       members 26; with no file 0
       seed misses 5 of 25
     ```
   - `git hash-object tools/audit/specification_document_set.json; echo "exit:$?"`:
     `7a14264a859eb5f4e67c48d2dda3e24e3846daeb`;
   - `git diff --stat -- tools/audit/specification_document_set.json > "<scratchpad>/sds_stat.txt" 2>&1; echo "exit:$?"`:
     `1 file changed, 3 insertions(+), 3 deletions(-)`; and `git diff -- tools/audit/specification_document_set.json > "<scratchpad>/sds_diff.txt" 2>&1; echo "exit:$?"`,
     read: the three changed lines are `line_text` fields, two holding `ARCHITECTURE.md`'s version line and one
     holding *"subset; the values live in the committed evidence"*.
   Then **the period split**, which records the SHA-256 of `specification_document_set.json` and so moves with it,
   each command in its own call:
   - `python tools/audit/gen_period_stratum_split.py --check > "<scratchpad>/pss_check0.txt" 2>&1; echo "exit:$?"`:
     exit 1, its first line beginning `FAIL: re-derivation differs from the committed artifact:` (any other result:
     report it and go on);
   - `python tools/audit/gen_period_stratum_split.py > "<scratchpad>/pss_write.txt" 2>&1; echo "exit:$?"`: exit 0, its
     first line `wrote ` followed by the artifact's path;
   - `python tools/audit/gen_period_stratum_split.py --check > "<scratchpad>/pss_check1.txt" 2>&1; echo "exit:$?"`:
     exit 0, one line `OK: the period split re-derives byte-identically.`;
   - `git hash-object tools/audit/period_stratum_split.json; echo "exit:$?"`:
     `dbf90012da8a800b961effb70fc8142a994c62b6`;
   - `git diff -- tools/audit/period_stratum_split.json > "<scratchpad>/pss_diff.txt" 2>&1; echo "exit:$?"`, read: one
     line removed and one added, both a `"sha256"` field, under the entry whose `"artifact"` is
     `tools/audit/specification_document_set.json`; the added value is
     `604067af60bdffaee4a4fdbbdf8cc851dbdf83b4a95b9054ddb6e10f14ddafe9`.
   Any other value in the four checked results of either file: restore both files (for each,
   `git cat-file -p HEAD:<path> > <path>`, then `git add <path>`), commit nothing, report it, and go to act 3.
   Otherwise stage those two files; `changed_paths.py --staged`: those two paths alone. Commit, subject
   `record: specification_document_set.json regenerated after the figure edits changed three lines it quotes (ARCHITECTURE.md lines 1311 and 8264; counts unchanged), and period_stratum_split.json for that file's new SHA-256`.
   Push and verify. `git show --stat HEAD`: those two paths, `2 files changed, 4 insertions(+), 4 deletions(-)`.
   **Commit Z2b.**

**Act 3 — the guard run at the end.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_e_out.txt" 2>&1; echo "exit:$?"` (timeout 600000 ms):
   exit 0. Copy it to `<scratchpad>/guard_e.json` the way act 0 does (`git hash-object -w`, then `git cat-file -p`)
   and record **the end-run blob**. Copy only: do not restore `guard_state.json` in this step.
2. `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_s.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_e.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. **Expected: exit 1**, exactly these two DIFF lines, in this order, and a last line ending
   `differences 2` whose summary numbers equal act 0's:
   ```
   DIFF ('run differs', ('tools/audit/gen_derivation_boot_pack.py', ('--check',)), ['stdout'])
   DIFF ('run differs', ('tools/audit/decisions/gen_cluster_dispositions.py', ('--verify',)), ['stdout'])
   ```
   Then write `<scratchpad>/cmp_predicted.py` below by rule 8 (hash `05fd56ec0464e97a40284e7d599166a927a35bc5`) and
   `python "<scratchpad>/cmp_predicted.py" "<scratchpad>/guard_s.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_p.txt" 2>&1; echo "exit:$?"`,
   read: **expected exit 0**, one line `predicted runs 2 mismatches 0`.

```python
import sys, json, difflib
# python cmp_predicted.py <start guard_state> <end guard_state>: exit 0 only if every run and every top-level field is
# equal, except the two runs below, whose stdout must move by exactly the lines given and whose other fields are equal
a = json.load(open(sys.argv[1], encoding="utf-8")); b = json.load(open(sys.argv[2], encoding="utf-8"))
def key(r): return (r["tool"], tuple(r["args"]))
def lines(v): return v if isinstance(v, list) else (v or "").splitlines()
EXPECTED = {
    ('tools/audit/gen_derivation_boot_pack.py', ('--check',)): [
        '--- ',
        '+++ ',
        '@@ -9 +9 @@',
        "-  - harmony-boundary/02_the_guiding_principles_and_the_conventions.md: the directory holds 59762 characters; today's sources would render 65398",
        "+  - harmony-boundary/02_the_guiding_principles_and_the_conventions.md: the directory holds 59762 characters; today's sources would render 65411",
        '@@ -13 +13 @@',
        "-  - l0-l1/02_the_guiding_principles_and_the_conventions.md: the directory holds 61113 characters; today's sources would render 65398",
        "+  - l0-l1/02_the_guiding_principles_and_the_conventions.md: the directory holds 61113 characters; today's sources would render 65411",
        '@@ -17 +17 @@',
        "-  - l0-l1/07_the_charter_the_layers_and_the_decisions.md: the directory holds 29031 characters; today's sources would render 64562",
        "+  - l0-l1/07_the_charter_the_layers_and_the_decisions.md: the directory holds 29031 characters; today's sources would render 64559",
        '@@ -20,2 +20,2 @@',
        "-  - l2/02_the_guiding_principles_and_the_conventions.md: the directory holds 64913 characters; today's sources would render 63792",
        "-  - l2/07_the_charter_the_layers_and_the_decisions.md: the directory holds 33067 characters; today's sources would render 64562",
        "+  - l2/02_the_guiding_principles_and_the_conventions.md: the directory holds 64913 characters; today's sources would render 63805",
        "+  - l2/07_the_charter_the_layers_and_the_decisions.md: the directory holds 33067 characters; today's sources would render 64559",
        '@@ -23,3 +23,3 @@',
        "-  - l3/02_the_guiding_principles_and_the_conventions.md: the directory holds 68743 characters; today's sources would render 65398",
        "-  - l3/07_the_charter_the_layers_and_the_decisions.md: the directory holds 36208 characters; today's sources would render 64562",
        "-  - scoring-model/02_the_guiding_principles_and_the_conventions.md: the directory holds 60536 characters; today's sources would render 65398",
        "+  - l3/02_the_guiding_principles_and_the_conventions.md: the directory holds 68743 characters; today's sources would render 65411",
        "+  - l3/07_the_charter_the_layers_and_the_decisions.md: the directory holds 36208 characters; today's sources would render 64559",
        "+  - scoring-model/02_the_guiding_principles_and_the_conventions.md: the directory holds 60536 characters; today's sources would render 65411",
    ],
    ('tools/audit/decisions/gen_cluster_dispositions.py', ('--verify',)): [
        '--- ',
        '+++ ',
        '@@ -3,2 +3,6 @@',
        '-verbatim quotes found at their cited home: 473/477',
        '-cited line numbers correct: 462/467   (6 cited to a file with no line number, by design)',
        '+verbatim quotes found at their cited home: 468/477',
        '+cited line numbers correct: 457/462   (6 cited to a file with no line number, by design)',
        '+  MISS D-180 (docs/rules/guiding_principles.md:85): verbatim NOT FOUND in the cited home',
        '+  MISS D-182 (docs/rules/guiding_principles.md:119): verbatim NOT FOUND in the cited home',
        '+  MISS D-183 (docs/rules/guiding_principles.md:127): verbatim NOT FOUND in the cited home',
        '+  MISS D-187 (docs/rules/guiding_principles.md:208): verbatim NOT FOUND in the cited home',
        '@@ -7,0 +12 @@',
        '+  MISS D-607 (ARCHITECTURE.md:1612-1624): verbatim NOT FOUND in the cited home',
    ],
}
bad = []
if [key(r) for r in a["runs"]] != [key(r) for r in b["runs"]]: bad.append(("run list", "differs"))
else:
    for x, y in zip(a["runs"], b["runs"]):
        k = key(x)
        if k in EXPECTED:
            other = [f for f in sorted(set(x) | set(y)) if f != "stdout" and x.get(f) != y.get(f)]
            d = list(difflib.unified_diff(lines(x.get("stdout")), lines(y.get("stdout")), lineterm="", n=0))
            if other: bad.append(("predicted run, other field differs", k, other))
            if d != EXPECTED[k]: bad.append(("predicted run, stdout not as predicted", k))
        elif x != y: bad.append(("run differs", k))
for k in sorted(set(a) | set(b)):
    if k != "runs" and a.get(k) != b.get(k): bad.append(("top level", k))
for x in bad: print("MISMATCH", x)
print("predicted runs", len(EXPECTED), "mismatches", len(bad))
sys.exit(1 if bad else 0)
```

3. **If `cmp_predicted.py` exits 0:** stage `tools/audit/guard_state.json` alone, subject
   `record: guard state after the figure edit list's run, 2026-12-15 (the boot pack's render lengths and five more register quotes off their homes, as predicted)`,
   push, verify, `git show --stat`: that path alone (**Commit Z3**).
4. **If it does not exit 0:** restore by rule 6, commit nothing, and put in the report the whole output of both
   comparisons and, tool by tool, the full stdout and stderr of every run that differs, from the two scratchpad copies,
   and for each whether it passed or failed in each copy. Where a difference is the stderr of
   `tools/audit/gen_retirement_caller_check.py --check`, say whether the two stderr texts are equal once the case of
   the drive letter is ignored, by reading both at their lines in the two copies (no script). **A check that passes in
   act 0 and fails in act 3 is a STOP for the report's first line** (the run is over; nothing is undone): name it and
   give its whole output.

**Act 4 — the report**, `records/cc/reports/cc_report_reserved_word_figure_run_2026_12_15.md`, plain English: the
first checks (each value read, with the command); act 0's summary and its comparison with the committed state; each
commit with its `--stat`; the evidence-pin check's exit and first line; H8's four values; the applier's output
(outcome, checks, the file lines, `cmp_apply.py`'s line, the combined field); act 2 step 5's values; act 3's two
comparison outputs and blobs; the number of untracked paths left; and the self-check: the diff of Z2 for each of its
ten files (`git diff <parent> <commit> -- <file> > "<scratchpad>/diff_<n>.txt"`, read, not copied into the report),
each re-read against `docs/rules/self_check.md`, `docs/rules/conventions.md` and `DEFECT_TYPES.md` read whole, with the
five items of §1's order (ii). A finding is recorded for the Cowork side, not fixed. Keep commit and blob hashes out of
the report's last 25 non-empty lines (the filing-convention guard reads a document's closing lines for a hash beside
words of the kind *removed* or *retired*). Stage the report alone, subject
`report: the figure edit list's run, 2026-12-15`, push, verify.

Your closing message says in short: which commits landed; the evidence-pin check's exit and whether Z1b landed;
whether H8 and the applier gave every expected result; whether Z2b landed; whether act 3 matched the prediction and
whether `guard_state.json` was committed; and, on a stop, at which step and why.

## 4. What this run does not do

It changes no analysis code, test, golden, register, open-items status or tool, decides no algorithm and ratifies
nothing. It judges no edit; it reports what the applier did. It lands
`records/cowork/handoff/cowork_rules_and_plan_in_force.md` and `records/cowork/progress.md` as they stand on disk and
does not edit them. It does not re-aim the decisions register's anchors (the standing file's Owed item 18) or its five
quotes that this run's edits move off their homes (D-180, D-182, D-183, D-187 and D-607; Owed item 20). It runs no tool's writing
form except the guard runner, the applier, `gen_specification_document_set.py` and `gen_period_stratum_split.py` in
act 2 step 5, and the evidence-pin
tool on act 1 step 3's branch, and regenerates no other artifact. It does not run the standing landing run or the
standing lighter applier run.
