#!/usr/bin/env python3
"""robust_stop_diff.py — the R10 successor-stop diff (batch->robust handover).

READ-ONLY / DIFF-ONLY. Thin orchestration over the pinned A-8 instrument's outputs
(constraint-10 total-unification: it re-implements NO scoring or comparison logic — it
diffs the run-identity sets and the class-split durations the A-8 instrument already
produced). This is the robust-unit analogue of `characterise_bir_false.py`'s role for
the batch stop.

The R10 successor sandwich a future increment runs:
    # 1. measure the candidate (a8 self-validates grid==oracle on every piece)
    python tools/a8_rebaseline_measure.py --out-dir <cand_out> [--corpus-root <scratch>]
    # 2. diff the candidate vs the committed reference
    python tools/robust_stop_diff.py --candidate <cand_out>

Pass/fail rule (per preset, root respect, variant (b) DCML-only):
  (a) HARD STOP  — class-(b) (pitch-class-decidable-root) root-disagree DURATION must be
                   NON-INCREASING vs the reference. Any preset increasing => FAIL.
  (b) DIAGNOSTIC — the run-level set-diff vs the reference (added/removed runs, each with
                   its two-tier class) is ALWAYS listed. It never fails by itself; it is the
                   mandatory explained-diff the dual-track requires (zero-new-case cannot
                   scale to ~7k runs).
  (c) TRACKED    — class-(a) (symmetric/share-tone coin-flip) root-disagree duration is
                   reported as a delta; a LARGE net increase trips mandatory investigation
                   (the CLAUDE.md guardrail (3) carry-over), but it is not an automatic stop.

Exit code 0 iff every preset passes (a). Non-zero on any class-(b) duration increase.

A changed score (the user's ruling of 2026-12-22, 06:29, Q6 (b)): when the candidate's a8 summary
records a per-stem score sha256 map, each stem whose score hash differs from the reference's is
named in a warning (informational, like the WiR source drift); a reference that records no such
map says so once. A missing score never reaches this tool: it ends the a8 run.

The declared grader-change mode (`--grader-change`; the protocol bullet "A GRADER-PLACEMENT
CHANGE IS JUDGED BY ITS CHECKS, NOT BY THE DURATION RULE" of block (A) of
docs/rules/gate_and_preset_policy.md, user-ratified 2026-12-22):
  For a commit that changes the grader so that a human label lands at another tick or the
  scored duration changes, rule (a) is NOT applied: the scored-duration difference (with the
  unscored duration beside it), the class-(b) duration difference and the run-level set-diff are
  reported per preset WITHOUT judging the duration. The WiR coverage non-shrink and the
  reference-consistency check still fail as without the flag; the parse-failure and source-drift
  lines print as without the flag. The output's first line says that the duration rule was not
  applied and why. The commit itself passes only on the protocol's five checks, which this tool
  does not run. Without the flag nothing changes (same output, same exit).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

_ROOT = Path(__file__).resolve().parent.parent
# The graded presets are the ones the A-8 instrument measures: its one list, read here, never
# typed again (#6; a preset added to a8 reaches the diff with it).
from a8_rebaseline_measure import PRESETS  # noqa: E402

# a LARGE class-(a) net increase (ticks) that trips mandatory investigation. Advisory
# threshold only (never an automatic stop) — the CLAUDE.md guardrail-(3) carry-over. A
# quarter-note in this corpus is 480 ticks; 20 quarter-notes ~ a whole piece's worth of
# symmetric-rotation churn moving at once is the "many symmetric sonorities destabilized"
# signal. Tune at R10-b if the user prefers a different tripwire.
CLASS_A_INVESTIGATE_TICKS = 9600

# The protocol bullet that --grader-change applies, by its name in block (A) of
# docs/rules/gate_and_preset_policy.md (user-ratified 2026-12-22, 00:22).
GRADER_CHANGE_PROTOCOL = ("A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS, "
                          "NOT BY THE DURATION RULE")
GRADER_CHANGE_HEADER = (
    f"GRADER-CHANGE MODE: the duration rule (class-(b) root-disagree duration non-increase) "
    f"was NOT applied, by the protocol \"{GRADER_CHANGE_PROTOCOL}\" (block (A) of "
    f"docs/rules/gate_and_preset_policy.md): when the grading changes, the time graded "
    f"changes with it, so the durations below are reported, not judged; the commit passes "
    f"only on the protocol's five checks.")


# stem may carry a hyphen (multi-movement stems, e.g. bwv248.33-3), so [\w.\-]+ not [\w.]+
_RUN_RE = re.compile(
    r'([\w.\-]+)@(\d+)\s+\[(\d+),(\d+)\)\s+dur=\s*(\d+)\s+'
    r'our=.*?\((-?\d+)\)\s+->\s+dcml_root=(-?\d+)\s+cls=(\w)')


def parse_runs(path: Path):
    """Return {(stem, start, our_root, dcml_root): (dur, cls)} keyed by run identity.

    Fails loudly (no silent drops) if a non-header, non-blank line does not match the
    run format — a format drift or a new stem pattern must not silently shrink the diff
    base. The first two lines are the enumeration's title + count header."""
    runs = {}
    if not path.exists():
        raise FileNotFoundError(f"missing run enumeration: {path}")
    skipped = []
    for i, ln in enumerate(path.read_text(encoding="utf-8").splitlines()):
        if i < 2 or not ln.strip():          # title + count header, blank lines
            continue
        m = _RUN_RE.match(ln)
        if not m:
            skipped.append(ln)
            continue
        stem, start = m.group(1), int(m.group(2))
        dur, orr, dr, cls = int(m.group(5)), int(m.group(6)), int(m.group(7)), m.group(8)
        runs[(stem, start, orr, dr)] = (dur, cls)
    if skipped:
        raise ValueError(
            f"{path.name}: {len(skipped)} run line(s) failed the parse — refusing to "
            f"silently drop them from the diff base. First: {skipped[0]!r}")
    return runs


def class_durs_from_summary(summary_path: Path, preset: str):
    """Read the variant-(b) class-(a)/(b) root-disagree durations from an a8 summary.json."""
    S = json.load(open(summary_path, encoding="utf-8"))
    a = S[preset]["agg"]
    return a["b_cls_b_dur"], a["b_cls_a_dur"]


def ref_class_durs(manifest_path: Path, preset: str):
    M = json.load(open(manifest_path, encoding="utf-8"))
    p = M["presets"][preset]
    return p["class_b_root_disagree_dur"], p["class_a_root_disagree_dur"]


def pct_of_scored(agg: dict, field: str):
    """The share of the scored duration that `field` of an a8 summary's `agg` holds, in percent:
    100 * agg[field] / agg["scored_dur"]. The ONE derivation of an agreement or abstain column
    from an a8 summary (#6): this diff's key columns and robust_stop_restamp's manifest columns
    both call it, so the denominator (scored_dur, the OI-33 convention) is written once.
    0.0 when scored_dur is 0; None when the agg lacks `field` or scored_dur (a summary that
    predates the field), so a missing figure reads n/a and is never folded into 0."""
    scored = agg.get("scored_dur")
    num = agg.get(field)
    if scored is None or num is None:
        return None
    return (100.0 * num / scored) if scored else 0.0


def key_pcts_from_summary(summary_path: Path, preset: str):
    """Candidate key-agreement % vs the home (global) key AND vs the local key (OI-143).
    Either is None if the summary lacks its field (local: the summary predates the dual-column
    instrument)."""
    S = json.load(open(summary_path, encoding="utf-8"))
    a = S[preset]["agg"]
    return pct_of_scored(a, "b_key_agree"), pct_of_scored(a, "b_key_agree_local")


def scored_durs_from_summary(summary_path: Path, preset: str):
    """Candidate (scored_dur, unscored_dur) from an a8 summary.json; either is None if absent."""
    S = json.load(open(summary_path, encoding="utf-8"))
    a = S[preset]["agg"]
    return a.get("scored_dur"), a.get("unscored_dur")


def ref_scored_durs(manifest_path: Path, preset: str):
    """Reference (scored_dur, unscored_dur) from the committed manifest; either is None if absent."""
    M = json.load(open(manifest_path, encoding="utf-8"))
    p = M["presets"][preset]
    return p.get("scored_dur"), p.get("unscored_dur")


def ref_key_pcts(manifest_path: Path, preset: str):
    """Reference key-agreement % (home, local) from the manifest; either may be None if the
    committed reference predates the OI-143 dual column."""
    M = json.load(open(manifest_path, encoding="utf-8"))
    p = M["presets"][preset]
    return p.get("key_agree_pct"), p.get("key_agree_pct_local")


def cand_coverage(summary_path: Path, preset: str):
    """Candidate WiR coverage (OI-140): (wir_covered, wir_parse_fail, wir_parse_fail_stems).
    parse_fail/stems are None if the candidate summary predates the OI-140 fields."""
    S = json.load(open(summary_path, encoding="utf-8"))
    cov = S[preset].get("coverage", {})
    return (cov.get("wir_covered"), cov.get("wir_parse_fail"),
            cov.get("wir_parse_fail_stems"))


def ref_coverage(manifest_path: Path, preset: str):
    """Reference WiR coverage (OI-140): wir_covered from the committed manifest, or None if the
    manifest predates the coverage block (then coverage cannot be reconciled)."""
    M = json.load(open(manifest_path, encoding="utf-8"))
    return M["presets"][preset].get("coverage", {}).get("wir_covered")


def ref_summary_class_b(ref_dir: Path, preset: str):
    """The reference's OWN class-(b) duration from the sibling summary.json (a8's direct output),
    for cross-checking against the manifest baseline (OI-124b). None if no summary.json ships beside
    the reference manifest."""
    sp = ref_dir / "summary.json"
    if not sp.exists():
        return None
    S = json.load(open(sp, encoding="utf-8"))
    return S.get(preset, {}).get("agg", {}).get("b_cls_b_dur")


def wir_source_from_summary(summary_path: Path, preset: str):
    """Candidate WiR source fingerprint (OI-124) from the a8 summary coverage; None if absent."""
    S = json.load(open(summary_path, encoding="utf-8"))
    return S[preset].get("coverage", {}).get("wir_source_sha256")


def ref_wir_source(manifest_path: Path, preset: str):
    """Reference WiR source fingerprint (OI-124) from the committed manifest coverage; None if absent."""
    M = json.load(open(manifest_path, encoding="utf-8"))
    return M["presets"][preset].get("coverage", {}).get("wir_source_sha256")


def score_hashes_from_summary(summary_path: Path, preset: str):
    """Candidate per-stem score sha256 map (OI-390, Q6 (b)) from the a8 summary coverage; None if
    the candidate predates it."""
    S = json.load(open(summary_path, encoding="utf-8"))
    return S[preset].get("coverage", {}).get("wir_score_sha256_by_stem")


def ref_score_hashes(ref_dir: Path, manifest_path: Path, preset: str):
    """Reference per-stem score sha256 map: the sibling summary.json's coverage (a8's direct
    output), else the manifest's coverage; None when the reference records none (it predates the
    map; the re-baseline adds it)."""
    sp = ref_dir / "summary.json"
    if sp.exists():
        S = json.load(open(sp, encoding="utf-8"))
        m = S.get(preset, {}).get("coverage", {}).get("wir_score_sha256_by_stem")
        if m is not None:
            return m
    M = json.load(open(manifest_path, encoding="utf-8"))
    return M["presets"][preset].get("coverage", {}).get("wir_score_sha256_by_stem")


def key_abstain_from_summary(summary_path: Path, preset: str):
    """Candidate key-ABSTAIN % (OI-33): the fraction of scored duration where OUR key is
    unparseable/absent (b_key_fail) and is therefore EXCLUDED from the key-agree denominator
    (which is only agree+disagree). A metric that abstains on hard slices can flatter its
    key-agree-%; this figure is reported beside key-agree so opting out cannot hide.
    None (printed n/a, and the abstain-rise flag is then not evaluated) when the summary lacks
    b_key_fail or scored_dur: a missing abstain figure is never reported as 0.0 % abstain."""
    S = json.load(open(summary_path, encoding="utf-8"))
    return pct_of_scored(S[preset]["agg"], "b_key_fail")


def ref_key_abstain(manifest_path: Path, preset: str):
    """Reference key-abstain % (OI-33) from the committed manifest (key_parse_fail_pct); None if absent."""
    M = json.load(open(manifest_path, encoding="utf-8"))
    return M["presets"][preset].get("key_parse_fail_pct")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--reference", default=str(_ROOT / "tools" / "robust_stop"),
                    help="committed reference dir (manifest.json + *_variant_b_root_fail_runs.txt)")
    ap.add_argument("--candidate", required=True,
                    help="a8 --out-dir for the candidate (summary.json + *_variant_b_root_fail_runs.txt)")
    ap.add_argument("--show-runs", type=int, default=12,
                    help="max added/removed runs to list per preset per direction (0 = all)")
    ap.add_argument("--grader-change", action="store_true",
                    help=f"declared grader-change mode (\"{GRADER_CHANGE_PROTOCOL}\", block (A) "
                         f"of docs/rules/gate_and_preset_policy.md): report the scored-duration, "
                         f"class-(b) duration and run-level differences without judging the "
                         f"duration; coverage non-shrink and reference consistency still fail")
    args = ap.parse_args()

    ref_dir = Path(args.reference)
    cand_dir = Path(args.candidate)
    manifest = ref_dir / "manifest.json"
    cand_summary = cand_dir / "summary.json"
    grader_change = args.grader_change

    if grader_change:
        print(GRADER_CHANGE_HEADER)

    overall_pass = True
    score_hash_note_printed = False
    for preset in PRESETS:
        ref_runs = parse_runs(ref_dir / f"{preset}_variant_b_root_fail_runs.txt")
        cand_runs = parse_runs(cand_dir / f"{preset}_variant_b_root_fail_runs.txt")
        ref_cb, ref_ca = ref_class_durs(manifest, preset)
        cand_cb, cand_ca = class_durs_from_summary(cand_summary, preset)

        # OI-124b — internal consistency of the REFERENCE: the manifest's class-(b) baseline must
        # equal the sibling summary.json's b_cls_b_dur (a8's direct output). A partial re-baseline
        # (one artifact re-stamped, the other stale) would otherwise compare against a wrong figure.
        ref_summary_cb = ref_summary_class_b(ref_dir, preset)
        ref_consistent = ref_summary_cb is None or ref_summary_cb == ref_cb

        # (a) HARD STOP — class-(b) duration non-increase
        d_cb = cand_cb - ref_cb
        cb_pass = d_cb <= 0
        # (c) TRACKED — class-(a) duration
        d_ca = cand_ca - ref_ca

        # (b) DIAGNOSTIC — run-level set-diff (identity = stem,start,our_root,dcml_root)
        added = sorted(set(cand_runs) - set(ref_runs))
        removed = sorted(set(ref_runs) - set(cand_runs))

        # OI-140 — WiR COVERAGE reconcile: a systematic WiR-parse breakage in the candidate
        # would drop pieces -> LOWER the class-(b) duration -> silently PASS the non-increase
        # hard stop. Reconcile the candidate's wir_covered against the committed reference; a
        # SHRINK of the COUNT fails the diff loudly (the automated gate the mandatory explained
        # run-diff alone did not enforce).
        # What this reconcile does NOT catch (the false-negative paths, #17(e)):
        #   (i)  it compares counts only: a candidate that loses some covered pieces and gains as
        #        many others keeps the count, passes, and can still lower the class-(b) total;
        #   (ii) it is skipped when either side records no count (a reference that predates the
        #        coverage block, or a candidate summary that predates OI-140).
        # Path (i) is NAMED below (informational, never a FAIL) when both sides record the per-stem
        # score map, whose keys are exactly the covered stems (a8 writes one entry per covered
        # stem); path (ii) is printed as NOT RECONCILED instead of OK. Neither changes the verdict.
        cand_cov, cand_pf, cand_pf_stems = cand_coverage(cand_summary, preset)
        ref_cov = ref_coverage(manifest, preset)
        cov_ok = True
        if ref_cov is not None and cand_cov is not None and cand_cov < ref_cov:
            cov_ok = False

        print(f"=== {preset} ===")
        print(f"  runs: reference={len(ref_runs)} candidate={len(cand_runs)}  "
              f"(+{len(added)} / -{len(removed)})")
        if ref_cov is None or cand_cov is None:
            cov_tag = "NOT RECONCILED (a coverage count is missing; a dropped piece cannot be seen)"
        else:
            cov_tag = "OK" if cov_ok else "COVERAGE SHRUNK"
        print(f"  WiR COVERAGE: reference={ref_cov} candidate={cand_cov}  -> {cov_tag}")
        cand_stem_map = score_hashes_from_summary(cand_summary, preset)
        ref_stem_map = (ref_score_hashes(ref_dir, manifest, preset)
                        if cand_stem_map is not None else None)
        if cand_stem_map is not None and ref_stem_map is not None:
            lost = sorted(set(ref_stem_map) - set(cand_stem_map))
            gained = sorted(set(cand_stem_map) - set(ref_stem_map))
            if lost:
                print(f"  !! WiR COVERAGE: {len(lost)} stem(s) covered by the reference are not "
                      f"covered by the candidate (informational; the count check above does not "
                      f"see a swap): {', '.join(lost)}")
            if gained:
                print(f"  !! WiR COVERAGE: {len(gained)} stem(s) covered by the candidate are not "
                      f"covered by the reference (informational): {', '.join(gained)}")
        if cand_pf:
            print(f"  !! WiR PARSE FAILURE on {cand_pf} candidate stem(s): {cand_pf_stems}")
        if not cov_ok:
            print(f"  !! COVERAGE SHRANK by {ref_cov - cand_cov} score(s) — the class-(b) "
                  f"population is smaller than the reference; a non-increase can be an artifact "
                  f"of dropped pieces, not a real improvement. FAIL.")
        # OI-124b — the reference manifest baseline must agree with its own summary.json.
        if not ref_consistent:
            print(f"  !! REFERENCE INCONSISTENT: manifest class-(b)={ref_cb} but sibling "
                  f"summary.json b_cls_b_dur={ref_summary_cb} — a PARTIAL re-baseline; the diff "
                  f"base is unreliable. FAIL.")
        # OI-124 — WiR source drift: the candidate graded against a different WiR clone than the
        # reference. Surfaced loudly (informational; the class-(b)/coverage gates are the hard stop).
        cand_ws = wir_source_from_summary(cand_summary, preset)
        ref_ws = ref_wir_source(manifest, preset)
        if cand_ws and ref_ws and cand_ws != ref_ws:
            print(f"  !! WiR SOURCE DRIFT: candidate graded against a different WiR clone than the "
                  f"reference (cand {cand_ws[:12]}… vs ref {ref_ws[:12]}…) — gradings may not be "
                  f"comparable; verify the WiR checkout (REPRODUCIBILITY.md).")
        # OI-390 / Q6 (b) (the user's ruling of 2026-12-22, 06:29): a changed SCORE warns, naming
        # each stem, as the WiR source drift above does (informational; a MISSING score already
        # stopped the a8 run). A reference that records no per-stem score hashes says so once.
        cand_sh = score_hashes_from_summary(cand_summary, preset)
        if cand_sh is not None:
            ref_sh = ref_score_hashes(ref_dir, manifest, preset)
            if ref_sh is None:
                if not score_hash_note_printed:
                    print("  (—) SCORES: the reference records no per-stem score hashes (it "
                          "predates them; the re-baseline adds them), so changed scores are not "
                          "compared.")
                    score_hash_note_printed = True
            else:
                changed = sorted(s for s in set(cand_sh) & set(ref_sh) if cand_sh[s] != ref_sh[s])
                for s in changed:
                    print(f"  !! SCORE CHANGED: {s} — the score graded against differs from the "
                          f"reference's (cand {cand_sh[s][:12]}… vs ref {ref_sh[s][:12]}…); its "
                          f"labels are placed from the score: verify it (tools/corpus/{s}.xml).")
        if grader_change:
            # The declared grader-change mode: the scored duration itself may move, so it is
            # shown beside the class-(b) duration, and neither is judged.
            cand_sd, cand_ud = scored_durs_from_summary(cand_summary, preset)
            ref_sd, ref_ud = ref_scored_durs(manifest, preset)

            def _dd(r, c):
                return f"{c - r:+d}" if (r is not None and c is not None) else "n/a"
            print(f"  (—) SCORED DURATION: ref={ref_sd} cand={cand_sd} delta={_dd(ref_sd, cand_sd)}"
                  f"    unscored: ref={ref_ud} cand={cand_ud} delta={_dd(ref_ud, cand_ud)}")
            print(f"  (a) REPORTED class-(b) root-disagree dur: ref={ref_cb} cand={cand_cb} "
                  f"delta={d_cb:+d}  -> NOT JUDGED (grader change)")
        else:
            print(f"  (a) HARD STOP class-(b) root-disagree dur: ref={ref_cb} cand={cand_cb} "
                  f"delta={d_cb:+d}  -> {'PASS' if cb_pass else 'FAIL'}")
        ca_flag = "  ** INVESTIGATE (large net increase)" if d_ca > CLASS_A_INVESTIGATE_TICKS else ""
        print(f"  (c) TRACKED  class-(a) root-disagree dur: ref={ref_ca} cand={cand_ca} "
              f"delta={d_ca:+d}{ca_flag}")

        # key-agreement, dual home/local column (OI-143) — informational, not a stop
        cand_kh, cand_kl = key_pcts_from_summary(cand_summary, preset)
        ref_kh, ref_kl = ref_key_pcts(manifest, preset)
        def _kp(x):
            return f"{x:.4f}%" if x is not None else "n/a"
        print(f"  (—) KEY-AGREE home:  ref={_kp(ref_kh)} cand={_kp(cand_kh)}    "
              f"local: ref={_kp(ref_kl)} cand={_kp(cand_kl)}")
        # OI-33 — the ABSTAIN-AWARE convention: the key-agree % denominator EXCLUDES abstained
        # (key-unparseable) cells, so a key-agree rise can be an artifact of abstaining more, not
        # better inference. The abstain coverage is reported BESIDE key-agree so opting out cannot
        # flatter a result; a candidate abstain ABOVE the reference is flagged (informational — key
        # is not the hard stop; the root respect counts an abstained cell as a DISAGREEMENT).
        cand_ka = key_abstain_from_summary(cand_summary, preset)
        ref_ka = ref_key_abstain(manifest, preset)
        # Compare at the manifest's stored precision (4 dp) so the rounding of a re-stamped
        # reference does not fire a false flag; only a MEANINGFUL abstain rise trips it.
        abstain_flag = ("  ** KEY-ABSTAIN ROSE — a key-agree gain may be abstention-flattered (OI-33)"
                        if (ref_ka is not None and cand_ka is not None
                            and round(cand_ka, 4) > round(ref_ka, 4))
                        else "")
        print(f"  (—) KEY-ABSTAIN (OI-33; excluded from the key-agree denominator): "
              f"ref={_kp(ref_ka)} cand={_kp(cand_ka)}{abstain_flag}")

        def _fmt(k):
            dur, cls = (cand_runs.get(k) or ref_runs.get(k))
            return f"{k[0]}@{k[1]}  our_root={k[2]} -> dcml_root={k[3]}  dur={dur} cls={cls}"

        def _dump(label, keys):
            n = len(keys)
            show = keys if args.show_runs == 0 else keys[:args.show_runs]
            a_ct = sum(1 for k in keys if (cand_runs.get(k) or ref_runs.get(k))[1] == 'a')
            b_ct = n - a_ct
            print(f"  (b) DIAGNOSTIC {label}: {n} runs (class-b {b_ct} / class-a {a_ct})")
            for k in show:
                print(f"        {_fmt(k)}")
            if args.show_runs and n > args.show_runs:
                print(f"        ... (+{n - args.show_runs} more; --show-runs 0 for all)")

        _dump("ADDED (candidate not in reference)", added)
        _dump("REMOVED (reference not in candidate)", removed)
        if grader_change:
            overall_pass = overall_pass and cov_ok and ref_consistent
        else:
            overall_pass = overall_pass and cb_pass and cov_ok and ref_consistent

    if grader_change:
        print(f"\nOVERALL: {'PASS' if overall_pass else 'FAIL'} "
              f"(grader-change mode: judged = WiR coverage non-shrink + reference consistency, "
              f"all presets; the class-(b) duration was reported, not judged; the commit passes "
              f"only on the protocol's five checks)")
    else:
        print(f"\nOVERALL: {'PASS' if overall_pass else 'FAIL'} "
              f"(hard stop = class-(b) duration non-increase + WiR coverage non-shrink, all presets)")
    sys.exit(0 if overall_pass else 1)


if __name__ == "__main__":
    main()
