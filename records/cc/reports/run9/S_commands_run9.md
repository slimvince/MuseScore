# The span study's commands as run in run 9 (a scratchpad copy of run 8's `S_commands.md`, act 6)

Changes from `records/cc/reports/run8/S_commands.md` (listed for the report, act 6):
1. `SP` = `C:/Users/vince/AppData/Local/Temp/claude/s/821864855154/scratchpad` (run 9's scratchpad), `T` = `$SP/S/tools`
   (a copy of `records/cc/reports/run8/S_tools/*`; the untouched copy is `$SP/S/tools_orig/`).
2. `EXE` = `$SP/binS/batch_analyze.exe` (the S-1 commit `bdf3cbe4eb`'s build, copied right after the commit), not
   `ninja_build_rel`'s; every study process with `MUSE_JOINT_DECODE_THREADS=1` (the runner's default `--threads 1`).
3. `--k 6` (K = 8 less 2), not `--k 8`, in every queue of sections 1 to 4 (and the pilot estimate's `--k`).
4. `span_study_tables.py` corrected in two places (act 6 item 3; `$SP/S/tools/span_study_tables.py` against
   `$SP/S/tools_orig/span_study_tables.py`): the "answer where the whole score has none" figure computed for population
   (ii) as well as (iii); selections whose whole-score reading is empty left out of the agreement-with-the-whole-score
   figures and reported in a row of their own.
5. Section 5's `--dcml-grader` names `$SP/S/dcml_grader_adapter.py:grade` (act 6 item 2), established first (its (d)).
6. Section 6 (act 7): `EXE` = HEAD's `ninja_build_rel/batch_analyze.exe` after F (no thread setting exists then), or,
   if F is held, `binS` with `--threads 1`; the `--threads 0` variant is not run.

Every command in Git Bash, from `cd "$SP/S"`, with `export PYTHONDONTWRITEBYTECODE=1`.

## 0. Setup
python "$T/gen_span_selections.py" scores --out "$SP/S/setup" --study "$SP/S/study" --sample "$SP/F/sample20.txt" --a8-summary "$SP/G0/a8_start/summary.json"

## 1. The measure tables
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_measures.tsv" --k 6 --log "$SP/S/study/logs/measures.tsv"

## 2. The validation
python "$T/gen_span_selections.py" validation --out "$SP/S/setup" --study "$SP/S/study" --measures-dir "$SP/S/study/measures" --sample "$SP/F/sample20.txt"
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_val_a.tsv" --k 6 --log "$SP/S/study/logs/val_a.tsv"
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_val_b.tsv" --k 6 --log "$SP/S/study/logs/val_b.tsv"
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_val_c.tsv" --k 6 --log "$SP/S/study/logs/val_c.tsv"
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_val_e.tsv" --k 6 --log "$SP/S/study/logs/val_e.tsv"
(then the five checks a to e exactly as run 8's section 2, with run 9's SP: `S_run_checks.sh`)

## 3. The pilot (`S_run_pilot.sh`)
run 8's section 3 with `--k 6` in the queue and in `span_study_tables.py estimate`.

## 4. The study
python "$T/gen_span_selections.py" draw --out "$SP/S/setup" --study "$SP/S/study" --measures-dir "$SP/S/study/measures" --thin ii
then ONE queue (`S_run_study.sh`): run_span_study.py --exe "$EXE" --jobs jobs_study_iii.tsv jobs_study_ii.tsv jobs_study_i.tsv --k 6 --log study/logs/study.tsv --resume

## 5. The adapter's establishment and the tables
python "$SP/S/establish_adapter.py" --populations "$SP/S/setup/populations.json" --runs "$SP/S/study/study" --measures "$SP/S/study/measures" --out "$SP/S/study/adapter_establishment.json"
python "$T/span_study_tables.py" tables --runs "$SP/S/study/study" --populations "$SP/S/setup/populations.json" --out "$SP/S/study/tables" --dcml-grader "$SP/S/dcml_grader_adapter.py:grade"
python "$SP/scripts/gen_s33.py" "$SP/S/study/tables/tables.json"   (the report's §3.3 tables, generated, not typed)

## 6. The cost runs (act 7, `act7_timings.py`)
gen_span_selections.py cost (reps r1 r2 r3), then run_span_study.py --exe C:/s/MS/ninja_build_rel/batch_analyze.exe --jobs jobs_cost_<rep>.tsv --k 1 (default --threads 1: the runner sets MUSE_JOINT_DECODE_THREADS=1, which nothing reads after F), then span_study_tables.py cost.

Note: every study process ran `binS` (S-1's build, before F), where `MUSE_JOINT_DECODE_THREADS=1` is read and gives one
content-scoring thread; after F the variable has no reader.
