# V1 — review of run 9's measurements (act 8)

Reviewer V1. I read §1, acts 4a to 8 and the briefs of R and E in
`C:\s\MS\records\cc\instructions\cc_instruction_fix_plan_run9_2026_12_23.md`, the draft
`SP/report_draft_all.md` (SP = `C:/Users/vince/AppData/Local/Temp/claude/s/821864855154/scratchpad`), the running notes,
and the generated files under `SP/S`, `SP/R`, `SP/E`, `SP/act5`, `SP/act7` and `SP/G0`. I wrote nothing outside `SP/V1/`
and ran no analysis process. My checks are light Python scripts on scratchpad files: `SP/V1/inspect_study.py`,
`empty_steps.py`, `cost_growth.py`, `study_log.py`, `queue_spans.py`, `window_files.py`, `mtimes.py`. Their outputs are
`SP/V1/inspect_study.txt`, `inspect_study_graded.txt`, `empty_steps.txt` and `cost_growth.txt`; the other scripts printed
to the console, and the lines I rely on are quoted below. "Draft:N" means line N of `SP/report_draft_all.md`.

**Figures I checked against their files (about 130):**
- §3.3: every cell of both tables against `S/study/tables/tables.md`.
- §3.4: every cell against `S/study/cost_lines.json`.
- §3.1: every row against `S/study/validation/check_{a..e}.txt` and `S/study/adapter_establishment.txt`.
- §3.2: against `S/study/pilot_estimate.txt`, `logs/pilot.tsv`, `logs/study.tsv`, `logs/study_chain.log` and
  `logs/study_draw.log`.
- The 63 cases of the whole-score list against `tables/whole_score_cases.txt` and `E/summary52.json` / `E_diagnosis.csv`.
- §4: against `E/summary52.json`, `E_establishment.md`, `E0_fit_firecount.json` and `chorale_empty_check.json`.
- §5: against `R/runs/*.log`, `R/runs/cmp_base1_*.txt`, `R/runs/old/_run_record.json`, `R/commit_list.md` and
  `act5/build_old_*.log`.
- §6: every wall time against `G0/start_lines.md`, `G0/act2_times.md`, `G0/proof_times.md`, `*/suite_*/summary.md`,
  `R/runs/*.log`, `R/check2_stdout.txt`, `E/facts/summary_*.json`, `S/study/logs/*.tsv` and `act7/lines.md`.

All match except the points below.

---

## First kind

### FK-1 — Six figures in the §3.3 tables are mis-rounded from `tables.md` (hand transcription, #17f)

| draft | as printed | `S/study/tables/tables.md` | correct |
|---|---|---|---|
| Draft:151, (ii) second-step check, lower bound | 92.1 | line 60: `0.920487…` | **92.0** |
| Draft:159, (i) root, whole-score reading, lower bound | 86.6 | line 25: `0.865456…` | **86.5** |
| Draft:161, (i) key local, grown reading, upper bound | 83.6 | line 24: `0.835488…` | **83.5** |
| Draft:162, (ii) root, grown reading, point | 63.1 | line 54: `0.630462…` | **63.0** |
| Draft:162, (ii) root, whole-score reading, lower bound | 61.7 | line 57: `0.616483…` | **61.6** |
| Draft:164, (ii) key local, whole-score reading, upper bound | 69.5 | line 59: `0.694493…` | **69.4** |

None of them changes a finding. All other cells of both tables match.

### FK-2 — §3.2's "(ii)'s real mean was about 345 s a piece … so (ii) alone took about 4.7 hours" is not from any generated file, and the log gives other figures

- **Where:** Draft:125-127, and `report_notes.md:97` (no source named there).
- **What the log says:** `S/study/logs/study.tsv`, summarized by `SP/V1/study_log.py`:
  - (ii): 295 jobs, **mean 301.5 s per piece**.
  - Sum of the walls over 6 processes: **4.12 h**.
  - Elapsed from (ii)'s first start (22:38:23) to its last end (03:13:10): **4.58 h**, interleaved with (iii) and (i)
    in the one queue.
- 345 s matches neither, and 4.7 h is neither of the last two.
- **Remedy:** quote 301.5 s and 4.12 h (or 4.58 h elapsed, saying which).
- **Same point, second figure:** (ii) went over its four-hour budget after thinning on the sum-of-walls measure too
  (4.12 h). §8 should say so (see SK-8).

### FK-3 — 15 drawn (ii) selections never ran, and no figure or sentence says so; the "truncated by a cap" row is half the real share

- **The draw:** `S/study/logs/study_draw.log` gives `'ii': {'pieces': 295, 'selections': 7177, …}`.
- **The tables:** they analyze **7,162** (`tables.md:34`; Draft:141).
- **Where the 15 went:** `SP/V1/inspect_study.txt` lines 5 and 7.
  - The two score-cap runs wrote only 22 of 25 selections (`beethoven__n09op59-3_01`) and 13 of 25 (`mozart__K309-3`).
  - The cap stopped them before the remaining 3 + 12 = **15 selections** started.
  - Those 15 are absent from every denominator.
- **What the draft says instead:**
  - "2 reached the 60-minute score cap …, marked truncated" (Draft:130).
  - "truncated by a cap 0.21 %" (Draft:146). That figure counts only the 15 selections that started and were cut
    (`ends` in `inspect_study.txt:4`: capSelection 17 and capScore 2 over all steps; 15 at the first step).
- **The real share:** a cap prevented an answer for **30 of 7,177 drawn selections (0.42 %)**, not 0.21 %.
- **Remedy:** state the draw (7,177), the 15 never started, and either correct the row or add a row for them (#12).

### FK-4 — "the grown reading and the whole-score reading graded the same way on the same selections" is not what the (ii) human-agreement rows compare

- **Where:** Draft:154-155 and 162-169.
- **Why the bases differ:** `tools/dcml_joint_grade.py:127-128` (`if not ours_regions …: return g`) and `:155` (a cell
  with no region of ours is skipped). So a selection whose whole-score reading is empty adds **nothing** to the
  whole-score column, while its grown reading is graded.
- **The 668 such (ii) selections** (`tables.md:51`) therefore enter only the grown column. By `SP/V1/inspect_study_graded.txt`:
  - Scored duration: grown **18,593,580** ticks against whole **16,987,140**.
  - The grown column holds **1,605,360 ticks (8.6 %)** the whole-score column does not.
  - On that extra material its root agreement is 62.0 % and its RN agreement 20.6 %.
- **On matched selections** (whole-score reading not empty), same bootstrap:

| matched selections | grown reading | whole-score reading |
|---|---|---|
| root | 63.1 % [61.7, 64.6] | 63.1 % [61.7, 64.6] |
| RN | 22.8 % [21.4, 24.1] | 22.7 % [21.3, 24.1] |

- **So:** the conclusion ("as good as") survives on matched data. The stated method is wrong, though, and the printed
  (ii) rows compare unequal bases.
- **Remedy:** give the matched figures, or state the two scored durations and the 668 left out of the whole-score
  column. (i) is not affected (0 empty whole-score readings, `tables.md:21`).

### FK-5 — The (ii) Roman-numeral column carries run 8's V1 FK-1 bias, and the draft presents it as established

- **Where:** Draft:96-97 and 163.
- **The bias:** run 8's V1 FK-1 (`records/cc/reports/run8/V1_review.md:21-47`).
  - On joint-arm outputs, the strings `It`, `It/ii` and `N` are unparseable by `compare_rn.split_rn`.
  - `classify_pair` (`tools/compare_rn.py:621-628`, unchanged since: the last commits to `compare_rn.py` and
    `dcml_joint_grade.py` are of 2026-12-22 and 2026-12-23 12:31) then falls back to root-only, so such a cell is
    never `exact`.
  - The adapter takes `b_rn_agree = bucket_dur["exact"]` (`SP/S/dcml_grader_adapter.py:40-42`), so it inherits the bias.
- **The study's outputs carry these strings:** a search of `S/study/study/ii/*.jsonl` for
  `"romanNumeral": "It"|"It/ii"|"N"` finds 1,017 matching lines in 203 of the 295 files.
- **Why (d) does not cover it:** the adapter's establishment (d) is additivity only. Run 8's V1 FK-2 already ruled
  additivity "not enough" to establish a verdict's correctness.
- **Draft:96-97** says nothing beyond the key column is unestablished.
- **Remedy:** mark the (ii) RN absolute values **disputed**, with FK-1's bound (at most the unparsed share of scored
  duration, about 1.6 points overall in run 8). Say that the grown-against-whole comparison is unaffected, since both
  sides use the same grader on the same strings.

### FK-6 — "Empty steps rise with k only because the selections still growing at large k are those in movements whose whole decode is empty" is not supported

- **Where:** Draft:171-173. No generated file computes this; it is a causal claim (#18).
- **By `SP/V1/empty_steps.txt`, population (ii):**
  - Of 3,325 empty steps at k ≥ 4, **673 (20 %) are in movements whose whole decode is not empty**.
  - Of the 115 empty selection-alone decodes (k = 0), 84 are too.
- **Population (iii):** all 621 empty steps at k ≥ 4 are in whole-empty movements, as claimed.
- **Remedy:** replace "only because" with the measured split.

### FK-7 — "Act 4b removed P5's tests, which saved about 40 s of composing_tests per suite run" (Draft:240-241) conflicts with the generated start log

- **What the start log measures:** `SP/G0/suite_start/composing_tests.txt:2208`,
  `[----------] 3 tests from JointParallelDecodeTests (64989 ms total)`. That is **65.0 s** for the removed suite, under
  the same load as the 205.5 s figure.
- **Where "about 40 s" comes from:** 205.5 s less 163.9 s, two runs under different loads. The draft itself calls it
  "not a timing under rule 10".
- **Remedy:** quote 65.0 s from the start log, under the start suite's load (8), or drop the figure.

### §6 completeness (rule 11)

**No whole-score run is missing.** Each run in rule 11's list is in Draft:205-220. That covers the start suite, act 2,
S-1's, X-2's, X-1's and F-1's proofs, Jazz and Default, act 5's control and old state, the measure tables, validation
(a), (b), (c) and (e), the pilot, the study, act 7's cost and X timings, R's 2-chorale run and E's three facts runs. Each
figure matches its log: `queue_spans.py` gives (a) 38 s, (b) 2,063 s = 34.4 min, (c) 20 s, (e) 179 s, the pilot
2,784 s = 46.4 min, and the study 23,507 s = 6 h 32 min. Rule 11 also asks for each run's wall time; three are listed
without one (SK-9).

---

## Second kind

**SK-1 — The commands as run are not all in the scratchpad copy, and the draft does not yet list the changes.**
- `S/commands_run9.md` writes out only sections 0 to 2. Sections 3 to 6 as run live in `S/run_pilot.sh`,
  `S/run_study.sh` and `act7/act7_timings.py`.
- I found **no** written command for:
  - the tables run with `--dcml-grader` (only its output, `S/study/tables.log`);
  - `establish_adapter.py`;
  - the `draw … --thin ii` step.
- Act 6 asks that every change be "listed in the report", and act 9 asks that "every corrected command" be copied.
- The draft's §3 lists neither the command changes nor the two corrections to `span_study_tables.py` (act 6 item 3).
  Its §8 lists only the one-queue change.

**SK-2 — Act 6 item 3's two corrections are exactly what was asked** (`difflib` of `S/tools_orig/span_study_tables.py`
against `S/tools/span_study_tables.py`).
- **Correction 1:** `if pop in ("ii", "iii")` (new :273).
- **Correction 2:** `wholeSelEmpty` excludes a selection from the `ag_*` figures (new :194-198), and a share row and a
  count row of their own (new :268-271).
- The other four scripts are byte-identical to run 8's.
- **One label point.** The draft's row "of those, the grown reading gives an answer" (Draft:149):
  - It sits under the selection-level row (`wholeSelEmpty`).
  - Its figure is based on the score-level `wholeEmpty` (:274-277).
  - The two counts coincide here (668 = 668, 130 = 130; `tables.md:51,53,83,85`), so the figure stands. The label
    should name its base.

**SK-3 — The adapter's mapping is exactly act 6 item 2's** (`dcml_grader_adapter.py:38-49`).
- `b_root_agree` = `root_agree_dur`; `b_root_dis` = `scored_dur − root_agree_dur`.
- `b_rn_agree` = `bucket_dur["exact"]`; `b_rn_dis` = `scored_dur − exact`.
- The two key tallies come from `key_local_dur` agree / disagree.
- It works over `grid_over_range`, with the region dicts turned into region objects by `compare_analyses._load_region`.
- Its establishment matches the item: 10 pieces, seed 20261223, a measure partition from −∞ to +∞, both sides on the
  study's own reference reading. The draw from the 266 complete, non-empty references is departure 6.
- **One proxy point (#17d).** The establishment exercises only whole readings. On a grown (partial) reading,
  `_dcml_time_spans` (`tools/compare_analyses.py:751-785`) depends on our regions:
  - `piece_end` is the last label's end;
  - the measure anchors place labels without `abs_tick`.
- Summing `anchor_placed_rows` over the study's (ii) gradings would show whether the second path ever fires.

**SK-4 — Validation (d) for population (i): "19/19" includes one vacuous pass, and it checks only some tallies.**
- `check_d.txt:18` shows `bwv7.7 … scored=0/0`, so 18 non-vacuous.
- `span_study_check.py:192-199` compares root failures (variants (a) and (b)), the scored and unscored durations and
  the RN buckets. It does **not** compare `b_rn_agree` or `b_key_agree_local` / `b_key_dis_local` against a8's
  per-piece values.
- The (i) key and RN tallies ride the same cut cells with a8's own per-cell verdicts (`span_study_grade.py:89-96`), so
  additivity carries over by construction. Still, say that (d) compared root and buckets only.

**SK-5 — §3.4 compares one step's decode, not the growth's cost.** The draft says so (Draft:186-187). From
`S/study/cost/r1..r3`, `SP/V1/cost_growth.txt`:
- **Growth up to stop test A, summed over its steps:** below the whole-score decode on all 35 selections.
- **Growth to the run's end (stop test B):** above it for some selections on 4 of the 7 scores:
  - bwv438: up to 6,270 ms against 3,639 ms;
  - bwv164.6: 3,579 against 2,919;
  - bwv418: 5,117 against 4,340;
  - Corelli op. 1/10 ii: 6,347 against 5,699.
- The cumulative figure is what a user waits for; I suggest adding it.

**SK-6 — Act 7's "nothing else ran" has no recorded `Get-Process` output, but the files corroborate it.**
- `SP/V1/window_files.py` over SP, `ninja_build_rel` and `tools/reports` for 04:44:40-05:06:10 finds only:
  - act 7's own files;
  - `S/study/cost/*`, `S/study/logs/cost.tsv`, `S/study/cost_lines.json`;
  - one draft file written by the session.
- The study ended at 04:24:57, the tables at 04:44:29 and E at 20:19.
- Record the `Get-Process` check in the evidence.

**SK-7 — X-1's saving.** Before is `<scratchpad>/bin/composing_tests.exe` (the start build); after is HEAD, which also
carries S-1 and F-1, the decoder back on one thread. Act 7 prescribes exactly this pair. Still, the measured 7.4 s
includes any effect of F-1 on those three tests' decode; P5's removal would make the after side slower, so the saving
is if anything understated. Say so.

**SK-8 — Departures §8 should add that (ii) exceeded its four-hour budget even after thinning** (4.12 h of 6-process
time, FK-2). Act 6 item 4 sets the budget; the draft reports the overrun only as a low estimate.

**SK-9 — Three §6 entries are "not timed"** (Draft:209-211), though rule 11 asks for each run's wall time. X-1's
"changed tests alone" carry gtest times in `X/session/x1_alone_*.txt`; for example,
`x1_alone_MapsRecordFieldsFaithfullyOverTheWholeSpan.txt:10` reads `(4565 ms total)`. Quote them.

**SK-10 — "No build overlapped a queue" (Draft:222-226) is supported by the logs.**
- Each build log ends in `BUILD_EXIT 0`: `act5/build_old_state.log:315`, `build_old_control.log:612`, and the X-1, S-1
  and F-1 logs.
- Their last writes (20:35:22, 20:38:14, 20:58:31, 20:58:51) fall between validation's end (20:30:38) and the pilot's
  start (21:02:42).
- The old-state executable's mtime is 20:58:30 (`R/runs/old/_run_record.json` `exe.mtime`).
- The "lingering child processes" behind the wrappers' late returns (up to 21:13:52) are not identified. Name them, or
  drop the clause. Neither cap hit (23:41-00:41, 02:13-03:13; `study.tsv`) overlaps a build.

**SK-11 — E's diagnosis.**
- **The finding "all 52 by the member gate" follows from its evidence.**
  - The scan reproduces every gate counter on the 326 fit pieces (`E0_fit_firecount.json`, `allEqual: true`).
  - It reproduces them on the 23 large scores too (`E_establishment.md` (a): 312 / 291 / 21 equal, 23/23).
  - Its reachability verdict equals the decoder's outcome on 586/586 (c).
  - On the 52, `summary52.json` gives `deadEndGate` member gate 52 and `fitEvents` 0.
- **Two limits to state:**
  1. The dead end's **location** (tick, measure, beat) for each movement is the scan's own. The decoder prints only
     its exit code and event count, so the location is not cross-checked at the objects.
  2. Check (c) compares against run 8's E2 manifest, read from run 8's scratchpad, which is not durable (departure 8).
     Copy that manifest, or the 586 exit codes, into `records/cc/reports/run9/` beside E's establishment.
- **Code citations.** Draft:278 and :283 cite `jointdecoder.cpp:690-693` and `:111-112`. Those are **landing** line
  numbers (`c38c69fcb2`, as E says). At the report's HEAD `4df1072099`, after F-1, the member gate is at `:522-524` and
  the measure-0 exclusion at `:103-104`. Say "at the landing".

**SK-12 — Act 5's "no difference to attribute" follows, and its control holds.**
- **The control:** the start commit built in `C:/b9/old` (sha256 `d805…`) gives the baseline 20/20
  (`cmp_base1_control.txt:9-10`).
- **The old state:** its build (`075f…`, 14 steps, `act5/build_old_state.log:300-315`) differs from the start binary
  (`c233…`) and in its `--help` (`act5/help_diff.txt`).
- **The comparison:** old against the baseline is 20/20 identical in every section (`cmp_base1_old.txt:9-10`).
- **The conclusion's scope:** "none of the 18 commits changed what this command writes on these chorales" is correctly
  limited to the 20 chorales and the Baroque legacy path.
- **The reach statements** are labeled as read from the diffs (`R/reach.md`).

**SK-13 — "as good as" from overlapping marginal intervals.** Two intervals that overlap do not establish equivalence;
the right statistic is a paired bootstrap of the per-selection difference (#24). On matched (ii) selections the point
differences are +0.03 points (root) and +0.10 (RN) (`inspect_study_graded.txt:14-15`). A paired interval would make the
claim precise.

**SK-14 — Small items.**
- The measure tables' last job ends at 19:52:16 in `logs/measures.tsv`; the draft says 19:52:17 (Draft:215).
- The row label "B would have gone on (A stopped too early)" (Draft:143) describes `premature`
  (`span_study_tables.py:186-187`): a later non-empty step's reading differs from A's. That is close to, but not
  literally, B's rule. A label of "a later step's reading differs from A's" would be exact.
