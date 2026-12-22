#!/usr/bin/env python3
"""
compare_analyses.py — Three-level comparison of batch_analyze output vs music21 output.

For each aligned region pair, classifies agreement as:

  full_agree          root pitch class + quality + Roman numeral all match
  near_agree          music21's chord matches our 2nd or 3rd alternative
  chord_agree_rn_differs   same root + quality, different Roman numeral
                           (extension/inversion labelling difference)
  chord_agree_key_differs  same chord identity, different key context
                           (expected in modulating passages)
  chord_disagree      different root or quality — genuine analysis difference
  unaligned           no corresponding region found (time-range mismatch)

Alignment strategy:
  For each of our regions [startTick, endTick), find the music21 chord with the
  longest overlap with that time span.  If overlap / our_duration >= 0.5 the
  regions are considered aligned.

Usage:
    python tools/compare_analyses.py <ours.json> <music21.json> [--html out.html]
    python tools/compare_analyses.py --help
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, Optional

if TYPE_CHECKING:
    from dcml_parser import DcmlRegion


# ══════════════════════════════════════════════════════════════════════════
# Data types
# ══════════════════════════════════════════════════════════════════════════

@dataclass
class Region:
    measure_number:   int
    beat:             float
    start_tick:       int
    end_tick:         int
    duration:         float
    root_pc:          int
    quality:          str
    chord_symbol:     str
    roman_numeral:    str
    key:              str
    key_confidence:   float
    diatonic_to_key:  Optional[bool]
    alternatives:     list[dict] = field(default_factory=list)
    # Enriched fields (present when JSON was produced by batch_analyze ≥ 5.0)
    chord_score:      Optional[float] = None
    chord_score_margin: Optional[float] = None
    bass_pc:          Optional[int]   = None
    bass_is_root:     Optional[bool]  = None
    note_count:       Optional[int]   = None
    pitch_class_set:  Optional[int]   = None
    key_runner_up:    Optional[dict]  = None   # {"key": str, "confidence": float} or None


@dataclass
class ComparedRegion:
    ours:           Region
    theirs:         Optional[Region]
    category:       str
    notes:          str = ""
    # Three-way DCML fields (populated when --dcml is supplied)
    dcml_region:    Optional[object] = field(default=None, repr=False)  # DcmlRegion | None
    three_way_cat:  str = "no_dcml"


# ══════════════════════════════════════════════════════════════════════════
# Loading helpers
# ══════════════════════════════════════════════════════════════════════════

def _load_region(d: dict) -> Region:
    cs  = d.get("chordScore")
    csm = d.get("chordScoreMargin")
    bpc = d.get("bassPitchClass")
    bir = d.get("bassIsRoot")
    nc  = d.get("noteCount")
    pcs = d.get("pitchClassSet")
    kru = d.get("keyModeRunnerUp")  # dict or None
    return Region(
        measure_number    = d.get("measureNumber", 0),
        beat              = float(d.get("beat", 1.0)),
        start_tick        = int(d.get("startTick", 0)),
        end_tick          = int(d.get("endTick", 0)),
        duration          = float(d.get("duration", 0.0)),
        root_pc           = int(d.get("rootPitchClass", -1)),
        quality           = str(d.get("quality", "Unknown")),
        chord_symbol      = str(d.get("chordSymbol", "")),
        roman_numeral     = str(d.get("romanNumeral", "")),
        key               = str(d.get("key", "")),
        key_confidence    = float(d.get("keyConfidence", 0.0)),
        diatonic_to_key   = d.get("diatonicToKey"),
        alternatives      = list(d.get("alternatives", [])),
        chord_score       = float(cs)  if cs  is not None else None,
        chord_score_margin= float(csm) if csm is not None else None,
        bass_pc           = int(bpc)   if bpc is not None else None,
        bass_is_root      = bool(bir)  if bir is not None else None,
        note_count        = int(nc)    if nc  is not None else None,
        pitch_class_set   = int(pcs)   if pcs is not None else None,
        key_runner_up     = kru if isinstance(kru, dict) else None,
    )


def load_analysis(path: Path) -> tuple[dict, list[Region]]:
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    regions = [_load_region(r) for r in data.get("regions", [])]
    return data, regions


# ══════════════════════════════════════════════════════════════════════════
# Quality normalisation (handles minor differences in string form)
# ══════════════════════════════════════════════════════════════════════════

# The two producers whose quality strings meet here, and what they can actually emit
# (OI-127(a) — the completeness the audit flagged as unproven, established by measurement over
# the committed corpus, 352 stems x 3 presets):
#
#   OURS      batch_analyze qualityToString(ChordQuality) — a TOTAL switch over the enum, so the
#             vocabulary is exactly: Major, Minor, Diminished, Augmented, HalfDiminished,
#             Suspended2, Suspended4, Power, and "Unknown" for the default arm. All 8 named
#             qualities appear in the corpus; "Unknown" does not.
#             tools/tests/test_cross_language_constants.py PARSES that switch and asserts every
#             string it can return is a key below — so a NEW ChordQuality cannot land and pass
#             through this map unnormalised (the silent failure the audit named).
#   music21   Major, Minor, Diminished, Augmented, and "Unknown" (5,856 corpus regions — a
#             sonority music21 resolves a root for but will not name). "Unknown" is NOT mapped
#             here on purpose: it is the no-quality marker, and _quality_matches settles it
#             before normalisation (two unknowns are two abstains, not an agreement).
#
# An unmapped string passes through to itself, which is safe only while both producers spell a
# given quality identically; the parse test above is what keeps that true going forward.
# The lower-case aliases and "dim7" below are emitted by NEITHER producer at HEAD. They are kept
# as accepted spellings, not removed: this map is the comparator's input contract, and a corpus
# or a third producer using those spellings must still normalise correctly rather than pass
# through. ("dim7" -> "Diminished" is a deliberate widening to the triad quality; nothing emits
# it today, so it collapses nothing.)
_QUALITY_NORMALISE = {
    "HalfDiminished": "HalfDiminished",
    "halfdim":        "HalfDiminished",
    "half-diminished":"HalfDiminished",
    "dim7":           "Diminished",
    "Diminished":     "Diminished",
    "diminished":     "Diminished",
    "Augmented":      "Augmented",
    "augmented":      "Augmented",
    "Major":          "Major",
    "major":          "Major",
    "Minor":          "Minor",
    "minor":          "Minor",
    "Suspended2":     "Suspended2",
    "Suspended4":     "Suspended4",
    "Power":          "Power",
}

def _norm_quality(q: str) -> str:
    return _QUALITY_NORMALISE.get(q, q)


# ── Roman numeral normalisation ────────────────────────────────────────────
# Strip extensions (7, 9, M7, add6, …) to compare just the diatonic degree.
# The alternatives are tried in order and the first that matches wins, so the
# longer degree comes before any degree it begins with (VII before VI before V;
# IV before I; III before II before I), and the augmented sixths and N, each its
# own token, come before the degrees (It before I).  With I first, IV, iv and It6
# all read as I (fix plan run 1, piece M2; finding H-7.9-3).
import re as _re
_RN_BASE_PATTERN = _re.compile(r"^(#|b)?(It|Fr|Ger|N|VII|VI|IV|V|III|II|I)", _re.IGNORECASE)


def _rn_base(rn: str) -> str:
    """Extract only the diatonic degree part from a Roman numeral string."""
    m = _RN_BASE_PATTERN.match(rn.strip())
    return m.group(0).upper() if m else rn.upper()


def _rn_base_cased(rn: str) -> str:
    """Extract the diatonic degree part, PRESERVING case.

    DCML and our analyzer both encode chord quality in the Roman-numeral
    case (uppercase = major, lowercase = minor; e.g. DCML "v" = natural-minor
    v, DCML "V" = common-practice raised V).  This sibling of `_rn_base`
    preserves that distinction so a degree-with-quality comparison can be
    made — without losing it to the case-collapsing `.upper()` that
    `_rn_base` applies for music21 alignment.

    Extensions and inversion figures (7, 65, 42, °7, ø7, add6, etc.) are
    stripped — only the bare degree token is kept.  Empty input returns
    an empty string; an unparseable input is passed through stripped.
    """
    s = rn.strip()
    if not s:
        return ""
    m = _RN_BASE_PATTERN.match(s)
    return m.group(0) if m else s


# ══════════════════════════════════════════════════════════════════════════
# Alignment
# ══════════════════════════════════════════════════════════════════════════
# OI-125: measurement-decision tolerances — ONE named home per instrument, with provenance.
# They are NOT fittable scorer constants (→ NOT param_manifest.json rows); they are grading
# conventions of the comparator. NOTE: the robust A-8 grid (compare_rn.grid_score_regions) UNIONS
# boundaries and needs no overlap threshold, so these govern only the batch-stop / secondary-metric /
# oracle-root alignment and theta_fit's fit objective (tools/theta_fit.py calls align_dcml_regions)
# — EXCEPT the extrapolation constant, which sits in the shared tick resolver _dcml_tick_for and
# therefore reaches the a8 path too (established separately, below).
#
# What each value rests on (OI-145 wave-1 instrument-hygiene sweep, 2026-07-13, #19; restated in run 6
# of the fix plan, findings H-7.9-23 and H-7.9-24). ALIGN_OVERLAP_FRACTION is the definition of the
# word "majority" it implements. ALIGN_BEAT_DISTANCE_TOL is a choice, not a derivation. The
# extrapolation constant's RULE is an assumption, stated rather than papered over.

# ── DERIVED, not fitted: 0.5 is what "the same harmonic event" MEANS here. ──────────────
# Two spans (ours, ground-truth) name the same event iff ONE OF THEM SPENDS THE MAJORITY OF ITS
# LIFE INSIDE THE OTHER — and 0.5 is the majority boundary, the only value for which "majority"
# means majority. It is a definition, not a tuned parameter; there is no value to re-derive.
# Two consequences fall out of it, and both are the behavior we want:
#   * When our region is covered by exactly TWO ground-truth regions, the ≥0.5-of-OURS leg ALWAYS
#     succeeds by pigeonhole (two parts of a whole cannot both be under half), so the pair always
#     resolves to the plurality ground-truth region and is never silently dropped.
#   * The OR (either duration, not both) is what makes the test symmetric under a duration
#     mismatch: a short ground-truth chord wholly inside a long over-grabbed region of ours scores
#     1.0 on ITS side, so a segmentation over-grab is still aligned and still GRADED (as an error)
#     rather than escaping the metric as "unaligned". Requiring BOTH halves would let over-grab
#     regions vanish from the denominator — i.e. flatter the score.
# The pair that is REFUSED is the one where neither span is mostly inside the other: an edge-
# straddling overlap, which is precisely not the same event.
ALIGN_OVERLAP_FRACTION = 0.5

# ── A CHOICE, not a derivation: the legacy beat-snap matcher's reach. ───────────────────
# The beat-snap mode matches our region to the ground-truth row of the same measure at the smallest
# |beat| distance (the argmin at the call site), and admits the match only within this distance.
# The tolerance never changes WHICH row a region matches — the argmin already picks the nearest —
# it only decides whether a nearest row more than half a beat away counts as matched. The rows do
# not lie on a one-beat grid (they sit at harmonic changes, fractional beats included), so no grid
# spacing fixes the value: 0.5 is a choice, and its derivation is not recorded (finding H-7.9-23).
# It reaches only the beat-snap mode, which no graded figure uses (DEFAULT_DCML_MATCH_MODE is
# "time-overlap"); rerun_dcml_comparison prints a legacy beat-snap column beside it.
ALIGN_BEAT_DISTANCE_TOL = 0.5

# ── The LAST RESORT when a stem's measure length cannot be derived at all. See OI-125. ──
# _dcml_tick_for EXTRAPOLATES a ground-truth (measure, beat) onset that lies beyond the outermost
# measure our regions anchor (a label with no abs_tick: since OI-390 only parse_rntxt_file used
# directly — load_wir_regions places every label it returns) — overwhelmingly the pickup
# (anacrusis) measure, which DCML numbers 0 while our regions start at measure 1, plus a few
# trailing measures our segmentation leaves unanchored. It used to hard-code 4/4 there, which is
# simply WRONG for any other meter — a 3/4 pickup at beat 3 would be placed a full beat early.
#
# FIXED 2026-07-13 (OI-125, user-ratified): the extrapolation now uses the measure length DERIVED
# from each stem's own anchors (_derive_ticks_per_measure), the same quantity the INTERPOLATION
# branch already derives from the two anchors it sits between. The resolver is therefore
# meter-correct for the non-4/4 repertoire we plan to add (OI-38/OI-39), and byte-identical on
# today's corpus: measured before the edit over all three presets, the branch fires 162 times
# across 15 stems and the derived measure length is exactly 4.0 beats on EVERY firing, so every
# resolved tick is unchanged (proven again by the establishment battery afterwards).
#
# This constant survives ONLY as the last resort for a stem whose anchors cannot yield a measure
# length at all (fewer than two anchored measures — i.e. every analyzer region of the piece falls
# inside a single measure). Measured over the committed corpus: 0 of 352 stems on any preset, so
# the branch never fires today; it exists so an underivable stem still resolves its onset rather
# than silently dropping the ground-truth row from the denominator (#12).
# NOT ESTABLISHED (finding H-7.9-24): its value is the ASSUMPTION of a 4/4 measure — no fit,
# definition or measurement fixes it, and on the branch it serves it is used, not checked.
# tools/tests/test_compare_analyses_guards.py drives that branch so its arithmetic is pinned.
EXTRAPOLATION_BEATS_PER_MEASURE = 4


def _overlap(a_start: int, a_end: int, b_start: int, b_end: int) -> int:
    return max(0, min(a_end, b_end) - max(a_start, b_start))


def _largest_overlap(start: int, end: int,
                     spans: list[tuple[int, int]]) -> tuple[Optional[int], int]:
    """THE ONE largest-overlap search (finding H-7.9-29, #6): the index of the span in `spans`
    that overlaps [start, end) longest, and that overlap; (None, 0) when none overlaps at all.
    The first span reaching the maximum wins (a later span must overlap STRICTLY longer). A span
    that is empty or unresolved (end <= start, the (-1, -1) of an unplaced ground-truth row)
    overlaps nothing, so it is never chosen."""
    best_i: Optional[int] = None
    best_ov = 0
    for i, (s, e) in enumerate(spans):
        if e <= s:
            continue
        ov = _overlap(start, end, s, e)
        if ov > best_ov:
            best_ov = ov
            best_i = i
    return best_i, best_ov


def _majority_paired(overlap: int, dur_a: int, dur_b: int) -> bool:
    """THE ONE pairing test (finding H-7.9-29, #6): two spans name the same event iff their
    overlap covers at least ALIGN_OVERLAP_FRACTION of EITHER span's duration (lenient OR)."""
    return ((dur_a > 0 and overlap / dur_a >= ALIGN_OVERLAP_FRACTION)
            or (dur_b > 0 and overlap / dur_b >= ALIGN_OVERLAP_FRACTION))


def align_regions(ours: list[Region], theirs: list[Region]) -> list[tuple[Region, Optional[Region]]]:
    """
    For each of our regions, find the `theirs` region with the longest tick
    overlap.  A pair is aligned iff the overlap covers ≥50% of *either*
    region's duration (lenient OR — a sub-beat region fully contained in a
    longer `theirs` region stays aligned, and a `theirs` region fully
    contained in our region also stays aligned).
    """
    aligned: list[tuple[Region, Optional[Region]]] = []
    their_spans = [(t.start_tick, t.end_tick) for t in theirs]

    for our in ours:
        our_dur = our.end_tick - our.start_tick
        bi, best_overlap = _largest_overlap(our.start_tick, our.end_tick, their_spans)
        if bi is not None and our_dur > 0 and _majority_paired(
                best_overlap, our_dur, their_spans[bi][1] - their_spans[bi][0]):
            aligned.append((our, theirs[bi]))
        else:
            aligned.append((our, None))

    return aligned


# ══════════════════════════════════════════════════════════════════════════
# Classification
# ══════════════════════════════════════════════════════════════════════════

def roots_agree(ours_root_pc: Optional[int], gt_root_pc: Optional[int]) -> bool:
    """The ONE "does our root equal the ground-truth root" decision (OI-52).

    Every graded surface routes its OURS-vs-ground-truth root comparison through here —
    the governing hard stop (a8_rebaseline_measure), the robust-unit grid (compare_rn),
    and this module's _roots_match, three_way_classify, dcml_direct and dcml_anchored.
    (three_way_classify's music21-vs-DCML leg deliberately does NOT route through here:
    that is a corroborator-vs-GT comparison, not ours-vs-GT, and the convention below is
    about OUR abstain.) The comparison itself is one line; what must not be re-decided
    per site is THE ABSTAIN CONVENTION (OI-33), which is the whole reason this exists:

      • OURS abstained (root_pc is None) against a resolved ground-truth root counts
        as a DISAGREEMENT — None != int. This is what makes the root metric
        non-abstention-reducible: declining the hard slices cannot flatter it.
      • The GROUND TRUTH having no resolvable root is a SCOREABILITY question, not an
        equality one, and each caller settles it before calling: compare_rn.classify_pair
        drops the pair (so a8, which skips a cell whose pair is None, never sees one),
        and compare_rn's root_agree denominator guards `if dr.root_pc is not None`.
        compare_analyses.classify does not guard, so a both-abstained pair would read
        here as a match — measured over the committed corpus (352 stems x 3 presets,
        33,296 aligned pairs) that case does not occur even once, on either leg, so the
        four sites agree in practice as well as in intent.

    A convention held only by prose, re-implemented at four `==` sites, is exactly the
    construction that let two copies of the KEY parser drift into different readings of
    the same modes (OI-132's discovery D2) — where folding them moved a graded figure.
    Folding this one moved nothing: the expression is unchanged, so every site's verdict
    is identical by construction, which the a8 hard-stop diff confirms (+0/-0, all presets).
    """
    return ours_root_pc == gt_root_pc


def _unresolved_root(root_pc) -> bool:
    """A region with NO resolved root. The .ours.json / .music21.json schema spells that -1,
    not null, and _load_region's default is -1 too — so an absent root arrives here as a
    NEGATIVE INT, never as the None the OI-52 abstain convention is written in (OI-127(b))."""
    return root_pc is None or root_pc < 0


def _roots_match(ours: Region, theirs: Region) -> bool:
    # Without this guard the -1 sentinel compares EQUAL to itself, so two rootless regions
    # would score as a chord AGREEMENT — a false agreement manufactured by the sentinel, and
    # one that flatters the metric (OI-127(b)). An unresolved root on EITHER side is settled
    # here the way compare_rn.classify_pair settles it: not an agreement. Byte-identical at
    # HEAD — measured over the committed corpus (352 stems x 3 presets, 33,296 aligned pairs,
    # the same denominator roots_agree cites) an unresolved root occurs on NEITHER side, 0
    # times, so this guard fires on no real pair. It makes the false agreement structurally
    # impossible instead of merely empirically absent (#19).
    if _unresolved_root(ours.root_pc) or _unresolved_root(theirs.root_pc):
        return False
    return roots_agree(ours.root_pc, theirs.root_pc)


def _quality_matches(ours: Region, theirs: Region) -> bool:
    # "Unknown" is the NO-QUALITY marker on both sides — music21 emits it for a sonority it
    # cannot name (5,856 corpus regions), and _load_region defaults to it when the field is
    # absent. Two unknowns are two abstains, not an agreement; without this guard they would
    # normalise to the same string and match (the OI-127(a) sibling of the root sentinel).
    # Byte-identical at HEAD: OUR side never emits "Unknown" over the committed corpus (its
    # vocabulary is the 8 strings qualityToString() can return, none of them Unknown), so the
    # both-unknown pair occurs 0 times.
    if ours.quality == "Unknown" or theirs.quality == "Unknown":
        return False
    return _norm_quality(ours.quality) == _norm_quality(theirs.quality)


def _chord_matches(ours: Region, theirs: Region) -> bool:
    return _roots_match(ours, theirs) and _quality_matches(ours, theirs)


def _rn_matches(ours: Region, theirs: Region) -> bool:
    return _rn_base(ours.roman_numeral) == _rn_base(theirs.roman_numeral)


# music21's key string, as music21_batch writes it (str(Key)): a tonic letter, its accidentals
# ('#' sharp, '-' flat), a space and the mode — 'E major', 'b minor', 'E- major'.
_M21_KEY_RE = _re.compile(r'^([A-Ga-g])([#-]*)\s+(major|minor)$')


def _key_tonic_pc(key_str: str) -> Optional[int]:
    """The tonic pitch class a key string names, read under the format its producer writes
    (findings F-7.9-6 and H-7.9-15; M-S23: a key is read into its values, not compared as text).

      * music21's format ('G major', 'b minor', 'E- major'): read by _M21_KEY_RE.
      * ours ('Gmaj', 'Amin', 'DDor', 'F♯maj'): compare_rn._our_key_tonic, the ONE key-string
        reduction every graded surface reads (so the five dominant-family modes give their
        parent collection's tonic, OI-132, as they do everywhere else).
    None when the string names no tonic under either format."""
    if not key_str:
        return None
    s = key_str.strip()
    import compare_rn as crn   # deferred: compare_rn imports this module at load
    m = _M21_KEY_RE.match(s)
    if m:
        acc = m.group(2)
        return (crn._KB_NOTE_OURS[m.group(1).upper()] + acc.count('#') - acc.count('-')) % 12
    tonic, _ = crn._our_key_tonic(s)
    return tonic


def _key_matches(ours: Region, theirs: Region) -> bool:
    """Same tonic, the mode left aside (this tool's own intent: chord_agree_key_differs is a
    chord agreement under a different key context).  Each key string is read into its tonic
    pitch class by _key_tonic_pc.  Before finding F-7.9-6 the first whitespace token of each
    string was compared as text: ours 'gmaj' against music21's 'g' never matched, so
    chord_agree_rn_differs could not occur on the two producers' outputs.  A key that names
    no tonic matches nothing."""
    tonic = _key_tonic_pc(ours.key)
    return tonic is not None and tonic == _key_tonic_pc(theirs.key)


def _matches_alternative(theirs: Region, ours: Region) -> bool:
    """Returns True if music21's chord matches one of our alternatives (indices 1-2).

    The match is the full-agreement path's own chord identity (_chord_matches: the
    unresolved-root guard and the Unknown-quality guard included), applied to the
    alternative, so near_agree can never credit a pair the full-agreement path refuses
    (finding H-7.9-10).  An alternative entry without `rootPitchClass` or `quality` is
    below BUILD_AND_TEST.md's output-schema floor for the batch tool: it RAISES instead of
    reading as root -99 / quality "", which silently turned every near_agree back into
    chord_disagree (finding H-7.9-11)."""
    for alt in ours.alternatives:
        missing = [f for f in ("rootPitchClass", "quality") if f not in alt]
        if missing:
            raise ValueError(
                f"alternative entry at m{ours.measure_number} beat {ours.beat} lacks "
                f"{', '.join(missing)}: the .ours.json is below the batch tool's output-schema "
                f"floor (BUILD_AND_TEST.md), so near_agree cannot be measured on it")
        alt_region = Region(
            measure_number=ours.measure_number, beat=ours.beat,
            start_tick=ours.start_tick, end_tick=ours.end_tick, duration=ours.duration,
            root_pc=int(alt["rootPitchClass"]), quality=str(alt["quality"]),
            chord_symbol="", roman_numeral="", key="", key_confidence=0.0,
            diatonic_to_key=None)
        if _chord_matches(alt_region, theirs):
            return True
    return False


def classify(ours: Region, theirs: Optional[Region]) -> ComparedRegion:
    if theirs is None:
        return ComparedRegion(ours=ours, theirs=theirs, category="unaligned")

    if _chord_matches(ours, theirs):
        if _rn_matches(ours, theirs):
            return ComparedRegion(ours=ours, theirs=theirs, category="full_agree")
        if _key_matches(ours, theirs):
            return ComparedRegion(ours=ours, theirs=theirs, category="chord_agree_rn_differs",
                                  notes=f"ours={ours.roman_numeral} theirs={theirs.roman_numeral}")
        return ComparedRegion(ours=ours, theirs=theirs, category="chord_agree_key_differs",
                              notes=f"ours_key={ours.key} theirs_key={theirs.key}")

    # Primary chord differs — check alternatives
    if _matches_alternative(theirs, ours):
        return ComparedRegion(ours=ours, theirs=theirs, category="near_agree",
                              notes="music21 matches our 2nd/3rd candidate")

    return ComparedRegion(
        ours=ours, theirs=theirs, category="chord_disagree",
        notes=(f"ours={ours.chord_symbol}({ours.root_pc}) "
               f"theirs={theirs.chord_symbol}({theirs.root_pc})")
    )


# ══════════════════════════════════════════════════════════════════════════
# Summary statistics
# ══════════════════════════════════════════════════════════════════════════

CATEGORIES = [
    "full_agree",
    "near_agree",
    "chord_agree_rn_differs",
    "chord_agree_key_differs",
    "chord_disagree",
    "unaligned",
]

def summarize(compared: list[ComparedRegion]) -> dict[str, int]:
    counts: dict[str, int] = {c: 0 for c in CATEGORIES}
    for cr in compared:
        counts[cr.category] = counts.get(cr.category, 0) + 1
    return counts


def agreement_rate(counts: dict[str, int]) -> float:
    """Fraction of regions that are full_agree or near_agree."""
    total = sum(counts.values())
    if total == 0:
        return 0.0
    agreed = counts.get("full_agree", 0) + counts.get("near_agree", 0)
    return agreed / total


def chord_identity_agreement(counts: dict[str, int]) -> tuple[int, float]:
    """Root + quality agreement regardless of key context.

    Returns (count, rate) where rate is over aligned regions only
    (excludes unaligned).  This is the most diagnostically meaningful
    figure when comparing against a tool that uses a different key-detection
    algorithm (e.g. music21's global Krumhansl-Schmuckler vs our local window).
    """
    total_aligned = sum(counts.values()) - counts.get("unaligned", 0)
    if total_aligned == 0:
        return 0, 0.0
    agreed = (counts.get("full_agree", 0)
              + counts.get("chord_agree_rn_differs", 0)
              + counts.get("chord_agree_key_differs", 0))
    return agreed, (agreed / total_aligned)


# ══════════════════════════════════════════════════════════════════════════
# Three-way comparison (ours vs music21 vs DCML)
# ══════════════════════════════════════════════════════════════════════════

THREE_WAY_CATEGORIES = [
    "all_agree",
    "dcml_ours_agree",
    "music21_dcml_agree",
    "all_differ",
    "no_dcml",
]

def three_way_classify(ours_root_pc: Optional[int],
                        theirs_root_pc: Optional[int],
                        dcml_root_pc: Optional[int]) -> str:
    """
    Classify a three-way comparison by root pitch class agreement.
    Returns one of:
      'all_agree'              — all three match
      'dcml_ours_agree'        — DCML + ours match, music21 differs
      'music21_dcml_agree'     — music21 + DCML match, ours differs
      'all_differ'             — all three disagree
      'no_dcml'                — DCML data not available for this region

    music21's output is an algorithm's, not ground truth (M-S1).  Ours disagrees with the
    human annotation in BOTH 'music21_dcml_agree' and 'all_differ'; the first, filtered by
    music21, is therefore a LOWER BOUND on our disagreement with the annotation, never the
    count of our errors (finding F-7.9-4).
    """
    if dcml_root_pc is None:
        return 'no_dcml'
    if ours_root_pc is None or theirs_root_pc is None:
        return 'no_dcml'
    ours_dcml   = roots_agree(ours_root_pc, dcml_root_pc)          # OI-52
    # NOT roots_agree: this is music21 against DCML — a corroborator-vs-GT comparison,
    # not OURS-vs-GT — and the helper's abstain convention is about OUR abstain. Both
    # legs are guaranteed non-None here anyway (the two guards above).
    theirs_dcml = (theirs_root_pc == dcml_root_pc)
    if ours_dcml and theirs_dcml:
        return 'all_agree'
    if ours_dcml and not theirs_dcml:
        return 'dcml_ours_agree'
    if theirs_dcml and not ours_dcml:
        return 'music21_dcml_agree'
    return 'all_differ'


def _extract_mode(key_str: str) -> str:
    """Extract mode abbreviation from key string like 'Gmaj', 'ADor', 'F#Mixolyd'.

    Split by compare_rn's tonic/suffix reading of our key strings (its _KB_OURS_TONIC_RE after
    its one accidental normalization), not by a pattern of this file's own (finding H-7.9-15):
    'AMix♭6' gives 'Mixb6'.  A string it cannot split is returned as it is."""
    import compare_rn as crn   # deferred: compare_rn imports this module at load
    m = crn._KB_OURS_TONIC_RE.match(crn._ascii_accidentals(key_str.strip()))
    return m.group(2) if m and m.group(2) else key_str


# ── DCML region matching ──────────────────────────────────────────────────
# Two matching modes are supported:
#   "time-overlap" (default): convert DCML (measure, beat) onsets to ticks
#       using the analyzer regions' (measure, beat, start_tick) anchors, treat
#       each DCML region as spanning [start_tick, next_dcml.start_tick), and
#       match each of our regions to the DCML region with the maximum tick
#       overlap.  A pair is aligned iff the overlap covers ≥50% of *either*
#       region's duration (lenient OR — a sub-beat region fully contained in
#       a longer DCML region is still aligned).
#   "beat-snap" (legacy): match by smallest |Δbeat| within the same measure,
#       tolerance 0.5 beats.  Retained as a backward-compat flag.
#
# The time-overlap mode is needed because Iters 72/73/83 introduced sub-beat
# region boundaries that DCML's beat-anchored annotations cannot reach, so
# beat-snap silently flagged genuinely-correct regions as unaligned.

DEFAULT_DCML_MATCH_MODE = "time-overlap"
DCML_MATCH_MODES = ("time-overlap", "beat-snap")


def _median(values: list[float]) -> float:
    if not values:
        return 0.0
    s = sorted(values)
    n = len(s)
    return s[n // 2] if n % 2 else 0.5 * (s[n // 2 - 1] + s[n // 2])


def _infer_ticks_per_beat(ours_regions: list[Region]) -> float:
    """Estimate ticks per QUARTER NOTE from analyzer region durations (median).

    The region's `duration` is written in quarter notes, so the value is ticks per quarter,
    whatever the meter.  Each caller reads it as ticks per BEAT (finding H-7.9-21), which holds
    only where the beat it multiplies is a quarter note:
      * _build_measure_anchors: our regions' beats are quarter-note beats (batch_analyze.cpp,
        as finding H-7.9-22 reads it) — holds;
      * _dcml_tick_for: a RomanText beat is in the meter's beat unit (a half note in 3/2) —
        does NOT hold.  _dcml_time_spans calls _dcml_tick_for only for a label without
        abs_tick: load_wir_regions places every When in Rome label it returns from the score
        (abs_tick, OI-390), so no When in Rome label read through it reaches this role; a TSV
        row reaches it only when its quarterbeats cell is empty (its `beat` is then read as
        written by dcml_parser, whose unit this file does not re-derive);
      * EXTRAPOLATION_BEATS_PER_MEASURE * value: a 4/4 measure in quarter notes — the stated
        assumption of that last resort.
    The name is kept because tools outside this file import it."""
    samples = [
        (r.end_tick - r.start_tick) / r.duration
        for r in ours_regions
        if r.duration > 0 and r.end_tick > r.start_tick
    ]
    return _median(samples) if samples else 480.0


def _build_measure_anchors(ours_regions: list[Region],
                            tpb: float) -> dict[int, int]:
    """
    For each measure_number observed in the analyzer regions, derive the tick
    at beat 1 of that measure.  Uses the region with the smallest beat in
    each measure as anchor:
        measure_start_tick = region.start_tick - (region.beat - 1) * tpb.
    """
    anchors: dict[int, tuple[int, float]] = {}
    for r in ours_regions:
        cur = anchors.get(r.measure_number)
        if cur is None or r.beat < cur[1]:
            anchors[r.measure_number] = (r.start_tick, r.beat)
    return {m: int(round(at - (ab - 1) * tpb)) for m, (at, ab) in anchors.items()}


def _derive_ticks_per_measure(measure_starts: dict[int, int]) -> Optional[float]:
    """Derive one measure's length in ticks from the stem's own measure anchors (OI-125).

    Each pair of consecutive anchored measures gives a measure length: the tick distance
    between them divided by the number of measures between them.  The median over those
    pairs is the piece's measure length — robust to the two anchors that are legitimately
    shorter than a measure (a pickup, and a final measure our segmentation truncates).
    Returns None when fewer than two measures are anchored, in which case no measure length
    is derivable from the anchors at all.
    """
    ms = sorted(measure_starts)
    spans = [(measure_starts[b] - measure_starts[a]) / (b - a)
             for a, b in zip(ms, ms[1:]) if b > a]
    return _median(spans) if spans else None


DCML_TICK_BRANCHES = ("unresolved", "anchor", "interpolate", "extrapolate")


def _dcml_tick_branch(measure: int, measure_starts: dict[int, int],
                      ) -> tuple[str, Optional[int], Optional[int]]:
    """Which branch _dcml_tick_for takes for a label in `measure`, with the nearest anchored
    measures before and after it: (branch, prev_m, next_m), the branch one of
    DCML_TICK_BRANCHES.  The one statement of the resolver's branch order (finding H-7.7-30):
    _dcml_tick_for dispatches on it, and a tool that counts the branches calls it instead of
    typing the order again.
      'unresolved'  — no measure is anchored;
      'anchor'      — the label's own measure is anchored (prev_m, next_m None);
      'interpolate' — anchored measures lie on both sides;
      'extrapolate' — anchored measures lie on one side only (beyond the outermost anchor)."""
    if not measure_starts:
        return "unresolved", None, None
    if measure in measure_starts:
        return "anchor", None, None
    prev_m = max((m for m in measure_starts if m < measure), default=None)
    next_m = min((m for m in measure_starts if m > measure), default=None)
    if prev_m is not None and next_m is not None and next_m > prev_m:
        return "interpolate", prev_m, next_m
    return "extrapolate", prev_m, next_m


def _dcml_tick_for(measure: int, beat: float,
                   measure_starts: dict[int, int],
                   tpb: float) -> Optional[int]:
    """Convert a DCML (measure, beat) onset to a tick.  Linearly interpolates
    across measures with no analyzer-region anchor, and extrapolates beyond the
    outermost anchor using the measure length derived from the stem's anchors.
    The branch is _dcml_tick_branch's."""
    branch, prev_m, next_m = _dcml_tick_branch(measure, measure_starts)
    if branch == "unresolved":
        return None
    if branch == "anchor":
        return int(round(measure_starts[measure] + (beat - 1) * tpb))
    if branch == "interpolate":
        prev_t = measure_starts[prev_m]
        next_t = measure_starts[next_m]
        tick_per_measure = (next_t - prev_t) / (next_m - prev_m)
        m_start = prev_t + (measure - prev_m) * tick_per_measure
        return int(round(m_start + (beat - 1) * tpb))
    # Beyond the outermost anchor: the stem's OWN measure length, not an assumed meter
    # (OI-125).  EXTRAPOLATION_BEATS_PER_MEASURE is the last resort for a stem too thinly
    # anchored to derive one — see its definition.
    derived = _derive_ticks_per_measure(measure_starts)
    tick_per_measure = (derived if derived is not None
                        else EXTRAPOLATION_BEATS_PER_MEASURE * tpb)
    if prev_m is not None:
        return int(round(measure_starts[prev_m]
                         + (measure - prev_m) * tick_per_measure
                         + (beat - 1) * tpb))
    if next_m is not None:
        return int(round(measure_starts[next_m]
                         - (next_m - measure) * tick_per_measure
                         + (beat - 1) * tpb))
    return None


def _dcml_time_spans(ours_regions: list[Region],
                     dcml_regions: list) -> list[tuple[int, int]]:
    """
    Compute (start_tick, end_tick) for each DCML region.  Each region's
    end_tick is the start_tick of the next DCML region (or the piece's end
    tick).  Spans where the start tick cannot be resolved come back as (-1,-1).
    """
    if not dcml_regions or not ours_regions:
        return []
    tpb = _infer_ticks_per_beat(ours_regions)
    measure_starts = _build_measure_anchors(ours_regions, tpb)
    piece_end = max(r.end_tick for r in ours_regions) if ours_regions else 0
    # Prefer the exact absolute tick the TSV parser derived from the
    # `quarterbeats` column (audit P0/L4.1), or that dcml_parser.load_wir_regions
    # placed from the stem's score (the When-in-Rome path, OI-390) — it is
    # pickup-aware and needs no measure-anchor reconstruction.  Fall back to the
    # measure-anchor rebuild for labels without abs_tick (parse_rntxt_file used
    # directly; load_wir_regions never returns one, OI-390).
    starts: list[Optional[int]] = [
        dr.abs_tick if getattr(dr, 'abs_tick', None) is not None
        else _dcml_tick_for(dr.measure_number, dr.beat, measure_starts, tpb)
        for dr in dcml_regions
    ]
    spans: list[tuple[int, int]] = []
    for i, s in enumerate(starts):
        if s is None:
            spans.append((-1, -1))
            continue
        end = piece_end
        for j in range(i + 1, len(starts)):
            if starts[j] is not None and starts[j] > s:
                end = starts[j]
                break
        spans.append((s, max(end, s)))
    return spans


def _best_dcml_match_by_overlap(our: Region,
                                 dcml_regions: list,
                                 dcml_spans: list[tuple[int, int]],
                                 ) -> Optional[object]:
    """Return the DCML region with maximum tick overlap with `our`, aligned
    iff the overlap covers ≥50% of *either* region's duration (lenient OR)."""
    our_dur = our.end_tick - our.start_tick
    if our_dur <= 0:
        return None
    # A span that starts before tick 0 (an onset extrapolated before the first anchored measure)
    # or is unresolved ((-1, -1), _dcml_time_spans) is never matched here: it is passed as an
    # empty span, which _largest_overlap skips — the former `ds < 0 or de <= ds` skip, unchanged.
    spans = [(ds, de) if ds >= 0 else (0, 0) for (ds, de) in dcml_spans[:len(dcml_regions)]]
    bi, best_ov = _largest_overlap(our.start_tick, our.end_tick, spans)
    if bi is None:
        return None
    if _majority_paired(best_ov, our_dur, spans[bi][1] - spans[bi][0]):
        return dcml_regions[bi]
    return None


def align_dcml_regions(ours_regions: list[Region],
                        dcml_regions: list,
                        mode: str = DEFAULT_DCML_MATCH_MODE,
                        ) -> list[Optional[object]]:
    """
    For each of our regions, return the matching DCML region (or None).

    mode = "time-overlap" (default): best tick-overlap match, lenient OR-50%.
    mode = "beat-snap"   (legacy):   smallest |Δbeat| within same measure,
                                     tolerance 0.5 beats.
    """
    if mode not in DCML_MATCH_MODES:
        # Finding H-7.9-32: any other string used to fall through to beat-snap silently.
        raise ValueError(f"unknown DCML match mode {mode!r}; expected one of {DCML_MATCH_MODES}")
    if mode == "time-overlap":
        spans = _dcml_time_spans(ours_regions, dcml_regions)
        if not spans:
            return [None] * len(ours_regions)
        return [_best_dcml_match_by_overlap(our, dcml_regions, spans)
                for our in ours_regions]

    # ── beat-snap (legacy) ────────────────────────────────────────────────
    result: list[Optional[object]] = []
    for our in ours_regions:
        best = None
        best_dist = float('inf')
        for dr in dcml_regions:
            if dr.measure_number != our.measure_number:
                continue
            dist = abs(dr.beat - our.beat)
            if dist < best_dist and dist <= ALIGN_BEAT_DISTANCE_TOL:
                best_dist = dist
                best = dr
        result.append(best)
    return result


# ══════════════════════════════════════════════════════════════════════════
# Direct two-way comparison: ours vs any DCML-format reference
# Used for corpora where music21 is not available (e.g. ABC Beethoven).
# ══════════════════════════════════════════════════════════════════════════

@dataclass
class DcmlDirectResult:
    """Result of a direct two-way comparison between our analysis and a DCML source."""
    ours:       Region
    dcml:       Optional[object]   # DcmlRegion | None
    category:   str                # 'dcml_agree' | 'dcml_disagree' | 'unaligned'
    # Case-sensitive Roman-numeral-degree agreement (e.g. DCML "V" vs ours
    # "V"); None when there is no aligned DCML row or either side's RN is
    # empty / unparseable.  Reported independently of `category` — a chord
    # whose root_pc matches DCML may still have a different RN base (e.g.
    # our key context differs from DCML's local key), and conversely the
    # RN base may match while root_pc differs (uncommon, usually a fifths
    # offset that the histogram-based root match happens to forgive).
    rn_agree:   Optional[bool] = None


def compare_ours_vs_dcml_direct(
        ours_regions: list[Region],
        dcml_regions: list,
        mode: str = DEFAULT_DCML_MATCH_MODE,
) -> list[DcmlDirectResult]:
    """
    Direct two-way comparison of our regions against DCML annotations.
    Uses `align_dcml_regions(mode=...)` to pair each of our regions with at
    most one DCML region.  Category:

      dcml_agree     — root pitch class matches
      dcml_disagree  — root pitch class differs (genuine analysis difference)
      unaligned      — no DCML region matched

    `rn_agree` is populated alongside `category` whenever an aligned DCML
    region with a non-empty Roman numeral is found; the comparison is on the
    case-sensitive degree base (see `_rn_base_cased`).
    """
    matches = align_dcml_regions(ours_regions, dcml_regions, mode=mode)
    results: list[DcmlDirectResult] = []
    for ours, dr in zip(ours_regions, matches):
        rn_agree: Optional[bool] = None
        if dr is not None:
            dcml_rn = _rn_base_cased(getattr(dr, 'roman_numeral', '') or '')
            ours_rn = _rn_base_cased(ours.roman_numeral or '')
            if dcml_rn and ours_rn:
                rn_agree = (dcml_rn == ours_rn)
        if dr is None:
            results.append(DcmlDirectResult(ours=ours, dcml=None, category='unaligned',
                                             rn_agree=rn_agree))
        elif dr.root_pc is not None and roots_agree(ours.root_pc, dr.root_pc):   # OI-52
            results.append(DcmlDirectResult(ours=ours, dcml=dr, category='dcml_agree',
                                             rn_agree=rn_agree))
        else:
            results.append(DcmlDirectResult(ours=ours, dcml=dr, category='dcml_disagree',
                                             rn_agree=rn_agree))
    return results


# ── DCML-anchored matching ────────────────────────────────────────────────
# Inverts the iteration: walks every DCML annotation and picks the single
# best of our regions for it (largest tick overlap).  Answers the question
# "for each chord DCML annotates, did we get it right?" — closer in intent
# to what the old beat-snap numbers tried to measure, but without the
# sampling bias (every DCML annotation counts, not just the ones where one
# of our regions happens to land near the beat).

@dataclass
class DcmlAnchoredResult:
    """One result row per DCML annotation."""
    dcml:       object                 # DcmlRegion
    ours:       Optional[Region]       # best-overlapping ours region (or None)
    category:   str                    # 'dcml_agree' | 'dcml_disagree' | 'no_ours_coverage'
    # Case-sensitive Roman-numeral-degree agreement (e.g. DCML "V" vs ours
    # "V").  None when either side's RN is empty / unparseable, or when no
    # ours region overlaps this DCML annotation.  Reported independently of
    # `category` so the two signals can be cross-tabulated.
    rn_agree:   Optional[bool] = None


def compare_dcml_anchored(
        ours_regions: list[Region],
        dcml_regions: list,
) -> list[DcmlAnchoredResult]:
    """
    DCML-anchored time-overlap comparison.  For each DCML annotation, find
    the ours region with the largest tick overlap of its span and compare
    root pitch class.  No alignment threshold is applied — every DCML
    annotation is counted, and 'no_ours_coverage' is only emitted when
    literally zero overlap exists.

    The `rn_agree` field on each row is populated with the case-sensitive
    Roman-numeral-degree agreement (see `_rn_base_cased`) whenever there is
    ours coverage and both sides have a parseable Roman numeral.
    """
    if not ours_regions or not dcml_regions:
        return [
            DcmlAnchoredResult(dcml=dr, ours=None, category='no_ours_coverage')
            for dr in dcml_regions
        ]
    spans = _dcml_time_spans(ours_regions, dcml_regions)
    ours_spans = [(r.start_tick, r.end_tick) for r in ours_regions]
    out: list[DcmlAnchoredResult] = []
    for dr, (ds, de) in zip(dcml_regions, spans):
        if ds < 0 or de <= ds:
            out.append(DcmlAnchoredResult(dcml=dr, ours=None,
                                           category='no_ours_coverage'))
            continue
        bi, _ = _largest_overlap(ds, de, ours_spans)
        best = ours_regions[bi] if bi is not None else None
        if best is None:
            out.append(DcmlAnchoredResult(dcml=dr, ours=None,
                                           category='no_ours_coverage'))
            continue
        rn_agree: Optional[bool] = None
        dcml_rn = _rn_base_cased(getattr(dr, 'roman_numeral', '') or '')
        ours_rn = _rn_base_cased(best.roman_numeral or '')
        if dcml_rn and ours_rn:
            rn_agree = (dcml_rn == ours_rn)
        if dr.root_pc is not None and roots_agree(best.root_pc, dr.root_pc):   # OI-52
            out.append(DcmlAnchoredResult(dcml=dr, ours=best,
                                           category='dcml_agree',
                                           rn_agree=rn_agree))
        else:
            out.append(DcmlAnchoredResult(dcml=dr, ours=best,
                                           category='dcml_disagree',
                                           rn_agree=rn_agree))
    return out


def _numeral_and_bass_tallies(results: list) -> dict:
    """THE ONE tally both summaries publish from rows carrying `category` ('dcml_agree' /
    'dcml_disagree' / other), `rn_agree` (True / False / None) and `ours` (finding H-7.9-40, #6:
    dcml_anchored_summarize and dcml_direct_summarize held copied code, so their two published
    figure sets could drift apart).  Every row of either kind that is a dcml_disagree carries an
    `ours` region, so the `ours is not None` guard (the anchored copy's) changes neither count."""
    return {
        'bass_is_root_in_disagree': sum(
            1 for r in results
            if r.category == 'dcml_disagree' and r.ours is not None and r.ours.bass_is_root),
        'rn_scoreable': sum(1 for r in results if r.rn_agree is not None),
        'rn_agree':     sum(1 for r in results if r.rn_agree is True),
        'rn_disagree':  sum(1 for r in results if r.rn_agree is False),
        'rn_agree_in_root_disagree': sum(
            1 for r in results if r.rn_agree is True and r.category == 'dcml_disagree'),
        'rn_disagree_in_root_agree': sum(
            1 for r in results if r.rn_agree is False and r.category == 'dcml_agree'),
    }


def dcml_anchored_summarize(results: list[DcmlAnchoredResult]) -> dict:
    """Aggregate counts for a DCML-anchored comparison.  Denominator is the
    set of DCML annotations whose root pitch class could be resolved (some
    DCML rows are e.g. @none / unparseable and have root_pc=None).

    Roman-numeral agreement is reported as a separate metric alongside
    root-pc agreement.  The RN denominator (`rn_scoreable`) is the set of
    DCML annotations that have ours coverage AND both sides resolve a
    parseable degree base.  The two cross-tabulation buckets
    `rn_agree_in_root_disagree` and `rn_disagree_in_root_agree` give a quick
    read on whether the analyzer is naming the degree right while picking
    the wrong root_pc (a key-context error rather than a chord-identity
    error), or vice versa.
    """
    total              = len(results)
    no_ours_coverage   = sum(1 for r in results if r.category == 'no_ours_coverage')
    with_ours_coverage = total - no_ours_coverage
    agree              = sum(1 for r in results if r.category == 'dcml_agree')
    disagree           = sum(1 for r in results if r.category == 'dcml_disagree')
    # Only count rows where DCML resolved a root_pc; some annotations
    # (@none, unparseable applied chords) have root_pc=None and are skipped.
    scoreable = sum(1 for r in results
                    if r.dcml is not None and r.dcml.root_pc is not None
                    and r.category != 'no_ours_coverage')
    t = _numeral_and_bass_tallies(results)
    bir_in_disagree = t['bass_is_root_in_disagree']
    # ── Roman numeral agreement ──────────────────────────────────────────
    rn_scoreable = t['rn_scoreable']
    rn_agree     = t['rn_agree']
    rn_disagree  = t['rn_disagree']
    rn_agree_in_root_disagree = t['rn_agree_in_root_disagree']
    rn_disagree_in_root_agree = t['rn_disagree_in_root_agree']
    return {
        'total_dcml':           total,
        'with_ours_coverage':   with_ours_coverage,
        'scoreable':            scoreable,
        'agree':                agree,
        'disagree':             disagree,
        'no_ours_coverage':     no_ours_coverage,
        'coverage_pct':         100 * with_ours_coverage / total if total else 0.0,
        'agree_pct':            100 * agree / scoreable if scoreable else 0.0,
        'bass_is_root_in_disagree':     bir_in_disagree,
        'bass_is_root_pct_of_disagree': 100 * bir_in_disagree / disagree if disagree else 0.0,
        'rn_scoreable':                 rn_scoreable,
        'rn_agree':                     rn_agree,
        'rn_disagree':                  rn_disagree,
        'rn_agree_pct':                 100 * rn_agree / rn_scoreable if rn_scoreable else 0.0,
        'rn_agree_in_root_disagree':    rn_agree_in_root_disagree,
        'rn_disagree_in_root_agree':    rn_disagree_in_root_agree,
    }


def dcml_direct_summarize(results: list[DcmlDirectResult]) -> dict:
    """
    Aggregate counts and bassIsRoot breakdown for a direct two-way comparison.
    Returns a dict with keys: total, aligned, agree, disagree, unaligned,
    agree_pct, disagree_pct, align_pct, bass_is_root_in_disagree,
    bass_is_root_pct_of_disagree.

    Roman-numeral agreement is reported as a separate metric alongside
    root-pc agreement (denominator = aligned rows with a parseable RN base
    on both sides).
    """
    total     = len(results)
    aligned   = sum(1 for r in results if r.category != 'unaligned')
    agree     = sum(1 for r in results if r.category == 'dcml_agree')
    disagree  = sum(1 for r in results if r.category == 'dcml_disagree')
    unaligned = total - aligned

    t = _numeral_and_bass_tallies(results)
    bir_in_disagree = t['bass_is_root_in_disagree']
    rn_scoreable = t['rn_scoreable']
    rn_agree     = t['rn_agree']
    rn_disagree  = t['rn_disagree']
    rn_agree_in_root_disagree = t['rn_agree_in_root_disagree']
    rn_disagree_in_root_agree = t['rn_disagree_in_root_agree']

    return {
        'total':           total,
        'aligned':         aligned,
        'agree':           agree,
        'disagree':        disagree,
        'unaligned':       unaligned,
        'align_pct':       100 * aligned  / total    if total    else 0.0,
        'agree_pct':       100 * agree    / aligned  if aligned  else 0.0,
        'disagree_pct':    100 * disagree / aligned  if aligned  else 0.0,
        'bass_is_root_in_disagree':      bir_in_disagree,
        'bass_is_root_pct_of_disagree':  100 * bir_in_disagree / disagree if disagree else 0.0,
        'rn_scoreable':                  rn_scoreable,
        'rn_agree':                      rn_agree,
        'rn_disagree':                   rn_disagree,
        'rn_agree_pct':                  100 * rn_agree / rn_scoreable if rn_scoreable else 0.0,
        'rn_agree_in_root_disagree':     rn_agree_in_root_disagree,
        'rn_disagree_in_root_agree':     rn_disagree_in_root_agree,
    }


def three_way_summarize(compared: list[ComparedRegion]) -> dict[str, int]:
    """Count three-way categories across all compared regions."""
    counts: dict[str, int] = {c: 0 for c in THREE_WAY_CATEGORIES}
    for cr in compared:
        counts[cr.three_way_cat] = counts.get(cr.three_way_cat, 0) + 1
    return counts


def mode_breakdown_of_errors(compared: list[ComparedRegion]) -> dict[str, int]:
    """
    For music21_dcml_agree cases (music21 and the annotation agree on the root, ours differs —
    a music21-filtered lower bound on our disagreement, see three_way_classify), count
    occurrences by our inferred mode.
    High counts for non-Ionian/Aeolian modes suggest mode inference errors.
    """
    mode_counts: dict[str, int] = {}
    for cr in compared:
        if cr.three_way_cat == 'music21_dcml_agree':
            mode = _extract_mode(cr.ours.key)
            mode_counts[mode] = mode_counts.get(mode, 0) + 1
    return mode_counts


def bass_is_root_breakdown(compared: list[ComparedRegion]) -> Optional[dict[str, int]]:
    """
    For music21_dcml_agree (music21 and the annotation agree, ours differs) and all_agree
    cases, count how many have bassIsRoot=True.  Returns None if no region has bassIsRoot data.

    batch_analyze writes bassIsRoot false both when the bass differs from the root and when
    the region has no bass at all (finding H-7.9-2).  A region with no bass — bassPitchClass
    absent or negative — is counted as `no_bass`, not as `bass_not_root`.  The three counts
    together are every region with bassIsRoot data, the denominator print_report has always used.
    """
    data: dict[str, dict] = {
        'music21_dcml_agree': {'bass_is_root': 0, 'bass_not_root': 0, 'no_bass': 0},
        'all_agree':          {'bass_is_root': 0, 'bass_not_root': 0, 'no_bass': 0},
    }
    has_data = False
    for cr in compared:
        if cr.ours.bass_is_root is None:
            continue
        has_data = True
        cat = cr.three_way_cat
        if cat not in data:
            continue
        if cr.ours.bass_is_root:
            key = 'bass_is_root'
        elif cr.ours.bass_pc is None or cr.ours.bass_pc < 0:
            key = 'no_bass'
        else:
            key = 'bass_not_root'
        data[cat][key] += 1
    return data if has_data else None


def note_count_breakdown(compared: list[ComparedRegion]) -> Optional[dict[int, dict[str, int]]]:
    """
    For music21_dcml_agree and all_agree cases, count by noteCount (distinct PCs).
    Returns {noteCount: {'music21_dcml_agree': N, 'all_agree': N}, ...}
    or None if no region has noteCount data.
    """
    counts: dict[int, dict[str, int]] = {}
    has_data = False
    for cr in compared:
        if cr.ours.note_count is None:
            continue
        has_data = True
        nc = cr.ours.note_count
        if nc not in counts:
            counts[nc] = {'music21_dcml_agree': 0, 'all_agree': 0}
        cat = cr.three_way_cat
        if cat in counts[nc]:
            counts[nc][cat] += 1
    return counts if has_data else None


# The chordScoreMargin below which a region is reported as low-confidence: one value for the
# test and for the printed label (finding H-7.9-44).  A report setting; derivation not recorded.
LOW_CONFIDENCE_MARGIN = 0.5


def score_margin_by_category(
        compared: list[ComparedRegion]) -> Optional[dict[str, dict]]:
    """
    For music21_dcml_agree and all_agree cases, compute average chordScoreMargin.
    Narrow margin on errors = ambiguous (fix might help); wide margin = confident wrong.
    Returns {category: {'count': N, 'avg_margin': float, 'low_confidence_pct': float}}
    or None if no region has chordScoreMargin data.  low_confidence_pct is the share with a
    margin below LOW_CONFIDENCE_MARGIN.
    """
    buckets: dict[str, list[float]] = {
        'music21_dcml_agree': [],
        'all_agree': [],
    }
    has_data = False
    for cr in compared:
        if cr.ours.chord_score_margin is None:
            continue
        has_data = True
        if cr.three_way_cat in buckets:
            buckets[cr.three_way_cat].append(cr.ours.chord_score_margin)
    if not has_data:
        return None
    result: dict[str, dict] = {}
    for cat, margins in buckets.items():
        if not margins:
            result[cat] = {'count': 0, 'avg_margin': 0.0, 'low_confidence_pct': 0.0}
        else:
            avg = sum(margins) / len(margins)
            low_conf = sum(1 for m in margins if m < LOW_CONFIDENCE_MARGIN) / len(margins)
            result[cat] = {
                'count': len(margins),
                'avg_margin': avg,
                'low_confidence_pct': low_conf,
            }
    return result


# ══════════════════════════════════════════════════════════════════════════
# Plain-text report
# ══════════════════════════════════════════════════════════════════════════

# How many chord_disagree rows print_report lists before "… and N more" (finding H-7.9-43;
# a report-layout setting).
DISAGREE_ROWS_SHOWN = 20


def print_report(ours_meta: dict, m21_meta: dict,
                 compared: list[ComparedRegion]) -> None:
    counts = summarize(compared)
    total  = sum(counts.values())
    rate   = agreement_rate(counts)

    print(f"\n{'='*70}")
    print(f"  Source:        {ours_meta.get('source', '?')}")
    print(f"  Our key:       {ours_meta.get('detectedKey', '?')}")
    print(f"  music21 key:   {m21_meta.get('detectedKey', '?')}")
    print(f"  Our regions:   {len(compared)}")
    print(f"  m21 regions:   {len(m21_meta.get('regions', []))}")
    print(f"  Agreement:     {rate:.1%}")
    print(f"{'='*70}\n")

    for cat in CATEGORIES:
        n = counts[cat]
        bar = "#" * min(40, int(n * 40 / max(total, 1)))
        print(f"  {cat:<28} {n:>4}  {bar}")

    chord_id_count, chord_id_rate = chord_identity_agreement(counts)
    total_aligned = total - counts.get("unaligned", 0)
    print(f"\n  {'chord_identity_agree':<28} {chord_id_count:>4}"
          f"  ({chord_id_rate:.1%} of {total_aligned} aligned regions)")
    print()

    disagree = [cr for cr in compared if cr.category == "chord_disagree"]
    if disagree:
        print(f"  chord_disagree details ({len(disagree)} regions):\n")
        for cr in disagree[:DISAGREE_ROWS_SHOWN]:
            rn_ours  = cr.ours.roman_numeral
            rn_them  = cr.theirs.roman_numeral if cr.theirs else "—"
            print(f"    m{cr.ours.measure_number:<3} beat{cr.ours.beat:.1f}"
                  f"  {cr.ours.chord_symbol:<10} vs {cr.theirs.chord_symbol if cr.theirs else '—':<10}"
                  f"  RN: {rn_ours:<8} vs {rn_them}")
        if len(disagree) > DISAGREE_ROWS_SHOWN:
            print(f"    … and {len(disagree) - DISAGREE_ROWS_SHOWN} more")
        print()

    # Three-way summary (only if DCML data was supplied).  music21's output is an algorithm's,
    # not ground truth (M-S1): 'music21_dcml_agree' is the music21-filtered part of our
    # disagreement with the annotation, a LOWER BOUND on it ('all_differ' disagrees too).
    tw_counts = three_way_summarize(compared)
    has_dcml = any(cr.three_way_cat != 'no_dcml' for cr in compared)
    if has_dcml:
        tw_total = sum(tw_counts[c] for c in THREE_WAY_CATEGORIES if c != 'no_dcml')
        print(f"  Three-way comparison (ours vs music21 vs DCML):\n")
        labels = {
            'all_agree':           'all_agree',
            'dcml_ours_agree':     'dcml_ours_agree (m21 differs)',
            'music21_dcml_agree':  'music21_dcml_agree (ours differs)',
            'all_differ':          'all_differ (ours differs too)',
            'no_dcml':             'no_dcml_data',
        }
        for cat in THREE_WAY_CATEGORIES:
            n = tw_counts[cat]
            denom = tw_total if cat != 'no_dcml' else sum(tw_counts.values())
            pct = n / max(denom, 1)
            print(f"    {labels[cat]:<35} {n:>4}  ({pct:.1%})")
        print()

        mode_bd = mode_breakdown_of_errors(compared)
        if mode_bd:
            print(f"  Mode breakdown of music21_dcml_agree (music21-filtered, a lower bound):\n")
            for mode, cnt in sorted(mode_bd.items(), key=lambda x: -x[1]):
                # The church modes are rotations of the diatonic collection, so the flag names
                # what is true of them: not major or minor (finding F-7.9-12).
                major_or_minor = mode in ('maj', 'min')
                flag = '' if major_or_minor else '  <- not major or minor'
                print(f"    {mode:<15} {cnt:>4}{flag}")
            print()

        bir = bass_is_root_breakdown(compared)
        if bir:
            print(f"  bassIsRoot breakdown (music21_dcml_agree vs all_agree):\n")
            for cat in ('music21_dcml_agree', 'all_agree'):
                bd = bir[cat]
                # The denominator keeps every region with bassIsRoot data; a region with no
                # bass is counted apart and printed beside (finding H-7.9-2).
                total = bd['bass_is_root'] + bd['bass_not_root'] + bd['no_bass']
                pct = bd['bass_is_root'] / max(total, 1)
                print(f"    {cat:<25}  bassIsRoot={bd['bass_is_root']}/{total} ({pct:.0%})"
                      f"  no bass: {bd['no_bass']}")
            print()

        nc_bd = note_count_breakdown(compared)
        if nc_bd:
            print(f"  noteCount breakdown (music21_dcml_agree vs all_agree):\n")
            print(f"    {'NCs':<6} {'m21+dcml':>8} {'all_agr':>8}")
            for nc in sorted(nc_bd.keys()):
                e = nc_bd[nc].get('music21_dcml_agree', 0)
                a = nc_bd[nc].get('all_agree', 0)
                print(f"    {nc:<6} {e:>8} {a:>8}")
            print()

        sm = score_margin_by_category(compared)
        if sm:
            print(f"  chordScoreMargin (avg) per category:\n")
            for cat in ('music21_dcml_agree', 'all_agree'):
                d = sm.get(cat, {})
                if d.get('count', 0) == 0:
                    continue
                print(f"    {cat:<25}  avg={d['avg_margin']:.3f}"
                      f"  low-conf(<{LOW_CONFIDENCE_MARGIN})={d['low_confidence_pct']:.0%}")
            print()


# ══════════════════════════════════════════════════════════════════════════
# HTML report fragment (used by run_validation.py)
# ══════════════════════════════════════════════════════════════════════════

_CAT_COLOUR = {
    "full_agree":             "#2ecc71",
    "near_agree":             "#82e0aa",
    "chord_agree_rn_differs": "#f7dc6f",
    "chord_agree_key_differs":"#fad7a0",
    "chord_disagree":         "#e74c3c",
    "unaligned":              "#bdc3c7",
}


_THREE_WAY_COLOUR = {
    "all_agree":           "#2ecc71",
    "dcml_ours_agree":     "#f7dc6f",
    "music21_dcml_agree":  "#e74c3c",
    "all_differ":          "#e8a0e8",
    "no_dcml":             "#eeeeee",
}


def render_html_fragment(ours_meta: dict, m21_meta: dict,
                         compared: list[ComparedRegion]) -> str:
    """Return an HTML <section> block for one chorale's comparison."""
    counts = summarize(compared)
    rate   = agreement_rate(counts)
    source = ours_meta.get("source", "?")
    chord_id_count, chord_id_rate = chord_identity_agreement(counts)

    has_dcml = any(cr.three_way_cat != 'no_dcml' for cr in compared)
    tw_counts = three_way_summarize(compared)

    rows = []
    for cr in compared:
        colour = _CAT_COLOUR.get(cr.category, "#ffffff")
        their_sym = cr.theirs.chord_symbol if cr.theirs else "—"
        their_rn  = cr.theirs.roman_numeral if cr.theirs else "—"
        their_key = cr.theirs.key           if cr.theirs else "—"
        dcml_rn   = cr.dcml_region.roman_numeral if cr.dcml_region else "—"
        tw_colour = _THREE_WAY_COLOUR.get(cr.three_way_cat, "#eeeeee")
        dcml_cell = (f"<td>{dcml_rn}</td>"
                     f"<td style='background:{tw_colour}'>{cr.three_way_cat}</td>"
                     if has_dcml else "")
        rows.append(
            f"<tr style='background:{colour}'>"
            f"<td>{cr.ours.measure_number}</td>"
            f"<td>{cr.ours.beat:.1f}</td>"
            f"<td>{cr.ours.chord_symbol}</td>"
            f"<td>{cr.ours.roman_numeral}</td>"
            f"<td>{cr.ours.key}</td>"
            f"<td>{their_sym}</td>"
            f"<td>{their_rn}</td>"
            f"<td>{their_key}</td>"
            f"<td>{cr.category}</td>"
            f"<td>{cr.notes}</td>"
            f"{dcml_cell}"
            f"</tr>"
        )

    bar_cells = "".join(
        f"<td style='background:{_CAT_COLOUR[c]};width:{counts[c]}px;height:12px;' title='{c}: {counts[c]}'></td>"
        for c in CATEGORIES
    )

    tw_summary = ""
    if has_dcml:
        tw_total = sum(tw_counts[c] for c in THREE_WAY_CATEGORIES if c != 'no_dcml')
        tw_parts = " / ".join(
            f"{tw_counts[c]} {c}"
            for c in ['all_agree', 'dcml_ours_agree', 'music21_dcml_agree', 'all_differ']
        )
        tw_summary = f"&nbsp;&nbsp;<strong>3-way:</strong> {tw_parts} (of {tw_total})"

    dcml_header = ("<th>DCML RN</th><th>3-way</th>" if has_dcml else "")

    return f"""
<details id="{source}">
<summary>
  <strong>{source}</strong>
  &nbsp;&nbsp;agreement: <strong>{rate:.1%}</strong>
  &nbsp;&nbsp;chord-identity: <strong>{chord_id_rate:.1%}</strong>
  &nbsp;({counts['full_agree']} full + {counts['near_agree']} near / {sum(counts.values())} regions)
  {tw_summary}
  <table style='display:inline-table;border-collapse:collapse;vertical-align:middle'>
  <tr>{bar_cells}</tr></table>
</summary>
<table border='1' cellpadding='3' style='border-collapse:collapse;font-size:12px;margin:8px 0'>
<thead><tr>
  <th>Meas</th><th>Beat</th>
  <th>Our chord</th><th>Our RN</th><th>Our key</th>
  <th>m21 chord</th><th>m21 RN</th><th>m21 key</th>
  <th>Category</th><th>Notes</th>
  {dcml_header}
</tr></thead>
<tbody>{"".join(rows)}</tbody>
</table>
</details>
"""


# ══════════════════════════════════════════════════════════════════════════
# Public API used by run_validation.py
# ══════════════════════════════════════════════════════════════════════════

def compare_files(ours_path: Path, m21_path: Path,
                   dcml_regions: Optional[list] = None,
                   dcml_match_mode: str = DEFAULT_DCML_MATCH_MODE,
                   ) -> tuple[dict, dict, list[ComparedRegion]]:
    """Load and compare two analysis JSON files.  Returns (ours_meta, m21_meta, compared).

    If dcml_regions is supplied, each ComparedRegion will have dcml_region and
    three_way_cat populated.  `dcml_match_mode` selects the DCML alignment
    strategy ("time-overlap" by default; pass "beat-snap" for legacy behavior).
    """
    ours_meta, ours_regions = load_analysis(ours_path)
    m21_meta,  m21_regions  = load_analysis(m21_path)

    aligned  = align_regions(ours_regions, m21_regions)
    compared = [classify(ours_r, their_r) for ours_r, their_r in aligned]

    if dcml_regions is not None:
        dcml_matches = align_dcml_regions(ours_regions, dcml_regions,
                                          mode=dcml_match_mode)
        for cr, dm in zip(compared, dcml_matches):
            cr.dcml_region = dm
            dcml_pc = dm.root_pc if dm is not None else None
            their_pc = cr.theirs.root_pc if cr.theirs is not None else None
            cr.three_way_cat = three_way_classify(cr.ours.root_pc, their_pc, dcml_pc)

    return ours_meta, m21_meta, compared


# ══════════════════════════════════════════════════════════════════════════
# CLI
# ══════════════════════════════════════════════════════════════════════════

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Compare batch_analyze output against music21 output.",
    )
    parser.add_argument("ours",   help="Path to batch_analyze .ours.json")
    parser.add_argument("theirs", help="Path to .music21.json")
    parser.add_argument("--html", metavar="FILE",
                        help="Write an HTML report fragment to this file")
    args = parser.parse_args()

    ours_meta, m21_meta, compared = compare_files(Path(args.ours), Path(args.theirs))
    print_report(ours_meta, m21_meta, compared)

    if args.html:
        fragment = render_html_fragment(ours_meta, m21_meta, compared)
        Path(args.html).write_text(fragment, encoding="utf-8")
        print(f"HTML fragment written to {args.html}")


if __name__ == "__main__":
    main()
