# CC report — landing of the redesign's R6 and R8 and the rulings log, 2026-12-08

> Run of `records/cc/instructions/cc_instruction_redesign_r6_r8_landing_2026_12_08.md` (pinned blob
> `31af288ed5d90e0547d17de2f6b7f217614fb582`). Run by Claude Code on model `claude-opus-5-5`; the dispatch was written
> for Sonnet, and the session that ran it was not on Sonnet. **Algorithm: none.** No analysis code, test, golden,
> register, tool or specification text was changed. No step reached a STOP.

## 1. First checks

- **Order.** The dispatch was the first tool call, read alone. Then §1 of the first dispatch (rules 1 to 6), §1 of the
  fourth dispatch (rules 6 and 7) and §1 of the fifth dispatch (rule 8) were read with the Read tool before act 1.
- **Start time** (`date -Iseconds`): `2026-12-08T22:33:08+01:00`, exit 0.
- **The tip** (Read tool): `.git/HEAD` reads `ref: refs/heads/master`; `.git/refs/heads/master` and
  `.git/refs/remotes/origin/master` both read `11375e9300f998adcb8ce4840329cca2029d194f`, the start commit.
- **The pin** (`git hash-object -w`): `31af288ed5d90e0547d17de2f6b7f217614fb582`, exit 0. No expected value.
- **The working tree** (`tools/audit/changed_paths.py`, read from a scratchpad file): 401 path records. Tracked
  modifications: exactly `records/cowork/handoff/cowork_rules_and_plan_in_force.md`, `records/cowork/progress.md` and
  the permitted archive file `tools/audit/claude_md_finer_archive.json`. The other 398 records are untracked.
- **Blobs** (`git hash-object`, one call each; the last by `git rev-parse`):

  | Path | Printed | Expected | Equal |
  |---|---|---|---|
  | `records/cowork/progress.md` | `a336b26896458da896f7fcc4d90715eba7af9ad7` | the same | yes |
  | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `ba66b8aab476cb0e9a7a746decf5a0f696fb543f` | the same | yes |
  | `records/cowork/rulings/cowork_rulings_log.md` | `d65feb486c7eba2f0db7a6f467744bdd0f2ee247` | the same | yes |
  | `tools/audit/guard_state.json` at HEAD (`git rev-parse`) | `423342ad157490363e75adae4a92797192a0ea2f` | begins `423342ad` | yes |
  | `tools/audit/guard_state.json` on disk (`git hash-object`) | `423342ad157490363e75adae4a92797192a0ea2f` | the base blob | yes |

  The base blob is `423342ad157490363e75adae4a92797192a0ea2f`.
- **Untracked files listed, not landed:** 396 (398 untracked at the start, less the rulings log and the dispatch, which
  Z1 landed; the listing after act 2 shows the same 396).

## 2. Act 1 — commit Z1

`changed_paths.py --staged` after staging by explicit path: exactly the four files (`A` the dispatch, `M` the standing
file, `M` `progress.md`, `A` the rulings log), "4 changed path record(s) [staged]".

Z1 is `bfa277fff11d58b59c302483a2a75fbb8a496a84`, subject *record: progress.md, the standing file with the redesign's
R6 and R8, the rulings log, and their landing dispatch of 2026-12-08*. Pushed (`11375e9300..bfa277fff1  master ->
master`, exit 0); `.git/refs/heads/master` and `.git/refs/remotes/origin/master` both read the new commit.

`git show --stat`:

```
 ...nstruction_redesign_r6_r8_landing_2026_12_08.md |  90 +++++++++++++++++
 .../handoff/cowork_rules_and_plan_in_force.md      |  42 +++++++-
 records/cowork/progress.md                         | 112 +++++++++------------
 records/cowork/rulings/cowork_rulings_log.md       |  40 ++++++++
 4 files changed, 215 insertions(+), 69 deletions(-)
```

The two records modified, the dispatch and the rulings log added (`create mode 100644`), nothing else. The committed
blobs of the three Cowork files in `git show` are `ba66b8aab4…`, `a336b26896…` and `d65feb486c…`, the values of §1.

## 3. Act 2 — the guard observation (nothing committed)

- `<scratchpad>/cmp_df.py`, written with the Write tool from act 3 step 1 of
  `records/cc/instructions/cc_instruction_documentation_fixes_2026_12_08.md`: `git hash-object` printed
  `36ce30c4783c19078f3487013676aeefad0487fd`, as required.
- The base copy: `git cat-file -p 423342ad157490363e75adae4a92797192a0ea2f`, exit 0.
- The guard runner (`python tools/audit/gen_guard_state.py`, 600000 ms timeout): exit 0; its last line *"76 guard(s)
  run, 14 failing, 5 not run, 27 historical record(s)"*.
- **The observation blob** (`git hash-object -w tools/audit/guard_state.json`):
  `35245574b546858673059437e42609cf0aeafb68`. It differs from the base blob `423342ad…`.
- Restored by rule 7 (`git cat-file -p HEAD:…` then `git add`, both exit 0); the Grep tool counts 0 lines ending in a
  carriage return; `changed_paths.py` (scratchpad file) lists no tracked modification but the permitted archive file
  (397 records: that one, and the 396 untracked).

**The comparison** (`cmp_df.py guard_base.json guard_o.json`), exit code **1**, every line:

```
BAD ('run differs', ('tools/audit/gen_evidence_pin_membership.py', ('--check',)), ['exit_code', 'stdout', 'verdict'])
BAD ('top level', 'summary')
runs 76 -> 76 summary 76 62 14 27 allowed 0 bad 2
```

**The run that differs: `tools/audit/gen_evidence_pin_membership.py --check`.** Extracted from both copies by a
read-only script of this run's own in the scratchpad (`show_run.py`, printing the run's fields as stored).

At the base blob `423342ad…`: verdict `PASS`, exit code 0, stderr `[]`, stdout:

```
the evidence pin's class membership re-derives
  generated ratification documents 7; ruling records read 341
  members 8 — pinned 6, UNRESOLVED 0
  tools carrying a pin constant 9; outside this class 3
    tools/audit/gen_artifact_inventory_surface.py        NOT PINNED — a record states the commit; the pin is not applied
    tools/audit/gen_claude_md_finer_surface.py           PINNED — at the commit a ruling record states
    tools/audit/gen_ratified_document_check.py           PINNED — at the commit a ruling record states
    tools/audit/gen_governing_surface_readers.py         PINNED — at the commit a ruling record states
    tools/audit/gen_rulings_sort.py                      NOT PINNED — a record states the commit; the pin is not applied
    tools/audit/gen_deciding_act_recovery.py             PINNED — by the route the tool's own pin constant records
    tools/audit/gen_decisions_filter.py                  PINNED — by the route the tool's own pin constant records
    tools/audit/gen_withheld_family_reading.py           PINNED — by the route the tool's own pin constant records
```

(The dash in these lines is U+2014 in the stored JSON, checked with the Grep tool on `guard_base.json`; the column
spacing is as stored.)

At the observation blob `35245574…`: verdict `FAIL`, exit code 1, stderr `[]`, stdout:

```
STALE vs the derivation: evidence_pin_membership.json does not re-derive
```

**The top-level difference** is the summary only: at the base, run 76, passing 63, failing 13, not run 5, historical
records 27; at the observation, run 76, passing 62, failing 14, not run 5, historical records 27, the evidence-pin
check added to the failing list. The other 13 failing runs are the same in both copies (no other run is marked BAD).

## 4. Self-check

The Z1 diff (`git show HEAD`, into a scratchpad file) was re-read in full against `docs/rules/self_check.md`, the
principles, the conventions and the gate policy. Z1 lands the Cowork side's text unchanged (each blob equal to the
dispatch's value), so its content is the Cowork side's; this run changed no file of its own except this report, and
committed no guard state. No violation found in what this run did. Every comparison in this report is an exact equality
of hashes, exit codes or printed text, with no sampling, so no uncertainty attaches (#24).

**Finding for the Cowork side (recorded, not fixed):**

1. **The evidence-pin membership check fails once the rulings log is in the tree.** At the start commit it passes and
   reads 341 ruling records; after Z1 it reports *"STALE vs the derivation: evidence_pin_membership.json does not
   re-derive"*. The base is the guard state committed at the start commit, not a run made by this session at that
   commit, so this run did not establish that nothing between that state's generation and the start commit moves the
   check; of the changes this run made, Z1 is the only one that reaches the tree. CONJECTURE, not checked: the new file `records/cowork/rulings/cowork_rulings_log.md` is counted as a
   root-level ruling record, which changes the derived membership against the committed
   `tools/audit/evidence_pin_membership.json`. The dispatch foresaw that a tool reading that folder may show the new
   file. The rulings log's header says the tool reads each entry's *Provenance:* paragraph and *"does not read a quoted
   block that stands below a heading"*; this run did not check that against the tool. Whether the membership itself
   changed (members, pins) or only the record count, and whether regenerating `evidence_pin_membership.json` is the
   right response, is for the Cowork side; this run regenerated nothing.
2. **Model.** The dispatch and the handover name Sonnet for this run; it ran on `claude-opus-5-5`. Recorded as a fact
   of the run's conditions (declared, per #18 and #24); no act depended on the model.
