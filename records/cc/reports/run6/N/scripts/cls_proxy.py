"""cls_proxy.py <main_tree> <out_json> — H-7.2-5: a8's cell_class reads the region's pitchClassSet (the
pitch classes attacked over the region's events). For every variant-(b) root-failing cell (baroque, the 316
graded chorales), the class a8 gives beside the class the same test gives on the pitch classes the score
sounds inside the cell (wir_placement_check's own MusicXML reader, landing copy; written pitch, every
pitched non-grace note overlapping the cell). Reports the duration that would change class."""
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
from grader_env import load  # noqa: E402
import wpc_landing as wpc    # noqa: E402

main_tree, out_json = sys.argv[1:3]
a8, crn, cmp, cbf, dcml = load(main_tree)
corpus = Path(main_tree) / "tools" / "corpus" / "baroque"
WIR = str(a8.WIR_DIR)
left = dcml.wir_left_out_stems()


class _R:
    def __init__(self, bitmap):
        self.pitch_class_set = bitmap


moves = Counter()
per_stem = Counter()
for p in sorted(corpus.glob("*.ours.json")):
    stem = p.name[:-len(".ours.json")]
    if dcml.find_wir_file(WIR, stem) is None or stem in left:
        continue
    _, ours = cmp.load_analysis(p)
    m21 = cmp.load_analysis(corpus / f"{stem}.music21.json")[1]
    wir = dcml.load_wir_regions(WIR, stem, score_root=str(corpus.parent))
    pg = a8.build_piece_grid(stem, ours, wir, m21)
    _, notes = wpc.score_measures_and_notes(dcml.find_score_file(stem, str(corpus)))
    for c in pg.cells:
        if c["root_agree"]:
            continue
        pcs = {pc for (on, off, pc) in notes if on < c["t1"] and off > c["t0"]}
        bm = sum(1 << pc for pc in pcs)
        sc = a8.cell_class(_R(bm))
        moves[(c["cls"], sc)] += c["w"]
        if c["cls"] != sc:
            per_stem[stem] += c["w"]
res = {"duration_by_(a8_class, sounding_class)": {f"{a}->{b}": v for (a, b), v in sorted(moves.items())},
       "chorales_with_a_change": len(per_stem), "top": per_stem.most_common(10)}
Path(out_json).write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps(res))
