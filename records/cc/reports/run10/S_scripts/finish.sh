#!/bin/bash
# After the (iii) queue: item 2's check, then every table, check and the findings. usage: finish.sh S O N
S=$1; O=$2; N=$3; cd "$S" || exit 1
python scripts/check_iii.py $O/study/study/iii $S/iii/runs/iii $S/est/iii_step2_check.txt; echo "exit:$?"
python scripts/extract.py --populations $O/setup/populations.json --runs $S/iii/runs --pop iii --out $S/data/iii.pkl; echo "exit:$?"
python scripts/check_evaluator.py data/i.pkl data/ii.pkl data/iii_run9.pkl data/iii.pkl > est/evaluator_check.txt; echo "exit:$?"
python scripts/diag_step2.py scripts data/i.pkl data/ii.pkl data/iii.pkl > est/same_extent_check.txt; echo "exit:$?"
python scripts/diag_limit.py scripts data/i.pkl data/ii.pkl data/iii.pkl > est/limit_cases.txt; echo "exit:$?"
python scripts/settings_tables.py tables --data data --grades-i data/grades_i_landing.pkl --grades-ii data/grades_ii_heldG1.pkl --iii data/iii.pkl --out-dir $S/tables --g-status held --key-established yes; echo "exit:$?"
python scripts/render_md.py tables/S_settings_tables.json tables/S_settings_tables.md; echo "exit:$?"
python scripts/check_diff.py scripts tables/S_settings_tables.json data data/grades_i_landing.pkl data/grades_ii_heldG1.pkl > est/paired_difference_check.txt; echo "exit:$?"
python scripts/render_findings.py $S > /dev/null; echo "findings exit:$?"
