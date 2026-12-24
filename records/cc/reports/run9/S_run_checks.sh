#!/bin/bash
# Run 9, act 6 item 1: the validation checks a to e (run 8's S_commands.md section 2, run 9's SP).
SP=C:/Users/vince/AppData/Local/Temp/claude/s/821864855154/scratchpad
T=$SP/S/tools
export PYTHONDONTWRITEBYTECODE=1
cd "$SP/S" || exit 1
python "$T/span_study_check.py" a --runs "$SP/S/study/validation/a" --start "$SP/F/start/baroque" --sample "$SP/F/sample20.txt" --report "$SP/S/study/validation/check_a.txt"; echo "check_a exit:$?"
python "$T/span_study_check.py" b --runs "$SP/S/study/validation/b" --detail C:/s/MS/tools/joint_estimator/window_study_detail.json --exclusions bwv113.8 bwv226.2 bwv274 bwv304 bwv324 bwv362 bwv384 bwv409 bwv426 bwv48.3 --report "$SP/S/study/validation/check_b.txt"; echo "check_b exit:$?"
python "$T/span_study_check.py" c --runs "$SP/S/study/validation/c" --sample "$SP/F/sample20.txt" --report "$SP/S/study/validation/check_c.txt"; echo "check_c exit:$?"
python "$T/span_study_check.py" d --runs "$SP/S/study/validation/a" --a8 "$SP/G0/a8_start" --sample "$SP/F/sample20.txt" --report "$SP/S/study/validation/check_d.txt"; echo "check_d exit:$?"
python "$T/span_study_check.py" e --first "$SP/S/study/validation/e1" --second "$SP/S/study/validation/e2" --report "$SP/S/study/validation/check_e.txt"; echo "check_e exit:$?"
