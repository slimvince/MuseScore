# usage: prove13.sh <label>   the patch is already applied in the main tree and in C:/w13/P (hooked driver); builds both at once,
# then the suite (main) and the fixed selection (P) at once. 
S=C:/Users/vince/AppData/Local/Temp/claude/s/598156513910/scratchpad
export PATH="/c/s/MS/.venv/Scripts:$PATH" PYTHONDONTWRITEBYTECODE=1
cd /c/s/MS; L=$1; O=$S/act4/$L; mkdir -p $O; date -Iseconds
( cmd.exe //c "$(cygpath -w $S/scripts/build4.bat)" "$(cygpath -w $O/build.log)"; echo "main build exit:$?" ) & A=$!
python $S/scripts/build_wt.py C:/w13/P C:/b13/P $O/build_P.log 8 OFF batch_analyze & B=$!
wait $A $B; date -Iseconds
grep -q "BUILD_EXIT 0" $O/build.log && grep -q "BUILD_EXIT 0" $O/build_P.log || { echo "NO PROOF: a build failed"; exit 1; }
( python $S/scripts/run_suite.py --out-dir $O/suite --k 14 --pool 10 > $O/suite.log 2>&1; echo "suite exit:$?"; tail -4 $O/suite.log ) & A=$!
( python $S/P/drive.py C:/b13/P/batch_analyze.exe $O/sel --sel $S/P/proof_selection.json --cpu 10 --analysis-exe C:/s/MS/ninja_build_rel/batch_analyze.exe; echo "sel exit:$?"
  python $S/P/cmp.py $S/F/sel_start $O/sel ) & B=$!
wait $A $B; date -Iseconds; echo PROOF_DONE
