"""What a pedal change does to a written chord, both staves joined. Reads W/before, W/after and W/changed_written_notes.tsv.
One moment = one score, request and start; its cause must be the pedal alone. The bass staff holds the lowest note."""
import collections, csv, sys
S = "C:/Users/vince/AppData/Local/Temp/claude/s/470883766499/scratchpad/W/"
ids = [l.split("\t")[0] for l in open(S + "list.txt", encoding="utf-8").read().split("\n") if l]


def load(f):
    d = {}
    for l in open(f, encoding="utf-8"):
        p = l.rstrip("\n").split("\t")
        if p[0] == "NOTE" and p[1].endswith(".written"):
            d.setdefault((p[1], int(p[3])), {})[p[2]] = {int(x.split(":")[0]) for x in p[5].split(",") if ":" in x}
    return d


rows = list(csv.reader(open(S + "changed_written_notes.tsv", encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))[1:]
cause = {(r[0], r[1] + ".written", int(r[5])): r[9] for r in rows}
C = collections.Counter()
for i in ids:
    b, a = load(S + f"before/{i}.tsv"), load(S + f"after/{i}.tsv")
    for k in set(b) | set(a):
        o, n = b.get(k, {}), a.get(k, {})
        if o == n or cause.get((i,) + k) != "pedal":
            continue
        O, N = set().union(*o.values()), set().union(*n.values())
        C["moments"] += 1
        C["the lowest note changed" if o.get("1") != n.get("1") else "the lowest note stayed"] += 1
        C["lowest note changed: " + ("moved up" if min(N) > min(O) else "moved down")] += o.get("1") != n.get("1")
        new = N - O
        C["lowest note stayed: its octave higher was added, nothing lost"] += o.get("1") == n.get("1") and not O - N and {x % 12 for x in new} == {min(O) % 12}
print("rows (one staff each) with the pedal as the cause:", sum(r[9] == "pedal" for r in rows))
for k, v in sorted(C.items()): print(v, k)
