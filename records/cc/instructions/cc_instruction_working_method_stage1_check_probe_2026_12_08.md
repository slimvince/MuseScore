# CC instruction — the working method's stage 1: measure what pointing the twelve checks at `docs/rules` takes (a read-only probe)

> Written 2026-12-08 by the Cowork sitting started on `records/cowork/progress.md` ("Next", item 2), model
> `claude-opus-5-5`. **Checked at the objects before handover:** commits `ec5b65e449`, `029785a689`, `31ee8f7449` and
> `44303d1e0f` were read from the loose git objects, each SHA-1 recomputed, and their trees compared: each changes only
> the files the run's report names. The re-homing script in act 3 was run by the writer on container copies of
> `tools/audit/decisions/backbone_decisions.json` (blob `b2ecb8c56c35b097300ca0655c57ce0ef7e6d39d`), the 13 `docs/rules`
> files and `tools/audit/decisions/gen_cluster_dispositions.py`, and gave the results stated there. The Cowork side
> writes this file and never runs it. **Algorithm: none.** Nothing here changes the analysis.
> **If any expected result does not appear, stop at that step and report it.** On a stop, never undo a commit.

## 0. What this run does, in plain words

The last run found twelve checks that change their result when `CLAUDE.md` is replaced by its short core and its
sections move to `docs/rules/` (`records/cc/reports/cc_report_working_method_stage1_landing_2026_12_08.md` §6). The
user ruled that every check that re-checks something still true now stays a check and is pointed at `docs/rules`
(Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_08_check_sort_sitting.md`). All twelve carry that verdict in
`tools/audit/gen_guard_classification.py` → `VERDICTS`, so all twelve are to be pointed.

The next run will make the exact edits. **This run only measures**, so that run can be written from facts:

- **(a)** commits three Cowork files;
- **(b)** measures a baseline;
- **(c)** tries, without committing, moving the 83 decisions-register entries whose home is `CLAUDE.md` to the
  `docs/rules` file that holds the same words, and measures which checks that alone changes;
- **(d)** tries that together with the swap, and measures again;
- **(e)** for each check that still differs, records exactly where and how it reaches `CLAUDE.md`;
- **(f)** undoes everything uncommitted, writes the report, commits it, and pushes.

It edits no tool. It writes no file except the three of act 1, the report, and the trial files it restores.

## 1. Rules for every act

1. Every shell command ends with `; echo "exit:$?"`. Long output goes to a file in your session scratchpad and is
   read with the Read tool.
2. Working-tree files are read with the Read and Grep tools, never with shell text utilities. Use
   `python tools/audit/changed_paths.py` instead of `git status`. To copy a working-tree file into the scratchpad:
   `git hash-object -w <path>` and then `git cat-file -p <hash> > "<scratchpad>/<name>"`.
3. Stage by explicit path only. Never `git add -A`, `git add .`, `git commit -a`, a rebase, a reset, or a force push.
4. Run the guard runner with a 600000 ms timeout. Do not run any tool that `tools/audit/guard_state.json` lists under
   `historical_records`, in any form. Do not run any tool in a writing mode. **Do not edit any tool.**
5. Every push is `git push origin master; echo "exit:$?"`, verified by reading `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` with the Read tool: both must hold the new commit.

## 2. First checks, before any act

1. **This file** is your first tool call, read alone. **`CLAUDE.md`** is loaded as project memory; do not read it again.
2. **Start time:** `date -Iseconds; echo "exit:$?"`.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `44303d1e0f7341a8538f11100f3e207247115f40` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_working_method_stage1_check_probe_2026_12_08.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The session-start read:** exactly as §2 check 5 of
   `records/cc/instructions/cc_instruction_working_method_stage1_landing_2026_12_08.md`, with `<the start commit>` =
   `44303d1e0f…` and the same expected sizes (`STATUS.md` 12,041, `DECISIONS.md` 120,603,
   `tools/audit/nongating_apparatus_rows.json` 178,409).
6. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then each command in its own call, each printing the value given:
   - `git hash-object records/cowork/progress.md` prints `369e58a017cb25c298822491da7c5e3fc1c7545f` (listed as modified);
   - `git hash-object records/cowork/rulings/cowork_rulings_2026_12_08_check_sort_sitting.md` prints `82dd7bc045bc64cf825a0cfed5b866878a8fcc74`
     (listed as untracked);
   - `git hash-object CLAUDE.md` prints `60d00376c00d133e2b673982aacf8f95e48f4093`;
   - `git hash-object records/cowork/handoff/cowork_rules_and_plan_in_force.md` prints
     `92c9db179a129f41ca57cfdb9051da0c2b684348`;
   - `git hash-object CLAUDE_core_draft_2026_12_08.md` prints `492f5d865de3d49648e2bbe3dcc98e6ac0132161`;
   - `git hash-object records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md` prints
     `b50c2d9fb0a23dc3ea0ffb0b433340d51706a525`;
   - `git hash-object tools/audit/decisions/backbone_decisions.json` prints `b2ecb8c56c35b097300ca0655c57ce0ef7e6d39d`.
   - **STOP class:** any untracked or modified file under `records/cowork/`, `ratification_surfaces/`, `docs/rules/` or
     `records/cc/instructions/` other than `records/cowork/progress.md` (modified), the ruling record above
     (untracked), this file (untracked), and
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (untracked:
     not landed, not a stop); `CLAUDE.md` listed as modified; any tracked modification under `tools/`, except
     `tools/audit/claude_md_finer_archive.json` under the first dispatch's exception (both blobs
     `1df4f20771b6782cbb965c293db4d445bc7ec892`).
   - **Listed, not landed, not a stop:** anything else. List it in the report only if it differs from the list in the
     last report's §1.

## 3. The acts, in order

**Act 1 — land the three Cowork files.** `git add records/cowork/progress.md
records/cowork/rulings/cowork_rulings_2026_12_08_check_sort_sitting.md
records/cc/instructions/cc_instruction_working_method_stage1_check_probe_2026_12_08.md; echo "exit:$?"`. Then
`python tools/audit/changed_paths.py --staged > "<scratchpad>/paths_staged.txt" 2>&1; echo "exit:$?"`, read it: exactly
those three paths. Commit with the subject `record: progress.md, the check-sort ruling and the stage-1 check probe
dispatch`. Push and verify. `git show --stat`: `progress.md` modified, the other two added, nothing else. Record it as
**commit P1**.

**Act 2 — the baseline run (P-B1).** `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_pb1_out.txt" 2>&1;
echo "exit:$?"`. Copy the result to the scratchpad (`git hash-object -w tools/audit/guard_state.json`, then
`git cat-file -p <hash> > "<scratchpad>/guard_pb1.json"`), then `git restore tools/audit/guard_state.json; echo "exit:$?"`.
Also `git cat-file -p 61b612780acb7e277dc91ddb8777800eb07d055c > "<scratchpad>/guard_head.json"` (the start commit's
guard state). Reuse or rewrite the comparison script of the last run (per run, keyed by tool and arguments: `exit_code`,
`verdict`, `stdout`, `stderr`; and `summary`, `the_population` → `unclassified_candidates`).
**Expected, and not a stop:** P-B1 equals the start commit's guard state except
`tools/audit/gen_evidence_pin_membership.py --check`, which now FAILS because the ruling record landed in act 1 is a
ruling record its committed artifact does not yet list (the same staleness the last run's R2 fixed; the next run fixes
it). **Any other run that passes at the start and fails in P-B1: STOP** (commit P1 stands). Any other difference: list
it.

**Act 3 — the trial re-home (P-B3), nothing committed.** Write this script with the Write tool to
`<scratchpad>/rehome.py`, exactly:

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

What it does: for every register entry whose `home` names `CLAUDE.md`, it looks for the entry's quoted words in each
`docs/rules` file (never in the core draft, which repeats the 24 principles while saying their full text is
`docs/rules/guiding_principles.md`). Found in exactly one file, the home becomes that file, at the line the verifier's
own `find_start_line` reports, keeping the range's width; a home with no line part keeps none. Nothing else in the file
changes.

Run `python "<scratchpad>/rehome.py" . tools/audit/decisions/backbone_decisions.json > "<scratchpad>/rehome_out.txt"
2>&1; echo "exit:$?"`, read it. **Expected:** exit 0; first line `moved 83 zero ['D-195', 'D-249', 'D-546', 'D-639']
multi []`; second line `blob c0b0c9844c2b9b6bb64ca12b377d81cd37e7185f`; and
`git hash-object tools/audit/decisions/backbone_decisions.json` prints the same `c0b0c984…`. (The four with no match are
the four entries whose quote `--verify` already fails to find at the start.) Otherwise: `git restore
tools/audit/decisions/backbone_decisions.json; echo "exit:$?"` and STOP.

Then run the guard runner into `guard_pb3_out.txt`, copy to `guard_pb3.json` as in act 2, and
`git restore tools/audit/guard_state.json; echo "exit:$?"`. **Leave the trial backbone in place for act 4.**

**Act 4 — the trial re-home and the trial swap together (P-B4), nothing committed.** Each in its own call:
`git mv -f CLAUDE_core_draft_2026_12_08.md CLAUDE.md; echo "exit:$?"` and
`git mv -f records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md records/cowork/handoff/cowork_rules_and_plan_in_force.md; echo "exit:$?"`.
`git hash-object CLAUDE.md` prints `492f5d86…` and the standing file `b50c2d9f…` (full values in §2). Run the guard
runner into `guard_pb4_out.txt`, copy to `guard_pb4.json`, restore `guard_state.json`.

**Act 5 — the probe, read only, on the act-4 tree.** **D4** is the set of runs whose `exit_code`, `verdict`, `stdout`
or `stderr` differ between P-B1 and P-B4. For each run in D4, and for each of the twelve tools of the last report's
§6 second table even if it is not in D4, record — by reading with the Read and Grep tools, never by editing:

1. **Every line where the tool, or a module it imports, names `CLAUDE.md`** (file and line, the line's text): a path
   constant, a list entry, a comparison, a `git show` / `git_show` / `at_tree` call, or a string inside an authored data
   record. For a data record, give the count of records and their line range rather than every line.
2. **Every data file it takes a path from** (for example `backbone_decisions.json` → `home`), and whether act 3 changed
   what it reads there.
3. **Whether it reads `CLAUDE.md` at a git revision**, and at which revisions (constants or how they are chosen).
4. **Every anchor, heading or quoted string it looks for in `CLAUDE.md`:** with the Grep tool in fixed-string mode, the
   `docs/rules` file and line it is in now; whether it is also in the new `CLAUDE.md` (the core); or that it is in
   neither.
5. **Whether its committed artifact records `CLAUDE.md` paths or line numbers:** the artifact's path, the field names,
   and the count of occurrences (a Grep count, not a read of the whole file).
6. **Its result in P-B1, P-B3 and P-B4**: exit code and verdict, and the first stdout or stderr line that differs from
   P-B1.

For `tools/audit/gen_derivation_boot_pack.py` (about 700 KB), items 1 and 4 may be given as a table of the authored
passage records naming `CLAUDE.md` (record key, anchor's first 60 characters, where the anchor is now), produced by a
scratchpad script that reads the tool as text; do not read the whole file into the conversation.

**Act 6 — undo everything uncommitted.**
`git restore --source=HEAD --staged --worktree CLAUDE.md CLAUDE_core_draft_2026_12_08.md records/cowork/handoff/cowork_rules_and_plan_in_force.md records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md tools/audit/decisions/backbone_decisions.json; echo "exit:$?"`.
Verify with `git hash-object`: `CLAUDE.md` `60d00376…`, the standing file `92c9db17…`, the two drafts `492f5d86…` and
`b50c2d9f…`, the backbone `b2ecb8c5…` (full values in §2); and `changed_paths.py` shows no tracked modification except
the permitted `claude_md_finer_archive.json`. Nothing is committed from acts 2 to 5, and `guard_state.json` is not
committed.

**Act 7 — the report**, `records/cc/reports/cc_report_working_method_stage1_check_probe_2026_12_08.md`, plain English:
the first checks (start time, start commit, pin, session-start read, anything new in the path list); commit P1 and its
`--stat`; P-B1 against the start commit's guard state; act 3's output in full (the 83 moves as a table: entry, old home,
new home; and the four with no match); a table of every run that differs in any of P-B1, P-B3, P-B4, with its result in
each; act 5's six items per tool; act 6's hashes; and the self-check. Stage it alone, subject `report: the working
method's stage-1 check probe`, push, verify.

Your closing message says in short: which commits landed; how many runs differ P-B1 → P-B3 and P-B1 → P-B4; which of
the twelve the re-home alone brought back to their P-B1 result; and that everything uncommitted was undone.

## 4. What this run does not do

It changes no specification, no analysis code and no tool. It commits nothing except the three Cowork files and the
report. It does not regenerate the decisions register, the evidence-pin artifact or any other artifact; the next run
does that, from this report.
