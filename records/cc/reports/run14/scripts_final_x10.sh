# proof of X-10 (the clean-up after the reviews): suite, selection, joint pass over all chorales, a8, W38
S=C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad
export PATH="/c/s/MS/.venv/Scripts:$PATH" PYTHONDONTWRITEBYTECODE=1
cd /c/s/MS; mkdir -p $S/X/exe10; cp $S/act5/X-10/exe/batch_analyze.exe $S/X/exe10/; cp $S/bin/*.dll $S/X/exe10/ 2>/dev/null
git -C C:/w14/M rev-parse HEAD; date -Iseconds
python $S/scripts/run_suite.py --exe-dir $S/act5/X-10/exe --wd C:/s/MS/ninja_build_rel --batch-analyze $S/X/exe10/batch_analyze.exe --repo-root C:/s/MS --out-dir $S/act5/X-10/suite --k 14 --pool 18 > $S/act5/X-10/suite.log 2>&1; echo "suite exit:$?"; tail -5 $S/act5/X-10/suite.log
bash $S/scripts/selx.sh 20 X-10
python $S/scripts/run_pass.py --label "X-10 joint" --exe $S/X/exe10/batch_analyze.exe --out $S/F/x10/joint --cpu 20 --joint
python $S/scripts/compare_outputs.py $S/F/start/joint $S/F/x10/joint --committed; echo "joint cmp exit:$?"
python $S/D/drive.py $S/D/bin/driver_X-10.exe $S/F/w38_x10 --list C:/Users/vince/AppData/Local/Temp/claude/s/470883766499/scratchpad/W/list.txt --cpu 20; echo "w38 exit:$?"
python $S/D/cmp.py $S/F/w38_start $S/F/w38_x10; echo "w38 cmp exit:$?"; date -Iseconds; echo X10_DONE
