# CC instruction — the working method's stage 1, repair part 1, SECOND RUN: the first run's acts, plus the four checks its trial broke (no swap)

> Written 2026-12-08 by the Cowork sitting started on `records/cowork/progress.md` ("Next", item 2), model
> `claude-opus-5-5`. **Checked at the objects before handover:** commits `fd4072f4ff` (R1 of the first run) and
> `4d7ae28d30` (its report) were read from the loose git objects, each SHA-1 recomputed, parents in order from
> `b1403bcadb`, and their trees compared down every changed path: each changes only the files the report names. The
> first run's report was read in full. The four checks its trial broke were read at their code, and each regeneration
> below was predicted from the committed artifacts and the code, value by value. The re-homing script was run by the
> writer on container copies and gave blob `c0b0c984…` again. The one new edit was applied by
> `tools/audit/stretch_verify/apply_edit_list.py` to a container copy and gave the blob in act 4; the tool compiles.
> The comparison scripts were run on simulated outputs: they pass on the predicted result and fail on a wrong, an extra
> and a missing difference. The Cowork side writes this file and never runs it. **Algorithm: none.** Nothing here
> changes the analysis. **If any expected result does not appear, stop at that step and report it.** On a stop, never
> undo a commit.

## 0. What this run does, in plain words

The first run (`records/cc/reports/cc_report_working_method_stage1_repair_part1_2026_12_08.md`) did acts 1 to 5 of
`records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_2026_12_08.md` (**the first dispatch**)
exactly as expected, then stopped at act 6. Its trial showed four checks going from passing to failing, because the
regenerated register and artifacts are read by four tools the first dispatch did not regenerate. Everything was undone.
This run repeats the first dispatch's acts 2 to 5, each step with its expected result as there (only the commit the
old files are copied from changes), and adds to acts 3 and 4 what those four need:

- **`gen_session_start_read_size.py` and `gen_defense_share.py`:** the regenerated `DECISIONS.md` is longer, because
  83 rows show a `docs/rules/…` file instead of `CLAUDE.md`. Both measurements are regenerated; every value that moves
  is stated below in advance.
- **`gen_period_stratum_split.py`:** it records a SHA-256 of `specification_document_set.json`, which act 4 changes.
  It is regenerated; one value moves.
- **`gen_derivation_boot_pack.py`:** its L2 candidate cut has a term "the entry's home starts with one of these
  documents", which names `CLAUDE.md`. Nine entries were candidates only through that term, and their homes now start
  with `docs/rules/`. One edit adds `docs/rules/` to that term; the candidates are then the same as before the move
  (all 15 design-intent entries homed in `CLAUDE.md` are among the 83 moved, and none was homed under `docs/rules/`).
  Every subject of the pack is frozen, so regenerating writes the manifest `derivation_boot_pack.json` and no pack file.

**It does not swap `CLAUDE.md` or the standing file.** Part 2 does that after this lands.

## 1. Rules for every act

§1 of the first dispatch, rules 1 to 6, apply unchanged. Read that section with the Read tool before act 1.

## 2. First checks, before any act

1. **This file** is your first tool call, read alone. **`CLAUDE.md`** is loaded as project memory; do not read it again.
2. **Start time:** `date -Iseconds; echo "exit:$?"`.
3. **The tip:** `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
   `.git/refs/remotes/origin/master` both read `4d7ae28d30b34f9fb91cf5a5b0e0eb4731fd8e4b` (**the start commit**).
   Otherwise STOP.
4. **The pin:** state that you have read this file, then
   `git hash-object -w records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_second_run_2026_12_08.md; echo "exit:$?"`.
   Record the hash; there is no expected value.
5. **The session-start read:** exactly as §2 check 5 of
   `records/cc/instructions/cc_instruction_working_method_stage1_landing_2026_12_08.md`, with `<the start commit>` =
   `4d7ae28d30…` and the same expected sizes (`STATUS.md` 12,041, `DECISIONS.md` 120,603,
   `tools/audit/nongating_apparatus_rows.json` 178,409).
6. **The working tree:** `python tools/audit/changed_paths.py > "<scratchpad>/paths_start.txt" 2>&1; echo "exit:$?"`,
   read with the Read tool. Then `git hash-object` on each path below, **each in its own call**, each printing the
   value given:

   | Path | Blob | Status |
   |---|---|---|
   | `records/cowork/progress.md` | `7ff42fe63bd28e4954c68b94c39319e9dc15c8b5` | modified |
   | `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_second_run_edit_list_2026_12_08.md` | `e1bf688f14d4dcfc85f8a2452d61fb11dab6003f` | untracked |
   | `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_edit_list_2026_12_08.md` | `1258b9450d46e37801f041e5199de5aa642e5000` | unchanged |
   | `CLAUDE.md` | `60d00376c00d133e2b673982aacf8f95e48f4093` | unchanged |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `92c9db179a129f41ca57cfdb9051da0c2b684348` | unchanged |
   | `CLAUDE_core_draft_2026_12_08.md` | `492f5d865de3d49648e2bbe3dcc98e6ac0132161` | unchanged (tracked) |
   | `records/cowork/handoff/cowork_rules_and_plan_in_force_rewrite_2026_12_08.md` | `b50c2d9fb0a23dc3ea0ffb0b433340d51706a525` | unchanged (tracked) |
   | `tools/audit/decisions/backbone_decisions.json` | `b2ecb8c56c35b097300ca0655c57ce0ef7e6d39d` | unchanged |
   | `DECISIONS.md` | `262c97c150468dd674368ff5b53ebc98ac5762d0` | unchanged |
   | `tools/audit/evidence_pin_membership.json` | `b4564d238cfdee44e16a9834ae9855c2e858161b` | unchanged |
   | `tools/audit/gen_derivation_boot_pack.py` | `1d10efa56778bda4b8a863439aacfe24cfdb076e` | unchanged |
   | `tools/audit/derivation_boot_pack.json` | `b9546f0d331a93a84bc5ba8107f6eead24db6ff5` | unchanged |
   | `tools/audit/session_start_read_size.json` | `00cbcd3654d3a47f8ecac2b0953382231ca753c0` | unchanged |
   | `tools/audit/defense_share.json` | `4aeacf1f5f0a48d4295df3978485a3461ce8d72d` | unchanged |
   | `tools/audit/period_stratum_split.json` | `23f19ac89f6abbaadb797539997201406f3e816b` | unchanged |
   | `tools/audit/rulings_sort_classification.json` | `374b0e75b5a132e1fce7a22560444d4d7f9b22cd` | unchanged |

   Also confirm the six tools of the first dispatch's act 4 table are at their "Before" blobs (one call each).

   - **STOP class:** as §2 check 6 of the first dispatch, except that the allowed untracked or modified files under
     `records/` are now `progress.md` (modified), this file and its edit list (untracked), and
     `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` (untracked:
     not landed, not a stop). The permitted exception `tools/audit/claude_md_finer_archive.json` stands as there.
   - **Listed, not landed, not a stop:** anything else. List it only if it differs from the first run's report §1
     (397 records there after its undo; 400 expected here, the three files of act 1 added).

## 3. The acts, in order

**Act 1 — land the three Cowork files.** Stage exactly `records/cowork/progress.md`, this file and its edit list.
`changed_paths.py --staged`: exactly those three. Commit, subject `record: progress.md and the stage-1 repair,
part 1, second run, with its edit list`. Push and verify. `git show --stat`: `progress.md` modified, the other two
added, nothing else. Record it as **commit S1**.

**Act 2 — the baseline run (Q-B1), and the scripts.** As act 2 of the first dispatch, except: compare Q-B1 with the
first run's Q-B1, whose `guard_state.json` blob is `a3826f08aff1c5e9c745551fbb5ac3e6cd75c60c` (equal to the probe's
P-B1). **Expected: no run differs.** Any run that passes there and fails here: STOP (S1 stands). Any other
difference: list it. Write `<scratchpad>/rehome.py` and `<scratchpad>/shape_check.py` exactly as given in act 2 of the
first dispatch. Also write, with the Write tool, exactly:

`<scratchpad>/value_check.py`:

```python
import sys, json, hashlib
# python value_check.py <old json> <new json> <expected file> <repo root>
# expected file: one line per allowed difference, three fields separated by " :: ":
#   <path, its keys joined by "/", a list index written as a number>  <old value as JSON>  <new value as JSON>
# The new value may instead be FILE_SHA256:<path relative to the repo root>: the SHA-256 of that file's bytes now.
# Passes only if the differences between old and new are exactly the expected ones: none missing, none extra.
old = json.load(open(sys.argv[1], encoding="utf-8"))
new = json.load(open(sys.argv[2], encoding="utf-8"))
root = sys.argv[4]
expected = {}
for ln in open(sys.argv[3], encoding="utf-8").read().splitlines():
    if not ln.strip():
        continue
    p, a, b = ln.split(" :: ")
    if b.startswith("FILE_SHA256:"):
        b = hashlib.sha256(open(root + "/" + b[len("FILE_SHA256:"):], "rb").read()).hexdigest()
    else:
        b = json.loads(b)
    expected[p] = (json.loads(a), b)
found = {}
def walk(a, b, p):
    if type(a) != type(b):
        found["/".join(map(str, p))] = (a, b); return
    if isinstance(a, dict):
        if list(a) != list(b):
            found["/".join(map(str, p))] = ("KEYS", "KEYS"); return
        for k in a:
            walk(a[k], b[k], p + [k])
    elif isinstance(a, list):
        if len(a) != len(b):
            found["/".join(map(str, p))] = ("LENGTH", "LENGTH"); return
        for i, (x, y) in enumerate(zip(a, b)):
            walk(x, y, p + [i])
    elif a != b:
        found["/".join(map(str, p))] = (a, b)
walk(old, new, [])
bad = 0
for p, v in found.items():
    if expected.get(p) != v:
        bad += 1; print("UNEXPECTED", p, repr(v)[:200])
for p, v in expected.items():
    if p not in found:
        bad += 1; print("MISSING", p, repr(v)[:200])
print("differences", len(found), "expected", len(expected), "bad", bad)
sys.exit(1 if bad else 0)
```

And these three expected-value files, exactly (each line is one allowed difference):

`<scratchpad>/exp_session.txt`:

```
at_the_tree/characters_per_member/DECISIONS.md :: 118132 :: 119982
at_the_tree/total_characters :: 229975 :: 231825
movement_against_each_earlier_reading/0/to_total :: 229975 :: 231825
movement_against_each_earlier_reading/0/change_in_characters :: -137146 :: -135296
movement_against_each_earlier_reading/0/change_percent :: -37.36 :: -36.85
movement_against_each_earlier_reading/1/to_total :: 229975 :: 231825
movement_against_each_earlier_reading/1/change_in_characters :: -66857 :: -65007
movement_against_each_earlier_reading/1/change_percent :: -22.52 :: -21.9
```

`<scratchpad>/exp_defense.txt`:

```
the_denominators_both_re_derived_through_the_imported_reader_at_this_tree/the_whole_ordinary_session_start_read :: 229975 :: 231825
the_totals/share_of_the_whole_ordinary_session_start_read :: 2.91 :: 2.89
```

`<scratchpad>/exp_period.txt`:

```
★_the_widened_screen_population/the_document_set/sha256 :: "b65a393262b77de6e434b8b6652f0171fb2ee434703c3c247494c5cb00f4489e" :: FILE_SHA256:tools/audit/specification_document_set.json
```

**Act 3 — the re-home, the register and the session-start measurements (nothing committed yet).**
1. to 4. Exactly steps 1 to 4 of act 3 of the first dispatch, with `b1403bcadb` replaced by `4d7ae28d30` wherever it
   names the commit the old files are copied from (the register is the same at both). Same expected results; any
   miss: undo and STOP.
5. `git hash-object DECISIONS.md; echo "exit:$?"`: **`f12b0e2d209ad80da26d715209682f1b80897a56`** (the writer's
   prediction: the start index with the 83 rows' `CLAUDE.md` replaced by each entry's new `docs/rules/` file). Otherwise
   undo and STOP.
6. Copy the start artifacts: `git cat-file -p 4d7ae28d30:tools/audit/session_start_read_size.json >
   "<scratchpad>/old/session_start_read_size.json"`, and the same for `tools/audit/defense_share.json`.
7. Each in its own call, each ending `> "<scratchpad>/<name>.txt" 2>&1; echo "exit:$?"`; any miss: undo and STOP:

   | Step | Command | Expected |
   |---|---|---|
   | a | `python tools/audit/gen_session_start_read_size.py` | exit 0; first line `wrote tools/audit/session_start_read_size.json`; a line `total at the tree 231825` |
   | b | `python "<scratchpad>/value_check.py" "<scratchpad>/old/session_start_read_size.json" tools/audit/session_start_read_size.json "<scratchpad>/exp_session.txt" .` | exit 0; `differences 8 expected 8 bad 0` |
   | c | `python tools/audit/gen_session_start_read_size.py --check` | exit 0 |
   | d | `python tools/audit/gen_defense_share.py` | exit 0; first line `wrote tools/audit/defense_share.json`; a line `of the whole session-start read (231825): 2.89%` |
   | e | `python "<scratchpad>/value_check.py" "<scratchpad>/old/defense_share.json" tools/audit/defense_share.json "<scratchpad>/exp_defense.txt" .` | exit 0; `differences 2 expected 2 bad 0` |
   | f | `python tools/audit/gen_defense_share.py --check` | exit 0 |

**Act 4 — point seven checks, and regenerate what records homes (nothing committed yet).**
1. **The landed list first:** step 1 of act 4 of the first dispatch, unchanged (13 edits, the six "After" blobs).
   Then **the second list:** `python -I tools/audit/stretch_verify/apply_edit_list.py
   records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_second_run_edit_list_2026_12_08.md .
   "<scratchpad>/apply_report_2.json"; echo "exit:$?"`. **Expected:** exit 0, outcome `applied`, C1 to C4 true, 1 edit,
   at line 4704; `tools/audit/gen_derivation_boot_pack.py` `1d10efa5…` (694,889 bytes) → **`54a3c16922ee9bf3741f482e3b27504858af6c0b`**
   (695,407 bytes), confirmed by `git hash-object`. Otherwise undo and STOP.
2. Step 2 of act 4 of the first dispatch, with `b1403bcadb` replaced by `4d7ae28d30`. Also copy, the same way, the
   start versions of `tools/audit/derivation_boot_pack.json` and `tools/audit/period_stratum_split.json` into
   `<scratchpad>/old/`. And write `<scratchpad>/boot_pairs.txt`: the whole of `<scratchpad>/rehome_out.txt` (copied by
   a scratchpad script) followed by one line, exactly `m CLAUDE.md docs/rules/`.
3. Steps a to m of act 4 step 3 of the first dispatch, unchanged, each with its expected result. Then, each in its own
   call; any miss: undo and STOP:

   | Step | Command | Expected |
   |---|---|---|
   | n | `python tools/audit/gen_derivation_boot_pack.py` | exit 0; first line `wrote tools/audit/derivation_boot_pack.json` (the path may print with backslashes); then `changed_paths.py`: no file under `tools/audit/derivation_boot_pack/` is modified or added |
   | o | `python "<scratchpad>/shape_check.py" json "<scratchpad>/old/derivation_boot_pack.json" tools/audit/derivation_boot_pack.json "<scratchpad>/boot_pairs.txt" matched,means the_home_documents` | exit 0; one line `text change at ['subjects', 'l2', 'the_candidate_criterion', 'the_home_documents']`; last line `differences 31 moves 30 text changes 1 bad 0` |
   | p | `python tools/audit/gen_derivation_boot_pack.py --check` | exit 0; stdout equal to Q-B1's for that run |
   | q | `python tools/audit/gen_period_stratum_split.py` | exit 0; first line starts `wrote` and names `period_stratum_split.json` (step g must have run first) |
   | r | `python "<scratchpad>/value_check.py" "<scratchpad>/old/period_stratum_split.json" tools/audit/period_stratum_split.json "<scratchpad>/exp_period.txt" .` | exit 0; `differences 1 expected 1 bad 0` |
   | s | `python tools/audit/gen_period_stratum_split.py --check` | exit 0; `OK: the period split re-derives byte-identically.` |

**Act 5 — the evidence pin.** Exactly act 5 of the first dispatch, with `b1403bcadb` replaced by `4d7ae28d30`. Same
expected results.

**Act 6 — the trial end-state run (Q-B2).** Run the guard runner into `guard_qb2_out.txt`, copy to `guard_qb2.json`,
restore `guard_state.json`. Compare Q-B1 with Q-B2. **The only differences allowed:**

1. to 3. The three of act 6 of the first dispatch, each exactly as stated there (the evidence pin FAIL → PASS;
   `decisions/gen_cluster_dispositions.py --verify` 393/467 → 464/467; `decisions/reaim_home_anchors.py --check`
   74 → 3 drifted).
4. `gen_session_start_read_size.py --check`: PASS in both. stdout differs in exactly four lines, and in each only by
   these numbers: the `DECISIONS.md` member line `118132` → `119982`; `total at the tree 229975` → `231825`; the line
   starting `vs 1760d9a4a8` `-> 229975` → `-> 231825` and `(-137146, -37.36%)` → `(-135296, -36.85%)`; the line starting
   `vs 594074e1e1` `-> 229975` → `-> 231825` and `(-66857, -22.52%)` → `(-65007, -21.90%)`.
5. `gen_defense_share.py --check`: PASS in both. stdout differs in exactly one line:
   `of the whole session-start read (229975): 2.91%` → `of the whole session-start read (231825): 2.89%`.

`gen_period_stratum_split.py --check` and `gen_derivation_boot_pack.py --check` must be EQUAL in both. **Any other
difference in any run's exit code, verdict, stdout or stderr: undo and STOP**, and list it tool by tool.

**Act 7 — commit, then the end-state run.** Each commit names its paths explicitly; push and verify after each; check
each `git show --stat` lists exactly its paths.
- **S2** `decisions: re-home the 83 entries whose words stand in docs/rules; register and session-start measurements
  regenerated` — `tools/audit/decisions/backbone_decisions.json`, `DECISIONS.md`, the changed `decisions/group_*.md`
  files, `tools/audit/session_start_read_size.json`, `tools/audit/defense_share.json`.
- **S3** `tools: point seven checks at docs/rules; regenerate the artifacts that record homes` — the six tools of the
  first dispatch's act 4, `tools/audit/gen_derivation_boot_pack.py`, `tools/audit/claude_md_rule_triage.json`,
  `tools/audit/specification_document_set.json`, `tools/audit/rulings_sort_classification.json`,
  `ratification_surfaces/cowork_rulings_sort_surface_2026_08_16.md`, `tools/audit/derivation_boot_pack.json`,
  `tools/audit/period_stratum_split.json`.
- **S4** `record: the evidence pin brought up to date` — `tools/audit/evidence_pin_membership.json`.

`changed_paths.py`: no tracked modification left but the permitted archive file. Then run the guard runner once more
(Q-B3). It must equal Q-B2 in every run. If so: `git commit -m "record: guard state after the stage-1 repair, part 1"
-- tools/audit/guard_state.json; echo "exit:$?"`, push, verify (**S5**). If not: `git restore
tools/audit/guard_state.json`, list the differences, commit nothing further except the report.

**Act 8 — the report**, `records/cc/reports/cc_report_working_method_stage1_repair_part1_second_run_2026_12_08.md`,
plain English: the first checks; each commit and its `--stat`; Q-B1 against the first run's Q-B1; act 3's outputs
(the re-home's first two lines, the register files changed, each shape check's last line, the `DECISIONS.md` blob, and
steps a to f); both applier reports and steps a to s; act 5's comparison; Q-B1 against Q-B2 and Q-B2 against Q-B3, run
by run; and the self-check (the diff of every tool changed, re-read against `docs/rules/self_check.md`). Stage it
alone, subject `report: the working method's stage-1 repair, part 1, second run`, push, verify.

Your closing message says in short: which commits landed; whether every act 6 difference was one allowed; and, on a
stop, at which step and why.

## 4. What this run does not do

It changes no specification and no analysis code. It swaps nothing: `CLAUDE.md`, the standing file and the two drafts
stay as they are. It edits no tool except through the two edit lists, and regenerates no artifact except the register,
the two session-start measurements, the five artifacts of act 4 and the evidence pin. It does not regenerate
`gen_phase3_gate_partition.py`'s artifact (it fails at the start for a reason this run does not touch). It does not
rename the `CLAUDE_MD` / `CLAUDE` variables the landed edit list points at `docs/rules/` files (the first run's report
§9 notes this; it changes no result and is left for later). The checks left for part 2 —
`gen_session_start_read_size.py` and `gen_defense_share.py` (which measure the six session-start spans of `CLAUDE.md`;
whether the swap removes that subject is for part 2 to establish at the tools), `gen_derivation_boot_pack.py` (its member (2) spans of `CLAUDE.md`), `decisions/gen_phase1p_delegation_bar.py`
(with `gen_home_classification.py`), `decisions/gen_reads5_repack.py` and `prune_at_amendment_lint.py` — are part 2's.
