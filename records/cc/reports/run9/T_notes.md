# Piece T (run 9) — notes

Worktree `C:/w9/T`, base = the landing `c38c69fcb2271e6083b9a0dd8ac5c35f7ef3f8a5`. Prediction: `prediction.md` (written
before any change or measurement, not edited since).

## The patch

`T-1.patch` — subject: `decisions: D-011's whole-score and no-caching halves superseded by Q2 (a) of 2026-12-23 17:52;
its determinism kept as D-681`. Files: `tools/audit/decisions/backbone_decisions.json`, `DECISIONS.md`,
`decisions/group_B.md` (45 insertions, 12 deletions). No other group file changes. `git apply --cached --check` passes
at the landing.

- D-011: `status` `superseded-by`, `superseded_by` "Q2 (a) of the entry of 2026-12-23 17:52 in
  `records/cowork/rulings/cowork_rulings_log.md`", ★ USER RULING block appended to `status_source` (the 4461d865fc form);
  every earlier word kept, including the 2026-08-17 deciding-act stamp that `apply_residue_discard.py --check` re-reads.
- D-681 (next free number: live ids go up to D-680, retired ones to D-637, no gaps), group B, live, 2026-12-23,
  ratified by `user`, home `ARCHITECTURE.md:126-127`, `home_is_layer_spec` true, `patterns` [] (as D-676 to D-680; a
  pattern would feed the disposition layer), rationale "derivation not recorded — …" (the form used by D-165, D-168, …).
- `retired_entries.the_population_before_this_retirement` 680 -> 681.
- Serialization: the JSON is written in the committed canonical form (`json.dumps(indent=2, ensure_ascii=False)` + LF).
  The model commit put `superseded_by` on the same line as `status`. Done by hand, that turns
  `gen_live_prohibition_pointers.py --check` and `reaim_home_anchors.py --check` from green to red ("REFUSED:
  re-serializing … not byte-identical"). I measured that, re-serialized, and both are green again.

## Where I departed from the brief (one)

**`verbatim` is `deterministic;` and not `deterministic`.** The standing quote-fidelity check
(`gen_cluster_dispositions.py --verify`, rule (d) of `docs/rules/decisions_register.md`) takes the LAST line whose
window holds the quote (`find_start_line`, lines 311-323), and it matches case. Lowercase `deterministic` appears in
`ARCHITECTURE.md` at lines 126, 235, 1612, 1638, 1640, 1823 and 2135. I measured the brief's literal value:
`LINE DRIFT D-681: cited ARCHITECTURE.md:126-127, actually starts at line 2135`
(`verify_literal_variant.txt`; I predicted this in prediction P3). `deterministic;` is D-011's word with the semicolon
that follows it at line 126, and it appears nowhere else, so it resolves to line 126. With it, `--verify` has one more
quote found (474/478) and one more correct line (449/468), and no new miss or drift. If the session wants the brief's
literal value back, change that one field. `--verify` then gains one LINE DRIFT. The brief's own proof commands pass
either way.

## Proof commands (each writes only under the scratchpad, or nowhere)

Run from the tree the patch is applied to, with `PYTHONDONTWRITEBYTECODE=1`:
1. `python tools/audit/decisions/gen_decisions_register.py --check` → exit 0, "the register matches the data (20 files:
   the index + 19 group files)". (My prediction said 21 files. In fact one of the data's 20 groups has no member and gets no file, the same as at the landing.)
2. `python tools/audit/size_cap_check.py` → exit 0, output identical to the landing.
3. The four register checks: `register_lint.py`, `index_status_lint.py --check`, `open_items_split_check.py >
   <scratchpad>/oisc.txt 2>&1`, `gen_nongating_apparatus_rows.py --check` → all exit 0, output identical to the
   landing. **Caution:** in the worktree, `open_items_split_check.py` rewrote `open_items/register_check.json` with
   different line endings only (the content after CRLF→LF was identical). I restored it with `git checkout <landing> --`
   each time. The session should check that file's blob after running it.
4. `python tools/audit/decisions/gen_cluster_dispositions.py --verify` (not in the brief; it is the standing guard):
   exit 1 both before and after. It was already red at the landing, with 4 MISS and 19 LINE DRIFT entries on other IDs
   (D-195, D-249, D-546, D-639; D-191, D-210 …). After the patch the list of failures is the same, and D-681 resolves.
5. a8: not run by me. The worktree holds no `tools/dcml/when_in_rome`, and I may not write in the main tree. Static
   evidence: the patch touches no file that a8 or its imported modules read (`git grep` for
   DECISIONS/backbone_decisions/decisions/ over `a8_rebaseline_measure.py`, `compare_analyses.py`, `compare_rn.py`,
   `characterise_bir_false.py`, `dcml_parser.py` and `run_bach_preset.py` finds nothing). Expected byte-identical; the
   session runs block (A)'s first command.

Every `--check`/`--verify`/`--producible` mode of every script that reads `backbone_decisions.json` (51 checks) was
run before and after, in the worktree (`run_checks.py`; outputs in `checks_before/` and `checks_final/`; the comparison
is in `checks_compare_final.txt`). Exit codes and output are identical for every check except these:
- `gen_cluster_dispositions.py --verify`: 1 → 1, counts +1 as described above.
- `apply_soft_discard.py --check`: 2 → 2, already red at the landing for the reason the `4c47b55f3d` message gives
  (the plan records 677). Only the population number in the message changes, 680 → 681.
- `apply_residue_discard.py --check`: 2 → 2, the same: 680 → 681 in an already-red message.
- **`gen_retired_subject_moves.py --check`: 0 → 1 (green to red), "STALE: the retired-subject move list does not
  re-derive".** The only derived difference is `tools/audit/decisions/retired_subject_moves.json` →
  `the_retirement_this_is_about.the_live_record` 477 → 478 (`rsm_diff.py`). That file is not in T's list (rule 1), so
  the patch does not regenerate it. Regenerating it would be `python
  tools/audit/decisions/gen_retired_subject_moves.py` (it writes only that file). Whether that goes in the same commit
  is for the session or the user to decide; I did not do it.

**Checks that pin the decisions register's size** (the brief's request): the generator's retired-block arithmetic (pin
raised in the patch); `gen_retired_subject_moves.py --check` (the one above); `apply_soft_discard.py --check` and
`apply_residue_discard.py --check` (both red since `4c47b55f3d`, unchanged in kind). `gen_cluster_dispositions.json`'s
header also records `decision_count`/sha256 of the backbone. Its `--check` does not compare them (identical before and
after), and they feed `DECISIONS.md`'s provenance line, which did not change.

## Items

OI-430: this patch applies the ruling's register half. The OI-430 INDEX row in `OPEN_ITEMS.md` is not in T's list and
is not touched. Closing or noting it is the session's or Cowork's act.

## D-011 mentions (`git grep -n "D-011"` over docs/, ARCHITECTURE.md, STATUS.md, tools/audit/), for §9

- `docs/`, `ARCHITECTURE.md`, `STATUS.md`: **none** (`d011_grep_before.txt`). The ARCHITECTURE.md paragraph itself
  (line 126-127, "WHOLE-score decode ONCE; deterministic; NO caching …") is unchanged by design (brief item 1). It still
  reads as the as-built record of the retired halves, and §9 proposes its wording.
- `tools/audit/decisions/backbone_decisions.json`, in other entries, both **still reading as live**:
  - D-030 `status_source`: "DIRECTLY CONTRADICTED by D-011 (whole-score decode per query, no caching) - see OPEN_ITEMS
    OI-210/OI-212". This is now stale: the conflict is settled.
  - D-020 `rationale`: "… the same measure-before-build funnel as D-011." **D-020** (live, "The interactive path
    bypasses the old window cache and has none of its own"; verbatim "a record cache is a later measured concern")
    overlaps D-011's retired no-caching half. The ruling does not touch it, it reads live, and it is listed for §9.
- Generated or historical artifacts under `tools/audit/` (their `--check` output is identical before and after):
  `deciding_act_recovery.json`, `ratified_document_check.json`, `residue_discard_application.json`,
  `decisions/cluster_dispositions.{csv,json}` (+ the 2026-08-07 snapshot), the 2026-08-08 backbone snapshot,
  `decisions/verbatim_subject_consistency.json`, `decisions_filter_classification.json`,
  `governing_surface_readers.json`, `governing_surface_spans.json` and `governing_surface_spans_2026_09_07.json` (these
  quote the index row "| D-011 | … | LIVE |" as a dated span), `sole_carrier_subclass.json`.
- Outside the asked scope, for completeness: `open_items/OI-212.md:63`, `OI-238.md:36`, `OI-239.md:53` and `OI-430.md:7`
  call D-011 live. They are dated narrative, not changed.

## Scratch files

`inspect.py`/`inspect2.py` (+ `_out.txt`), `run_checks.py`, `compare_checks.py`, `difffile.py`, `canon.py`,
`rsm_diff.py`, `checks_before/`, `checks_after/` (hand-formatted JSON, superseded), `checks_final/`,
`checks_compare.txt`, `checks_compare_final.txt`, `verify_literal_variant.txt`, `gen_diff.txt`, `json_diff.txt`.
No analysis process was run. Nothing was built or committed, and nothing was written in `C:\s\MS`. The worktree holds
the patch's three changed files and nothing else.
