#!/usr/bin/env python3
"""
analyze_inversion_errors.py — Section 6.1 analysis of the bassIsRoot cases where music21 and
the When in Rome annotation agree against us.

music21's output is an algorithmic analysis, never ground truth (M-S1); the When in Rome
annotation is. The analyzed set is the music21_dcml_agree regions (ours differs from the
annotation, and music21 agrees with the annotation): a LOWER BOUND on our disagreement with the
annotation, since the regions where music21 also differs are left out. Disagreement with
music21 alone (the two-way set) is counted and printed, never analyzed as errors. For the
analyzed set it prints:
  - chordScoreMargin distribution (where the corpus's writer emits the margin)
  - best non-bass alternative quality
  - noteCount distribution
  - beat position distribution

Usage:
    python tools/analyze_inversion_errors.py                          # default: tools/corpus/baroque (validated)
    python tools/analyze_inversion_errors.py --corpus-dir tools/corpus/baroque
    python tools/analyze_inversion_errors.py --corpus-dir tools/corpus/jazz
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

_ROOT       = Path(__file__).resolve().parent.parent
# No-arg default: the validated per-preset Baroque dir (matches characterise_bir_false;
# the old flat tools/corpus has no manifest and now errors). Stage 2.3 Rider 1.
_CORPUS_DIR = _ROOT / "tools" / "corpus" / "baroque"
_WIR_DIR    = _ROOT / "tools" / "dcml" / "when_in_rome"

# ── A CROSS-LANGUAGE VALUE COPY (OI-132(b), DT-3) ────────────────────────────────────
# The production default of the C++ preference `inversionSuspicionMargin`
# (src/composing/analysis/types/analysistypes.h). This grading script must know the value
# the analyzer actually ran with in order to attribute a residual error to the right
# blocker; there is no way to single-source a C++ constant into Python, so it is copied.
# What KEEPS the copy honest is a test, not this comment:
# tools/tests/test_cross_language_constants.py PARSES the C++ declaration and asserts this
# value equals it — so a change to the production default turns the guard red instead of
# silently mis-attributing every blocker here.
# Hoisted to module scope (OI-145 wave-1 hygiene sweep) from inside main(), where nothing
# could see it. Same value, same single use below — no measurement changed.
INVERSION_SUSPICION_MARGIN = 0.70

# ── REPORT BUCKET EDGES (presentation choices; derivation not recorded) ─────────────────
# The values below only label and bucket the counts this script prints. No figure is graded,
# gated or recorded through them, so they are not instruments and carry no establishment
# (#19); the reader may change them. They DO decide which printed line a case is counted on:
# the cumulative margin lines, the "margin < x and noteCount >= 3" lines of the summary, the
# histogram, and the beat buckets. (The earlier stamp "ESTABLISHED 2026-07-13 (OI-133(c), #19)"
# is withdrawn: OI-133's record of that date says these values owe no derivation, which is a
# reason they need none, not an establishment.)
#   MARGIN_EDGES          the cumulative "margin < x" lines.
#   MARGIN_MODERATE       the "lo <= margin < hi" line.
#   MARGIN_CONVINCING     the "margin >= x" line (also printed in the summary).
#   SUMMARY_MARGIN_EDGES  the "margin < x and noteCount >= 3" summary lines.
#   SUMMARY_MIN_PCS       the noteCount floor of those summary lines.
#   HIST_BIN_WIDTH, HIST_BINS  the margin histogram (0.25-wide bins from 0; the tail >= 3.0).
#   BEAT_BUCKET_RADIUS    a float beat is counted on the integer beat within this radius. Just
#                         over a sixteenth (0.25) so the sixteenth-note offsets immediately next
#                         to a beat fall into its bucket; a 0.25 radius would drop exactly those.
MARGIN_EDGES = (0.25, 0.5, 1.0, 1.5)
MARGIN_MODERATE = (0.5, 2.0)
MARGIN_CONVINCING = 2.0
SUMMARY_MARGIN_EDGES = (0.5, 1.0)
SUMMARY_MIN_PCS = 3
HIST_BIN_WIDTH = 0.25
HIST_BINS = 12
BEAT_BUCKET_RADIUS = 0.26
_MARGIN_EDGE_NOTES = {0.25: "(barely wins)", 0.5: "(low confidence)"}


def _infer_quality(sym: str) -> str:
    """The quality family of a chord symbol, read in the vocabulary ChordSymbolFormatter writes
    (src/composing/analysis/chord/chordsymbolformatter.cpp: csfQualitySuffix, formatSymbol).

    A slash bass is ignored. Added-tone chords (6, 69, add9, addb13, ...) keep their triad
    (Major / Minor). A ninth, eleventh or thirteenth chord is read as its seventh family
    (Dominant7 / Minor7 / Major7 / HalfDiminished). The other families are named for what they
    are, so none of them falls to Major: MinorMajor7 (mMaj7, mMaj9, ...), Augmented (+),
    Augmented7 (7#5, 9#5, 13#5), AugmentedMajor7 (Maj7#5, Maj9#5), Suspended2 / Suspended4
    (any sus symbol, with or without a seventh), Power (5). A chord with no third ('(no 3)') has
    no triad quality and returns ''; so does a symbol with no root letter.
    """
    s = sym.split('/')[0]
    m = re.match(r'^[A-G][#b]?', s)
    if not m:
        return ""
    body = s[m.end():]
    low = body.lower()
    if '(no 3)' in body:
        return ""
    if 'sus' in low:
        return "Suspended2" if 'sus2' in low else "Suspended4"
    if body.startswith('ø'):
        return "HalfDiminished"
    if 'dim7' in low or body.startswith('°7'):
        return "Diminished7"
    if 'dim' in low or body.startswith('°'):
        return "Diminished"
    if body == '5':
        return "Power"
    # Minor family: "m", "min", "mMaj..", "m7b5"-type half-diminished, "m6", "madd..", "m7", "m9"..
    if body.startswith('m') and not low.startswith('maj'):
        rest = body[3:] if body.startswith('min') else body[1:]
        if rest.lower().startswith('maj'):
            return "MinorMajor7"
        if 'b5' in rest:
            return "HalfDiminished"
        if rest == '' or rest.startswith('add') or rest.startswith('6'):
            return "Minor"
        return "Minor7"
    if body.startswith('+') or low.startswith('aug'):
        return "Augmented"
    is_major_seventh = low.startswith('maj') or body.startswith('M7')
    if '#5' in body:
        return "AugmentedMajor7" if is_major_seventh else "Augmented7"
    if is_major_seventh:
        return "Major7"
    if body == '' or body.startswith('add') or body.startswith('6'):
        return "Major"
    # A minor seventh over a major triad: 7, 9, 11, 13 and their altered forms (7b9, b13, #11 ...).
    return "Dominant7"

sys.path.insert(0, str(_ROOT / "tools"))
import compare_analyses as cmp
import dcml_parser as dcml
import characterise_bir_false as cbf


def _pct(k: int, n: int) -> str:
    return f"{100*k/n:.1f}%"


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Analyze the bassIsRoot cases where music21 and the When in Rome annotation "
                    "agree against ours (a lower bound on disagreement with the annotation, M-S1).")
    parser.add_argument("--corpus-dir", default=None,
                        help="Per-preset corpus dir holding BOTH *.ours.json and "
                             "*.music21.json; its corpus_manifest.json is validated "
                             "before measuring (Stage 2.2-ii Rider 1).")
    parser.add_argument("--ours-dir", default=None,
                        help="DEPRECATED alias for --corpus-dir (no manifest validation).")
    # H-7.2-17: parse_args, not parse_known_args — a mistyped option (--corpus_dir) is refused
    # instead of being dropped while the default corpus is measured.
    args = parser.parse_args(argv)

    if args.corpus_dir and args.ours_dir:
        print("ERROR: pass only one of --corpus-dir / --ours-dir.", file=sys.stderr)
        sys.exit(2)

    # Both .ours.json and .music21.json are read from the SAME dir (Rider 1, Stage 2.2-ii,
    # fixes the former hardcoded _CORPUS_DIR music21 read). The no-arg default is now the
    # validated per-preset Baroque dir; only the deprecated --ours-dir skips validation.
    if args.ours_dir:
        print("WARNING: --ours-dir is deprecated; use --corpus-dir "
              "(reads music21 from the same dir + validates the manifest).",
              file=sys.stderr)
        corpus_dir = Path(args.ours_dir).resolve()
    else:
        corpus_dir = Path(args.corpus_dir).resolve() if args.corpus_dir else _CORPUS_DIR
        try:
            manifest = cbf.validate_corpus_dir(corpus_dir)
        except cbf.CorpusValidationError as exc:
            print(f"ERROR: {exc}", file=sys.stderr)
            sys.exit(2)
        arm, arm_state = cbf.corpus_arm(manifest)
        print(f"Corpus OK: preset={manifest['preset']}  "
              f"{manifest['ours_count']}/{manifest['expected_count']} scores  "
              f"(git {manifest.get('git_hash', '?')})  inference arm: {arm} ({arm_state})")

    ours_dir = corpus_dir
    music21_dir = corpus_dir

    # ── Find enriched JSON files ──────────────────────────────────────────
    ours_files = sorted(ours_dir.glob("*.ours.json"))
    if not ours_files:
        # OI-133: print the dir actually read (was a hardcoded wrong path "tools/reports/corpus/").
        print(f"ERROR: No .ours.json files in {ours_dir}", file=sys.stderr)
        sys.exit(1)

    # Verify enriched fields present
    sample_data, sample_regions = cmp.load_analysis(ours_files[0])
    if sample_regions and sample_regions[0].bass_is_root is None:
        print("ERROR: .ours.json files lack enriched fields. Re-run validation pipeline.",
              file=sys.stderr)
        sys.exit(1)

    print(f"Found {len(ours_files)} enriched .ours.json files")

    # ── Accumulate all chord_disagree regions (two-way) and WiR three-way ─
    all_bir_errors_2way   = []   # chord_disagree bassIsRoot=true vs music21 (disagreement with music21 only)
    all_nonbir_errors_2way= []
    m21_filtered_bir      = []   # music21_dcml_agree bassIsRoot=true (a lower bound, M-S1)
    m21_filtered_nonbir   = []

    processed = 0
    # H-7.2-16: every piece left out is counted by cause and printed.
    skipped_no_m21 = skipped_load_failed = skipped_no_regions = 0
    wir_coverage = 0
    wir_load_failed = 0          # H-7.2-15

    for ours_path in ours_files:
        stem = ours_path.stem.replace(".ours", "")
        music21_path = music21_dir / f"{stem}.music21.json"
        if not music21_path.exists():
            skipped_no_m21 += 1
            continue

        try:
            _, ours_regions  = cmp.load_analysis(ours_path)
            _, m21_regions   = cmp.load_analysis(music21_path)
        except (OSError, ValueError, KeyError, TypeError) as exc:
            # OI-123: narrowed from bare Exception; counted apart from the empty pieces.
            skipped_load_failed += 1
            print(f"[analyze_inversion_errors] {stem}: load failed "
                  f"({type(exc).__name__}: {exc})", file=sys.stderr)
            continue

        if not ours_regions:
            skipped_no_regions += 1
            continue

        # Two-way alignment
        aligned = cmp.align_regions(ours_regions, m21_regions)

        # WiR three-way (optional)
        wir_path = dcml.find_wir_file(str(_WIR_DIR), stem)
        wir_regions = []
        if wir_path:
            try:
                wir_regions = dcml.load_wir_regions(str(_WIR_DIR), stem)
                wir_coverage += 1
            except (OSError, ValueError, KeyError, TypeError) as exc:
                # OI-123: narrowed from bare Exception. H-7.2-15: named and counted, never
                # passed over (the piece then has no three-way regions).
                wir_load_failed += 1
                print(f"[analyze_inversion_errors] {stem}: When in Rome load failed "
                      f"({type(exc).__name__}: {exc})", file=sys.stderr)

        # Build our-region index for fast WiR lookup
        wir_aligned = cmp.align_dcml_regions(ours_regions, wir_regions) if wir_regions else [None] * len(ours_regions)

        processed += 1

        for i, (our_r, their_r) in enumerate(aligned):
            result = cmp.classify(our_r, their_r)
            if result.category != "chord_disagree":
                continue

            bir = our_r.bass_is_root

            # Two-way accumulation
            if bir:
                all_bir_errors_2way.append(our_r)
            else:
                all_nonbir_errors_2way.append(our_r)

            # Three-way: check WiR
            if wir_regions and i < len(wir_aligned):
                wir_r = wir_aligned[i]
                wir_pc = wir_r.root_pc if wir_r is not None else None
                category = cmp.three_way_classify(our_r.root_pc, their_r.root_pc if their_r else None, wir_pc)
                if category == "music21_dcml_agree":
                    if bir:
                        m21_filtered_bir.append(our_r)
                    else:
                        m21_filtered_nonbir.append(our_r)

    total_2way = len(all_bir_errors_2way) + len(all_nonbir_errors_2way)
    total_m21_filtered = len(m21_filtered_bir) + len(m21_filtered_nonbir)

    print(f"Processed {processed} chorales  ({wir_coverage} with WiR three-way coverage)")
    print(f"Left out: no .music21.json {skipped_no_m21}, failed to load {skipped_load_failed}, "
          f"no regions {skipped_no_regions};  When in Rome load failed {wir_load_failed} "
          f"(processed without three-way regions)")
    print(f"\nTwo-way chord_disagree (disagreement with music21 only; music21 is not ground truth):  {total_2way}")
    print(f"  bassIsRoot=true:  {len(all_bir_errors_2way)} ({100*len(all_bir_errors_2way)/max(1,total_2way):.1f}%)")
    print(f"  bassIsRoot=false: {len(all_nonbir_errors_2way)} ({100*len(all_nonbir_errors_2way)/max(1,total_2way):.1f}%)")
    print(f"\nThree-way music21_dcml_agree (a lower bound on disagreement with the annotation, "
          f"M-S1): {total_m21_filtered}")
    if total_m21_filtered > 0:
        print(f"  bassIsRoot=true:  {len(m21_filtered_bir)} ({100*len(m21_filtered_bir)/max(1,total_m21_filtered):.1f}%)")
        print(f"  bassIsRoot=false: {len(m21_filtered_nonbir)} ({100*len(m21_filtered_nonbir)/max(1,total_m21_filtered):.1f}%)")

    # F-7.2-8: only the three-way set is analyzed. The two-way set is disagreement with music21
    # alone, which says nothing about the annotation (M-S1), so it is never analyzed as errors.
    errors = m21_filtered_bir
    n = len(errors)
    if n == 0:
        print("\nNo three-way bassIsRoot=true case to analyze (no When in Rome coverage, or none "
              "where music21 agrees with the annotation against ours). The two-way set is "
              "disagreement with music21 only and is not analyzed as errors.")
        return

    print(f"\n{'='*70}")
    print(f"DETAILED ANALYSIS: bassIsRoot=true, music21 and the annotation agree against ours (n={n})")
    print(f"{'='*70}")

    # ── Q1: chordScoreMargin distribution ─────────────────────────────────
    # H-7.2-13: a region with no chordScoreMargin (the joint writer emits none, and an empty
    # alternatives list) is counted as absent, never read as margin 0.0.
    with_margin = [r for r in errors if r.chord_score_margin is not None]
    n_absent = n - len(with_margin)
    margins = [r.chord_score_margin for r in with_margin]
    nm = len(margins)

    if nm == 0:
        print(f"\n── chordScoreMargin absent on all {n} regions (this corpus's writer emits none): "
              f"the margin distribution, the margin lines of the summary and the blocker "
              f"analysis are not computed ──")
    else:
        print(f"\n── chordScoreMargin distribution (over the {nm} regions that carry it) ──")
        if n_absent:
            print(f"  chordScoreMargin absent:                {n_absent:4d}  (left out of every margin line)")
        for edge in MARGIN_EDGES:
            k = sum(1 for m in margins if m < edge)
            label = f"margin < {edge:.2f}  {_MARGIN_EDGE_NOTES.get(edge, '')}".rstrip() + ":"
            print(f"  {label:<40} {k:4d}  ({_pct(k, nm)})")
        lo, hi = MARGIN_MODERATE
        k = sum(1 for m in margins if lo <= m < hi)
        label = f"{lo} ≤ margin < {hi}  (moderate):"
        print(f"  {label:<39} {k:4d}  ({_pct(k, nm)})")
        gt_2 = sum(1 for m in margins if m >= MARGIN_CONVINCING)
        label = f"margin >= {MARGIN_CONVINCING:.1f}  (wins convincingly):"
        print(f"  {label:<40} {gt_2:4d}  ({_pct(gt_2, nm)})")

    # ── Q2: best alternative quality ──────────────────────────────────────
    CLEAN = {"Major", "Minor", "Diminished", "HalfDiminished",
             "Dominant7", "Major7", "Minor7", "Diminished7"}
    has_clean_alt = dirty_alt_only = no_alt = 0
    alt_quality_counts: Counter = Counter()

    for r in errors:
        alts = r.alternatives
        if not alts:
            no_alt += 1
            continue
        found_clean = False
        for alt in alts:
            q = _infer_quality(alt.get("chordSymbol", ""))
            alt_quality_counts[q] += 1
            if q in CLEAN:
                found_clean = True
        if found_clean:
            has_clean_alt += 1
        else:
            dirty_alt_only += 1

    print(f"\n── Best alternative quality ──")
    print(f"  Has clean triad/7th alt (fixable):  {has_clean_alt:4d}  ({100*has_clean_alt/n:.1f}%)")
    print(f"  No alternatives listed:             {no_alt:4d}  ({100*no_alt/n:.1f}%)")
    print(f"  Only non-clean alts:                {dirty_alt_only:4d}  ({100*dirty_alt_only/n:.1f}%)")
    print(f"  Top alternative qualities:")
    for q, cnt in alt_quality_counts.most_common(8):
        print(f"    {q:<22} {cnt:4d}")

    # ── Q3: noteCount distribution ─────────────────────────────────────────
    # H-7.2-19: noteCount is a count of pitch classes (the joint writer: distinct pitch classes
    # attacked in the region; the standard writer: the popcount of the region's pitch-class
    # mask). The groups are labeled by that count; whether a one-pitch-class region is an
    # arpeggio, or a three-pitch-class one a chord, is a judgment nothing here validates.
    note_counts: Counter = Counter(r.note_count or 0 for r in errors)
    nc1  = note_counts.get(1, 0)
    nc2  = note_counts.get(2, 0)
    nc3p = sum(v for k, v in note_counts.items() if k >= SUMMARY_MIN_PCS)

    print(f"\n── noteCount distribution ──")
    for nc in sorted(note_counts.keys()):
        print(f"  noteCount={nc}: {note_counts[nc]:4d}  ({100*note_counts[nc]/n:.1f}%)")
    print(f"  -- grouped --")
    print(f"  noteCount=1 (one pitch class):    {nc1:4d}  ({100*nc1/n:.1f}%)")
    print(f"  noteCount=2 (two pitch classes):  {nc2:4d}  ({100*nc2/n:.1f}%)")
    print(f"  noteCount>={SUMMARY_MIN_PCS} (three or more):     {nc3p:4d}  ({100*nc3p/n:.1f}%)")

    # ── Q4: beat position distribution ────────────────────────────────────
    beats = [r.beat for r in errors]
    beat1 = sum(1 for b in beats if abs(b - 1.0) < BEAT_BUCKET_RADIUS)
    beat2 = sum(1 for b in beats if abs(b - 2.0) < BEAT_BUCKET_RADIUS)
    beat3 = sum(1 for b in beats if abs(b - 3.0) < BEAT_BUCKET_RADIUS)
    beat4 = sum(1 for b in beats if abs(b - 4.0) < BEAT_BUCKET_RADIUS)
    other = n - beat1 - beat2 - beat3 - beat4

    print(f"\n── Beat position distribution ──")
    print(f"  Beat 1 (downbeat): {beat1:4d}  ({100*beat1/n:.1f}%)")
    print(f"  Beat 2:            {beat2:4d}  ({100*beat2/n:.1f}%)")
    print(f"  Beat 3:            {beat3:4d}  ({100*beat3/n:.1f}%)")
    print(f"  Beat 4:            {beat4:4d}  ({100*beat4/n:.1f}%)")
    print(f"  Other (offbeats):  {other:4d}  ({100*other/n:.1f}%)")

    # ── Summary ────────────────────────────────────────────────────────────
    # H-7.2-20: these lines count cases by the report edges above (a printed tally; no figure is
    # graded or recorded through them). They say what they count, not that the cases are
    # "targetable" or "likely correct": that would be a judgment nothing here validates.
    print(f"\n{'='*70}")
    print("SUMMARY")
    print(f"{'='*70}")
    print(f"Total bassIsRoot=true cases analyzed:          {n}")
    if nm:
        for edge in SUMMARY_MARGIN_EDGES:
            k = sum(1 for r in with_margin
                    if r.chord_score_margin < edge and (r.note_count or 0) >= SUMMARY_MIN_PCS)
            label = f"margin < {edge}, noteCount >= {SUMMARY_MIN_PCS}:"
            print(f"{label:<47}{k}  ({_pct(k, nm)} of {nm} with a margin)")
    print(f"{'noteCount = 1 (one pitch class):':<47}{nc1}  ({100*nc1/n:.1f}%)")
    if nm:
        label = f"margin >= {MARGIN_CONVINCING}:"
        print(f"{label:<47}{gt_2}  ({_pct(gt_2, nm)} of {nm} with a margin)")

        # Margin histogram
        print(f"\nMargin histogram ({HIST_BIN_WIDTH} bins, over the {nm} regions with a margin):")
        bins = [(i*HIST_BIN_WIDTH, (i+1)*HIST_BIN_WIDTH) for i in range(HIST_BINS)]
        for lo, hi in bins:
            cnt = sum(1 for m in margins if lo <= m < hi)
            bar = '█' * (cnt * 40 // max(1, nm))
            print(f"  [{lo:.2f}, {hi:.2f}): {cnt:4d}  {bar}")
        tail = HIST_BINS * HIST_BIN_WIDTH
        hi_cnt = sum(1 for m in margins if m >= tail)
        if hi_cnt:
            print(f"  [{tail:.2f}, ∞   ): {hi_cnt:4d}")

    if nm == 0:
        return

    # ── Blocker analysis ──────────────────────────────────────────────────
    # Post-ranking inversion correction fires only when:
    #   margin < inversionSuspicionMargin (0.70) AND a clean Major/Minor alt exists.
    # Three distinct reasons it can still fail:
    #   Blocker B: margin >= 0.70 (winner wins on merits even without bass bonus)
    #   Blocker C: margin < 0.70 but no clean alt in results[]
    #   Blocker A: margin < 0.70, clean alt present, but winner has 7th and alt does not
    #              (the seventh-exemption guard in chordanalyzer.cpp's post-ranking inversion
    #              correction — OI-133: the former "~1916-1923" line anchor was stale, the file
    #              is 1610 lines; cited symbol-led to avoid re-drift)
    # INVERSION_SUSPICION_MARGIN is the module-level cross-language copy (see its declaration).
    # Only the regions that carry a margin are attributed (H-7.2-13).
    SEVENTH_QUALITIES = {"Dominant7", "Major7", "Minor7", "HalfDiminished", "Diminished7"}

    blocker_b = blocker_c = blocker_a = other = 0

    def _has_clean_alt(r) -> tuple[bool, dict | None]:
        for alt in (r.alternatives or []):
            q = _infer_quality(alt.get("chordSymbol", ""))
            if q in CLEAN:
                return True, alt
        return False, None

    for r in with_margin:
        margin = r.chord_score_margin
        if margin >= INVERSION_SUSPICION_MARGIN:
            blocker_b += 1
            continue
        clean_present, best_clean_alt = _has_clean_alt(r)
        if not clean_present:
            blocker_c += 1
            continue
        # Should-have-fired — check Blocker A
        winner_has_7th = r.quality in SEVENTH_QUALITIES
        alt_has_7th = '7' in (best_clean_alt or {}).get("chordSymbol", "")
        if winner_has_7th and not alt_has_7th:
            blocker_a += 1
        else:
            other += 1

    should_have_fired = blocker_a + other
    print(f"\n{'='*70}")
    print(f"BLOCKER ANALYSIS (over the {nm} regions with a margin)")
    print(f"{'='*70}")
    print(f"  Margin >= {INVERSION_SUSPICION_MARGIN} (Blocker B, correct suppression): "
          f"  {blocker_b:4d}  ({100*blocker_b/nm:.1f}%)")
    print(f"  No clean alt in results (Blocker C):              "
          f"  {blocker_c:4d}  ({100*blocker_c/nm:.1f}%)")
    print(f"  Should-have-fired total:                          "
          f"  {should_have_fired:4d}  ({100*should_have_fired/nm:.1f}%)")
    if should_have_fired:
        print(f"    of which Blocker A (seventh exemption):       "
              f"  {blocker_a:4d}  ({100*blocker_a/should_have_fired:.1f}%)")
        print(f"    of which other / unclear:                     "
              f"  {other:4d}  ({100*other/should_have_fired:.1f}%)")


if __name__ == "__main__":
    main()
