# Act 2 wall times (run 12)

| pass | rc | wall s | load | rule 6 | command |
|---|---|---|---|---|---|
| legacy baseline | 0 | 1071.2 | PYTHON_CPU_COUNT=4 | moved 1 | `C:\s\MS\.venv\Scripts\python.exe tools/run_bach_preset.py --preset Baroque --batch-analyze C:/Users/vince/AppData/Local/Temp/claude/s/470883766499/scratchpad/bin/batch_analyze.exe --output-dir C:/Users/vince/AppData/Local/Temp/claude/s/470883766499/scratchpad/F/start_legacy` |
| joint baseline | 0 | 1543.2 | PYTHON_CPU_COUNT=4 | moved 1 | `C:\s\MS\.venv\Scripts\python.exe tools/run_bach_preset.py --preset Baroque --batch-analyze C:/Users/vince/AppData/Local/Temp/claude/s/470883766499/scratchpad/bin/batch_analyze.exe --output-dir C:/Users/vince/AppData/Local/Temp/claude/s/470883766499/scratchpad/F/start/joint --joint-inference C:/s/MS/tools/joint_estimator` |

Legacy dumps on the 20 chorales, 4 processes: dump 1 exit:0 wall 60 s;dump 2 exit:0 wall 57 s;