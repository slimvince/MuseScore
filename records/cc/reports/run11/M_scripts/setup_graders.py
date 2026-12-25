"""setup_graders.py - run 10's graders with ONLY the module path changed: M's worktree (or $M_GRADER_TOOLS); data roots stay in the main tree.
usage: setup_graders.py   (reads r10_*.py beside it, writes span_study_grade.py and dcml_grader_adapter.py beside it)"""
from pathlib import Path
D = Path(__file__).resolve().parent
NEW = 'os.environ.get("M_GRADER_TOOLS", "C:/w11/M/tools")'
def edit(src, dst, pairs):
    t = (D / src).read_text(encoding="utf-8")
    for a, b in pairs:
        assert t.count(a) == 1, (src, a, t.count(a))
        t = t.replace(a, b)
    (D / dst).write_text(t, encoding="utf-8", newline="\n")
edit("r10_span_study_grade.py", "span_study_grade.py", [("import sys\nfrom collections", "import os\nimport sys\nfrom collections"),
     ('Path("C:/w10/S/tools")', f"Path({NEW})")])
edit("r10_dcml_grader_adapter.py", "dcml_grader_adapter.py", [("import sys\n\nsys", "import os\nimport sys\n\nsys"), ('"C:/w10/S/tools")   # run 10, item 0: S\'s worktree', f"{NEW})   # run 11: M's worktree")])
print("written")
