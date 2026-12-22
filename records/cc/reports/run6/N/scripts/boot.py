"""boot.py — the interval method of run 4 (wir_placement_check.bootstrap at the landing): percentile,
resampling units with replacement by `n` calls of rng.randrange(n) per draw, Random(seed), the lower
bound L[int(0.025*(len-1))] and the upper L[int(round(0.975*(len-1)))]. Generalized only so the
"before" and "after" figures may be different functions of a unit's sums (a convention changes the
formula, not the data); with fb == fa it reproduces wpc.bootstrap exactly (checked by self_check).

paired(units, before, after, figs, seed, draws)
    units: list of unit ids; before/after: {unit: Counter}; figs: [(name, fb, fa)] where fb, fa take
    a Counter of summed sums. Returns {name: {"before": v, "after": v, "delta": v,
    "ci_before": (lo, hi), "ci_after": (lo, hi), "ci_delta": (lo, hi)}}.
"""
import random
from collections import Counter, defaultdict

SEED = 20261222
DRAWS = 2000


def _pctl(L):
    L = sorted(L)
    return (L[int(0.025 * (len(L) - 1))], L[int(round(0.975 * (len(L) - 1)))])


def paired(units, before, after, figs, seed=SEED, draws=DRAWS):
    keys = sorted(set().union(*[set(before.get(u, {})) for u in units],
                              *[set(after.get(u, {})) for u in units]))
    vb = [[(before.get(u) or {}).get(k, 0) for k in keys] for u in units]
    va = [[(after.get(u) or {}).get(k, 0) for k in keys] for u in units]
    tb_full = Counter(dict(zip(keys, [sum(v[i] for v in vb) for i in range(len(keys))])))
    ta_full = Counter(dict(zip(keys, [sum(v[i] for v in va) for i in range(len(keys))])))
    rng = random.Random(seed)
    n = len(units)
    samples = defaultdict(lambda: ([], [], []))
    for _ in range(draws):
        mult = [0] * n
        for _k in range(n):
            mult[rng.randrange(n)] += 1
        tb = [0] * len(keys)
        ta = [0] * len(keys)
        for si, m in enumerate(mult):
            if not m:
                continue
            b, a = vb[si], va[si]
            for i in range(len(keys)):
                tb[i] += m * b[i]
                ta[i] += m * a[i]
        cb = Counter(dict(zip(keys, tb)))
        ca = Counter(dict(zip(keys, ta)))
        for name, fb, fa in figs:
            x, y = fb(cb), fa(ca)
            s = samples[name]
            s[0].append(x); s[1].append(y); s[2].append(y - x)
    out = {}
    for name, fb, fa in figs:
        x, y = fb(tb_full), fa(ta_full)
        cb, ca, cd = (_pctl(L) for L in samples[name])
        out[name] = {"before": x, "after": y, "delta": y - x,
                     "ci_before": cb, "ci_after": ca, "ci_delta": cd}
    return out


def group(per, unit_of):
    """Sum per-chorale Counters into per-unit Counters (e.g. by work)."""
    g = defaultdict(Counter)
    for stem, c in per.items():
        g[unit_of(stem)].update(c)
    return dict(g)


def work_of(stem):
    """Work = the BWV number's integer part (bwv248.35-3 -> bwv248; bwv66.6 -> bwv66; bwv277 -> bwv277)."""
    import re
    m = re.match(r'^bwv(\d+)', stem)
    return "bwv" + m.group(1) if m else stem


def self_check(per_before, per_after, stems, wpc_module):
    """Reproduce wpc.bootstrap on two figures with fb == fa; raise on any difference."""
    def pct(n, d):
        return wpc_module.pct(n, d)
    defs = [("root agreement %", lambda t: pct(t["root_agree"], t["scored"])),
            ("hard-stop", lambda t: t["cls_b"])]
    ref = wpc_module.bootstrap(per_before, per_after, stems, defs, SEED, DRAWS)
    mine = paired(stems, per_before, per_after, [(n, f, f) for n, f in defs])
    for n, _f in defs:
        want = [tuple(x) for x in ref[n]]
        got = [tuple(mine[n]["ci_before"]), tuple(mine[n]["ci_after"]), tuple(mine[n]["ci_delta"])]
        if want != got:
            raise AssertionError(f"boot.paired differs from wpc.bootstrap on {n}: {got} vs {want}")
    return True
