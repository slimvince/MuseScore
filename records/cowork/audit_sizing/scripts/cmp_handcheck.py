import sys, csv
# python -I cmp_handcheck.py <hand tsv> <specaudit_functions.csv> <specaudit_branches.csv>: per file of the hand list,
# the set of lines where a named function is defined and the set of lines holding a branch, by hand and by the tool;
# exit 0 only if both sets are equal in every file
hand = {}
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8", newline=""), delimiter="\t"):
    hand.setdefault(r["file"].strip(), {"function": set(), "branch": set()})[r["kind"].strip()].add(int(r["line"]))
tool = {f: {"function": set(), "branch": set()} for f in hand}
for r in csv.DictReader(open(sys.argv[2], encoding="utf-8", newline="")):
    if r["file"] in tool: tool[r["file"]]["function"].add(int(r["start_line"]))
for r in csv.DictReader(open(sys.argv[3], encoding="utf-8", newline="")):
    if r["file"] in tool: tool[r["file"]]["branch"].add(int(r["line"]))
bad = 0
for f in sorted(hand):
    for k in ("function", "branch"):
        h, t = hand[f][k], tool[f][k]
        bad += h != t
        print(f, k, "hand", len(h), "tool", len(t), "equal" if h == t else "only by hand %s only by the tool %s" % (sorted(h - t), sorted(t - h)))
print("files", len(hand), "differences", bad)
sys.exit(1 if bad else 0)
