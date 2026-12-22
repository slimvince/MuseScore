"""c2_sound.py <main_tree> <c2_cells.txt> <out_txt> — for every C2 cell listed by where_no_ours.py, the
pitch classes the score sounds over the cell (wir_placement_check's own MusicXML reader, the landing's
copy), and whether music21's regions cover it."""
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))           # wpc_landing.py
from grader_env import load  # noqa: E402
import wpc_landing as wpc    # noqa: E402

main_tree, cells_txt, out_txt = sys.argv[1:4]
a8, crn, cmp, cbf, dcml = load(main_tree)
corpus = Path(main_tree) / "tools" / "corpus"
out = []
tally = Counter()
for ln in open(cells_txt, encoding="utf-8"):
    m = re.match(r'^(\S+)@(\d+) \[(\d+),(\d+)\)', ln)
    if not m:
        continue
    stem, t0, t1 = m.group(1), int(m.group(3)), int(m.group(4))
    score = dcml.find_score_file(stem, str(corpus / "baroque"))
    _, notes = wpc.score_measures_and_notes(score)
    sounding_any = any(on < t1 and off > t0 for (on, off, pc) in notes)
    onsets = sorted({int(on) for (on, off, pc) in notes if t0 <= on < t1})
    m21 = cmp.load_analysis(corpus / "baroque" / f"{stem}.music21.json")[1]
    m21_cov = any(r.start_tick < t1 and r.end_tick > t0 for r in m21)
    tally[("sounding" if sounding_any else "silent", "m21 covers" if m21_cov else "m21 gap")] += t1 - t0
    out.append(f"{stem}@{t0} w={t1 - t0} score_sounds={sounding_any} onsets_in_cell={onsets} "
               f"music21_region_overlaps={m21_cov}")
out.insert(0, f"duration by (score, music21): {dict(tally)}")
Path(out_txt).write_text("\n".join(out) + "\n", encoding="utf-8")
print(out[0])
