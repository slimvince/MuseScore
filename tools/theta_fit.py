#!/usr/bin/env python3
"""theta_fit.py — Stage-5 Phase 3 Task C: declare the frame contradiction scales +
fit override θ CANDIDATES (RECORDED, NOTHING WIRED).

MEASUREMENT + LEDGER ONLY. No behaviour change. This tool fits candidates POST-HOC from the
dumped fired sites, with its own copy of the bar (bar() below) — it does not re-run or
recompile anything. Since run 7's B5 the override θ (forwardoverride.h baseBar/confidenceScale)
IS exposed to --param-override, by four names that act on the --dump-fullspine dump only
(fineGrainOverrideBaseBar, fineGrainOverrideConfidenceScale for F-B; modulationOverrideBaseBar,
modulationOverrideConfidenceScale for F-A), and --fullspine-fire-trace publishes the engine's
own bar (l5OverrideBar per committed region, overrideBar per modulation); this tool uses
neither yet (OPEN_ITEMS.md OI-424). The frames are dormant-chain sites; adoption rides the
engage arc (design §4.5.2 / O-13).

Deliverables (design §4.5.2 / contract §7 D-FS):
  1. Re-confirm the F-A (cadentialWeight) and F-B (bestPlaus-committedPlaus) contradiction
     ranges on the CURRENT corpus; declare a monotone [0,1] squash per R5.
  2. Fit θ candidates that maximize corrections-minus-harm on the fitting split, and report
     the chosen candidate's counts on the held-out split beside them.

No acceptance test is computed here. The corrections-per-fire ratio of the current constants
(the E0 968-fires/45-corrections measure), named here before as an acceptance reference, is
withdrawn: a stricter bar raises that ratio by firing on fewer sites whatever its net effect
(one correct fire gives 1.0), so it can be met by declining rather than by being right. What
a candidate is accepted on is decided at the engage arc, not by this tool.

Every count is published pooled over a carrier's pieces and, beside it, per piece (the pooled
count divided by the number of pieces graded in that split; M-S12's form for a count).

The one-sided limitation (RECORDED): the dump emits S_contra ONLY at sites that fired at
the CURRENT bar (S > 1.0 + 1.0*C). So candidates can be explored only in the STRICTER-bar
direction (raising the bar drops current fires — measurable); a LOOSER bar would create
unseen fires (not measurable from the dump this tool reads; measurable by a re-run of
--dump-fullspine with θ moved through the --param-override names above, which this tool does
not do: an additive engage-arc step, deferred, OI-424). This is a limit of what the dump can
measure, not a finding about the other direction: that the current override is net-harmful
does not show that no lower bar, or a bar lower at some C and higher at others, does better.
That premise is unchecked (#18), and those bars are unexplored.

The proxy of the F-B outcome (RECORDED): each fire is graded on the region where it fired
(l5OverrodeCommit). A fire also rewrites the progression and re-resolves the abstained
slices after it (functionresolver.cpp), and those changed readings carry l5OverrodeCommit
false, so they are counted nowhere here: the fired region's outcome stands for the
override's whole effect. Since run 7's B5 the dump marks them when --fullspine-fire-trace is
given: per region l5ReresolvedAfterFire (an abstained slice after a fire), l5ChangedByFire, and
the reading without any fire (l5NoOverrideRootPitchClass, l5NoOverrideQuality,
l5NoOverrideOpenMark), with the counts reresolvedAfterFireUnits and changedByFireUnits. This
tool does not read them yet (OI-424), so it still does not check that proxy.

Inputs: every fullspine dump is checked to be of the carrier's preset and of the fullspine
analysis path (c1_reliability.check_dump); the F-B and F-A populations are drawn from ONE
per-piece loader (one rule, one piece set); files that fail to load are counted and printed,
and the registry's pieces with no dump are counted and printed.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import compare_analyses as cmp
import compare_rn as C
import dcml_parser as dcml
import a8_rebaseline_measure as a8
import c1_reliability as c1      # the dump check and the declared cadence squash constant
import calibration_fit as cf     # the one evaluator of a committed isotonic map (#6)

_ROOT = Path(__file__).resolve().parent.parent
WIR_BASE = a8.WIR_DIR   # tools/dcml/when_in_rome (the WiR corpus root find_wir_file expects)
SPLIT_REGISTRY = _ROOT / "tools" / "stage5_split_registry.json"
CALIB_DIR = _ROOT / "tools" / "calibration_maps"

_SYM_QUALITIES = {"Diminished", "Augmented", "HalfDiminished"}
_SYM_AMBIG = {"SymmetricRotation", "ShareTone", "RelativePair"}

# Declared squash constants (R5; precision-phase). s(x)=x/(x+k), monotone [0,inf)->[0,1).
SQUASH_K_FB = 2.0   # F-B bestPlaus-committedPlaus: median 2.0 (the minimal contradiction unit)
# F-A cadentialWeight: ~ the single-authentic-cadence unit, the one declared value C1 holds
# (c1_reliability.SQUASH_K_CADENCE), read by reference so the two cannot part.
SQUASH_K_FA = c1.SQUASH_K_CADENCE

# Current override bar (forwardoverride.h defaults): S > baseBar + confidenceScale*C
CUR_BASE = 1.0
CUR_CONF = 1.0


def _load_splits():
    reg = json.loads(SPLIT_REGISTRY.read_text(encoding="utf-8"))
    return {stem: v["split"] for stem, v in reg["scores"].items()}


def _load_l4_map(carrier):
    p = CALIB_DIR / f"stage5_classP_l4_chord_composite_{carrier}.json"
    if not p.exists():
        return None
    art = json.loads(p.read_text(encoding="utf-8"))
    if art.get("map_type") != "isotonic":
        return None
    return cf.isotonic_map_fn(art)


def load_pieces(carrier, fs_dir, splits, counts=None):
    """THE per-piece loader of both collectors (one rule, one piece set for F-B and F-A; #6).
    A piece is kept when it is in the split registry, its fullspine dump loads (and is of the
    carrier's preset and the fullspine path: c1_reliability.check_dump), it has a When in Rome
    file that loads, both region lists are non-empty, and both the region alignment (F-B's) and
    the When in Rome time spans (F-A's) can be formed. Returns a list of dicts (stem, split,
    data, ours_regions, wir_regions, matches, spans); every file that fails to load and every
    piece whose alignment fails is counted in `counts`, never dropped silently."""
    counts = counts if counts is not None else Counter()
    pieces = []
    for p in sorted(Path(fs_dir).glob("*.ours.json")):
        stem = p.name.replace(".ours.json", "")
        if stem == "corpus_manifest":
            continue
        split = splits.get(stem)
        if split is None:
            continue
        try:
            data, ours_regions = cmp.load_analysis(p)
        except Exception:
            counts["dump_unreadable"] += 1
            continue
        c1.check_dump(data, p, carrier, c1.FS_ANALYSIS_PATH)
        wir_path = dcml.find_wir_file(str(WIR_BASE), stem)
        if not wir_path:
            continue
        try:
            # #23 declared temporary break (ruled 2026-12-22, 06:29, Q4 (b)): this file's committed outputs were made with the old When in Rome placement; do not re-derive them from this code; they are re-derived at the reader unification (group 3, ruled 2026-12-22, 00:33).
            wir_regions = dcml.load_wir_regions(str(WIR_BASE), stem)
        except Exception:
            counts["wir_unreadable"] += 1
            continue
        if not ours_regions or not wir_regions:
            continue
        try:
            matches = cmp.align_dcml_regions(ours_regions, wir_regions, mode=cmp.DEFAULT_DCML_MATCH_MODE)
            spans = cmp._dcml_time_spans(ours_regions, wir_regions)   # (start,end) per WiR region
        except Exception:
            counts["alignment_failed"] += 1
            continue
        pieces.append({"stem": stem, "split": split, "data": data, "ours_regions": ours_regions,
                       "wir_regions": wir_regions, "matches": matches, "spans": spans})
    return pieces


def pieces_per_split(pieces):
    """{split: number of pieces graded in it}."""
    return dict(Counter(pc["split"] for pc in pieces))


def collect_fb_fires(pieces):
    """Per FIRED F-B site: dict(stem, split, C, S, outcome). outcome in
    {correction, harm, neutral}."""
    out = []
    for pc in pieces:
        stem, split, data = pc["stem"], pc["split"], pc["data"]
        chain_regions, matches = pc["ours_regions"], pc["matches"]
        raw_by_tick = {int(r.get("startTick", -1)): r for r in data.get("regions", [])}
        for cr, dr in zip(chain_regions, matches):
            if dr is None or dr.root_pc is None:
                continue
            raw = raw_by_tick.get(cr.start_tick, {})
            if not bool(raw.get("l5OverrodeCommit", False)):
                continue
            l4root = int(raw.get("l4RootPc", -1))
            l4dec = raw.get("l4Decision", "Commit")
            Cc = float(raw.get("l4Composite", 0.0))
            S = float(raw.get("l5OverrideContradiction", 0.0))
            final = cr.root_pc
            qual = raw.get("quality", "Unknown")
            ambig = raw.get("ambiguityKind", "None")
            symmetric = (qual in _SYM_QUALITIES) or (ambig in _SYM_AMBIG)
            outcome = "neutral"
            if l4dec in ("Commit", "Inherit") and l4root >= 0 and l4root != dr.root_pc and not symmetric:
                outcome = "correction" if final == dr.root_pc else "neutral"
            elif l4dec in ("Commit", "Inherit") and l4root >= 0 and l4root == dr.root_pc:
                outcome = "harm" if final != dr.root_pc else "neutral"
            out.append({"stem": stem, "split": split, "C": Cc, "S": S, "outcome": outcome})
    return out


def collect_fa_mods(pieces):
    """Per confirmed modulation (F-A fire): dict(stem, split, S=cadentialWeight, correct).
    'correct' = our modulation tonic agrees with the DCML key tonic over the span."""
    out = []
    for pc in pieces:
        stem, split, data = pc["stem"], pc["split"], pc["data"]
        wir_regions, spans = pc["wir_regions"], pc["spans"]
        for m in data.get("modulations", []):
            if not (m.get("isModulation") and m.get("cadenceConfirmed")):
                continue
            S = float(m.get("cadentialWeight", 0.0))
            our_tonic = int(m.get("tonicPc", -1))
            st = int(m.get("startTick", -1)); et = int(m.get("endTick", st))
            mid = (st + et) // 2
            dcml_tonic = _dcml_key_tonic_at(spans, wir_regions, mid)
            correct = (dcml_tonic is not None and our_tonic == dcml_tonic)
            out.append({"stem": stem, "split": split, "S": S, "correct": bool(correct),
                        "our_tonic": our_tonic, "dcml_tonic": dcml_tonic})
    return out


def _dcml_key_tonic_at(spans, wir_regions, tick):
    """Local-key tonic pc of the WiR region whose (start,end) span contains `tick`."""
    try:
        idx = C._active_index_at(spans, tick)
        if idx is None:
            return None
        pc_major = C._dcml_key_tonic(wir_regions[idx].local_key)
        if pc_major is None:
            return None
        return pc_major[0]   # (tonic_pc, is_major)
    except Exception:
        return None


def bar(bb, cs, Cc):
    return bb + cs * max(0.0, min(1.0, Cc))


def score_fb(fires, bb, cs, split=None):
    """Count fires/corrections/harm KEPT under bar (bb,cs). A site is kept iff S > bar."""
    f = c = h = 0
    for s in fires:
        if split is not None and s["split"] != split:
            continue
        if s["S"] > bar(bb, cs, s["C"]):
            f += 1
            if s["outcome"] == "correction":
                c += 1
            elif s["outcome"] == "harm":
                h += 1
    return f, c, h


def dominates_current(bb, cs):
    """A candidate is MEASURABLE iff its bar is at or above the current bar at EVERY C in [0, 1]
    (the range bar() clamps C to), not only at the C values of the sites that fired: a bar
    below the current one at a C no fired site shows would fire unseen at an unfired site there.
    Both bars are linear in C, so the condition holds over [0, 1] iff it holds at C = 0 and at
    C = 1: baseBar >= CUR_BASE and baseBar + confidenceScale >= CUR_BASE + CUR_CONF. It reads no
    piece, so no split's C values decide which candidates may be chosen (M-S19 (b), #20).

    What it does NOT insure (the second false-negative path, #17 (e)): the dump's S and outcome
    at each site are taken as fixed, but overrides are tried in forward order and each fire
    rewrites the progression chord a later site reads as its previous committed harmony
    (functionresolver.cpp), so a candidate that drops an earlier fire can change a later site's
    committedPlaus, bestPlaus and S, and can make a site that did not fire at the current bar
    fire. A candidate's counts here are exact only where no earlier dropped fire changed a
    site's evidence; measuring the rest needs a re-run with θ exposed (the engage arc)."""
    return bb >= CUR_BASE - 1e-9 and bb + cs >= CUR_BASE + CUR_CONF - 1e-9


def per_piece(counts3, n_pieces):
    """A pooled (fires, corrections, harm) count beside its value per piece: each count divided
    by the number of pieces graded in the split (M-S12's mean over pieces, for a count). None
    when the split graded no piece."""
    return [round(x / n_pieces, 4) for x in counts3] if n_pieces else None


def _add_per_piece(rec, n_pieces):
    for key, split in (("fit", "fitting"), ("hel", "held_out")):
        if key in rec:
            rec[f"{key}_per_piece"] = per_piece(rec[key], (n_pieces or {}).get(split, 0))
    return rec


def fit_fb(fires, l4map, n_pieces=None):
    """The F-B grid search. Every bar compares the dumped S (bestPlaus - committedPlaus) as it is
    with baseBar + confidenceScale * C, C the dumped l4Composite clamped to [0, 1] (bar()): no
    value is squashed and the L4 map is not applied. `l4map` is not read (the callers pass it, and
    the tests pass None); the declared squash constants are recorded in the report's "squash"
    block for the engage arc, not used here (F-7.18-8)."""
    fit = [s for s in fires if s["split"] == "fitting"]
    hel = [s for s in fires if s["split"] == "held_out"]
    # current
    cur = {"bb": CUR_BASE, "cs": CUR_CONF}
    cur["fit"] = score_fb(fit, CUR_BASE, CUR_CONF)
    cur["hel"] = score_fb(hel, CUR_BASE, CUR_CONF)
    _add_per_piece(cur, n_pieces)
    # grid search over measurable (stricter-or-equal) bars
    best = None
    bbs = [round(1.0 + 0.25 * i, 3) for i in range(0, 13)]   # 1.0 .. 4.0
    css = [round(0.0 + 0.25 * i, 3) for i in range(0, 17)]   # 0.0 .. 4.0
    for bb in bbs:
        for cs in css:
            if not dominates_current(bb, cs):
                continue
            f, c, h = score_fb(fit, bb, cs)
            obj = c - h
            key = (obj, -f)  # maximize corr-harm, tie-break fewer fires (less churn)
            if best is None or key > best["key"]:
                best = {"bb": bb, "cs": cs, "key": key, "fit": (f, c, h)}
    if best:
        best["hel"] = score_fb(hel, best["bb"], best["cs"])
        # What the bar above was computed on (F-7.18-8): the raw S and C; the declared squash and
        # the L4 map are not applied to any value, and no theta band is computed.
        best["squash_note"] = (f"not applied: the bar compares raw S with baseBar + "
                               f"confidenceScale*clamp(C, 0, 1), C the raw l4Composite (the L4 map "
                               f"is not applied); squash_FB s(x)=x/(x+{SQUASH_K_FB}) is declared "
                               f"for the engage arc only")
        _add_per_piece(best, n_pieces)
    return {"current": cur, "best": best,
            "n_fit": len(fit), "n_hel": len(hel), "n_total": len(fires),
            "n_pieces": dict(n_pieces or {})}


def fit_fa(mods, n_pieces=None):
    """Reduced F-A candidate: threshold tau on cadentialWeight (confidenceScale term
    omitted — this tool does not read the incumbent confidence; since run 7's B5,
    --fullspine-fire-trace publishes it per modulation as overrideIncumbentConfidence, beside
    overrideTested, overrideFired, overrideContradiction, overrideBar and overrideSlicesReread;
    reading them is OI-424; the full form is deferred to the engage arc). Maximize corr-harm
    on fitting."""
    fit = [m for m in mods if m["split"] == "fitting"]
    hel = [m for m in mods if m["split"] == "held_out"]

    def score(ms, tau):
        f = c = h = 0
        for m in ms:
            if m["S"] > tau:
                f += 1
                if m["correct"]:
                    c += 1
                else:
                    h += 1
        return f, c, h
    cur = _add_per_piece({"tau": CUR_BASE, "fit": score(fit, CUR_BASE), "hel": score(hel, CUR_BASE)},
                         n_pieces)
    best = None
    for i in range(0, 41):
        tau = round(1.0 + 0.25 * i, 3)   # 1.0 .. 11.0 (covers [3.25,9.35])
        f, c, h = score(fit, tau)
        obj = c - h
        key = (obj, -f)
        if best is None or key > best["key"]:
            best = {"tau": tau, "key": key, "fit": (f, c, h)}
    if best:
        best["hel"] = score(hel, best["tau"])
        _add_per_piece(best, n_pieces)
    return {"current": cur, "best": best, "n_fit": len(fit), "n_hel": len(hel),
            "n_total": len(mods), "n_pieces": dict(n_pieces or {})}


def _range(xs):
    if not xs:
        return None
    xs = sorted(xs)
    n = len(xs)
    med = xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2
    return {"n": n, "min": xs[0], "med": med, "max": xs[-1]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fs-root", default="C:/tmp/c1")
    ap.add_argument("--carriers", default="baroque,default")
    ap.add_argument("--out", default="")
    args = ap.parse_args()

    splits = _load_splits()
    report = {"squash": {"F_A_cadentialWeight_k": SQUASH_K_FA, "F_B_plausDiff_k": SQUASH_K_FB,
                         "form": "s(x)=x/(x+k), monotone [0,inf)->[0,1); constants precision-phase (R5)"},
              "current_bar": {"baseBar": CUR_BASE, "confidenceScale": CUR_CONF,
                              "rule": "S_contra > baseBar + confidenceScale*C_incumbent"},
              "carriers": {}}
    for carrier in args.carriers.split(","):
        carrier = carrier.strip()
        fs_dir = Path(args.fs_root) / f"fs_{carrier}"
        l4map = _load_l4_map(carrier)
        counts = Counter()
        pieces = load_pieces(carrier, fs_dir, splits, counts)
        n_pieces = pieces_per_split(pieces)
        # A partial dump folder is named, never silent: the registry's pieces with no dump here.
        have = {p.name.replace(".ours.json", "") for p in fs_dir.glob("*.ours.json")} \
            if fs_dir.is_dir() else set()
        no_dump = sorted(set(splits) - have)
        if no_dump:
            print(f"  !! {carrier}: {len(no_dump)} of the split registry's {len(splits)} pieces have "
                  f"no fullspine dump in {fs_dir}", file=sys.stderr)
        c1.print_load_counts(f"{carrier} F-B/F-A pieces", counts)
        fb = collect_fb_fires(pieces)
        fa = collect_fa_mods(pieces)
        fb_fit = fit_fb(fb, l4map, n_pieces)
        fa_fit = fit_fa(fa, n_pieces)
        rep = {
            "inputs": {"pieces_graded": n_pieces, "registry_pieces_without_dump": len(no_dump),
                       "files_failed_to_load": dict(counts)},
            "F_B": {
                "range_S_bestPlaus_minus_committedPlaus": _range([s["S"] for s in fb]),
                "range_C_l4Composite": _range([round(s["C"], 4) for s in fb]),
                "n_fires_total": len(fb),
                "outcome_counts": dict((k, sum(1 for s in fb if s["outcome"] == k))
                                       for k in ("correction", "harm", "neutral")),
                "fit": fb_fit,
            },
            "F_A": {
                "range_S_cadentialWeight": _range([m["S"] for m in fa]),
                "n_confirmed_modulations": len(fa),
                "correct_counts": {"correct": sum(1 for m in fa if m["correct"]),
                                   "wrong": sum(1 for m in fa if not m["correct"])},
                "fit_reduced_tau": fa_fit,
                "note": ("full θ form deferred: per-modulation L3 incumbent key confidence "
                         "is not in the modulations[] dump; fitted here as a reduced "
                         "cadentialWeight threshold (confidenceScale term omitted)."),
            },
        }
        report["carriers"][carrier] = rep

        print(f"\n########## CARRIER = {carrier} ##########")
        fbb = fb_fit["best"]; fbc = fb_fit["current"]
        print(f"  F-B fires={len(fb)}  outcome={rep['F_B']['outcome_counts']}  "
              f"S range={rep['F_B']['range_S_bestPlaus_minus_committedPlaus']}")
        print(f"    current bar (1.0,1.0): fit(f/c/h)={fbc['fit']}  hel={fbc['hel']}")
        if fbb:
            print(f"    best candidate bar (baseBar={fbb['bb']}, confidenceScale={fbb['cs']}): "
                  f"fit(f/c/h)={fbb['fit']}  hel(f/c/h)={fbb['hel']}  corr-harm(fit)={fbb['key'][0]}")
        faa = fa_fit["best"]; fac = fa_fit["current"]
        print(f"  F-A confirmed modulations={len(fa)}  correct/wrong={rep['F_A']['correct_counts']}  "
              f"S range={rep['F_A']['range_S_cadentialWeight']}")
        print(f"    current(τ=1.0): fit={fac['fit']} hel={fac['hel']}")
        if faa:
            print(f"    best reduced τ={faa['tau']}: fit(f/c/h)={faa['fit']} hel={faa['hel']} corr-harm(fit)={faa['key'][0]}")
        print(f"  pieces graded (one set for F-B and F-A): {n_pieces}; every count per piece is in "
              f"the report (*_per_piece)")

    if args.out:
        Path(args.out).write_text(json.dumps(report, indent=1), encoding="utf-8")
        print(f"\n[wrote {args.out}]")


if __name__ == "__main__":
    main()
