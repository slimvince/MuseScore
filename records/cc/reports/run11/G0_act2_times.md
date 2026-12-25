# Act 2 wall times (run 11; the passes ran side by side, 8 processes in all, with three builds)

| pass | rc | wall s | load | rule 9 | command |
|---|---|---|---|---|---|
| legacy baseline | 0 | 826.7 | PYTHON_CPU_COUNT=3 | moved 1 | `C:\s\MS\.venv\Scripts\python.exe tools/run_bach_preset.py --preset Baroque --batch-analyze C:/Users/vince/AppData/Local/Temp/claude/s/421862627027/scratchpad/bin/batch_analyze.exe --output-dir C:/Users/vince/AppData/Local/Temp/claude/s/421862627027/scratchpad/F/start_legacy` |
| joint baseline | 0 | 1191.6 | PYTHON_CPU_COUNT=4 | moved 1 | `C:\s\MS\.venv\Scripts\python.exe tools/run_bach_preset.py --preset Baroque --batch-analyze C:/Users/vince/AppData/Local/Temp/claude/s/421862627027/scratchpad/bin/batch_analyze.exe --output-dir C:/Users/vince/AppData/Local/Temp/claude/s/421862627027/scratchpad/F/start/joint --joint-inference C:/s/MS/tools/joint_estimator` |

Legacy dumps on the 20 chorales, one process each: dump 1 exit:0 wall 159 s; dump 2 exit:0 wall 178 s
