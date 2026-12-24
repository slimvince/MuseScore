# Piece T (run 9) — prediction, written before any change or measurement

Worktree `C:/w9/T`, detached at the landing `c38c69fcb2271e6083b9a0dd8ac5c35f7ef3f8a5`.

## What I will change

1. `tools/audit/decisions/backbone_decisions.json`:
   - **D-011**: `status` `live` -> `superseded-by`; add `superseded_by` = "Q2 (a) of the entry of 2026-12-23 17:52 in
     `records/cowork/rulings/cowork_rulings_log.md`"; append a ★ USER RULING block to `status_source` (model:
     commit `4461d865fc`), keeping every existing word (incl. the 2026-08-17 deciding-act stamp that
     `apply_residue_discard.py --check` re-reads). No other field of D-011 touched.
   - **New D-681** (next free number: live max D-680, retired max D-637, no gaps, verified by
     `scratchpad/T/inspect.py`), group B, appended after D-680 (live ids are in ascending order).
   - `retired_entries.the_population_before_this_retirement` 680 -> 681.
2. Regenerate `DECISIONS.md` and `decisions/group_B.md` with `gen_decisions_register.py` (run in the worktree).

## Premises

- P1 (verified, read): the generator's retired-block arithmetic is live + retired == pin; now 477 + 203 = 680
  (`inspect_out.txt`). After: 478 + 203 = 681 with the pin raised.
- P2 (verified, read): the register renders `superseded-by` with the `superseded_by` text (gen lines 425-426, 486-487).
- P3 (verified, read): `gen_cluster_dispositions.py --verify` (the standing quote-fidelity guard named in
  `docs/rules/decisions_register.md` rule (d)) finds the LAST window start containing the verbatim
  (`find_start_line`, lines 311-323), case-sensitive. The lowercase word `deterministic` occurs in `ARCHITECTURE.md` at
  lines 126, 235, 1612, 1638, 1640, 1823, 2135. **Therefore the brief's literal `verbatim` `deterministic` homed at
  `ARCHITECTURE.md:126-127` will report LINE DRIFT (predicted: "actually starts at line 2135") and `--verify` will exit 1.**
  `deterministic;` (the word with its own following semicolon, as it stands at line 126) occurs only at line 126, so
  it resolves to 126. Unverified until run; I will run both variants.
- P4 (verified, read): the cross-reference guard requires every `D-…` and `OI-…` in status_source/rationale/plain/home
  to resolve; D-011, D-020, D-030, D-031, OI-212, OI-430 exist (OPEN_ITEMS.md index rows found for OI-430, OI-212).
- P5 (unverified): no other standing `--check` over the decisions data pins the live count or D-011's status in a
  way that turns green->red. Several `--check` modes (gen_decisions_filter, gen_ratified_document_check,
  gen_deciding_act_recovery, gen_home_classification, gen_derivation_boot_pack, ...) read the backbone; some may
  re-derive from it. I will run every `--check`/`--verify` mode of every script that reads `backbone_decisions.json`
  before and after, in the worktree, and compare exit codes and output.
- P6 (verified by reading the 4c47b55f3d message and apply_soft_discard.py:559-565): `apply_soft_discard.py --check`
  compares the plan's `the_live_record_before` (677) with the pin; it is already red at the landing (680) and stays
  red at 681 for the same reason. Predicted: red before, red after, same message with 680 -> 681.
- P7 (verified, read): a8 (`tools/a8_rebaseline_measure.py`) reads `tools/corpus`, `tools/dcml` and the modules
  compare_analyses, compare_rn, characterise_bir_false, dcml_parser, run_bach_preset; none reads the decisions
  register. Predicted: a8 byte-identical. I cannot run a8 in the worktree (no `tools/dcml/when_in_rome` there; no
  writing in the main tree): it is left to the session as a proof command.

## What I expect

- `gen_decisions_register.py --check` exit 0, "the register matches the data (21 files ...)" (index + 20 groups),
  after regeneration; before my change it also passes at the landing.
- Diff: DECISIONS.md — "Decisions recorded" 477 -> 478, live count unchanged (D-011 leaves live, D-681 joins:
  live stays at its current number), superseded-by count 16 -> 17, ratifier-not-stated count -1 (D-011 keeps
  "not stated"; D-681 is "user") -> actually unchanged for D-011, +0 for D-681; date-not-stated unchanged; the
  group-B index gets one changed row (D-011) and one new row (D-681); `decisions/group_B.md` one changed entry, one
  new entry. No other group file changes.
- `size_cap_check.py` exit 0 before and after (one extra row/entry; predicted within caps).
- The four register checks (register_lint, index_status_lint --check, open_items_split_check, gen_nongating
  apparatus --check): unaffected (they read the open-items register, not the decisions data); exit 0 before and after.
- `git grep D-011` over docs/, ARCHITECTURE.md, STATUS.md: zero mentions predicted (already run as a read: zero);
  tools/audit/: generated artifacts only, plus D-020's rationale and D-030's status_source in the backbone.
