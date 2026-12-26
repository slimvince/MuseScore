S=C:/Users/vince/AppData/Local/Temp/claude/s/598156513910/scratchpad
export PATH="/c/s/MS/.venv/Scripts:$PATH" PYTHONDONTWRITEBYTECODE=1
cd /c/s/MS; mkdir -p $S/bin_end; cp ninja_build_rel/batch_analyze.exe $S/bin_end/; cp $S/bin/*.dll $S/bin_end/ 2>/dev/null
git rev-parse HEAD; date -Iseconds
( python tools/a8_rebaseline_measure.py --out-dir $S/G0/a8_end > $S/G0/a8_end.log 2>&1; echo "a8 exit:$?"
  python tools/robust_stop_diff.py --candidate $S/G0/a8_end > $S/G0/diff_end.txt 2>&1; echo "diff exit:$?" ) &
python $S/scripts/run_pass.py --label "end joint" --exe $S/bin_end/batch_analyze.exe --out $S/F/end/joint --cpu 19 --joint
wait; date -Iseconds
python $S/scripts/compare_outputs.py $S/F/start/joint $S/F/end/joint; echo "joint cmp exit:$?"
python $S/scripts/cmp_dirs.py $S/G0/a8_start $S/G0/a8_end; echo "a8 cmp exit:$?"
python $S/scripts/fingerprints.py hash tools/corpus $S/G0/ours_hashes_end.json
python - <<'P'
import json, filecmp, os
S='C:/Users/vince/AppData/Local/Temp/claude/s/598156513910/scratchpad/'
print('corpus fingerprints equal', json.load(open(S+'G0/ours_hashes_start.json'))==json.load(open(S+'G0/ours_hashes_end.json')))
a,b=S+'F/goldens_start/','C:/s/MS/src/notation/tests/pipeline_snapshot_tests/snapshots/'
fs=os.listdir(a); print('goldens',len(fs),'equal',all(filecmp.cmp(a+f,b+f,shallow=False) for f in fs))
print([l.strip() for l in open(S+'G0/diff_end.txt',encoding='utf8') if 'OVERALL' in l or 'runs:' in l])
P
echo FINAL_DONE
