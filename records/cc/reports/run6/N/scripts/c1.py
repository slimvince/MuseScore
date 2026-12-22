"""c1.py <main_tree> <per_chorale.json> <out_json> — C1 on the chorales (baroque preset, the 316 graded
chorales): each side tool's region-count value beside the duration value (a8's union-of-boundaries grid)
on the same chorales, with paired intervals (boot.paired; chorales resampled).

Region-count values, each by the side tool's own functions (piece N's landing copies):
  compare_rn default report     score_regions: root_agree / root_aligned; (exact+partial) / matched
  compare_analyses direct       compare_ours_vs_dcml_direct + its summarize rule: agree / aligned;
                                rn_agree / rn_scoreable
  compare_analyses anchored     compare_dcml_anchored + its summarize rule: agree / scoreable;
                                rn_agree / rn_scoreable
  oracle_root_metric event rule one event per label onset, our region by its region_at: ours == GT root
                                over events whose GT root resolves (its three-way tiers are music21-
                                filtered and are not this value)
"""
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from grader_env import load  # noqa: E402
import boot  # noqa: E402

main_tree, per_json, out_json = sys.argv[1:4]
a8, crn, cmp, cbf, dcml = load(main_tree)
import oracle_root_metric as orm  # noqa: E402  (scratchpad/N/grader copy)
assert Path(orm.__file__).resolve().parent == (HERE.parent / "grader").resolve()
per = json.load(open(per_json, encoding="utf-8"))["presets"]["baroque"]
corpus = Path(main_tree) / "tools" / "corpus" / "baroque"
WIR = str(a8.WIR_DIR)

pc = {}
for stem in sorted(per):
    _, ours = cmp.load_analysis(corpus / f"{stem}.ours.json")
    wir = dcml.load_wir_regions(WIR, stem, score_root=str(corpus.parent))
    c = Counter({k: v for k, v in per[stem].items() if isinstance(v, int)})
    st = crn.score_regions(ours, wir)
    c["crn_root_agree"] += st.root_agree; c["crn_root_aligned"] += st.root_aligned
    c["crn_rn_agree"] += st.exact + st.partial; c["crn_matched"] += st.matched
    c["crn_regions"] += len(ours)
    dres = cmp.compare_ours_vs_dcml_direct(ours, wir)
    ds = cmp.dcml_direct_summarize(dres)
    for k in ("aligned", "agree", "unaligned", "rn_scoreable", "rn_agree", "total"):
        c["dir_" + k] += ds[k]
    ares = cmp.compare_dcml_anchored(ours, wir)
    an = cmp.dcml_anchored_summarize(ares)
    for k in ("scoreable", "agree", "no_ours_coverage", "rn_scoreable", "rn_agree", "total_dcml"):
        c["anc_" + k] += an[k]
    spans = cmp._dcml_time_spans(ours, wir)
    for dr, (s, e) in zip(wir, spans):
        if s < 0 or e <= s or dr.root_pc is None:
            continue
        r = orm.region_at(ours, s)
        c["orm_events"] += 1
        if r is not None and cmp.roots_agree(r.root_pc, dr.root_pc):
            c["orm_agree"] += 1
    pc[stem] = c


def P(n, d):
    return 100.0 * n / d if d else 0.0


dur_root = lambda t: P(t["root_agree"], t["scored"])
dur_rn = lambda t: P(t["rn_agree"], t["scored"])
figs = [
    ("compare_rn default report: root (region pairs) vs duration", dur_root,
     lambda t: P(t["crn_root_agree"], t["crn_root_aligned"])),
    ("compare_rn default report: RN exact+partial (region pairs) vs duration", dur_rn,
     lambda t: P(t["crn_rn_agree"], t["crn_matched"])),
    ("compare_analyses direct: root (regions, 0.5 overlap) vs duration", dur_root,
     lambda t: P(t["dir_agree"], t["dir_aligned"])),
    ("compare_analyses direct: RN degree base (regions) vs duration RN", dur_rn,
     lambda t: P(t["dir_rn_agree"], t["dir_rn_scoreable"])),
    ("compare_analyses anchored: root (one per label) vs duration", dur_root,
     lambda t: P(t["anc_agree"], t["anc_scoreable"])),
    ("compare_analyses anchored: RN degree base (one per label) vs duration RN", dur_rn,
     lambda t: P(t["anc_rn_agree"], t["anc_rn_scoreable"])),
    ("oracle_root_metric event rule: root at label onsets vs duration", dur_root,
     lambda t: P(t["orm_agree"], t["orm_events"])),
]
res = boot.paired(sorted(pc), pc, pc, figs)
tot = Counter()
for c in pc.values():
    tot.update(c)
counts = {k: tot[k] for k in sorted(tot) if k.startswith(("crn_", "dir_", "anc_", "orm_"))}
Path(out_json).write_text(json.dumps({"method": "boot.paired: percentile, 2,000 draws, chorales "
                                      "resampled, seed 20261222, paired; 'today' = a8 duration value, "
                                      "'alternative' column = the side tool's region-count value",
                                      "presets": {"baroque": {"chorales": len(pc), "figures": res,
                                                              "chorales_with_cause": {},
                                                              "left_out_stems": {"count": 0, "dur": 0},
                                                              "no_annotation_stems": {"count": 0, "dur": 0}}},
                                      "counts": counts}, indent=1), encoding="utf-8")
print(json.dumps(counts))
