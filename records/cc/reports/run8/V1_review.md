# V1 — review of run 8's measurements (act 8)

Reviewer V1, 2026-12-23. Scope (act 8): I's inventory against the code, S's validation and study, D's grader
establishment, P's profile, R's audit; for each: premises verified where claimed, figures quoted from generated files,
findings following from evidence, and every whole-score run listed (rule 11). Prediction:
`<scratchpad>/V1/prediction.md` (written first).

**What I did.** I read the line files the session named, each piece's prediction and findings, and checked claims at
the code with `git grep` / `git show` at the landing `bc23390e63` and at HEAD `f63b6de37a`, and with the Read tool.
I ran two read-only Python scripts over files the session's runs had already written. Both are in `<scratchpad>/V1/`,
and so is their output. `rn_parse_check.py` and `rn_parse_dur.py` import HEAD's `tools/compare_rn.py` (with
`-B` and `PYTHONDONTWRITEBYTECODE=1`) and parse the `.ours.json` of D's E1 and E2. I ran no analysis process, built
nothing and wrote nothing outside `<scratchpad>/V1/`.

`<scratchpad>` = `C:/Users/vince/AppData/Local/Temp/claude/s/955702481956/scratchpad`.

---

## First-kind points (each names the figure it affects; for the report to mark as disputed)

### FK-1 — D's joint RN columns: the establishment does not cover the RN strings the joint writer produces (#17d, #19)

**Figure affected:** `<scratchpad>/D/E2/joint_table.md`, columns "RN exact %" (all: 20.42) and "RN exact+partial %"
(all: 42.40), with every per-corpus row.

**What D claims** (`D/findings.md` §4): "D's whole-score joint column is established when E1, G1 and G3 pass ... it
reads the joint output's fields, which the joint writer writes". E1, G1 and G3 do pass: E1 gives `sha equal
586/586`, G1 gives `keys 125, differing 0`, G3 gives `keys 125, differing 0`. But all three run on **legacy-arm**
outputs. The step from "the grader is right on legacy outputs" to "the grader is right on joint outputs" is a
proxy→target premise (#17d). D supported it only by the fields being present, not by the values in them.

**What the values show** (`V1/rn_parse_joint.txt`, `V1/rn_parse_legacy.txt`, `V1/rn_parse_dur_joint.txt`):

- **Joint outputs (E2):** 1,592 of 89,013 regions (1.79 %; **1.62 % of region duration**) carry a `romanNumeral`
  that `compare_rn.split_rn(normalise_rn(·))` cannot parse. The strings are `It` (797), `It/ii` (576) and `N` (219).
  By corpus, by duration: cpe_bach 3.70 %, mozart 2.37 %, grieg 2.35 %, the others 0.32–1.24 %.
- **Legacy outputs (E1):** 11 of 62,447 regions (`Ger+6`). This is why the legacy reproduction cannot have tested
  these strings.
- **What happens to an unparsed region:** `classify_pair` (`tools/compare_rn.py:621-639`) falls back to the root
  alone, so such a cell is `partial` or `root_err` and is never `exact`. RN exact is therefore biased down and
  exact+partial biased up. Each bias is at most the unparsed share of the scored duration (≤ 1.62 points overall,
  larger on cpe_bach, mozart and grieg).
- **Not affected:** the root columns. I checked that `root_agree_dur = scored_dur − bucket root_err` on 534 of 534
  pieces, and the fallback still grades the root.

**Remedy for the report:** mark the two RN columns **disputed**, with the stated bound, or recompute them with
the unparsed cells counted apart.

### FK-2 — D's "key local %" column is not established (#19)

**Figure affected:** `D/E2/joint_table.md`, column "key local %" (all: 63.02, and every per-corpus row).

**Why it is not established:**

- **No check of its values:** the column comes from `dcml_joint_grade`'s new local-key reading, the DCML `localkey`
  resolved by `dcml_parser._resolve_dcml_key` (`tools/dcml_joint_grade.py:88-105`). No recorded value was
  reproduced for it, and no oracle checked it. D says so itself (`D/findings.md` §5): "These key columns have no
  recorded figure to reproduce: establishable by additivity only".
- **Additivity is not enough:** D's M-c shows only that the range mode sums to the whole mode on legacy outputs. It
  says nothing about whether the key verdicts are correct. S's item 3 (d) never ran.
- **G1 and G3 do not cover it:** their 125 keys do not include this column.
- **The table does not mark it:** it stands in `joint_table.md` beside the established columns with no label.

**Remedy for the report:** mark it **not established**, or leave it out.

### FK-3 — D's joint table carries no uncertainty (#24)

**Figure affected:** every percentage in `D/E2/joint_table.md`.

**Why it matters:**

- **No uncertainty anywhere:** no figure in the table has an interval. S's brief (item 5) asks for these same
  agreement columns with a 95 % piece-resampled interval (2,000 draws, seed 20261223, percentile). The whole-score
  column is the reference those intervals were for.
- **Coverage is easy to misread:** the "all" row covers 534 of 586 movements. The 52 empty analyses (exit 3, "no
  state reaches the end of the piece") are skipped by the grader, not scored as zero. The table lists them, but an
  aggregate quoted alone reads as covering the whole corpus.

**Remedy for the report:** report no figure from the table as a finding without its interval. State it as "on 534
of 586 movements; 52 gave no analysis".

### FK-4 — R's STOP 1 is correct: five of act 2's dump baselines (and B-1's matching proof passes) measured the plain joint output, not the dump writers

**Figure affected:** the act-2 dump baselines `F/start_dumps/<flag>/` for `--dump-cadence-anchor`,
`--dump-tonicization`, `--dump-l5`, `--dump-modulation` and `--dump-joint-key`, and B-1's "dump passes, each equal"
for the same five flags (`C/B-1/cmp_dump_dump-*.txt`).

**Verified at the code:**

- **At the landing** (`git show bc23390e63:tools/batch_analyze.cpp`): the `--joint-inference` branch returns at
  :6397-6418, before the only uses of those five flags (:6456, :6481, :6516).
- **At HEAD** (`f63b6de37a`): the same order holds (joint branch :6449; `dumpCadenceAnchor…` :6508; `writeJson`
  :6533 and :6568).
- **Not affected:** `--dump-fullspine` is handled before the joint branch (:6312, HEAD :6364), so it and
  `--fullspine-no-override` did test their writer.

**R's measurement:** all five folders equal `F/start/baroque`'s files and each other, 20/20
(`R/dump_passes_compare.txt`).

**Consequence:** for those five flags, "equal before and after" proves only that the joint output is unchanged, which
the Baroque pass already proves. It is not evidence that the dump writers are unchanged.

**Remedy for the report:** say so in §2 (B-1's proof) and §8. This bears on V2's review of B-1, and it applies to run
7's B1, B2 and B5 proofs too, as R notes.

---

## Other points (second kind)

### I — every place that starts an analysis

**Verdict: sound.** I re-checked these claims at the code. Each holds.

- **The call sites:** the producer and decoder call sites (`git grep` at HEAD and at the landing; the batch-tool
  lines 4141, 4481, 4660, 4810, 5084 and 5330 at the landing match I's CSV).
- **P12 is unreachable:** `addAnalyzedHarmonyToSelection` has no caller in `src/` other than its declaration,
  override, mock and test comments.
- **Cache bypass and drop:** the bypass inside an open command and the drop on the changes channel
  (`notationcomposingbridge.cpp:709-737`).
- **Whole-score fallbacks:** the `[0, endTick)` fallbacks of `tuneSelection` and `implodeToChordTrack`
  (`notationinteraction.cpp:8769-8772`, :8806-8809). Both actions are registered without `hasSelection` and with
  `UiCtxProjectOpened` (`src/notationscene/internal/notationactioncontroller.cpp:420-428` against :406;
  `src/notationscene/internal/notationuiactions.cpp:442-453`).
- **Status-bar refresh:** it runs on every `notationChanged` (`notationaccessibility.cpp:48-50`).
- **Roman lookahead:** `kMaxPivotLookaheadRegions = 8` (`sectionanalyzer.h:114`).

**Things the report should carry:**

- **File paths:** I cites `notationactioncontroller.cpp` and `notationuiactions.cpp` without their folder. They live
  in `src/notationscene/internal/`, not `src/notation/internal/`.
- **Two premises not established,** both disclosed by I: the false-negative path (a status-bar refresh fired inside
  an open command), and the ambient record flag in `notation_tests`. R says the same of the second. The report
  should keep both as "not established", not as facts.
- **The surprise:** I's E5 contradicts OI-401's title ("decodes the whole score once per selected note"), because no
  user action reaches that loop. Surfaced correctly (#13). The open-items line belongs in §9 as proposed.

### S — the span study's instrument and the study

**Nothing to review as a measurement.** S-1 was held, so act 6's validation, the pilot, the study and the act-7
cost runs did not run. No study figure exists in the line files, and none should appear in §4. §4 should say "not
established (S-1 held)" and give its cause from `held/S-1.md`.

**What S produced:**

- **`S/precheck_grade_additivity.txt`** (S's restriction of a8's grading, checked against `G0/a8_start` on the 20
  chorales, no analysis process) gives `OVERALL: PASS`. One of its PASS lines is empty: `bwv7.7: ... scored=0`. In
  effect that is 18 real checks plus one empty one, not 19. Note it when S's (d) is run in a later run.
- **S's prediction and its test runs disagree.** The prediction says "I run no analysis process ... my one-process
  quota is unused". But `S/test_on_code_before.txt` shows S ran its test from `C:\w8\S` against a binary. The run
  failed at case 3 (`unknown option '--span-study'`). Its earlier cases launch `batch_analyze`, and no wall time is
  recorded for them. A rule-11 listing item (below).

### D — the grader's establishment

- **E1, G1, G2 and G3 pass as recorded.** E1: `586 jobs, wall 433.3s, sha equal 586/586, job set equal True`. G1
  and G3: `differing 0`. G2: moves only at `82924c12e4` (71 keys), `4d41004edc` (27 keys) and `c5bb8b6cbe` (4 keys).
- **The criterion D met is not the brief's literal one.** The brief accepts reproduction "exactly after the named
  counting change of run 6". What was shown is exact reproduction at run 1's commit (G1), the moves to HEAD
  attributed to three named commits (two of run 6, one of run 7; the run-7 counting change `4c8a808d6f` moves
  nothing), and the new tool equal to HEAD's committed functions (G3). That is a sound chain. The report should
  state it as such and quote E1's numbers (71 and 27 keys), not the legacy-folder ones in `D/findings.md` §3 (68
  and 29), which came from other inputs.
- **Departures for §8:**
  - E1 ran **run 1's binary**, which lives in another session's scratchpad (`…/579797358681/scratchpad/bin/`) and is
    not durable. The instruction names no such binary.
  - D's establishment runs ran although S-1 was held. Act 6 places them "once S's commit is pushed and built". The
    runs do not depend on S, so the outcome is unaffected, but it is a departure.
- **52 of 586 joint decodes are empty** (exit 3; Beethoven 21, Mozart 8, and others; listed in `joint_table.md`).
  For the joint arm on these corpora, an 8.9 % no-answer rate is a fact the report should state in §9. D's
  prediction did not foresee it: it expected long movements to approach the time cap, and none did (exit codes only
  0 and 3).

### P — where the decode's time goes

- **Figures are quoted correctly.** I recomputed the act-7 wall medians and ranges from `P/act7_A/runs.csv`, and
  they equal `profile_tables_A.md`'s cost rows. The outputs are byte-equal to HEAD's: 1 distinct hash per score;
  act 5 checks A and B `OVERALL: PASS`, 0 pairs differing.
- **The profile is established by bound, as the brief allows.** Three settings lie outside HEAD's range: K279-1 at
  1 thread (+11.04 %), Brandenburg at 1 thread (+7.91 %) and Part B on K279-1 and Brandenburg (+13.61 %, +6.27 %).
  The bound, (profile max − HEAD min) / HEAD min, is conservative: it folds in run-to-run noise. On Brandenburg at
  1 thread the profile's median is even below HEAD's (104.4 s against 110.2 s).
- **The per-stage shares are of a restructured loop.** P's profile build computes the same-key chord-transition
  values into a buffer first, then runs the comparison (`P/prediction.md`). The overhead bound applies to the total,
  not to each stage, so the split `same_key_query` / `same_key_compare` describes the profile build's loop. The main
  finding survives any distribution of the overhead: the transition pass is 93–97 % of the decode, `same_key_query`
  79–90 %, content scoring (P5's parallel stage) 0.4–1.9 %, and the default thread count gains nothing. The report
  should say the split is of the profile build's loop.
- **The predicted range was exceeded.** P predicted chord-transition queries at 40–80 % of the decode. The tables
  show 78.8–89.6 % (bwv66.6 89 %, Brandenburg 83 %). The direction was right but the upper bound was passed. Small,
  but by #17b it should be stated beside the prediction.
- **Departures for §8 (act 5):**
  - **Two failed configures before the third succeeded.** `P/act5_build.log`: `C:/w8/Pb/muse/framework` missing
    (the worktree had no submodule), `BUILD_EXIT:1`. `P/act5_build2.log`: `asiosdk_Populate` unknown,
    `BUILD_EXIT:1`. `P/act5_build3.log`: `BUILD_EXIT:0`.
  - **The build differed from "the same -D options".** It was configured with an added
    `-DFETCHCONTENT_FULLY_DISCONNECTED=ON` and `_deps` seeded from the main build (`scripts/seed_deps.py`).
  - **Under rule 5 a failed build is a STOP for its measurement.** The session went on after fixing the environment.
    The byte-equal outputs and the bounded totals show the profile was not compromised, but the report must record
    the departure and the fix.
- **P returned two patches** (`P-1.patch` and `P-2.patch`, the latter for `tools/batch_analyze.cpp`'s process
  stages). Act 9 should copy both, or their union, as the profile patch.

### R — the repeated whole-score analyses

- **Figures are quoted correctly.** Every time is quoted from `R/times.md` / `R/times.json` (generated from
  `G0/`), with the load stated. Estimates are labeled. I checked the B5 duplicate-command claim at the code (the
  `--fullspine-no-override` calls at lines 126, 154 and 256).
- **Re-base rows 4–6 and §3 on act 7's alone timings.** These savings come from start-line times measured under
  8-way load. Act 7 measured the five slowest tests alone, and they are about a third lower (K279-1 123.6 s under
  load against 82.4 s median alone; K280-1 112.3 against 75.3; BWV806 prelude 100.3 against 71.8; gigue 81.5
  against 54.8; Chopin op30-2 47.5 against 31.6, `R/act7/lines.md`). For these five, the report should use act 7's
  medians and ranges.
- **Row 2 can now be measured.** R estimated Jazz plus Default at 902.8 s. This run measured them in act 4's final
  three-preset check: 451.7 + 444.3 = 896.0 s at 8 workers (`C/final_times.md`). The session should use the
  measured figure.
- **Row 18's saving is a sound measured figure.** The five redundant dump passes take 154.5 s per set, verified
  (FK-4).
- **Note 2 is a sound finding for the Cowork side.** `stage5_2_2c_byteproof.py` and `hardening_battery.py` gate 5
  compare a legacy regeneration with the joint corpus: 0 of 352 equal (`R/legacy_vs_committed.txt`).

### Rule 11 — every whole-score run must be listed in report §6 with its wall time

The report is not yet written. Here are the runs found in the line files and where each wall time lives:

| Who / act | Runs | Wall time source |
|---|---|---|
| Session, first check 8 | the suite at the start | `G0/start_lines.md` |
| Session, act 2 | 10 passes: Baroque joint 451.4, repeat 447.7, legacy 249.1, seven 20-chorale dump passes | `G0/act2_times.md` |
| Session, act 4 | the suite for T-1, T-2, B-1, D-1, S-1 and S-1_restore | `C/<patch>/suite_lines.txt` (`wall_s`) |
| Session, act 4 | B-1: 9 passes | `C/B-1/pass_times.md` |
| Session, act 4 | S-1 (held): Baroque 460.3 | `C/S-1/pass_times.md` |
| Session, act 4 | the behavior tests on the code before | `C/<patch>/test_before.txt` (wall time not seen: check) |
| Session, act 4 | final Jazz 451.7 and Default 444.3 | `C/final_times.md` |
| Session, act 5 | P's check: 12 + 6 runs | `P/act5_check_{A,B}/runs.csv` |
| Session, act 6 | D's E1: 586 legacy runs with run 1's binary, 433.3 s | `D/E1_run.txt` |
| Session, act 6 | D's E2: 586 joint runs, 2027.5 s | `D/E2_run.txt` |
| Session, act 7 | P: 36 + 18 runs | `P/act7_{A,B}/runs.csv` |
| Session, act 7 | R: 15 runs | `R/act7/lines.md` |
| P (piece) | `selfcheck1`, 4 runs on bwv66.6 | `P/selfcheck1/runs.csv` |
| P (piece) | `selfcheck2`, 4 runs including Brandenburg 212.5 s and 126.1 s, K279-1 53.4 s and 34.5 s | `P/selfcheck2/runs.csv` |
| S (piece) | its test on the code before | `S/test_on_code_before.txt` (**no wall time**) |
| B (piece) | its test and checks on HEAD | `B/head_run/`, `B/head_check2.txt`, `B/head_variant.txt` (small generated scores; wall time not seen: check) |

**The pieces' runs fall outside rule 11's list.** P's self-checks are whole-score runs, and rule 11's list of
permitted whole-score runs does not name them. Its own rule allowed them under P's quota. Rule 11 still requires
them in §6 with their wall times, as it does S's and B's runs; the report should list them as pieces' runs.

**"Nothing else ran" in act 7** rests on timestamps. E2 ended at 15:11:29 (the manifest's modification time). Act 7
started at 15:13:09 (`act7_log.md`). The `Get-Process` result is recorded only at the end of each P part ("analysis
processes alive at the end: 0"), with no record before act 7 began. The report should state the pre-act-7 check, if
the session made it.

---

## Prediction against finding

- **First-kind points:** I predicted 0 to 3; I found 4, all on D's joint table and on act 2's dump baselines.
- **D:** I predicted some figure matched only after an adjustment the brief does not name (about 30 %). Partly
  right: the chain runs through three named commits, not one.
- **P:** I predicted overhead outside HEAD's range on at least one setting (about 40 %). Right, on four settings,
  all stated as bounds. I predicted the DP or content scoring would take more than 50 %: the DP alone takes 93–97 %.
- **R:** I predicted at least one figure not traceable to a generated file (about 50 %). Wrong: every figure is
  traced. The problem is the load the times were measured under, which R discloses.
- **Rule 11:** I predicted 1 or 2 runs without a wall time. Found: S's test on the code before has none; the
  behavior-test runs need checking.
- **Not foreseen:** the joint RN strings `It`, `It/ii` and `N` that the grader cannot parse (FK-1), and the 52
  empty joint decodes.
