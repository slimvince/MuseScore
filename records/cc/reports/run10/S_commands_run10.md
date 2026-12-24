# Piece S, run 10: the commands as run

`N` = `C:/Users/vince/AppData/Local/Temp/claude/s/712743335681/scratchpad`, `S` = `$N/S`,
`O` = `C:/Users/vince/AppData/Local/Temp/claude/s/821864855154/scratchpad/S` (run 9's, read only).
Every shell: `export PATH="/c/s/MS/.venv/Scripts:$PATH" PYTHONDONTWRITEBYTECODE=1`.

## Item 0: the graders' copies
    python $S/scripts/setup_copies.py $S                          # into $S/tools; only the sys.path insertion is changed
    python $S/scripts/check_roots.py $O $S wt                     # -> check_roots.txt

## Item 1: run 9's data (before G's patch)
    python $S/scripts/extract.py --populations $O/setup/populations.json --runs $O/study/study --pop <i|ii|iii> --out $S/data/<i|ii|iii_run9>.pkl
    python $S/tools/span_study_tables.py tables --runs $O/study/study --populations $O/setup/populations.json --out $S/est/run9_script --dcml-grader $S/tools/dcml_grader_adapter.py:grade
    python $S/scripts/check_run9_tables.py C:/s/MS/records/cc/reports/run9/S_tables.json $S/est/run9_script/tables.json $S/est/run9_script_check.txt
    python $S/tools/establish_adapter.py --populations $O/setup/populations.json --runs $O/study/study --measures $O/study/measures --out $S/est/adapter_before_G.json
    python $S/scripts/grade.py --populations $O/setup/populations.json --runs $O/study/study --pop <i|ii> --out $S/data/grades_<i|ii>_landing.pkl

## Item 2: population (iii) at steps 1 and 2 (the only analysis processes this piece ran)
    python $S/scripts/make_iii.py $O $S
    python $S/scripts/runner.py --exe $N/bin/batch_analyze.exe --jobs $S/iii/jobs.tsv --log $S/iii/log.tsv --quota $N/load/quota.json --k 6 --budget-h 8
    python $S/scripts/check_iii.py $O/study/study/iii $S/iii/runs/iii $S/est/iii_step2_check.txt
    python $S/scripts/extract.py --populations $O/setup/populations.json --runs $S/iii/runs --pop iii --out $S/data/iii.pkl
Run 9's caps are kept: 900 s per selection and step, 3600 s per score. Wall time and load per score: `iii/log.tsv`.

## Items 3 to 5: the tables and their establishment
    python $S/scripts/settings_tables.py establish --data $S/data --grades-i $S/data/grades_i_landing.pkl --grades-ii $S/data/grades_ii_landing.pkl --iii $S/data/iii_run9.pkl --run9 C:/s/MS/records/cc/reports/run9/S_tables.json --out $S/est/my_code_vs_run9.txt
    python $S/scripts/check_evaluator.py $S/data/i.pkl $S/data/ii.pkl $S/data/iii_run9.pkl $S/data/iii.pkl       # -> est/evaluator_check.txt
    python $S/scripts/check_d_key.py $O/study/validation/a $N/G0/a8_start $N/F/sample20.txt $O/setup/populations.json $S/est/check_d_local_key.txt
    python $S/scripts/diag_step2.py $S/scripts $S/data/i.pkl $S/data/ii.pkl $S/data/iii.pkl                      # -> est/same_extent_check.txt

## Item 0's last part: G's held patch, for the (ii) numeral only
    git -C C:/w10/S apply $N/G/G-1.patch
    python $S/tools/establish_adapter.py ... --out $S/est/adapter_after_G.json
    python $S/scripts/grade.py ... --pop ii --out $S/data/grades_ii_heldG1.pkl
    python $S/scripts/check_g_change.py $S/data/grades_ii_landing.pkl $S/data/grades_ii_heldG1.pkl $S/est/g1_effect.txt
    python $S/scripts/settings_tables.py tables --data $S/data --grades-i $S/data/grades_i_landing.pkl --grades-ii $S/data/grades_ii_heldG1.pkl --iii $S/data/iii.pkl --out-dir $S/tables --g-status held --key-established yes
    python $S/scripts/render_md.py $S/tables/S_settings_tables.json $S/tables/S_settings_tables.md
    python $S/scripts/check_diff.py $S/scripts $S/tables/S_settings_tables.json $S/data $S/data/grades_i_landing.pkl $S/data/grades_ii_heldG1.pkl   # -> est/paired_difference_check.txt
    python $S/scripts/diag_limit.py $S/scripts $S/data/i.pkl $S/data/ii.pkl $S/data/iii.pkl                     # -> est/limit_cases.txt
    python $S/scripts/extra.py $S                                 # -> est/extra.json
    python $S/scripts/render_findings.py $S                       # -> S_findings.md

After the (iii) queue, items 2 to 5 were run by `scripts/finish.sh` (`finish.log`), then `extra.py` and `render_findings.py`.

Population (i) is graded with the landing's grader: G-1 moves a8, and it is held.
