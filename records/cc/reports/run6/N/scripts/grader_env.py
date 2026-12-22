"""grader_env.py — import piece N's copies of the grader (scratchpad/N/grader, written with
`git show <landing>:<path>`) with every path constant the modules derive from their own location set
to the main tree, and assert that each grader module's __file__ is under scratchpad/N.

    from grader_env import load
    a8, crn, cmp, cbf, dcml = load(MAIN_TREE)
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent          # scratchpad/N/scripts
N_DIR = HERE.parent                             # scratchpad/N
GRADER = N_DIR / "grader"


def load(main_tree):
    main = Path(main_tree).resolve()
    sys.path.insert(0, str(GRADER))
    import compare_analyses as cmp          # noqa: E402
    import dcml_parser as dcml              # noqa: E402
    import compare_rn as crn                # noqa: E402
    import characterise_bir_false as cbf    # noqa: E402
    import a8_rebaseline_measure as a8      # noqa: E402
    tools = main / "tools"
    # a8
    a8._ROOT = main
    a8.WIR_DIR = tools / "dcml" / "when_in_rome"
    # compare_rn
    crn.REPO_ROOT = main
    crn.WIR_BASE_DEFAULT = tools / "dcml" / "when_in_rome"
    # characterise_bir_false
    cbf._ROOT = main
    cbf._CORPUS_DIR = tools / "corpus" / "baroque"
    cbf._WIR_DIR = tools / "dcml" / "when_in_rome"
    # dcml_parser
    dcml._TRANSPOSE_OFFSETS_PATH = str(tools / "robust_stop" / "corpus_transposition_offsets.json")
    dcml.WIR_EXCLUSIONS_PATH = str(tools / "wir_placement_exclusions.json")
    dcml.DEFAULT_SCORE_ROOT = str(tools / "corpus")
    # caches must not have been filled before the constants moved
    assert dcml._TRANSPOSE_OFFSETS_CACHE is None and dcml._WIR_EXCLUSIONS_CACHE is None
    for m in (a8, crn, cmp, cbf, dcml):
        f = Path(m.__file__).resolve()
        assert N_DIR in f.parents, f"{m.__name__} imported from {f}, not under {N_DIR}"
    return a8, crn, cmp, cbf, dcml
