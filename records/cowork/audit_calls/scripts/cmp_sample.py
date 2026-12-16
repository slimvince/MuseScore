import sys, csv
# python -I cmp_sample.py <second unit tag table> <draw output>: exit 0 only if the table's units are exactly the draw's
# `sample` units; the units missing from the table follow `missing:`, those not of the sample follow `extra:`
table = {r["unit"].strip() for r in csv.DictReader(open(sys.argv[1], encoding="utf-8", newline=""), delimiter="\t")}
draw = {l.split(" ", 1)[1].strip() for l in open(sys.argv[2], encoding="utf-8") if l.startswith("sample ")}
print("table", len(table), "sample", len(draw), "missing", len(draw - table), "extra", len(table - draw))
if table != draw:
    print("missing:", *sorted(draw - table))
    print("extra:", *sorted(table - draw))
sys.exit(0 if table == draw else 1)
