# X — notes (as returned by piece X, run 9; saved by the session)

- X-1 (`src/composing/tests/section_record_adapter_tests.cpp`): one shared, `const` pb_chorale score and record
  (`sharedPbChorale()`, a function-local `static const`), read by MapsRecordFields…, WindowSelects… and
  NullScoreAndDegenerate…; every `ASSERT_TRUE(sc)` / `ASSERT_TRUE(rec.ok)` kept; the score is never deleted (gmain.cpp
  tears the modules down before static destruction). Closes run 8's `R_audit.md` row 11.
- X-2 (`tools/test_batch_analyze_B5.py`): `fullspine()` keeps each parsed dump keyed by the executable and the argument
  list without the output path; only all-string argument lists are kept or reused (never `--param-override <Path>`);
  each reuse returns a deep copy. Line 152 reuses 123; lines 154 and 256 reuse 126. None was a deliberate repeat (the
  script's comments and its three commits `54cdc0575d`, `480ea71a76`, `a83614ca86`). Closes `R_audit.md` row 16.
- Assertion counts (X's `count_assertions.py`), before (HEAD) and after:

| File | Before | After |
|---|---|---|
| `section_record_adapter_tests.cpp`: `EXPECT_*`/`ASSERT_*` | 72 | 72 |
| `test_batch_analyze_B5.py`: `raise AssertionError` | 40 | 40 |
| `test_batch_analyze_B5.py`: `assert` | 0 | 0 |

- Left out of scope: B5 also repeats `--dump-param-defaults` with no override three times (a parameter dump, not a
  score analysis).
- Trade-off for the reviewers: the plain and no-override fullspine dumps are no longer run twice; the script never
  claimed determinism (act 2's repeat establishes it).
