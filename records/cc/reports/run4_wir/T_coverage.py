"""T's coverage on the new placement (run 4, act 5 step 2), at state W, before T is applied.

For each preset: classify_key_disagreement._piece_transposition(ours, wir) with
  ours = compare_analyses.load_analysis(<corpus>/<preset>/bwv226.2.ours.json)[1]
  wir  = dcml_parser.load_wir_regions(<wir_dir>, "bwv226.2", score_root=<corpus>)
usage: python -B t_coverage.py <tools_dir> <corpus_root> <wir_dir> <out.json>
Writes only <out.json> (and prints it).
"""
import json, sys
from pathlib import Path

tools, corpus, wir, out = sys.argv[1:5]
sys.path.insert(0, tools)
import classify_key_disagreement as ckd  # noqa: E402
import compare_analyses as cmp            # noqa: E402
import dcml_parser as dcml                # noqa: E402

STEM = "bwv226.2"
res = {"stem": STEM, "offset_applied_by_loader": dcml.wir_transposition_offset(STEM),
       "t_patch_recorded_old_placement": {"modal_offset": 3, "coverage_frac": 0.792,
                                          "n_aligned_regions": 77},
       "by_preset": {}}
for preset in ("baroque", "jazz", "default"):
    ours = cmp.load_analysis(Path(corpus) / preset / f"{STEM}.ours.json")[1]
    w = dcml.load_wir_regions(wir, STEM, score_root=corpus)
    is_t, modal, frac, n = ckd._piece_transposition(ours, w)
    res["by_preset"][preset] = {"is_transposed": is_t, "modal_offset": modal,
                                "coverage_frac": frac, "n_aligned_regions": n,
                                "wir_regions": len(w), "ours_regions": len(ours)}
Path(out).write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps(res, indent=1))
