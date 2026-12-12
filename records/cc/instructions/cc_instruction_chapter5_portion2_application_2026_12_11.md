# CC instruction — chapter 5's second portion applied, 2026-12-11: this step's files landed, the edit list applied with the established applier, the owed census run, guard runs at start and end

> Written 2026-12-11 by the Cowork session started 21:20 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, **for Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium**: a mechanical run whose results
> are predicted below wherever they have an expected value, so a stronger model would add nothing (R8 of the
> working-method redesign; the rulings log, 2026-12-09, 22:42). It carries out what the rulings log
> `records/cowork/rulings/cowork_rulings_log.md` owes to the next dispatch by its entry of 2026-12-11, 21:08: *"the move
> of the terms to §0 and the L3 act of 21:01 enter by an edit list applied by Claude Code"*; and it runs the census owed
> before any figure rests on M-S47 to M-S51 (`records/cowork/progress.md`). It lands this step's files, applies the
> edit list and runs the census in one run, as the first portion's application did: the files not in git land first
> (the standing file's §2 item 3). The standing lighter applier-run instruction is not used: its act 2 names tools the
> guard now holds as historical records (§2 item 8) and it does not yet carry the regeneration rule (§4, Owed item 6).
>
> **Checked before handover** by the writing session: every blob in §2 was computed on the user's computer from the
> files as they stand; the applier was run by the Cowork side on copies of the two target files outside the repository
> and gave the results predicted in act 2; the census script was run by the Cowork side on the user's computer and gave
> the output blob predicted in act 3; `cmp_guard.py` below is byte for byte the script of the first portion's application
> (`records/cc/instructions/cc_instruction_chapter5_portion1_application_2026_12_11.md`), its hash recomputed. **Checked
> by a fresh reader:** a separate agent checked the edit list against the files and the rulings; its findings were
> checked at the files and applied there (the edit list's §1 item 8) before the blobs below were taken. This file
> follows the first portion's checked dispatch act for act, with one act added (the census); its own values were
> checked at the objects by the writing session. The Cowork side writes this file, never runs it, and does not touch it
> or any file it names while it runs. **Algorithm:** the edit list writes into the L3 specification the instant the
> user ruled at 19:32 (which instant L3 publishes as a phrase end), with the wordings he ruled at 21:01; that changes
> L3's algorithm as its specification defines it, exactly as ruled, and decides nothing new. The rest of the list moves
> terms and fixes staleness. The census reads data and changes nothing. No code changes.
> **If any expected result does not appear, stop at that step and report it, unless the step itself says what to do
> instead** (§2 check 5, act 0 step 3, act 2 step 1, act 3 step 2, act 4 steps 2 to 4). On a stop, never undo a commit.

## 0. What this run does, in plain words

1. **Act 0.** Runs the guard runner once at the start, keeps a copy of its result, and restores `guard_state.json`.
2. **Act 1.** Lands the Cowork side's files of this step in one commit (16 paths, this file among them).
3. **Act 2.** Applies `records/cowork/edit_lists/edit_list_measurement_design_chapter5_portion2_2026_12_11.md` (22
   edits) to two files with `tools/audit/stretch_verify/apply_edit_list.py` and commits them.
4. **Act 3.** Runs the census script `records/cowork/measurement_design_ch5/census_tavern_pairs_chorales.py` once into
   one new file beside it, and commits that file.
5. **Act 4.** Runs the guard runner again and compares it with act 0's copy. Equal: commits `guard_state.json` only if
   it differs from the committed one. Not equal: restores it, regenerates nothing, and reports the differences.
6. **Act 5.** Writes the report and lands it.

**What the application can make stale** [reading]: the two target files are specification text; whether any tool the
guard runs reads the L3 file's statements is not known to this side. **Expected: act 4 equals act 0, except possibly
one difference seen in the earlier applications** (`records/cc/reports/cc_report_chapter4_application_2026_12_11.md`
§5): the stderr of `tools/audit/gen_retirement_caller_check.py --check` differing only in the case of the drive letter
in its traceback's file paths (`c:\\s\\MS` against `C:\\s\\MS`). A difference is not regenerated here; which artifact
moved, and whether its tool's writing form may run, is for the Cowork side to establish.

## 1. Rules for every act

1. Every shell command ends with `; echo "exit:$?"`. Long output goes to a file in your session scratchpad
   (`<scratchpad>` below) and is read with the Read tool.
2. Working-tree files are read with the Read and Grep tools, never with shell text utilities (no `git grep` either).
   Use `python tools/audit/changed_paths.py` instead of `git status`.
3. Stage by explicit path only. Never `git add -A`, `git add .`, `git commit -a`, a rebase, a reset, or a force push.
4. Run the guard runner with a 600000 ms timeout. Never run a tool that `tools/audit/guard_state.json` lists under
   `historical_records`, in any form. Run no tool in writing form except the guard runner, the applier in act 2 and the
   census script in act 3. Edit no tool.
5. Every push is `git push origin master; echo "exit:$?"`, verified by reading `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` with the Read tool: both must hold the new commit.
6. **Restoring `guard_state.json`**, wherever an act says so, is two calls:
   `git cat-file -p HEAD:tools/audit/guard_state.json > tools/audit/guard_state.json; echo "exit:$?"`, then
   `git add tools/audit/guard_state.json; echo "exit:$?"`. Confirm with the Grep tool that it has no line ending in a
   carriage return, and with `changed_paths.py` that it is not listed. Never `git restore` it.
7. Never stage `tools/audit/claude_md_finer_archive.json`, `tools/audit/changed_paths_establishment.json`, the
   untracked `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`, the
   untracked `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`, anything under
   `records/cowork/measurement_design_ch5/__pycache__/`, or anything under `scratch_artifacts/`.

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
   `.git/refs/remotes/origin/master` both read `e1e37939358ec0014bae9175f1f6cddf68eec651` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_chapter5_portion2_application_2026_12_11.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The session-start values** (ruling 2 of 2026-11-27): for `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json`, each command in its own call: `git rev-parse e1e3793935:<path>` and
   `git hash-object <path>` must print the same blob; `git cat-file -s <that blob>` gives its size; the Grep tool, in
   count mode, with the pattern `\r$` on the file gives the lines ending in a carriage return; the size plus that count
   must equal 12041, 122453 and 178409 respectively (the edit list's H3). All holding: none is read. Otherwise read the
   one that differs in full and report it; not a STOP. Declare that this route does not read modification times.
6. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object <path>` on each path in the table, each in its own call; every one
   must print the blob shown. The status column is what `changed_paths.py` must list.

   | Path | Blob on disk | Status |
   |---|---|---|
   | `cowork_derived_specification_measurement_design_2026_12_09.md` | `c115813ac770330033a07cca2064f53910dadb3a` | modified |
   | `records/cowork/rulings/cowork_rulings_log.md` | `c84168bbf4dc623c65f62319d97bb5e495995620` | modified |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `dfc1174901870aa66d8cfc07980259b64ef6892c` | modified |
   | `records/cowork/progress.md` | `1f2f43ed014524f44691c76fa38bbd793489a3ac` | modified |
   | `ratification_surfaces/cowork_measurement_design_chapter5_portion2_ratification_surface_2026_12_11.md` | `cb0a482d168e724e18dea12c8907078c514728e8` | untracked |
   | `records/cowork/measurement_design_ch5/census_phrases_cadences.py` | `2582c4fda3660942c5be7d55001d1e9b33a47b20` | untracked |
   | `records/cowork/measurement_design_ch5/census_phrases_cadences_dcml_2026_12_11.tsv` | `29ea81c3b48cfcaf958daccfcba0235f93d3022d` | untracked |
   | `records/cowork/measurement_design_ch5/census_phrases_cadences_wir_2026_12_11.tsv` | `416363d09bad8bf528f4875fbb340a6c40528512` | untracked |
   | `records/cowork/measurement_design_ch5/census_tavern_pairs_chorales.py` | `cd1be09c6b9c182d37e1ba31f23b97dbebe8eeee` | untracked |
   | `records/cowork/measurement_design_ch5/portion2_reader_findings_2026_12_11.md` | `41fc7c8e3c4f21d0e21bb6d3000d3b9aaaead534` | untracked |
   | `records/cowork/measurement_design_ch5/portion2_reader_findings_answers_2026_12_11.md` | `43df48932cc1b7e9f2af1e1373e18a7e87450ef7` | untracked |
   | `records/cowork/measurement_design_ch5/portion2_second_reader_findings_2026_12_11.md` | `ced288b4cb4acf770841c6fc0d0c93098ccb1287` | untracked |
   | `records/cowork/measurement_design_ch5/portion2_second_reader_findings_answers_2026_12_11.md` | `7ce6f244c12e7374472f11955109ec7fe6071872` | untracked |
   | `records/cowork/measurement_design_ch5/portion2_surface_reader_findings_2026_12_11.md` | `fe05a2f012d51571384275013b3b3dc41b51ae03` | untracked |
   | `records/cowork/edit_lists/edit_list_measurement_design_chapter5_portion2_2026_12_11.md` | `433dd0b85f5e3eda91aa12c12113ff0f654ca0b8` | untracked |
   | `records/cc/instructions/cc_instruction_chapter5_portion2_application_2026_12_11.md` (this file) | the pin of check 4 | untracked |

   For the rows marked *modified*, the start commit's blob differs (no check needed). The one target file already in
   git, `git hash-object` and `git rev-parse e1e3793935:<path>` in their own calls, both printing:

   | Target file | Blob at the start commit and on disk |
   |---|---|
   | `cowork_derived_specification_l3_2026_11_08.md` | `63c57ac07ae838b6acc1de05f6c3e2dbf81b7e2d` |

   - **STOP class:** any tracked modification other than the *modified* rows above and
     `tools/audit/claude_md_finer_archive.json`; that archive file at a blob other than
     `1df4f20771b6782cbb965c293db4d445bc7ec892`; any blob above that differs; any untracked file under
     `records/cowork/`, `records/cc/reports/`, `ratification_surfaces/` or `reading_pass/` not in the table, other than
     `records/cowork/measurement_design_ch5/__pycache__/` (rule 7); any untracked file under `records/cc/instructions/`
     other than this file and the `-1.md` file of rule 7 (untracked, never touched, not a STOP).
   - **Listed, not landed, not a STOP:** every other untracked path (under `scratch_artifacts/`, `Claude outputs/`,
     the `.mscx` file of rule 7 and the rest). Report their number; it has no expected value.

## 3. The acts, in order

**Act 0 — the guard run at the start (nothing committed).**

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

2. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_s_out.txt" 2>&1; echo "exit:$?"` (timeout 600000 ms):
   exit 0. Copy the result to `<scratchpad>/guard_s.json` (`git hash-object -w tools/audit/guard_state.json`, then
   `git cat-file -p <that hash> > "<scratchpad>/guard_s.json"`), record its blob as **the start-run blob**, then restore
   `guard_state.json` by rule 6. Read its `summary` with the Grep tool and report it. If
   `tools/audit/changed_paths_establishment.json` is now listed as modified, report it and never stage it.
3. `git cat-file -p 1a675cb9cdec98641bf9077e651c2a028d77e1d7 > "<scratchpad>/guard_committed.json"; echo "exit:$?"`
   (the start commit's `guard_state.json`), then
   `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_committed.json" "<scratchpad>/guard_s.json" > "<scratchpad>/cmp_s.txt" 2>&1; echo "exit:$?"`,
   read. **For the report only, not a STOP:** the start run's differences from the committed state, which date from
   before this run.

**Act 1 — land the Cowork side's files.** Stage exactly the 16 paths of the table in §2 check 6, in one `git add`
naming them all. `python tools/audit/changed_paths.py --staged > "<scratchpad>/staged_z1.txt" 2>&1; echo "exit:$?"`,
read: exactly those 16. Commit, subject `record: the Cowork side's files of chapter 5's second portion, its edit list,
census script and dispatch of 2026-12-11`. Push and verify. `git show --stat HEAD` into a scratchpad file: 4 modified,
12 added, nothing else. **Commit Z1.**

**Act 2 — apply the edit list.** Each command in its own call.

1. `python -I tools/audit/stretch_verify/apply_edit_list.py records/cowork/edit_lists/edit_list_measurement_design_chapter5_portion2_2026_12_11.md . "<scratchpad>/apply_report.json" > "<scratchpad>/apply_out.txt" 2>&1; echo "exit:$?"`:
   **exit 0**. Read the output: its last line `outcome applied`, the line before it
   `checks C1=True C2=True C3=True C4=True`, 22 edit lines each with `occurrences 1`, and two file lines whose *after*
   parts read:

   | File | After: blob, bytes, line feeds |
   |---|---|
   | `cowork_derived_specification_measurement_design_2026_12_09.md` | `78284ef323d772c20d0023ee6e1397ca7b291e12` 397971 3924 |
   | `cowork_derived_specification_l3_2026_11_08.md` | `56c07cd70a52a0a3c2a42f05bf51e96da203dad9` 280589 2439 |

   With the Grep tool on `<scratchpad>/apply_report.json`: `"combined": []`. Then `git hash-object` on each of the two
   files, each in its own call: the blobs above. **Any miss in this step, or exit other than 0:**
   `git restore --source=HEAD --staged --worktree` naming the two files in one command, confirm with
   `changed_paths.py` and with the Glob tool that no file named `*.apply_edit_list.tmp` is left beside them, then skip
   to act 3.
2. Stage exactly the two files; `changed_paths.py --staged` into a scratchpad file: those two. Commit, subject
   exactly the edit list's H7: `spec: chapter 5's second portion applied: OQ-M13's L3 act written into the L3
   specification and the portion's terms moved to §0 of the measurement-design specification, with staleness fixes
   (rulings of 2026-12-11, 19:32, 21:01 and 21:08)`. Push and verify. `git show --stat HEAD`: the two files, modified,
   nothing else. **Commit Z2.**

**Act 3 — the census.** Each command in its own call.

1. `python -I records/cowork/measurement_design_ch5/census_tavern_pairs_chorales.py . records/cowork/measurement_design_ch5/census_tavern_pairs_chorales_2026_12_11.tsv > "<scratchpad>/census_out.txt" 2>&1; echo "exit:$?"`:
   exit 0, and the scratchpad file empty (the script writes only to the named file). The script reads the nested clone
   `tools/dcml/when_in_rome` through git objects and writes one file.
2. `git hash-object records/cowork/measurement_design_ch5/census_tavern_pairs_chorales_2026_12_11.tsv; echo "exit:$?"`:
   expected `5382f8557d2668c892adc31d81d113e6836e36e5` (3580 bytes, 59 line feeds; its first line names the clone's
   commit `aa7539f1cf480997a68998405c0783ebf6339c16`). Read the file with the Read tool. **If the blob differs, or the
   exit is not 0:** not a STOP; report the exit, the stderr in the scratchpad file and the file's first line, and go on
   (the file is committed if it exists, since the Cowork side reads its content, not its blob).
3. Stage that file alone; `changed_paths.py --staged`: that one path. Commit, subject `record: census of the TAVERN
   pairs' phrase and section marks and of the chorales' phrase marks per source, owed before any figure rests on M-S47
   to M-S51 (2026-12-11)`. Push and verify. `git show --stat HEAD`: that file, added, nothing else. **Commit Z3.**

**Act 4 — the guard run at the end.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_e_out.txt" 2>&1; echo "exit:$?"` (timeout 600000 ms):
   exit 0. Copy it to `<scratchpad>/guard_e.json` the way act 0 does (`git hash-object -w`, then `git cat-file -p`)
   and record **the end-run blob**. Copy only: do not restore `guard_state.json` in this step.
2. `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_s.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_e.txt" 2>&1; echo "exit:$?"`,
   read.
3. **If it exits 0** (one line ending `differences 0`, the end-run blob equal to the start-run blob) and the end-run
   blob is not `1a675cb9cdec98641bf9077e651c2a028d77e1d7`: stage `tools/audit/guard_state.json` alone, subject
   `record: guard state after chapter 5's second portion was applied, 2026-12-11`, push, verify, `git show --stat`:
   that path alone (**Commit Z4**). If it exits 0 and the blob equals that one, restore by rule 6 and commit nothing.
4. **If it does not exit 0:** restore by rule 6, commit nothing, and put in the report, tool by tool, the full stdout
   and stderr of every run that differs, from the two scratchpad copies. Where the one difference is the stderr of
   `tools/audit/gen_retirement_caller_check.py --check`, say whether the two stderr texts are equal once the case of the
   drive letter is ignored, by reading both at their lines in the two copies (no script). This is the expected outcome
   named in §0, not a STOP.

**Act 5 — the report**, `records/cc/reports/cc_report_chapter5_portion2_application_2026_12_11.md`, plain English: the
first checks (each value read, with the command); act 0's summary and its comparison with the committed state; each
commit with its `--stat`; the applier's output (outcome, checks, the two file lines); the census's exit and blob (its
figures are not copied into the report); act 4's comparison output and blobs; the number of untracked paths left; and
the self-check: the diff of Z2 (`git diff <Z1> <Z2> -- <the two files> > "<scratchpad>/z2_diff.txt"`, read, not copied
into the report) re-read against `docs/rules/self_check.md`, `docs/rules/conventions.md` and `DEFECT_TYPES.md` read
whole, with the five items of §1's order (ii). A finding is recorded for the Cowork side, not fixed. Keep commit and
blob hashes out of the report's last 25 non-empty lines (the filing-convention guard reads a document's closing lines
for a hash beside words of the kind *removed* or *retired*). Stage the report alone, subject `report: chapter 5's
second portion application of 2026-12-11`, push, verify.

Your closing message says in short: which commits landed; whether the applier gave every expected result; whether the
census gave the expected blob; whether act 4 equalled act 0 and whether `guard_state.json` was committed; and, on a
stop, at which step and why.

## 4. What this run does not do

It changes no analysis code, test, golden, register, open-items status or tool, decides no algorithm and ratifies
nothing. It judges no edit; it reports what the applier did. It reads no census figure into any specification. It runs
no tool's writing form except the guard runner, the applier and the census script, and regenerates no other artifact.
It does not run the standing landing run or the standing lighter applier run.
