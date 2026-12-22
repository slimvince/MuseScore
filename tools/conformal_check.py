#!/usr/bin/env python3
"""conformal_check.py — Stage-5 Phase 3 Task D: R-11 split-conformal abstention disposition.

MEASUREMENT / VERDICT MATERIAL ONLY. Nothing adopted. On the SAME substrate as Task A's
L3/L4 rows, compares two ways of choosing the ABSTENTION bar (contract U5) at declared
target levels of retained correctness (the share of retained duration that is correct; not a
coverage, which in the measurement design is the share of duration answered, M-S57 (a), M-S17,
and which this tool reports separately as test_retained_frac):

  (a) SPLIT-CONFORMAL: fitting split = calibration set, held-out = test set. Choose the
      smallest confidence threshold whose calibration retained-correctness LOWER bound
      (Hoeffding, delta=0.1) >= target. The threshold is NOT finite-sample-valid (F-7.11-10):
      the bound takes n = the count of retained cells, while the mean it bounds is weighted by
      duration, and it treats the cells of one piece as independent, which M-S18 (a) forbids;
      and the threshold is the first of a scan over every distinct calibration confidence, with
      no allowance for the scan.
  (b) MAP-IMPLIED: abstain when the fitted Class-P map(conf) < target (confidence-below-bar,
      the map's own implied abstention).

Both are confidence thresholds (the map is monotone); the comparison is METHOD-of-choosing.
Deliverable: does conformal add value for the abstention bars (design: "a complement, not
a replacement")? — recorded for the Cowork disposition.

What the values are, and are not (F-7.11-10; M-S18, #24): every test value (retained fraction,
correctness among retained) is a point value with no interval from resampling pieces; the two
methods are compared unpaired and with no interval; meets_target_on_test is a point value compared
with the target. A difference between the two methods is therefore not shown to exceed its
uncertainty. The intervals, the paired comparison and a bound valid for dependent cells are held:
they change what this check produces, which waits for group 3's refit of the maps it reads
(OI-422), and the method is not yet chosen.

Provenance (#16): the result JSON records the run's HEAD and whether the tree was clean, each
carrier's corpus commit, the dump roots read and their fingerprints, and each map's sha256.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import calibration_fit as cf   # reuse the Task-A collectors + splits + the one map evaluator
import stage5_fit_driver as drv   # the Stage-5 run stamp and file fingerprints (#16)

_ROOT = Path(__file__).resolve().parent.parent
CALIB_DIR = _ROOT / "tools" / "calibration_maps"

TARGETS = [0.70, 0.75, 0.80]   # declared target levels of retained correctness (not coverages)
DELTA = 0.10                    # Hoeffding confidence for the conformal lower bound
MAP_TAU_GRID_STEPS = 1000       # map_tau scans c = i / MAP_TAU_GRID_STEPS, i = 0 .. MAP_TAU_GRID_STEPS
REPORT_DECIMALS = 4             # the precision the result rows are rounded to
BANNER_WIDTH = 78               # the width of the printed banner rules


def _map_fn(path):
    return cf.isotonic_map_fn(json.loads(Path(path).read_text(encoding="utf-8")))


def _retained_stats(pairs, tau):
    """pairs: (conf, correct, w). Weighted retained fraction + weighted correctness among
    conf>=tau."""
    w_ret = w_cor = w_tot = 0.0
    for c, y, w in pairs:
        w_tot += w
        if c >= tau:
            w_ret += w
            w_cor += y * w
    frac = (w_ret / w_tot) if w_tot else 0.0
    corr = (w_cor / w_ret) if w_ret else None
    return frac, corr, w_ret


def _hoeffding_lb(emp, n_eff, delta):
    if n_eff <= 0:
        return 0.0
    return emp - math.sqrt(math.log(1.0 / delta) / (2.0 * n_eff))


def conformal_tau(cal_pairs, target, delta):
    """Smallest confidence tau s.t. the calibration retained-correctness Hoeffding lower
    bound >= target. n_eff = retained COUNT (unweighted), although the mean is weighted by w, and
    the cells of one piece are counted as independent (M-S18 (a) forbids it); the scan over every
    distinct confidence
    makes no allowance for picking the first that passes: the bound is not finite-sample-valid
    (F-7.11-10; the module docstring)."""
    confs = sorted(set(round(c, 4) for c, _, _ in cal_pairs))
    best = None
    for tau in confs:
        ret = [(c, y, w) for (c, y, w) in cal_pairs if c >= tau]
        n = len(ret)
        if n == 0:
            continue
        wcor = sum(y * w for _, y, w in ret); wsum = sum(w for _, _, w in ret)
        emp = wcor / wsum if wsum else 0.0
        lb = _hoeffding_lb(emp, n, delta)
        if lb >= target:
            best = tau
            break   # confs ascending; first tau meeting the bound retains the most (no scan allowance)
    return best


def map_tau(mapper, target):
    """Smallest conf where map(conf) >= target (map monotone). Scan a fine grid."""
    for i in range(0, MAP_TAU_GRID_STEPS + 1):
        c = i / float(MAP_TAU_GRID_STEPS)
        if mapper(c) >= target:
            return c
    return None


def run_row(name, carrier, cells, map_path, out):
    fit = cf.split_pairs(cells, "fitting")
    hel = cf.split_pairs(cells, "held_out")
    mapper = _map_fn(map_path)
    rows = []
    for tgt in TARGETS:
        ct = conformal_tau(fit, tgt, DELTA)
        mt = map_tau(mapper, tgt)
        r = {"target": tgt}
        if ct is not None:
            f, c, _ = _retained_stats(hel, ct)
            r["conformal"] = {"tau": ct, "test_retained_frac": round(f, REPORT_DECIMALS),
                              "test_correct_among_retained": (round(c, REPORT_DECIMALS) if c is not None else None),
                              "meets_target_on_test": (c is not None and c >= tgt)}
        else:
            r["conformal"] = {"tau": None, "note": "no calibration threshold meets the Hoeffding bound (target unreachable)"}
        if mt is not None:
            f, c, _ = _retained_stats(hel, mt)
            r["map_implied"] = {"tau": mt, "test_retained_frac": round(f, REPORT_DECIMALS),
                                "test_correct_among_retained": (round(c, REPORT_DECIMALS) if c is not None else None),
                                "meets_target_on_test": (c is not None and c >= tgt)}
        else:
            r["map_implied"] = {"tau": None, "note": "map never reaches target (ceiling below target)"}
        rows.append(r)
        cs = r["conformal"]; ms = r["map_implied"]
        print(f"    target={tgt:.2f}  CONFORMAL tau={cs.get('tau')} ret={cs.get('test_retained_frac')} "
              f"corr={cs.get('test_correct_among_retained')} meets={cs.get('meets_target_on_test')}  |  "
              f"MAP tau={ms.get('tau')} ret={ms.get('test_retained_frac')} corr={ms.get('test_correct_among_retained')} "
              f"meets={ms.get('meets_target_on_test')}")
    out[f"{name}_{carrier}"] = {"rows": rows, "n_cal": len(fit), "n_test": len(hel)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--km-root", default="C:/tmp/c1")
    ap.add_argument("--fs-root", default="C:/tmp/c1")
    ap.add_argument("--out", default="")
    args = ap.parse_args()

    splits = cf._load_splits()
    out = {"targets": TARGETS, "hoeffding_delta": DELTA, "rows": {},
           "provenance": dict(drv.run_stamp(), km_root=str(args.km_root), fs_root=str(args.fs_root),
                              split_registry_sha256=drv.sha256_file(cf.SPLIT_REGISTRY), carriers={})}
    print("=" * BANNER_WIDTH)
    print("conformal_check — Task D: split-conformal vs map-implied abstention (verdict material)")
    print("=" * BANNER_WIDTH)
    for carrier in cf.CARRIERS:
        print(f"\n########## CARRIER = {carrier} ##########")
        km_dir = Path(args.km_root) / f"km_{carrier}"
        fs_dir = Path(args.fs_root) / f"fs_{carrier}"
        l3_map = CALIB_DIR / f"stage5_classP_l3_key_margin_{carrier}.json"
        l4_map = CALIB_DIR / f"stage5_classP_l4_chord_composite_{carrier}.json"
        out["provenance"]["carriers"][carrier] = {
            "corpus_git_hash": cf._corpus_git_hash(carrier),
            "keymargin_dumps_sha256": drv.files_fingerprint(km_dir, "*.keymargin.json"),
            "fullspine_dumps_sha256": drv.files_fingerprint(fs_dir, "*.ours.json"),
            "l3_map_sha256": drv.sha256_file(l3_map),
            "l4_map_sha256": drv.sha256_file(l4_map),
        }
        counts = Counter()
        print("  L3 key margin:")
        l3 = cf.collect_l3(carrier, km_dir, splits, counts=counts)
        run_row("l3_key_margin", carrier, l3, l3_map, out["rows"])
        print("  L4 chord composite:")
        l4 = cf.collect_l4(carrier, fs_dir, splits, counts=counts)
        run_row("l4_chord_composite", carrier, l4, l4_map, out["rows"])
        cf.c1.print_load_counts(f"{carrier} L3/L4 rows", counts)

    if args.out:
        Path(args.out).write_text(json.dumps(out, indent=1), encoding="utf-8")
        print(f"\n[wrote {args.out}]")


if __name__ == "__main__":
    main()
