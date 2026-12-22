"""d3_detect.py <per_chorale.json> <d3_decisions_src_dir_P> <out_json> — D3's detectable change.

The question as the brief writes it: the smallest class-(b) duration d, added at random over n randomly
drawn chorales (n = 10, 40, 160), whose 95 % paired interval excludes zero in at least 80 % of 500
draws, with the chorale and with the work (the BWV number's integer part) as the resampling unit.

Procedure (per unit, per n, per d), 500 trials; in each trial:
  * n chorales drawn without replacement from the 316 graded chorales (the session's start a8);
  * d ticks split among them by a uniform multinomial (whole ticks; a chorale may receive none);
  * the paired difference of the class-(b) total (version 2 minus version 1) is resampled 2,000 times
    by the interval method's resampling (units drawn with replacement, multinomial counts); the
    per-chorale base cancels in a paired difference of a sum, so only the added amounts (and, in
    variant B, the background) enter;
  * the interval is the method's percentile (lower = sorted[int(0.025*1999)], upper =
    sorted[round(0.975*1999)]); "excludes zero" here means lower > 0 (an increase seen).
The resampling count matrices come from numpy's Generator(PCG64, seed 20261222) and are shared across
d and n within a trial (common random numbers); run 4's Python random stream is not reused, the method's
form is (percentile, 2,000 draws, units resampled with replacement, paired).

Variant A (as written): nothing but the added d.
Variant B (added, labeled; not in the brief): a realistic background of per-chorale moves in both
directions — the OI-178 adoption's per-chorale class-(b) changes (baroque, from the run lists,
d3_decisions' source), restricted to the 316 chorales graded today and recentred to a zero total — with d
added on top.
"""
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import boot  # noqa: E402

per_json, main_tree, out_json = sys.argv[1:4]
per = json.load(open(per_json, encoding="utf-8"))["presets"]["baroque"]
stems = sorted(per)
U = len(stems)
works = sorted({boot.work_of(s) for s in stems})
widx = {w: i for i, w in enumerate(works)}
s2w = np.array([widx[boot.work_of(s)] for s in stems])

# background for variant B: OI-178 per-chorale class-(b) change, baroque, from the run lists
RUNRE = re.compile(r'^(\S+)@(\d+)\s+\[(\d+),(\d+)\)\s+dur=\s*(\d+)\s+our=.*\((-?\d+)\)\s+->\s+dcml_root=(-?\d+)\s+cls=([ab])')


def cls_b_by_stem(path):
    out = defaultdict(int)
    for i, ln in enumerate(Path(path).read_text(encoding="utf-8").splitlines()):
        if i < 2 or not ln.strip():
            continue
        m = RUNRE.match(ln)
        if not m:
            raise SystemExit(f"unparsed run line: {ln!r}")
        if m.group(8) == "b":
            out[m.group(1)] += int(m.group(5))
    return out


rs = Path(main_tree) / "tools" / "robust_stop"
pre = cls_b_by_stem(rs / "snapshot_2026-07-26_pre_oi178_adoption" / "baroque_variant_b_root_fail_runs.txt")
post = cls_b_by_stem(rs / "snapshot_2026-12-22_pre_oi390_wir_alignment" / "baroque_variant_b_root_fail_runs.txt")
bg = np.array([post.get(s, 0) - pre.get(s, 0) for s in stems], dtype=float)
bg_raw_total = float(bg.sum())
bg = bg - bg.mean()
bg_sd = float(bg.std())

LO = int(0.025 * (2000 - 1))
HI = int(round(0.975 * (2000 - 1)))
TRIALS, DRAWS = 500, 2000
NS = (10, 40, 160)
GRID_A = [1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 16, 20, 40, 160, 480, 4800, 48000]
GRID_B = [0, 4800, 9600, 19200, 28800, 38400, 48000, 72000, 96000, 144000, 192000, 288000, 384000, 480000,
          720000]
rng = np.random.Generator(np.random.PCG64(20261222))
hits = {(u, v, n, d): 0 for u in ("chorale", "work") for v, G in (("A", GRID_A), ("B", GRID_B))
        for n in NS for d in G}
for t in range(TRIALS):
    Mc = rng.multinomial(U, np.full(U, 1.0 / U), size=DRAWS)            # chorale resampling counts
    Mw = rng.multinomial(len(works), np.full(len(works), 1.0 / len(works)), size=DRAWS)
    for n in NS:
        aff = rng.choice(U, size=n, replace=False)
        for v, G in (("A", GRID_A), ("B", GRID_B)):
            for d in G:
                add = np.zeros(U)
                if d:
                    add[aff] = rng.multinomial(d, np.full(n, 1.0 / n))
                delta = add + (bg if v == "B" else 0.0)
                dw = np.bincount(s2w, weights=delta, minlength=len(works))
                for u, M, dd in (("chorale", Mc, delta), ("work", Mw, dw)):
                    tot = np.sort(M @ dd)
                    if tot[LO] > 0:
                        hits[(u, v, n, d)] += 1
res = {"units": {"chorales": U, "works": len(works)}, "trials": TRIALS, "draws": DRAWS,
       "class_b_today": sum(per[s].get("cls_b", 0) for s in stems),
       "background_B": {"source": "OI-178 adoption per-chorale class-(b) change, baroque, run lists",
                        "raw_total_on_316": bg_raw_total, "sd_after_recentring": bg_sd},
       "curves": {}, "smallest_d_80pct": {}}
for (u, v, n, d), h in hits.items():
    res["curves"].setdefault(f"{v}|{u}|n={n}", {})[d] = h / TRIALS
for key, curve in res["curves"].items():
    ok = [d for d, p in sorted(curve.items()) if p >= 0.8]
    res["smallest_d_80pct"][key] = ok[0] if ok else None
Path(out_json).write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps(res["smallest_d_80pct"], indent=1))
