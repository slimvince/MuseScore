# CC report — the gathered specification edits of 2026-12-14, second run

> Written 2026-12-14 by Claude Code (`claude-sonnet-5-5`) for the Cowork side, carrying out
> `records/cc/instructions/cc_instruction_gathered_specification_fixes_second_run_2026_12_14.md`. Documentation only: no
> code, test, golden, register, open-items status or tool was changed. The dispatch was read first, alone, and pinned at
> blob `820d142cb7a25cef5fa1c00cc0ff48ab47964ca2` (`git hash-object -w`; the dispatch gives no expected value).

## 1. Result in short

- Z1 `f978eba6f8` (the Cowork side's five files) and Z2 `7714418649` (the 29 edits) landed and are pushed. Both
  `.git/refs/heads/master` and `.git/refs/remotes/origin/master` were read with the Read tool after each push and held the
  new commit each time.
- The evidence-pin check exited 0, so Z1b was not made. The applier gave every expected result.
- **Act 3 did not equal act 0.** One run differs, `tools/audit/gen_derivation_boot_pack.py --check`, in its stdout only; it
  passes in both copies. Under act 3 step 3 the end-run state was therefore not committed: `guard_state.json` was restored
  and no Z3 exists. Details in §5. No check passed at the start and failed at the end, so the run's first-line STOP does not
  apply.

## 2. First checks (each read at its object, with the command)

| Check | Command | Result |
|---|---|---|
| Start time | `date -Iseconds` | 2026-12-14T21:56:27+01:00 |
| Tip | Read tool on `.git/HEAD`, `.git/refs/heads/master`, `.git/refs/remotes/origin/master` | `ref: refs/heads/master`; both refs `2a059a730b8d31e21703e0a0407dddeccec5dc6f` |
| Size caps | `python tools/audit/size_cap_check.py` | exit 0, `SIZE CAPS: PASS` (CLAUDE.md 175 of 200 lines; progress.md 6259 of 10000 bytes) |
| Upstream push | `python tools/audit/upstream_push_disabled_check.py` | exit 0, `DISABLED` |
| STATUS.md | `git rev-parse` of the start commit and `git hash-object` | same blob; size 12041 plus 0 lines ending in a carriage return (Grep count) = 12041 |
| DECISIONS.md | same | same blob; size 121681 plus 772 = 122453 |
| nongating_apparatus_rows.json | same | same blob; size 175758 plus 2651 = 178409 |

The three session-start sums all held, so none of the three files was read. This route does not read modification times.

Working tree: `python tools/audit/changed_paths.py` listed 407 records. Every blob in the dispatch's two tables was printed by
`git hash-object` as the table shows (the five Cowork-side paths, the three target files, `guard_state.json`,
`evidence_pin_membership.json`, `apply_edit_list.py`), the three target files and the guard file were not listed as changed,
and `claude_md_finer_archive.json` stood at `1df4f20771b6782cbb965c293db4d445bc7ec892`. No untracked file under
`records/cowork/`, `records/cc/reports/`, `ratification_surfaces/` or `reading_pass/` fell outside the table. No STOP class
applied.

## 3. Act 0, the guard run at the start

`python tools/audit/gen_guard_state.py` exited 0. The summary read in `tools/audit/guard_state.json` with the Grep tool:
run 76, passing 63, failing 13. The result was copied out with `git hash-object -w` and `git cat-file -p`; its blob is
**the start-run blob**, `e8b05d8fd852ecf65f28621482c20e7345359a0d`, which is the committed blob. The comparison script
(`git hash-object` gave the expected `ee0d0089cc41b0085657d42c91c9d65b3c664eff`) printed
`runs 76 -> 76 summary 76 63 13 27 differences 0`. `guard_state.json` was restored by rule 6; it has no line ending in a
carriage return (Grep count 0) and `changed_paths.py` does not list it. `changed_paths_establishment.json` was not listed
as modified.

## 4. Acts 1 and 2, the commits

| Commit | Subject | `git show --stat` |
|---|---|---|
| Z1 `f978eba6f8a37c53be503d525091418f897bdd05` | `record: the Cowork side's files of the gathered specification edits' second run: …` | 5 files: 3 modified (rulings log 157 changed lines, standing file 48, progress file 93), 2 added (the dispatch 261 lines, the second list 681 lines); 1174 insertions, 66 deletions |
| Z2 `77144186492d59404f87e8a38a2348122fc35043` | the list's H7 subject, verbatim | 3 files modified: `FRAMEWORK.md` 38, the L2 specification 7, the measurement-design specification 64 changed lines; 58 insertions, 51 deletions |

`changed_paths.py --staged` listed exactly the five paths before Z1 and exactly the three files before Z2.

**Evidence-pin check** (`gen_evidence_pin_membership.py --check`, run after Z1): exit 0; first line
`the evidence pin's class membership re-derives`; members 8, pinned 6, UNRESOLVED 0. Step 3 was skipped; Z1b does not exist.

**Applier** (`python -I tools/audit/stretch_verify/apply_edit_list.py <list> . <report.json>`): exit 0; last line
`outcome applied`; the line before it `checks C1=True C2=True C3=True C4=True`; 29 edit lines numbered 1 to 29, each with
`occurrences 1`, at lines 3493, 3507, 3516, 393, 614, 1309, 1322, 1576, 1722, 985, 990, 3480, 3500, 3519, 207, 3906, 4153,
4270, 4281, 4306, 4310, 4323, 4337, 4591, 4687, 5458, 56, 3409, 3224, in that order, as the dispatch predicts. File lines
(after: blob, bytes, line feeds): measurement-design `fc48147d97a7c53332d967cbb79b8a15da55247e` 709815 6792; `FRAMEWORK.md`
`76a468411dae40702db19790e0fdb21432c4a3b8` 207797 2630; L2 `0040d3818771c6a4b7072fd82482aa716b2fe13a` 260485 2778. The
report JSON's `combined` field is empty. `git hash-object` on each of the three files printed the same three blobs.

## 5. Act 3, the guard run at the end

`gen_guard_state.py` exited 0 (end-run blob `70651d4f74349f27cbf90d8ed8fe8a065a93d39a`, not the committed blob). The comparison
script exited 1 with one line and its summary:

    DIFF ('run differs', ('tools/audit/gen_derivation_boot_pack.py', ('--check',)), ['stdout'])
    runs 76 -> 76 summary 76 63 13 27 differences 1

Per step 4, `guard_state.json` was restored by rule 6 and nothing was committed. The differing run, read in both copies at
its lines 1227 to 1270:

- **Tool and arguments:** `tools/audit/gen_derivation_boot_pack.py --check`. **Start copy:** exit 0, PASS. **End copy:**
  exit 0, PASS. `stderr` is empty in both. The `what_it_checks` text is identical.
- **What differs, in full:** three stdout lines, each reading `<subject>/07_the_charter_the_layers_and_the_decisions.md: the
  directory holds N characters; today's sources would render M`. N is unchanged (29031 for `l0-l1`, 33067 for `l2`, 36208 for
  `l3`). M is **64255 in the start copy and 64562 in the end copy** in all three lines, a difference of 307 characters. Every
  other stdout line is equal, including the last line `the derivation boot pack re-derives` and the `FROZEN` lines. The
  line `FROZEN SOURCES: 20 of 39 frozen pack file(s) would render at a different length …` is equal in both.
- **Reading, not a check:** the dispatch's section 0 says the charter member renders §5 and §9 of `FRAMEWORK.md`, and Z2's
  edits 4 to 7 fall in those sections; the 307-character move is of that kind. I did not render the pack to confirm this.
- **The retirement-caller check:** `gen_retirement_caller_check.py --check` did not differ between the copies, so the
  drive-letter case of its stderr does not arise.

The dispatch's prediction was that act 3 would equal act 0 apart from that retirement-caller stderr. It did not, in one
line family, for a reason that sits in the check's informational (`NOT COMPARED; sets no exit code`) output. The dispatch
says the check "has stayed passing" through earlier `FRAMEWORK.md` edits; it did again.

Number of paths left changed at the end (`changed_paths.py`): 402 records, of which 1 is modified
(`tools/audit/claude_md_finer_archive.json`, untouched) and 401 are untracked (the listed-not-landed class of the
dispatch); the start had 407.

## 6. Self-check of Z2's diff

I read `git diff -U0` of the parent against Z2 for each file (into the session scratchpad), and read `docs/rules/self_check.md`,
`docs/rules/conventions.md` and `DEFECT_TYPES.md` whole.

1. **Guiding principles touched.** Only #10 (documentation in step with its sources) and #12 (the second list's `(was: …)`
   and "before the second gathered list" wordings keep what the old text said where a reader needs it). No code, no
   baseline, no analysis change; #8, #14 to #16 and #20 do not arise. Edit 10 and 11 change a record of what DP-P once said
   into a dated statement, which keeps the history (#12).
2. **Conventions.** American English: the one spelling the diff changes is *optimise* to *optimize* (FRAMEWORK.md, DP-O),
   which conforms. No new self-invented label: *mean log mass* replaces *log score* and is defined at its row (edit 15 and the
   M-S55 (e) paragraph, which adds that published practice calls the form the average log-probability). It removes the
   bare non-musical *score* the conventions list as a known collision. Music-theory words are used in their musical sense:
   *degree*, *applied target*, *key*, *deceptive*, *n-hat* (1̂, 3̂ replacing `^1`, `^3`). The Applied-chord edit's *temporary
   key* is the tonality sense. No bare non-musical use of *note, root, mode, register, part, rest* appears in the added text.
3. **Every number cited to its object.** The numbers I report here were read in this session with the command named in each
   section. For the edits' own figures (11.3 against 17.2; 12.2 against 19.6; 39.43%) I read them in the diff, which carries
   the list's wording; I did not check them against Och's paper, which is the list's own premise and outside this run.
   `FRAMEWORK.md`'s DP-P stands at lines 1320 (heading) and 1323 to 1324 (the figure), read with the Grep tool; the
   measurement-design text's "lines 1320 to 1324" matches. The L3 specification line numbers the edits write (796 to 805,
   1720 to 1722, 859) I did **not** check against the L3 specification; they come from the list.
4. **File-tools rule.** Working-tree files were read with Read and Grep. Shell was used for git object queries, the named
   tools, hashing and `git diff` between two named commits. Two attempts at `git diff` through a shell variable holding the
   hash were refused by the repository's hook; the same diffs then ran with the hashes written out.
5. **Uncertainty.** Every comparison in this run is an exact equality of blobs, sizes, counts or text. No sampled figure is
   reported, so no interval applies.

**Findings for the Cowork side (recorded, not fixed):**

- (a) The `gen_derivation_boot_pack.py --check` stdout carries rendered-length figures for the frozen pack files. It moved
  with Z2, so the guard state's committed copy now differs from the live run in that one place. `guard_state.json` was
  deliberately not committed by this run; the Cowork side decides whether to commit a refreshed state.
- (b) Edit 10's "DP-P now stands at lines 1320 to 1324" is a line coordinate that will drift with the next edit above it
  (the defect type DT-12, stale anchor). It is a history-bearing sentence, so it is not wrong today.
- (c) The Z1 `--stat` shows the standing file and the progress file with both insertions and deletions; those files were
  landed as they stand and not edited, per the dispatch.

## 7. What was not done

No tool's writing form ran except the guard runner and the applier. `CLAUDE.md`, `docs/rules/conventions.md`, the decisions
register's anchors and every other artifact were left alone. `guard_state.json` stands at the committed content; the
scratch files this run created are under the session scratchpad, and nothing under `scratch_artifacts/` was staged.
