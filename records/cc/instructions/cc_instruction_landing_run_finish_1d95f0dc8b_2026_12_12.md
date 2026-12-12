# CC instruction — finishing the landing run of 1d95f0dc8b, 2026-12-12: the Cowork side's two files landed, the rewritten evidence-pin artifact committed, the end-state guard run

> Written 2026-12-12 by the Cowork session started 19:07 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-fable-5-2`, **for Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium**: a mechanical run with stop
> conditions. It finishes the standing landing run that stopped at its act 2 after its landing commit `1d95f0dc8b`
> (its report: `records/cc/reports/cc_report_landing_run_1d95f0dc8b.md`, commit `f3bdf33814`). That run left
> `tools/audit/evidence_pin_membership.json` written anew and uncommitted, and did not make its end-state guard run.
> The user's order of 2026-12-12, 19:07: settle the stop, and if the artifact's movement is established as correct,
> one short instruction that commits the artifact and makes the end-state guard run.
>
> **What the Cowork side established at the objects** (the full account is in `records/cowork/progress.md`, *State*).
> The file on disk is blob `caff59929450d13a171d4817bd956af158367bdc`; against the committed blob
> `fb02ea5d5665a2a9b22736a323d5d5f4db0fecdf` it has one added key, three added lines and no removed line: in the table
> `named_in_a_ruling_record_but_not_generated` → `documents`, the surface
> `cowork_measurement_design_granularity_surface_2026_12_09.md` with the record
> `records/cowork/rulings/cowork_rulings_log.md`. The cause is the log's entry of 2026-12-09, 22:21, whose *Provenance*
> paragraph names that surface; it entered git in commit `15b720374d` (2026-12-11), and the artifact was last
> committed before that, in `76f3a67d0d` (2026-12-09). No member, pin or count of the artifact moves. The movement is correct. The landing run was right to stop: its
> own rule admits a movement only where its landing commit caused it.
>
> **Checked before handover** by the writing session: every blob below was computed on the user's computer from the
> files as they stand; `gen_evidence_pin_membership.py --check` exited 0 there on the file as it stands; `cmp_guard.py`
> below is byte for byte the script of the dispatch
> `records/cc/instructions/cc_instruction_l3_dcml_cadence_vocabulary_application_2026_12_12.md`, its hash recomputed;
> act 3's expected output was produced by running that script on the committed guard state against a copy of it in
> which the evidence-pin run and the `summary` were replaced by those of the guard state at commit `6ca1896e17`, where
> that check passed. The guard runner itself was not run by the Cowork side. The Cowork side writes this file, never
> runs it, and does not touch it or any file it names while it runs. **Algorithm:** none; no specification and no code
> changes. **If any expected result does not appear, stop at that step and report it, unless the step itself says
> what to do instead** (§2 check 5, act 3 step 5). On a stop, never undo a commit.

## 0. What this run does, in plain words

1. **Act 1.** Lands the Cowork side's two files in one commit: `records/cowork/progress.md` and this file.
2. **Act 2.** Checks that the artifact on disk re-derives, and commits it as it stands. It is not written anew.
3. **Act 3.** Runs the guard runner once and compares the result with the committed guard state. Expected: exactly
   one run differs, the evidence-pin check, which now passes. If so, commits `guard_state.json`. If not, restores it
   and reports.
4. **Act 4.** Writes the report and lands it.

## 1. Rules for every act

1. Every shell command ends with `; echo "exit:$?"`. Long output goes to a file in your session scratchpad
   (`<scratchpad>` below) and is read with the Read tool.
2. Working-tree files are read with the Read and Grep tools, never with shell text utilities (no `git grep` either).
   Use `python tools/audit/changed_paths.py` instead of `git status`.
3. Stage by explicit path only. Never `git add -A`, `git add .`, `git commit -a`, a rebase, a reset, or a force push.
4. Run the guard runner with a 600000 ms timeout. Never run a tool that `tools/audit/guard_state.json` lists under
   `historical_records`, in any form. Run no tool in writing form except the guard runner. **Never run
   `tools/audit/gen_evidence_pin_membership.py` without `--check`:** the file on disk is the one that was checked.
   Edit no tool.
5. Every push is `git push origin master; echo "exit:$?"`, verified by reading `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` with the Read tool: both must hold the new commit.
6. **Restoring `guard_state.json`**, where act 3 says so, is two calls:
   `git cat-file -p HEAD:tools/audit/guard_state.json > tools/audit/guard_state.json; echo "exit:$?"`, then
   `git add tools/audit/guard_state.json; echo "exit:$?"`. Confirm with the Grep tool that it has no line ending in a
   carriage return, and with `changed_paths.py` that it is not listed. Never `git restore` it.
7. Never stage `tools/audit/claude_md_finer_archive.json`, `tools/audit/changed_paths_establishment.json`, the
   untracked `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`, the
   untracked `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`, anything under
   `records/cowork/measurement_design_ch5/__pycache__/`, or anything under `scratch_artifacts/`.
8. Do not run the standing landing run, `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`.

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
   `.git/refs/remotes/origin/master` both read `f3bdf338143d447e05290999a9d462721dab201b` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_landing_run_finish_1d95f0dc8b_2026_12_12.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The session-start values** (ruling 2 of 2026-11-27): for `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json`, each command in its own call: `git rev-parse f3bdf33814:<path>` and
   `git hash-object <path>` must print the same blob; `git cat-file -s <that blob>` gives its size; the Grep tool, in
   count mode, with the pattern `\r$` on the file gives the lines ending in a carriage return; the size plus that count
   must equal 12041, 122453 and 178409 respectively. All holding: none is read. Otherwise read the one that differs in
   full and report it; not a STOP. Declare that this route does not read modification times.
6. **The size cap** (act 1 lands `records/cowork/progress.md`): `python tools/audit/size_cap_check.py; echo "exit:$?"`
   must exit 0. Otherwise STOP and report its whole output.
7. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object <path>` on each path in the table, each in its own call; every one
   must print the blob shown. The status column is what `changed_paths.py` must list.

   | Path | Blob on disk | Status |
   |---|---|---|
   | `tools/audit/evidence_pin_membership.json` | `caff59929450d13a171d4817bd956af158367bdc` | modified |
   | `records/cowork/progress.md` | `628345cf21d245f3d91655de2086f77ff4e853d4` | modified |
   | `records/cc/instructions/cc_instruction_landing_run_finish_1d95f0dc8b_2026_12_12.md` (this file) | the pin of check 4 | untracked |

   Also, each in its own call: `git rev-parse f3bdf33814:tools/audit/evidence_pin_membership.json; echo "exit:$?"` must
   print `fb02ea5d5665a2a9b22736a323d5d5f4db0fecdf`, and `git rev-parse f3bdf33814:tools/audit/guard_state.json; echo "exit:$?"`
   and `git hash-object tools/audit/guard_state.json; echo "exit:$?"` must both print
   `1a675cb9cdec98641bf9077e651c2a028d77e1d7`.

   - **STOP class:** any tracked modification other than the two *modified* rows above and
     `tools/audit/claude_md_finer_archive.json`; that archive file at a blob other than
     `1df4f20771b6782cbb965c293db4d445bc7ec892`; any blob above that differs; any untracked file under
     `records/cowork/`, `records/cc/reports/`, `ratification_surfaces/` or `reading_pass/`, other than
     `records/cowork/measurement_design_ch5/__pycache__/` (rule 7); any untracked file under `records/cc/instructions/`
     other than this file and the `-1.md` file of rule 7 (untracked, never touched, not a STOP).
   - **Listed, not landed, not a STOP:** every other untracked path (under `scratch_artifacts/`, `Claude outputs/`,
     `Codex research inventory/`, `docs/research_papers/`, `external resarch summary/`, the `.mscx` file of rule 7 and
     the rest). Report their number; it has no expected value.

## 3. The acts, in order

**Act 1 — land the Cowork side's two files.** Stage exactly `records/cowork/progress.md` and
`records/cc/instructions/cc_instruction_landing_run_finish_1d95f0dc8b_2026_12_12.md`, in one `git add` naming both.
`python tools/audit/changed_paths.py --staged > "<scratchpad>/staged_z1.txt" 2>&1; echo "exit:$?"`, read: exactly
those two. Commit, subject `record: the Cowork side's files settling the stop of the landing run of 1d95f0dc8b:
progress file and dispatch of 2026-12-12`. Push and verify. `git show --stat HEAD` into a scratchpad file: 1 modified,
1 added, nothing else. **Commit Z1.**

**Act 2 — commit the artifact as it stands.** Each command in its own call.

1. `python tools/audit/gen_evidence_pin_membership.py --check > "<scratchpad>/pin_check.txt" 2>&1; echo "exit:$?"`:
   **exit 0**, the output's first line `the evidence pin's class membership re-derives`. Exit 1 or 2: STOP; do not run
   the writing form.
2. `git hash-object tools/audit/evidence_pin_membership.json; echo "exit:$?"` must still print
   `caff59929450d13a171d4817bd956af158367bdc`. Otherwise STOP.
3. Stage that file alone; `changed_paths.py --staged` into a scratchpad file: that path alone. Commit, subject
   `record: evidence_pin_membership.json regenerated after the rulings log's entry of 2026-12-09, 22:21 entered the
   tree in 15b720374d`. Push and verify. `git show --stat HEAD`: that path alone, 3 insertions, no deletion.
   `git rev-parse HEAD:tools/audit/evidence_pin_membership.json; echo "exit:$?"` must print the blob of step 2.
   **Commit Z2.**

**Act 3 — the end-state guard run.**

1. Write with the Write tool, exactly, `<scratchpad>/cmp_guard.py` below (it ends with one line feed after its last
   line). `git hash-object "<scratchpad>/cmp_guard.py"` must print `ee0d0089cc41b0085657d42c91c9d65b3c664eff`; otherwise
   STOP.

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

2. `git cat-file -p 1a675cb9cdec98641bf9077e651c2a028d77e1d7 > "<scratchpad>/guard_committed.json"; echo "exit:$?"`
   (the committed `guard_state.json`, the same blob at the start commit and at Z2).
3. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_e_out.txt" 2>&1; echo "exit:$?"` (timeout 600000 ms):
   exit 0. Copy the result to `<scratchpad>/guard_e.json` (`git hash-object -w tools/audit/guard_state.json`, then
   `git cat-file -p <that hash> > "<scratchpad>/guard_e.json"`) and record that hash as **the end-run blob**. Copy
   only: do not restore `guard_state.json` in this step. If `tools/audit/changed_paths_establishment.json` is now
   listed as modified, report it and never stage it.
4. `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_committed.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_e.txt" 2>&1; echo "exit:$?"`,
   read. **Expected: exit 1, and exactly these three lines:**

   ```
   DIFF ('run differs', ('tools/audit/gen_evidence_pin_membership.py', ('--check',)), ['exit_code', 'stdout', 'verdict'])
   DIFF ('top level', 'summary')
   runs 76 -> 76 summary 76 63 13 27 differences 2
   ```

   **If exactly that:** stage `tools/audit/guard_state.json` alone; `changed_paths.py --staged`: that path alone.
   Commit, subject `close: end-state guard run after the landing run of 1d95f0dc8b`. Push and verify.
   `git show --stat HEAD`: that path alone. **Commit Z3.**
5. **If anything else** (other lines, more lines, or exit 0, which would mean the evidence-pin check still fails
   inside the guard run): restore by rule 6, commit nothing, and put in the report the whole of `cmp_e.txt` and, tool
   by tool, the full stdout and stderr of every differing run other than the evidence-pin run, from the two scratchpad
   copies. Where a difference is the stderr of `tools/audit/gen_retirement_caller_check.py --check`, say whether the
   two stderr texts are equal once the case of the drive letter is ignored, by reading both at their lines in the two
   copies (no script). Not a STOP: go on to act 4.

**Act 4 — the report**, `records/cc/reports/cc_report_landing_run_finish_1d95f0dc8b.md`, short, plain English: the
first checks (each value read, with the command); each commit with its `--stat`; act 2's check output; act 3's
comparison output as printed, the end-run blob, and whether Z3 was made; the number of untracked paths left
(`changed_paths.py` once more); the start time and `date -Iseconds` before the report, with the difference; every
departure from this file, declared; and the self-check: the diff of Z2
(`git diff <Z1> <Z2> -- tools/audit/evidence_pin_membership.json > "<scratchpad>/z2_diff.txt"; echo "exit:$?"`, read)
and the report itself, re-read against `DEFECT_TYPES.md` read whole and the five items of §1's order (ii). A finding
is recorded for the Cowork side, not fixed. No recommendation is written anywhere. Keep commit and blob hashes out of
the report's last 25 non-empty lines (the filing-convention guard reads a document's closing lines for a hash beside
words of the kind *removed* or *retired*). Stage the report alone, subject
`report: the landing run of 1d95f0dc8b finished, 2026-12-12` (on a stop:
`report: the finishing of the landing run of 1d95f0dc8b, stopped as the report says`), push, verify,
`git show --stat HEAD`: that path alone.

Your closing message says in short: which commits landed, each by full hash, and `origin/master` at the last; whether
the check of act 2 exited 0; whether act 3 printed the three expected lines and whether `guard_state.json` was
committed; and, on a stop, at which step and why.

## 4. What this run does not do

It changes no specification, analysis code, test, golden, register, open-items status or tool, decides no algorithm
and ratifies nothing. It writes no artifact anew: the evidence-pin artifact is committed as it stands on disk. It runs
no tool's writing form except the guard runner. It does not run the standing landing run or the standing lighter
applier run, and it does not touch `records/cowork/handoff/cowork_rules_and_plan_in_force.md`.
