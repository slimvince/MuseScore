# CC instruction — the working method's stage 1, repair part 1: re-home the 83 entries, point six checks at `docs/rules`, regenerate what records homes (no swap)

> Written 2026-12-08 by the Cowork sitting started on `records/cowork/progress.md` ("Next", item 2), model
> `claude-opus-5-5`. **Checked at the objects before handover:** commits `0535465402` and `b1403bcadb` were read from
> the loose git objects, each SHA-1 recomputed, and their trees compared down every changed path: each changes only the
> files the probe report names. The re-homing script of act 3 was run by the writer on container copies and gave blob
> `c0b0c984…`, as in the probe. The edit list of act 4 was applied by `tools/audit/stretch_verify/apply_edit_list.py`
> to container copies of the six tools and gave the blobs in act 4; each edited tool compiles. The shape-check script
> of act 2 was tested by the writer on the re-homed backbone (83 moves, nothing else) and on a copy with one other
> field changed (refused). The Cowork side writes this file and never runs it. **Algorithm: none.** Nothing here
> changes the analysis. **If any expected result does not appear, stop at that step and report it.** On a stop, never
> undo a commit.

## 0. What this run does, in plain words

The probe (`records/cc/reports/cc_report_working_method_stage1_check_probe_2026_12_08.md`) measured what replacing
`CLAUDE.md` by its short core takes. This run does the part that does not depend on the swap. Every change here is
valid while the long `CLAUDE.md` is still in place, because the `docs/rules` files already hold the same text.

- **(a)** commits this dispatch, its edit list and `progress.md`;
- **(b)** measures a baseline;
- **(c)** moves the 83 decisions-register entries whose quoted words stand in exactly one `docs/rules` file to that
  file (the probe's script, unchanged), and regenerates the register;
- **(d)** points six checks at `docs/rules` by an edit list, and regenerates the three artifacts that record homes or
  clause locations;
- **(e)** brings the evidence-pin artifact up to date (the ruling record landed in P1 made it stale);
- **(f)** measures again, and commits only if every difference is one stated in act 6; then records the guard state,
  writes the report and pushes.

**It does not swap `CLAUDE.md` or the standing file.** Six more checks need their own repair first (part 2).

## 1. Rules for every act

1. Every shell command ends with `; echo "exit:$?"`. Long output goes to a file in your session scratchpad and is
   read with the Read tool.
2. Working-tree files are read with the Read and Grep tools, never with shell text utilities (no `git grep` either).
   Use `python tools/audit/changed_paths.py` instead of `git status`. To copy a working-tree file into the scratchpad:
   `git hash-object -w <path>` and then `git cat-file -p <hash> > "<scratchpad>/<name>"`.
3. Stage by explicit path only. Never `git add -A`, `git add .`, `git commit -a`, a rebase, a reset, or a force push.
4. Run the guard runner with a 600000 ms timeout. Do not run any tool that `tools/audit/guard_state.json` lists under
   `historical_records`, in any form. Run a tool in writing mode only where an act below names it. Edit a tool only
   through the edit list of act 4.
5. Every push is `git push origin master; echo "exit:$?"`, verified by reading `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` with the Read tool: both must hold the new commit.
6. **The undo, wherever a step below says "undo and STOP":** `git restore --source=HEAD --staged --worktree` on every
   path `changed_paths.py` lists as a tracked modification except `tools/audit/claude_md_finer_archive.json`, one
   command naming them explicitly; confirm with `changed_paths.py` that no other tracked modification is left; then
   write the report (act 8) and push it. Commits already made stand.

## 2. First checks, before any act

1. **This file** is your first tool call, read alone. **`CLAUDE.md`** is loaded as project memory; do not read it again.
2. **Start time:** `date -Iseconds; echo "exit:$?"`.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `b1403bcadb41b620920faeccfea15a45fe736355` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_2026_12_08.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The session-start read:** exactly as §2 check 5 of
   `records/cc/instructions/cc_instruction_working_method_stage1_landing_2026_12_08.md`, with `<the start commit>` =
   `b1403bcadb…` and the same expected sizes (`STATUS.md` 12,041, `DECISIONS.md` 120,603,
   `tools/audit/nongating_apparatus_rows.json` 178,409).
6. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object` on each path below, **each in its own call** (the probe ran them in
   one loop; do not), each printing the value given:

   | Path | Blob | Status |
   |---|---|---|
   | `records/cowork/progress.md` | `3693dc36f9a85ab476c90ef3cf7a3b06fbf6d2eb` | modified |
   | `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_edit_list_2026_12_08.md` | `1258b9450d46e37801f041e5199de5aa642e5000` | untracked |
   | `CLAUDE.md` | `60d00376c00d133e2b673982aacf8f95e48f4093` | unchanged |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `92c9db179a129f41ca57cfdb9051da0c2b684348` | unchanged |
   | `CLAUDE_core_draft_2026_12_08.md` | `492f5d865de3d49648e2bbe3dcc98e6ac0132161` | untracked |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md` | `b50c2d9fb0a23dc3ea0ffb0b433340d51706a525` | untracked |
   | `tools/audit/decisions/backbone_decisions.json` | `b2ecb8c56c35b097300ca0655c57ce0ef7e6d39d` | unchanged |
   | `tools/audit/evidence_pin_membership.json` | `b4564d238cfdee44e16a9834ae9855c2e858161b` | unchanged |
   | `tools/audit/claude_md_rule_triage.py` | `6ab8a13206b2d3db88b7ca57a8a4118639354d69` | unchanged |
   | `tools/audit/decisions/gen_retired_subject_moves.py` | `5cd8804446fec4680a8d85dda9cdf37dd54cd7c5` | unchanged |
   | `tools/audit/local_patches_check.py` | `e0e31d6e988b2c06a67ea923e203fcfbbce920b8` | unchanged |
   | `tools/audit/decisions/gen_true_half_reach.py` | `ffc126d9ba34a87c3abeeabbb53c6f3c5966cf39` | unchanged |
   | `tools/audit/gen_specification_document_set.py` | `9c03a652e69ebc72ea31fe55ef71e06cc97c6166` | unchanged |
   | `tools/audit/gen_phase3_gate_partition.py` | `e4bb04a7b841a7873098e7f91bfe9f31c09117e1` | unchanged |

   - **STOP class:** any untracked or modified file under `records/cowork/`, `ratification_surfaces/`, `docs/rules/`,
     `decisions/` or `records/cc/instructions/` other than `progress.md` (modified), this file and its edit list
     (untracked), and `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md`
     (untracked: not landed, not a stop); `CLAUDE.md` or `DECISIONS.md` listed as modified; any tracked modification
     under `tools/`, except `tools/audit/claude_md_finer_archive.json` under the first dispatch's exception (working
     tree and start commit both `1df4f20771b6782cbb965c293db4d445bc7ec892`).
   - **Listed, not landed, not a stop:** anything else. List it only if it differs from the probe report's §1.

## 3. The acts, in order

**Act 1 — land the three Cowork files.** `git add records/cowork/progress.md
records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_2026_12_08.md
records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_edit_list_2026_12_08.md; echo "exit:$?"`.
`python tools/audit/changed_paths.py --staged > "<scratchpad>/paths_staged.txt" 2>&1; echo "exit:$?"`: exactly those
three paths. Commit, subject `record: progress.md and the stage-1 repair dispatch, part 1, with its edit list`. Push
and verify. `git show --stat`: `progress.md` modified, the other two added, nothing else. Record it as **commit R1**.

**Act 2 — the baseline run (Q-B1), and the two scripts.**
`python tools/audit/gen_guard_state.py > "<scratchpad>/guard_qb1_out.txt" 2>&1; echo "exit:$?"`. Copy the result to
`<scratchpad>/guard_qb1.json` (`git hash-object -w` then `git cat-file -p`), then
`git restore tools/audit/guard_state.json; echo "exit:$?"`. Also `git cat-file -p a3826f08aff1c5e9c745551fbb5ac3e6cd75c60c
> "<scratchpad>/guard_pb1.json"` (the probe's baseline). Reuse or rewrite the probe's comparison script (per run, keyed
by tool and arguments: `exit_code`, `verdict`, `stdout`, `stderr`; and `summary`, `the_population` →
`unclassified_candidates`). **Expected:** Q-B1 equals P-B1 except, possibly, a longer stderr list for
`gen_filing_convention_application.py --check` (FAIL in both) naming the dispatch files landed since. **Any run that
passes in P-B1 and fails in Q-B1: STOP** (R1 stands). Any other difference: list it.

Write these two scripts with the Write tool, exactly:

`<scratchpad>/rehome.py`:

```python
import sys, os, re, json, glob, hashlib
R=sys.argv[1]; OUT=sys.argv[2]
sys.path.insert(0,R+'/tools/audit/decisions'); sys.path.insert(0,R+'/tools/audit')
import gen_cluster_dispositions as gcd
P=R+'/tools/audit/decisions/backbone_decisions.json'
raw=open(P,encoding='utf-8').read()
b=json.loads(raw)
assert json.dumps(b,indent=2,ensure_ascii=False)+"\n"==raw, 'roundtrip'
files=sorted(glob.glob(R+'/docs/rules/*.md'))
cache={}
for f in files:
    t=open(f,encoding='utf-8').read()
    cache[f]=(gcd.norm(t),[re.sub(r"\s+"," ",re.sub(r"^\s*>+\s?","",ln)).strip() for ln in t.splitlines()])
moved=[];zero=[];multi=[]
for d in b['decisions']:
    parts=d['home'].split(':')
    if parts[0]!='CLAUDE.md': continue
    nd=gcd.norm(d['verbatim'])
    hits=[f for f in files if nd and nd in cache[f][0]]
    if len(hits)==0: zero.append(d['id']); continue
    if len(hits)>1: multi.append(d['id']); continue
    f=hits[0]
    found=gcd.find_start_line(cache[f][1], nd, len(d['verbatim'].splitlines()))
    assert found is not None, d['id']
    m=re.match(r"(\d+)(?:-(\d+))?", parts[1]) if len(parts)>1 else None
    rel=os.path.relpath(f,R).replace(os.sep,'/')
    if len(parts)<2: new=rel
    else:
        assert m and len(parts)==2, d['home']
        anchor=str(found)
        if m.group(2): anchor=f"{found}-{found+int(m.group(2))-int(m.group(1))}"
        assert parts[1]==m.group(0), d['home']
        new=rel+':'+anchor
    moved.append((d['id'],d['home'],new)); d['home']=new
txt=json.dumps(b,indent=2,ensure_ascii=False)+"\n"
open(OUT,'w',encoding='utf-8',newline='').write(txt)
data=txt.encode('utf-8')
print('moved',len(moved),'zero',zero,'multi',multi)
print('blob',hashlib.sha1(b'blob %d\0'%len(data)+data).hexdigest())
for x in moved: print(*x)
```

`<scratchpad>/shape_check.py` (it compares an old and a new version of a generated file and passes only if every
difference is a home move, or a change at a key named as text):

```python
import sys, json, re
# python shape_check.py md   <old file> <new file>
# python shape_check.py json <old file> <new file> <pairs file> <keys, comma-separated> [<text keys, comma-separated>]
# pairs file: every line with exactly three space-separated fields is "<label> <old value> <new value>".
mode = sys.argv[1]
if mode == "md":
    H = re.compile(r"(?:docs/rules/[a-z_]+\.md|CLAUDE\.md)(?::\d+(?:-\d+)?)?")
    o = open(sys.argv[2], encoding="utf-8").read().splitlines()
    n = open(sys.argv[3], encoding="utf-8").read().splitlines()
    if len(o) != len(n):
        print("FAIL: line count", len(o), len(n)); sys.exit(1)
    diff = bad = 0
    for i, (a, b) in enumerate(zip(o, n), 1):
        if a == b:
            continue
        diff += 1
        if H.sub("<HOME>", a) != H.sub("<HOME>", b) or "docs/rules/" not in b:
            bad += 1
            print("BAD line", i); print("  old:", a[:200]); print("  new:", b[:200])
    print("differing lines", diff, "bad", bad)
    sys.exit(1 if bad else 0)
old = json.load(open(sys.argv[2], encoding="utf-8"))
new = json.load(open(sys.argv[3], encoding="utf-8"))
pairs = set()
for ln in open(sys.argv[4], encoding="utf-8").read().splitlines():
    f = ln.split(" ")
    if len(f) == 3:
        pairs.add((f[1], f[2]))
keys = set(sys.argv[5].split(","))
text_keys = set(sys.argv[6].split(",")) if len(sys.argv) > 6 and sys.argv[6] else set()
diffs = []
def walk(a, b, p):
    if type(a) != type(b):
        diffs.append((p, a, b)); return
    if isinstance(a, dict):
        if list(a) != list(b):
            diffs.append((p, "KEYS", [list(a), list(b)])); return
        for k in a:
            walk(a[k], b[k], p + [k])
    elif isinstance(a, list):
        if len(a) != len(b):
            diffs.append((p, "LENGTH", (len(a), len(b)))); return
        for i, (x, y) in enumerate(zip(a, b)):
            walk(x, y, p + [i])
    elif a != b:
        diffs.append((p, a, b))
walk(old, new, [])
moves = texts = bad = 0
for p, a, b in diffs:
    key = p[-1] if p else None
    if key in keys and (a, b) in pairs:
        moves += 1
    elif key in text_keys:
        texts += 1
        print("text change at", p)
    else:
        bad += 1
        print("BAD", p, repr(a)[:150], repr(b)[:150])
print("differences", len(diffs), "moves", moves, "text changes", texts, "bad", bad)
sys.exit(1 if bad else 0)
```

**Act 3 — the re-home and the register (nothing committed yet).**
1. `python "<scratchpad>/rehome.py" . tools/audit/decisions/backbone_decisions.json > "<scratchpad>/rehome_out.txt"
   2>&1; echo "exit:$?"`. **Expected:** exit 0; first line `moved 83 zero ['D-195', 'D-249', 'D-546', 'D-639'] multi []`;
   second line `blob c0b0c9844c2b9b6bb64ca12b377d81cd37e7185f`; the 83 lines after it equal the probe report's §4
   table; `git hash-object tools/audit/decisions/backbone_decisions.json` prints `c0b0c984…`. Otherwise undo and STOP.
2. `mkdir -p "<scratchpad>/old"; echo "exit:$?"`. Copy the start commit's register into the scratchpad first: `git cat-file -p b1403bcadb:DECISIONS.md >
   "<scratchpad>/old/DECISIONS.md"`, and the same for every `decisions/group_*.md` file (list them with the Glob tool).
3. `python tools/audit/decisions/gen_decisions_register.py > "<scratchpad>/register_out.txt" 2>&1; echo "exit:$?"`:
   exit 0. `changed_paths.py`: the tracked modifications are now the backbone, `DECISIONS.md`, some
   `decisions/group_*.md` files, and the permitted archive file; anything else: undo and STOP.
4. For `DECISIONS.md` and each changed group file: `python "<scratchpad>/shape_check.py" md "<scratchpad>/old/<file>"
   <file>; echo "exit:$?"`: exit 0 each. Then `python tools/audit/decisions/gen_decisions_register.py --check; echo
   "exit:$?"`: exit 0. Any miss: undo and STOP.

**Act 4 — point six checks, and regenerate what records homes (nothing committed yet).**
1. `python -I tools/audit/stretch_verify/apply_edit_list.py
   records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_edit_list_2026_12_08.md .
   "<scratchpad>/apply_report.json"; echo "exit:$?"`. **Expected:** exit 0, outcome `applied`, C1 to C4 true, 13 edits,
   none combined, and these files, each also confirmed by `git hash-object`; otherwise undo and STOP:

   | File | Before | After |
   |---|---|---|
   | `tools/audit/claude_md_rule_triage.py` | `6ab8a132…` | `d035fc5490a71c68453a6ea0e51e4c7efef6aaa4` |
   | `tools/audit/decisions/gen_retired_subject_moves.py` | `5cd88044…` | `83d0256188ab262e89eb160552a59c95870b686c` |
   | `tools/audit/local_patches_check.py` | `e0e31d6e…` | `08799feeb0ba873ddd97c31833807e4f9cbbebe7` |
   | `tools/audit/decisions/gen_true_half_reach.py` | `ffc126d9…` | `95b235f56b83fe439e9d804f5e7f523ba7f6144b` |
   | `tools/audit/gen_specification_document_set.py` | `9c03a652…` | `fa2722e36da136b2eca70714c8e80130fa4a2c37` |
   | `tools/audit/gen_phase3_gate_partition.py` | `e4bb04a7…` | `f4a05095d97642e2c4942ebde2d5996d3c95a5b8` |

   What the edits do: `claude_md_rule_triage.py` gets a predicate `is_governing_rules_home` (true for `CLAUDE.md` and
   any file under `docs/rules/`) and uses it for its population, so the 87 rules it classifies stay its population
   after they move; `gen_retired_subject_moves.py` imports that predicate instead of its own `== "CLAUDE.md"`;
   `local_patches_check.py` reads `docs/rules/local_patches.md`; `gen_true_half_reach.py` reads
   `docs/rules/conventions.md`; `gen_specification_document_set.py` locates its five deciding clauses in
   `docs/rules/decisions_register.md` and cites them there; `gen_phase3_gate_partition.py` looks for its two phase-2
   quotes in `docs/rules/conventions.md` at lines 207 and 212.

2. Copy the start commit's artifacts first: `git cat-file -p b1403bcadb:<path> > "<scratchpad>/old/<name>"` for
   `tools/audit/claude_md_rule_triage.json`, `tools/audit/specification_document_set.json`,
   `tools/audit/rulings_sort_classification.json` and `ratification_surfaces/cowork_rulings_sort_surface_2026_08_16.md`.
   Write `<scratchpad>/spec_pairs.txt` with exactly these five lines:

   ```
   c CLAUDE.md:456 docs/rules/decisions_register.md:32
   c CLAUDE.md:474 docs/rules/decisions_register.md:50
   c CLAUDE.md:478 docs/rules/decisions_register.md:54
   c CLAUDE.md:500 docs/rules/decisions_register.md:76
   c CLAUDE.md:506 docs/rules/decisions_register.md:82
   ```

3. Each step in its own calls; each expected result; **any miss: undo and STOP**:

   | Step | Command | Expected |
   |---|---|---|
   | a | `python tools/audit/claude_md_rule_triage.py` | exit 0; first line starts `wrote`, names `claude_md_rule_triage.json` and ends `: 87 rules` (the path may print with backslashes) |
   | b | `python "<scratchpad>/shape_check.py" json "<scratchpad>/old/claude_md_rule_triage.json" tools/audit/claude_md_rule_triage.json "<scratchpad>/rehome_out.txt" home population_derivation` | exit 0; `moves 83`, `text changes 1` |
   | c | `python tools/audit/claude_md_rule_triage.py --check` | exit 0 |
   | d | `python tools/audit/decisions/gen_retired_subject_moves.py --check` | exit 0, and `git hash-object tools/audit/decisions/retired_subject_moves.json` equals `git rev-parse b1403bcadb:tools/audit/decisions/retired_subject_moves.json` |
   | e | `python tools/audit/local_patches_check.py`, then `python tools/audit/local_patches_check.py --establish --check` | exit 0 each, stdout equal to Q-B1's for those runs |
   | f | `python tools/audit/decisions/gen_true_half_reach.py --check`, then `python tools/audit/decisions/gen_true_half_reach_rows.py --check` | exit 0 each, stdout equal to Q-B1's |
   | g | `python tools/audit/gen_specification_document_set.py` | exit 0; first line starts `wrote` and names `specification_document_set.json` |
   | h | `python "<scratchpad>/shape_check.py" json "<scratchpad>/old/specification_document_set.json" tools/audit/specification_document_set.json "<scratchpad>/spec_pairs.txt" citation` | exit 0; `moves 5`, nothing else |
   | i | `python tools/audit/gen_specification_document_set.py --check` | exit 0 |
   | j | `python tools/audit/gen_phase3_gate_partition.py --check` | exit 1, stdout equal to Q-B1's for that run (it fails at the start too: its artifact is old; it is not regenerated here) |
   | k | `python tools/audit/gen_rulings_sort.py` | exit 0; a `wrote` line naming `rulings_sort_classification.json` and one naming `cowork_rulings_sort_surface_2026_08_16.md` |
   | l | `python "<scratchpad>/shape_check.py" json "<scratchpad>/old/rulings_sort_classification.json" tools/audit/rulings_sort_classification.json "<scratchpad>/rehome_out.txt" home,the_home_it_names`, then `python "<scratchpad>/shape_check.py" md "<scratchpad>/old/cowork_rulings_sort_surface_2026_08_16.md" ratification_surfaces/cowork_rulings_sort_surface_2026_08_16.md` | exit 0 each; every difference a home move |
   | m | `python tools/audit/gen_rulings_sort.py --check` | exit 0 |

   Each command ends with `> "<scratchpad>/<name>.txt" 2>&1; echo "exit:$?"`, and the output is read with the Read tool.

**Act 5 — the evidence pin.** Copy `git cat-file -p b1403bcadb:tools/audit/evidence_pin_membership.json >
"<scratchpad>/old/evidence_pin_membership.json"`. `python tools/audit/gen_evidence_pin_membership.py >
"<scratchpad>/pin_out.txt" 2>&1; echo "exit:$?"`. **Expected:** exit 0; `ruling records read 340`; `members 8 — pinned
6, UNRESOLVED 0`. Compare old and new with a scratchpad script: `counts` → `ruling_records_read` 339 → 340; the
`ruling_records_read` list gains exactly `records/cowork/rulings/cowork_rulings_2026_12_08_check_sort_sitting.md` and
loses nothing. Any addition under `named_in_a_ruling_record_but_not_generated` whose value names only that ruling
record: list it, not a stop. **Anything else that differs, or a member count other than the above: undo and STOP.**
Then `python tools/audit/gen_evidence_pin_membership.py --check; echo "exit:$?"`: exit 0.

**Act 6 — the trial end-state run (Q-B2).** Run the guard runner into `guard_qb2_out.txt`, copy to
`guard_qb2.json`, restore `guard_state.json`. Compare Q-B1 with Q-B2. **The only differences allowed:**

1. `gen_evidence_pin_membership.py --check`: FAIL → PASS (back to its result at the probe's start).
2. `decisions/gen_cluster_dispositions.py --verify`: FAIL in both; stdout `cited line numbers correct: 393/467` →
   `464/467`, exactly the 71 lines naming a `CLAUDE.md` line drift gone, no line added (the probe's P-B3 result).
3. `decisions/reaim_home_anchors.py --check`: PASS in both; `anchors drifted: 74` → `3`, the same 71 lines gone, no
   line added.

**Any other difference in any run's exit code, verdict, stdout or stderr: undo and STOP**, and list it tool by tool.

**Act 7 — commit, then the end-state run.** Each commit names its paths explicitly; push and verify after each; check
each `git show --stat` lists exactly its paths.
- **R2** `decisions: re-home the 83 entries whose words stand in docs/rules; register regenerated` —
  `tools/audit/decisions/backbone_decisions.json`, `DECISIONS.md`, and the changed `decisions/group_*.md` files.
- **R3** `tools: point six checks at docs/rules; regenerate the artifacts that record homes` — the six tools of act 4,
  `tools/audit/claude_md_rule_triage.json`, `tools/audit/specification_document_set.json`,
  `tools/audit/rulings_sort_classification.json`, `ratification_surfaces/cowork_rulings_sort_surface_2026_08_16.md`.
- **R4** `record: the evidence pin brought up to date` — `tools/audit/evidence_pin_membership.json`.

`changed_paths.py`: no tracked modification left but the permitted archive file. Then run the guard runner once more
(Q-B3). It must equal Q-B2 in every run. If so: `git commit -m "record: guard state after the stage-1 repair, part 1"
-- tools/audit/guard_state.json; echo "exit:$?"`, push, verify (**R5**). If not: `git restore
tools/audit/guard_state.json`, list the differences, commit nothing further except the report.

**Act 8 — the report**, `records/cc/reports/cc_report_working_method_stage1_repair_part1_2026_12_08.md`, plain English:
the first checks; each commit and its `--stat`; Q-B1 against P-B1; act 3's outputs (the re-home's first two lines, the
register files changed and each shape check's last line); act 4's applier report (the per-file lines and checks) and
each step's result; act 5's comparison; Q-B1 against Q-B2 and Q-B2 against Q-B3, run by run; and the self-check (the
diff of every tool changed, re-read against `docs/rules/self_check.md`). Stage it alone, subject `report: the working
method's stage-1 repair, part 1`, push, verify.

Your closing message says in short: which commits landed; whether every act 6 difference was one allowed; and, on a
stop, at which step and why.

## 4. What this run does not do

It changes no specification and no analysis code. It swaps nothing: `CLAUDE.md`, the standing file and the two drafts
stay as they are. It edits no tool except through the edit list, and regenerates no artifact except the register, the
three in act 4 and the evidence pin. It does not regenerate `gen_phase3_gate_partition.py`'s artifact, which fails at
the start for a reason this run does not touch. The six checks left — `gen_session_start_read_size.py`,
`gen_defense_share.py`, `gen_derivation_boot_pack.py`, `decisions/gen_phase1p_delegation_bar.py` (with
`gen_home_classification.py`), `decisions/gen_reads5_repack.py` and `prune_at_amendment_lint.py` — are part 2's.
