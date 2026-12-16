import sys, csv
# python -I cmp_calls_handcheck.py <hand tsv> <calls_hits.csv> <draw output>: for each `handcheck` file of the draw, the
# set of (line, name, function) triples where a specific module name or the qualifier `composing::` stands (the name
# `composing` for the qualifier; the function the innermost one holding the line, or <file-scope>), by hand and by the
# tool; exit 0 only if the two sets are equal in every drawn file
files = [l.split(" ", 1)[1].strip() for l in open(sys.argv[3], encoding="utf-8") if l.startswith("handcheck ")]
hand, tool = {f: set() for f in files}, {f: set() for f in files}
extra = set()
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8", newline=""), delimiter="\t"):
    f = r["file"].strip()
    if f in hand:
        hand[f].add((int(r["line"]), r["name"].strip(), r["function"].strip()))
    else:
        extra.add(f)
for r in csv.DictReader(open(sys.argv[2], encoding="utf-8", newline="")):
    if r["file"] in tool and r["class"] in ("specific", "qualified"):
        tool[r["file"]].add((int(r["line"]), r["name"], r["func"]))
bad = len(extra)
for f in files:
    h, t = hand[f], tool[f]
    bad += h != t
    print(f, "hand", len(h), "tool", len(t), "equal" if h == t else "only by hand %s only by the tool %s" % (sorted(h - t), sorted(t - h)))
for f in sorted(extra):
    print("not a drawn file:", f)
print("files", len(files), "differences", bad)
sys.exit(1 if bad else 0)
