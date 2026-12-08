# Ruling record: the two session-start measurement tools after the core swap, 2026-12-08

Cowork sitting started on `records/cowork/progress.md` ("Next", item 2), model `claude-opus-5-5`. **Algorithm: none.**
Nothing here changes the analysis; the decided method is unchanged.

## What was established before the question

- **The fifth run of repair part 1 landed**, verified at the loose git objects: commits V1 `660b7bfd4a`, V2 `f9679a8747`,
  V3 `3421df18ef`, V4 `1147932b84`, V5 `53eebb6fd0` and the report `e3914ee356`, each SHA-1 recomputed, parents in order
  from `c9c6cd1b0c`, every tree compared down each changed path and changing only the files the report names. The
  landed report (`f3b3b48d…`), dispatch (`11fb4543…`) and `progress.md` (`712fe532…`) equal their blobs.
- **At the tools.** `tools/audit/gen_session_start_read_size.py` derives the session-start read from three clauses of
  `CLAUDE.md`: rule (a) (`RULE_A`, which it reads first in `measure` and stops on if absent), the "Always read these two
  files" list (its `MEMBERS` citations), and the six-span membership block (`MEMBERSHIP_ANCHOR`).
  `tools/audit/gen_defense_share.py` takes the six spans from it and measures marked defense inside them. The core
  (`CLAUDE_core_draft_2026_12_08.md`, blob `492f5d86…`) carries none of the three; they stand unchanged in
  `docs/rules/open_items_register.md` and `docs/rules/build_and_test.md`, which the core's table makes conditional reads.
  So after the swap the first tool stops at rule (a) and the second through it: the subject is removed, not moved.

## Ruling 1: alternative 1 (18:47)

The surface was delivered whole as text, with three alternatives: (1) retire both tools to the historical list, their
last artifacts preserved, and add to each of the three moved session-start clauses in `docs/rules/` one line saying the
core now defines what is read at session start; (2) redefine both tools to measure the whole core plus `STATUS.md`,
`DECISIONS.md` and the gating list; (3) leave both and accept that they fail after the swap until the size-cap check
(R10) replaces them. Recommendation: 1. After *"continue"* (18:47) the question was put alone. **The user's answer,
18:47:** *"1"*

## What the ruling does not do

It changes no analysis and no specification. It moves no other check: the derivation boot pack, the delegation-bar tools
(`gen_phase1p_delegation_bar.py` with `gen_home_classification.py` and `gen_retired_subject_moves.py`),
`gen_reads5_repack.py` and `prune_at_amendment_lint.py` keep their subjects and are pointed at `docs/rules/` in repair
part 2 as before. How a tool is retired to the historical list (the mechanism and its file) is to be read at the tools
by the sitting that writes part 2; it is not stated here.
