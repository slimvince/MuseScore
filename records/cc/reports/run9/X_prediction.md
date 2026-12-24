# X — prediction (written before any change or measurement)

Piece X of run 9; landing c38c69fcb2271e6083b9a0dd8ac5c35f7ef3f8a5; worktree C:/w9/X (HEAD verified = the landing).

## What I will change

- **X-1** (`src/composing/tests/section_record_adapter_tests.cpp`): the three tests that produce the
  `pb_chorale.mscx` default record (`MapsRecordFieldsFaithfullyOverTheWholeSpan`,
  `WindowSelectsOverlappingSegmentsUnclipped`, `NullScoreAndDegenerateWindowReturnEmpty`) read one shared,
  `const` score+record from a function-local static accessor (made on first use, so each test passes alone
  under `--gtest_filter`), instead of each reading the score and producing the record. Test names, suite
  name and every `EXPECT_*`/`ASSERT_*` stay; only the `readScore`/`produceNotationRecord` lines and the
  `delete sc;` lines go. The five record-free tests (Display*, Nashville*) are untouched and do not
  trigger the shared produce.
- **X-2** (`tools/test_batch_analyze_B5.py`): `fullspine()` keeps the parsed dump of each command it ran,
  keyed by the batch_analyze path and the argument list minus the output path; only argument lists made of
  plain strings (no file argument) are kept or reused. The three repeats the brief names (line 152 =
  line 123; lines 154 and 256 = line 126) then read the first dump instead of running again. No other
  call changes (the `--param-override` calls pass a file `Path`, so they are never reused).

## Premises

1. composing_tests runs as ONE process in the suite (so a static shared across tests saves time):
   **verified** — `records/cc/reports/run8/G0_start_lines.md` line 9 (one composing_tests run, 1192 tests).
2. The adapter and the tests do not change the score or the record: **verified** —
   `sectionrecordadapter.h:106-110` takes `const Score*` and `const NotationRecord&`; the tests only read
   `rec.record`.
3. Deleting the score at static destruction would be unsafe: **verified** — `muse/framework/testing/gmain.cpp:89-91`
   calls `Environment::deinit()` after `RUN_ALL_TESTS()`, which runs `composing_se`'s deinit
   (`src/composing/tests/environment.cpp:72-81`, deletes the configuration mock) and destroys the modules;
   static destructors run after `main` returns. So the shared score is never deleted (process lifetime).
4. No other composing test reads an absolute value of `notationRecordProduceCount()`: **verified** —
   `git grep` finds its users only in `src/notation/tests/` (another binary), each taking a before/after delta.
5. The B5 repeats were not deliberate: **verified** by reading — the docstring states no determinism check;
   `git log -p` (3 commits, 54cdc0575d, 480ea71a76, a83614ca86, all with empty bodies) shows each check was
   added self-contained in its own commit; the only run-to-run remark is the WALL_TIME_KEYS comment, which
   strips the fields that differ. Determinism of the analysis is established elsewhere (run 8 R_audit row 11:
   act 2's repeat 705/705).
6. Every output path in B5 is unique (no later command writes a reused path): **verified** by reading the
   26 `tmp / "..."` names.
7. The time saved: **unverified** (estimates from run 8 R_audit rows 11 and 16).

## What I expect

- Assertion counts (my count by reading, to be confirmed by a scratch counting script):
  C++ 72 `EXPECT_*`/`ASSERT_*` calls before and 72 after; Python 40 `raise AssertionError`, 0 `assert`
  statements, before and after.
- Both patches neutral: no behavior of the code under test changes; no analysis output, a8 figure or golden moves.
- Time: SectionRecordAdapterTests about 8 s less per suite run (2 of 3 produces + reads removed; each test
  ~4 s in run 8); test_batch_analyze_B5.py about 13 s less (3 of 17 score analyses, 76.1 s total). Not
  measured by me (no build, no analysis process); act 7 times them.
- Each of the three C++ tests passes alone; B5 prints `batch_analyze B5 checks passed (6)`.
