#!/bin/bash
# Run 9, act 6: the span study's section 3, the pilot (commands_run9.md; run 8's S_commands.md section 3 with --k 6).
SP=C:/Users/vince/AppData/Local/Temp/claude/s/821864855154/scratchpad
T=$SP/S/tools
EXE=$SP/binS/batch_analyze.exe
export PYTHONDONTWRITEBYTECODE=1
cd "$SP/S" || exit 1
ts() { date -Iseconds; }
python "$T/gen_span_selections.py" pilot --out "$SP/S/setup" --n 5; echo "pilot gen exit:$? $(ts)"
python "$T/gen_span_selections.py" draw --out "$SP/S/setup" --study "$SP/S/study" --measures-dir "$SP/S/study/measures" --ids "$SP/S/setup/pilot_i.txt" "$SP/S/setup/pilot_ii.txt" "$SP/S/setup/pilot_iii.txt" --tag pilot; echo "pilot draw exit:$? $(ts)"
echo "pilot queue start $(ts)"
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_pilot_i.tsv" "$SP/S/setup/jobs_pilot_ii.tsv" "$SP/S/setup/jobs_pilot_iii.tsv" --k 6 --log "$SP/S/study/logs/pilot.tsv"; echo "pilot queue exit:$? $(ts)"
python "$T/span_study_tables.py" estimate --log "$SP/S/study/logs/pilot.tsv" --populations "$SP/S/setup/populations.json" --k 6 > "$SP/S/study/pilot_estimate.txt"; echo "estimate exit:$? $(ts)"
