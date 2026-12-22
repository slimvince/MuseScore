"""analyse_d1_d2.py <per_chorale.json> <out_json> — D1 and D2 figures with paired intervals
(boot.paired: run 4's method, chorales resampled, seed 20261222, 2,000 draws).

Every convention changes a formula over the same per-chorale sums (conventions.py); "today" is the
manifest's arithmetic (robust_stop_restamp.preset_block: every share over scored_dur).
"""
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
import boot          # noqa: E402
import wpc_landing as wpc  # noqa: E402

d = json.load(open(sys.argv[1], encoding="utf-8"))
out_json = sys.argv[2]


def P(n, den):
    return 100.0 * n / den if den else 0.0


def key_den_today(t, col):
    return t["scored"]                       # manifest: agree / scored_dur


def key_den_oi33(t, col):                    # OI-33's prose: keyfail out of the denominator
    return t["scored"] - t[f"key_{col}_fail"]


def key_den_stage5(t, col):                  # stage5_fit_driver: agree / (agree + disagree)
    return t[f"key_{col}_agree"] + t[f"key_{col}_dis"]


def key_den_c3(t, col):                      # C3: keyfail charged = in the denominator as disagreement
    return t[f"key_{col}_agree"] + t[f"key_{col}_dis"] + t[f"key_{col}_fail"] + t[f"key_{col}_gtfail"]


def key_den_c4(t, col):                      # C4: unreadable GT key out of the denominator
    return t["scored"] - t[f"key_{col}_gtfail"]


def key_c4p(t, col):                         # C4' (M-S14 per-axis): root-unreadable labels kept on key
    return P(t[f"key_{col}_agree"] + t[f"u5_key_{col}_agree"],
             t["scored"] - t[f"key_{col}_gtfail"] + t[f"u5_key_{col}_den"] + t["u5_key_fail"])


def key_all(t, col):                         # C3 + C4 together
    return P(t[f"key_{col}_agree"], t[f"key_{col}_agree"] + t[f"key_{col}_dis"] + t[f"key_{col}_fail"])


TODAY = {
    "root %": lambda t: P(t["root_agree"], t["scored"]),
    "RN %": lambda t: P(t["rn_agree"], t["scored"]),
    "key home %": lambda t: P(t["key_home_agree"], key_den_today(t, "home")),
    "key local %": lambda t: P(t["key_local_agree"], key_den_today(t, "local")),
    "class-(b) root-disagree dur": lambda t: t["cls_b"],
    "class-(a) root-disagree dur": lambda t: t["cls_a"],
    "scored dur (root axis)": lambda t: t["scored"],
    "left-out dur (in graded chorales)": lambda t: t["unscored"],
    "declined key dur": lambda t: t["key_home_fail"],
}
C2 = dict(TODAY)
C2.update({
    "root %": lambda t: P(t["root_agree"], t["scored"] + t["u_no_ours"]),
    "RN %": lambda t: P(t["rn_agree"], t["scored"] + t["u_no_ours"]),
    "class-(b) root-disagree dur": lambda t: t["cls_b"] + t["u_no_ours"],
    "scored dur (root axis)": lambda t: t["scored"] + t["u_no_ours"],
    "left-out dur (in graded chorales)": lambda t: t["unscored"] - t["u_no_ours"],
    "declined key dur": lambda t: t["key_home_fail"] + t["u_no_ours"],
})
C3 = dict(TODAY)
C3.update({"key home %": lambda t: P(t["key_home_agree"], key_den_c3(t, "home")),
           "key local %": lambda t: P(t["key_local_agree"], key_den_c3(t, "local"))})
C4 = dict(TODAY)
C4.update({"key home %": lambda t: P(t["key_home_agree"], key_den_c4(t, "home")),
           "key local %": lambda t: P(t["key_local_agree"], key_den_c4(t, "local"))})
C4P = dict(TODAY)
C4P.update({"key home %": lambda t: key_c4p(t, "home"), "key local %": lambda t: key_c4p(t, "local")})
C5 = dict(TODAY)                             # formulas unchanged; adds the by-cause figures below
ALL = dict(C2)
ALL.update({"key home %": lambda t: key_all(t, "home"), "key local %": lambda t: key_all(t, "local")})
OI33 = dict(TODAY)
OI33.update({"key home %": lambda t: P(t["key_home_agree"], key_den_oi33(t, "home")),
             "key local %": lambda t: P(t["key_local_agree"], key_den_oi33(t, "local"))})
STAGE5 = dict(TODAY)
STAGE5.update({"key home %": lambda t: P(t["key_home_agree"], key_den_stage5(t, "home")),
               "key local %": lambda t: P(t["key_local_agree"], key_den_stage5(t, "local"))})
CONVENTIONS = {"C2": C2, "C3": C3, "C4": C4, "C4prime": C4P, "C5": C5, "ALL": ALL,
               "today_OI33_prose": OI33, "today_stage5_formula": STAGE5}
CAUSES = ["u_no_ours", "u_no_ours_gt_unreadable", "u_no_gt_span", "u_neither", "u_gt_root_unreadable"]

result = {"method": "boot.paired: percentile, 2,000 draws, chorales resampled, seed 20261222, paired",
          "presets": {}}
for preset, per in d["presets"].items():
    stems = sorted(per)
    pc = {s: Counter({k: v for k, v in r.items() if isinstance(v, int)}) for s, r in per.items()}
    if preset == "baroque":
        boot.self_check(pc, pc, stems, wpc)
    figs = []
    for cname, conv in CONVENTIONS.items():
        for fname, fa in conv.items():
            figs.append((f"{cname} | {fname}", TODAY[fname], fa))
    for cause in CAUSES:
        figs.append((f"C5 | left out by cause: {cause}", (lambda k: lambda t: t[k])(cause),
                     (lambda k: lambda t: t[k])(cause)))
    # D1 figures
    d1figs = {
        "D1 | key home % (vs the first key token)": lambda t: P(t["key_home_agree"], t["scored"]),
        "D1 | key local %": lambda t: P(t["key_local_agree"], t["scored"]),
        "D1 | variant (a) key-disagree dur (vs home)": lambda t: t["a_key_dis"],
        "D1 | sensitivity: key vs the longest local key %": lambda t: P(t["key_longestlocal_agree"], t["scored"]),
        "D1 | M-S27 (d) constant-key reference % (longest local key held)": lambda t: P(t["longestlocal_const_agree"], t["scored"]),
        "D1 | dur where home GT key != local GT key": lambda t: t["gt_home_ne_local"],
        "D1 | dur where the home and local verdicts differ": lambda t: t["home_local_verdict_differ"],
        "D1 | of which home agrees, local disagrees": lambda t: t["home_agree_local_dis"],
        "D1 | of which home disagrees, local agrees": lambda t: t["home_dis_local_agree"],
    }
    for n, f in d1figs.items():
        figs.append((n, f, f))
    res = boot.paired(stems, pc, pc, figs)
    tot = Counter()
    for c in pc.values():
        tot.update(c)
    result["presets"][preset] = {
        "chorales": len(stems),
        "figures": res,
        "chorales_with_cause": {cause: sum(1 for c in pc.values() if c.get(cause)) for cause in CAUSES},
        "left_out_stems": {"count": len(d["left_out"][preset]), "dur": sum(d["left_out"][preset].values()),
                           "stems": d["left_out"][preset]},
        "no_annotation_stems": {"count": len(d["no_annotation"][preset]),
                                "dur": sum(d["no_annotation"][preset].values()),
                                "stems": d["no_annotation"][preset]},
        "totals": dict(tot),
    }
d1 = d["d1"]
result["d1_facts"] = {
    "graded_chorales": len(d1),
    "c_sentinel_fired": sorted(s for s, r in d1.items() if r["c_sentinel_fired"]),
    "c_sentinel_detail": {s: {k: r[k] for k in ("first_key_token", "parser_global_key")}
                          for s, r in d1.items() if r["c_sentinel_fired"]},
    "first_key_eq_longest_local": sum(1 for r in d1.values() if r["global_eq_longest_local"]),
    "first_key_ne_longest_local_stems": sorted(s for s, r in d1.items() if not r["global_eq_longest_local"]),
}
Path(out_json).write_text(json.dumps(result, indent=1), encoding="utf-8")
print("ok")
