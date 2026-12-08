# Edit list — the working method's stage 1, repair part 1, second run: the boot pack's L2 home term follows `docs/rules`

Applied by `tools/audit/stretch_verify/apply_edit_list.py` under act 4 of
`records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_second_run_2026_12_08.md`, AFTER the
landed 13-edit list `records/cc/instructions/cc_instruction_working_method_stage1_repair_part1_edit_list_2026_12_08.md`,
which this list does not touch. Written 2026-12-08 by the Cowork sitting started on `records/cowork/progress.md`
("Next", item 2). The current text was found exactly once in the file at the current commit `4d7ae28d30`, and the list
was applied by the same applier to a container copy, giving the blob the dispatch states. **Algorithm: none.**

### Edit 1 — tools/audit/gen_derivation_boot_pack.py

**File:** `tools/audit/gen_derivation_boot_pack.py`

````
            "ARCHITECTURE.md",
            "CLAUDE.md",
            "cowork_architecture_review_2026_07.md",
````

````
            "ARCHITECTURE.md",
            "CLAUDE.md",
            # The `docs/rules/` files `CLAUDE.md`'s sections moved to, unchanged, on 2026-12-08
            # (Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`).
            # The register entries re-homed there are the same entries with the same words, so this
            # term follows them, and the candidates this criterion picks stay the ones it picked
            # before the move (checked by the stage-1 repair, part 1, second run).
            "docs/rules/",
            "cowork_architecture_review_2026_07.md",
````
