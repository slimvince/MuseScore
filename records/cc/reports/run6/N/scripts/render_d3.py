"""render_d3.py <d3_decisions.json> <out.md> — Markdown of D3's checks and decisions (no hand-typed numbers)."""
import json, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
L = ["### Checks", "", "| side / preset | class (b) from runs | summary | class (a) from runs | summary | "
     "equal | units | units from | wir_covered | failing stems outside units |", "|---|---|---|---|---|---|---|---|---|---|"]
for k, c in d["checks"].items():
    if k.startswith("start_a8"):
        continue
    L.append(f"| {k} | {c['class_b_from_runs']:,} | {c['summary_b_cls_b_dur']:,} | {c['class_a_from_runs']:,} | "
             f"{c['summary_b_cls_a_dur']:,} | {c['runs_sum_equals_summary']} | {c['units']} | {c['units_from']} | "
             f"{c['summary_wir_covered']} | {len(c['failing_stems_outside_units'])} |")
L += ["", "Start a8, per chorale, class split from cells vs from runs: "
      + json.dumps(d["checks"]["start_a8_cells_vs_runs_per_chorale"]), ""]


def r(x, signed=False):
    return f"{x:+,}" if signed else f"{x:,}"


L += ["### Decisions", "", "| change / preset | class (b) before → after | change [95 % paired, chorales] | "
      "[95 % paired, works] | class (a) change [chorales] | chorales moved | (c) today | (b) | (a) by chorale | (a) by work |",
      "|---|---|---|---|---|---|---|---|---|---|"]
for k, p in d["pairs"].items():
    cb = p["by_chorale"]["class-(b) root-disagree dur"]; ca = p["by_chorale"]["class-(a) root-disagree dur"]
    wb = p["by_work"]["class-(b) root-disagree dur"]
    L.append(f"| {k} | {r(cb['before'])} → {r(cb['after'])} | {r(cb['delta'], 1)} [{r(cb['ci_delta'][0], 1)}, "
             f"{r(cb['ci_delta'][1], 1)}] | [{r(wb['ci_delta'][0], 1)}, {r(wb['ci_delta'][1], 1)}] | "
             f"{r(ca['delta'], 1)} [{r(ca['ci_delta'][0], 1)}, {r(ca['ci_delta'][1], 1)}] | "
             f"{p['chorales_whose_class_b_moved']} of {p['units_chorales']} ({p['units_works']} works) | "
             f"{p['decision_c_today']} | {p['decision_b']} | {p['decision_a_chorale']} | {p['decision_a_work']} |")
open(sys.argv[2], "w", encoding="utf-8").write("\n".join(L) + "\n")
print("ok")
