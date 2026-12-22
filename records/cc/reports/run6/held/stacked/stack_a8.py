"""stack_a8.py <worktree tools dir> <main tree> <out dir>
Imports a8 and the modules it reads from the worktree's tools/, sets every path constant they derive from their
own location to the main tree (a8._ROOT, a8.WIR_DIR; compare_rn.REPO_ROOT, WIR_BASE_DEFAULT;
characterise_bir_false._ROOT, _CORPUS_DIR, _WIR_DIR; dcml_parser._TRANSPOSE_OFFSETS_PATH, WIR_EXCLUSIONS_PATH,
DEFAULT_SCORE_ROOT; run_bach_preset._REPO_ROOT), asserts each module comes from the worktree, and runs a8.main()
with --corpus-root <main>/tools/corpus."""
import sys
from pathlib import Path

wt_tools, main, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3]
sys.path.insert(0, str(wt_tools))
import compare_analyses as cmp          # noqa: E402
import dcml_parser as dcml              # noqa: E402
import compare_rn as crn                # noqa: E402
import characterise_bir_false as cbf    # noqa: E402
import run_bach_preset as rbp           # noqa: E402
import a8_rebaseline_measure as a8      # noqa: E402
tools = main / "tools"
a8._ROOT = main
a8.WIR_DIR = tools / "dcml" / "when_in_rome"
crn.REPO_ROOT = main
crn.WIR_BASE_DEFAULT = tools / "dcml" / "when_in_rome"
cbf._ROOT = main
cbf._CORPUS_DIR = tools / "corpus" / "baroque"
cbf._WIR_DIR = tools / "dcml" / "when_in_rome"
rbp._REPO_ROOT = main
dcml._TRANSPOSE_OFFSETS_PATH = str(tools / "robust_stop" / "corpus_transposition_offsets.json")
dcml.WIR_EXCLUSIONS_PATH = str(tools / "wir_placement_exclusions.json")
dcml.DEFAULT_SCORE_ROOT = str(tools / "corpus")
assert dcml._TRANSPOSE_OFFSETS_CACHE is None and dcml._WIR_EXCLUSIONS_CACHE is None
for m in (a8, crn, cmp, cbf, dcml, rbp):
    f = Path(m.__file__).resolve()
    assert wt_tools in f.parents, f"{m.__name__} imported from {f}, not under {wt_tools}"
print("modules:", {m.__name__: m.__file__ for m in (a8, crn, cmp, cbf, dcml, rbp)}, file=sys.stderr)
sys.argv = ["a8_rebaseline_measure.py", "--out-dir", out, "--corpus-root", str(tools / "corpus")]
sys.exit(a8.main())
