# CC report — documentation-only fixes, 2026-12-08

> Run of `records/cc/instructions/cc_instruction_documentation_fixes_2026_12_08.md` (pinned blob
> `be459fe04177553847be553cb1372e329d1504ca`, printed by `git hash-object -w`), model `claude-opus-5-5`, started
> 2026-12-08T21:19:23+01:00 (`date -Iseconds`). **Outcome: completed, no stop.** Commits Z1, Z2 and Z3 landed and
> were pushed. The applier produced all seven expected blobs. The trial guard state equals the end-state guard state.

## 1. First checks

- **Rules read** with the Read tool before act 1: §1 rules 1 to 5 of the first dispatch, §1 rules 6 and 7 of the
  fourth, and rule 8 of the fifth.
- **The tip:** `.git/HEAD` read `ref: refs/heads/master`. `.git/refs/heads/master` and
  `.git/refs/remotes/origin/master` both read `eaa57030ce9e89f8f398d3c6b6f56c5bad8c26da` (Read tool).
- **The pin:** `be459fe04177553847be553cb1372e329d1504ca` (`git hash-object -w`).
- **The working tree** (`changed_paths.py`): 400 records. The tracked modifications were `records/cowork/progress.md`
  and `tools/audit/claude_md_finer_archive.json`. The instruction file and its edit list were untracked. That is the
  expected count of 400. The archive file was `1df4f20771b6782cbb965c293db4d445bc7ec892` both in the working tree
  (`git hash-object`) and at the start commit (`git rev-parse HEAD:…`).
- **Blobs** (`git hash-object`, each in its own call):
  - `progress.md` was `6be91a512e908bc64a6d82e799afedae7a75d3fe` (no expected value was given).
  - The edit list was `936cf4580ee2b8e2504c3b5f09873d5f8f738262`, as expected.
  - `guard_state.json` was `678e004f5445ef9db00c63690bd2b5fb1412b8f3`, as expected.
  - Each of the seven files of act 2 was at its "before" blob.

## 2. Commits

| | Commit | Subject | `git show --stat` |
|---|---|---|---|
| Z1 | `911be84d4f5f12ba6fa5ab40a2d6d751db45aae6` | record: progress.md and the documentation-fixes dispatch of 2026-12-08, with its edit list | the instruction file +160, the edit list +253, `progress.md` 116 lines changed; 3 files, 468 insertions, 61 deletions |
| Z2 | `bf49da3cc641ff8dab0ce86183ce42dedd1e3057` | spec: documentation-only fixes of 2026-12-08 — Remark for Note in three docs/rules remarks; American spellings and qualified reserved words in text the coherence review added | `FRAMEWORK.md` 5/5, L0-L1 1/1, L2 12/12, L3 2/2, voice-leading axis 1/1, `build_and_test.md` 2/2, `open_items_register.md` 1/1 (insertions/deletions); 7 files, 24 insertions, 24 deletions |
| Z3 | `95f1d5fe8aaf0b2918daa7f9a22586620e0a7ae0` | record: guard state after the documentation fixes of 2026-12-08 | `tools/audit/guard_state.json` 3 insertions, 3 deletions |

Before each commit, `changed_paths.py --staged` showed exactly the expected paths: 3, then 7, then 1. After each push,
`.git/refs/heads/master` and `.git/refs/remotes/origin/master` both held the new commit (Read tool).

## 3. The applier's report (act 2)

`apply_edit_list.py` exited 0 and printed `outcome applied` and `checks C1=True C2=True C3=True C4=True`. It applied 18
edits, combined none, and found each target text exactly once. For every edit, the line count was the same before and
after:

| Edit | File | Lines | At line |
|---|---|---|---|
| 1 | `docs/rules/open_items_register.md` | 1 → 1 | 29 |
| 2 | `docs/rules/build_and_test.md` | 1 → 1 | 8 |
| 3 | `docs/rules/build_and_test.md` | 1 → 1 | 28 |
| 4 | `FRAMEWORK.md` | 2 → 2 | 356 |
| 5 | `FRAMEWORK.md` | 1 → 1 | 760 |
| 6 | `FRAMEWORK.md` | 1 → 1 | 675 |
| 7 | `FRAMEWORK.md` | 1 → 1 | 1325 |
| 8 | `FRAMEWORK.md` | 1 → 1 | 1326 |
| 9 | `cowork_derived_specification_l0_l1_2026_09_03.md` | 1 → 1 | 194 |
| 10 | `cowork_derived_specification_l3_2026_11_08.md` | 2 → 2 | 1141 |
| 11 | `cowork_derived_specification_l3_2026_11_08.md` | 2 → 2 | 1407 |
| 12 | `cowork_derived_specification_l2_2026_10_10.md` | 5 → 5 | 1510 |
| 13 | `cowork_derived_specification_l2_2026_10_10.md` | 1 → 1 | 1531 |
| 14 | `cowork_derived_specification_l2_2026_10_10.md` | 2 → 2 | 1535 |
| 15 | `cowork_derived_specification_l2_2026_10_10.md` | 3 → 3 | 1699 |
| 16 | `cowork_derived_specification_l2_2026_10_10.md` | 1 → 1 | 1703 |
| 17 | `cowork_derived_specification_l2_2026_10_10.md` | 1 → 1 | 2401 |
| 18 | `cowork_derived_specification_voice_leading_axis_2026_12_02.md` | 1 → 1 | 1408 |

Per-file results, as the applier printed them. I confirmed each "after" blob with `git hash-object` in its own call,
and Grep found no line ending in a carriage return (count 0) in any of the seven files:

| File | Before | After |
|---|---|---|
| `docs/rules/open_items_register.md` | `37746e6c…` 13140 bytes, 148 LF | `93fc4571101a08baa3876309416d0f5289f55165` 13142 bytes, 148 LF |
| `docs/rules/build_and_test.md` | `7102cf55…` 6357, 91 LF | `900534aaf2654884af75a276b3500aef083b9e29` 6361, 91 LF |
| `FRAMEWORK.md` | `65907817…` 202612, 2570 LF | `9089d886297d0030480ef2be978b7a787181f760` 202623, 2570 LF |
| `cowork_derived_specification_l0_l1_2026_09_03.md` | `6fcddfc9…` 149480, 1793 LF | `268fd2c7d7d1e00adf9fe011eb24e9bc4d3df3b6` 149479, 1793 LF |
| `cowork_derived_specification_l3_2026_11_08.md` | `3d7c9878…` 273841, 2372 LF | `1971025450b5b165f223da26eeda47568a5f505f` 273840, 2372 LF |
| `cowork_derived_specification_l2_2026_10_10.md` | `1b5e07ab…` 234259, 2515 LF | `56f161221107d366c90d2e4cea8b39e92b205658` 234303, 2515 LF |
| `cowork_derived_specification_voice_leading_axis_2026_12_02.md` | `79ec12b0…` 197123, 1550 LF | `157413fabb74bfafdc7ffe74025fe2afe98a1fc2` 197130, 1550 LF |

All seven match the instruction's table.

## 4. The trial guard run (act 3)

- `cmp_df.py` was written with the Write tool and printed `36ce30c4783c19078f3487013676aeefad0487fd`
  (`git hash-object`), as expected.
- The guard runner exited 0. The trial `guard_state.json` blob was `2e2b55c6931bdbace50c70b741d0b95440969457`
  (`git hash-object -w`).
- `guard_state.json` was then restored by rule 7: `git cat-file -p HEAD:…`, then `git add`. Grep found no line ending
  in a carriage return, and `changed_paths.py` no longer listed the file.
- `cmp_df.py` exited 0 and printed:

```
ALLOWED (('tools/audit/gen_derivation_boot_pack.py', ('--check',)), ['stdout'])
runs 76 -> 76 summary 76 63 13 27 allowed 1 bad 0
```

**The boot-pack run's stdout, the only difference.** I compared the two blobs with `git diff --unified=0 678e004f…
2e2b55c6…`. Exactly three stdout lines differ. All other stdout lines, the exit code (0) and the verdict (PASS) are
identical:

```
baseline (678e004f…):
  - l0-l1/07_the_charter_the_layers_and_the_decisions.md: the directory holds 29031 characters; today's sources would render 62969
  - l2/07_the_charter_the_layers_and_the_decisions.md: the directory holds 33067 characters; today's sources would render 62969
  - l3/07_the_charter_the_layers_and_the_decisions.md: the directory holds 36208 characters; today's sources would render 62969
trial (2e2b55c6…):
  - l0-l1/07_the_charter_the_layers_and_the_decisions.md: the directory holds 29031 characters; today's sources would render 62970
  - l2/07_the_charter_the_layers_and_the_decisions.md: the directory holds 33067 characters; today's sources would render 62970
  - l3/07_the_charter_the_layers_and_the_decisions.md: the directory holds 36208 characters; today's sources would render 62970
```

**How this compares with the prediction.** The instruction predicted that the boot-pack check's informational line
might move because `FRAMEWORK.md` grows by 11 bytes. What moved is the rendered length of the charter pack file
`07_…`, by 1 character, in three packs.

That is consistent with the charter render covering edits 4 and 6 (−1 and +2 characters) and possibly edit 5 (0), but
not edits 7 and 8 (B6, +5 and +5). This is a CONJECTURE: I did not establish which `FRAMEWORK.md` spans the `07_` file
renders. The difference falls inside the allowance the comparison declared in advance, and the line sets no exit code,
so it is not a stop. I record it here so the prediction can be checked against it.

## 5. The end-state run (act 4)

After Z2, the guard runner exited 0 and `guard_state.json` hashed to `2e2b55c6931bdbace50c70b741d0b95440969457`
(`git hash-object`). That equals the trial blob of act 3 and differs from `678e004f…`, so Z3 was committed.

After Z3, `changed_paths.py` lists one tracked modification, the permitted `tools/audit/claude_md_finer_archive.json`,
and 397 records in all: the 400 at the start minus the three files Z1 landed.

## 6. Self-check

I re-read the Z2 diff of every file (`git show --format= bf49da3cc6`, written to a scratchpad file and read with the
Read tool) against four sources:

- `docs/rules/self_check.md`.
- `docs/rules/conventions.md`: the American English line and the reserved-word block with its disambiguation
  convention.
- `DEFECT_TYPES.md`, read whole.
- The guiding principles.

**The 18 changed tokens conform:**

- *Note* → *Remark*, three times. Bare *note* is a pitch event; *remark* is one of the convention's named
  alternatives.
- *labelled* → *labeled*, twice. Also *analysed* → *analyzed*, *neighbouring* → *neighboring* and *summarises* →
  *summarizes*.
- *tie* → *equality*. Bare *tie* is the notated tie.
- *part* → *a portion* / *a component* / *belongs to*. Bare *part* is a musical part.
- *scale* → *divisor*. Bare *scale* is the collection.

Every edit replaces words one for one, with no line added or removed. No reference, path or ruling citation changed,
so DT-12 does not apply. No number was introduced: the worked-example figures in edit 12 were already in the text, so
DT-11 does not apply.

**Two findings on lines Z2 touched, outside the edited tokens.** They are not fixed here: §4 of the instruction allows
no specification text beyond the 18 edits and no change to the open-items register. They are recorded for the Cowork
side.

1. `FRAMEWORK.md` line 675, the same line as edit 6. Edit 6 changed "this note is added" to "this remark is added". The
   same line continues "**The question the note above leaves open** — …". That is a bare *note* in the annotation
   sense. I have not established whether "the note above" is text the coherence review added (edit-list scope) or
   older text.
2. `cowork_derived_specification_l2_2026_10_10.md`, the edit-12 worked example (line 1511 after the edit): "With
   divisor ½ (**every score doubled**)". That is a bare *score* in the numerical sense, where the convention requires
   *candidate score*. The text added by the same ruling uses "candidate scores" two lines earlier.

**Also seen, not on a changed line:** the context line in the L2 hunk header, "No span's alternatives are
**normalised** against each other", is British spelling in older text. It is noted only.

`docs/rules/self_check.md` asks for an `OPEN_ITEMS.md` row when a violation cannot be fixed in scope. This dispatch
forbids register changes, so the two findings stand here and the decision on a row is the Cowork side's.

**Uncertainty (#24).** Every comparison in this run is an exact equality: blob hashes, byte and LF counts printed by the
applier, the `cmp_df.py` verdict and the guard summary `76 63 13 27`. None of them has a sampling component. The one
non-exact statement, which `FRAMEWORK.md` spans the `07_` charter file renders (§4), is labeled CONJECTURE.

**Tooling notes.** A hook blocked two commands, and neither block changed any value:

- An inline `python -c` that named a repository path.
- A `git diff --no-index` on the two scratchpad copies.

I took the boot-pack stdout instead with the Read and Grep tools on the scratchpad copies, and with `git diff` on the
two blob hashes.
