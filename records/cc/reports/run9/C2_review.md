# Review C2 — run 9, act 4a step 4: the two-line correction of S-1's test

Reviewer C2, read-only. Inputs read: `S/run8_S-1.patch`, `S/S-1.patch`, `S/patch_diff.txt`, `S/test_before.txt`,
`S/test_after.txt`, `S/suite_S1/test_batch_analyze_span_study.txt`, `S/suite_S1/summary.md`, run 8's hold record
`records/cc/reports/run8/held/S-1.md`, the committed copies `records/cc/reports/run8/S_S-1.patch`,
`records/cc/reports/run8/held/S-1.patch` and `records/cowork/fix_plan/run9_S-1_corrected.patch`. Line numbers below
are lines of `S/S-1.patch` unless stated; a test-file line N is patch line N + 1184 (the hunk `@@ -0,0 +1,299 @@` starts
at patch line 1185).

**The change under review** (`S/patch_diff.txt` lines 3–8; the same two lines appear in the committed patches, Grep:
`S_S-1.patch` and `held/S-1.patch` lines 1442/1453 hold the old text, `run9_S-1_corrected.patch` lines 1442/1453 the new):

| patch line | run 8 (held) | run 9 (corrected) |
|---|---|---|
| 1442 | `check_header(lines, "facts")` | `facts_header = check_header(lines, "facts")` |
| 1453 | `if len(s["events"][0]) != len(header["factFields"]):` | `if len(s["events"][0]) != len(facts_header["factFields"]):` |

`patch_diff.txt` line 9: `REMOVED 2 ADDED 2`; nothing else in either file differs.

## 1. Was run 8's failure the test's mistake, not the tool's? — Yes.

- Run 8's failure (held record lines 11–13): `test_batch_analyze_span_study.py, line 269, in check_facts` /
  `len(header["factFields"])` / `KeyError: 'factFields'`. Test-file line 269 = patch line 1453, the old second line.
- Where `header` comes from: `main` line 1471 `header, rows = check_measures(exe, score, tmp)`, and line 1476 passes that
  same `header` to `check_facts`. `check_measures` (1319–1332) runs the **measures** mode (1320 `{"mode": "measures"}`)
  and returns `check_header(lines, "measures")`, i.e. the measures run's line 0 (1308, 1316).
- What the tool writes: `runSpanStudy` builds one header per run (988–1021). The common fields (988–1007) do not include
  `factFields`; it is added **only** in `else if (req.mode == "facts")` (1011–1012:
  `h << ",\"factFields\":" << kSpanStudyFactFields << ",\"noteFields\":" << kSpanStudyNoteFields;`). The measures mode
  takes none of the three branches (1008, 1011, 1013), so its header has no `factFields` by design. A `KeyError` on the
  measures header is therefore the expected behavior of the tool, not a defect.
- The tool's documented output (115–116: `"header", "measures", the mode's lines ... "facts" for facts, then "end"`)
  makes the header per-mode; the test read a field of one mode's header from another mode's header. The facts run's
  own header was already being fetched (old 1442) and its return value discarded.
- Cases 1–7 passed on the built patch in run 8 (held record lines 16–18), and the full suite otherwise held (line 7–8);
  the only failure was the new test's own line. The defect is in the test.

## 2. Does the correction weaken any check? — No.

Line by line, `check_facts` (1435–1454), before vs after:

- 1436–1441 (selection, two facts runs, `strip_ms` identity): identical.
- 1442: before, `check_header(lines, "facts")` ran all its assertions (1302–1315: line 0 is a header of mode "facts",
  line 1 is the measure table, last line is `end` with exit 0, the 14 common fields present, `stem`/`nEvents`/`segCap`
  values) and discarded the result. After, the same call with the same arguments runs the same assertions; only the
  return value is now bound. No assertion removed or changed.
- 1443–1452 (whole-Piece facts line, spans k = 0, 1, ... up to whole, each span numbering its events eventLo..eventHi):
  identical text.
- 1453–1454: the comparison operator (`!=`), its left side (`len(s["events"][0])`), its raise and message are unchanged;
  only the dictionary the expected length is read from changes, from the measures header (where the key never exists,
  so the check could never succeed) to the facts header (where the C++ writes it). Not loosened: it still demands
  exact equality with the documented field count. Not vacuous: `kSpanStudyFactFields` (555–557) lists 14 names
  (event, start, end, measure, beat, mc, ferm, bassPc, onsetPcs, fermCtx, overlapPcs, approachPcs, hasNext, notes), and
  `spanStudyFactsJson` (566–585) writes exactly 14 elements per event row (569–578, then the notes array 578–585), so
  the check compares two independently written quantities that would disagree if either changed.
- The loop over `spans` is guaranteed to run at least once: 1448 raises if `spans` is empty, so the corrected
  comparison is evaluated on a real span on every passing run.

Observations that are unchanged by the correction (not weakenings, recorded for completeness): 1453 checks only the
first event of each span (`s["events"][0]`), as it did in run 8; and 1445 still reads `header["nEvents"]` from the
measures header — both headers write `nEvents` from the same `fx.piece.events.size()` (977, 989) on the same score, so
this is equivalent, and it is text the correction did not touch.

## 3. Does the test now exercise the facts mode's header? — Yes.

- `main` (1457–1479) calls the eight cases in a straight sequence inside one `with` block (1469–1476) with no condition,
  early return or `try`; each case raises `AssertionError` on failure. `check_facts` (1476) is the last call before
  `print("batch_analyze --span-study checks passed")` (1478) and `return 0`. That line can be printed only if
  `check_facts` returned without raising.
- `facts_header` is `check_header(lines, "facts")`'s return value, and `check_header` returns `lines[0]` (1308, 1316)
  after asserting `lines[0]["type"] == "header"` and `lines[0]["mode"] == "facts"` (1302). `lines` is the output of
  the facts-mode run made in `check_facts` itself (1438, request `{"mode": "facts", ...}` at 1437). So the corrected
  line reads the header that the facts run returned, not a header from another run.
- The pass after: `S/test_after.txt` line 1 and `S/suite_S1/test_batch_analyze_span_study.txt` line 1 both read
  `batch_analyze --span-study checks passed`; `S/suite_S1/summary.md` line 22 records exit 0 for
  `test_batch_analyze_span_study`. So on the built patch both corrected lines ran and the field-count check held.
- The run on the code before (`S/test_before.txt` lines 5–14) stops at case 3 (`check_measures`, 1320/1471) with
  `ERROR: unknown option '--span-study'`, exit 1 — the test fails on the code before, as act 4a step 2 requires, but
  before `check_facts` is reached, so the corrected lines are shown exercised only by the pass after. That is as the
  brief states and is sufficient: the before-run proves the test fails without the tool; the after-run proves the
  corrected lines run and pass with it.

VERDICT: CONFIRM — run 8's `KeyError` came from the test reading `factFields` from the measures header, which by the
tool's design (patch lines 1008–1012) carries no such field; the correction binds the facts run's own header (already
asserted by `check_header`) and compares against it with the same exact-equality check, removing or loosening nothing;
and the after-run's pass line proves `check_facts`, including both corrected lines, ran to completion.
