# V2: review of run 9's commits (act 8)

Reviewer V2, read-only. The commits reviewed, on master, from the start commit `215d336a73`: landing `c38c69fcb2`,
S-1 `bdf3cbe4eb`, X-2 `0fbfbcb0fd`, X-1 `b08cd64a39`, F-1 `4df1072099`. T-1 was held. Every git check below used
`git -C C:/s/MS` on explicit hashes. The scratchpad files were read with the Read and Grep tools. I ran no analysis
process or test executable, built nothing and committed nothing.

## First-kind points

**None.** No commit changes a file outside its piece's list. The landed S-1 patch was committed with the same
content. The one required behavior test fails on the code before. Every output that must stay unchanged did stay
unchanged in the evidence. F leaves no reader of the thread count. Neither of X's patches drops an assertion.

## The checks, with evidence

### 1. Each commit changes only its listed files

`git show --stat` for each commit:

| Commit | Files changed | Instruction's list | Verdict |
|---|---|---|---|
| `c38c69fcb2` landing | 29: the 28 paths of first check 5's table and the instruction | check 5's table and this instruction | equal. Each of the 29 committed blobs (`git rev-parse c38c69fcb2:<path>`) equals the table's blob. The instruction's blob is `7c80d7cb7d…`, check 4's hash |
| `bdf3cbe4eb` S-1 | `tools/batch_analyze.cpp`, `tools/test_batch_analyze_span_study.py` (new) | rule 1, act 4a | equal |
| `0fbfbcb0fd` X-2 | `tools/test_batch_analyze_B5.py` | X's heading | inside the list |
| `b08cd64a39` X-1 | `src/composing/tests/section_record_adapter_tests.cpp` | X's heading | inside the list |
| `4df1072099` F-1 | `jointdecoder.cpp`, `jointdecoder.h`, `src/composing/tests/CMakeLists.txt`, `joint_parallel_decode_tests.cpp` (deleted), `tools/batch_analyze.cpp`, `tools/test_batch_analyze_span_study.py` | F's heading (the same six) | equal |

No commit after the landing touches `tools/audit/claude_md_finer_archive.json`, `open_items/`, `docs/`, the
decisions register or any golden file.

**Each commit equals its patch.** I compared the pre-image and post-image blob hashes in each patch's `index` lines
with the committed blobs:
- X-1.patch: `8db212478f..fedf7a9f89`, the same as `0fbfbcb0fd` and `b08cd64a39`.
- X-2.patch: `88104969a3..29864caf87`, the same as `bdf3cbe4eb` and `0fbfbcb0fd`.
- F-1.patch: all six files' pre-image and post-image blobs equal `b08cd64a39`'s and `4df1072099`'s, for example
  `jointdecoder.cpp 3aa950c484..96cad6f932` and `batch_analyze.cpp 01436f23d2..b03883f54f`.

**S-1 equals the landed patch.** I diffed `git show c38c69fcb2:records/cowork/fix_plan/run9_S-1_corrected.patch`
against `git diff --binary c38c69fcb2 bdf3cbe4eb`, after CR→LF on both sides. Every added line is the same. The only
differences are:
- the hunk line numbers in `batch_analyze.cpp`, all +52 (the patch was made on run 8's base `8f96a64196`, and the
  landing has `044c75e57b`);
- the two `index` lines (see second-kind point 1).

The two patches (run 8's and run 9's) differ in exactly the two lines of `check_facts`
(`git show c38c69fcb2:records/cc/reports/run8/S_S-1.patch` diffed against the corrected patch). This agrees with
`S/patch_diff.txt`.

### 2. The behavior test fails on the code before (S-1)

`S/test_before.txt`: the test file alone, run against the start build (`c:\s\MS\tools\…`), exits on an
`AssertionError` in `check_measures`, the first `--span-study` call: `measures: exit 1 != 0` /
`ERROR: unknown option '--span-study'`. It fails as required, before the corrected lines run.

`S/test_after.txt`: `batch_analyze --span-study checks passed`.

The restore is shown by `S/changed_after_restore1.txt`: neither of S-1's paths is listed. C1 and C2 both end with
`VERDICT: CONFIRM`.

X-1, X-2 and F-1 add no behavior test. X's patches are test-only. F's brief rules out a new test because the outputs
must stay unchanged.

### 3. The outputs that must stay unchanged

**The suite counts** (each `summary.md` against `G0/suite_start/summary.md`):

| State | composing | notation | snapshot shards | B1/B2-2/B3/B5/empty/regressions/writers | tools/tests | dcml | span study |
|---|---|---|---|---|---|---|---|
| start | 1192 / 103 suites | 77 run, 73 passed, 4 skipped | 14 run, 13 passed, 1 skipped | all pass, B1 (5), B5 (6) | 513 OK | 4 OK | — |
| S-1 | 1192 / 103 | same | same | same | 513 | 4 | passed |
| X-2 | 1192 / 103 | same | same | same, B5 (6) | 513 | 4 | passed |
| X-1 | 1192 / 103 | same | same | same | 513 | 4 | passed |
| F-1 | **1189 / 102** | same | same | same | 513 | 4 | passed |

F-1 ran 1189 = 1192 − 3, the three `JointParallelDecodeTests` tests. That suite lived only in the deleted file, so
there are 102 suites. Every other line is equal.

X-1 alone: `x1_alone_*.txt`, each `[  PASSED  ] 1 test.` `x1_suite_filter.txt`: `[  PASSED  ] 8 tests.`

**The passes** (`cmp_*_joint.txt`, `cmp_*_legacy.txt`, each against act 2's `F/start/baroque` and
`F/start_legacy/baroque`):

| Patch | Joint pass | Legacy pass |
|---|---|---|
| S-1 | 705/705 EQUAL | 705/705 EQUAL |
| X-1 | 705/705 EQUAL | 705/705 EQUAL |
| F-1 | 705/705 EQUAL | 705/705 EQUAL |

In each, only A 0 and only B 0.

**a8:**
- `S/cmp_S1_a8.txt`: a8_start against a8_S1, 16/16 IDENTICAL.
- `X/session/cmp_a8_X2.txt`: a8_S1 against a8_X2, 16/16 IDENTICAL. This is the a8 of the state X-2 lands on, as act 4b
  step 3 asks.

**The dump command** (`R/runs/cmp_base1_*.txt`): base2, S1, X1, F1, control and old are each `20 (A 20, B 20)`,
0 differing, `VERDICT: IDENTICAL`.
- base1 and base2 have the same executable (sha256 `c23398916ad5…`), so the command is established.
- S1's executable is `ed84c816f3af…` and F1's is `b3bea08b2572…`. So each comparison ran the patched build.

**The three-preset check** (`F/session/final_presets_check.txt`): F-1's Baroque, Jazz and Default each hold 352
`.ours.json`. All three have the same set of names, 352 are equal once `"preset"` is removed, there are 0
differences, and `[705, 705, 705] same names: True`.

### 4. F leaves no reader of the removed thread count

`git grep -n -e decodeThreadCount -e setDecodeThreadCount -e MUSE_JOINT_DECODE_THREADS -e ContentScoringPool -e
decodeContentScoreCount -e decodeWorkerBatchCount -e segmentContentScoreOf -e decodeThreads 4df1072099 -- src tools`
finds nothing (exit 1). This search includes `tools/audit/`.

Run over the whole tree at `4df1072099`, the same search finds only records and the open-items text:
- `OPEN_ITEMS.md`, `open_items/OI-426.md`;
- the run 8 and run 9 instructions, run 7's report and `records/cc/reports/run7/P5_prediction.md`;
- `records/cc/reports/run8/{D_findings, D_joint_table, P_prediction, R_act7_lines, R_audit, S_commands}.md`,
  `P_profile.patch`, `S_S-1.patch`, `held/S-1.patch`, `S_tools/run_span_study.py`;
- `records/cowork/fix_plan/run9_S-1_corrected.patch`.

The same search terms are all of P5's added functions (`git show 38e4a290b0` lists `ContentScoringPool`,
`decodeThreadCount`, `setDecodeThreadCount`, `decodeContentScoreCount`, `decodeWorkerBatchCount`,
`segmentContentScoreOf`, and the `getenv`/`strtol` read of the variable). No `P5`, `remedy 5` or `(run 7, P5)` comment
is left in `src/composing` or `tools/batch_analyze.cpp`. The remaining `OI-387` comments are remedy 4's.

### 5. The decoder files are byte-identical to `38e4a290b0^`

`git diff --stat 38e4a290b0^ 4df1072099 -- jointdecoder.cpp jointdecoder.h` is empty (exit 0). The blobs:

| File | `38e4a290b0^` | `4df1072099` |
|---|---|---|
| `jointdecoder.cpp` | `96cad6f932…` | `96cad6f932…` |
| `jointdecoder.h` | `7983bedc83…` | `7983bedc83…` |
| `src/composing/tests/CMakeLists.txt` | `4cf7cec809…` | `4cf7cec809…` |

`joint_parallel_decode_tests.cpp` is absent at `4df1072099`, and its deleted blob `38bddb6039` is P5's own.
`git log 38e4a290b0..4df1072099` on the four files lists only F-1, so no later commit's change had to be kept (brief
item 4).

### 6. X keeps every assertion

I counted on the committed blobs:

| File | Before | After |
|---|---|---|
| `section_record_adapter_tests.cpp`, `EXPECT_*`/`ASSERT_*` calls | 72 (`bdf3cbe4eb`) | 72 (`b08cd64a39`) |
| `test_batch_analyze_B5.py`, `raise AssertionError` | 40 (`bdf3cbe4eb`) | 40 (`0fbfbcb0fd`) |
| `test_batch_analyze_B5.py`, `assert` statements | 0 | 0 |

These equal X's notes.

**X-1's diff:**
- It replaces the per-test `readScore`/`produceNotationRecord` and the three `delete sc` with a function-local
  `static const SharedPbChorale`.
- Every `ASSERT_TRUE(sc)` and `ASSERT_TRUE(rec.ok)` line is kept.
- Its comment's premises check out. `analyzeSectionFromRecord` takes `const Score*` and `const NotationRecord&`
  (`sectionrecordadapter.h:106-110` at `b08cd64a39`). `muse/framework/testing/gmain.cpp:89-91` calls
  `Environment::deinit()` after `RUN_ALL_TESTS()`, before static destruction.

**X-2's diff:**
- Reuse is keyed on the executable and the arguments without the output path.
- Only all-string flag lists are kept or reused, so `--param-override <Path>` is never reused. Each reuse returns a
  deep copy, parsed right after its own command wrote it.
- At `bdf3cbe4eb` the reused calls are line 152 (from 123) and lines 154 and 256 (from 126).
- No check compares two runs of the same arguments with each other, so a determinism check cannot have become
  trivially true. `git log -p` of the three B5 commits (`54cdc0575d`, `480ea71a76`, `a83614ca86`) contains no
  "twice", "again", "repeat" or "determin…".

### 7. Holding T-1 was right, and its record is accurate

**Right.** With T-1 applied, `gen_retired_subject_moves.py --check` goes from green to red (`T/session/moves_check_head.txt`:
"re-derives…", `moves_check_T1.txt`: "STALE…"). Committing T-1 would therefore turn a standing check red. The fix,
regenerating `tools/audit/decisions/retired_subject_moves.json`, needs a file outside T's heading. Rule 1 says the
decisions register is never changed except in T's named files ("A fix that would need anything on this list is
`held`"), and rule 5 makes a failing check a STOP for the patch. T's own departure from the brief (`verbatim`
`deterministic;`, not `deterministic`) is a second reason not to commit without the user.

**Accurate.** I checked `held/T-1.md` against `T/T-1.patch`, `T/notes.md` and git:
- The patch touches `DECISIONS.md`, `decisions/group_B.md` and `tools/audit/decisions/backbone_decisions.json`. Its
  pre-image blobs `f12b0e2d20`, `3f33105832` and `a7289b8ac4` equal both the landing's and `4df1072099`'s, so "applied
  cleanly on HEAD" holds, and still holds at today's HEAD.
- D-011 is marked `superseded-by` with the ★ USER RULING block. D-681 is added. The pin goes 680 → 681. "Decisions
  recorded" goes 477 → 478, so "the register now has 478 entries" is right.
- `the_live_record` 477 matches T's `rsm_diff.py` finding.
- `gen_decisions_register.py --check` passes (`T/session/gen_check.txt`: "the register matches the data (20 files…)").
- The `verbatim` departure and the two already-red checks are stated as T reported them.
- `retired_subject_moves.json` is unchanged since the landing (`d8f0f11ccc` at both), which matches the restore.

### 8. The commit subjects

- The landing's subject matches act 1's text exactly.
- S-1's matches act 4a step 5's text exactly.
- X-2 and X-1 start `fix (run 9, X): `.
- F-1 starts `perf (run 9, F): `, and its body names the three removed tests and the `decodeThreads` field.
- Each ends with the Co-Authored-By line.
- `origin/master` (local ref) = `4df1072099`.

## Second-kind points

1. **The landed S-1 patch's `index` line for the new test file is stale.** It reads `0000000000..67e4d138c1`, which
   is run 8's blob, copied unchanged when the two lines were corrected. The committed file is `1b8694009e`, which is
   the correct result of the corrected content. The patch's `batch_analyze.cpp` index line names run 8's base too.
   Content is unaffected, since `git apply` matched on context. For the record: "exactly as landed" holds for content,
   not for the index hashes.
2. **The report draft cites `held/T-1.patch`, which does not exist.** `<scratchpad>/held/` holds only `T-1.md`; the
   patch is `<scratchpad>/T/T-1.patch`. Fix the path, or copy the patch there, before act 9.
3. **X-1's passes and dump comparison ran the same `batch_analyze.exe` as S-1's** (sha256 `ed84c816f3af…` in both
   `cmp_base1_S1.txt` and `cmp_base1_X1.txt`). X-1 changes only `composing_tests`, so this is expected. Those runs show
   the binary was untouched rather than proving anything new. Rule 13 asked for them, and they were run.
4. **`commands_run9.md` and E's `run_facts.py` set `MUSE_JOINT_DECODE_THREADS=1`**, as does the committed
   `records/cc/reports/run8/S_tools/run_span_study.py`. The variable is read only by `binS` (S-1's build, before F).
   When the commands are copied into `records/cc/reports/run9/`, one line saying it has no effect from `4df1072099`
   on would keep a later reader from thinking a reader still exists.
5. **One sentence in the draft about D-681 is ambiguous.** In §2 it says "the bare word appears seven times …, and
   with it the checker gains one line drift". That reads as if `deterministic;` caused the drift. It is the brief's
   bare `deterministic` that gains the drift, and `deterministic;` that resolves to line 126.
6. **Cosmetic:** one comment line in X-2's `_FULLSPINE_DUMPS` block runs to about 135 characters, longer than its
   neighbors.
7. **The hold record's re-make advice still holds.** T-1's pre-images are unchanged at HEAD. A re-make needs the same
   patch plus the regenerated `retired_subject_moves.json` in one commit, the brief's or T's `verbatim`, and the
   user's choice on D-030's stale "DIRECTLY CONTRADICTED by D-011" note.
