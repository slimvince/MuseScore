"""check_bars.py - each click's bar (start and nominal length, from read_score.py) against the tool's measures (facts mode), which give the
bar number and the ticks its events cover. usage: check_bars.py <out.txt>"""
import json, sys
from collections import Counter
from common import CLICKS, M, load, write
C = json.loads((M / "M_clicks.json").read_text(encoding="utf-8"))["clicks"]
chk = json.loads((M / "est/reader_check.json").read_text(encoding="utf-8"))
out = []
for pop in CLICKS:
    F, R = load(M / f"facts/{pop}.pkl"), load(M / f"facts/reader_{pop}.pkl")
    n, bad, joined, short, uneq = 0, [], [], Counter(), 0
    for pid, cs in C[pop].items():
        rows = sorted((s, e, m) for m, _, _, s, e in F[pid]["measures"]["rows"])
        bars = {b[0]: b for b in R[pid]["bars"]}
        for c in cs:
            n += 1
            uneq += not chk[pop][pid]["equal"]
            r = [x for x in rows if x[0] <= c["start"]][-1] if rows and rows[0][0] <= c["start"] else None
            b = bars[c["barStart"]]
            if not (b[0] <= c["start"] < b[0] + b[1]) or (r and r[2] and not (b[0] <= r[0] and r[1] <= b[0] + b[1])):
                (joined if r and r[0] <= b[0] and b[0] + b[1] <= r[1] and b[0] <= c["start"] < b[0] + b[1] else bad).append((pid, c["index"], c["start"], b, r))
            short["actual length " + ("equal to" if b[1] == b[2] else "shorter than" if b[1] < b[2] else "longer than") + " nominal"] += 1
    out += [f"({pop}) {n} clicks; the tool's measure lies inside the reader's bar or holds whole bars of it for all but {len(bad)}: {bad[:12]}; clicks in a tool's measure that joins several notated bars: {len(joined)} on {len({x[0] for x in joined})} pieces, longest such measure {max([(x[4][1] - x[4][0]) / x[3][2] for x in joined], default=0):.2f} nominal bars; {dict(short)}; "
            f"{uneq} clicks on pieces where the reader's notes differ from the tool's"]
write(sys.argv[1], "\n".join(out) + "\n"); print("\n".join(out))
