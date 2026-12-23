# D — findings (run 8, piece D: a grader of the joint analysis against the DCML human analyses)

Worktree `C:/w8/D` at `bc23390e63`. Prediction: `<scratchpad>/D/prediction.md` (written first, 11:22). No
analysis process was run; every measurement below is a Python grader over files already on disk. Every figure
is quoted from the generated file named beside it (all under `<scratchpad>/D/`).

## 1. Item 1 — does a committed tool grade the joint analysis against the DCML tables?

**For the whole score: yes; for a tick range or a reading given as a list: no.**

- **Fields read.** Every grader reads `.ours.json` through `compare_analyses.load_analysis` / `_load_region`
  (`tools/compare_analyses.py:84-120`): `measureNumber, beat, startTick, endTick, duration, rootPitchClass,
  quality, chordSymbol, romanNumeral, key, keyConfidence, diatonicToKey, alternatives, chordScore,
  chordScoreMargin, bassPitchClass, bassIsRoot, noteCount, pitchClassSet, keyModeRunnerUp`. The joint writer
  `writeJointInferenceJson` (`tools/batch_analyze.cpp:5204-5285`) writes every one the graders use
  (`measureNumber`…`pitchClassSet`, :5258-5278; `keyConfidence` fixed 1.0, `diatonicToKey` null), on the
  engraving's ticks (`static_assert` :5184). The graders do not read `analysisPath`, so they are blind to the
  arm: they grade whatever folder they are given.
- **Matcher.** `compare_analyses.align_dcml_regions`, default `time-overlap` (`DEFAULT_DCML_MATCH_MODE`, :622):
  the annotation's spans from `_dcml_time_spans` (:751-785; each label's `abs_tick` from the TSV's
  `quarterbeats_all_endings`, `dcml_parser.parse_abc_harmonies_file` :302-405; measure-anchor fallback only for a
  row without it), each of our regions matched to the label of largest overlap if it covers ≥ 50 % of either
  (`_best_dcml_match_by_overlap` :788-806). The legacy `beat-snap` mode (:830-843) compares the DCML beat, a
  whole-note fraction, with our quarter-note beat (`DcmlRegion.beat` comment, `dcml_parser.py:46-52`).
- **The three tools.**
  - `compare_rn.py --cross-corpus <root> [--granularity-robust]` (`tools/compare_rn.py:1223-1275`):
    region-count buckets (`score_regions` :730-785, `classify_pair` :603-668) and the duration-weighted grid
    (`union_of_boundaries_cells` :890-922, `grid_score_regions` :925-947). Per corpus and aggregate; text only.
  - `rerun_dcml_comparison.py --cross-corpus-root <root>` (`tools/rerun_dcml_comparison.py:103-175, 199-244`):
    per-our-region root and numeral counts in both match modes and the per-annotation ("anchored") counts, via
    `compare_analyses.compare_ours_vs_dcml_direct` / `compare_dcml_anchored` and their summaries (:867-1091).
    Per corpus and weighted; text only.
  - `compare_analyses.py`: the matcher and summaries above; its CLI compares against music21, not the tables.
- **Corpora.** The ten of `compare_rn.CROSS_CORPORA` (`compare_rn.py:102-113`): dvorak, chopin, corelli,
  mozart, schumann, tchaikovsky, grieg, beethoven (ABC), cpe_bach, bach_suites. A folder is found by the glob
  `<label>_*` (`beethoven` exactly), the first match in sorted order (`discover_corpora` :838-849).
- **Output folder.** None is committed. `tools/corpus/` holds only chorale preset folders. The DCML outputs on
  disk are under `tools/reports/` (ignored), all legacy-arm, the newest `tools/reports/live_head_verify`
  (stamped 2026-06-13), which is the default of `rerun_dcml_comparison.py` (:381-392). The DCML drivers
  `run_*_validation.py` run `batch_analyze <mscx> <out>` with no `--joint-inference` (e.g.
  `run_mozart_validation.py:92-126`), so they make legacy outputs; the flag is default OFF and "a flag-less
  batch_analyze still runs the legacy pipeline" (`batch_analyze.cpp:5613-5623`).
- **What no tool does:** grade a tick range [lo, hi) of a piece, take a reading given as a list of regions, or
  write per-piece figures in a machine-readable form. So D-1.patch writes `tools/dcml_joint_grade.py`.

## 2. STOP (rule 5) — item 2 as written: run 1's DCML-table figures are of the LEGACY arm

The brief asks the grader, "on the committed whole-score joint outputs of the DCML corpora", to reproduce run 1's
DCML-table figures. **Run 1's figures were graded on legacy-arm outputs**, so no joint output can reproduce them:

- run 1's `M0/figures.py` (`C:/Users/vince/AppData/Local/Temp/claude/s/579797358681/scratchpad/M0/figures.py`)
  makes each cross output with `f'"{exe}" "{_unix(mscx)}" "{_unix(out)}"'` (:161-162), no `--joint-inference`;
  its manifest's command reads "batch_analyze <mscx> <out> (run_*_validation.py's invocation, timeout 120 s)";
- at run 1's counter commit `dce4ea8f40`, `tools/batch_analyze.cpp:4926-4932` already says the flag is default
  OFF and the flag-less run is the legacy pipeline.

And there are no committed whole-score joint outputs of the DCML corpora (§1). This is a STOP for the
establishment **as written**, not for the patch. What D did instead, and the run D asks of the session, follow.

## 3. What D established without an analysis run

**M-a — the grader at a commit reproduces that commit's recorded figures (#19 reproduce-check).** On the legacy
folder `tools/reports/live_head_verify`, `compare_rn.py --cross-corpus --granularity-robust` run from a
`git archive` of `tools/*.py` at each commit (`crn_at.py`, REPO_ROOT pointed at `C:/s/MS`):

| commit | aggregate (files `Ma/<commit>/cross.txt`) | run 6's record (`records/cc/reports/run6/figures/K1-2.md`) |
|---|---|---|
| `4a127a93eb` (K1-2 before) | 520 movements, matched 62129, rn 22733, root 40329, exact 15901, partial 6832, key_disagree 13300, quality_disagree 4296, root_err 21800; grid scored 66296199, exact 14329775, partial 6790586, key 12250508, quality 4284512, root_err 28640818 | identical, every number |
| `82924c12e4` (K1-2 after) | matched 62129, rn 22793, root 40522, exact 15902, partial 6891, key 13412, quality 4317, root_err 21607; grid exact 14331695, partial 6847466, key 12355628, quality 4294712, root_err 28466698 | identical, every number |
| `bc23390e63` (HEAD) | matched 62129, root 40522, exact 16087, partial 6706 (exact + partial 22793), key 13442, quality 4287, root_err 21607; grid exact 14493155, partial 6686006 (sum 21179161), key 12372128, quality 4278212, root_err 28466698; printed rn_agree 16087/62129 "whole label (exact)" | — |

Between `82924c12e4` and HEAD, on these inputs: root, matched, root_err and exact + partial are unchanged; exact
and partial trade 185 regions; key/quality trade 30 regions (16,500 ticks in the grid); compare_rn's own printed
rn_agree is now exact only (run 7 `4c8a808d6f`, the counting change; run 1's `figures.py` computed exact +
partial itself, :262, :290, :299, so its keys do not move with it). Inside the predicted "under 300".

**The chain, commit by commit** (`d_establish.py chain` over run 1's after commit `2730e35f29` and the 21
grader-touching commits since, run 1's 125 figure keys each, on the same folder; `dry/chain_steps.md`,
`dry/chain_all.log`): every commit's figures ran (exit 0, 125 values). Keys moved only at three commits: run 6
K1-2 `82924c12e4` (68 keys: TSV roots through chained keys), run 6 K2-3 `4d41004edc` (29 keys: the
key/quality split), run 7 S-2 `c5bb8b6cbe` (4 keys: AGG exact 15902 → 16087, partial 6891 → 6706, grid exact
and partial shares). The other 18 commits move nothing, including `4c8a808d6f` (the counting change). The last
commit's figures equal the new tool's (`dry/cmp_dfa8_vs_djg.md`: 125 keys, 0 differing). This is G2 below, run
on the legacy folder on disk instead of run 1's inputs.

**M-b — the new tool's whole mode is the committed functions** (`Mb/compare_mb3.md`): on the same folder, 478
figures compared per corpus against HEAD's `compare_rn.score_corpus`, `grid_score_corpus_tsv` and
`rerun_dcml_comparison` (both modes and anchored; `Mb/rerun_head.json`): **477 equal**; the one difference is
cpe_bach, where compare_rn returns `None` and the tool `pieces: 0` (all 66 cpe_bach outputs have no regions on
the legacy arm, listed as skipped "no regions", `Mb/djg_summary3.txt`; this also verifies prediction premise 6:
run 1's 520 movements = 586 − 66). And with `d_establish.py figures` (run 1's `figures.py` formulas, given a
tools folder) against `figures-djg` (the same keys from the tool's JSON): 125 keys, 0 differing
(`dry/cmp_head_vs_djg.md`); the key set is run 1's Appendix A key set (only the value-dependent top-8 quality
pairs differ in membership, `dry/cmp_live_vs_run1after.md`).

**M-c — the range mode is additive** (`Mc/additivity3.md`): on all 520 graded pieces, two partitions each, 73,935
ranges: partition by our measures (open ends): **0 pieces differ** in any duration (scored, unscored, five
buckets, root, three key columns). Fixed 1,920-tick ranges from 0 to our last tick + 7,680: 4 pieces differ, in
the unscored duration only — corelli op03n10d, op04n06g, op04n07e, op04n12c — because the annotation runs 20 to 37
labels past our last tick there (grid end 86400 against our end 59520, etc.; the missing unscored 19200, 19200,
16320, 8640 is exactly the tail beyond the partition, `Mc/tail_check.txt`). Annotation rows without
`quarterbeats`: 0 in all 520 pieces.

**Also verified:** run 1's binary copy hashes to its manifest's `074598f2530e46a8…` (`hash_mods.py`), and the
grader modules at `2730e35f29` (run 1's after commit) hash to run 1's recorded `dcml_parser cc4ca7553660`,
`compare_analyses 6682e92e2ee0`, `compare_rn a63eee6cc3e5` (compare.md meta rows). E1's job list, built from
today's `tools/dcml/*/MS3` and tables, is run 1's: 586 jobs, the same set in the same order (`jobs_dry.txt`, no
run made).

## 4. The establishment run the session must make in act 6 (two whole-score runs, rule 11)

All commands write only under `<scratchpad>/D/`; set `PYTHONDONTWRITEBYTECODE=1`; `S=<scratchpad>/D`;
`RUN1=C:/Users/vince/AppData/Local/Temp/claude/s/579797358681/scratchpad` (run 1's scratchpad, not durable: it
must still exist).

**E1 — remake run 1's inputs exactly** (legacy arm, run 1's binary copy, run 1's 586 cross jobs, timeout 120 s;
the script refuses if the binary does not hash to the manifest's). Estimated ≈ 200 s wall at K = 8 (run 1 made
2,043 runs in 691 s at K = 8).

    python $S/d_establish.py remake-run1 --k <K> --out $S/E1 ; echo "exit:$?"

Passes if `E1_manifest.json` says `job_set_equal: true` and `sha_equal` 586/586 (each output byte for byte run
1's). If not, the DCML scores under `tools/dcml/*/MS3` or the binary's behavior differ from run 1's, and the run-1
reproduction is **not established**.

**G1 — reproduce run 1's recorded figures** (the grader at run 1's after commit on E1):

    printf '2730e35f29\n' > $S/E1/base.txt
    python $S/d_establish.py chain --commits $S/E1/base.txt --cross $S/E1/cross --out $S/E1/chain
    python $S/d_establish.py compare --a $S/E1/chain/figures_2730e35f29.json --b $RUN1/M0/after/figures.json --out $S/E1/G1.md ; echo "exit:$?"

Passes on `differing 0` (the `dcml_summaries` and `cross_corpus_rn` rows of run 1's Appendix A "after" column;
the `BACH.*` rows are chorale rows graded on run 1's frozen gate corpus and are left out). Predicted: 0.

**G2 — name what moved since** (run 1's after commit and the 21 grader-touching commits since, oldest first,
`$S/dry/commits_all.txt`):

    python $S/d_establish.py chain --commits $S/dry/commits_all.txt --cross $S/E1/cross --out $S/E1/chain
    python $S/chain_steps.py $S/dry/commits_all.txt $S/E1/chain $S/E1/G2_steps.md

Each moved figure is attributed to the commit that moved it. Expected, as on the legacy folder (§3): moves only
at run 6 K1-2 `82924c12e4`, K2-3 `4d41004edc` and run 7 S-2 `c5bb8b6cbe`. This is "after the named counting
change": run 1's `figures.py` RN figure is exact + partial, which run 7 `4c8a808d6f` (compare_rn's printed
rn_agree, exact only) does not move. About 22 minutes (one minute per commit, §3).

**G3 — the new tool equals the committed functions on run 1's inputs** (after D-1 is committed):

    python C:/s/MS/tools/dcml_joint_grade.py whole --root $S/E1/cross --out $S/E1/djg_whole.json
    python $S/d_establish.py figures-djg --whole $S/E1/djg_whole.json --out $S/E1/fig_djg.json
    python $S/d_establish.py compare --a $S/E1/chain/figures_dfa8f0c155.json --b $S/E1/fig_djg.json --out $S/E1/G3.md ; echo "exit:$?"

(`dfa8f0c155` is the last commit touching the four grader modules; HEAD's are the same.) Passes on `differing 0`.

**E2 — the joint whole-score outputs D's column is for** (HEAD's build after S, `--joint-inference`, the same 586
movements, `MUSE_JOINT_DECODE_THREADS=1`, a 1,800 s cap per score, K at once; exit 3 = an empty analysis, counted):

    python $S/d_establish.py joint --exe C:/s/MS/ninja_build_rel/batch_analyze.exe --k <K> --timeout 1800 --out $S/E2 ; echo "exit:$?"
    python C:/s/MS/tools/dcml_joint_grade.py whole --root $S/E2/cross --out $S/E2/djg_whole_joint.json ; echo "exit:$?"

Estimate (no measured basis on these corpora): K279 decodes in about 27 s whole-score and Brandenburg 4 III in
about 101 s (run 7 §5, one run each), so ≈ 30 to 120 min wall at K = 8; long Beethoven movements may approach
the cap. Each run's wall time and exit code is in `E2_manifest.json`. **D's whole-score joint column is
established when E1, G1 and G3 pass**: the instrument then reproduces a recorded value on its own inputs and the
new tool is that instrument; it reads the joint output's fields, which the joint writer writes (§1). Otherwise the
column is **not established**.

## 5. For S and the session: the range mode (item 3) and S's item 3 (d)

- **Input.** `{"items": [{"id", "corpus", "piece", "lo", "hi", "reading"}]}`; `reading` is a path to an
  `.ours.json` (a relative path from the items file's folder) or a list of regions in that schema. The RN
  buckets need `rootPitchClass` and `romanNumeral` as the joint writer renders them (`jointRenderRn`); the key
  columns need `key` as the joint writer writes it (`Cmaj`, `Amin`, `jointdecoder.cpp:79`); `startTick` and
  `endTick` on the engraving's ticks. **A reading carrying only tonic, mode and a chord name cannot be graded
  for the numeral**: S's span-study output must carry these region fields (or the `.ours.json` of the span's
  decode) for the grader to read it.
- **Output per item:** `scored_dur`, `unscored_dur`, `bucket_dur` (exact, partial, key_disagree,
  quality_disagree, root_err), `root_agree_dur`, `key_local_dur`, `key_tonic_local_dur`, `key_mode_local_dur`
  (agree, disagree, keyfail, dcml_keyfail), `anchor_placed_rows`.
- **Additivity (S 3 (d), "D's grader in its range mode … against D's whole-score figures, on 10 DCML pieces"):**
  give the whole-score `.ours.json` as the reading and ranges that partition the piece; the scored, bucket, root
  and key durations sum exactly over any partition that covers our regions; the unscored duration sums only over
  a partition that covers the whole grid (open first and last range, `lo` ≤ first boundary, `hi` ≥ the
  annotation's last span end) — M-c's four Corelli movements show why. The per-piece whole figures are in the
  whole-mode JSON's `pieces[]`.
- **The local key.** DCML's `localkey` column is relative to `globalkey` (`V`, `vi`), so a8's reading
  (`_dcml_key_tonic(local_key)`, written for the When in Rome files whose local key is absolute) would give
  `dcml_keyfail` on every TSV cell. The tool resolves it first, as `compare_l6_oracle.gt_local_key_track` does
  (`dcml_parser._resolve_dcml_key`, DCML convention). These key columns have no recorded figure to reproduce:
  establishable by additivity only.

## 6. Observations outside the brief (not investigated)

- On the four Corelli movements above, the legacy output ends 20 to 37 annotation labels before the table does
  (`Mc/tail_check.txt`: our last tick 36480 to 59520 against the annotation's 52800 to 86400). The cause (the
  score's length against `quarterbeats_all_endings`, a repeat, or the analysis stopping early) is not known.
- All 66 cpe_bach movements have empty legacy outputs in `live_head_verify` (the memory note's C.P.E. Bach
  0-region case); whether the joint arm decodes them is unknown until E2.
- `beat-snap` is kept in the tool only so the recorded tables reproduce; on joint outputs its measure numbers are
  the adapter's and its beat units differ from the table's (§1), so its figures say nothing about the joint arm.
