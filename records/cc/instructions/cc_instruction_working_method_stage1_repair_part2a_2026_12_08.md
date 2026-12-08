# CC instruction — the working method's stage 1, repair part 2a: retire the two session-start measurements, and point the boot pack's member (2) at `docs/rules` (no swap)

> Written 2026-12-08 by the Cowork sitting started on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`. **Checked before handover, on container copies of the files as they stand on disk at the current
> commit `e3914ee356`:** the edit list was applied by `tools/audit/stretch_verify/apply_edit_list.py` and gave the blobs
> in act 3, and each edited tool compiles; member (2), rendered from the three `docs/rules/` spans of act 3, equals,
> character for character, member (2) rendered from the two `CLAUDE.md` spans it replaces (64,981 characters each); the
> two prediction scripts of act 2 gave the blobs in acts 4 and 5; and the comparison script `cmp_qb.py` passed on a
> simulated trial run and failed on four altered copies of it (a changed stdout line, a wrong count, a reordered
> historical list, a changed retirement text). The readers of every file this run changes were searched for in every
> tool under `tools/`; the result is in §0. The Cowork side writes this file and never runs it. **Algorithm: none.**
> Nothing here changes the analysis. **If any expected result does not appear, stop at that step and report it.** On a
> stop, never undo a commit.

## 0. What this run does, in plain words

Repair part 2 is split in three, because each part needs its own trial run of every guard: **2a** (this run) does
what can be done while the long `CLAUDE.md` is still in place and touches no register; **2b** points
`decisions/gen_phase1p_delegation_bar.py` (with `gen_home_classification.py` and `gen_retired_subject_moves.py`),
`decisions/gen_reads5_repack.py` and `prune_at_amendment_lint.py` at `docs/rules/`; **2c** adds the three one-line
notes to the moved session-start clauses, swaps `CLAUDE.md` and the standing file, and brings the evidence pin up to
date if the swap moves it. The three notes belong to 2c because before the swap they would say something false.

This run does four things:

0. **Brings the evidence pin up to date first.** Act 1 lands the ruling record of 18:47, and
   `tools/audit/gen_evidence_pin_membership.py` reads every ruling record, so its committed artifact goes stale the
   moment that record lands (as in the probe, when the check-sort ruling record landed). It is regenerated and committed
   before the baseline, so that the baseline and the trial differ only by what this run does.

1. **Retires `tools/audit/gen_session_start_read_size.py` and `tools/audit/gen_defense_share.py` to the historical
   list**, on the user's Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_08_session_start_tools_sitting.md`
   (his answer "1"). How a tool is retired was read at the tools: its verdict in `gen_guard_classification.py` →
   `VERDICTS` becomes `records-a-point-in-time-measurement`, and it gains an entry in `gen_guard_state.py` →
   `HISTORICAL`; its invocation in `AUTHORED` stays (the runner stops on a historical tool without one). The runner then
   records the tool under `historical_records` and no longer runs it; its artifact stays as committed. The
   classification is then regenerated; it stops if its verdicts and `HISTORICAL` disagree.
2. **Points member (2) of the derivation boot pack at `docs/rules/`.** The two ruled spans of `CLAUDE.md` moved there
   unchanged; the second ran to the end of `CLAUDE.md`, which closed with the self-check section, now its own file, so
   it is taken in two parts. A span may now name its own file. Every subject is frozen, so no pack file is written; the
   manifest `tools/audit/derivation_boot_pack.json` changes only in the five member-(2) records (`source`,
   `rendered_from`, `spans`).
3. **Records the guard state and the regenerated classification.**

**Readers of what this run changes** (every `.py` under `tools/` searched by name): `session_start_read_size.json` and
`defense_share.json` — no guard reads them; `guard_classification.json` — none (the runner does not run its
generator); `guard_state.json` — `gen_discard_reach_split.py` reads it only at a fixed commit, and reads `AUTHORED`'s
texts, which this run does not change; `gen_derivation_boot_pack.py` — `gen_withheld_family_reading.py` imports it but
reads the generator at its pinned commit; `docs/rules/` is read by no guard this run touches.

The earlier instruction files, named below by these names:

- **the first dispatch:** `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_2026_12_08.md`;
- **the fourth dispatch:** `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fourth_run_2026_12_08.md`;
- **the fifth dispatch:** `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_fifth_run_2026_12_08.md`;
- **the fifth report:** `records/cc/reports/cc_report_working_method_stage1_repair_part1_fifth_run_2026_12_08.md`.

## 1. Rules for every act

Rules 1 to 5 of the first dispatch (§1), and rules 6 and 7 of the fourth dispatch (§1), apply, with one change: **the
JSON files of rule 6 are these four:** `tools/audit/evidence_pin_membership.json`,
`tools/audit/derivation_boot_pack.json`, `tools/audit/guard_state.json`, `tools/audit/guard_classification.json`. Rule 7 applies to `guard_state.json` and, the same way, to
`guard_classification.json`. Rule 8 of the fifth dispatch applies. Read the three sections with the Read tool before
act 1. The tools edited here are restored by rule 6's `git restore`.

## 2. First checks, before any act

1. **This file** is your first tool call, read alone. **`CLAUDE.md`** is loaded as project memory; do not read it again.
2. **Start time:** `date -Iseconds; echo "exit:$?"`.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `e3914ee356de854d390450ec41f5e066a4be2838` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_working_method_stage1_repair_part2a_2026_12_08.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The session-start read:** exactly as §2 check 5 of
   `records/cc/instructions/cc_instruction_working_method_stage1_landing_2026_12_08.md`, with `<the start commit>` =
   `e3914ee356…` and these expected sums: `STATUS.md` **12,041**; `DECISIONS.md` **122,453** (blob
   `f12b0e2d209ad80da26d715209682f1b80897a56`, 121,681 bytes, plus 772 lines ending in a carriage return; it changed in
   V2); `tools/audit/nongating_apparatus_rows.json` **178,409**.
6. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object` on each path below, **each in its own call**:

   | Path | Blob | Status in `changed_paths.py` |
   |---|---|---|
   | `records/cowork/progress.md` | the file now on disk; no expected value (written after the start commit) | modified |
   | `records/cowork/rulings/cowork_rulings_2026_12_08_session_start_tools_sitting.md` | `bf290d254f7fb1c84c16f6136eab9083755b0535` | untracked |
   | `records/cc/instructions/cc_instruction_working_method_stage1_repair_part2a_edit_list_2026_12_08.md` | `4b5e52c5bdb74a09b5355882108c648028eb3e9c` | untracked |
   | `CLAUDE.md` | `60d00376c00d133e2b673982aacf8f95e48f4093` | unchanged |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `92c9db179a129f41ca57cfdb9051da0c2b684348` | unchanged |
   | `CLAUDE_core_draft_2026_12_08.md` | `492f5d865de3d49648e2bbe3dcc98e6ac0132161` | unchanged (tracked) |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md` | `b50c2d9fb0a23dc3ea0ffb0b433340d51706a525` | unchanged (tracked) |
   | `DECISIONS.md` | `f12b0e2d209ad80da26d715209682f1b80897a56` | unchanged |
   | `tools/audit/decisions/backbone_decisions.json` | `c0b0c9844c2b9b6bb64ca12b377d81cd37e7185f` | unchanged |
   | `tools/audit/gen_guard_classification.py` | `8ce6179172350f8862cc9ae56ed98c369732354b` | unchanged |
   | `tools/audit/gen_guard_state.py` | `0cf4442f40159b72588267340d2c61c8a818f449` | unchanged |
   | `tools/audit/gen_derivation_boot_pack.py` | `54a3c16922ee9bf3741f482e3b27504858af6c0b` | unchanged |
   | `tools/audit/guard_state.json` | `9c52cbb606fc95318f8fd172bbe9a779772b8d98` | unchanged |
   | `tools/audit/guard_classification.json` | `931e4494cc4331ae9a5e44fe52f36a83865151ab` | unchanged |
   | `tools/audit/derivation_boot_pack.json` | `a67dcc97d4ea196469c1b6a4185ae421ba138468` | unchanged |
   | `tools/audit/evidence_pin_membership.json` | `7615da7dcd22e24f6b41a4731f6a4a3d49338951` | unchanged |
   | `tools/audit/session_start_read_size.json` | `30d8fecc90679b8adee60466a0e410ac71c2e521` | unchanged |
   | `tools/audit/defense_share.json` | `9a296cfadcf49a270d5c0e94c05e018cc21a706a` | unchanged |
   | `docs/rules/guiding_principles.md` | `c7068b95b72906bb23f58f37f8353683d9a36504` | unchanged |
   | `docs/rules/conventions.md` | `f6981483dc3a35cbd6d05c22e15a2cf39bcec997` | unchanged |
   | `docs/rules/self_check.md` | `121af98c5bdb77e0920f28a123e7af7cf65ca861` | unchanged |

   Also count, with the Grep tool in count mode (pattern `\r$`), the lines ending in a carriage return in each of the
   four JSON files of §1 and in the three tools of act 3: **all seven 0**. A non-zero count: STOP.

   - **STOP class:** as §2 check 6 of the first dispatch, except: the allowed untracked or modified files under
     `records/` are `progress.md` (modified), the ruling record above, this file and its edit list (untracked), and
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (untracked:
     not landed, not a stop). No tracked modification under `tools/` is allowed except the permitted exception
     `tools/audit/claude_md_finer_archive.json` (working tree and start commit both
     `1df4f20771b6782cbb965c293db4d445bc7ec892`).
   - **Listed, not landed, not a stop:** anything else. List it only if it differs from the fifth report §2 (397
     records after V4; **401 expected here**: `progress.md`, the ruling record, this file and its edit list added).

## 3. The acts, in order

**Act 1 — land the four Cowork files.** Stage exactly `records/cowork/progress.md`, the ruling record, this file and
its edit list. `changed_paths.py --staged`: exactly those four. Commit, subject `record: progress.md, the session-start
tools ruling, and the stage-1 repair, part 2a, with its edit list`. Push and verify. `git show --stat`: `progress.md`
modified, the other three added, nothing else. Record it as **commit W1**. `changed_paths.py`: 397 records, the only
tracked modification the permitted archive file.

**Act 1b — the evidence pin.** Write with the Write tool, exactly, `<scratchpad>/predict_pin.py`:

```python
import json, sys, hashlib
raw = open(sys.argv[1], encoding='utf-8').read(); j = json.loads(raw)
assert json.dumps(j, indent=1, ensure_ascii=False) + "\n" == raw, 'roundtrip'
NEW = "records/cowork/rulings/cowork_rulings_2026_12_08_session_start_tools_sitting.md"
assert NEW not in j['ruling_records_read']
j['ruling_records_read'] = sorted(j['ruling_records_read'] + [NEW])
j['counts']['ruling_records_read'] += 1
t = json.dumps(j, indent=1, ensure_ascii=False) + "\n"
open(sys.argv[2], 'w', encoding='utf-8', newline='').write(t)
d = t.encode('utf-8'); print('ruling records', j['counts']['ruling_records_read'], 'blob', hashlib.sha1(b'blob %d\0' % len(d) + d).hexdigest(), len(d))
```

Then, each in its own call; any miss: undo and STOP (W1 stands):

1. `mkdir -p "<scratchpad>/old"; echo "exit:$?"`, then `git cat-file -p
   e3914ee356:tools/audit/evidence_pin_membership.json > "<scratchpad>/old/evidence_pin_membership.json"; echo "exit:$?"`.
2. `python "<scratchpad>/predict_pin.py" "<scratchpad>/old/evidence_pin_membership.json" "<scratchpad>/pred_pin.json";
   echo "exit:$?"`: exit 0; `ruling records 341 blob b6d7bb2ba023ed955fc21d8aacfbcfe2f6ea1d56 47889`.
3. `python tools/audit/gen_evidence_pin_membership.py > "<scratchpad>/pin_out.txt" 2>&1; echo "exit:$?"`: exit 0; read
   the output: its first lines are `wrote tools/audit/evidence_pin_membership.json`,
   `  generated ratification documents 7; ruling records read 341` and `  members 8 — pinned 6, UNRESOLVED 0`.
4. `git hash-object tools/audit/evidence_pin_membership.json; echo "exit:$?"`: `b6d7bb2b…` — that is, the only change is
   the new ruling record added to `ruling_records_read` and the count 340 → 341 (nothing is added under
   `named_in_a_ruling_record_but_not_generated`: the ruling record has no leading blockquote and no provenance
   paragraph, which are the only places the tool reads names from).
5. `python tools/audit/gen_evidence_pin_membership.py --check; echo "exit:$?"`: exit 0.

Commit the artifact alone, subject `record: the evidence pin brought up to date`. Push and verify. **Commit W2.**

**Act 2 — the baseline (Q-B1), and the scripts.**

1. `python tools/audit/gen_guard_state.py > "<scratchpad>/guard_qb1_out.txt" 2>&1; echo "exit:$?"`: exit 0. Copy the
   result to `<scratchpad>/guard_qb1.json` (`git hash-object -w`, then `git cat-file -p`), then restore
   `guard_state.json` by rule 7. Also `git cat-file -p 9c52cbb606fc95318f8fd172bbe9a779772b8d98 >
   "<scratchpad>/guard_v5.json"`. Compare the two run by run (rewrite the fifth run's `cmp_guard.py` or reuse it).
   **Expected: exactly one run differs:** `gen_evidence_pin_membership.py --check`, PASS in both, its stdout differing
   in exactly one line, `  generated ratification documents 7; ruling records read 340` → `… 341`. Any run that
   passes in V5's state and fails in Q-B1: STOP (W1 and W2 stand). A longer stderr
   list for `gen_filing_convention_application.py --check` (FAIL in both) naming files landed in W1: list it, not a
   stop. Any other difference: list it.
2. `python tools/audit/gen_guard_classification.py --check > "<scratchpad>/gc_start.txt" 2>&1; echo "exit:$?"`:
   **exit 0, one line `the guard classification re-derives`.** Otherwise STOP (W1 and W2 stand; nothing to undo).
3. Copy from the start commit, one call each:
   `git cat-file -p e3914ee356:tools/audit/derivation_boot_pack.json > "<scratchpad>/old/derivation_boot_pack.json"`,
   and the same for `tools/audit/guard_classification.json`.
4. Write with the Write tool, exactly: `<scratchpad>/boot_n_check.py` exactly as the fifth dispatch §3 item 2 gives it;
   and the four files below.

`<scratchpad>/predict_manifest.py`:

```python
import json, sys, hashlib
src, out = sys.argv[1], sys.argv[2]
raw = open(src, encoding='utf-8').read()
m = json.loads(raw)
assert json.dumps(m, indent=2, ensure_ascii=False) + "\n" == raw, 'roundtrip'
n = 0
for s, rec in m['subjects'].items():
    for r in rec['the_members_as_rendered']:
        if r.get('member') == 2:
            assert r['source'] == 'CLAUDE.md'
            r['source'] = "docs/rules/guiding_principles.md + docs/rules/conventions.md + docs/rules/self_check.md"
            r['rendered_from'] = "the files themselves, quoted — the two ruled spans, as they stand in docs/rules/"
            assert [sp['kind'] for sp in r['spans']] == ['heading-to-paragraph', 'heading-to-eof'], r['spans']
            assert all('lines_rendered' not in sp for sp in r['spans'])
            r['spans'] = [
                {"file": "docs/rules/guiding_principles.md", "kind": "heading-to-paragraph",
                 "opens_at": "## Guiding principles",
                 "closes_at_the_end_of_the_paragraph_opening": "**Delegation pointer"},
                {"file": "docs/rules/conventions.md", "kind": "heading-to-eof",
                 "opens_at": "## Conventions", "closes_at": "the end of the file"},
                {"file": "docs/rules/self_check.md", "kind": "heading-to-eof",
                 "opens_at": "## The self-check after every coding exercise", "closes_at": "the end of the file"},
            ]
            n += 1
t = json.dumps(m, indent=2, ensure_ascii=False) + "\n"
open(out, 'w', encoding='utf-8', newline='').write(t)
d = t.encode('utf-8')
print('member-2 records changed', n, 'blob', hashlib.sha1(b'blob %d\0' % len(d) + d).hexdigest(), len(d))
```

`<scratchpad>/predict_gc.py`:

```python
import ast, json, sys, hashlib
src=open(sys.argv[1],encoding='utf-8').read(); t=ast.parse(src)
names={'LIVE':"re-derives-a-live-invariant",'POINT':"records-a-point-in-time-measurement",'NEITHER':"neither — not a guard"}
def ev(x):
    if isinstance(x,ast.Name): return names[x.id]
    if isinstance(x,ast.Constant): return x.value
    if isinstance(x,ast.BinOp): return ev(x.left)+ev(x.right)
    raise Exception(type(x))
V=[n.value for n in t.body if isinstance(n,ast.AnnAssign) and getattr(n.target,'id','')=='VERDICTS'][0]
d={ev(k):tuple(ev(e) for e in v.elts) for k,v in zip(V.keys,V.values)}
raw=open(sys.argv[2],encoding='utf-8').read(); j=json.loads(raw)
assert json.dumps(j,indent=2,ensure_ascii=False)+"\n"==raw
P="records-a-point-in-time-measurement"
T=["tools/audit/gen_defense_share.py","tools/audit/gen_session_start_read_size.py"]
for r in j['rows']:
    if r['tool'] in T:
        assert r['state_at_the_committed_tree']=='PASS' and r['in_the_live_guard_list_after_this_classification'] is True
        v,e,w=d[r['tool']]; assert v==P
        r['verdict'],r['evidence'],r['why']=v,e,w
        r['in_the_live_guard_list_after_this_classification']=False
        r['state_at_the_committed_tree']='HISTORICAL'
    else:
        assert d[r['tool']]==(r['verdict'],r['evidence'],r['why'])
c=j['counts']; c['re_derives_a_live_invariant']-=2; c['records_a_point_in_time_measurement']+=2
j['tools_that_leave_the_live_guard_list']=sorted(j['tools_that_leave_the_live_guard_list']+T)
txt=json.dumps(j,indent=2,ensure_ascii=False)+"\n"
open(sys.argv[3],'w',encoding='utf-8',newline='').write(txt)
b=txt.encode(); print('counts',c,'blob',hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest(),len(b))
```

`<scratchpad>/cmp_qb.py` (it passes only if the second guard state differs from the first exactly by the retirement
of the two tools):

```python
import sys, json, ast
# python cmp_qb.py <Q-B1 guard_state> <Q-B2 guard_state> <gen_guard_state.py as edited>
a = json.load(open(sys.argv[1], encoding="utf-8")); b = json.load(open(sys.argv[2], encoding="utf-8"))
T = ["tools/audit/gen_session_start_read_size.py", "tools/audit/gen_defense_share.py"]
t = ast.parse(open(sys.argv[3], encoding="utf-8").read())
def val(x):
    if isinstance(x, ast.Constant): return x.value
    if isinstance(x, ast.BinOp): return val(x.left) + val(x.right)
    if isinstance(x, ast.JoinedStr): return None
    raise Exception(type(x))
AUTH = HIST = None
for n in t.body:
    tgt = getattr(n, "target", None) or (n.targets[0] if isinstance(n, ast.Assign) else None)
    name = getattr(tgt, "id", "")
    if name == "AUTHORED": AUTH = [e.elts[0].value for e in n.value.elts if isinstance(e, ast.Tuple)]
    if name == "HISTORICAL": HIST = {val(k): val(v) for k, v in zip(n.value.keys, n.value.values)}
bad = []
def key(r): return (r["tool"], tuple(r["args"]))
ra = [r for r in a["runs"]]; rb = b["runs"]
gone = [r for r in ra if r["tool"] in T]
if [key(r) for r in gone] != [(T[0], ("--check",)), (T[1], ("--check",))]: bad.append(("the two runs in Q-B1", [key(r) for r in gone]))
kept = [r for r in ra if r["tool"] not in T]
if [key(r) for r in kept] != [key(r) for r in rb]: bad.append(("run list", "not Q-B1 less the two"))
else:
    for x, y in zip(kept, rb):
        if x != y: bad.append(("run differs", key(x)))
ha = a["historical_records"]["tools"]; hb = b["historical_records"]["tools"]
if [h for h in hb if h["tool"] not in T] != ha: bad.append(("historical", "the 25 entries changed"))
want_order = [p for p in AUTH if p in HIST]
if [h["tool"] for h in hb] != want_order: bad.append(("historical", "order is not the invocation table's"))
for tool in T:
    hs = [h for h in hb if h["tool"] == tool]
    run = [r for r in gone if r["tool"] == tool]
    if len(hs) != 1 or not run or hs[0] != {"tool": tool, "retired_invocation": ["--check"], "why": HIST[tool], "what_it_checked": run[0]["what_it_checks"]}:
        bad.append(("historical entry", tool))
for k in a["historical_records"]:
    if k != "tools" and a["historical_records"][k] != b["historical_records"][k]: bad.append(("historical_records", k))
sa, sb = a["summary"], b["summary"]
exp = dict(sa); exp["run"] = sa["run"] - 2; exp["passing"] = sa["passing"] - 2; exp["historical_records"] = sa["historical_records"] + 2
if sb != exp: bad.append(("summary", sb))
for k in a:
    if k not in ("runs", "historical_records", "summary") and a[k] != b[k]: bad.append(("top level", k))
if list(a) != list(b): bad.append(("top-level keys", list(b)))
for x in bad: print("BAD", x)
print("runs", len(ra), "->", len(rb), "historical", len(ha), "->", len(hb), "summary", sb["run"], sb["passing"], sb["failing"], sb["historical_records"], "bad", len(bad))
sys.exit(1 if bad else 0)
```

`<scratchpad>/exp_boot_tail.txt` (exactly these fifteen lines, as the fifth report §5 records them after the `wrote`
line):

```
  harmony-boundary: design-intent 244 · candidates 75 · IN 16 / OUT 59 / UNPLACED 0
    withheld 33 (16 authored + 17 derived) · documents 1 · passages 2 · leaks 3
    rendered: 208 design-intent entries, 25 defect-type rows, 7 files
  l0-l1: design-intent 244 · candidates 0 · IN 0 / OUT 0 / UNPLACED 0
    withheld 0 (0 authored + 0 derived) · documents 0 · passages 0 · leaks 3
    rendered: 241 design-intent entries, 25 defect-type rows, 10 files
  l2: design-intent 244 · candidates 244 · IN 111 / OUT 133 / UNPLACED 0
    withheld 113 (111 authored + 2 derived) · documents 21 · passages 6 · leaks 2
    rendered: 129 design-intent entries, 25 defect-type rows, 10 files
  l3: design-intent 244 · candidates 244 · IN 22 / OUT 222 / UNPLACED 0
    withheld 23 (22 authored + 1 derived) · documents 5 · passages 0 · leaks 3
    rendered: 218 design-intent entries, 25 defect-type rows, 10 files
  scoring-model: design-intent 244 · candidates 0 · IN 0 / OUT 0 / UNPLACED 0
    withheld 0 (0 authored + 0 derived) · documents 0 · passages 0 · leaks 3
    rendered: 241 design-intent entries, 25 defect-type rows, 7 files
```

**Act 3 — the edit list (nothing committed yet).** `python -I tools/audit/stretch_verify/apply_edit_list.py
records/cc/instructions/cc_instruction_working_method_stage1_repair_part2a_edit_list_2026_12_08.md .
"<scratchpad>/apply_report.json"; echo "exit:$?"`. **Expected:** exit 0, outcome `applied`, C1 to C4 true, 5 edits,
none combined, at lines 857, 871, 1340, 295 and 8916, and these files, each also confirmed by `git hash-object` in its
own call; otherwise undo and STOP:

| File | Before | After |
|---|---|---|
| `tools/audit/gen_guard_classification.py` | `8ce61791…` (135,980 bytes) | `e2236cad11b5646a93e5f54c8b835c01a2985ab6` (134,381) |
| `tools/audit/gen_guard_state.py` | `0cf4442f…` (122,764) | `81f4a1718a5b39632496b1869852b87a2e2d4b9f` (123,872) |
| `tools/audit/gen_derivation_boot_pack.py` | `54a3c169…` (695,407) | `38a237de84cad3de6eccf24c13e7b54852a262d4` (696,622) |

What the edits do: edits 1 and 2 turn the two tools' verdicts into `records-a-point-in-time-measurement`, citing the
ruling; edit 3 adds the two to `HISTORICAL`; edit 4 gives member (2) its three `docs/rules/` spans; edit 5 lets a span
name its own file and records that file in the span's record.

**Act 4 — the boot pack (nothing committed yet).** Each in its own call, each ending `> "<scratchpad>/<name>.txt"
2>&1; echo "exit:$?"`, the output read with the Read tool; any miss: undo and STOP.

| Step | Command | Expected |
|---|---|---|
| a | `python "<scratchpad>/predict_manifest.py" "<scratchpad>/old/derivation_boot_pack.json" "<scratchpad>/pred_boot.json"` | exit 0; `member-2 records changed 5 blob cd7cef28cdee41d2ac7b1e44d8f4b961b3c88906 1780497` |
| b | `python tools/audit/gen_derivation_boot_pack.py` (into `n.txt`) | exit 0 |
| c | `python "<scratchpad>/boot_n_check.py" "<scratchpad>/guard_qb1.json" "<scratchpad>/n.txt"` | exit 0; `notices in Q-B1 7 same seven True same order …` and `next line '…' is the wrote line True` |
| d | a scratchpad script comparing the lines of `n.txt` after its `wrote` line with `exp_boot_tail.txt` | equal, 15 lines, nothing after them |
| e | `git hash-object tools/audit/derivation_boot_pack.json` | `cd7cef28cdee41d2ac7b1e44d8f4b961b3c88906` |
| f | `python tools/audit/changed_paths.py` | no file under `tools/audit/derivation_boot_pack/` modified or added; the tracked modifications are the three tools, the manifest and the archive file |
| g | `python tools/audit/gen_derivation_boot_pack.py --check` | exit 0; its stdout equal to Q-B1's record of that run |

**Act 5 — the trial run (Q-B2) and the classification (nothing committed yet).**

1. Run the guard runner into `guard_qb2_out.txt`: exit 0. Copy `guard_state.json` to `<scratchpad>/guard_qb2.json`.
   **Do not restore it yet.**
2. `python tools/audit/gen_guard_classification.py > "<scratchpad>/gc_out.txt" 2>&1; echo "exit:$?"`: exit 0; two
   lines, a `wrote` line naming `guard_classification.json` (the path may print with backslashes) and
   `  live 69 · point-in-time 26 · neither 3 · live-and-failing 13`.
3. `python "<scratchpad>/predict_gc.py" tools/audit/gen_guard_classification.py
   "<scratchpad>/old/guard_classification.json" "<scratchpad>/pred_gc.json"; echo "exit:$?"`: exit 0; its line ends
   `blob 83b849c06ba6020578ef32d7821fea7689711845 128503`. Then `git hash-object tools/audit/guard_classification.json`:
   `83b849c0…`.
4. Restore `guard_state.json` and `guard_classification.json` by rule 7, one after the other.
5. `python "<scratchpad>/cmp_qb.py" "<scratchpad>/guard_qb1.json" "<scratchpad>/guard_qb2.json"
   tools/audit/gen_guard_state.py; echo "exit:$?"`: **exit 0**, last line `runs 78 -> 76 historical 25 -> 27 summary 76
   63 13 27 bad 0`. In plain words, the only differences allowed: the two tools' runs are gone, their two historical
   entries are added in the invocation table's order with the retirement text of edit 3, and the counts move by two.
   Every other run, including `gen_derivation_boot_pack.py --check`, is equal in exit code, verdict, stdout and stderr.

Any miss in act 5: undo and STOP, and list the differences tool by tool.

**Act 6 — commit, then the end-state run.** Each commit names its paths explicitly; push and verify after each; check
each `git show --stat` lists exactly its paths.

- **W3** `tools: retire the two session-start measurements; the boot pack's member (2) reads docs/rules` —
  `tools/audit/gen_guard_classification.py`, `tools/audit/gen_guard_state.py`, `tools/audit/gen_derivation_boot_pack.py`,
  `tools/audit/derivation_boot_pack.json`.

`changed_paths.py`: no tracked modification left but the archive file. Then run the guard runner once more (Q-B3):
`git hash-object tools/audit/guard_state.json` must equal the Q-B2 blob, and a run-by-run comparison with Q-B2 must show
no difference. Then `python tools/audit/gen_guard_classification.py; echo "exit:$?"`: the same two lines as act 5
step 2, and `git hash-object tools/audit/guard_classification.json`: `83b849c0…`. If all holds:

- **W4** `record: guard state and guard classification after the stage-1 repair, part 2a` —
  `tools/audit/guard_state.json`, `tools/audit/guard_classification.json`.

If not: restore both by rule 7, list the differences, commit nothing further except the report.

**Act 7 — the report**, `records/cc/reports/cc_report_working_method_stage1_repair_part2a_2026_12_08.md`, plain
English: the first checks (with the seven Grep counts); each commit and its `--stat`; act 1b step by step; Q-B1
against V5's state; act 2
step 2's output; the applier report (per-file lines, checks, edit lines); act 4 step by step, with the two lines of
`boot_n_check.py`; act 5 steps 2, 3 and 5; Q-B2 against Q-B3; and the self-check (the diff of the three tools re-read
against `docs/rules/self_check.md`). Stage it alone, subject `report: the working method's stage-1 repair, part 2a`,
push, verify.

Your closing message says in short: which commits landed; whether the evidence pin regenerated to the predicted
blob; whether Q-B1 differed from V5's state only as expected; whether the boot pack
regenerated to the predicted blob with unchanged output; whether `cmp_qb.py` passed; whether Q-B3 equalled Q-B2; and,
on a stop, at which step and why.

## 4. What this run does not do

It changes no specification, no analysis code, no register and no `docs/rules/` file. It swaps nothing: `CLAUDE.md`,
the standing file and the two drafts stay as they are. It edits no tool except through the edit list, and regenerates
nothing except the evidence pin, the boot-pack manifest, the guard state and the guard classification. It runs neither retired tool in
any form after act 3, and it does not delete or regenerate their artifacts (`session_start_read_size.json`,
`defense_share.json` stay as committed). It does not touch `gen_withheld_family_reading.py` or any frozen pack file. It
does not `git add` `tools/audit/claude_md_finer_archive.json`.
