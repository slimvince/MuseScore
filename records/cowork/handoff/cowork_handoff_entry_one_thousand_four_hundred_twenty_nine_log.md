# Log of the sitting whose handoff entry is 1429 — 2026-12-02

Kept beside the entry; not read by default (the standing file §1 item 2).

## The user's words, verbatim, in order

- 22:53 — the opening line given in entry 1428 §4, unchanged, followed by *"Here is CC:"* and Claude Code's closing
  message from the applier run (from *"The edit list is applied and pushed"* to *"Nothing else was done."*). The
  landing run's closing message was not pasted.

## Files staged

Entry 1428 and its log; `records/cowork/handoff/cowork_rules_and_plan_in_force.md`; entry 1421 §3 (searched);
`cowork_research_placement_procedure_2026_12_02.md`; `records/cc/instructions/cc_instruction_landing_run_2026_11_30.md`;
`records/cc/instructions/cc_instruction_applier_run_lighter_2026_11_30.md`;
`records/cc/reports/cc_report_landing_run_18d87997ce.md`;
`records/cc/reports/cc_report_applier_run_edit_list_admission_statement_2026_12_02.md`;
`records/cowork/edit_lists/edit_list_admission_statement_2026_12_02.md`; the other 39 paths the seven commits touch (for
the disk comparison); `tools/audit/stretch_verify/gitobj.py` and `blobout.py`; `.git/HEAD`, `.git/refs/heads/master`,
`.git/refs/remotes/origin/master`; the loose objects of the seven commits, of `ac7d32ee4f`, of their trees down to each
changed path, and of the two `guard_state.json` blobs. Folder listings: the repository's top folder, `tools/audit/`,
`records/cowork/handoff/`, `records/cc/reports/`.

## Shell use declared

Container only, on staged copies: read-only searches (`grep`, `sed -n`, `cat`, `sha1sum`, `wc`, `ls`); `cp` into the
container; `gitobj.py` and `blobout.py` with `python3 -I`; `python3 -I` scripts written in the container that read staged
copies (a tree walker importing `gitobj.py`, a blob hasher, a reader of the two guard summaries); no device shell.

## Files landed, each proved by staging back and comparing

| Path | Bytes | SHA-1 |
|---|---|---|
| `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | 44,121 | `b6451245bcfbe9486dc0db4741a408493aeee995` |
| `records/cowork/handoff/cowork_handoff_entry_one_thousand_four_hundred_twenty_nine.md` | 9,014 | `3ebc8d914b1e9d7531de810d2823e1f995f59eaf` |

The entry's first commit landed an earlier copy (8,812 bytes, from before its last edit); it was committed again from a
fresh container filename, guarded by the new modification time, and the staged-back copy then matched (the standing
file §2 item 15).
