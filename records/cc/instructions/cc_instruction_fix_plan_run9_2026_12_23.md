# CC instruction: run 9 of the fix plan: the span study (its tool's test corrected), P5 removed, D-011 retired in part, run 7's appended-dump proofs re-proved on the legacy path, the 52 empty DCML movements diagnosed, two test-only savings

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** Every subagent runs on `model: opus`.
> **Parallel by design** (the user's rule of 2026-12-18, 22:28; rules in force §1 item 28). After the first checks, one
> landing commit and act 2's baselines, **five pieces start in one message** (act 3: F, R, E, X, T) while the session
> proves and commits the span study's tool (act 4a) and runs the study (act 6). **Kept in sequence, and why:** the
> C++ patches are applied one at a time in the main tree (one build folder; each commit is proved on the state it
> lands on); the study waits for its tool's commit; the old-state build of act 5 uses a second build folder; the
> timings (act 7) run with nothing else running; two reviewers close the run.
> **What the user decided, and what this run is checked against** (the rulings log
> `records/cowork/rulings/cowork_rulings_log.md`, entry of 2026-12-23 17:52, which lands in act 1, answering
> `records/cowork/fix_plan/surface_run8_rulings_2026_12_23.md`):
> - **Q1 (a):** the decoder's parallel scoring (P5, commit `38e4a290b0`, OI-426) is **removed**, with its thread-count
>   setting and its tests (piece F).
> - **Q2 (a):** D-011's whole-score and no-caching halves are **retired**; "the analysis is deterministic" is kept as its
>   own entry, in the decisions register only (piece T). D-011 reads: *"WHOLE-score decode ONCE; deterministic; NO caching
>   (a later, measured concern — #17's funnel, not built speculatively)."* D-031 (live): *"Whole-score analysis is the
>   degenerate case (selection = score)."* D-030 (live): *"(R1) cost scales with the working span, not the whole score"*.
> - **Q3 (a):** in the bounded-span build, Tune selection and the chord track are greyed out unless a passage or a single
>   note is selected (OI-437). **Not built in this run:** the build waits for the span study's figures (rulings of
>   2026-12-22 18:21: *"run 8 measures first, read-only, then the build"*, and 21:24 to 22:28).
> - **Q4, no objection (Part B):** the span study first, its tool's test corrected in two lines, the correction proved
>   (fails on the code before, passes after) and confirmed by two reviewers before commit (act 4a); the instruction rule
>   for a mistake in a piece's own new test (rule 5's last sentence); run 7's appended-dump proofs re-proved on the legacy
>   path and the proof scheme corrected (R; OI-432); the 52 empty DCML movements diagnosed (E); two test-only savings
>   (X); run 8's register lines and OI-441 (landed in act 1).
> - **Standing:** growing each selection beyond itself for evidence is decided (D-030, D-260 to D-265) and is never
>   presented as an open question; what MuseScore does for an end user is weighed only on the end user's situation
>   (2026-12-23 10:22); D-003 (live; its title): *"Inference is preset-independent; presets are presentation concerns."*
> **The rule for every commit of this run:** a C++ change is committed only if the analysis outputs are unchanged
> (act 2's baselines, rule 12) and the suite holds; a Python or text change only if a fresh a8 is byte-identical to the
> a8 of the state it lands on. Anything that would move an output, an a8 figure or a golden is **held** with its
> figures, for the user.
>
> **Checked before release by the writer:** the register edits pass the four register checks on a clone at
> `215d336a73`; the corrected patch applies there (`git apply --check`) and its test file compiles; every blob below
> was read on the computer after landing.
> **Fresh reader's check:** done 2026-12-23 by three fresh readers (fidelity, measurement validity, executability) and one corrections reader; every first-kind point is corrected.

**This instruction's path** is `records/cc/instructions/cc_instruction_fix_plan_run9_2026_12_23.md`. **Run 8's
instruction** (`records/cc/instructions/cc_instruction_fix_plan_run8_2026_12_23.md`, committed) is cited below for the
span study's design (its §4, piece S, items 1 to 6), which this run does not change.

## 0. Positions

Phase 5 of 5 (the fix plan); group 1 of 5 (measurement) and group 2 of 5 (performance); run 9 of the fix plan; paste 1
of 1 for this run. Pieces: 5 subagent pieces (F, R, E, X, T) and the session's S. Acts: 9.

## 1. Rules (they bind the session and every subagent)

1. **What may change in the repository:** act 1's files, as they are on disk, never edited; S-1 (act 4a:
   `tools/batch_analyze.cpp` and the new `tools/test_batch_analyze_span_study.py`); each committed piece's patch (the
   files its heading in §4 names, new test files under `tools/tests/`); the report and `records/cc/reports/run9/`.
   **Never changed after act 1:** `src/` (except F's and X's named files), `tools/robust_stop/`, `tools/corpus/`,
   `tools/dcml/`, `tools/reports/`, `tools/notation_seams/`, `tools/joint_estimator/`, any golden or snapshot
   expectation, any committed fitted table, weight, calibration map, split registry, fold assignment or baseline JSON,
   `docs/`, `ARCHITECTURE.md` and the other specifications, `STATUS.md`, `OPEN_ITEMS.md`, `open_items/`, and the
   decisions register (except T's named files). No pinned test value is changed, except that F removes P5's tests and
   S-1's `decodeThreads` field expectation (the user's Q1 (a): P5 removed "with its thread-count setting and its tests"). A fix that would need anything on this list is `held` and says why.
2. **Never stage** `tools/audit/claude_md_finer_archive.json` (modified, not yours), any untracked file this
   instruction does not name, or any path not named here. Stage each file by its own path; never `git add -A` or a
   folder.
3. **The working-tree read rule** (`docs/rules/bash_rules.md`, CLAUDE.md): read files with the Read and Grep tools;
   the shell is for `git`, builds, tests, `python` on the scripts this run names or writes (and `python -c` for
   copies), `date`, `mkdir`, `tasklist` and PowerShell `Get-Process`. The hook (D-253) refuses `git status`, `git diff
   … HEAD` and shell reads of working-tree paths: use `python tools/audit/changed_paths.py` where a status is needed,
   and write any helper (hashing, listing, comparing folders, copying) as a scratchpad script that takes paths as
   arguments. **Byte-identity** of a8 files and analysis outputs is compared after replacing CRLF with LF on both
   sides. **Paths read from a command's output are stripped of a trailing carriage return before use.** Every command
   that may return non-zero ends with `; echo "exit:$?"`; large output goes to a scratchpad file, read with the Read
   tool. A run or build that may pass ten minutes starts in the background, its output to a scratchpad file, and is
   waited for until its exit line. Set `PYTHONDONTWRITEBYTECODE=1` for every Python run.
4. **A search for a caller, reader or writer** uses `git grep` (the Grep tool hides the nine tracked `tools/cc_*`
   files), over `src/` and `tools/` (outside `tools/audit/`, unless a brief names it).
5. **A surprise is a STOP for its patch or measurement, not for the run** (#13): a patch that does not apply, a build
   that fails, a test that fails, a file outside its list, an instrument that fails its own validation, or code that
   contradicts a premise stated here. **The restore:** `git checkout HEAD -- <path>` per changed path; for each new
   file `git rm --cached -q -- <path>` if staged, then `os.remove` by a scratchpad script; then `git diff --cached
   --name-only` and `changed_paths.py` show none of its paths; for a C++ patch, rebuild the targets of first check 8 and
   confirm the suite's lines equal the last committed ones. It is recorded as **held** (or, for a measurement, as
   **not established**) with what it found, and the session goes on. A conflict is any output line containing `with
   conflicts`, or any record of `changed_paths.py`'s output whose two-character status code contains `U`. **On any
   STOP for the run after act 2**, remove every worktree under `C:/w9/`, `git worktree prune`, and remove `C:/w9` and
   `C:/b9`. **A STOP for the run:** a first check that fails, the landing failing, or the start state's suite failing.
   **A mistake in a piece's own new test** (the user's Q4 of 17:52; a bar this instruction sets for itself): when a
   patch's only failure is in a test file the patch itself adds, and reading shows the mistake is in the test, not in
   the code it tests, one fresh subagent (`model: opus`) gets the brief, the patch, the failure and HEAD and corrects
   only that test file; the corrected test must still fail on the code before and pass after; two fresh reviewers
   (`model: opus`, in one message) each confirm in writing that the failure was the test's and that the correction
   weakens no check, before the commit; the report shows the corrected lines. Any other failing test is held as above.
6. **Subagents.** Start each with the Agent tool, `model: opus`; act 3's five in one message; act 4a's two reviewers in
   one message; act 8's two in one message. Give each only: its piece's name; the landing's hash; this instruction's
   path (`C:\s\MS\records\cc\instructions\cc_instruction_fix_plan_run9_2026_12_23.md`); the absolute paths of its
   scratch folder `<scratchpad>/<piece>/` and, for a code piece, its worktree `C:/w9/<piece>` (forward slashes
   everywhere); **R** also gets `<scratchpad>/F/sample20.txt`; **E** also gets `<scratchpad>/F/start/` and the path of
   run 8's `records/cc/reports/run8/D_joint_table.md`; reviewers get what their act names. It reads this instruction's
   §1, its own brief in §4 (find the heading `### <piece> —` with the Grep tool, then read to the next heading with the
   Read tool's offset and limit), and what its brief names.
   - **Before it changes or measures anything** it writes `<scratchpad>/<piece>/prediction.md` (#17b): what it will
     change or measure, its premises (each marked verified, with the evidence, or unverified), and what it expects to
     find, with figures where it can; it does not edit that file afterwards.
   - **It never writes in the main tree** (`C:\s\MS`), never commits there and never pushes. **It does not build** (the
     session builds). **Its load quota** (rule 10): F, X and T run no analysis process; R one at a time, for its item 2 check only; E one
     at a time. It runs only
     `<scratchpad>/bin/`'s executables, never `ninja_build_rel`'s. Every command uses absolute paths or `git -C`; a
     background shell first changes to the piece's scratch folder. Rule 9 applies to its runs too.
   - **It returns only:** its patches `<scratchpad>/<piece>/<piece>-<n>.patch`, in order, each with a one-line
     subject, the files it touches, the items it closes, whether it is neutral, and the commands that prove it (each
     writes nowhere but `<scratchpad>`); its findings files; the path of its prediction; any STOP; its notes.
   - **Its patch:** `git -C <worktree> add -N <each new file>` then `git -C <worktree> diff --binary <base> > <patch>`.
   - **Tests:** a fix that changes behavior gets a test in a new file and says what the test gives on the code before
     (it must fail there) and after.
   - **The worktrees hold no ignored data** (`tools/corpus/`, `tools/dcml/`, `tools/reports/`, the When in Rome
     clone): a piece may **read** them in the main tree, writing only under `<scratchpad>/<piece>/`.
7. **Words.** American English. Name a function, type or field only after reading its declaration.
8. **Every commit** is pushed at once, and the refs are checked (`git rev-parse HEAD` equals `git rev-parse
   origin/master`).
9. **`run_bach_preset.py` writes a report into `tools/reports/`** on every run. After each run of it, by the session
   or a piece, a scratchpad script moves every `tools/reports/bach_*.json` not in the start listing into the run's own
   scratch folder, before any listing is compared; the report says how many were moved. `run_validation.py` is run
   only with `--output` under `<scratchpad>`.
10. **Load:** at most **K** analysis processes run at once across the whole session, counting every
    `batch_analyze.exe` and test executable, the pieces' quotas (rule 6) included; `run_bach_preset.py` is run with
    `PYTHON_CPU_COUNT` set to the processes it may use (run 8's departure 1: it otherwise starts one per processor).
    Before each build, no process from `ninja_build_rel` is alive (PowerShell `Get-Process | Where-Object Path -like
    '*ninja_build_rel*'`). A timing is valid only when nothing else runs; every other figure records the load it ran
    under.
11. **The analysis is run on the whole score only where a step here says so explicitly** (the baselines, the proofs and
    the suite, the three-preset check once, the study's reference decodes and validation, E's runs on the 52 and its
    establishment, act 5's two states, and act 7's timing runs). Every such run is listed in the report's §6 with its
    wall time.
12. **What is compared** wherever this instruction says the outputs are unchanged: every `*.ours.json` (and
    `*.music21.json`, if written) byte for byte after CRLF→LF, and the same set of file names; `corpus_manifest.json`
    after removing its `timestamp`, `git_hash`, `batch_analyze` (exe) and `joint_inference_dir` fields (run 8's
    departure 2); the `--dump-fullspine` outputs after removing `wallTimeLegacyMs`, `wallTimeDecodeMs` and the
    manifest's per-file `sha256` and `size` for them; against the committed `tools/corpus/<preset>/` manifest, also
    without its `inference_arm_*` fields; the **legacy dump outputs** (R's command) after removing every field R names
    as a timing; everything else strictly.
13. **The proof scheme of this run** (OI-432; replaces run 7's and run 8's dump passes, which under `--joint-inference`
    compare only the ordinary output): each C++ patch is proved by the suite, **one** Baroque joint pass, the Baroque
    legacy pass, and **R's legacy dump command** (the five appended-dump options without `--joint-inference`, on the
    20 chorales), each against act 2's baselines and act 4a's legacy dump baseline; Jazz and Default joint passes once
    after the last C++ commit (D-003); Python and text patches by the suite and a8 only.

## 2. Reads and first checks

**Reads (the session, before act 1):** `CLAUDE.md` and `STATUS.md`; this instruction whole;
`docs/rules/bash_rules.md`; block (A) of `docs/rules/gate_and_preset_policy.md`; `BUILD_AND_TEST.md`; run 8's
instruction §4 piece S; run 8's report §2, §4, §8 and §9; `records/cc/reports/run8/held/S-1.md`,
`records/cc/reports/run8/S_commands.md`, `records/cc/reports/run8/R_audit.md`; `open_items/OI-215.md`, `OI-227.md`,
`OI-426.md`, `OI-430.md`, `OI-432.md`.

**First checks, by the session, in order; any that fails is a STOP:**

0. `date -Iseconds; echo "exit:$?"`, `python --version; echo "exit:$?"` and `echo "$NUMBER_OF_PROCESSORS"`: write all
   three in the report. **K** is `NUMBER_OF_PROCESSORS` less 2, at least 1 and at most 8.
1. This file's banner records the fresh reader's check and does not read `PENDING` (apart from this line). The line
   `## 4. The pieces' briefs` is line 428.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `215d336a73` (full hash
   `215d336a73de38f5148e78c725f40fb01a936676`), and `git log -1 --format=%s` begins `report: run 8 of the fix plan`. Record it: **the start commit**.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and `python tools/audit/upstream_push_disabled_check.py;
   echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report.
5. `git hash-object` gives these blobs on disk, each in its own call:

| Path (on disk) | State | Blob |
|---|---|---|
| `OPEN_ITEMS.md` | modified | `95f15fbe34a937691590c5813763942600d0fdae` |
| `open_items/OI-210.md` | modified | `2993f277f52814ac23daeea7f51551c44c08da5a` |
| `open_items/OI-212.md` | modified | `60133d94fe85aa078595c3cafe6b043aa7b1e6cf` |
| `open_items/OI-215.md` | modified | `4b69c4b87bc665b55e4283a6e8c6401391164ba3` |
| `open_items/OI-401.md` | modified | `7acaf084d91bfadbe8dc5f09a80b34d3f43d562b` |
| `open_items/OI-409.md` | modified | `47131cce9d3b422025d555b580e643d42f57e01d` |
| `open_items/OI-423.md` | modified | `8fa334965cfb1e6d17cd6d1ef0a0ea05be8f95c8` |
| `open_items/OI-424.md` | modified | `c90e6a6df20baa85886f09d267bafe827f25df33` |
| `open_items/OI-426.md` | modified | `09a40c07217771bd0993740a5c4e554bfac86a79` |
| `open_items/OI-427.md` | modified | `8ea95b6cca01f775c4c3287e17914d43bf8d5650` |
| `open_items/OI-430.md` | modified | `87f23047d96e20df4c88dadb051e216b441c2604` |
| `open_items/OI-431.md` | modified | `c00385ba8b5b52fe35319081df43eb0bd7ca874b` |
| `open_items/OI-432.md` | new | `c35cd8f25647cf30195895257c593c86ac493be2` |
| `open_items/OI-433.md` | new | `f8b7163b41e3137647106bedae661bc3e9cb60d0` |
| `open_items/OI-434.md` | new | `b0d49e386cf847930fc6e615af82295b34518baf` |
| `open_items/OI-435.md` | new | `63d1a5a39a80379414035c54d1acab76a6678edd` |
| `open_items/OI-436.md` | new | `9d1c538ec20364990ebc0681b8db10222785eb90` |
| `open_items/OI-437.md` | new | `3488c65ad02f5d707e40925e1273432a6d0b3d47` |
| `open_items/OI-438.md` | new | `c09dfff3d7e95ed528f4b416471d85ec1a1b2772` |
| `open_items/OI-439.md` | new | `ab06bfa4246015b3b64de7c912657a74475a64dc` |
| `open_items/OI-440.md` | new | `88e8cd2a4e4052e3ed77a03ecdea4946d4c552ed` |
| `open_items/OI-441.md` | new | `208e4acdf6589a627c1ae94a9a34678d6202eaae` |
| `open_items/register_check.json` | modified | `9425a70092d5fe187d7afc0c541ebeca3fd06d80` |
| `records/cowork/fix_plan/run9_S-1_corrected.patch` | new | `58a923016589663b93360efed02ed08a52647c1c` |
| `records/cowork/fix_plan/surface_run8_rulings_2026_12_23.md` | new | `01aacffa3b2b604bab41a5e9327e171cbf16c110` |
| `records/cowork/progress.md` | modified | `29612aef296c4990dd7855561eb3f202742fdec4` |
| `records/cowork/rulings/cowork_rulings_log.md` | modified | `89d9302be3aa11faa9e5665e0426e3a1d68f2ac3` |
| `tools/audit/nongating_apparatus_rows.json` | modified | `07bb2187aa8a858cc6e59dfb5cb34e5a589d976a` |

6. `git ls-files -m` lists exactly the table's `modified` paths and `tools/audit/claude_md_finer_archive.json`; `git
   ls-files -o --exclude-standard -- src/ tools/ records/cowork/ records/cc/instructions/ OPEN_ITEMS.md open_items/
   docs/rules/` lists exactly this instruction, the table's `new` paths, and the run-1 strays
   `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` and
   `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`. The register checks pass, each in its own call:
   `python tools/audit/register_lint.py; echo "exit:$?"` (exit 0, 441 row IDs); `python
   tools/audit/index_status_lint.py --check; echo "exit:$?"` (exit 0); `python tools/open_items_split_check.py >
   "<scratchpad>/oisc.txt" 2>&1; echo "exit:$?"` (exit 0, last line beginning `OVERALL PASS`; then
   `open_items/register_check.json` is still check 5's blob); `python
   tools/audit/gen_nongating_apparatus_rows.py --check; echo "exit:$?"` (exit 0).
7. **The preset premise (D-003), on the committed corpus:** as run 8's first check 7 (every
   `tools/corpus/baroque/*.ours.json` equals its Jazz and Default namesakes once the top-level `"preset"` key is
   removed), into `<scratchpad>/G0/presets_check.txt`. A difference is not a STOP for the run, but every C++ patch is
   then proved on all three presets, and the report says why.
8. **The start state is built and green:** build `composing_tests`, `notation_tests`, `pipeline_snapshot_tests` and
   `batch_analyze` as `BUILD_AND_TEST.md` says (Git Bash, a scratch `.bat` that calls `vcvars64.bat` then `ninja` on
   the targets; background, waited for). Then run, at most K at once, each in the background to its own scratchpad
   file: `composing_tests.exe`; `notation_tests.exe`; `pipeline_snapshot_tests.exe` as K shards
   (`GTEST_TOTAL_SHARDS=K GTEST_SHARD_INDEX=i`, each with `--gtest_print_time=1`); every `tools/test_batch_analyze_*.py`
   at HEAD, each with `--batch-analyze ninja_build_rel/batch_analyze.exe --repo-root .` (so the suite grows with this
   run's new ones); `python -m unittest discover -s tools/tests -p "test_*.py"`; `python -m unittest discover -s tools
   -p "test_dcml_parser.py"`. Record each pass line, with its count where it prints one, and each one's wall time, into
   `<scratchpad>/G0/start_lines.md`: **the start lines** (these runs are **the suite**). Any failure is a STOP.
9. **The fingerprints and the a8 start:** with a scratchpad script and `hashlib.sha256`, hash every
   `tools/corpus/*/*.ours.json` into `<scratchpad>/G0/ours_hashes_start.json` (17,644 files, run 8's count). Write a
   listing (relative path, size, modification time) of every file under `tools/corpus/`, `tools/dcml/` and
   `tools/reports/` into `<scratchpad>/G0/ignored_listing_start.json`. Run a8 (block (A)'s first command) with
   `--out-dir <scratchpad>/G0/a8_start`, recording its wall time, then `python tools/robust_stop_diff.py --candidate
   <scratchpad>/G0/a8_start > <scratchpad>/G0/diff_start.txt 2>&1; echo "exit:$?"`: exit 0, `OVERALL: PASS`, and every
   preset's `runs:` line ends `(+0 / -0)`.

## 3. The acts, in order

### Act 1 — land the Cowork records and this instruction

Stage exactly the paths of check 5's table and this instruction; `git diff --cached --stat` shows those and no other.
Commit with the subject `record: the user's answers of 2026-12-23 17:52 (P5 removed; D-011 retired in part; Tune
selection and the chord track greyed out in the build; Part B), the surface after run 8, run 8's register lines with
rows OI-432 to OI-441, the corrected span-study patch, and run 9's instruction`, push, check the refs. Record **the
landing**.

### Act 2 — the worktrees, the binary copy and the baselines

1. **The worktrees:** `mkdir -p C:/w9`, then for each of F, R, E, X and T `git worktree add --detach "C:/w9/<piece>"
   <the landing>; echo "exit:$?"`. Make `<scratchpad>/<piece>/` for all five and `<scratchpad>/S/`.
2. **The start copies:** with `python -c` and `shutil.copy2`, copy `ninja_build_rel/batch_analyze.exe`,
   `composing_tests.exe`, `notation_tests.exe`, `pipeline_snapshot_tests.exe` and every DLL beside them to
   `<scratchpad>/bin/`; `"<scratchpad>/bin/batch_analyze.exe" --help > "<scratchpad>/bin/help.txt" 2>&1; echo
   "exit:$?"` starts (exit 0), else STOP.
3. **The baselines,** with `<scratchpad>/bin/batch_analyze.exe` and `PYTHON_CPU_COUNT=K`: the Baroque joint pass
   (`python tools/run_bach_preset.py --preset Baroque --batch-analyze <scratchpad>/bin/batch_analyze.exe --output-dir
   <scratchpad>/F/start/baroque --joint-inference C:/s/MS/tools/joint_estimator`; `tools/robust_stop/manifest.json`'s
   reproduce note gives no further flags) compared with `tools/corpus/baroque/` (rule 12; a
   difference is a finding, not a STOP); the Baroque legacy pass (the same without `--joint-inference`) into
   `<scratchpad>/F/start_legacy/baroque`. Jazz and Default are run here only if first check 7 failed or the Baroque
   pass differs from `tools/corpus/baroque/`. Record each wall time in `<scratchpad>/G0/act2_times.md`. **The 20
   chorales:** run 8's list (`records/cc/reports/run7/act2_baseline_summary.md`; no new draw) into
   `<scratchpad>/F/sample20.txt`, the scores (each `.xml`, and its `.music21.json` if present) copied into
   `<scratchpad>/F/sample20_corpus/`. The legacy dump baseline is made in act 4a step 3 with R's command. Then the listing and
   the fingerprints (check 9) are unchanged.

### Act 3 — five pieces at once

**Act 3 starts when act 2 is complete.** Start, in one message, five fresh subagents (`model: opus`): **F, R, E, X,
T**. Each is given only rule 6's items. R's command goes to act 4a step 3 and act 5; F's, X's and T's patches go to act
4b; E's runs are its own (rule 10's share).

### Act 4a — S-1: the span study's tool, its test corrected (the session; S-1 is committed before any other commit of this run)

1. **The patch:** `git show <the landing>:records/cowork/fix_plan/run9_S-1_corrected.patch >
   "<scratchpad>/S/S-1.patch"; echo "exit:$?"`. It is run 8's held S-1 (`records/cc/reports/run8/S_S-1.patch`) with two
   lines of its test changed: in `check_facts`, `facts_header = check_header(lines, "facts")`, and
   `len(facts_header["factFields"])` in place of `len(header["factFields"])`. Confirm with a scratchpad script that the
   two patches differ in exactly those two lines, else STOP for S.
2. **The code before:** apply the test file alone (`git apply --include=tools/test_batch_analyze_span_study.py`), run it
   with `--batch-analyze ninja_build_rel/batch_analyze.exe --repo-root .`; it must fail (run 8: `unknown option
   '--span-study'`, at case 3, before the corrected lines run); restore that path (rule 5).
3. **Apply and prove (rule 13):** rule 10 first; apply the whole patch; build the targets of first check 8; the suite,
   each count equal to the start lines plus the new test, **and the new test passing** (this is what exercises the
   corrected lines); the Baroque joint pass into `<scratchpad>/F/S-1/baroque` equal to act 2's (rule 12); the Baroque
   legacy pass equal to act 2's; a8 byte-identical to `<scratchpad>/G0/a8_start`. **Once R has returned:** R's command
   twice with `<scratchpad>/bin/` (the two runs identical after rule 12's removals, else the command is not established
   and rule 13's dump comparison is withheld for the run, recorded), the first of them being **the legacy dump
   baseline**; then once with `ninja_build_rel/batch_analyze.exe` (S-1 applied), equal to the baseline. If R returned no command, the dump comparison is withheld for the run and recorded. Any failure:
   held (rule 5; a failure only in the new test goes by rule 5's last sentence).
4. **Two reviewers before the commit** (the user's Q4): start, in one message, two fresh subagents (`model: opus`),
   **C1 and C2**, each given the two patches, `<scratchpad>/S/` and the test's outputs before and after, and told that
   the test on the code before fails at case 3, before the corrected lines run, so only the pass after shows them
   exercised. Each writes `<scratchpad>/<C>/review.md`: whether the run-8 failure was the test's mistake and not the
   tool's, whether the correction weakens any check, and whether the test now exercises the facts mode's header.
   **Both must confirm**; otherwise S-1 is held (rule 5) and act 6 does not run.
5. Commit with the subject `tool (run 9, S): the span study's diagnostic flag --span-study (run 8's S-1, its test
   corrected in check_facts)`, push, check the refs. Then copy `ninja_build_rel/batch_analyze.exe` and its DLLs to
   `<scratchpad>/binS/`: **the study's executable** (later commits do not change the study's binary).

### Act 4b — T's, X's and F's patches (the session, in the main tree; after act 4a's commit or hold)

**Order:** T, X, then F. **F's patch** is always remade on the state it lands on: F builds it on S-1 applied in its
worktree (F's brief item 2); if S-1 was held, one fresh subagent (`model: opus`) remakes F's patch on HEAD without
S-1's lines. Any other conflict with a patch committed since the landing is not a hold yet: one fresh subagent gets
that piece's brief, its patch and HEAD, and remakes the patch on HEAD in a new worktree under `C:/w9/`; the remade
patch is proved as new, and held only if the remake fails. **For each patch:**

1. Read the patch's diff whole; it touches only the files its piece's heading names, else held.
2. **A behavior test first:** if the patch adds one, run it on the code before; it must fail; restore (rule 5).
3. **A text or Python patch** (T-1, X-2): apply; the suite and a8 (byte-identical to the a8 of the state it lands on);
   T's generator and register checks (T's brief). **A C++ patch** (X-1, F-1): rule 10 first; apply; build the targets
   of first check 8; the suite, each count equal to the last committed count less the tests the patch removes (F:
   `joint_parallel_decode_tests.cpp`'s, each named) plus its new ones; then rule 13's passes against act 2's baselines
   and act 4a's legacy dump baseline, else held.
4. The patch's own commands. Commit with the subject prefixed `fix (run 9, X): `, `perf (run 9, F): ` or `decisions
   (run 9, T): `, push, check the refs.

**After the last C++ commit:** the Jazz and Default joint passes **once**, with HEAD's build, each equal to HEAD's own
Baroque pass once the top-level `"preset"` key is removed (as check 7), with the same set of file names. **If it
fails**, find the first committed C++ patch at fault by its Jazz and Default passes and revert it under act 8's revert
rule, with its proof.

### Act 5 — the legacy dump re-proof (a second build folder for the old state)

Once R has returned and act 4a's legacy dump baseline exists:
1. **The builds:** `git worktree add --detach C:/w9/old <the start commit>`; build only `batch_analyze` in
   `C:/b9/old` as run 8 built its profile (run 8's report §8 item 4: the `vcvars64.bat`, the configure line of
   `setup_and_build_fast.bat` with `-S C:/w9/old -B C:/b9/old`, the `muse` submodule cloned locally at its recorded
   commit if missing, `_deps/` copied from `ninja_build_rel/_deps/`, and `-DFETCHCONTENT_FULLY_DISCONNECTED=ON`;
   background, waited for), and copy the DLLs beside `ninja_build_rel`'s `batch_analyze.exe` into `C:/b9/old`. **The
   control:** R's command with this build equals act 4a's legacy dump baseline, else the second build folder is not
   established and the re-proof is **not established**. Then `git -C C:/w9/old checkout --detach <the old state R
   names>` and rebuild (if a build fails, for example because the old state pins other dependencies, the re-proof is
   **not established**, and the report says why).
2. **R's command with the old state's build** into `<scratchpad>/R/runs/old/`, and R's comparison script, old against
   act 4a's baseline, file by file and section by section.
3. **Every difference is attributed and confirmed:** R's explanation file names, for each difference, the commit
   that explains it (from R's commit list, the diff and the subject), and **the session confirms it** by building that
   commit and its parent in `C:/b9/old` and showing that R's command's output changes there in that way; an unexplained
   difference is located by bisection over R's commit list. At most 8 builds in all (the control and the old state
   not counted); an attribution left unconfirmed when the budget is spent is reported as unconfirmed. A difference
   confirmed in a commit whose subject does not intend it is a **finding for the user**, with its figures; nothing is
   reverted for it in this run.
4. **Whether this reaches what the nine commits changed:** R's `reach.md`, recorded with the result.

### Act 6 — the span study (after S-1 is committed)

**The executable and the load:** `EXE` is `<scratchpad>/binS/batch_analyze.exe`, with `MUSE_JOINT_DECODE_THREADS=1` on
every study process. The study's queues run at `--k` = K less 2 (if K is below 4: K less 1, and the others wait); E's one process and the session's other
runs (acts 4b and 5, with `PYTHON_CPU_COUNT` at most 2 while a queue runs) share the other 2, within rule 10. No queue
is started while a ninja build runs; a build started while a queue runs is recorded with its times, and the report
gives, for each cap hit, whether a build overlapped it.

**The commands:** copy `records/cc/reports/run8/S_tools/*` to `<scratchpad>/S/tools/` and run
`records/cc/reports/run8/S_commands.md` sections 0 to 5 in order (section 0 is run in this run too), with `SP` this
run's scratchpad, `T` that tools folder, `EXE` as above and `--k` as above. Each change to a command (paths, `--k`,
`EXE`, and those below) is made in a scratchpad copy and listed in the report.

1. **The validation** (run 8's S brief item 3 (a) to (e)): if (a), (b), (c) or (e) fails, the study is **not
   established** and only the failure is reported; a failing (d) withholds only its grader's column.
2. **The DCML grader's adapter** (for population (ii)'s human-agreement column, `S_commands.md` section 5's
   `--dcml-grader`): the session writes a thin adapter in the scratchpad with the signature `span_study_tables.py`
   expects (`f(piece, regions, a, b)` returning the a8 tally names), over `tools/dcml_joint_grade.py`'s
   `grid_over_range` (converting the `.ours.json` region dicts to the region objects it takes), with this mapping: `b_root_agree` = `root_agree_dur`, `b_root_dis` = `scored_dur` less
   `root_agree_dur`; `b_rn_agree` = `bucket_dur` exact, `b_rn_dis` = `scored_dur` less exact (a8's whole-label
   counting since 2026-12-22 17:28); `b_key_agree_local` and `b_key_dis_local` from `key_local_dur` (run 8's V1 found
   this column not established, FK-2, so it is reported as not established). **Its establishment (d):** on 10
   population-(ii) pieces drawn with seed 20261223, the adapter's tallies over a measure partition covering the whole grid's span of each piece,
   summed, equal the same mapping applied to `dcml_joint_grade.py`'s whole-piece grid, both over the study's own
   whole-score reference reading. Failing, the column is withheld.
3. **The tables, two corrections** (listed in the report as changes to `span_study_tables.py`): the "answer where the
   whole score gives none" figure is computed for population (ii) as well as (iii); and selections whose whole-score
   reading is empty are left out of the agreement-with-the-whole-score figures and reported in a row of their own.
4. **Then the pilot and the thinning** (item 4: a four-hour budget per population), **then the study and the tables**
   (items 4 and 5, every figure with its 95 % interval, #24). Record each run's load and wall time.

### Act 7 — the timings, alone

Once acts 4 to 6 are done and no subagent is running (no `batch_analyze.exe` or test executable alive, by
`Get-Process`), run, one after the other, with nothing else running, each three times:
- **S's cost runs** (run 8's S brief item 6; `S_commands.md` section 6) with HEAD's `ninja_build_rel/batch_analyze.exe`
  after F (no thread setting exists then), or, if F was held, with `binS` at `--threads 1`; the `--threads 0` variant
  is not run;
- **X's two savings:** `composing_tests.exe --gtest_filter=SectionRecordAdapterTests.*` from `<scratchpad>/bin/` (before
  X) and from `ninja_build_rel` (after); `test_batch_analyze_B5.py` as written at the start commit (`git show <the
  start commit>:tools/test_batch_analyze_B5.py` into the scratchpad) and at HEAD, both with HEAD's `batch_analyze.exe`.

Record each line, the median and the range of the three (ranges that overlap are not a difference), and say in the
report that nothing else ran.

### Act 8 — two reviewers in one message, then the worktrees removed

Make `<scratchpad>/V1/` and `<scratchpad>/V2/`. Start two fresh subagents (`model: opus`) in one message. **V1**
reviews the measurements (the study's validation, tables and cost runs; R's re-proof and explanations; E's diagnosis
and its instrument's establishment): is each premise verified where it is claimed, is each figure quoted from a
generated file, does each finding follow from its evidence, and is every whole-score run listed (rule 11). **V2**
reviews the commits (S-1, T, X, F): does each change only what it should, does each behavior test fail on the code
before, is every output unchanged where it must be, and does F leave no reader of the removed thread count (`git
grep`). Each writes `<scratchpad>/<V>/review.md`, first-kind points apart from the rest. **A first-kind point on a
commit:** `git revert --no-edit <commit>; echo "exit:$?"`; on a conflict, `git revert --abort`, push nothing, and
record it; otherwise run that commit's proof on the result before pushing. **A first-kind point on a measurement** is
recorded with the figure it affects, which the report then marks as disputed. Then remove every worktree under
`C:/w9/`, `git worktree prune`, remove `C:/w9` and `C:/b9`.

### Act 9 — the evidence and the report

Copy into `records/cc/reports/run9/`: each piece's `prediction.md` and findings files (as `<piece>_…`); C1's and C2's
reviews; the DCML grader's adapter and its establishment; the corrections to `span_study_tables.py` and to the
commands; the study's validation reports, pilot estimate, tables and cost lines (not the raw decodes) and every
corrected command; R's command, script, comparison and explanation files (not the outputs); E's diagnosis table and its
establishment; the timings' lines; the two reviews; `G0/diff_start.txt`, `G0/start_lines.md`, `G0/act2_times.md` and
`G0/presets_check.txt`. Run `python tools/audit/size_cap_check.py; echo "exit:$?"`; stage the evidence by path.

Write `records/cc/reports/cc_report_fix_plan_run9_2026_12_23.md`: §1 the first checks and start lines (with wall
times); §2 the commits, with subjects, items closed and proofs, and every held patch and every measurement not
established, with its cause and figures; §3 **the span study** (the validation, then per population: how often the
reading converged under stop test A and how many of those B would have extended, the extent at convergence, the share
that grew to the whole score, empty steps, agreement with the whole-score reading and with the human analyses, the
second-step check, key-signature changes, and every case that grew to the whole score; the cost against the
whole-score decode); §4 **the 52 empty movements** (E's table: for each, the first passage that cannot be analyzed and
which cause explains it; any movement neither cause explains; whether any of the 352 chorales analyzes empty); §5
**run 7's appended-dump proofs** (R: what the old-against-start comparison shows, each difference with its commit,
any finding, and what the re-proof reaches); §6 every whole-score run of this run (rule 11) and the saving X measured;
§7 the reviews and what was reverted; §8 departures from this instruction; §9 **for the user**, in plain words: what the
study shows about growing a selection (growing beyond the selection for evidence is decided, D-030 and D-260 to D-265,
and is never presented as an open question), what it means for the build, the 52 movements, T's proposed wording for D-011's home paragraph in `ARCHITECTURE.md` and D-020's reading,
anything that moved that was not expected, and the open-items lines this run would change (proposed, not written). Stage the report, commit
(`report: run 9 of the fix plan`), push, check the refs.

### What this run does not do

It does not build the bounded context in MuseScore (no change to the producer, the bridges or any caller in `src/`,
and not the greying-out of Q3), does not change `ARCHITECTURE.md`, commits nothing of P3, changes no analysis output, regenerates no fitted record
(OI-422), refreshes no golden, writes no open-items row or status, and does none of the second re-baseline.

## 4. The pieces' briefs

### F — P5 removed (`src/composing/analysis/joint/jointdecoder.cpp`, `src/composing/analysis/joint/jointdecoder.h`, `src/composing/tests/CMakeLists.txt`, `src/composing/tests/joint_parallel_decode_tests.cpp` (deleted), `tools/batch_analyze.cpp`, `tools/test_batch_analyze_span_study.py`)

1. **The ruling:** the user's Q1 (a) of 17:52: P5 (`38e4a290b0`, *"perf (run 7, P5): the decoder's content scoring in
   parallel, each compensated sum on one thread (OI-387's remedy 5)"*) is removed with its thread-count setting and its tests. The content
   scoring runs on the calling thread, as before P5, and the outputs stay bit-identical.
2. **The base:** in your worktree, `git -C C:/w9/F show <the landing>:records/cowork/fix_plan/run9_S-1_corrected.patch >
   <scratchpad>/F/S-1.patch`, `git -C C:/w9/F apply <scratchpad>/F/S-1.patch`, then `git -C C:/w9/F add -- tools/batch_analyze.cpp tools/test_batch_analyze_span_study.py`
   and `git -C C:/w9/F commit -q -m "local: S-1"` (a local commit in the worktree only, never pushed); your patch is the
   diff against that local commit. S-1 reads the thread count in its header (`"decodeThreads"`, written with
   `joint::decodeThreadCount()`; its test lists the field): remove the field and the test's expectation of it.
3. **Prediction first** (rule 6): read `38e4a290b0`'s diff whole and every later commit that touched its lines (`git
   log` from `38e4a290b0` to the landing on the four `src/` files); list every symbol P5 added (`ContentScoringPool`,
   `decodeThreadCount`, `setDecodeThreadCount`, the `MUSE_JOINT_DECODE_THREADS` read, and any other) and every reader
   of each (`git grep` over `src/` and `tools/`, `tools/audit/` included, on your local commit).
4. **The change:** the sequential content scoring restored in the form P5 replaced, unless a later commit changed that
   code, in which case the later commit's change is kept and only the parallel machinery goes. No new test (the
   outputs must be unchanged); the patch names every test it removes.
5. **Proof commands** (for the session): the suite; rule 13's passes; the one-line search
   `git grep -n -e decodeThreadCount -e setDecodeThreadCount -e MUSE_JOINT_DECODE_THREADS -e ContentScoringPool -- src tools`
   finds nothing outside committed reports and records (listed).
6. Returns: `F-1.patch`, its prediction, its notes (including any committed record or comment that still names P5).

### R — run 7's appended-dump proofs re-proved on the legacy path (read-only; writes a command, two scripts and a reach file)

1. **The old state:** the parent of the earliest, by `git log --reverse`, of run 7's nine commits whose subjects begin
   `fix (run 7, B1)`, `fix (run 7, B2)` or `fix (run 7, B5)` (between `ff475d1b45` and `1778418a7d`); verify the nine by
   subject and give the old state's full hash. **The commit list:** every commit from the old state to the start
   commit that touches `tools/batch_analyze.cpp` or a file it compiles from under `src/`, in order, with its subject
   (act 5 attributes and bisects over it).
2. **The command:** a scratchpad script that runs `batch_analyze.exe` **without** `--joint-inference`, preset Baroque
   (as the Baroque legacy pass), with `--dump-cadence-anchor --dump-tonicization --dump-l5 --dump-modulation
   --dump-joint-key` in one run per score (verify at the code that the flags combine and each writes its section,
   `tools/batch_analyze.cpp` around `writeJson`), on the 20 chorales of `<scratchpad>/F/sample20.txt`, given an
   executable, an output folder and a process count. It names every timing field to remove before comparing (rule 12)
   and writes, per section, how many of the 20 outputs carry it non-empty. Jazz and Default legacy dumps are not
   checked (D-003), and the report says so. **Your quota for this item only:** one analysis process at a time,
   counted under rule 10: run it once yourself on 2 chorales with `<scratchpad>/bin/batch_analyze.exe` to show it works.
3. **The reach:** from the nine commits' diffs, which of their changed lines this command executes on the legacy path,
   and which run only under `--joint-inference` or other flags; for the latter, what proof reaches them (an existing
   test, a flag you name, or none). Write it to `<scratchpad>/R/reach.md`.
4. **The comparison script:** given two output folders, compares file by file and section by section after rule 12's
   removals, and lists each difference with its score, section and a short excerpt.
5. Returns: the command, the comparison script, the commit list, `reach.md`, its prediction, its notes. The session
   runs acts 4a step 3 and 5.

### E — the 52 empty DCML movements diagnosed (read-only; no patch)

1. **The 52:** the movements `records/cc/reports/run8/D_joint_table.md` lists as empty (exit 3, *"no state reaches the
   end of the piece"*); verify the count and list them with their corpus and file.
2. **The causes to test:** OI-215's (an event no segment of at most `segCap` (= 4) events can cover, because no
   candidate passes `candidateStates`' member gate: root present and at least two members in the segment's onset
   pitch-class union) and OI-227's (the fit gate, `(nOnset − present) > maxNcts`, on dense chromatic events); with the
   key prune before them (top 6, OI-226). Read both items and `jointdecoder.cpp`'s `candidateStates`; write each gate's
   exact condition, with `file:line`, into the prediction.
3. **The instrument, established before use (#19):** a scan that applies those gates (the key prune mirrored) to each
   event's facts. Its facts come from a flag that exists and accepts a DCML score: verify which (`binS`'s
   `--span-study` facts mode, which writes `onsetPcs`, may be used once act 4a has committed S-1; or another you name).
   **Its establishment:** per score and per gate, the counts of `tools/audit/oi199/joint_firecount_large.json`
   (`scores[].coverage`, `uncovMemberOverlapPure` and `uncovFitBlocked`: 291 member-gate and 21 fit-gate events, the latter in holst_planets, tchaikovsky_1812, beethoven_sym9
   and one OpenScore piece), and, for the member gate's proxy, `uncoverableEvents` of
   `tools/notation_seams/large_score_profile_counts.json` on the 13 large scores where it is above 0 (counts of
   2026-07-28; name any drift and its cause). A gate the scan cannot reproduce is **not tested**, and any cause through
   it is reported as not tested.
4. **For each of the 52:** the first event (tick, measure, beat) that cannot be covered and which gate explains it, with
   the passage's notes in plain words (for example, "the cello alone repeats D while the others hold"); for any
   movement neither gate explains, what is known. **An extra check, not ruled:** whether any of the 352 chorales of
   `tools/corpus/baroque/` analyzes empty (read the committed outputs; no new run).
5. Load: one analysis process at a time (rule 6). Returns: `E_diagnosis.csv` and `E_diagnosis.md`, the establishment,
   its prediction, its notes.

### X — two test-only savings (`src/composing/tests/section_record_adapter_tests.cpp`, `tools/test_batch_analyze_B5.py`)

1. **The savings** (run 8's `R_audit.md`, rows for `SectionRecordAdapterTests` and `test_batch_analyze_B5.py`): one shared
   record in `SectionRecordAdapterTests` instead of one per test (about 8 s per suite run, an estimate), and
   `test_batch_analyze_B5.py` reusing the outputs of commands it has already run (3 repeated runs of 17, about 13 s, an
   estimate), keeping every check.
2. **Every check kept:** the patch keeps every assertion, and its notes give, per file, the count of assertions (C++:
   `EXPECT_*` and `ASSERT_*` calls; Python: `assert` statements and `raise AssertionError`) before and after, which must
   be equal. **X-1:** the shared record is `const`, and each test passes on its own (`--gtest_filter` with one test).
   **X-2:** an output is reused only where the argument list is byte-identical apart from the output path, and only after reading it before any
   later command writes the same path; confirm from the script's comments and history (`git log -p`) that none of the
   repeated runs (lines 123 and 152; 126, 154 and 256) was a deliberate repeat, else that one stays.
3. **Proof commands:** the two tests pass on HEAD with the patch; act 7 times them before and after.
4. Returns: `X-1.patch` (C++) and `X-2.patch` (Python), its prediction, its notes.

### T — D-011 retired in part (`tools/audit/decisions/backbone_decisions.json`, the regenerated `DECISIONS.md` and `decisions/` group files)

1. **The ruling:** the user's Q2 (a) of 17:52 (rulings log, entry of 2026-12-23 17:52; OI-430). D-011's whole-score and
   no-caching halves are retired; "the analysis is deterministic" is kept as its own entry. The decisions register
   only: `ARCHITECTURE.md` is not changed in this run (its paragraph is the as-built record, and the code still analyzes
   the whole score, OI-212); the report's §9 proposes its wording as a line for the user.
2. **How the register is changed:** `DECISIONS.md` is generated (source of record
   `tools/audit/decisions/backbone_decisions.json`, generator `tools/audit/decisions/gen_decisions_register.py`, which has
   `--check`); the register's footer rule: a new ratification gets its entry in the JSON and a regenerated register in
   the same commit. Follow commit `4461d865fc` (entries superseded by a ruling) as the model.
   - **D-011:** `status` `superseded-by`; a short `superseded_by` in the model's form (*"Q2 (a) of the entry of 2026-12-23 17:52 in
     `records/cowork/rulings/cowork_rulings_log.md`"*); the details in `status_source`, in the model's ★ form: the whole-score half by D-031 (and
     D-030), the no-caching half by D-030 and the ruling of 2026-12-21 11:45 (the record cache), its determinism kept as
     D-<n>, OI-430.
   - **The new entry D-<n>** (the next free number), group B, title *"The analysis is deterministic: the same music
     always gives the same analysis"*, `verbatim` `deterministic` (D-011's word, `ARCHITECTURE.md:126`), a plain
     restatement, `home` `ARCHITECTURE.md:126-127`, status live, date 2026-12-23, ratified by the user (2026-12-23
     17:52), `status_source` quoting the ruling (*"D-011's whole-score and no-caching halves are retired; 'the analysis
     is deterministic' is kept as its own entry"*) and naming D-011 and OI-430. Any other field the generator requires,
     as the neighboring entries fill it.
   - **The register's size check:** `gen_decisions_register.py`'s retired-block check pins live plus retired to
     `retired_entries.the_population_before_this_retirement` (680 at the start); raise it to 681, as commit `4c47b55f3d`
     did (677 to 680); name any other check that pins the register's size in the notes.
   - Regenerate; `--check` passes. `git grep -n "D-011"` over `docs/`, `ARCHITECTURE.md`, `STATUS.md` and
     `tools/audit/`: the notes list every other mention and which still reads as live; also list D-020 (a cache entry
     that overlaps D-011's no-caching half and that the ruling does not touch) as reading live, for §9.
3. **Proof commands:** `python tools/audit/decisions/gen_decisions_register.py --check`; `python
   tools/audit/size_cap_check.py`; the four register checks of first check 6; a8 byte-identical.
4. Returns: `T-1.patch`, its prediction, its notes.

## 5. Notes for the session

- The study's binary is `<scratchpad>/binS/`, copied right after S-1's commit. F's proof covers the corpus and legacy
  outputs, not `--span-study` output; the study's figures stand because the study keeps `binS` throughout, with
  `MUSE_JOINT_DECODE_THREADS=1` so K study processes do not each start a thread per processor.
- `S_commands.md` was written for run 8's scratchpad: its paths, `--k` and `EXE` change, and act 6's corrections apply.
  Its exclusion list for (b) is run 8's, named before the run there (`records/cc/reports/run8/S_exclusions_named.txt`).
- `tools/robust_stop/manifest.json`'s reproduce note gives no flags beyond `--preset`, `--output-dir` and
  `--joint-inference`.
- A fresh worktree's build needs the `muse` submodule and offline dependencies (OI-440; run 8's report §8 item 4).
