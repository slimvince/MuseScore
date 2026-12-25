"""Adds to M_click_tables.md what the tables do not hold: O's effect figures, the hand-graded clicks, step 0, the combinations of
two settings, what the budget cut, and the whole-score runs (to whole_score_runs.tsv). Run it after render_md.py."""
import json
from collections import Counter, defaultdict

from common import M, load
from evaluate import evaluate

ROUNDS = 4
SP = M.parent
J = json.loads((M / "tables/M_click_tables.json").read_text(encoding="utf-8"))
o = ["", "# Added by `append.py`", ""]


def pc(v):
    return "none" if not v or v[0] is None else f"{100 * v[0]:.2f} [{100 * v[1]:.2f}, {100 * v[2]:.2f}]"


o += ["## Step 0, and the settings taken two at a time (measured on held code: U-1)", "",
      "| population | clicks | step 0 empty (no reading at the clicked note) | a run stopped by the score time cap |", "|---|---|---|---|"]
for p in ("i", "ii", "iii"):
    D = [c for c in load(M / f"data/{p}.pkl") if c["round"] <= ROUNDS]
    e = sum(1 for c in D if c["runs"]["bar1"]["steps"][0]["empty"])
    bad = [f"{c['piece']} click {c['click']}" for c in D if any(r["ending"] == "capped" for r in c["runs"].values())]
    o.append(f"| ({p}) | {len(D)} | {e}, {100 * e / len(D):.2f} % | {'; '.join(bad) or 'none'} |")

o += ["", "| population | setting (E1, limit 32) | settled | reached both ends | cut off by the limit | root | numeral | local key | agreement with the whole-score reading (not precision) | mean seconds per click under load |",
      "|---|---|---|---|---|---|---|---|---|---|"]
for p in ("i", "ii", "iii"):
    for t in "AB":
        for u in ("1 bar", "2 bars", "1 sounding-set change"):
            c = J[p]["combinations"][f"{t}, {u}, E1, limit 32"]
            s = c["mean seconds per click under load"]
            s = s if isinstance(s, (int, float)) else s[0]
            o.append(f"| ({p}) | {t}, {u} | " + " | ".join(pc(c.get(k)) for k in (
                "settled", "reached both ends", "cut off by the limit", "root, all answered", "numeral, all answered",
                "local key, all answered", "agreement with the whole-score reading (not precision), all three")) + f" | {s:.2f} |")

o += ["", "All 54 combinations with every figure and interval: `M_click_tables.json`.", "",
      "## The hand-graded clicks", "",
      "Drawn with the seed among the answered clicks; graded by hand from the source files' own lines, then compared with the grader. Both agree.", "",
      "- (ii) grieg_lyric_pieces op12n03, click 4, ticks 36960 to 37440 (measure 20, beat 1). `op12n03.harmonies.tsv` line 57: quarterbeats 77 (77 x 480 = 36960), "
      "label `vi7`, global key E, local key I: root C sharp, key E major. Ours: B major, E major chord, IV. By hand: root, numeral and local key disagree, 480 ticks each. Grader: the same.",
      "- (i) bwv245.11, click 7, ticks 16800 to 17280 (measure 9, beat 3). When in Rome, chorale 063, `analysis.txt`: `m9 I6 E: IV6 b3 V6/5 b4 vi6`: root B, key E major. "
      "Ours: A major, B dominant seventh, IV6/5/vi. By hand: root agrees, numeral and local key disagree, 480 ticks each. Grader: the same.", "",
      "## O's effect figures (O's brief item 4), beside M's", "",
      "Copied by this script from `O_effect.md`: run 9's selections of whole bars (not clicks), P's build without O against O's, graders without G-1. "
      "M's clicks all ran on the build with O; M measured no click without O.", ""]
o += [("#" + x if x.startswith("#") else x) for x in (SP / "O/O_effect.md").read_text(encoding="utf-8").splitlines()]

L = [x.split("\t") for x in (M / "queue_log.tsv").read_text(encoding="utf-8").splitlines()]
ref = [x for x in L if x[1] == "ref"]
kinds = Counter((x[0], x[1]) for x in L)
(M / "whole_score_runs.tsv").write_text("population\tpiece\texit\tstart\tend\tseconds\n" + "".join(
    "\t".join([x[2], x[3], x[4], x[5], x[6], x[7]]) + "\n" for x in ref), encoding="utf-8")
by = defaultdict(lambda: [0, 0.0])
for x in ref:
    by[x[2]][0] += 1
    by[x[2]][1] += float(x[7])
o += ["", "## The queue", "", "Jobs by stage and kind: " + ", ".join(f"{a} {b}: {n}" for (a, b), n in sorted(kinds.items())) + ".", "",
      "Whole-score decodes run here: " + ", ".join(f"({p}) {n}, {s / 3600:.2f} process-hours" for p, (n, s) in by.items())
      + " (one by one: `whole_score_runs.tsv`). Reused, not run: `jobs/refs_have.json`; taken as empty from U's log: `jobs/refs_empty.json`.", ""]
f = M / "tables/M_click_tables.md"
t = f.read_text(encoding="utf-8").split("\n# Added by `append.py`")[0].rstrip("\n")
f.write_text(t + "\n" + "\n".join(o), encoding="utf-8")
print("\n".join(o[:34]))
print("\n".join(o[-6:]))
for p in ("ii", "iii"):
    print(p, J[p]["whole_analysis_empty"])
