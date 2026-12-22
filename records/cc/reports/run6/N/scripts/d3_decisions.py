"""d3_decisions.py <main_tree> <start_a8_dir> <out_json> — D3's decisions.

For each pair of a8 outputs (run 4's P -> W, W -> WT, P -> WT; the OI-178 adoption: the outgoing
reference snapshot_2026-07-26_pre_oi178_adoption -> the reference that replaced it,
snapshot_2026-12-22_pre_oi390_wir_alignment), per preset:
  * each chorale's class-(b) and class-(a) root-disagree duration, summed from the variant-(b) run list
    (robust_stop_diff.parse_runs, the landing's copy), checked against the summary's b_cls_b_dur /
    b_cls_a_dur; the per-run class is the run's first cell's (a8's merge_runs), so the per-chorale
    split is checked on the session's start a8 against its cell list;
  * the graded chorales (the pairing units): the summary's wir_score_sha256_by_stem where it has one,
    else every stem of the corpus with a When in Rome file and not on the summary's left-out list,
    checked against the summary's wir_covered;
  * paired intervals of the change (boot.paired, chorales; and the same resampling by work);
  * the decision under (c) today's rule, (b) today's rule with the paired interval, (a) the
    specification's rule (M-S18 (c), M-S21).
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from grader_env import load  # noqa: E402
import boot  # noqa: E402

main_tree, start_dir, out_json = sys.argv[1:4]
a8, crn, cmp, cbf, dcml = load(main_tree)
import robust_stop_diff as rsd  # noqa: E402  (scratchpad/N/grader copy)
assert Path(rsd.__file__).resolve().parent == (HERE.parent / "grader").resolve()
MAIN = Path(main_tree)
RUN4 = MAIN / "records" / "cc" / "reports" / "run4_wir"
RS = MAIN / "tools" / "robust_stop"
CORPUS = MAIN / "tools" / "corpus" / "baroque"
WIR = str(a8.WIR_DIR)
all_wir_stems = sorted(p.name[:-len(".ours.json")] for p in CORPUS.glob("*.ours.json")
                       if dcml.find_wir_file(WIR, p.name[:-len(".ours.json")]))

DIRS = {
    "run4_P": RUN4 / "a8_P", "run4_W": RUN4 / "a8_W", "run4_WT": RUN4 / "a8_WT",
    "pre_OI178": RS / "snapshot_2026-07-26_pre_oi178_adoption",
    "OI178_ref": RS / "snapshot_2026-12-22_pre_oi390_wir_alignment",
}
PAIRS = [("run4 W (placement repair)", "run4_P", "run4_W", "decrease",
          "prediction_W.md: hard-stop 1,817,280 -> 1,049,640"),
         ("run4 T on top of W (bwv226.2 transposition)", "run4_W", "run4_WT", "decrease",
          "prediction_W.md: root +0.4 to +0.5 points with T on top, bwv226.2 alone moving"),
         ("run4 W and T together", "run4_P", "run4_WT", "decrease", "the two above"),
         ("OI-178 adoption", "pre_OI178", "OI178_ref", "decrease",
          "adoption_record.json predictions_vs_measured.class_b_duration: NET DECREASE every preset, 10-30% smaller")]


def per_chorale(dirpath, preset):
    runs = rsd.parse_runs(dirpath / f"{preset}_variant_b_root_fail_runs.txt")
    pc = defaultdict(Counter)
    for (stem, start, orr, dr), (dur, cls) in runs.items():
        pc[stem]["cls_" + cls] += dur
        pc[stem]["runs"] += 1
    return pc


def graded_units(summary, preset):
    cov = summary[preset]["coverage"]
    if "wir_score_sha256_by_stem" in cov:
        units = sorted(cov["wir_score_sha256_by_stem"])
        how = "summary wir_score_sha256_by_stem"
    else:
        lo = set(cov.get("wir_left_out_stems", []))
        units = [s for s in all_wir_stems if s not in lo]
        how = "corpus stems with a When in Rome file (no stem list in this summary)"
    return units, how, cov["wir_covered"]


res = {"dirs": {k: str(v) for k, v in DIRS.items()}, "checks": {}, "pairs": {}}
data = {}
for name, dp in DIRS.items():
    S = json.loads((dp / "summary.json").read_text(encoding="utf-8"))
    for preset in ("baroque", "jazz", "default"):
        pc = per_chorale(dp, preset)
        units, how, covered = graded_units(S, preset)
        tb = sum(c["cls_b"] for c in pc.values()); ta = sum(c["cls_a"] for c in pc.values())
        agg = S[preset]["agg"]
        stray = sorted(set(pc) - set(units))
        res["checks"][f"{name}/{preset}"] = {
            "class_b_from_runs": tb, "summary_b_cls_b_dur": agg["b_cls_b_dur"],
            "class_a_from_runs": ta, "summary_b_cls_a_dur": agg["b_cls_a_dur"],
            "runs_sum_equals_summary": (tb == agg["b_cls_b_dur"] and ta == agg["b_cls_a_dur"]),
            "units": len(units), "units_from": how, "summary_wir_covered": covered,
            "units_equal_wir_covered": len(units) == covered, "failing_stems_outside_units": stray}
        data[(name, preset)] = (pc, units)

# homogeneity of a run's class on the start a8 (cells vs runs, per chorale)
cells_re = re.compile(r'^(\S+)@(\d+)\s+\[(\d+),(\d+)\) w=\s*(\d+).* cls=([ab]) ')
hom = {}
for preset in ("baroque", "jazz", "default"):
    byc = defaultdict(Counter)
    for ln in (Path(start_dir) / f"{preset}_variant_b_root_fail_cells.txt").read_text(encoding="utf-8").splitlines()[2:]:
        m = cells_re.match(ln)
        if m:
            byc[m.group(1)]["cls_" + m.group(6)] += int(m.group(5))
    byr = per_chorale(Path(start_dir), preset)
    diff = sorted(s for s in set(byc) | set(byr)
                  if (byc[s]["cls_a"], byc[s]["cls_b"]) != (byr[s]["cls_a"], byr[s]["cls_b"]))
    hom[preset] = {"chorales_differing": len(diff), "examples": diff[:10],
                   "moved_b_to_a_or_back_ticks": sum(abs(byc[s]["cls_b"] - byr[s]["cls_b"]) for s in diff)}
res["checks"]["start_a8_cells_vs_runs_per_chorale"] = hom

for label, b, a, declared, source in PAIRS:
    for preset in ("baroque", "jazz", "default"):
        pcb, ub = data[(b, preset)]
        pca, ua = data[(a, preset)]
        units = sorted(set(ub) | set(ua))
        figs = [("class-(b) root-disagree dur", lambda t: t["cls_b"], lambda t: t["cls_b"]),
                ("class-(a) root-disagree dur", lambda t: t["cls_a"], lambda t: t["cls_a"]),
                ("root-failing runs (variant b)", lambda t: t["runs"], lambda t: t["runs"])]
        r_ch = boot.paired(units, pcb, pca, figs)
        wb, wa = boot.group({u: pcb.get(u, Counter()) for u in units}, boot.work_of), \
                 boot.group({u: pca.get(u, Counter()) for u in units}, boot.work_of)
        works = sorted(set(wb) | set(wa))
        r_wk = boot.paired(works, wb, wa, figs)
        cb = r_ch["class-(b) root-disagree dur"]; ca = r_ch["class-(a) root-disagree dur"]
        moved = sorted(u for u in units if pcb.get(u, Counter())["cls_b"] != pca.get(u, Counter())["cls_b"])
        dec_c = "PASS" if cb["after"] <= cb["before"] else "FAIL"
        flag = ca["after"] - ca["before"] > rsd.CLASS_A_INVESTIGATE_TICKS

        def verdict(ci, delta):
            if ci[0] > 0:
                return "increase (interval excludes zero)"
            if ci[1] < 0:
                return "decrease (interval excludes zero)"
            return "no finding (interval includes zero)"
        v_b_ch = verdict(cb["ci_delta"], cb["delta"])
        v_b_wk = verdict(r_wk["class-(b) root-disagree dur"]["ci_delta"], cb["delta"])
        v_a_ch = verdict(ca["ci_delta"], ca["delta"])
        v_a_wk = verdict(r_wk["class-(a) root-disagree dur"]["ci_delta"], ca["delta"])
        res["pairs"][f"{label} | {preset}"] = {
            "before": b, "after": a, "declared_direction": declared, "declared_source": source,
            "units_chorales": len(units), "units_works": len(works),
            "chorales_whose_class_b_moved": len(moved), "moved_examples": moved[:12],
            "by_chorale": r_ch, "by_work": r_wk,
            "decision_c_today": dec_c + ("; class-(a) INVESTIGATE flag" if flag else "; no class-(a) flag"),
            "decision_b": dec_c + ("; class-(a) INVESTIGATE flag" if flag else "; no class-(a) flag")
                          + f"; published beside: class-(b) change {cb['delta']:+,} "
                            f"[{cb['ci_delta'][0]:+,}, {cb['ci_delta'][1]:+,}] (chorales)",
            "decision_a_chorale": f"class-(b): {v_b_ch}; declared {declared} -> "
                                  + ("counts, in the declared direction" if v_b_ch.startswith(declared)
                                     else ("against the declared direction (a finding)"
                                           if "excludes" in v_b_ch else "does not count"))
                                  + f"; class-(a): {v_a_ch}",
            "decision_a_work": f"class-(b): {v_b_wk}; class-(a): {v_a_wk}",
        }
Path(out_json).write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
print("ok")
