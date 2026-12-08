# CC report — documentation-only fixes, part 2, 2026-12-08

> Written 2026-12-08 by Claude Code, model `claude-opus-5-5`, under
> `records/cc/instructions/cc_instruction_documentation_fixes_part2_2026_12_08.md` (pinned at blob
> `8bb030eca9f6a5ebece210fa3123f4dbced124a2`, the value `git hash-object -w` printed at first check 4). Started
> 2026-12-08T21:52:00+01:00 (`date -Iseconds`). **Outcome: no stop. Commits Z1, Z2 and Z3 landed and were pushed;
> this report is the fourth commit.**

## 1. First checks

- The instruction file was the first tool call, read alone. The three rule sections it names (§1 of the first, fourth
  and fifth stage-1 repair dispatches) were read with the Read tool before act 1.
- `.git/HEAD` read `ref: refs/heads/master`; `.git/refs/heads/master` and `.git/refs/remotes/origin/master` both read
  `d947e06242dd8db113e2f4bca3f95c5ff24565a4`, the start commit.
- `changed_paths.py` (scratchpad file `paths_start.txt`): tracked modifications `records/cowork/progress.md`,
  `records/cowork/handoff/cowork_rules_and_plan_in_force.md` and the permitted archive file
  `tools/audit/claude_md_finer_archive.json`, nothing else; **401** records, as expected.
- `git hash-object`, each in its own call:

  | Path | Printed | Expected |
  |---|---|---|
  | `records/cowork/progress.md` | `b92c2dc0fe264418ce0dbc348c46894c55ab9b10` | no expected value |
  | `records/cowork/handoff/cowork_rules_and_plan_in_force.md` | `cdf524f80ca9f123ac59fec0cf9d5ec1d4bdba4c` | equal |
  | the edit list | `be15e332a6ec3f35f50966e3bf6df78896779c42` | equal |
  | `tools/audit/guard_state.json` | `2e2b55c6931bdbace50c70b741d0b95440969457` | equal |
  | `FRAMEWORK.md` | `9089d886297d0030480ef2be978b7a787181f760` | equal ("before") |
  | `cowork_derived_specification_l0_l1_2026_09_03.md` | `268fd2c7d7d1e00adf9fe011eb24e9bc4d3df3b6` | equal ("before") |
  | `cowork_derived_specification_l2_2026_10_10.md` | `56f161221107d366c90d2e4cea8b39e92b205658` | equal ("before") |
  | `tools/audit/claude_md_finer_archive.json` (working tree; `git rev-parse HEAD:` gave the same) | `1df4f20771b6782cbb965c293db4d445bc7ec892` | equal |

## 2. The commits

**Z1** `480050bf18930bd17a31b017a3da4a94e4f7c17e` — `record: progress.md, the standing file and the
documentation-fixes part-2 dispatch of 2026-12-08, with its edit list`. `changed_paths.py --staged`: exactly the four
files (two `A`, two `M`). Pushed; both refs read the new commit. `git show --stat`:

```
 ...ruction_documentation_fixes_part2_2026_12_08.md | 151 +++++++++++++++++++++
 ...cumentation_fixes_part2_edit_list_2026_12_08.md | 139 +++++++++++++++++++
 .../handoff/cowork_rules_and_plan_in_force.md      |  28 ++--
 records/cowork/progress.md                         | 109 ++++++++-------
 4 files changed, 367 insertions(+), 60 deletions(-)
```

**Z2** `010ad220112727fa18a2951e7e0a8b52e560eac2` — `spec: documentation-only fixes of 2026-12-08, part 2 — the S-47
presence cue in FRAMEWORK, S-41's falsifier, the L2 banner's status, and three qualified reserved words`.
`changed_paths.py --staged`: exactly the three files. Pushed; both refs read the new commit. `git show --stat`:

```
 FRAMEWORK.md                                     |  8 ++++----
 cowork_derived_specification_l0_l1_2026_09_03.md |  8 ++++++--
 cowork_derived_specification_l2_2026_10_10.md    | 14 +++++++-------
 3 files changed, 17 insertions(+), 13 deletions(-)
```

**Z3** `53006df9c3357be891c3918221e87fdec9dec181` — `record: guard state after the documentation fixes of 2026-12-08,
part 2`. `changed_paths.py --staged`: exactly `tools/audit/guard_state.json`. Pushed; both refs read the new commit.
`git show --stat`:

```
 tools/audit/guard_state.json | 6 +++---
 1 file changed, 3 insertions(+), 3 deletions(-)
```

## 3. The applier's report (act 2)

`apply_edit_list.py` exited 0, outcome `applied`, checks C1, C2, C3 and C4 all true, 8 edits, none combined. Its
printed lines:

| Edit | File | Lines | Occurrences | At line |
|---|---|---|---|---|
| 1 | `FRAMEWORK.md` | 2 → 2 | 1 | 410 |
| 2 | `cowork_derived_specification_l0_l1_2026_09_03.md` | 2 → 6 | 1 | 1203 |
| 3 | `cowork_derived_specification_l2_2026_10_10.md` | 1 → 2 | 1 | 5 |
| 4 | `cowork_derived_specification_l2_2026_10_10.md` | 2 → 2 | 1 | 16 |
| 5 | `cowork_derived_specification_l2_2026_10_10.md` | 3 → 2 | 1 | 30 |
| 6 | `FRAMEWORK.md` | 1 → 1 | 1 | 675 |
| 7 | `FRAMEWORK.md` | 1 → 1 | 1 | 1036 |
| 8 | `cowork_derived_specification_l2_2026_10_10.md` | 1 → 1 | 1 | 1511 |

| File | Before | After |
|---|---|---|
| `FRAMEWORK.md` | `9089d886…` 202623 bytes, 2570 LF | `7e982cde5ce6e12184a7864521e7b8e964c6d3ac` 202710 bytes, 2570 LF |
| `cowork_derived_specification_l0_l1_2026_09_03.md` | `268fd2c7…` 149479 bytes, 1793 LF | `d5fb465418e0adf47965e23557365b2f101d8cee` 149808 bytes, 1797 LF |
| `cowork_derived_specification_l2_2026_10_10.md` | `56f16122…` 234303 bytes, 2515 LF | `699436cf14e377fc0c67b2721c54f1efc6fc038c` 234311 bytes, 2515 LF |

Every value equals the instruction's act 2 tables. `git hash-object`, each in its own call, printed the three "after"
blobs; the Grep tool counted 0 lines ending in a carriage return in each of the three files.

## 4. The trial guard run and the comparison (act 3)

- `cmp_df.py` was written with the Write tool from act 3 step 1 of
  `records/cc/instructions/cc_instruction_documentation_fixes_2026_12_08.md`; `git hash-object` printed
  `36ce30c4783c19078f3487013676aeefad0487fd`, as required.
- `guard_base.json` = `git cat-file -p 2e2b55c6…`, exit 0.
- `gen_guard_state.py` exited 0. The trial `guard_state.json` stored by `git hash-object -w` is blob
  **`423342ad157490363e75adae4a92797192a0ea2f`**, copied to `guard_t.json`. `guard_state.json` was then restored by
  rule 7 (`git cat-file -p HEAD:…`, exit 0; `git add`, exit 0); Grep counted 0 carriage-return line ends, and
  `changed_paths.py` no longer listed it.
- `cmp_df.py` exited 0. Its output:

  ```
  ALLOWED (('tools/audit/gen_derivation_boot_pack.py', ('--check',)), ['stdout'])
  runs 76 -> 76 summary 76 63 13 27 allowed 1 bad 0
  ```

- **The boot-pack stdout lines that differ** (Read tool on both copies, the `--check` run's `stdout` array, lines
  1250, 1254 and 1257 of each file; every other line of that array is identical):

  | Base (`2e2b55c6…`) | Trial (`423342ad…`) |
  |---|---|
  | `  - l0-l1/07_the_charter_the_layers_and_the_decisions.md: the directory holds 29031 characters; today's sources would render 62970` | `… would render 63053` |
  | `  - l2/07_the_charter_the_layers_and_the_decisions.md: the directory holds 33067 characters; today's sources would render 62970` | `… would render 63053` |
  | `  - l3/07_the_charter_the_layers_and_the_decisions.md: the directory holds 36208 characters; today's sources would render 62970` | `… would render 63053` |

  **This matches the prediction of the instruction's §0 item 3 exactly**: three lines, 62970 → 63053 (+83 characters),
  and the summary unchanged at `76 63 13 27`.

## 5. The end-state run (act 4)

After Z2, `gen_guard_state.py` exited 0 and `git hash-object tools/audit/guard_state.json` printed
**`423342ad157490363e75adae4a92797192a0ea2f`**, equal to the trial blob and different from `2e2b55c6…`, so Z3 was
committed. After Z3, `changed_paths.py` (scratchpad file `paths_end.txt`) lists one tracked modification, the permitted
archive file, and **397** records (the 401 of the start less the four files landed in Z1).

## 6. The self-check

The Z2 diff (`git diff HEAD~2 HEAD~1`, into a scratchpad file, read with the Read tool) was re-read in full against
`docs/rules/self_check.md`, `docs/rules/conventions.md` (American English, line 8; the reserved music-theory words and
the disambiguation convention, lines 39 to 103) and `DEFECT_TYPES.md`, read whole.

- **The diff holds exactly the 8 edits** and nothing else: three hunks in `FRAMEWORK.md` (edits 1, 6, 7), one in the
  L0/L1 file (edit 2), four in the L2 file (edits 3 to 5 and 8, edits 3 and 4 falling in one hunk).
- **Edits 6, 7 and 8 do what they say:** bare *note* (annotation sense) becomes *amendment* and *addition*; bare
  *score* (numerical sense) becomes *candidate score*. Edit 1 uses *degree*, *candidate tonality* and *leading-tone
  resolution* in their musical sense. No British spelling in any added line.
- **Finding A, inside edit 4 (for the Cowork side, not fixed).** The added sentence *"Every part of the file has since
  been through a ratification act on the user's word"* (L2 file, line 16) uses bare *part* in its non-musical sense
  (*portion*). `docs/rules/conventions.md` line 58 lists *part* as a known collision and lines 74–75 say the non-musical
  sense is *portion* / *component*; line 49 says no new collision is introduced. The wording is the edit list's, which
  the Cowork side checked, and §4 of the instruction forbids specification text beyond the 8 edits, so it stands as
  written. The same bare *part* already stood in the unchanged block below it (line 78 of the diff's context,
  *"Every part of"*), which is pre-existing.
- **Finding B, outside the 8 edits (for the Cowork side, not fixed).** The context of edit 8's hunk shows British
  spellings in the L2 file, unchanged by this run: Grep for `normalis` gives lines 1499, 1500, 1501, 1506, 1517, 1713,
  1750, 1759, 1776 and 2452 (*normalised*, *normalisation*, *normalisers*, *normaliser*). `conventions.md` line 8 asks
  for American English (*normalized*). Pre-existing; recorded here only.
- **`DEFECT_TYPES.md`:** no row's signature is met by the diff. DT-11 (hand-transcribed measurement number): the
  numbers in edit 8's example (.506, .307 and so on) are context lines, unchanged, and declared there as hand-declared
  example values; edit 2's acceptance example carries no number. DT-12 (dangling reference): the references added
  (*S-47 of the L0/L1 specification*, *Ruling 51*) name things the surrounding text already names; not resolved
  further by this run.
- **Uncertainty (#24):** every comparison in this run is an exact equality of blobs, byte counts, line counts or text
  lines; none carries sampling uncertainty. Each number above is the one printed by the tool named beside it.
- **Declared departures, neither changing anything:** two shell commands were refused by the repository's
  command hook and did not run — a `python -c` that would have extracted the boot-pack stdout from the two scratchpad
  JSON copies (the hook refused a literal repository path inside interpreter code), and a `tail` on the end-state
  `changed_paths.py` listing (rule 8 forbids a filter on that output; the hook enforced it). Both readings were then
  made with the Read and Grep tools, as reported above.

## 7. What was not done

No analysis code, test, golden, register or tool changed; no specification text beyond the 8 edits; nothing
regenerated but the guard state. `tools/audit/claude_md_finer_archive.json` was not staged. Findings A and B are
recorded here for the Cowork side and not fixed.
