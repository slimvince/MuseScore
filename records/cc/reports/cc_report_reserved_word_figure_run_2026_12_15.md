# CC report — the *figure* edit list's run, 2026-12-15

> Written 2026-12-15 by Claude Code (`claude-sonnet-5-5`) carrying out
> `records/cc/instructions/cc_instruction_reserved_word_figure_run_2026_12_15.md`. Every value below was read at its
> object in this session with the command named; none is copied from the instruction.
> Written for: the Cowork side that reads this run's outcome.

**Outcome: the run went through acts 0 to 3 with no stop.** Every expected result appeared. Four commits landed
(Z1, Z2, Z2b, Z3); Z1b did not (the evidence pin did not move).

## 1. First checks

| Check | Command | Value read |
|---|---|---|
| Start time | `date -Iseconds` | 2026-12-15T15:55:43+01:00 |
| Branch | Read of `.git/HEAD` | `ref: refs/heads/master` |
| Tip, local and remote | Read of both ref files | both `70537e52715a3f0f95234c34bebb8a503518c493` |
| Pin of the instruction | `git hash-object -w` on it | `8a773e63811918b6cd23fc203e64e6a5ce9ad0de` (read once, first tool call, alone) |
| Size caps | `size_cap_check.py` | exit 0, `SIZE CAPS: PASS` (CLAUDE.md 175 lines, progress file 8304 bytes) |
| Upstream push | `upstream_push_disabled_check.py` | exit 0, `DISABLED` |
| Session-start values | `git rev-parse 70537e5271:<path>` equal to `git hash-object <path>`; `git cat-file -s`; Grep count of `\r$` | STATUS.md 12041 + 0 = 12041; DECISIONS.md 121681 + 772 = 122453; nongating rows 175758 + 2651 = 178409. All three equal the list's H3 values, so none was read. Modification times were not read. |
| Working tree | `changed_paths.py` into a file, then `git hash-object` on each of the 17 table paths and on the pin | All 17 blobs equal the table; the second table's 17 paths each equal at the start commit and on disk and none is listed; the finer archive file is at `1df4f20771b6782cbb965c293db4d445bc7ec892`. No path of the STOP class. |

Untracked paths left at the end: **411** (`changed_paths.py` reports 412 records at the end; one is the modified finer
archive file, which is never staged). None is under `records/cowork/`, `records/cc/reports/` other than this report,
`ratification_surfaces/` or `reading_pass/`. The listed-not-landed files and the `-1.md` file were not touched.

## 2. Act 0 — the guard run at the start

- `gen_guard_state.py` exit 0. Blob of the start run: `70651d4f74349f27cbf90d8ed8fe8a065a93d39a`. Summary read in the copy: 76 runs, 63 passing, 13 failing (the fourth summary number, historical records, is 27).
- `guard_state.json` restored by rule 6 (no line ends in a carriage return; not listed by `changed_paths.py`). `changed_paths_establishment.json` was not listed as modified.
- Comparison of the start run with the committed state (`cmp_guard.py`): exit 1, one difference, `tools/audit/gen_derivation_boot_pack.py --check`, stdout only. This is the lag the progress file records.

## 3. Commits

| Commit | Hash | `git show --stat` |
|---|---|---|
| Z1 (record, 18 paths) | `b8d63f78acf28fbcdd31dd1769cdcabdb891a577` | 18 files changed, 7574 insertions, 50 deletions; 3 modified (rulings log, standing file, progress file), 15 added |
| Z2 (spec, ten files) | `04e9859acde0ff70e471d4b8381046be3fbb3a89` | 10 files changed, 187 insertions, 187 deletions |
| Z2b (document set and period split) | `b646ca44bc3904dc6cf7c5cc89b77158d5030f32` | 2 files changed, 4 insertions, 4 deletions |
| Z3 (guard state) | `8429246182e8fda2874204bc4d37a54fd81f6635` | `tools/audit/guard_state.json` alone, 15 insertions, 10 deletions |

Each push was verified by reading `.git/refs/heads/master` and `.git/refs/remotes/origin/master` with the Read tool:
both held the new commit each time.

## 4. Act 1 — the evidence pin

`gen_evidence_pin_membership.py --check`: exit 0; first line `the evidence pin's class membership re-derives`
(7 generated ratification documents, 342 ruling records read, members 8 with 6 pinned and 0 UNRESOLVED). So step 3
was skipped and **Z1b did not land**.

## 5. Act 2

**H8 (`CLAUDE.md` with line feeds only).** Before: `7fb07b863de56faf2340a0d2a6c74239d5fa77d0 13354 175 CR`.
`lf_only.py` printed `removed 175 carriage returns`, exit 0. After: `8d7d00d4930de7762113200ff03674d38f11942e 13179 175 noCR`;
`git hash-object CLAUDE.md` printed the same blob. `CLAUDE.md` **is** listed by `changed_paths.py` afterwards (` M`); the
instruction gave no expected value.

**The applier.** Exit 0; last line `outcome applied`; the line before `checks C1=True C2=True C3=True C4=True`; ten file
lines. After-blob, bytes, line feeds read in `apply_out.txt`, and `git hash-object` on each file printed the same blob:

| File | After |
|---|---|
| `CLAUDE.md` | `01c0d5bc0a79ed2c9c98f60c7c734da2e4539c8b` 13183 175 |
| `ARCHITECTURE.md` | `9a0db7bbee21e6daa91bb7661b6a230c59a276af` 533169 8266 |
| `docs/rules/gate_and_preset_policy.md` | `56737d5ff998eb71563551cae948f6dd62584b06` 47957 529 |
| `docs/rules/guiding_principles.md` | `5e4506ac1f038ffe08f7a56c1c6395daaca5abc2` 25654 287 |
| `FRAMEWORK.md` | `f5d7f5bbd690223a5aa4c6c008e1dbed9bf6ca68` 207791 2630 |
| L0/L1 specification | `6a36d8a8869e91a8891b799b06c5cb6cbb336f92` 151085 1818 |
| L2 specification | `6687e7115ff4ab587586404e54bdb86287b0852e` 260480 2778 |
| L3 specification | `782e8290aad600ca5d726b44c7c515703659f0e0` 286463 2500 |
| voice-leading axis specification | `73afcd8cfdb9cac0527cf04e1e1e6a3b5f48dbf3` 200399 1592 |
| measurement design specification | `d47c4f2c929f9b7676478fc27007a9a00e2d92e8` 709923 6792 |

`cmp_apply.py`: exit 0, `headings 189 edit lines 189 mismatches 0`. The `combined` field of `apply_report.json` is `[]`.

**Step 5, the document set.** `--check` before: exit 1, first line `STALE: specification_document_set.json does not
re-derive`. Write: exit 0, `wrote tools\audit\specification_document_set.json`. `--check` after: exit 0, four lines exactly
as predicted (targets named 71; namings 202; admitted 25; members 26; with no file 0; seed misses 5 of 25). Blob
`7a14264a859eb5f4e67c48d2dda3e24e3846daeb`. Its diff against the old blob: 3 insertions, 3 deletions, three `line_text`
fields: two hold `ARCHITECTURE.md`'s version line, one holds *"subset; the values live in the committed evidence"*.

**Step 5, the period split.** `--check` before: exit 1, first line `FAIL: re-derivation differs from the committed
artifact: ...`. Write: exit 0, `wrote ...`. `--check` after: exit 0, `OK: the period split re-derives byte-identically.`
Blob `dbf90012da8a800b961effb70fc8142a994c62b6`. Its diff: one line removed and one added, both `"sha256"` under the
entry whose artifact is `tools/audit/specification_document_set.json`; the added value is
`604067af60bdffaee4a4fdbbdf8cc851dbdf83b4a95b9054ddb6e10f14ddafe9`.

## 6. Act 3 — the guard run at the end

- `gen_guard_state.py` exit 0. End-run blob `56c9c5706d79a4ae3bc5cf21ffff0595d07b3048`.
- `cmp_guard.py` start against end: exit 1, exactly the two predicted lines, in order (`gen_derivation_boot_pack.py --check`, then `decisions/gen_cluster_dispositions.py --verify`, both stdout only), and the last line `runs 76 -> 76 summary 76 63 13 27 differences 2`, whose summary numbers equal act 0's.
- `cmp_predicted.py`: exit 0, `predicted runs 2 mismatches 0`.
- So `guard_state.json` **was committed** (Z3). No check that passed at the start failed at the end.

## 7. One departure from the instruction's wording

Act 2 step 5 says to read the two artifacts' diffs with `git diff -- <path>` and `git diff --stat -- <path>` on the
working tree. The repository's shell hook refused that form (working-tree `git diff` is not an object query). I got
the same content by writing each file's blob with `git hash-object -w` and running `git diff <old blob> <new blob>`
(an object query), which gave the 3 and 3 and the 1 and 1 line counts above. Nothing else was changed to do so. One
earlier command, which put a `grep` on a scratchpad path inside it, was also refused before it ran; I re-ran its
`changed_paths.py` part alone and read the result with the Grep tool.

## 8. Findings, recorded for the Cowork side and not fixed

1. **Principle #17 (f) now reads differently in two homes.** `CLAUDE.md` (diff line 68) says *"values enter docs only via generated artifacts"*; `docs/rules/guiding_principles.md` (diff line 98) says *"measured values enter docs only via generated artifacts"*. The edit list gave each its own ruled wording, and both are conformant with the ruling as applied; but the core file says its text is a pointer to the full file, and the two sentences are no longer word for word the same. Whether the core should carry *measured* is a decision for the Cowork side.
2. **A historical changelog line was edited.** `ARCHITECTURE.md` line 8264, the document-version line, holds the history of versions 2.4 to 3.34; its three occurrences of *figure* became *value* (edits 19 to 21, each `occurrences 1`). This follows the list, and the list's wording is unchanged by me; I record it because that line quotes the old wordings of earlier versions, so the history now reads in the new vocabulary.
3. **The register quotes** D-180, D-182, D-183, D-187 and D-607 moved off their homes, as the instruction predicted (the standing file's Owed item 20). `cmp_predicted.py` held exactly those lines, so nothing beyond the prediction occurred.
4. **Two citations were brought to where their items stand** (measurement design specification, edits at its lines 4612 and 4618 to 4620: *lines 1833 to 1836* became *lines 1753 to 1757*, and *lines 1951 to 1953* became *lines 1871 to 1875*). I did not re-check those line numbers against the document; the list rules them and the applier located each edit once.

## 9. The self-check

I read the diff of every one of the ten files of Z2 (`git diff -U0 <parent> <commit> -- <file>`, into scratchpad files
`diff_1.txt` to `diff_10.txt`, read in full with the Read tool), then `docs/rules/self_check.md`,
`docs/rules/conventions.md` and `DEFECT_TYPES.md` whole.

1. **Guiding principles touched and conformance.** #12 (no information loss): each edit replaces one word or phrase by its ruled wording; no row, quote or number was removed; the diff shows no deletion without a same-line replacement. #17 (f) and #24: only the word *figure* changes where it named a number; every number in the diffs is unchanged. #14: one revertible commit (Z2) per behavior change, the two regeneration commits and the guard state each their own. #15: results were verified at the git objects and at the artifacts, not by assertion (blob of each file, `--stat`, the comparison scripts). #16 and #19: the start and end guard runs were compared by a script whose hash was checked before use. The run decides no algorithm and changes no code, test, golden, register or tool.
2. **Conventions.** American English is kept (*analyzer*, *behavior*). No new label or abbreviation was written: this report uses the repository's own names (*the document set*, *the period split*, *guard state*). Music-theory words are used only in their musical sense; the non-musical senses of *figure*, *score*, *key*, *note* and *register* are the very ones the edits and this report qualify (*measured value*, *candidate score*, *the open-items register*), and this report's own uses of *key axis* and *key* are the musical key.
3. **Every number cited to its object.** Each number in sections 1 to 6 was read in this session at the command named in its row; none is copied from the instruction.
4. **The file-tools rule.** Working-tree files were read with Read and Grep; the shell was used for git object queries, the named tools and hash checks. The two refused commands are described in section 7.
5. **Uncertainty (#24).** Every comparison here is an exact equality of a blob, a count or a script's output, so no sampling noise applies; the one non-equality (the two predicted guard differences) matched its prediction line for line.

Self-check outcome: no violation found in the ten diffs; four findings recorded above for the Cowork side, none an
open-items row of this run.
