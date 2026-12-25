"""usage: compare.py   W/before against W/after -> W/changed_written_notes.tsv, W/changed_region_tones.tsv, printed summary.
Causes per stretch, each toggled alone from the note model: pedal (tails on/off), upbeat (its notes in/out), flags
(plays / visible / staff-eligible read or not), tie over a gap (the old tie-resolved notes against the written ones).
A written chord's causes are looked for over its whole merged stretch: the adjoining chords of the same pitches, old or
new, and the analyzed regions they lie in only when the stretch has no decode note (the region's tones then stand in).
A change none of them covers is 'unattributed'."""
import collections, glob, os
D = "C:/Users/vince/AppData/Local/Temp/claude/s/470883766499/scratchpad/W/"
ids = [l.split("\t")[0] for l in open(D + "list.txt", encoding="utf-8").read().split("\n") if l]
ids = [i for i in ids if os.path.exists(D + f"after/{i}.tsv") and open(D + f"after/{i}.tsv", encoding="utf-8").read().endswith("END\n")]


def load(f):
    d = collections.defaultdict(list)
    for l in open(f, encoding="utf-8").read().split("\n"):
        p = l.split("\t")
        d[p[0]].append(p[1:])
    assert "END" in d and "ERR" not in d, f
    return d


def causes(c):
    old, dry, base, nof, noup, none = c.split("|")
    s = set()
    if old != dry: s.add("pedal")
    if dry != base: s.add("tie over a gap")
    if base != nof or noup != none: s.add("flags")
    if base != noup or nof != none: s.add("upbeat")
    return s


tot = collections.Counter(); per = {}
wn = ["score\trequest\tvoicing\tbar\tbeat\ttick\tstaff\told (pitch:spelling, duration)\tnew\tcause"]
rt = ["score\trequest\tbar\tbeat\tstart\tend\told tones (pitch:spelling:bass:weight)\tnew tones\tcause"]
for i in ids:
    b, a = load(D + f"before/{i}.tsv"), load(D + f"after/{i}.tsv")
    pk = int(b["PICKUP"][0][0]); bars = [(int(x[1]), int(x[2])) for x in b["BAR"]]
    c = per[i] = collections.Counter()

    def pos(t):
        k = max(j for j, x in enumerate(bars) if x[0] <= t)
        return (k if pk else k + 1), f"{(t - bars[k][0]) / bars[k][1] + 1:g}"
    for k in ("PICKUP", "BAR", "REQ", "STR", "EMIT"):
        if b[k] != a[k]:
            tot["SURPRISE: " + k + " differs"] += 1; c["surprise_" + k] += 1
    if b["TXT"] != a["TXT"]:
        c["texts"] += len(set(map(tuple, b["TXT"])) ^ set(map(tuple, a["TXT"])))
    # regions
    rb, ra = b["REG"], a["REG"]
    if [(x[0], x[1], x[2], x[4], x[5]) for x in rb] != [(x[0], x[1], x[2], x[4], x[5]) for x in ra]:
        tot["SURPRISE: regions or key areas differ"] += 1
    pit = lambda s: s if s == "-" else ",".join(x.split(":")[0] for x in s.split(","))
    spell = lambda s: s if s == "-" else ",".join(":".join(x.split(":")[:3]) for x in s.split(","))
    for x, y in zip(rb, ra):
        c["regions"] += 1
        cols = x[5].split("|")
        c["old_model_miss"] += pit(x[3]) != cols[0]
        c["new_model_miss"] += pit(y[3]) != cols[5]
        if spell(x[3]) != spell(y[3]):
            s = causes(x[5]); c["regions_changed"] += 1
            po, pn = pit(x[3]), pit(y[3])
            if not s and po == pn: s = {"same pitches and spelling; the bass mark moved (a low note the old rule passes over by weight)"}
            if not s: c["regions_unattributed"] += 1
            rt.append("\t".join([i, x[0], *map(str, pos(int(x[1]))), x[1], x[2], x[3], y[3], "+".join(sorted(s)) or "unattributed"]))
    # written notes
    st = collections.defaultdict(list)
    for x in b["STR"]: st[x[0]].append((int(x[1]), int(x[2]), x[3]))
    rg = collections.defaultdict(list)
    for x in rb: rg[x[0]].append((int(x[1]), int(x[2]), x[5]))
    nb = {(x[0], int(x[2]), x[1]): (int(x[3]), x[4]) for x in b["NOTE"]}
    na = {(x[0], int(x[2]), x[1]): (int(x[3]), x[4]) for x in a["NOTE"]}
    for rq in {k[0] for k in nb}: c["w_" + rq.split(".")[1]] += len({(k[1], k[2]) for k in nb if k[0] == rq})
    for k in sorted(set(nb) | set(na)):
        o, n = nb.get(k), na.get(k)
        if o == n: continue
        name, v = k[0].split(".")
        lo0, hi0 = k[1], k[1] + max(x[0] for x in (o, n) if x)
        for d in (nb, na):                       # the merged stretch: the same chord on both staves, adjoining
            both = lambda t: tuple(d[(k[0], t, q)][1] if (k[0], t, q) in d else "" for q in "01")
            ts = sorted({x[1] for x in d if x[0] == k[0]}); end = lambda t: t + max(d[(k[0], t, q)][0] for q in "01" if (k[0], t, q) in d)
            if k[1] not in ts: continue
            m = w = ts.index(k[1])
            while m > 0 and both(ts[m - 1]) == both(k[1]) and end(ts[m - 1]) == ts[m]: m -= 1
            while w + 1 < len(ts) and both(ts[w + 1]) == both(k[1]) and end(ts[w]) == ts[w + 1]: w += 1
            lo0, hi0 = min(lo0, ts[m]), max(hi0, end(ts[w]), ts[w + 1] if w + 1 < len(ts) else 0)   # to the next written chord
        s = set(); empty = False
        for lo, hi, cs in st[name]:
            if lo < hi0 and hi > lo0:
                s |= causes(cs); empty = empty or cs.split("|")[5] == "-"
        for lo, hi, cs in rg[name] if v == "close" or empty else []:
            if lo < hi0 and hi > lo0: s |= causes(cs)
        s = "+".join(sorted(s)) or "unattributed"
        c["changed_" + v] += 1; c["ch_" + ("whole" if name == "whole" else "passage") + "_" + v] += 1
        tot["cause " + v + ": " + s] += 1
        f = lambda x: "-" if x is None else f"{x[1]}, {x[0]}"
        wn.append("\t".join([i, name, "as written" if v == "written" else "close position", *map(str, pos(k[1])), str(k[1]),
                             "treble" if k[2] == "0" else "bass", f(o), f(n), s]))
open(D + "changed_written_notes.tsv", "w", encoding="utf-8", newline="\n").write("\n".join(wn) + "\n")
open(D + "changed_region_tones.tsv", "w", encoding="utf-8", newline="\n").write("\n".join(rt) + "\n")
keys = ["regions", "regions_changed", "regions_unattributed", "old_model_miss", "new_model_miss", "w_written", "changed_written",
        "w_close", "changed_close", "texts"]
print("score\t" + "\t".join(keys))
for i, c in per.items(): print(i + "\t" + "\t".join(str(c[k]) for k in keys))
print("total\t" + "\t".join(str(sum(c[k] for c in per.values())) for k in keys))
for k, v in sorted(tot.items()): print(v, k)
