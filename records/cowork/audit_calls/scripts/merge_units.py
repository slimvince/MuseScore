import sys
# python -I merge_units.py <out tsv> <batch tsv> ...: one unit tag table from the batch tables, each line copied
# unchanged, sorted by unit, one header; exit 1 if a table lacks the header or a unit appears twice
HEAD = "unit\ttag\tcharters\treason"
rows, bad = {}, []
for p in sys.argv[2:]:
    lines = [l.rstrip("\r\n") for l in open(p, encoding="utf-8", newline="") if l.strip()]
    if not lines or lines[0] != HEAD: bad.append("no header: " + p); continue
    for l in lines[1:]:
        u = l.split("\t")[0].strip()
        if u in rows: bad.append("twice: " + u)
        rows[u] = l
with open(sys.argv[1], "w", encoding="utf-8", newline="\n") as o:
    o.write(HEAD + "\n")
    for u in sorted(rows): o.write(rows[u] + "\n")
print("tables", len(sys.argv) - 2, "lines", len(rows), "problems", len(bad), *bad)
sys.exit(1 if bad else 0)
