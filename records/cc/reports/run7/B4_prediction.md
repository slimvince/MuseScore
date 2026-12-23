# B4 prediction (written before any change), run 7, base 002bda6af78dccbe13925a6bc26494ca8c3daff2

Brief: comments, names and dead fields only; no behavior. Files: `src/composing/analysis/chord/keycollectionprobe.h`, `keycollectionprobe.cpp`.

One patch, B4-1, comments only, in `keycollectionprobe.h`. No field is removed or renamed (every field is bumped
somewhere and read by `tools/cc_oi168_probe_report.py` through its JSON key; none is dead).

| Row | What changes | Expected verdict |
|---|---|---|
| H-7.1-1 (DT-26) | The header's "split per call site, because the chord scorer is entered from three places" (and the matching sentence in the top comment) rewritten: `analyzeChordCalls` is the total over every call of `RuleBasedChordAnalyzer::analyzeChord` with a non-empty tone list, from any caller; `regionCommitCalls` and `decoderWindowCalls` are subsets counted at two callers only; every other caller is in the total only. | fixed |
| H-7.1-3 (DT-26) | The `regionCommitCalls` comment says it counts the Pass-1 call only (before the call, so also calls that return no candidate, and again on the sparse-admission rerun); the Pass-2 and Pass-2b calls, whose winners also reach `.ours.json`, are not counted. The twin comment at `regionanalyzer.cpp` (the `OI-168 Task B` comment above the Pass-1 bump) lies outside B4's files. | held (partly fixed in B4-1; the regionanalyzer.cpp part lies outside B4's files) |
| H-7.1-4 (DT-9) | The comments on `gateISwapDiffers` / `gateLSwapDiffers` and the top comment's "that is the per-gate attribution of any committed-chord flip" rewritten to say what is counted: once per candidate in the gate's loop at which the two predicates differ and the gate's other conditions pass; at least the number of gate evaluations whose swap decision differs, and more when the predicate in use says not diatonic at the first such candidate and the loop goes on. | fixed |
| H-7.1-5 (DT-6) | Nothing: the re-typed conditions are in `postscoringgates.cpp`. | held (fix lies in postscoringgates.cpp) |
| H-7.1-7 (DT-23) | Nothing: the fix (a message when the probe file cannot be opened) is a behavior change; the brief allows none and names no test folder. | held |
| H-7.1-8 (DT-25) | The header's switch line gains where batch_analyze writes the file (its standard single-score path only; `--joint-inference` and the five joint corpus drivers return before it). The contract-document listing itself lies in batch_analyze's help text, `BUILD_AND_TEST.md` and `tools/REPRODUCIBILITY.md`, none of them B4's. | held (fix lies outside B4's files) |

Expected effect: neutral. No a8 figure, no analysis output, no golden, no snapshot and no other tool's recorded figure
moves (the change is inside C++ comments only; the token stream with comments removed is identical, which a scratchpad
script will check). The session's build and the three suites should give the same lines as at the landing.
