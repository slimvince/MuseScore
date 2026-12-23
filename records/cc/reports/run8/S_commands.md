# Piece S — the commands for the session (acts 6 and 7)

`SP` = `C:/Users/vince/AppData/Local/Temp/claude/s/955702481956/scratchpad`; `T` = `$SP/S/tools`; `EXE` =
`C:/s/MS/ninja_build_rel/batch_analyze.exe` (HEAD's build with `S-1` committed); `K` = 8 (first check 0; no piece runs
during act 6). Every command in Git Bash, from `cd "$SP/S"`, with `export PYTHONDONTWRITEBYTECODE=1`. Every run of the
flag goes through `run_span_study.py` (at most `--k` processes at once, `MUSE_JOINT_DECODE_THREADS=1` unless
`--threads 0`, nothing killed: each job ends at the flag's own caps). A long step runs in the background with its
output to the named file and is waited for. Each job's exit code and wall time are in its log (`$SP/S/study/logs/`);
a job that exits other than 0 (4 = the score cap, 5 = producerParity false, 1 = an error, with its
`<out>.stderr.txt`) is read before going on. Every command writes only under `$SP/S/`.

## 0. Setup (already run by S once; deterministic, may be re-run)

```
python "$T/gen_span_selections.py" scores --out "$SP/S/setup" --study "$SP/S/study" --sample "$SP/F/sample20.txt" --a8-summary "$SP/G0/a8_start/summary.json"; echo "exit:$?"
```
Prints `{'i': 316, 'ii': 586, 'iii': 23, 'sample': 20} 945 measures jobs` (S's run, 2026-12-23).

## 1. The measure tables (no decode; one cheap run per score)

```
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_measures.tsv" --k 8 --log "$SP/S/study/logs/measures.tsv" > "$SP/S/study/logs/measures.out" 2>&1; echo "exit:$?"
```

## 2. The validation (brief item 3; act 6 runs it before the pilot)

```
python "$T/gen_span_selections.py" validation --out "$SP/S/setup" --study "$SP/S/study" --measures-dir "$SP/S/study/measures" --sample "$SP/F/sample20.txt"; echo "exit:$?"
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_val_a.tsv" --k 8 --log "$SP/S/study/logs/val_a.tsv"; echo "exit:$?"
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_val_b.tsv" --k 8 --log "$SP/S/study/logs/val_b.tsv"; echo "exit:$?"
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_val_c.tsv" --k 8 --log "$SP/S/study/logs/val_c.tsv"; echo "exit:$?"
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_val_e.tsv" --k 8 --log "$SP/S/study/logs/val_e.tsv"; echo "exit:$?"
python "$T/span_study_check.py" a --runs "$SP/S/study/validation/a" --start "$SP/F/start/baroque" --sample "$SP/F/sample20.txt" --report "$SP/S/study/validation/check_a.txt"; echo "exit:$?"
python "$T/span_study_check.py" b --runs "$SP/S/study/validation/b" --detail C:/s/MS/tools/joint_estimator/window_study_detail.json --exclusions bwv113.8 bwv226.2 bwv274 bwv304 bwv324 bwv362 bwv384 bwv409 bwv426 bwv48.3 --report "$SP/S/study/validation/check_b.txt"; echo "exit:$?"
python "$T/span_study_check.py" c --runs "$SP/S/study/validation/c" --sample "$SP/F/sample20.txt" --report "$SP/S/study/validation/check_c.txt"; echo "exit:$?"
python "$T/span_study_check.py" d --runs "$SP/S/study/validation/a" --a8 "$SP/G0/a8_start" --sample "$SP/F/sample20.txt" --report "$SP/S/study/validation/check_d.txt"; echo "exit:$?"
python "$T/span_study_check.py" e --first "$SP/S/study/validation/e1" --second "$SP/S/study/validation/e2" --report "$SP/S/study/validation/check_e.txt"; echo "exit:$?"
```
`jobs_val_e.tsv` lists each of its 5 chorales twice (e1, e2); with `--k 8` the two runs of a chorale may run at the
same time, which (e) does not mind (no timing field is compared). (a), (b), (c), (e) failing = the study is not
established; (d) failing withholds only the column of population (i)'s human agreement. D's grader's own (d) on 10
DCML pieces is D's command.

The whole-score runs here (rule 11): (a) is the study's reference decode on the 20 chorales; (b) decodes each of
the 109 window-study pieces whole once (and its windows); (e) decodes 5 chorales whole twice (as part of growth).

## 3. The pilot (brief item 4)

```
python "$T/gen_span_selections.py" pilot --out "$SP/S/setup" --n 5; echo "exit:$?"
python "$T/gen_span_selections.py" draw --out "$SP/S/setup" --study "$SP/S/study" --measures-dir "$SP/S/study/measures" --ids "$SP/S/setup/pilot_i.txt" "$SP/S/setup/pilot_ii.txt" "$SP/S/setup/pilot_iii.txt" --tag pilot; echo "exit:$?"
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_pilot_i.tsv" "$SP/S/setup/jobs_pilot_ii.tsv" "$SP/S/setup/jobs_pilot_iii.tsv" --k 8 --log "$SP/S/study/logs/pilot.tsv"; echo "exit:$?"
python "$T/span_study_tables.py" estimate --log "$SP/S/study/logs/pilot.tsv" --populations "$SP/S/setup/populations.json" --k 8 > "$SP/S/study/pilot_estimate.txt"; echo "exit:$?"
```
The 15 pilot jobs run as one queue at 8 at once, the load the study runs under. Each population whose estimate
is over 4 h is thinned by its stated rule: `--thin` with its name in step 4. The estimate is a mean over 5 pieces
of very different sizes (population (iii) above all), so it carries that uncertainty.

## 4. The study

```
python "$T/gen_span_selections.py" draw --out "$SP/S/setup" --study "$SP/S/study" --measures-dir "$SP/S/study/measures" [--thin i ii iii]; echo "exit:$?"
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_study_i.tsv" --k 8 --log "$SP/S/study/logs/study_i.tsv" --resume; echo "exit:$?"
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_study_ii.tsv" --k 8 --log "$SP/S/study/logs/study_ii.tsv" --resume; echo "exit:$?"
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_study_iii.tsv" --k 8 --log "$SP/S/study/logs/study_iii.tsv" --resume; echo "exit:$?"
```
`manifest_study.json` records each population's pieces, selections, second-step selections and whether it was thinned.

## 5. The tables (brief item 5)

```
python "$T/span_study_tables.py" tables --runs "$SP/S/study/study" --populations "$SP/S/setup/populations.json" --out "$SP/S/study/tables" [--dcml-grader <D's grader file>:<its range function>]; echo "exit:$?"
```
`--dcml-grader` names D's range mode as a function `f(piece, regions, a, b) -> dict` (piece = the
`populations.json` entry: `corpus`, `stem`, `score`, `tsv`; regions = the `.ours.json` region dicts of the reading;
`[a, b)` in ticks) whose dict carries the tallies `b_root_agree`/`b_root_dis`, `b_rn_agree`/`b_rn_dis`,
`b_key_agree_local`/`b_key_dis_local` (the names a8 uses) — a thin adapter around D's grader if its names differ.
Without it population (ii)'s human-agreement column reads "not computed".

## 6. The cost runs (act 7, alone; brief item 6)

```
python "$T/gen_span_selections.py" cost --out "$SP/S/setup" --study "$SP/S/study" --measures-dir "$SP/S/study/measures"; echo "exit:$?"
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_cost_r1.tsv" --k 1 --threads 0 --log "$SP/S/study/logs/cost.tsv"; echo "exit:$?"
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_cost_r2.tsv" --k 1 --threads 0 --log "$SP/S/study/logs/cost.tsv"; echo "exit:$?"
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_cost_r3.tsv" --k 1 --threads 0 --log "$SP/S/study/logs/cost.tsv"; echo "exit:$?"
python "$T/span_study_tables.py" cost --runs "$SP/S/study/cost/r1" "$SP/S/study/cost/r2" "$SP/S/study/cost/r3" --out "$SP/S/study/cost_lines.json"; echo "exit:$?"
```
`--k 1`: one process at a time, nothing else running. `--threads 0` leaves the decode's thread count at its default
(what MuseScore does for an end user); for the one-thread figure as well, repeat with `--threads 1` into r4–r6
(`gen_span_selections.py cost --reps r4 r5 r6`). Each cost run decodes its score whole once (the reference; rule 11).
