# B2 (run 10): prediction, written before any change or measurement

Written 2026-12-24, before any file in `C:/w10/B2` was edited, before any build, and before any analysis process was
started. Read so far: the instruction, the code at `231975dd0a`, the declared design, and stored outputs of run 9 and of S
(by `B2/scripts/premises.py`, which only reads JSON Lines files).

## What I will change

One patch, B2-1, neutral (no output of any existing command changes):

1. `src/composing/analysis/joint/jointboundedspan.h` / `.cpp` (new):
   - the parts moved out of `tools/batch_analyze.cpp`'s growth mode, so that there is one copy (#6): the table of bars that
     hold events, the event range of a range of bars, the widening, the in-selection reading and its comparison, and the
     run of equal readings (stop tests A and B, with the empty-step rules);
   - the loop: facts read once for the bars and events, one span request of B1's producer per step, each a fresh analysis
     (D-264), until the stop test holds, an empty step ends it (E3), the limit is reached, or both ends of the score are
     reached; the answer is the last non-empty step's record cut to the selection (D-260), with how it ended and a
     cut-off mark (D-263: true for the limit and for E3);
   - the settings type and the one named constant holding the placeholder values A, 1, E1, 32.
2. `src/composing/analysis/CMakeLists.txt`: the two new files.
3. `src/composing/icomposinganalysisconfiguration.h`, `composingconfiguration.h` / `.cpp`: four settings (getter, setter,
   changed notification each, no UI), defaults read from the named constant.
4. `tools/batch_analyze.cpp`: the growth, facts and fixed-window modes call the moved parts; a new `--span-study` mode
   `"product"`, with `"construction": "subpiece"` (default); `"reader"` is refused with an error until B1-2 exists.
5. `src/composing/tests/` : a new test file and its CMake line.

No caller in `src/` uses the loop.

## Premises

| # | Premise | Status |
|---|---|---|
| P1 | The growth mode's reading identity is (start, end, tonicPc, isMajor, classKey); A is two equal consecutive non-empty steps, B is three; an empty step resets the count (E1). | verified, `tools/batch_analyze.cpp:6140-6181` |
| P2 | The score overload of the producer, asked for the ticks [start of the span's first event, end of its last event), decodes exactly the sub-piece the growth mode cuts, because events do not overlap and are in order. | verified in the code (`jointnotationproducer.cpp`, `eventsOverlapping`) and by B1-1's tests |
| P3 | Bar numbers never decrease over a score's events, so a selection's bars are those of its first and last events. | verified on run 9's data: `measuresMonotone` true in 634 of 634 scores; and every drawn selection starts and ends on a bar that holds events (`gen_span_selections.py`, `real_measures`) |
| P4 | The decode is deterministic, so an analysis of the same span may be reused between combinations in the parity run. | THEORY/decision (D-681), and checked here by running a subset without reuse |
| P5 | A non-empty step whose reading inside the selection is empty does not occur. | verified on run 9's data: 0 such steps; for a tick selection inside a pickup it is unverified |
| P6 | Each span request reads the whole score's facts again, so a growth of n steps costs n + 1 reads. A read takes a median of 0.6 ms (i), 3.3 ms (ii), 0.44 s (iii), and at most 17.6 s (`gluck_iphigenie`). | verified from run 9's and S's `adapterMs` (under load); its effect on the loop's time is to be measured |
| P7 | The settings interface has no mock, so a new pure virtual function breaks no test double. | verified by `git grep`: the only implementer is `ComposingConfiguration`; to be confirmed by compiling `notation_tests` |
| P8 | At the last step (the whole score) S's brief and S's script take the last non-empty reading as the answer and do not mark it cut off, also when the stop test does not hold there. | verified in S's `settings_tables.py`, `evaluate`; the brief's text names only the limit and E3 as cut off |

## The parity sample (fixed now)

200 selections of run 9's draw, seed 20261224: 95 from (i), 95 from (ii), 10 from (iii). An empty step is rare (run 9:
1 of 5,273 runs in (i), 227 of 8,593 in (ii), 24 of 460 in S's (iii) re-run), and only an empty step tells E1, E2 and E3 apart, so (ii)
takes 25 of its 95, and (iii) 4 of its 10, from the selections with an empty step at step 1 or 2 in the stored runs that
no time cap ended; the rest are drawn at random from all others of the population. The order of the draw is the sorted
(piece, lo, hi) list, by `random.Random(20261224)`.

- One growth-mode run per score, steps [1, 2], in B2's build. One product-mode run per score with all 36 combinations
  (2 stop tests, 2 steps, 3 empty-step rules, 3 limits), analyses of the same span reused within the score; and one
  product-mode run without reuse, the baseline combination and three others, on 20 of the (i) selections.
- (a) E1, limit 32: every step's fields that both modes write (span, bars, empty, counted, changed, number of segments, the
  reading with root, quality and numeral) and the stop step. (b) all 36 combinations: the ending, the cut-off mark, the
  answering step, the steps taken and the answer's reading, against my own script written from S's brief item 3.
- 60-minute cap per growth run, 4 hours for the parity runs; more than 20 capped selections of 200 means not established.

## What I expect

- (a) 0 differences in 200 selections x 4 (stop test, step), and (b) 0 differences in 200 x 36 = 7,200 answers, less the
  capped ones.
- Capped: 0 to 6 of 200.
- Limit 8 cuts between 5 and 20 of the 95 (ii) selections and 0 of (i); E3 cuts more than the limit does.
- E2 gives the same answer as E1 on every selection (S found 0 differing answers of 11,786), so parity on E2 is shown on real
  scores only where the counts of steps are equal too; the difference between E1 and E2 is pinned by unit tests on made-up
  sequences.
- The growth, facts, fixed-window and measures modes' outputs are identical to the start build's after removing the time
  fields (rule 12), on some of the 20 chorales and one larger score.
- composing_tests: 1,194 passed before, 1,194 plus my new tests after, no other line changed.
- On the large scores of (iii) the loop's time is dominated by reading the facts again (P6), not by the decodes, wherever
  one read costs more than one step's decode.

What would refute the design: a step where product and growth mode differ (P2 or P3 false), or an answer that differs from
the offline computation. Either is a STOP for the patch.
