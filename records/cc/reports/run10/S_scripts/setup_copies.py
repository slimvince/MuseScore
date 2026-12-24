"""Copy the graders and tools into S/tools; change ONLY the sys.path insertion to the worktree (brief item 0)."""
import sys,shutil
from pathlib import Path
S=Path(sys.argv[1]); R=Path('C:/s/MS/records/cc/reports'); T=S/'tools'; T.mkdir(exist_ok=True)
WT='C:/w10/S/tools'
def edit(src,dst,old,new):
    t=src.read_text(encoding='utf-8'); assert t.count(old)==1,(src,t.count(old))
    dst.write_text(t.replace(old,new),encoding='utf-8',newline='\n')
edit(R/'run8/S_tools/span_study_grade.py',T/'span_study_grade.py',
 'if str(MAIN_TOOLS) not in sys.path:\n    sys.path.insert(0, str(MAIN_TOOLS))',
 'GRADER_TOOLS = Path("C:/w10/S/tools")   # run 10, item 0: modules from S\'s worktree; the data roots stay at MAIN_TOOLS\nif str(GRADER_TOOLS) not in sys.path:\n    sys.path.insert(0, str(GRADER_TOOLS))')
edit(R/'run9/S_dcml_grader_adapter.py',T/'dcml_grader_adapter.py','sys.path.insert(0, "C:/s/MS/tools")','sys.path.insert(0, "C:/w10/S/tools")   # run 10, item 0: S\'s worktree')
for a,b in (('run9/S_span_study_tables_corrected.py','span_study_tables.py'),('run9/S_establish_adapter.py','establish_adapter.py'),('run8/S_tools/span_study_check.py','span_study_check.py')):
    shutil.copyfile(R/a,T/b)
print(sorted(p.name for p in T.iterdir()))
