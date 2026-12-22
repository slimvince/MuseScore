"""run_a8_copy.py <main_tree> <out_dir> — run piece N's unchanged a8 copy (main()) into out_dir."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from grader_env import load  # noqa: E402

main_tree, out_dir = sys.argv[1], sys.argv[2]
a8, crn, cmp, cbf, dcml = load(main_tree)
print("modules:", {m.__name__: m.__file__ for m in (a8, crn, cmp, cbf, dcml)}, file=sys.stderr)
sys.argv = ["a8_rebaseline_measure.py", "--out-dir", out_dir]
a8.main()
