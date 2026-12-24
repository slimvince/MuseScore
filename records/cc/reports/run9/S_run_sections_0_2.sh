#!/bin/bash
# Run 9, act 6: the span study's sections 0 (setup), 1 (measure tables) and 2 (validation), as commands_run9.md.
SP=C:/Users/vince/AppData/Local/Temp/claude/s/821864855154/scratchpad
T=$SP/S/tools
EXE=$SP/binS/batch_analyze.exe
export PYTHONDONTWRITEBYTECODE=1
cd "$SP/S" || exit 1
ts() { date -Iseconds; }
echo "section0 start $(ts)"
python "$T/gen_span_selections.py" scores --out "$SP/S/setup" --study "$SP/S/study" --sample "$SP/F/sample20.txt" --a8-summary "$SP/G0/a8_start/summary.json"; echo "section0 exit:$? $(ts)"
python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_measures.tsv" --k 6 --log "$SP/S/study/logs/measures.tsv" > "$SP/S/study/logs/measures.out" 2>&1; echo "section1 exit:$? $(ts)"
python "$T/gen_span_selections.py" validation --out "$SP/S/setup" --study "$SP/S/study" --measures-dir "$SP/S/study/measures" --sample "$SP/F/sample20.txt"; echo "val gen exit:$? $(ts)"
for v in a b c e; do
  python "$T/run_span_study.py" --exe "$EXE" --jobs "$SP/S/setup/jobs_val_$v.tsv" --k 6 --log "$SP/S/study/logs/val_$v.tsv"; echo "val_$v exit:$? $(ts)"
done
echo "sections 0-2 queues done $(ts)"
