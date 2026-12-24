# Piece T (run 10) — prediction, written before any change or check run

**What I will change**
- T-1: run 9's held patch, its provenance text saying run 10 lands it on Q4 of 2026-12-24 09:28; D-030's sentence
  "DIRECTLY CONTRADICTED by D-011 ..." removed; the register and the move list regenerated.
- T-2: D-020 `superseded-by`, with the ★ USER RULING block; population pin 681 -> 682 with a kept entry D-682.
- T-3: ARCHITECTURE.md lines 126-130 only; D-011's and D-681's verbatims re-taken; register regenerated.

**Premises**
- P1 (verified by reading the generator): an entry has ONE status, and the index shows only title and status. An entry
  superseded in one part and kept in another therefore needs a second entry for the kept part (D-011/D-681 is that form).
  D-444/D-445 in `4461d865fc` are not that case: their own content was untouched ("Status unchanged").
- P2 (verified by walking the data file's history): precedent for a superseded entry whose home text changed: the
  verbatim is RE-TAKEN from the corrected text and `status_source` says so: D-101 (`superseded-by`, `ab336f43b5`,
  2026-08-02), D-095 and D-106 (same commit), D-058 (`c7d44b010e`, former wording preserved in `status_source`).
- P3 (verified by `git grep`): "deterministic (D-681);" does not yet occur in ARCHITECTURE.md; `D-011`'s old sentence is
  at 126-127 only.
- P4 (unverified): run 9's T-1.patch applies cleanly at the landing.
- P5 (unverified): no check other than those run 9 listed pins the live count.
- P6 (unverified): no check reads ARCHITECTURE.md's lines 126-130 against a stored copy, other than --verify.

**What I expect**
- T-1: DECISIONS.md 477 -> 478, superseded-by 16 -> 17, live 427 unchanged; move list `the_live_record` 477 -> 478; only
  group_B.md and group_C.md change among the group files (group_C.md by one line).
- T-2: 478 -> 479; superseded-by 17 -> 18; live 427 unchanged; move list 478 -> 479; ratifier-not-stated 163 -> 164;
  only group_B.md among the group files.
- T-3: ARCHITECTURE.md keeps its line count (8,267 split parts); lines 126-130 become about 140-148 characters, over the
  file's usual 120; every line outside 126-130 byte-identical; DECISIONS.md unchanged (titles, statuses and home file
  names do not move); group_B.md two entries.
- Checks: register and moves checks exit 0 after each patch; `--verify` exits 1 before and after with the same MISS and
  DRIFT lines (4 and 19 in run 9), found count +1 with T-1 and +1 with T-2; the two discard checks exit 2 throughout with
  only the population number changing (680, 681, 682); the four register checks exit 0 throughout.
