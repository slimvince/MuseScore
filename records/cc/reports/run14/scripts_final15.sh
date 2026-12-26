# rule 3's final proof on the last deletion state, which is HEAD of the main tree and already built there
S=C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad
export PATH="/c/s/MS/.venv/Scripts:$PATH" PYTHONDONTWRITEBYTECODE=1
cd /c/s/MS; mkdir -p $S/bin_end; cp ninja_build_rel/batch_analyze.exe $S/bin_end/; cp $S/bin/*.dll $S/bin_end/ 2>/dev/null
git rev-parse HEAD; date -Iseconds
python $S/scripts/run_suite.py --out-dir $S/act5/main_suite --k 14 --pool 18 > $S/act5/main_suite.log 2>&1; echo "suite exit:$?"; tail -4 $S/act5/main_suite.log; date -Iseconds
( python tools/a8_rebaseline_measure.py --out-dir $S/G0/a8_end > $S/G0/a8_end.log 2>&1; echo "a8 exit:$?"
  python tools/robust_stop_diff.py --candidate $S/G0/a8_end > $S/G0/diff_end.txt 2>&1; echo "diff exit:$?" ) &
python $S/scripts/run_pass.py --label "end joint" --exe $S/bin_end/batch_analyze.exe --out $S/F/end/joint --cpu 19 --joint
wait; date -Iseconds
python $S/scripts/run_pass.py --label "end joint, default mode" --exe $S/bin_end/batch_analyze.exe --out $S/F/end/default --cpu 20; date -Iseconds
python $S/scripts/compare_outputs.py $S/F/start/joint $S/F/end/joint --committed; echo "joint cmp exit:$?"
python $S/scripts/compare_outputs.py $S/F/start/joint $S/F/end/default --committed; echo "default cmp exit:$?"
python $S/scripts/cmp_dirs.py $S/G0/a8_start $S/G0/a8_end; echo "a8 cmp exit:$?"
grep -E 'OVERALL|runs:' $S/G0/diff_end.txt
python $S/scripts/goldens14.py $S/F/goldens_start src/notation/tests/pipeline_snapshot_tests/snapshots | tail -2
python $S/scripts/fingerprints.py hash tools/corpus $S/G0/ours_hashes_end.json
python -c "import json;S='$S/G0/ours_hashes_';print('corpus fingerprints equal',json.load(open(S+'start.json'))==json.load(open(S+'end.json')))"
python $S/D/drive.py $S/D/bin/driver_X-9.exe $S/F/w38_end --list C:/Users/vince/AppData/Local/Temp/claude/s/470883766499/scratchpad/W/list.txt --cpu 20; echo "w38 exit:$?"
python $S/D/cmp.py $S/F/w38_start $S/F/w38_end; echo "w38 cmp exit:$?"; date -Iseconds
python $S/D/drive.py $S/D/bin/driver_X-9.exe $S/F/clicks_end --clicks $S/D/clicks --cpu 20; echo "clicks exit:$?"
python $S/D/cmp.py $S/F/clicks_start $S/F/clicks_end; echo "clicks cmp exit:$?"; date -Iseconds; echo FINAL_DONE
