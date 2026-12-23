# CC instruction: run 8 of the fix plan: measure the bounded context the user decided (every caller listed, a span study in C++, the decode profiled, the repeated analyses found), B2-2 re-made, and run 7's stale texts

> **For Claude Code on Opus (`claude-opus-5-5`), effort high.** Every subagent runs on `model: opus`.
> **Parallel by design** (the user's rule of 2026-12-18, 22:28; rules in force §1 item 28). After the first checks, one landing
> commit and act 2's baseline, **seven pieces start in one message** (act 3). Each code piece works in its own git worktree
> and returns patches; no piece builds. **Kept in sequence, and why:** the session applies the C++ patches one at a
> time in the main tree (act 4), because there is one build folder and each commit is proved on the state it lands on;
> the profile build (act 5) uses a second build folder and is never committed; the span study (act 6) needs S's
> instrument committed and built first; the timings (act 7) run with nothing else running; two reviewers then start in
> one message.
> **This run measures; it builds nothing the user has not decided.** It changes no analysis output, no gate figure, no
> golden and no fitted record.
> **What the user decided, and what this run is checked against** (quoted from `DECISIONS.md` at the start commit,
> and the rulings log `records/cowork/rulings/cowork_rulings_log.md`, entries of 2026-12-22 18:21 and 21:24 to 22:28,
> which land in act 1):
> - **D-030 (live):** *"Bounded context - cost scales with the working span, not the whole score."* **D-031 (live):**
>   *"Whole-score analysis is the degenerate case, not the design."* **D-260:** *"Analysis output covers exactly the
>   selection; everything loaded beyond it is evidence, never a result."* **D-261:** *"A layer never guesses how much
>   context it needs - the amount is discovered by convergence."* **D-262:** *"The extension increment is chosen by
>   the requesting layer, not by the layer that supplies the notes."* **D-263:** *"A refused or truncated extension is
>   marked on the output, never silently absorbed."* **D-264:** *"Extension is an optimisation of
>   load-more-then-rerun: any sequence of extensions equals one fresh run."* **D-265:** *"Asking a lower layer for
>   more notes is a data-supply call, not a backward inference edge."* (D-260 to D-265 ratified 2026-08-02;
>   `cowork_bounded_context_design.md` §2 to §4.) **D-622 (live):** *"The reach-back convergence PROXY was measured
>   FALSE and dropped — the as-built tracks the leading-edge key itself and stops when it stops changing."*
> - **The user, 2026-12-22 18:21:** the extent is decided by those entries and is not asked again (OI-210); the
>   code's whole-score decode is a defect against them (OI-212); **measure first (this run), then build**; no
>   background analysis for now; run 7's background trial (P3) stays held. **21:24 to 22:28:** no one, anywhere,
>   analyzes the whole score unless the whole score is selected or explicitly asked for; growing beyond the
>   selection for evidence is long decided; repeated whole-score analysis is to be designed out of tests and
>   measurements without weakening a proof, and this run states the saving.
> - **D-003 (live):** *"Inference is preset-independent; presets are presentation concerns."* The batch tool's joint
>   path uses the preset only as the output's `"preset"` label. **D-011 (live)** says the producer decodes the whole
>   score once and does not cache; it conflicts with D-030 and with run 1's record cache; this run does not settle it
>   (OI-430, for the user with the build).
> **The rule for every commit of this run:** a C++ change is committed only if the analysis outputs are unchanged
> (act 2's baseline, byte for byte after CRLF→LF) and the suite holds; a Python or text change only if a fresh a8 is
> byte-identical to the a8 of the state it lands on. Anything that would move an output, an a8 figure or a golden is
> **held** with its figures, for the user.
>
> **Checked before release by the writer:** the register edits pass the four register checks on a clone at
> `1778418a7d`; every blob below was read on the computer after landing.
> **Fresh reader's check:** done 2026-12-23 by three fresh readers (fidelity, measurement validity, executability) and one corrections reader; every first-kind point is corrected.

**This instruction's path** is `records/cc/instructions/cc_instruction_fix_plan_run8_2026_12_23.md`. **The surface
after run 7** (`records/cowork/fix_plan/surface_run7_rulings_2026_12_23.md`) was answered on 2026-12-23, 10:25 (the
rulings log, entry of 10:18 to 10:25; it lands in act 1): **Q1 (a)** the rule against asking decided questions again,
now in step 2 of the decision-surface rule of `docs/rules/conventions.md` (landed in act 1), which this instruction
follows by naming and quoting the entries above; **Q2 (b)** P5's parallel scoring stays as it is until this run
measures where the decode's time goes (P's brief); **Q3, no objection:** this run profiles the decode (P), re-makes
B2-2 (B) and lands run 7's register lines (act 1); the joint analysis measured once in the gate waits for the second
re-baseline. The same entry records two standing rules: what MuseScore does for an end user is weighed only on the end
user's situation, never on what suits our tests; and questions go to the user before the paste that carries their answers.

## 0. Positions

Phase 5 of 5 (the fix plan); group 1 of 5 (measurement) and group 2 of 5 (performance); run 8 of the fix plan; paste 1
of 1 for this run. Pieces: 7 (I, S, D, P, R, B, T). Acts: 9.

## 1. Rules (they bind the session and every subagent)

1. **What may change in the repository:** act 1's files, as they are on disk, never edited; each committed piece's
   patch (the files its heading in §4 names, new test files under `tools/tests/`, and for a C++ piece new test files
   and their `CMakeLists.txt` lines in the test folder its brief names); the report and `records/cc/reports/run8/`.
   **Never changed after act 1:** `src/` (except T's two comment lines, and nothing at all of S's, P's or B's),
   `tools/robust_stop/`, `tools/corpus/`, `tools/dcml/`, `tools/reports/`, `tools/notation_seams/`,
   `tools/joint_estimator/`, any golden or snapshot expectation, any committed fitted table, weight, calibration map,
   split registry, fold assignment or baseline JSON, `docs/`, the specifications, `STATUS.md`, `DECISIONS.md`,
   `OPEN_ITEMS.md` and `open_items/`. No pinned test value is changed. A fix that would need anything on this list is
   `held` and says why.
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
   STOP for the run after act 2**, remove every worktree under `C:/w8/`, `git worktree prune`, and remove `C:/w8`. **A
   STOP for the run:** a first check that fails, the landing failing, or the start state's suite failing.
6. **Subagents.** Start each with the Agent tool, `model: opus`; act 3's seven in one message, act 8's two in one
   message. Give each only: its piece's name; the landing's hash; this instruction's path
   (`C:\s\MS\records\cc\instructions\cc_instruction_fix_plan_run8_2026_12_23.md`); the absolute paths of its scratch
   folder `<scratchpad>/<piece>/` and, for a code piece, its worktree `C:/w8/<piece>` (forward slashes everywhere);
   **R** also gets `<scratchpad>/G0/` (the start lines, first check 7's result, act 2's wall times) and **S** also gets
   `<scratchpad>/F/sample20.txt` and `<scratchpad>/F/start/`; **V1 and V2** (act 8) also get the commits with their
   hashes, `<scratchpad>`'s path and the line files of acts 4 to 7. It reads this instruction's §1, its own brief in
   §4 (V1 and V2: act 8's paragraph instead) (find the heading `### <piece> —` with the Grep tool, then read to
   the next heading with the Read tool's offset and limit), and what its brief names.
   - **Before it changes or measures anything** it writes `<scratchpad>/<piece>/prediction.md` (#17b): what it will
     change or measure, its premises (each marked verified, with the evidence, or unverified), and what it expects to
     find, with figures where it can; it does not edit that file afterwards.
   - **It never writes in the main tree** (`C:\s\MS`), never commits there and never pushes. **It does not build** (the
     session builds). **Its load quota** (rule 10): I, R, T and D run no analysis process; S, P and B one each, and none while the
     session's act 2 runs. It runs only `<scratchpad>/bin/`'s executables, never `ninja_build_rel`'s. Every command
     uses absolute paths or `git -C`; a background shell first changes to the piece's scratch folder (run 7's stray
     files came from a shell that lost its folder). Rule 9 applies to its runs too.
   - **It returns only:** its patches `<scratchpad>/<piece>/<piece>-<n>.patch`, in order, each with a one-line
     subject, the files it touches, the items it closes, whether it is neutral, and the commands that prove it (each
     writes nowhere but `<scratchpad>`); its findings files; the path of its prediction; any STOP; its notes.
   - **Its patch:** `git -C <worktree> add -N <each new file>` then `git -C <worktree> diff --binary <base> > <patch>`.
   - **Tests:** a fix that changes behavior gets a test in a new file and says what the test gives on the code before
     (it must fail there) and after. A new diagnostic flag gets a test that it is off by default and that its output
     has the documented form.
   - **The worktrees hold no ignored data** (`tools/corpus/`, `tools/dcml/`, `tools/reports/`, the When in Rome
     clone): a piece may **read** them in the main tree, writing only under `<scratchpad>/<piece>/`.
7. **Words.** American English. Name a function, type or field only after reading its declaration.
8. **Every commit** is pushed at once, and the refs are checked (`git rev-parse HEAD` equals `git rev-parse
   origin/master`).
9. **`run_bach_preset.py` writes a report into `tools/reports/`** on every run. After each run of it, by the session
   or a piece, a scratchpad
   script moves every `tools/reports/bach_*.json` not in the start listing into the run's own scratch folder, before
   any listing is compared; the report says how many were moved. `run_validation.py` is run only with `--output`
   under `<scratchpad>`.
10. **Load** (run 7's slip: six scores timed out when too much ran at once): at most **K** analysis processes run at
    once across the whole session, counting every `batch_analyze.exe` and test executable, the pieces' quotas (rule 6)
    included: the session uses K less the pieces' running total; before each build, no
    process from `ninja_build_rel` is alive (PowerShell `Get-Process | Where-Object Path -like '*ninja_build_rel*'`).
    A timing is valid only when nothing else runs; every other figure records the load it ran under.
12. **What is compared** wherever this instruction says byte-identical outputs: every `*.ours.json` (and
    `*.music21.json`, if written) byte for byte after CRLF→LF, and the same set of file names; `corpus_manifest.json`
    after removing its `timestamp`, `git_hash` and `batch_analyze` (exe) fields; the `--dump-fullspine` outputs after
    removing `wallTimeLegacyMs`, `wallTimeDecodeMs` and the manifest's per-file `sha256` and `size` for them (run 7's
    `records/cc/reports/run7/act2_baseline_summary.md`); against the committed `tools/corpus/<preset>/` manifest, also
    without its `inference_arm_*` fields (run 7's back-stamp); everything else strictly.
11. **The analysis is run on the whole score only where a step here says so explicitly** (the baselines, the proofs and the suite, the
    three-preset check, D's establishment run, the study's reference decodes, the profile's check and act 7's timing
    runs). Every pass's wall time is recorded (act 2's in `act2_times.md`, act 4's in its lines). Every such run is listed in the report's §6 with its wall time.

## 2. Reads and first checks

**Reads (the session, before act 1):** `CLAUDE.md` and `STATUS.md`; this instruction whole;
`docs/rules/bash_rules.md`; block (A) of `docs/rules/gate_and_preset_policy.md`; `BUILD_AND_TEST.md`;
`cowork_bounded_context_design.md` §2 to §4; run 7's report §1, §5 and §9; `open_items/OI-210.md`, `OI-212.md`,
`OI-215.md`, `OI-387.md`.

**First checks, by the session, in order; any that fails is a STOP:**

0. `date -Iseconds; echo "exit:$?"`, `python --version; echo "exit:$?"` and `echo "$NUMBER_OF_PROCESSORS"`: write all
   three in the report. **K** is `NUMBER_OF_PROCESSORS` less 2, at least 1 and at most 8.
1. This file's banner records the fresh reader's check and does not read `PENDING` (apart from this line). The line
   `## 4. The pieces' briefs` is line 373.
2. `git rev-parse HEAD` and `git rev-parse origin/master` both give `1778418a7d` (full hash
   `1778418a7d5d04abc26b7dd5d9cfc889c92572bb`), and `git log -1 --format=%s` begins `report: run 7 of the fix plan`. Record it: **the start commit**.
3. `python tools/audit/size_cap_check.py; echo "exit:$?"` and `python tools/audit/upstream_push_disabled_check.py;
   echo "exit:$?"` each exit 0.
4. `git hash-object -w` on this instruction: write its result in the report.
5. `git hash-object` gives these blobs on disk, each in its own call:

| Path (on disk) | State | Blob |
|---|---|---|
| `OPEN_ITEMS.md` | modified | `b12ab6c82e9736bdf3e67d0248c5d0839a7e9e56` |
| `open_items/OI-210.md` | modified | `d0c5dc86536018f054fd6531236e77a61992bf7c` |
| `open_items/OI-212.md` | modified | `a94b43c3bdc3401fac6a2238dce944a1352f9f72` |
| `open_items/OI-387.md` | modified | `495b0d02f47b2e1475cc8669381add7675a737cb` |
| `open_items/OI-409.md` | modified | `7a04cc2ae985ea7d94998c943dac298c17a13632` |
| `open_items/OI-410.md` | modified | `f2647f2a9a84c5aa6511cb9bcb906ed6986f007f` |
| `open_items/OI-416.md` | modified | `f7219aabf015d33e260d3136fd54701ca5b2050c` |
| `open_items/OI-419.md` | modified | `d5a77f92fa35675f5e13f1a549a18785badaf655` |
| `open_items/OI-422.md` | modified | `c62393a573ec894f03c21963d9150235c8da30bb` |
| `open_items/OI-423.md` | new | `6e386a1359796137f8afd8d7fd5204f4616c3b9f` |
| `open_items/OI-424.md` | new | `82f6bd0d2baffd048b1b71db679d0af6c557f6b1` |
| `open_items/OI-425.md` | new | `fc1365201ed3cbcf32c133469840e2ad6e7cf5c9` |
| `open_items/OI-426.md` | new | `e4a9eebf57cc3094f0d6faf3c4e1f54d8f9d0c8b` |
| `open_items/OI-427.md` | new | `8b413b0754630ae6bb84586c2b50239e53d3fff1` |
| `open_items/OI-428.md` | new | `3cab998bd5a941f9370b01036d1de3009143329c` |
| `open_items/OI-429.md` | new | `b1141d1dcc2cb561d441e3311b1d4493f00f651e` |
| `open_items/OI-430.md` | new | `2d66f2292289c52b578bf7c4743bfed8ebd1184d` |
| `open_items/OI-431.md` | new | `bed49c1cac7e76cdc5e700e4ea1a6ea9f0b3f95f` |
| `open_items/register_check.json` | modified | `6993cdc9880307e95c879edf013f7b462e99dc69` |
| `tools/audit/nongating_apparatus_rows.json` | modified | `61c4fa6e03a4736c31eb59aa36bda6cdaddd4772` |
| `records/cowork/progress.md` | modified | `38fddedf8c1b2138b65e5366604e8c0af78e19cf` |
| `records/cowork/rulings/cowork_rulings_log.md` | modified | `4ec69858cb3fb4b450d94c22a21c1ac888fe4e6b` |
| `docs/rules/conventions.md` | modified | `151a5484f08ce926da446c8e6f6db64b68f2d559` |
| `records/cowork/fix_plan/surface_bounded_span_2026_12_22.md` | new | `20a477b77905cfabfc10ff1d94412cc2edeee319` |
| `records/cowork/fix_plan/surface_run7_rulings_2026_12_23.md` | new | `8c1fae59d5720cdbc38eb93d25cd7da84467b12a` |

6. `git ls-files -m` lists exactly the table's `modified` paths and `tools/audit/claude_md_finer_archive.json`; `git
   ls-files -o --exclude-standard -- src/ tools/ records/cowork/ records/cc/instructions/ OPEN_ITEMS.md open_items/
   docs/rules/` lists exactly this instruction, the table's `new` paths, and the run-1 strays
   `records/cc/instructions/cc_instruction_l3_application_session_18_task_3_stretch_9_2026_11_24-1.md` and
   `tools/audit/derivation_exemplars/l0-l1/bwv1049_03_presto.mscx`. The register checks pass, each in its own call:
   `python tools/audit/register_lint.py; echo "exit:$?"` (exit 0, 431 row IDs); `python
   tools/audit/index_status_lint.py --check; echo "exit:$?"` (exit 0); `python tools/open_items_split_check.py >
   "<scratchpad>/oisc.txt" 2>&1; echo "exit:$?"` (exit 0, last line beginning `OVERALL PASS`; then
   `open_items/register_check.json` is still check 5's blob); `python
   tools/audit/gen_nongating_apparatus_rows.py --check; echo "exit:$?"` (exit 0).
7. **The preset premise (D-003), on the committed corpus:** with a scratchpad script, every `tools/corpus/baroque/*.ours.json`
   has a file of the same name in `tools/corpus/jazz/` and `tools/corpus/default/`, and the three are byte-identical
   after CRLF→LF once the top-level `"preset"` key is removed from each (parse as JSON, drop the key, dump with
   `sort_keys=True`). Write the count and every difference to `<scratchpad>/G0/presets_check.txt`. **A difference is not a STOP for the
   run**, but act 4 then proves every C++ patch on all three presets, as run 7 did, and the report says why.
8. **The start state is built and green:** build `composing_tests`, `notation_tests`, `pipeline_snapshot_tests` and
   `batch_analyze` as `BUILD_AND_TEST.md` says (Git Bash, a scratch `.bat` that calls `vcvars64.bat` then `ninja` on
   the targets; background, waited for). Then run, at most K at once, each in the background to its own scratchpad
   file: `composing_tests.exe`; `notation_tests.exe`; `pipeline_snapshot_tests.exe` as K shards
   (`GTEST_TOTAL_SHARDS=K GTEST_SHARD_INDEX=i`, each with `--gtest_print_time=1`); `python
   tools/test_batch_analyze_regressions.py --batch-analyze ninja_build_rel/batch_analyze.exe --repo-root .`; `python
   tools/test_batch_analyze_reference_writers.py --batch-analyze ninja_build_rel/batch_analyze.exe --repo-root .`;
   and every other `tools/test_batch_analyze_*.py` at HEAD (at the start: B1, B3, B5, joint_empty_analysis), each with
   `--batch-analyze ninja_build_rel/batch_analyze.exe --repo-root .` (so the suite grows with this run's new ones); `python -m unittest discover -s tools/tests -p
   "test_*.py"`; `python -m unittest discover -s tools -p "test_dcml_parser.py"`. Record each pass line, with its
   count where it prints one, and each one's wall time, into `<scratchpad>/G0/start_lines.md`: **the start lines**
   (these runs are **the suite**). Any failure is a STOP.
9. **The fingerprints and the a8 start:** with a scratchpad script and `hashlib.sha256`, hash every
   `tools/corpus/*/*.ours.json` into `<scratchpad>/G0/ours_hashes_start.json`: 17,644 files (run 7's count,
   `records/cc/reports/run7/act2_baseline_summary.md`); later checks compare with this file. Write a listing
   (relative path, size, modification time) of every file under `tools/corpus/`, `tools/dcml/` and `tools/reports/`
   into `<scratchpad>/G0/ignored_listing_start.json`. Run a8 (block (A)'s first command) with `--out-dir
   <scratchpad>/G0/a8_start`, recording its wall time, then `python tools/robust_stop_diff.py --candidate
   <scratchpad>/G0/a8_start > <scratchpad>/G0/diff_start.txt 2>&1; echo "exit:$?"`: exit 0, `OVERALL: PASS`, and every
   preset's `runs:` line ends `(+0 / -0)`.

## 3. The acts, in order

### Act 1 — land the Cowork records and this instruction

Stage exactly the paths of check 5's table and this instruction; `git diff --cached --stat` shows those and no other.
Commit with the subject `record: the rulings of 2026-12-22 18:21 (bounded context decided; measure first) and 21:24 to
22:28, the correction to 17:28, the answers of 2026-12-23 10:18 to 10:25 with the decision-surface rule's step 2, the
two surfaces, the register's notes on OI-210, OI-212 and run 7's items with rows
OI-423 to OI-431, and run 8's instruction`, push, check the refs. Record **the landing**.

### Act 2 — the worktrees, the binary copy and the analysis baseline

1. **The worktrees:** `mkdir -p C:/w8`, then for each of S, D, P, B and T `git worktree add --detach "C:/w8/<piece>"
   <the landing>; echo "exit:$?"`. Make `<scratchpad>/<piece>/` for all seven.
2. **The start copies:** with `python -c` and `shutil.copy2`, copy `ninja_build_rel/batch_analyze.exe`,
   `composing_tests.exe`, `notation_tests.exe`, `pipeline_snapshot_tests.exe` and every DLL beside them to
   `<scratchpad>/bin/`; `"<scratchpad>/bin/batch_analyze.exe" --help > "<scratchpad>/bin/help.txt" 2>&1; echo
   "exit:$?"` starts (exit 0), else STOP.
3. **The analysis baseline.** Run, in the background, `python tools/run_bach_preset.py --preset Baroque
   --batch-analyze <scratchpad>/bin/batch_analyze.exe --output-dir <scratchpad>/F/start/baroque --joint-inference
   C:/s/MS/tools/joint_estimator` (with the further flags `tools/robust_stop/manifest.json`'s reproduce note gives;
   never an output under `tools/`), recording its wall time in `<scratchpad>/G0/act2_times.md`; compare it with
   `tools/corpus/baroque/` (rule 12; a difference is a finding, not a STOP). **The Jazz and Default joint passes** are
   run here only if first check 7 failed **or** the Baroque pass differs from `tools/corpus/baroque/` (then D-003's
   evidence on the committed corpus does not speak for HEAD's build); otherwise they are not run (D-003). A second
   Baroque pass into `<scratchpad>/F/start2/baroque` equals the first, else STOP act 4. **The legacy baseline:** the
   Baroque pass without `--joint-inference` into `<scratchpad>/F/start_legacy/baroque`. **The dump baseline:** run 7's
   20 chorales, listed in `records/cc/reports/run7/act2_baseline_summary.md` (no new draw): write the list to
   `<scratchpad>/F/sample20.txt` and copy those scores (each `.xml`, and its `.music21.json` if present) into
   `<scratchpad>/F/sample20_corpus/`; one pass per dump flag `run_bach_preset.py --help` lists, with `--corpus-dir
   <scratchpad>/F/sample20_corpus` and `--joint-inference`, each into `<scratchpad>/F/start_dumps/<flag>/`. Then
   listing and fingerprints (check 9) are unchanged.

### Act 3 — seven pieces at once

**Act 3 starts when act 2 is complete.** Start, in one message, seven fresh subagents (`model: opus`): **I, S, D, P,
R, B, T**. Each is given only rule 6's
items. Act 4 takes each C++ patch as its piece returns; T's and D's patches go to act 4 too.

### Act 4 — the patches (the session, in the main tree)

**Order:** T, B, D (if D returns a patch), then S. A conflict only with a patch committed since the landing is not a
hold yet: one fresh subagent (`model: opus`) gets that piece's brief, its patch and HEAD, and remakes the patch on HEAD
in a new worktree under `C:/w8/`; the remade patch is proved as new, and held only if the remake fails (B and S both
edit `tools/batch_analyze.cpp`). **For each patch:**

1. Read the patch's diff whole; it touches only the files its piece's heading names, else held. For B and S, also:
   the diff adds no read of `presetName`, `keyPrefs`, `chordPrefs`, `kWStepIn` or another preset-set global on the
   joint path (D-003's premise), else held.
2. **A behavior test first:** if the patch adds one, run it on the code before (for C++, build its test with the test
   file alone, by `git apply --include=<paths>`); it must fail; restore those paths (rule 5).
3. **A Python or text patch** (T-1, T-2, D-1): apply; the suite and a8 (into `<scratchpad>/C/<patch>/a8`,
   byte-identical to the a8 of the state it lands on); no analysis pass (rule 11). **A C++ patch** (B-1, S-1): rule 10
   first; apply; build the targets of first check 8 (background, waited for); the suite, each count equal to the last
   committed count plus the patch's new tests (a snapshot failure means a golden moved: held); then one joint pass,
   Baroque, with `ninja_build_rel/batch_analyze.exe`, into `<scratchpad>/F/<patch>/baroque`, equal to the baseline's
   (rule 12), else held; **for B** also the legacy pass and the dump passes, each equal; if act 2 ran Jazz and Default,
   also those, each against its own baseline. a8 too, as a check of the gate's tools only (it reads the committed
   corpus, not the new binary).
4. The patch's own commands. Commit with the piece's subject prefixed `fix (run 8, <piece>): ` (S: `tool (run 8,
   S): `; D: `tool (run 8, D): `), push, check the refs.

**After the last commit of act 4, if act 2 did not run Jazz and Default:** the Jazz and Default joint passes **once**,
with HEAD's build, into `<scratchpad>/F/final/<preset>`, each equal to HEAD's own Baroque pass (`<scratchpad>/F/S-1/baroque`,
or the last C++ patch's) each `*.ours.json` and `*.music21.json` equal once the top-level `"preset"` key is removed (as check 7), with the same set of file names; `corpus_manifest.json` is not compared across presets. This keeps the
three-preset check once per run instead of once per patch (D-003). **If it fails**, rebuild each committed C++ patch's
state in order, find the first at fault by its Jazz and Default passes, and revert it under act 8's revert rule, with
its proof; act 6 waits until the reverts are pushed.

### Act 5 — the profile (a second build folder, never committed)

Once P has returned and act 4 is done: rule 10 first; `git worktree add --detach C:/w8/Pb HEAD`, apply P's patch
there; in a scratch `.bat`: `call` the `vcvars64.bat` that `setup_and_build_fast.bat` calls, then that file's
`cmake.exe` configure line with `-S C:/w8/Pb -B C:/b8/prof` (the same `-D` options), then `ninja -C C:/b8/prof
batch_analyze` (background, waited for). Copy the DLLs beside `ninja_build_rel`'s `batch_analyze.exe` into
`C:/b8/prof` beside its executable. P's check: on P's three scores, the profile build's output equals HEAD's (rule
12), else the profile is **not established**. Its timing runs wait for act 7.

### Act 6 — the span study (after S is committed)

Once S's commit is pushed and built: **first D's establishment run** if D asked for one (a whole-score run, rule 11),
and D's and S's grader establishments (S's brief, item 3 (d)); a grader that fails withholds only its column of the
tables, which the report gives as **not established**. **Then S's validation** (S's brief, item 3 (a) to (c) and (e)): if it
fails, the study is **not established** and no study figure is reported as a finding, only the failure. **Then S's
pilot** (S's brief, item 4) and the study over the three populations, with `MUSE_JOINT_DECODE_THREADS=1` on every
study process (so K processes do not each start a thread per processor), at most K processes at once, each writing
under `<scratchpad>/S/study/`. Record each run's load.

### Act 7 — the timings, alone

Once acts 4 to 6 are done and no subagent is running (no `batch_analyze.exe` or test executable alive, by
`Get-Process`), run, one after the other, with nothing else running, each three times: **P's profile** on its three
scores at the thread count forced to 1 (`MUSE_JOINT_DECODE_THREADS=1`) and at the default (unset), with
`C:/b8/prof`'s executable; **HEAD's `batch_analyze`** (`ninja_build_rel`) on the same three scores at both thread settings, as the profile's
own cost check (P's brief, item 4); **S's cost runs** (its brief, item 6); **R's timing runs** (its brief, item 4).
Record each line, the median and the range of the three (a range, not an interval: ranges that overlap are not a
difference), and say in the report that nothing else ran.

### Act 8 — two reviewers in one message, then the worktrees removed

Make `<scratchpad>/V1/` and `<scratchpad>/V2/`. Start two fresh subagents (`model: opus`) in one message. **V1**
reviews the measurements (I's inventory against the code, S's validation and study, D's grader's establishment, P's
profile, R's audit): is each premise verified where it is claimed, is each figure quoted from a generated file, does
each finding follow from its evidence, and is every whole-score run listed (rule 11). **V2** reviews the commits (T, B,
D, S): does each change what it should not, does each behavior test fail on the code before, is S's flag off by default
and its tool output unchanged without it. Each writes `<scratchpad>/<V>/review.md`, first-kind points apart from the
rest. **A first-kind point on a commit:** `git revert --no-edit <commit>; echo "exit:$?"`; on a conflict, `git revert
--abort`, push nothing, and record it; otherwise run that commit's proof on the result before pushing. **A first-kind
point on a measurement** is recorded with the figure it affects, which the report then marks as disputed. Then remove
every worktree under `C:/w8/`, `git worktree prune`, remove `C:/w8` and `C:/b8`.

### Act 9 — the evidence and the report

**First, the session completes R's table** (rows for item 1 on HEAD's build and item 5) from act 4's lines and act 2's
times. Copy into `records/cc/reports/run8/`: each piece's `prediction.md` and findings files (as `<piece>_…`); I's
`callers.csv` and `callers.md`; S's patch, study commands, table script, pilot, validation, study tables and cost lines (not the raw decodes); D's grader
establishment; P's patch (as `P_profile.patch`, never applied to the main tree) and profile tables; R's audit; the
timings' lines; the two reviews; `G0/diff_start.txt`, `G0/start_lines.md`, `G0/act2_times.md` and `G0/presets_check.txt`; act 2's baseline comparison
summary (not the outputs). Run `python
tools/audit/size_cap_check.py; echo "exit:$?"`; stage the evidence by path.

Write `records/cc/reports/cc_report_fix_plan_run8_2026_12_23.md`: §1 the first checks and start lines (with wall
times); §2 the commits, with subjects, items closed and proofs, and every held patch and every measurement not established,
with its cause and figures; §3 **the callers** (I's table, summarized: every place
that starts an analysis, what span it asks for today, what the bounded context asks of it); §4 **the span study**
(S's validation, then per population: how often the reading converged, at what extent, its agreement with the whole
score and with the human analyses, the empty steps, and every case that grew to the whole score; the cost against the
whole-score decode); §5 **the profile** (where the time goes, by stage, at one thread and at the default, with the
range of three runs); §6 **the repeated analyses** (R's audit: each repeated whole-score analysis found in tests and
measurements, what this run already removed and the time saved, measured, and what a later run can remove, with the
saving marked as an estimate; and every whole-score run of this run, rule 11); §7 the reviews and what was reverted;
§8 departures from this instruction; §9 **for the user**, in plain words: what the measurement shows about the bounded
context (growing beyond the selection for evidence is decided, D-030 and D-260 to D-265, and is never presented
as an open question), the profile's finding, the saving, anything that moved that was not expected, and the open-items lines this
run would change (proposed, not written). Stage the report, commit (`report: run 8 of the fix plan`), push, check the
refs.

### What this run does not do

It does not build the bounded context in MuseScore (no change to the producer, the bridges or any caller in `src/`),
does not change P5's thread default (the user's Q2 (b) of 10:25: left as it is until this run's measurement), commits nothing of P3, regenerates no fitted record
(OI-422), refreshes no golden, writes no open-items row or status, and changes no analysis output. It does none of the
second re-baseline (17:28 Q3 to Q5).

## 4. The pieces' briefs

### I — every place that starts an analysis (read-only; no worktree)

1. With `git grep` over `src/` and `tools/` (all of `tools/`, including `tools/audit/`, and the test folders),
   list **every call site that starts a joint decode or produces a notation record**, directly or through any
   wrapper: `produceNotationRecord` (both overloads), `decodePiece`, `analyzeHarmonicContextAtTick` and its uncached
   test variant, the record cache's entry points, region tuning, annotation emit (chord symbols, Roman numerals,
   Nashville), implode (the chord track), the note seam, the status bar, the context menu, Tune as, the batch tool's
   joint paths, and every test and Python tool that runs the batch tool. Follow each wrapper to its callers until you
   reach a user action, a test or a tool entry. Also the legacy arm's analysis entry points, marked as such.
2. For each, in `<scratchpad>/I/callers.csv` (`id`, `file:line`, `function`, `reached_from` (the user action, test or
   tool), `span_today` (what music it analyzes now: whole score, or a range, read from the code), `uses_cache` (yes /
   no / bypassed, with why), `span_asked` (what the user's action actually selects: a note, a range, a passage, the
   whole score on explicit request, or none), `bounded_context_requires` (from D-260 and the 22:27 requirement: the
   selection grown for evidence, or the whole score as an explicit request), `count_test` (whether a test pins how
   many decodes it makes)), and a summary `callers.md`.
3. Premises to verify, not assume: that run 1's cache is dropped on every edit, undo and redo, and bypassed while a
   command is open (OI-401); which callers read it; whether any caller analyzes the whole score more than once for one
   user action.
4. Returns: the two files, its prediction, its notes. It changes nothing.

### S — the span study's instrument and the study (`tools/batch_analyze.cpp`; a new `tools/test_batch_analyze_span_study.py`)

**The question it answers** (the user's 18:21 Q2 (a)): with the C++ analysis as it is, if each selection's analysis
starts at the selection and grows until its reading of the selection stops changing (D-261, D-622), how often does it
converge, how far does it grow, how does its reading compare with the whole-score reading and with the human
analyses, and what does it cost? It builds **a measuring instrument only**: no change to the producer, the decoder or
any caller in `src/`. Growing beyond the selection is decided (D-030, D-260 to D-265); this measures how, not whether.

1. **Prediction first** (rule 6), with the premise list, each verified at the code: that `produceNotationRecord(const
   Piece&, sigFifths, declaredMode)` decodes exactly the events of the `Piece` it is given; **the slicing semantics**,
   mirroring `tools/joint_estimator/probe_decoder.py` `sub_piece` (the construction OI-206 declared the honest bounded
   context, `gen_window_study.py`): the span's events by index, the notes whose onset falls in those events, every
   tick, measure number and per-note covariate kept (renumbering would break `measure == 0`, the excluded pickup), then
   `prepare()`; **which facts the slicing changes at the span's edges** (read `Piece::prepare` and the factors: the
   fermata context, the approach window of four beats, notes sounding into the span, the cadence factor's look at the
   next event; the adapter's `ap`/`dp` carry outside context and are kept); **the key signature**: the adapter reads
   it at tick 0; the study uses that (as OI-206 did) and writes, per selection, whether a key signature changes inside
   its growth range; how the in-selection reading is read from a record (`spanViewSegments`; key, mode, chord); and
   what "empty" is (zero segments in the record, or `DecodeResult::complete` if read through `decodePiece`; say which).
2. **The flag:** add to the batch tool a diagnostic flag `--span-study <score> --selections <file.json> --out
   <file.json>` (names may follow the tool's conventions; say so). It loads the score and builds its adapter facts
   **once per score**, decodes the whole score **once per score** as the reference (with its own wall-time cap, marked
   truncated if hit, D-263), then for each selection in the file (a range of the adapter's metrical measures, never
   measure 0) and each step `n` it names: decodes the selection alone, then widened by `k·n` measures on each side for
   k = 1, 2, 3, … (clipped at the score's ends). A step counts towards a stop only if its decode and the previous
   step's are both non-empty (an empty span must not read as converged). **Stop test A** (the rule this study
   specifies, D-622's criterion): the in-selection reading is unchanged between two consecutive counted steps. The
   run continues until **stop test B** (unchanged across three consecutive counted steps) or the whole score, recording
   A's step on the way. For each step it writes: the span, the event count, the decode's wall time and, apart, the
   fixed cost of the record's assembly and table load, whether the decode was empty, and the in-selection reading
   (per segment overlapping the selection: start and end tick clipped to the selection, tonic, mode, chord). A **fixed-
   window mode** reproduces `gen_window_study.py`'s windows (its `m_lo`/`m_hi` for 4, 8 and 16 measures) for item 3
   (b), and a **facts-dump mode** writes each event's prepared facts for item 3 (c). It never changes another flag's output; it is off unless given.
3. **Its validation (an instrument is established before it is used, #19), run by the session first in act 6:**
   (a) the flag's whole-score reference decode (item 2) equals act 2's `<scratchpad>/F/start/baroque`
   analysis of that chorale (map the `.ours.json` fields to the record's segments, and say how), on the 20 chorales of
   `<scratchpad>/F/sample20.txt`; (b) **an oracle cross-check of the slicing:** in fixed-window mode with the tick-0
   key signature, every query's (key, class) equals `tools/joint_estimator/window_study_detail.json` on its 109 pieces
   and 1,485 queries, for its spans of 4, 8 and 16 measures only; any known input-parity exclusion is named before the run (from that file and OI-206), and any
   other difference is a failure; (c) on the 20 chorales, the prepared per-event facts of every event more than four
   beats and one event from either edge of a span equal the whole Piece's, and the edge differences are listed; (d)
   **the graders, by additivity:** S's restriction of a8's grading (for population (i): `compare_rn.grid_score_regions`
   on our regions and the When in Rome regions, both clipped to the selection, the When in Rome regions loaded as a8
   loads them, `dcml_parser.load_wir_regions` with its score root) applied measure by measure to the whole-score
   reading and summed reproduces a8's per-piece figures in `<scratchpad>/G0/a8_start` exactly, on the 20 chorales;
   and D's grader in its range mode does the same against D's whole-score figures, on 10 DCML pieces. (e) Two runs of
   the flag are identical once every timing field is removed. If (a), (b), (c) or (e) fails, the study is not
   established; if (d) fails for a grader, only that grader's column is withheld.
4. **The populations and selections** (seed 20261223 for every draw), **after a pilot**: the session runs 5 pieces of
   each population first and estimates each population's total at K processes; each population has a budget of four
   hours, and if its estimate exceeds it, the population is thinned by the stated rule and the report says so. (i) The
   gate's 316 chorales: every measure as a one-measure selection (thinning: every second measure); (ii) the DCML
   corpora `compare_rn.CROSS_CORPORA` names: 20 one-measure and 5 four-measure selections per piece (thinning: a
   random half of the pieces per corpus); (iii) the 23 large scores in `tools/notation_seams/large_score_profile_counts.json`:
   10 one-measure selections each (thinning: 5). **The step:** `n` = 1 measure for (i) and (ii), 2 for (iii), the
   specified rule; a second step (2, and 4 for (iii)) is run on a random fifth of the selections only as a **check of a
   premise** (design §3 item 8: the increment does not change the converged reading). **The caps:** 15 minutes per
   (score, selection, step) and 60 minutes per score, each hit marked truncated with its last step.
5. **The tables** (a scratchpad script; written to `<scratchpad>/S/study/`): per population: the share of selections
   that converged under A, and how many of those B would have extended (premature stops, D-622's lesson); the extent
   at convergence (measures each side; median, 90th percentile, maximum); the share that grew to the whole score; empty
   decodes per step; the share whose converged in-selection reading equals the whole-score reading (by duration
   within the selection: tonic, mode, chord, and all three); for (iii), how many selections get an answer where the
   whole score gives none (OI-215); **agreement with the human analyses** for (i) and (ii) through the graders
   established in item 3 (d); the second-step check; the selections with a key-signature change in their range. Every
   figure with a 95 % interval by resampling pieces (2,000 draws, seed 20261223, percentile), #24. Selections are
   matched to the human analyses by tick range only (the adapter's measures can differ from MuseScore's and from the
   DCML `mn`).
6. **The cost runs (act 7, alone):** on 3 chorales, 3 DCML pieces (one Mozart sonata movement included) and
   Brandenburg 4 III, 5 selections each at the specified step: the converged span's decode time and its fixed cost,
   apart, against the whole-score decode.
7. Returns: its patch (`S-1.patch`, flag plus test), the exact study commands and the pilot command (for the session),
   the selection files' generator, the table script, its prediction, its notes. The session runs the validation, the
   pilot and the study (act 6).

### D — a grader of the joint analysis against the DCML human analyses (read-only first; `tools/dcml_joint_grade.py` and `tools/tests/test_dcml_joint_grade.py` only if no tool serves)

1. Find whether a committed tool already grades the joint analysis's `.ours.json` against the DCML tables
   (`compare_rn.py`, `compare_analyses.py`, `rerun_dcml_comparison.py`): which fields it reads, which matcher, which
   of the DCML corpora, and on what output folder. Write what you find, with the lines.
2. **Establish it** (#19, #21): on the committed whole-score joint outputs of the DCML corpora (if they exist; else
   name the exact run the session must make in act 6, a whole-score run, rule 11), it must reproduce run 1's
   DCML-table figures (`records/cc/reports/cc_report_fix_plan_run1_2026_12_21.md`) exactly, or exactly after the named
   counting change of run 6 is applied; otherwise its column is **not established**.
3. It must also grade a list of (piece, tick range, reading), so S's converged readings can be graded within their
   selections; S's item 3 (d) establishes that mode by additivity. If no committed tool serves, write the smallest
   grader that reuses `dcml_parser` and the committed matcher (#6), as `tools/dcml_joint_grade.py` with
   `tools/tests/test_dcml_joint_grade.py`, in the worktree `C:/w8/D`, returned as `D-1.patch`.
4. Returns: its findings file, the patch if any, its prediction.

### P — where the decode's time goes (a patch for the profile build only; never committed)

1. Read the decode path from `produceNotationRecord` (the score overload) through `buildAdapterFacts`, the table and
   weight loads, `decodePiece` (its stages: candidate generation, content scoring, the DP, back-tracking) and
   `assembleNotationRecord` with `computePosteriorSlice`. Name each stage from its declaration.
2. Write a patch that times each stage with `std::chrono::steady_clock` and prints one line per stage to stderr when
   the environment variable `MUSE_JOINT_PROFILE=1` is set, and nothing otherwise; it changes no output. Count also the
   calls of the hot functions P4 and P5 changed (emission queries, content scorings).
3. Its scores: one chorale (bwv66.6), one Mozart piano sonata movement from `tools/dcml/mozart_piano_sonatas` (the
   first by name), and Brandenburg 4 III (the file run 7's timings used). Its check (for act 5): on each, the
   profile build's output equals HEAD's byte for byte.
4. **The profile's own cost:** the counters are thread-local (no shared atomic in the parallel stages); the profile is
   established only if its total wall time lies within HEAD's range at each thread setting (act 7), or its overhead is
   stated as a bound. The analysis (for the report, from act 7's lines): the share of the decode's wall time per
   stage, at one thread and at the default, median and range of three runs; whether P5's parallel part covers the stages where the time goes;
   and what a later speed change would have to target. No speed change is made in this run.
5. Returns: `P-1.patch`, the exact commands for act 7, its table script, its prediction.

### R — the repeated whole-score analyses in tests and measurements (read-only; no worktree)

1. **Presets:** first check 7's result (`<scratchpad>/G0/presets_check.txt`). List every place that runs the joint
   analysis once per preset (`run_bach_preset.py` callers, the gate's a8, the snapshot suite, `run_validation.py`,
   the instructions' proof steps) and what one pass instead of three would save, from act 2's wall times
   (`<scratchpad>/G0/act2_times.md`) and run 7's (Baroque 163 s, Jazz 184 s, Default 187 s, repeat 194 s, legacy 57 s).
2. **Tests:** which tests decode a whole score more than once for one score state (read each test that reaches the
   producer; `notationRecordProduceCount` where a test pins it; the snapshot suite's separate paths; the open-command
   loop of OI-401; Tune as), with each test's time from `<scratchpad>/G0/start_lines.md`.
3. **What could use a passage once spans exist:** tests and tools whose assertion concerns only a passage of the score
   they decode whole; for each, the passage and the estimated saving (marked as an estimate).
4. **Timing runs (act 7):** the slowest five snapshot tests from the start lines, three times each, alone (give the
   exact commands).
5. **The proof scheme this run uses** (one Baroque pass per C++ patch, the three presets once per run, no analysis
   pass for a Python patch): leave its row for the session, which fills it in act 9 from act 4's wall times against
   run 7's scheme.
6. Returns: `<scratchpad>/R/audit.md` (a table: place, what it repeats, how often, the time, the saving and whether
   measured or estimated), its prediction.

### B — B2-2 re-made on the committed staff rule (`tools/batch_analyze.cpp`; a new `tools/test_batch_analyze_B2_2.py`)

Its grounds: the ruling of 2026-12-22, 17:28 (Part B: the next run carries the held-back C++ work), run 7's worklist
and tests kept in sync (#11).

1. Read run 7's held patch `records/cc/reports/run7/held/B2-2.patch` and `held/B2-2.md`, its three rows (F-7.4-1,
   H-7.4-3, H-7.4-15; their texts and verdicts in `records/cowork/fix_plan/run7_worklist_2026_12_22.csv` and
   `records/cc/reports/run7/worklist_verdicts.csv`), and B1-4's committed change to which staves the tool leaves out.
2. First check whether H-7.4-15 is already fixed by B1-4 (then `already-fixed`, with the commit). Re-make the other
   fixes on HEAD, with a test whose "Chords" part follows the committed staff rule; the test must fail on HEAD.
3. Returns: `B-1.patch`, `lines.csv` for the three rows, its prediction. It changes no analysis output (proved by act 4
   step 3 with the legacy and dump passes).

### T — run 7's stale texts and OI-409's remainder (`src/composing/analysis/joint/jointrender.h`, `tools/theta_fit.py`, `BUILD_AND_TEST.md`, `tools/a8_rebaseline_measure.py`, `tools/c1_reliability.py`, `tools/calibration_fit.py`, `tools/cc_eg2_probe.py`, `tools/mode_grading_adjudication_probe.py`, `tools/tests/test_calibration_family_reads.py`, `tools/tests/test_eg2_oi125_probe_inputs.py`, `tools/tests/test_mode_grading_probe_inputs.py`, `tools/audit/corpus_arm_stamp.py`)

1. `jointrender.h:49-50`: carry the correction H-7.1-14 made in `jointrender.cpp` (B3, `records/cc/reports/run7/`).
2. `tools/theta_fit.py`'s docstring: correct the three statements run 7's report §9 lists as false since B5 (say what
   B5 publishes; do not make the tool read it: that is OI-424, group 3).
3. `BUILD_AND_TEST.md`: correct the statement that gate block (C) carries the same command pairs (R-2).
4. OI-409's remainder: make the files of this heading that read the manifest's names through `characterise_bir_false`
   (`cbf.ARM_*`, `cbf.MANIFEST_*`; confirm the list with `git grep` over all of `tools/`, `tools/audit/` included)
   import them from `run_bach_preset` (their one home), and nothing else. A test's expression may change to the new
   import; no pinned value changes. a8 byte-identical.
5. Returns: `T-1.patch` (texts), `T-2.patch` (imports), its prediction.

## 5. Notes for the session

- The study's figures inform the build (D-030, D-260 to D-265 decide the extent; the step is the requesting layer's
  choice, D-262; the stop is convergence, D-261 and D-622). Only the safety cap's size may go back to the user, and
  only if the figures show it matters. The report gives facts only; the Cowork side brings any question to the user.
- **Never write that whole-score analysis is removed:** this run only measures it. The build comes after.
- If a measurement step would need a change to `src/` beyond T's comments, it is not done here: record what it would
  need.
