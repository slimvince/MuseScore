# CC instruction — chapter 5's first portion and elaborations applied, 2026-12-11: this step's files landed, the edit list applied with the established applier, guard runs at start and end

> Written 2026-12-11 by the Cowork session started 17:42 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, **for Claude Code on Sonnet (`claude-sonnet-5-5`), effort medium**: a mechanical run whose results
> are predicted below wherever they have an expected value, so a stronger model would add nothing (R8 of the
> working-method redesign; the rulings log, 2026-12-09, 22:42). It carries out two acts the rulings log
> `records/cowork/rulings/cowork_rulings_log.md` owes to the next dispatch: the entry of 2026-12-11, 17:39 (one sentence
> beneath OQ-L2-13 in the L2 specification) and the entry of 17:40 (chapter 5's new terms moved to §0 *"by an edit list
> applied by Claude Code"*). It lands this step's files and applies the edit list in one run, as chapter 4's application
> did: the files not in git land first (the standing file's §2 item 3), and one run in place of a landing run and an
> applier run follows the user's rule that Claude Code is used rarely (ruling 3 of 2026-12-02, 23:50, to which the
> standing file's §2 item 4 points). The standing lighter applier-run instruction is not used: its act 2 names four
> tools the guard now holds as historical records (§2 item 8) and it does not yet carry the regeneration rule (§4, Owed
> item 6).
>
> **Checked before handover** by the writing session: every blob in §2 was computed on the user's computer from the
> files as they stand; the applier was run by the Cowork side on copies of the two target files outside the repository,
> on the computer and again in its own workspace, and gave the results predicted in act 2 both times; `cmp_guard.py`
> below is byte for byte the script of chapter 4's application
> (`records/cc/instructions/cc_instruction_chapter4_application_2026_12_11.md`), its hash recomputed. **Checked by a
> fresh reader:** a separate agent, given the edit list, the two target files before and after it
> and the rulings log's entries of 17:38 to 17:40, checked the edit list; its findings were checked at the files and
> applied there (the edit list's §1 item 6) before the blobs below were taken. This file follows chapter 4's checked
> dispatch act for act; its own values were checked at the objects by the writing session. The Cowork side writes this file, never runs it, and does not touch it or any file it
> names while it runs. **Algorithm:** the edit list changes no rule of the analysis or of the measurement, decides
> nothing and changes no code; it moves terms, records a ruling already taken and fixes staleness.
> **If any expected result does not appear, stop at that step and report it, unless the step itself says what to do
> instead** (§2 check 5, act 0 step 3, act 2 step 1, act 3 steps 2 to 4). On a stop, never undo a commit.

## 0. What this run does, in plain words

1. **Act 0.** Runs the guard runner once at the start, keeps a copy of its result, and restores `guard_state.json`.
2. **Act 1.** Lands the Cowork side's files of this step in one commit (20 paths, this file among them).
3. **Act 2.** Applies `records/cowork/edit_lists/edit_list_measurement_design_chapter5_portion1_2026_12_11.md` (11
   edits) to two files with `tools/audit/stretch_verify/apply_edit_list.py` and commits them.
4. **Act 3.** Runs the guard runner again and compares it with act 0's copy. Equal: commits `guard_state.json` only if
   it differs from the committed one. Not equal: restores it, regenerates nothing, and reports the differences.
5. **Act 4.** Writes the report and lands it.

**What the application can make stale** [reading]: the two target files are documentation, and none of the tools the
guard runs is known to this side to read either file's §0 table or OQ-L2-13's text. **Expected: act 3 equals act 0,
except possibly one difference seen in chapter 4's application** (`records/cc/reports/cc_report_chapter4_application_2026_12_11.md`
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
   `historical_records`, in any form. Run no tool in writing form except the guard runner. Edit no tool.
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
   `.git/refs/remotes/origin/master` both read `fdbce9ea8c89e8690c4f233f721ad6a7d2b10b77` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_chapter5_portion1_application_2026_12_11.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The session-start values** (ruling 2 of 2026-11-27): for `STATUS.md`, `DECISIONS.md` and
   `tools/audit/nongating_apparatus_rows.json`, each command in its own call: `git rev-parse fdbce9ea8c:<path>` and
   `git hash-object <path>` must print the same blob; `git cat-file -s <that blob>` gives its size; the Grep tool, in
   count mode, with the pattern `\r$` on the file gives the lines ending in a carriage return; the size plus that count
   must equal 12041, 122453 and 178409 respectively (the edit list's H3). All holding: none is read. Otherwise read the
   one that differs in full and report it; not a STOP. Declare that this route does not read modification times.
6. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object <path>` on each path in the table, each in its own call; every one
   must print the blob shown. The status column is what `changed_paths.py` must list.

   | Path | Blob on disk | Status |
   |---|---|---|
   | `cowork_derived_specification_measurement_design_2026_12_09.md` | `bec7565c1bcd8ad9a5a5ea1d579263248f10df04` | modified |
   | `reading_pass/research_sorting.md` | `6f2ea741150096937b67049266887c22b6dae83d` | modified |
   | `reading_pass/academia_question_queue.md` | `c5576e6c56f19dc08b4fa18191e7e69acfb87b91` | modified |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `8d3ac9a9fae76c3639431d3558b236fbe9498cc8` | modified |
   | `records/cowork/rulings/cowork_rulings_log.md` | `d0940fbfaade332507bf45e781967b54871ae530` | modified |
   | `records/cowork/progress.md` | `744b611fa520086fd377c6538901b9e5be294c4d` | modified |
   | `ratification_surfaces/cowork_measurement_design_chapter5_portion1_ratification_surface_2026_12_11.md` | `3de99001091f20ddfb9fd88171d8cfeea16a590a` | untracked |
   | `records/cowork/measurement_design_ch5/census_chapter5_marks.py` | `f88cd46d5d0970f7499ab1544fbe447a603cdc08` | untracked |
   | `records/cowork/measurement_design_ch5/census_chapter5_marks_2026_12_11.tsv` | `beb22c9b3e3f35382c855290750734253a88721e` | untracked |
   | `records/cowork/measurement_design_ch5/census_chord_types.py` | `a8d88ed86e2bcf046dd63f9d3378b72d01c41681` | untracked |
   | `records/cowork/measurement_design_ch5/census_chord_types_2026_12_11.tsv` | `89e3f95e3dae0c84d06c2488dafec34425a9df8b` | untracked |
   | `records/cowork/measurement_design_ch5/census_elaborations.py` | `0caffb2f3e2eec2889a1e314c88d6cf5f7d03986` | untracked |
   | `records/cowork/measurement_design_ch5/census_elaborations_2026_12_11.tsv` | `246166dc2329d9630eb28f1946cbaafb7452d939` | untracked |
   | `records/cowork/measurement_design_ch5/census_figures.py` | `01f582ac3929e9f6649224f12bd50da09e54229f` | untracked |
   | `records/cowork/measurement_design_ch5/census_figures_2026_12_11.tsv` | `901de72562445024339fcd7e1f27393da15cf7d3` | untracked |
   | `records/cowork/measurement_design_ch5/size_unfigured_bass.py` | `d608818b3dac508ea5818cacbb3cf50a029010b1` | untracked |
   | `records/cowork/measurement_design_ch5/size_unfigured_bass_2026_12_11.tsv` | `32afd157940171a1c5eb6ed1175a19c72838d7c8` | untracked |
   | `records/cowork/measurement_design_ch5/surface_reader_findings_2026_12_11.md` | `4cfbab03f8433bb97f0986105ad6aa54d30f9b9a` | untracked |
   | `records/cowork/edit_lists/edit_list_measurement_design_chapter5_portion1_2026_12_11.md` | `eb8b4fe9a9fd82327a4e56e26ce42f5fab6e3ba9` | untracked |
   | `records/cc/instructions/cc_instruction_chapter5_portion1_application_2026_12_11.md` (this file) | the pin of check 4 | untracked |

   For the rows marked *modified*, the start commit's blob differs (no check needed). The one target file already in
   git, `git hash-object` and `git rev-parse fdbce9ea8c:<path>` in their own calls, both printing:

   | Target file | Blob at the start commit and on disk |
   |---|---|
   | `cowork_derived_specification_l2_2026_10_10.md` | `5cf0097e66f750595f2f1c44ed82be1919200588` |

   - **STOP class:** any tracked modification other than the *modified* rows above and
     `tools/audit/claude_md_finer_archive.json`; that archive file at a blob other than
     `1df4f20771b6782cbb965c293db4d445bc7ec892`; any blob above that differs; any untracked file under
     `records/cowork/`, `records/cc/reports/`, `ratification_surfaces/` or `reading_pass/` not in the table; any
     untracked file under `records/cc/instructions/` other than this file and the `-1.md` file of rule 7 (untracked,
     never touched, not a STOP).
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
3. `git cat-file -p b9b74ce522a88bed40fd03d021e1d24e1194f205 > "<scratchpad>/guard_committed.json"; echo "exit:$?"`
   (the start commit's `guard_state.json`), then
   `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_committed.json" "<scratchpad>/guard_s.json" > "<scratchpad>/cmp_s.txt" 2>&1; echo "exit:$?"`,
   read. **For the report only, not a STOP:** the start run's differences from the committed state, which date from
   before this run.

**Act 1 — land the Cowork side's files.** Stage exactly the 20 paths of the table in §2 check 6, in one `git add`
naming them all. `python tools/audit/changed_paths.py --staged > "<scratchpad>/staged_z1.txt" 2>&1; echo "exit:$?"`,
read: exactly those 20. Commit, subject `record: the Cowork side's files of chapter 5's first portion and
elaborations, its edit list and its dispatch of 2026-12-11`. Push and verify. `git show --stat HEAD` into a scratchpad
file: 6 modified, 14 added, nothing else. **Commit Z1.**

**Act 2 — apply the edit list.** Each command in its own call.

1. `python -I tools/audit/stretch_verify/apply_edit_list.py records/cowork/edit_lists/edit_list_measurement_design_chapter5_portion1_2026_12_11.md . "<scratchpad>/apply_report.json" > "<scratchpad>/apply_out.txt" 2>&1; echo "exit:$?"`:
   **exit 0**. Read the output: its last line `outcome applied`, the line before it
   `checks C1=True C2=True C3=True C4=True`, 11 edit lines each with `occurrences 1`, and two file lines whose *after*
   parts read:

   | File | After: blob, bytes, line feeds |
   |---|---|
   | `cowork_derived_specification_measurement_design_2026_12_09.md` | `b4d8b2b5b65662b5b046ad49119feb07b682e609` 332403 3312 |
   | `cowork_derived_specification_l2_2026_10_10.md` | `508b4e0d5d2b9979dec482c33aee4ccbe360c02f` 259793 2772 |

   With the Grep tool on `<scratchpad>/apply_report.json`: `"combined": []`. Then `git hash-object` on each of the two
   files, each in its own call: the blobs above. **Any miss in this step, or exit other than 0:**
   `git restore --source=HEAD --staged --worktree` naming the two files in one command, confirm with
   `changed_paths.py` and with the Glob tool that no file named `*.apply_edit_list.tmp` is left beside them, then skip
   to act 3.
2. Stage exactly the two files; `changed_paths.py --staged` into a scratchpad file: those two. Commit, subject
   exactly the edit list's H7: `spec: chapter 5's first portion and elaborations applied: their terms moved to §0 of the
   measurement-design specification and the widening of OQ-L2-13's interim recorded in the L2 file, with staleness
   fixes (rulings of 2026-12-11, 17:39 and 17:40)`. Push and verify. `git show --stat HEAD`: the two files, modified,
   nothing else. **Commit Z2.**

**Act 3 — the guard run at the end.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_e_out.txt" 2>&1; echo "exit:$?"` (timeout 600000 ms):
   exit 0. Copy it to `<scratchpad>/guard_e.json` the way act 0 does (`git hash-object -w`, then `git cat-file -p`)
   and record **the end-run blob**. Copy only: do not restore `guard_state.json` in this step.
2. `python "<scratchpad>/cmp_guard.py" "<scratchpad>/guard_s.json" "<scratchpad>/guard_e.json" > "<scratchpad>/cmp_e.txt" 2>&1; echo "exit:$?"`,
   read.
3. **If it exits 0** (one line ending `differences 0`, the end-run blob equal to the start-run blob) and the end-run
   blob is not `b9b74ce522a88bed40fd03d021e1d24e1194f205`: stage `tools/audit/guard_state.json` alone, subject
   `record: guard state after chapter 5's first portion was applied, 2026-12-11`, push, verify, `git show --stat`:
   that path alone (**Commit Z3**). If it exits 0 and the blob equals that one, restore by rule 6 and commit nothing.
4. **If it does not exit 0:** restore by rule 6, commit nothing, and put in the report, tool by tool, the full stdout
   and stderr of every run that differs, from the two scratchpad copies. Where the one difference is the stderr of
   `tools/audit/gen_retirement_caller_check.py --check`, say whether the two stderr texts are equal once the case of the
   drive letter is ignored, by reading both at their lines in the two copies (no script). This is the expected outcome
   named in §0, not a STOP.

**Act 4 — the report**, `records/cc/reports/cc_report_chapter5_portion1_application_2026_12_11.md`, plain English: the
first checks (each value read, with the command); act 0's summary and its comparison with the committed state; each
commit with its `--stat`; the applier's output (outcome, checks, the two file lines); act 3's comparison output and
blobs; the number of untracked paths left; and the self-check: the diff of Z2 (`git diff <Z1> <Z2> -- <the two files> >
"<scratchpad>/z2_diff.txt"`, read, not copied into the report) re-read against `docs/rules/self_check.md`,
`docs/rules/conventions.md` and `DEFECT_TYPES.md` read whole, with the five items of §1's order (ii). A finding is
recorded for the Cowork side, not fixed. Keep commit and blob hashes out of the report's last 25 non-empty lines (the
filing-convention guard reads a document's closing lines for a hash beside words of the kind *removed* or *retired*).
Stage the report alone, subject `report: chapter 5's first portion application of 2026-12-11`, push, verify.

Your closing message says in short: which commits landed; whether the applier gave every expected result; whether act 3
equalled act 0 and whether `guard_state.json` was committed; and, on a stop, at which step and why.

## 4. What this run does not do

It changes no analysis code, test, golden, register, open-items status or tool, decides no algorithm and ratifies
nothing. It judges no edit; it reports what the applier did. It runs no tool's writing form except the guard runner,
and regenerates no other artifact. It does not run the standing landing run or the standing lighter applier run.
