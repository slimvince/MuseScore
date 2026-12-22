"""where_no_ours.py <main_tree> <out_txt> — list every cell (baroque) where the annotation covers time and
no analysis span is published (the C2 cells), with its position relative to our regions, the label, and
what the .ours.json holds around it. Also counts, over the 316 graded When in Rome files, the tokens of
measure lines that the RomanText parser skips silently (neither key, beat, numeral nor a listed skip
token), by token."""
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from grader_env import load  # noqa: E402

main_tree, out_txt = sys.argv[1], sys.argv[2]
a8, crn, cmp, cbf, dcml = load(main_tree)
corpus_dir = Path(main_tree) / "tools" / "corpus" / "baroque"
WIR = str(a8.WIR_DIR)
left = dcml.wir_left_out_stems()
lines = []
pos = Counter()
skipped = Counter()
skipped_files = Counter()
for ours_path in sorted(corpus_dir.glob("*.ours.json")):
    stem = ours_path.stem.replace(".ours", "")
    wp = dcml.find_wir_file(WIR, stem)
    if wp is None or stem in left:
        continue
    _, ours = cmp.load_analysis(ours_path)
    wir = dcml.load_wir_regions(WIR, stem, score_root=str(corpus_dir.parent))
    # skipped tokens
    header = False
    for raw in open(wp, encoding="utf-8"):
        ln = raw.strip()
        if not header:
            if ln.startswith("m") and not ln.startswith("Note:"):
                header = True
            else:
                continue
        mm = re.match(r'^m(\d+)(var\d+)?\s', ln)
        if not mm or mm.group(2):
            continue
        for tok in ln.split()[1:]:
            if (tok in dcml._SKIP_TOKENS or dcml._BEAT_TOKEN.match(tok) or dcml._KEY_TOKEN.match(tok)
                    or dcml._NUMERAL_TOKEN.match(tok)):
                continue
            skipped[tok] += 1
            skipped_files[stem] += 1
    ospans = [(r.start_tick, r.end_tick) for r in ours]
    dspans = cmp._dcml_time_spans(ours, wir)
    b = set()
    for s, e in ospans:
        if e > s:
            b.add(s); b.add(e)
    for s, e in dspans:
        if s >= 0 and e > s:
            b.add(s); b.add(e)
    g = sorted(b)
    first = min(r.start_tick for r in ours)
    for i in range(len(g) - 1):
        t0, t1 = g[i], g[i + 1]
        if t1 <= t0:
            continue
        oi = crn._active_index_at(ospans, t0)
        di = crn._active_index_at(dspans, t0)
        if oi is None and di is not None:
            where = "before our first region" if t1 <= first else "gap between our regions"
            pos[where] += t1 - t0
            prev = [r for r in ours if r.end_tick <= t0]
            nxt = [r for r in ours if r.start_tick >= t1]
            lines.append(f"{stem}@{t0} [{t0},{t1}) w={t1 - t0} {where}; label={wir[di].chord_symbol} "
                         f"m{wir[di].measure_number} b{wir[di].beat}; prev_ours_end="
                         f"{prev[-1].end_tick if prev else None} next_ours_start="
                         f"{nxt[0].start_tick if nxt else None}")
lines.insert(0, f"C2 cells by position: {dict(pos)}")
lines.insert(1, f"silently skipped tokens (count {sum(skipped.values())} in {len(skipped_files)} files): "
                f"{skipped.most_common()}")
lines.insert(2, f"files: {dict(skipped_files)}")
Path(out_txt).write_text("\n".join(lines) + "\n", encoding="utf-8")
print(lines[0]); print(lines[1])
