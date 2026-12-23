# Act 8 — the timings (2026-12-23, from 08:04; nothing else ran: no subagent alive, no other batch_analyze or test
# executable — `ps_act8.txt` empty)

Each line is the wall time of the command (the shell's clock), and the test's own figure where it prints one.
"Before" ran on the start copies in `<scratchpad>/bin/`; "after" on HEAD's build (`38e4a290b0`, P2, P4 and P5 in).

| piece | command | before | after |
|---|---|---|---|
| P2 | `notation_tests --gtest_also_run_disabled_tests --gtest_filter=NotationNoteSeamSkipDecode.DISABLED_StatusBarQueryTimingOnLargeScore` (`MS_P2_TIMING_SCORE` = K279-1) | — (no test of the nothing-shown path at the start; the "shown, cold" line below is the old cost of a nothing-shown query, that path being unchanged) | nothing shown, cold: **0.0166 ms**, 0 produces; shown, cold: 26,679 ms, 1 produce |
| P4 | `batch_analyze <Brandenburg 4 III> <out> --joint-inference …` | 106,100 ms | 101,445 ms (default threads) |
| P4 | `composing_tests --gtest_filter='JointDecoderTests.*:JointSliceTests.*'` | 22,524 ms (test total) | 21,251 ms |
| P5 | `composing_tests --gtest_filter=JointDecoderTests.DecodeParityIdentityWeights` | 19,116 ms | 17,765 ms at 1 thread; 17,927 ms at the default |
| P5 | Brandenburg 4 III decode | (106,100 ms, as P4's before) | 101,102 ms at 1 thread; 101,361 ms at the default |
| P3 (held; act 7) | see `held/P3-1.md` | 104,682 ms (one produce on the UI thread) | UI-thread wait 29.5 ms; record ready 106,164 ms |

**The four Brandenburg outputs** (before, after, after at 1 thread, after at the default) are byte-identical.

**Against the predictions:** P4 predicted the decode 30–70 % faster (point 50 %); measured about 4 %. P5 predicted
1.4–3× at the default against one thread (point 1.8×); measured none (101.4 s against 101.1 s). Both were written as
assumptions, not measurements. The premise that the per-note emission inputs (P4) and the content scoring (P5) dominate
this decode's time does not hold on this score; where the time goes is not measured here.
