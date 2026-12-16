import csv, random, sys
# python -I draw.py <calls_files.csv> <units.tsv>: the three files of the caller scan's hand check (files with a caller
# unit, at most 300 lines, no line ending in a backslash), and the second unit tagger's sample of 30 units, each drawn
# by its own seeded generator from the sorted candidates
def lines(p): return open(p, encoding="utf-8", errors="replace").read().split("\n")
files = sorted(r["file"] for r in csv.DictReader(open(sys.argv[1], encoding="utf-8", newline=""))
               if int(r["caller_units"]) > 0)
cand = [p for p in files if len(lines(p)) <= 300 and not any(l.rstrip().endswith("\\") for l in lines(p))]
units = sorted(r["unit"] for r in csv.DictReader(open(sys.argv[2], encoding="utf-8", newline=""), delimiter="\t"))
print("candidates for the hand check", len(cand), "of", len(files))
for p in sorted(random.Random(20261216).sample(cand, 3)): print("handcheck", p)
print("candidate units", len(units))
for u in sorted(random.Random(1609).sample(units, 30)): print("sample", u)
