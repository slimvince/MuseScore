"""draw_clicks.py - the clicks (brief M, item 1) -> M/M_clicks.json. Reads M/facts/*.pkl and M/facts/reader_*.pkl (check_reader.py).
Per piece, seeded by "20261224:<pop>:<id>": distinct note onsets drawn uniformly without replacement, in drawn order (so any first
n are a random sample); then, for each, one of the written notes that begin there. Bar 0's notes come from read_score.py."""
import json, random
from collections import Counter, defaultdict
from common import CLICKS, M, SEED, load, populations, write

chk = json.loads((M / "est/reader_check.json").read_text(encoding="utf-8"))
out, notes_out = {}, []
for pop, L in populations().items():
    if pop not in CLICKS:
        continue
    F, R = load(M / f"facts/{pop}.pkl"), load(M / f"facts/reader_{pop}.pkl")
    out[pop] = {}
    for p in L:
        f, r, c = F[p["id"]], R.get(p["id"]), chk[pop].get(p["id"], {})
        if "error" in f:
            notes_out.append(f"{pop} {p['id']}: facts mode failed: {f['error']}")
            continue
        by = defaultdict(set)
        for o, d, k, *_ in f["notes"]:
            by[o].add((d, k))
        a0 = 0
        if r and c.get("bar0"):
            a0 = r["bars"][0][1]
            if c.get("bar0_bounds_ok"):
                for o, d, k, *_ in r["notes"]:
                    if o < a0 and d > 0:
                        by[o].add((d, k))
            else:
                notes_out.append(f"{pop} {p['id']}: bar 0 left out (its notes could not be confirmed)")
        elif any(e[3] == 0 for e in f["events"]):
            notes_out.append(f"{pop} {p['id']}: bar 0 left out (no second reading)")
        rows = sorted((s, e, m) for m, _, _, s, e in f["measures"]["rows"])
        rng = random.Random(f"{SEED}:{pop}:{p['id']}")
        onsets = sorted(by)
        C = []
        for i, o in enumerate(rng.sample(onsets, min(CLICKS[pop], len(onsets)))):
            d, k = rng.choice(sorted(by[o]))
            m = [x for x in rows if x[0] <= o][-1] if rows and rows[0][0] <= o else (o, o, None)
            bar = next((b for b in reversed(r["bars"]) if b[0] <= o), None) if r else None
            C.append(dict(index=i, start=o, end=o + d, midi=k, measure=m[2], barStart=bar[0] if bar else m[0],
                          barLen=bar[2] if bar else None))
        if len(C) < CLICKS[pop]:
            notes_out.append(f"{pop} {p['id']}: {len(C)} onsets only")
        out[pop][p["id"]] = C
for pop, v in out.items():
    c = [x for y in v.values() for x in y]
    nob = sum(x["barLen"] is None for x in c)
    print(pop, "pieces", len(v), "clicks", len(c), "in bar 0", sum(x["measure"] == 0 for x in c), "not on a downbeat",
          sum(x["start"] != x["barStart"] for x in c), "without a nominal bar length", nob)
    notes_out.append(f"{pop}: {len(v)} pieces, {len(c)} clicks, {sum(x['measure'] == 0 for x in c)} in bar 0, "
                     f"{sum(x['start'] != x['barStart'] for x in c)} not on a downbeat, {nob} without a nominal bar length")
write(M / "M_clicks.json", json.dumps({"seed": SEED, "rule": __doc__, "clicks": out}, separators=(",", ":")))
write(M / "est/clicks_notes.txt", "\n".join(notes_out) + "\n")
print("\n".join(notes_out[:30]))
