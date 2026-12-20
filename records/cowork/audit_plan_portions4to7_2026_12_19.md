# The audit from portion 4 on: more work per Claude Code paste

Written 2026-12-19, 23:00, on Vincent's approval (22:49) to bundle more work into each Claude Code dispatch. Nothing
in `C:\s\MS` was touched while P4 of portion 3 runs. It goes into the rules in force at the next landing.

## What must stay separate

1. **The blind pass** sees no earlier findings, so it is its own dispatch, and the records that name findings land
   only after its freeze.
2. **Vincent's rulings** come between a pass and the work that depends on it: the adjudication card before pass 2,
   and the sign-off card at the end.

Everything else can be bundled.

## Do portions 4 to 7 depend on each other?

No verdict in one of these portions reads another's verdict. The order of layers (cut-and-order surface, §4) has
voice-leading consume only L0's record and the spine, and the write-back, outside and measurement portions are
consumed by no layer. The only link is rows that one portion's adjudication moves into another (a `WRONG:<layer>`
tag). Portions 2 and 3 have moved theirs already, so those rows go into the opening row lists. Rows moved by the
adjudications of portions 4 to 7 go into a small catch-up batch in the next dispatch.

| # | Portion | Rows (sizing run, before exemptions) |
|---|---|---|
| 4 | Voice-leading axis | ~403 |
| 5 | Write-back | ~576 |
| 6 | Outside (plus the caller scan of `src/`) | ~650 |
| 7 | Measurement tools (46 files) | ~4,300 |

## The new sequence: three pastes and two cards for all four portions

| Step | Who | What |
|---|---|---|
| Opening | Cowork | Row lists for 4 to 7 with the fixed generator; one blind dispatch; its check script. |
| **Paste 1** | CC | **Blind passes of portions 4 to 7 at once**: one Opus subagent per folder batch (about 300 rows each, run in waves of up to 8), one freeze. Then, after the freeze, **P4 of portions 4 to 6** in the same run (predictions, counter, sharded sweep, revert), since P4 needs no verdict. |
| P6 + adjudication + harvest | Cowork | One 120-row sample per portion, the four adjudications and harvests, in parallel. |
| **Card 1** | Vincent | One card with all four portions' choices. |
| **Paste 2** | CC | **Pass 2 of portions 4 to 7 at once** (a sweep plus one review per batch), plus the catch-up batch of moved rows, plus P4 of portion 7 if its driver is settled by then. |
| Pass-2 adjudication | Cowork | All four together. |
| **Card 2** | Vincent | The pass-2 choices and the sign-off of portions 4 to 7. |

Before, this took about 12 pastes and 8 cards; now it is 3 pastes and 2 cards. A failure in one portion stops only
that portion's piece; the others freeze and go on.

## Points to settle at the opening

- **Portion 7's P4.** The measurement tools are mostly Python plus `tools/batch_analyze.cpp`. Their branch counts need
  a coverage run, not the C++ counter. I'll design it at the opening; if it isn't ready, it moves to paste 2.
- **Paste size.** Four portions is roughly 20 subagents. The session only coordinates, so its own context stays
  small. If the first wave shows strain, the plan splits into 4–6 and 7.
- **The order change.** P4 moves before pass 2 (it was after). It changes nothing that P4 measures.

## Settled at the opening, 2026-12-20

- **Rows:** 7,070 (portion 4: 446, 5: 700, 6: 1,134, 7: 4,790), in 28 row batches and 2 statement batches (4.S, the
  axis's 27 statements; 7.S, the measurement design's 74), by `records/cowork/audit_bundle47/scripts/bundle47_rows.py`.
- **Paste 1 is the blind pass alone:** thirty Opus subagents in three waves of ten, one freeze. **P4 of portions 4 to 6
  moves to paste 2**, beside portion 7's: all four P4s then share one counter build and one sharded sweep, and paste 1
  stays a pure blind pass. Still two cards; now two pastes.
- Portion 3's sign-off is done (2026-12-20, 01:26), with the two Schulhoff pieces routed to the fix plan.
