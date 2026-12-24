#!/bin/bash
# Run 9, act 6: the span study's section 4, the study queue (commands_run9.md). The three populations' job lists run
# as ONE queue at --k 6 (iii, then ii, then i: the longest jobs first), not three queues one after the other: a change
# to run 8's section 4, listed in the report. --resume as run 8's commands.
SP=C:/Users/vince/AppData/Local/Temp/claude/s/821864855154/scratchpad
T=$SP/S/tools
EXE=$SP/binS/batch_analyze.exe
export PYTHONDONTWRITEBYTECODE=1
cd "$SP/S" || exit 1
echo "study queue start $(date -Iseconds)"
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_study_iii.tsv" "$SP/S/setup/jobs_study_ii.tsv" "$SP/S/setup/jobs_study_i.tsv" --k 6 --log "$SP/S/study/logs/study.tsv" --resume; echo "study queue exit:$? $(date -Iseconds)"
