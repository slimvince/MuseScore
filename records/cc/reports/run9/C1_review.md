# Review C1 — run 9, act 4a step 4: the two-line correction of S-1's test

Reviewer C1, read-only. Inputs read: `S/run8_S-1.patch`, `S/S-1.patch`, `S/patch_diff.txt`, `S/test_before.txt`,
`S/test_after.txt`, `S/suite_S1.log`, `S/suite_S1/test_batch_analyze_span_study.txt`,
`records/cc/reports/run8/held/S-1.md`, and the instruction's §1 rule 5 (last sentence) and act 4a.

Line references: "P:n" is line n of `S/S-1.patch`; "R8:n" is line n of `S/run8_S-1.patch`; "T:n" is line n of the
new file `tools/test_batch_analyze_span_study.py` (its hunk starts at P:1184, so T:n = P:(n+1184); this agrees with
the tracebacks: run 8's `line 269, in check_facts` = P:1453, and `test_before.txt`'s `line 287, in main` = P:1471).

`S/patch_diff.txt` lines 3–9: the two patches differ in exactly two lines, `REMOVED 2 ADDED 2`, both inside
`check_facts`: P:1442 / R8:1442 and P:1453 / R8:1453.

## 1. Was run 8's failure (`KeyError: 'factFields'` in `check_facts`) the test's mistake and not the tool's?

**Yes.**

- Where `header` came from in run 8: `main` gets `header, rows = check_measures(exe, score, tmp)` (P:1471 = T:287),
  and `check_measures` runs the **measures** mode (`{"mode": "measures"}`, P:1320) and returns that run's
  `check_header(lines, "measures")` (P:1321, P:1332). `main` passes that same `header` to `check_facts` (P:1476 =
  T:292). Run 8's line R8:1453 then read `header["factFields"]` — a field of the measures header.
- What the tool writes: `runSpanStudy` builds one header per run (P:986–1021). The common fields (`type`, `tool`,
  `mode`, `stem`, `source`, `nEvents`, `nNotes`, `sigFifths`, `declaredMode`, `decodeThreads`, `segCap`,
  `measureMin`, `measureMax`, `measuresMonotone`, `keySignatureChanges`, `capSelectionS`, `capScoreS`, `adapterMs`)
  are written for every mode (P:988–1007); the mode-specific tail is `growth` → `readingIdentity`… (P:1008–1010),
  **`facts` → `factFields` and `noteFields` (P:1011–1012)**, `fixed-window` → `spans` (P:1013–1019). The `measures`
  mode has no branch, so its header carries no `factFields`. That is the documented and intended layout: the facts
  header documents the facts rows' field order (P:554–559, `kSpanStudyFactFields`, 14 names).
- So the measures header lacking `factFields` is the tool behaving as written; a `KeyError` on it is the test reading
  the wrong header. Run 8 itself called `check_header(lines, "facts")` (R8:1442) — which returns the facts header
  (P:1308, P:1316) — and discarded the return value. Run 8's hold record says the same
  (`records/cc/reports/run8/held/S-1.md` lines 16–24), and records that cases 1 to 7 passed on the built patch.
- Nothing in the tool is wrong at this point: the after-run (question 3) shows the facts header does carry
  `factFields` and its length equals the event rows' length. Cross-check by reading: `kSpanStudyFactFields` has 14
  names (P:555–557: event, start, end, measure, beat, mc, ferm, bassPc, onsetPcs, fermCtx, overlapPcs, approachPcs,
  hasNext, notes), and `spanStudyFactsJson` writes 14 elements per event in that order (P:569–585: index, start,
  end, measure, beat, mc, ferm, bass-or-null, onsetPcs, fermCtx, overlapPcs, approachWindowPcs, hasNext, the notes
  list).

## 2. Does the correction weaken any check?

**No.** Line by line, run 8 (R8) against the correction (P):

| Line | Run 8 | Corrected | Effect |
|---|---|---|---|
| 1442 | `check_header(lines, "facts")` | `facts_header = check_header(lines, "facts")` | The same call with the same arguments; every assertion inside `check_header` (P:1301–1316: first line is the header with `mode == "facts"`, second line `measures`, last line `end` with `exit` 0, the 14 required fields, `stem`, `nEvents > 0`, `segCap == 4`) runs exactly as before. Only the return value, formerly discarded, is now kept. |
| 1453 | `if len(s["events"][0]) != len(header["factFields"]):` | `if len(s["events"][0]) != len(facts_header["factFields"]):` | The same comparison and the same `raise` (P:1454, unchanged). Only the source of the expected length changes, from the measures header (which never has the field, so the line could only crash) to the header of the facts run under test (P:1438, the field written at P:1012). |

- No assertion removed: every other line of `check_facts` (P:1435–1454) is byte-identical to R8:1435–1454
  (`patch_diff.txt` lists only the two lines), and the rest of the patch, including all C++, is identical.
- Not loosened: the comparison operator, the operands' shape (`len` of the first event row against `len` of a field
  list) and the error message are unchanged.
- Not vacuous: `facts_header["factFields"]` is a hard key access — a facts header without the field still raises
  (`KeyError`), so a tool that stopped writing it would still fail the test. The expected value comes from the tool's
  own header, not a constant the test chose; that is the run-8 design (it read "the documented fields" from a header),
  now pointed at the header that documents them. The loop is not empty either: P:1448 asserts `spans` is non-empty
  and ends with the whole score before the loop at P:1450 runs, and `s["events"][0]` would raise `IndexError` on an
  empty span.
- A note, not a weakening and not introduced by the correction: P:1445 still compares the whole-Piece event
  numbering against `header["nEvents"]` from the measures run. That is sound because `nEvents` is written
  mode-independently from `fx.piece.events.size()` (P:977, P:989), and it is unchanged from run 8 (R8:1445). The
  length check compares counts only, not field names — also unchanged from run 8.

## 3. Does the test now exercise the facts mode's header?

**Yes.**

- `check_facts` is reached unconditionally: `main` (P:1457–1479) runs, inside one `with` block and with no branch,
  `check_off_by_default`, `check_refusals`, `check_measures`, `check_growth`, `check_selection_cap`,
  `check_score_cap`, `check_fixed_window`, then `check_facts(exe, score, tmp, rows, header)` (P:1469–1476), and only
  after that prints `batch_analyze --span-study checks passed` (P:1478) and returns 0. Each `check_*` raises on
  failure; none returns early past a later one.
- The corrected line reads a header the facts run itself returned: `lines = span_study(..., "facts", request)` with
  `request = {"mode": "facts", ...}` (P:1437–1438); `check_header(lines, "facts")` asserts `lines[0]["type"] ==
  "header"` and `lines[0]["mode"] == "facts"` (P:1302) and returns `lines[0]` (P:1308, P:1316); that is
  `facts_header`, read at P:1453.
- Evidence it ran: `S/test_after.txt` line 1 and `S/suite_S1/test_batch_analyze_span_study.txt` line 1 are
  `batch_analyze --span-study checks passed`, which is printed only after `check_facts` returned (P:1476, P:1478);
  `S/suite_S1.log` line 20, `test_batch_analyze_span_study: exit 0 97.3s`, and line 21, `FAILED: []`. So both
  corrected lines ran on the built patch without a `KeyError` and without the length assertion firing.
- Before: `S/test_before.txt` lines 5–14 fail in `check_measures` (case 3) with `ERROR: unknown option
  '--span-study'`, at T:287 before `check_facts` (T:292) is reached. That satisfies rule 5's "still fail on the code
  before"; as the brief says, only the after-run exercises the corrected lines, and it does.

## Scope note

The correction touches only the test file the patch itself adds (`patch_diff.txt`), as rule 5's last sentence
requires. Out of my scope and not affected by the correction: `check_header` still requires `decodeThreads` (P:1309);
under rule 1 that expectation is F's to remove later, together with P5.

VERDICT: CONFIRM — run 8's `KeyError` came from the test reading `factFields` off the measures-mode header, which by
design (P:1008–1019) has no such field. The two changed lines keep every assertion and only send the length check to
the facts run's own header (P:1442, P:1453). `check_facts` runs unconditionally in `main`, and the after-run passed
through it (`test_after.txt`; `suite_S1.log` line 20).
