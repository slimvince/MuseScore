# Ruling record — 2026-11-28 — how the pilot's edit list writes a line on a row marked WITHHELD

> **STATUS: RULING RECORD.** Cowork, 2026-11-28 (Stockholm), the sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_eighty_nine.md`, doing that entry's §3
> step 1 (checking the §L.7 edit list). This is an interim carrier under the standing clause that a sitting record is
> written at the first ruling (P-4) and lands in git at the next dispatch's Task 0. Both git reference files read
> `249fa4da9bb4b2158b8cc3f2d39e04019a28b909` at this sitting's boot [checked].

## 0. What was put, and in what form

Entry 1289 §3 step 1 told the checking sitting to look in the L3 application dispatch
(`records/cc/instructions/cc_instruction_l3_application_2026_11_08.md`) for the rule on rows marked WITHHELD, and to
report to the user if it found none. Facts, each checked at the object by this sitting:

- **The dispatch carries no such rule.** It was searched whole for *WITHHELD*, for *D-584*, and for *withheld* in any
  case, leaving out *withheld mass*. None of the hits is a rule on how a withheld row's lines are written.
- **What the mark means.** The reading file `ratification_surfaces/cowork_comparison_l3_reading.md` at the start commit
  (blob `48e24b2f82f76c57cfd5cd14b86780c567db0f70`, its line 408) defines it. A row is marked *WITHHELD — D-n* when its
  statement lies inside the home of one of the decisions ruled withheld from L3's pack. The mark records what the
  deriving session could have read.
- **The ratified ledger orders lines on Row 2.9 without exception.** §L.7's table, line 2, orders the confidence-half
  line. §L.6's table orders the perfect/imperfect-half line. The forms section's (b) and (b-H) make no exception for a
  withheld row.

The point was set out in one turn, self-contained and in plain English, as the standing principles applied first
(D-599). The reasoning ran as follows. Towards the ultimate objective, the point is neutral: it is documentation only.
Towards the principles, the release-ratified wording orders the line, and today's Ruling 1 of
`records/cowork/rulings/cowork_rulings_2026_11_28_pilot_edit_list_source_sitting.md` takes the pilot's words from that
wording. Keeping the heading's mark loses nothing (#12). The meta level is this project's own record-keeping. On that
reasoning no real choice remained, and a recommendation was given. The question was put alone in the next turn, in
plain text, with no widget.

## 1. Ruling 1 — the line is written as on any row (the user's words: "I agree woth your recommendation")

**As ruled.** On a row marked *WITHHELD*, the pilot's edit list writes the line the ledger orders exactly as on any
other row. The *WITHHELD — D-n* mark on the row's heading is left untouched. For Row 2.9 this is Edit 6 of
`records/cowork/edit_lists/edit_list_pilot_l3_cadence_mass_2026_11_28.md`, as it stands.

**Documentation and working procedure only. Algorithm: no change.** The currently decided L3 method is unchanged. It is
`FRAMEWORK.md` §5's L3 block, with cadence cues at L1 and cadence type at L3, as amended by the 55 L3 family ruling
records of 2026-11-02 to 2026-11-08, written into `cowork_derived_specification_l3_2026_11_08.md`, not yet ratified.

## 2. What this record does NOT do

It writes no dispatch, builds no tool and runs no pilot. It edits no specification and no reading file. It does not
say how the L3 application itself treated Row 2.9; the pilot's comparison shows that. It allocates no
decisions-register identity: rule (c) of the register is suspended, and
`cowork_register_rule_c_suspension_2026_08_28.md` is the route.

*Provenance: Cowork, 2026-11-28 (Stockholm), the sitting booted on entry 1289. The user's words: the opening
instruction; "Continue"; "I agree woth your recommendation".*
