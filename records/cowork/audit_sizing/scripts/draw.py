import csv, random, sys
# python -I draw.py <file_list.csv>: the second tagger's sample (20 of population A outside src/composing/tests/) and the
# three C++ files of the extraction's hand check (population A outside the tests, at least one branch row, at most 400
# lines), each drawn by its own seeded generator from the sorted paths
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8", newline="")))
judged = sorted(r["file"] for r in rows if r["population"] == "A" and r["under_tests"] == "no")
def lines(p): return sum(1 for _ in open(p, encoding="utf-8"))
cpp = sorted(r["file"] for r in rows if r["population"] == "A" and r["under_tests"] == "no" and r["kind"] in ("cpp", "h")
             and int(r["branches"]) > 0 and lines(r["file"]) <= 400)
for p in sorted(random.Random(20261216).sample(judged, 20)): print("sample", p)
print("handcheck candidates", len(cpp))
for p in sorted(random.Random(1216).sample(cpp, 3)): print("handcheck", p)
