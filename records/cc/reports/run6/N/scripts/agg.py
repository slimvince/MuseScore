"""agg.py <per_chorale.json> — print per-preset totals of every per-chorale key, the unreadable labels,
and the D1 facts summary."""
import json, sys
from collections import Counter
d = json.load(open(sys.argv[1], encoding="utf-8"))
for p, per in d["presets"].items():
    t = Counter(); ul = Counter(); nz = Counter()
    for s, r in per.items():
        for k, v in r.items():
            if k == "unreadable_by_label":
                ul.update(v)
            else:
                t[k] += v
                if v:
                    nz[k] += 1
    print(p, dict(sorted(t.items())))
    print("  chorales with nonzero:", dict(sorted(nz.items())))
    print("  unreadable by label:", ul.most_common())
    print("  left out:", len(d["left_out"][p]), sum(d["left_out"][p].values()),
          " no annotation:", len(d["no_annotation"][p]), sum(d["no_annotation"][p].values()))
d1 = d["d1"]
print("d1 stems", len(d1), "sentinel fired:", [s for s, r in d1.items() if r["c_sentinel_fired"]])
print("first key None:", [s for s, r in d1.items() if r["first_key_token"] is None])
print("global == longest local:", sum(1 for r in d1.values() if r["global_eq_longest_local"]),
      "of", len(d1))
print("global != longest local:", sorted(s for s, r in d1.items() if not r["global_eq_longest_local"]))
