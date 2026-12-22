"""d1_side.py <main_tree> <out_json> — D1's side values on the chorales (baroque preset, the 316 graded):
compare_rn's --wir-bach key breakdown (score_regions' key_disagree split by key_disagree_subtag against
the parser's global key), counted by the tool's own functions (piece N's landing copies)."""
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from grader_env import load  # noqa: E402

main_tree, out_json = sys.argv[1:3]
a8, crn, cmp, cbf, dcml = load(main_tree)
corpus = Path(main_tree) / "tools" / "corpus" / "baroque"
WIR = str(a8.WIR_DIR)
left = dcml.wir_left_out_stems()
t = Counter()
for p in sorted(corpus.glob("*.ours.json")):
    stem = p.name[:-len(".ours.json")]
    if dcml.find_wir_file(WIR, stem) is None or stem in left:
        continue
    _, ours = cmp.load_analysis(p)
    wir = dcml.load_wir_regions(WIR, stem, score_root=str(corpus.parent))
    st = crn.score_regions(ours, wir)
    t["chorales"] += 1
    for k in ("matched", "key_disagree", "kd_eq_global", "kd_ne_global", "kd_keyfail", "keyparse_fail"):
        t[k] += getattr(st, k)
Path(out_json).write_text(json.dumps(dict(t), indent=1), encoding="utf-8")
print(dict(t))
