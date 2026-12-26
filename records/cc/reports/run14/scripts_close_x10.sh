# X-10 on the main tree: the whole program, the suite, a8
S=C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad
export PATH="/c/s/MS/.venv/Scripts:$PATH" PYTHONDONTWRITEBYTECODE=1
cd /c/s/MS; O=$S/act5/X-10; git rev-parse HEAD; date -Iseconds
sed 's/^ninja composing_tests notation_tests pipeline_snapshot_tests batch_analyze/ninja/' $S/scripts/build4.bat > $S/scripts/build_all.bat
cmd.exe //c "$(cygpath -w $S/scripts/build_all.bat)" "$(cygpath -w $O/main_build.log)"; tail -2 $O/main_build.log; date -Iseconds
grep -q "BUILD_EXIT 0" $O/main_build.log || { echo "NO PROOF: the build failed"; exit 1; }
python $S/scripts/run_suite.py --out-dir $O/main_suite --k 14 --pool 18 > $O/main_suite.log 2>&1; echo "suite exit:$?"; tail -4 $O/main_suite.log
python tools/a8_rebaseline_measure.py --out-dir $S/G0/a8_x10 > $S/G0/a8_x10.log 2>&1; echo "a8 exit:$?"
python $S/scripts/cmp_dirs.py $S/G0/a8_start $S/G0/a8_x10; echo "a8 cmp exit:$?"
date -Iseconds; echo CLOSE_DONE
