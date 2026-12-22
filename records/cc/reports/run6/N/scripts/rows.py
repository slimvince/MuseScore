"""rows.py <worklist.csv> <piece> <out.txt> <csv>... : write every row of each CSV whose any cell equals one of
the piece's ids (or whose 'id' column does), all columns, for reading."""
import csv, sys
wl, piece, out = sys.argv[1], sys.argv[2], sys.argv[3]
ids = [r['id'] for r in csv.DictReader(open(wl, encoding='utf-8')) if r['piece'] == piece]
idset = set(ids)
lines = [f"{len(ids)} ids"]
for path in sys.argv[4:]:
    with open(path, encoding='utf-8', newline='') as f:
        rdr = csv.DictReader(f)
        for r in rdr:
            hit = [v for v in r.values() if isinstance(v, str) and v.strip() in idset]
            if hit:
                lines.append(f"### {hit[0]}  [{path.split('/')[-2] if 'hits' in path else path.split('/')[-1]}]")
                for k, v in r.items():
                    if v:
                        lines.append(f"  {k}: {v}")
open(out, 'w', encoding='utf-8').write("\n".join(lines) + "\n")
print(len(lines))
