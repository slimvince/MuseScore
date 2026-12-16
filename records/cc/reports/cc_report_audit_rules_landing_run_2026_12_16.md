# Report — the audit rules landing run, 2026-12-16

Run by Claude Code on `claude-sonnet-5-5`, from `records/cc/instructions/cc_instruction_audit_rules_landing_run_2026_12_16.md`.
Start time 2026-12-16T13:20:59+01:00. Python 3.14.3 (MSC v.1944 64 bit). **No stop occurred.**

## 1. The first checks

| Check | Command and result |
|---|---|
| 0, banner | records a check by a fresh reader and lists the changes made after it |
| 3, tip | `.git/HEAD` read `ref: refs/heads/master`; local and remote refs both read `8448d7d714fc689ff810f8ea1862d6492d0da672` |
| 4, pins | `git hash-object -w` on this instruction file gave `934046bb1495ed6f99ed49348280eebc1588b595`; on the edit list `91bfeb10c8f18cb1545bf5209e63a96ec1e1f832` (as expected) |
| 5 | `size_cap_check.py` exit 0 (PASS); `upstream_push_disabled_check.py` exit 0 (DISABLED) |
| 6, STATUS.md | blob `ff151de4e3…` at the start commit and on disk; size 12041 plus 0 carriage-return lines = 12041 |
| 6, DECISIONS.md | blob `f12b0e2d20…` both; 121681 + 772 = 122453 |
| 6, nongating_apparatus_rows.json | blob `027987421d…` both; 176093 + 2659 = 178752 |
| 7 | every blob of both tables matched; carriage-return count 0 for `PHASE_CONSTRAINTS_AND_STOP_RULES.md` and for the edit list; the modified and untracked rows were as the table gives, no STOP-class path |

## 2. Act 0 — the guard run at the start

`gen_guard_state.py` exit 0 (it ran past 600000 ms and the shell moved it to the background; it was let finish).
Start-run blob `7f520974fb0a98e9a114ea143fd82ad224be352c`. `guard_state.json` restored by rule 6; no carriage return in it; not listed by `changed_paths.py`.
Summary: **run 76, passing 63, failing 13.** R-9's condition: `gen_status_batch_bound.py --check` and `gen_evidence_pin_membership.py --check` both `"exit_code": 0`.

## 3. The commits

- **Z1** `75673e6797632e3fc54530d1e928beace6383dbd`: 15 files changed, 1297 insertions, 38 deletions; 12 `create mode` lines (the three modified files are the progress file, the standing file and the rulings log). Pushed and verified.
- **Z2** `82ed4b59d44d54c018fa1ac91b43d7ad0587308b`: `PHASE_CONSTRAINTS_AND_STOP_RULES.md` alone, 66 insertions, 14 deletions. Pushed and verified.
- Z1b: not needed. Z3: not needed.

## 4. The evidence-pin check (act 1)

`gen_evidence_pin_membership.py --check` exit 0; first line `the evidence pin's class membership re-derives`; members 8, pinned 6, unresolved 0.

## 5. Act 2 — the applier

Both outputs (copy and working tree) were identical: 14 edits, each `occurrences 1`, at lines 95, 147, 149, 152, 156, 161, 162, 163, 164, 168, 171, 185, 188, 208; `checks C1=True C2=True C3=True C4=True`; `outcome applied`; one file; before `6bc08ed1f58399a4b9e4235a7da4c6c526bf2dfb` (11550 bytes, 173 LF), after `0e301ee08d83546f5c913c422c83b841c2348009` (17031 bytes, 225 LF). Both exit 0. The copy's blob and the working tree's blob after the application were both `0e301ee08d…`. No `.apply_edit_list.tmp` path was listed. After the application `changed_paths.py` listed `PHASE_CONSTRAINTS_AND_STOP_RULES.md` as the one modified path beside `claude_md_finer_archive.json`.

The diff (read whole; its command used Z1's hash because the hook refuses `git diff HEAD`, and Z1 was HEAD):
- **Added:** a new section "2.2 The AUDIT phase — five rules of how the audit is run" (about 49 lines): rule 1, a dispatch does not leak what its pass withholds (from DT-20); rule 2, a row's layer is taken only from a tag checked at the code (DT-21); rule 3, an enumeration is complete only over the whole tree it answers for (DT-26, a stop rule); rule 4, a group named for a cause is not a division by cause (C31 half (a)); rule 5, a predicted benefit is graded against its whole prediction (C40 method half); then the "ruled at the same time, not written as rules" paragraph and the two ruling records, each quoted *"as recommended"*.
- **Changed in §3:** the heading becomes "PENDING — routed here; P-1 to P-3 answered (§2.2), P-4 not ruled"; the proposal paragraph, the standing-record paragraph (a note that it predates §2.2), the P-1, P-2, P-3 and P-4 status cells, the DT-20/DT-26 note, the P-4 distinction heading, and the closing statements ("§2's entries", "lands no pending item (P-4 is the one left)"); one sentence added about the second ratification recorded not in `DECISIONS.md`.
- **Removed:** the replaced wordings of those lines (14 deletions in all); nothing else.

## 6. Act 3 — what the application makes stale

`gen_guard_state.py` exit 0 (again in the background); blob `7f520974fb…`; restored. `cmp_guard.py` of act 0 against this run: `runs 76 -> 76 summary 76 63 13 27 differences 0`. **No guard newly failing; nothing regenerated; no Z3.**

## 7. Act 4 — the guard run at the end

`gen_guard_state.py` exit 0; end-run blob `7f520974fb0a98e9a114ea143fd82ad224be352c`, equal to the start-run blob; restored. `cmp_guard.py` act 0 against act 4: `runs 76 -> 76 summary 76 63 13 27 differences 0`. **Act 4 equals act 0**; no check that passed in act 0 fails.

## 8. The tree at the end

`changed_paths.py` lists 414 paths: one tracked modification (`tools/audit/claude_md_finer_archive.json`, unstaged and unchanged) and 413 untracked paths left (the start run had 417 untracked; the difference is the files Z1 landed, less none added).
For the next Cowork sitting: `git diff --stat 8448d7d714 82ed4b59d4 -- STATUS.md DECISIONS.md tools/audit/nongating_apparatus_rows.json` printed nothing.

## 9. The self-check

Read in full this session: `docs/rules/self_check.md`, `docs/rules/conventions.md`, `DEFECT_TYPES.md`; the diff of `PHASE_CONSTRAINTS_AND_STOP_RULES.md` re-read from the file on disk.

1. **Guiding principles.** #6 (one path per concern): each rule cites its origin row and states the body once; the pending table points to §2.2 and does not copy it. #12 (no information loss): the replaced §3 wordings are in Z1's tree and git, and the table keeps its rows. #14: one revertible commit, subject stating the ruling. #10 and #11: the specification text changed; no code, test or golden did. No violation found.
2. **Conventions.** American English: none of the added words is a British spelling (read line by line). No self-invented labels: the terms used (pass, row, tag, stop rule, withholding script) already carry their names in the repository. Music-theory words: "register" occurs only in the existing phrase for the decisions register; "scope", "pass", "tag" and "row" are non-musical, not in the reserved inventory, and used with qualification. "Instrument" does not occur in the added text.
3. **Numbers.** Every number above was read in this session at its object with the command named: blobs by `git hash-object` / `git rev-parse`, sizes by `git cat-file -s`, counts by the Grep tool, guard counts from `guard_s.json`, `cmp_3.txt` and `cmp_e.txt`.
4. **File-tools rule.** Working-tree files were read with Read and Grep; `git add`, `git commit`, `git push`, git object queries and the named tools were the only shell uses. The hook refused two commands (a `grep` aimed at a scratchpad copy and a `git diff HEAD`), each before it ran; both were redone in a permitted form.
5. **Uncertainty (#24).** All three guard comparisons are exact comparisons of deterministic outputs; no sampled quantity enters. The identical blob across the three runs shows the guards' output did not move at the object; it does not show that the guards read §2.2 at all (the instruction's reading was that none does).

**One finding, recorded for the Cowork side, not fixed:** in the added §2.2, rule 2's sentence at the second line of its body runs past the file's usual wrap width (its text is joined on one long line: "…joins the portion; a row in the portion whose tag names the…"). It is a formatting irregularity inside the edit list's new text; it changes no meaning. No `OPEN_ITEMS.md` row was written, because the run's authority does not reach that file.

## 10. What did not happen

No analysis code, test, golden, tool, corpus or specification was changed. The withholding script was not run. `tools/audit/specaudit/` was not touched. Nothing was ratified.
