"""Per population of the study log: jobs, mean wall per piece, sum of walls / K in hours, first start to last end.
usage: pop_walls.py <study.tsv>"""
import datetime
import os
import sys

rows = [x.split("\t") for x in open(sys.argv[1]).read().splitlines() if x.strip()]
for pop in ("iii", "ii", "i"):
    sel = [r for r in rows if os.sep + pop + os.sep in r[0].replace("/", os.sep)]
    walls = [float(r[4]) for r in sel]
    k = int(sel[0][5])
    t0 = min(datetime.datetime.fromisoformat(r[2]) for r in sel)
    t1 = max(datetime.datetime.fromisoformat(r[3]) for r in sel)
    print(f"({pop}) jobs {len(sel)}; mean {sum(walls) / len(walls):.1f} s per piece; sum/K {sum(walls) / k / 3600:.2f} h "
          f"at K={k}; first start {t0.isoformat()} last end {t1.isoformat()} ({(t1 - t0).total_seconds() / 3600:.2f} h)")
