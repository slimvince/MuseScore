"""Generate the report's §3.3 tables from the span study's tables.json (no hand transcription, #17f).
usage: gen_s33.py <tables.json> > out.md"""
import json
import sys

t = json.load(open(sys.argv[1], encoding="utf-8"))
P = ("i", "ii", "iii")


def pct(v):
    if v is None:
        return "—"
    p, lo, hi = v
    if p is None:
        return "—"
    s = f"{100 * p:.1f} %"
    if lo is not None:
        s += f" [{100 * lo:.1f}, {100 * hi:.1f}]"
    return s


def num(v):
    p, lo, hi = v
    return f"{p} [{lo}, {hi}]"


def row(label, f):
    return f"| {label} | " + " | ".join(f(t[p]) for p in P) + " |"


L = ["| | (i) chorales | (ii) DCML | (iii) large scores |", "|---|---|---|---|"]
L.append(row("selections analyzed (first step)", lambda f: f"{f['selections (first step)']:,}"))
L.append(row("converged under stop test A", lambda f: pct(f["converged under A"])))
L.append(row("of those, B would have gone on (A stopped too early)",
             lambda f: pct(f["premature A stops (of those converged)"])))
L.append(row("extent at A, measures each side: median / 90th pct. / max",
             lambda f: " / ".join(num(f[k]) for k in ("extent at A, median (measures each side)",
                                                      "extent at A, 90th percentile", "extent at A, maximum"))))
L.append(row("grew to the whole score", lambda f: pct(f["grew to the whole score"])))
L.append(row("truncated by a cap (of selections analyzed)", lambda f: pct(f["truncated by a cap"])))
for k, lab in (("tonic", "tonic"), ("mode", "mode"), ("chord", "chord"), ("all three", "**all three**")):
    L.append(row(f"converged reading = whole-score reading, by duration: {lab}",
                 lambda f, k=k: pct(f[f"converged = whole, {k} (duration)"])))
L.append(row("selections whose whole-score reading is empty (left out of the four rows above)",
             lambda f: f"{f['selections whose whole-score reading is empty, count']:,} "
                       f"({pct(f['selections whose whole-score reading is empty (left out of the agreement figures)'])})"))
L.append(row("of those, the grown reading gives an answer",
             lambda f: pct(f["answer where the whole score has none"]) if "answer where the whole score has none" in f else "—"))
L.append(row("key signature changes inside the growth range", lambda f: pct(f["key signature change in range"])))
L.append(row("second-step check: same converged reading at step 2n",
             lambda f: f"{pct(f['second step: same converged reading'])} ({f['second step: pairs']:,} pairs)"))
for k in ("0", "1", "2", "3", "4", "5"):
    L.append(row(f"empty decodes at growth step k = {k}", lambda f, k=k: pct(f["empty decodes by step k"].get(k))))
print("\n".join(L))
print()
H = ["| | grown reading | whole-score reading |", "|---|---|---|"]
for pop, src in (("i", "When in Rome, a8's grading restricted to the selection"), ("ii", "DCML, through the adapter")):
    f = t[pop]
    for key, lab in (("root agree", "root"), ("RN agree", "Roman numeral"), ("key agree, local", "key, local")):
        H.append(f"| ({pop}) {lab} ({src}) | {pct(f[f'human: {key} (conv)'])} | {pct(f[f'human: {key} (whole)'])} |")
print("\n".join(H))
