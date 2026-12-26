# usage: selx.sh <cpu> <state> ...   the 51-piece selection of each deletion state, compared with the start state
S=C:/Users/vince/AppData/Local/Temp/claude/s/821969348164/scratchpad
export PATH="/c/s/MS/.venv/Scripts:$PATH" PYTHONDONTWRITEBYTECODE=1
C=$1; shift; cd /c/s/MS
for n in "$@"; do echo "== $n $(date -Iseconds)"
  python $S/D/drive.py $S/D/bin/driver_$n.exe $S/act5/$n/sel --sel $S/D/proof_selection.json --cpu $C --analysis-exe $S/X/exe$(case $n in X-1) echo 2;; *) echo ${n#X-};; esac)/batch_analyze.exe; echo "$n sel exit:$?"
  python $S/D/cmp.py $S/F/sel_start $S/act5/$n/sel; echo "$n cmp exit:$?"
done; echo SELX_DONE
