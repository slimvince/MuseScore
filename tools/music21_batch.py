#!/usr/bin/env python3
"""
music21_batch.py — Export music21 corpus scores to MusicXML and produce a
JSON harmonic analysis for each score: music21's own analysis (chordify, then
romanNumeralFromChord against a Krumhansl-Schmuckler global key).

The written .music21.json is music21's analysis, an algorithmic analysis: it is
never ground truth (M-S1). The human annotation (When in Rome / DCML) is.

The JSON format matches the output of batch_analyze (our C++ tool) so that
compare_analyses.py can align and compare the two without format translation.

Key design notes:
  - music21's romanNumeralFromChord() is STATELESS — it has no temporal context
    and operates on a single chord snapshot.  This means Roman numerals may
    differ from ours in transitional passages.
  - Key detection: music21 corroborates at the GLOBAL key only. The emitted fields are "key" and
    "keyGlobal", and both carry the Krumhansl-Schmuckler global key (score.analyze('key'));
    "romanNumeral" is computed against it. There is no local-key second opinion here. History
    (OI-158): a FloatingKey local sliding window was intended, but music21.analysis.floatingKey
    exports no such name (v9.9.1 — the class is KeyAnalyzer), so the constructor always raised, a
    bare except swallowed it, and every region of the committed corpus was produced at the global
    key. The dead machinery was removed 2026-07-13 after proving the corroborator regenerates
    byte-identical without it. Whether the key layer should consume a KeyAnalyzer local-key
    second opinion (as an explicitly-unvalidated cross-check, never under load) is an OPEN
    evidence question, gated on the key-layer design — see cowork_evidence_inventory.md.
  - Tick offsets use 480 ticks per quarter note (matching MuseScore / batch_analyze).

Usage:
    python tools/music21_batch.py [--composer COMPOSER] [--output DIR] [--single NAME]
    python tools/music21_batch.py --composer beethoven --output tools/corpus
    python tools/music21_batch.py --single bach/bwv66.6

Options:
    --composer NAME  Composer name as used in music21 corpus (default: bach)
    --output DIR     Directory to write .xml and .music21.json files
                     (default: tools/corpus relative to CWD)
    --single NAME    Process one score and print a diagnostic to stdout
    --help           Show this message
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import traceback
from pathlib import Path

try:
    import music21
    from music21 import corpus, roman
except ImportError:
    print("music21 is not installed.  Install it with:  pip install music21",
          file=sys.stderr)
    sys.exit(1)

# Canonical source location for music21 corpus files (read-only, do not modify).
# Working copies (exported XML + JSON analyses) live in tools/corpus/.
# XML files annotated with music21 Roman numerals live in tools/corpus_m21_xml/.
# Detected dynamically so the path is correct regardless of Python installation.
try:
    M21_CORPUS_ROOT = Path(music21.__file__).parent / "corpus"
except Exception:
    M21_CORPUS_ROOT = Path(
        r"C:\Users\vince\AppData\Local\Python\pythoncore-3.14-64"
        r"\Lib\site-packages\music21\corpus"
    )
M21_CORPUS_BACH_DIR = M21_CORPUS_ROOT / "bach"


# ── Constants ──────────────────────────────────────────────────────────────

# A CROSS-LANGUAGE VALUE COPY (OI-132(b), DT-3): MuseScore's Constants::DIVISION
# (src/engraving/types/constants.h), the tick grid every .ours.json region is expressed on.
# music21 reports offsets in quarter notes, so this factor is what puts music21's analysis
# onto the SAME tick grid our regions use — if it ever disagreed with the engraving
# constant, every music21-vs-ours alignment would be silently mis-scaled.
# A C++ constant cannot be single-sourced into Python, so tools/tests/test_cross_language_
# constants.py PARSES the C++ declaration and asserts this value equals it (red on drift).
TICKS_PER_QUARTER = 480

# OI-130: the .music21.json files in tools/corpus (gitignored data, not committed; music21's
# analysis, never ground truth, M-S1) were produced by music21 v9.9.1 (REPRODUCIBILITY.md C2).
# Regenerating them with a different music21 changes music21's analysis, and with it every count
# filtered by music21 — a deliberate re-baseline, not a refresh. So every entry point that writes a
# .music21.json checks the version and REFUSES unless the mismatch is allowed: `main` (flag
# --allow-version-mismatch), and `process_chorale` / `run_batch` themselves (argument
# allow_version_mismatch), because run_validation.py calls those two directly and never passes
# through `main`. `run_single` writes nothing and is not checked.
MUSIC21_PIN = "9.9.1"


def enforce_music21_pin(allow_version_mismatch: bool = False) -> None:
    """Exit 2 unless the installed music21 is MUSIC21_PIN or the mismatch is allowed (OI-130)."""
    if music21.__version__ != MUSIC21_PIN and not allow_version_mismatch:
        print(f"ERROR: music21 {music21.__version__} != the pinned {MUSIC21_PIN}. Writing "
              f".music21.json files (music21's analysis) with a different music21 changes every "
              f"count filtered by music21 (REPRODUCIBILITY.md C2): a deliberate re-baseline, not a "
              f"refresh. Re-run with --allow-version-mismatch to proceed intentionally.",
              file=sys.stderr)
        sys.exit(2)


# The music-file extensions a score path may carry: the three MusicXML forms music21's corpus
# holds, and MuseScore's two.
_MUSICXML_EXTENSIONS = (".mxl", ".xml", ".musicxml")
_SCORE_FILE_EXTENSIONS = _MUSICXML_EXTENSIONS + (".mscz", ".mscx")


# ── Chorale filter ─────────────────────────────────────────────────────────

# Variant suffixes to exclude — keep only canonical editions.
_VARIANT_SUFFIXES = {"-sc", "-lpz", "-lz", "-w", "-inst",
                     "-a", "-2", "-s", "-b", "-c"}

# Known non-chorale BWV numbers (keyboard works, etc.).
_NON_CHORALE_BWV = {"846", "846a"}


def _chorale_reject_reason(path: str, score) -> str | None:
    """The chorale filter, in one place (#6): None for an SATB Bach chorale, otherwise a short
    reason for the log. Excludes keyboard works, motets and variant/duplicate editions."""
    p = str(path).lower()

    # Must have BWV number
    if "bwv" not in p:
        return "no_bwv"

    # Exclude variant suffixes — keep only canonical editions
    basename = os.path.splitext(os.path.basename(p))[0]
    for suffix in _VARIANT_SUFFIXES:
        if basename.endswith(suffix):
            return "variant_suffix"

    # Exclude known non-chorale BWV numbers
    bwv_match = re.search(r'bwv(\d+)', p)
    if bwv_match and bwv_match.group(1) in _NON_CHORALE_BWV:
        return "non_chorale_bwv"

    # Verify exactly 4 parts (SATB) — excludes keyboard and motet movements
    try:
        n = len(score.parts)
    except Exception:
        return "part_count_error"
    if n != 4:
        return f"wrong_part_count_{n}"

    return None


def _is_bach_chorale(path: str, score) -> bool:
    """True only for SATB Bach chorales (the filter is `_chorale_reject_reason`)."""
    return _chorale_reject_reason(path, score) is None


# ── Quality mapping ────────────────────────────────────────────────────────

# music21's Chord.quality, in the pinned music21 9.9.1 (music21/chord/__init__.py, the `quality`
# property), returns only the quality of the underlying TRIAD: 'major', 'minor', 'diminished',
# 'augmented', or 'other' (no third, a repeated chord step, more than one triad, an empty chord).
# It names no seventh, suspended or power chord. So what this map writes is music21's triad
# reading, and two of its consequences are music21's, not ours: a half-diminished seventh is
# written "Diminished" (its triad is diminished), and every slice music21 calls 'other' is
# written "Unknown". Writing those otherwise would change music21's analysis files when they are
# regenerated, a re-baseline under OI-130 that is the user's to decide, so it is not done here.
_QUALITY_MAP: dict[str, str] = {
    "major":             "Major",
    "minor":             "Minor",
    "diminished":        "Diminished",
    "augmented":         "Augmented",
}


def _normalize_quality(m21_quality: str) -> str:
    return _QUALITY_MAP.get(m21_quality.lower(), "Unknown")


# ── Key formatting ─────────────────────────────────────────────────────────

def _key_to_str(k) -> str:
    """Return a key string in the same format as batch_analyze: 'E major', 'b minor'."""
    if k is None:
        return "unknown"
    return str(k)           # music21 Key.__str__ gives e.g. "E major", "b minor"


# ── Single-chorale analysis ────────────────────────────────────────────────

def analyze_chorale(score, source_name: str) -> dict:
    """
    Run harmonic analysis on a music21 Score and return a dict in the same
    schema as batch_analyze's JSON output.

    Fields produced:
        source, detectedKey, keyConfidence, regions[]
        Each region: measureNumber, beat, startTick, endTick, duration,
                     rootPitchClass, quality, chordSymbol, romanNumeral,
                     key, keyGlobal (both the global key — see OI-158),
                     diatonicToKey (always null — music21 doesn't expose this
                     directly), alternatives (always empty — music21 returns
                     only one candidate).
    """
    # ── Global key (Krumhansl-Schmuckler) — the ONLY key this corroborator has ──
    # OI-158: the emitted "key" is the global key, and so is the key the Roman numeral below is
    # measured against. A local sliding-window key was intended here and never once ran (the
    # `FloatingKey` name does not exist in music21 9.9.1); the dead machinery is removed, and
    # removing it was proven byte-identical at the artifact — every .music21.json in tools/corpus
    # regenerates with the same sha256. Activating music21's real `KeyAnalyzer` would give the
    # corroborator genuinely local keys and CHANGE it: a re-baseline of music21's analysis
    # under the user's ratification (#16), not a hygiene edit. It is deliberately not done here;
    # the open question — whether the key layer should consume a KeyAnalyzer local key as an
    # explicitly-unvalidated cross-check (#19: never under load until established) — is carried
    # on OI-158 and catalogued in cowork_evidence_inventory.md.
    # A failure here is never silent (H-7.13-5): with no key every region is written with key
    # 'unknown' and Roman numeral '?', which takes music21's key out of every reader's key
    # comparison for the whole piece. It is printed, and recorded as "keyError" in the analysis
    # (the field is present only on failure, so a successful run writes the same bytes as before).
    key_error = None
    try:
        global_key = score.analyze("key")
        key_confidence = float(getattr(global_key, "correlationCoefficient", 0.0))
    except Exception as exc:
        global_key = None
        key_confidence = 0.0
        key_error = f"{type(exc).__name__}: {exc}"
        print(f"  WARNING: {source_name}: music21's key analysis failed ({key_error}); every "
              f"region is written with key 'unknown' and Roman numeral '?'", file=sys.stderr)

    def _with_failures(analysis: dict, rn_errors: int) -> dict:
        if key_error is not None:
            analysis["keyError"] = key_error
        if rn_errors:
            analysis["romanNumeralErrors"] = rn_errors
        return analysis

    # ── Chordify ───────────────────────────────────────────────────────────
    try:
        chordified = score.chordify()
    except Exception as exc:
        return _with_failures({
            "source":         source_name,
            "detectedKey":    _key_to_str(global_key),
            "keyConfidence":  key_confidence,
            "regions":        [],
            "error":          str(exc),
        }, 0)

    regions = []
    rn_errors = 0

    for elem in chordified.flatten().getElementsByClass("Chord"):
        root = elem.root()
        if root is None:
            continue

        # ── Tick positions (480 ticks per quarter note) ────────────────────
        start_tick = int(float(elem.offset) * TICKS_PER_QUARTER)
        dur_ql     = float(elem.duration.quarterLength)
        end_tick   = int((float(elem.offset) + dur_ql) * TICKS_PER_QUARTER)

        # ── Roman numeral (against the global key — OI-158) ────────────────
        rn_str = "?"
        if global_key is not None:
            try:
                rn = roman.romanNumeralFromChord(elem, global_key)
                rn_str = rn.figure
            except Exception:
                rn_str = "?"
                rn_errors += 1   # counted and reported below (H-7.13-5)

        # ── Chord symbol ───────────────────────────────────────────────────
        chord_sym = elem.commonName or root.name
        try:
            chord_sym = elem.pitches[0].name if not chord_sym else chord_sym
        except Exception:
            pass

        region = {
            "measureNumber":  getattr(elem, "measureNumber", None),
            "beat":           float(getattr(elem, "beat", 1.0)),
            "startTick":      start_tick,
            "endTick":        end_tick,
            "duration":       round(dur_ql, 6),
            "rootPitchClass": int(root.pitchClass),
            "quality":        _normalize_quality(elem.quality),
            "chordSymbol":    chord_sym,
            "romanNumeral":   rn_str,
            "key":            _key_to_str(global_key),
            "keyGlobal":      _key_to_str(global_key),
            # music21 doesn't expose a direct diatonic-to-key boolean;
            # compare_analyses.py derives this from the romanNumeral figure
            "diatonicToKey":  None,
            # music21's romanNumeralFromChord returns a single result; no alternatives
            "alternatives":   [],
        }
        regions.append(region)

    if rn_errors:
        print(f"  WARNING: {source_name}: music21's Roman numeral failed on {rn_errors} of "
              f"{len(regions)} regions (written '?')", file=sys.stderr)

    return _with_failures({
        "source":        source_name,
        "detectedKey":   _key_to_str(global_key),
        "keyConfidence": round(key_confidence, 4),
        "regions":       regions,
    }, rn_errors)


# ── Name helpers ──────────────────────────────────────────────────────────

def stem_from_corpus_path(corpus_path: str) -> str:
    """
    Derive a short, stable output stem from a music21 corpus path or full path.

    Uses the corpus-relative path so subdirectory scores get a unique prefix:

        ".../bach/bwv1.6.mxl"                   →  "bwv1.6"
        ".../beethoven/opus132.mxl"              →  "beethoven_opus132"
        ".../beethoven/opus59no1/movement1.mxl"  →  "beethoven_opus59no1_movement1"
        "bach/bwv66.6"   (short corpus name)     →  "bwv66.6"
        "beethoven/opus59no1/movement1"          →  "beethoven_opus59no1_movement1"

    Bach names keep their existing short form (no "bach_" prefix) to preserve
    backward compatibility with already-exported corpus files.
    """
    p = Path(corpus_path)
    # Strip known music-file extensions
    if p.suffix.lower() in _SCORE_FILE_EXTENSIONS:
        p = p.with_suffix("")

    # Try to make path relative to the known music21 corpus root
    try:
        rel = p.relative_to(M21_CORPUS_ROOT)
        parts = rel.parts   # e.g. ("bach", "bwv1.6") or ("beethoven", "opus59no1", "movement1")
        if len(parts) == 2 and parts[0] == "bach":
            return parts[1]   # backward compat: just "bwv1.6"
        return "_".join(parts)
    except ValueError:
        pass

    # Fallback: short corpus name like "bach/bwv66.6" or "beethoven/opus59no1/movement1"
    parts = corpus_path.replace("\\", "/").rstrip("/").split("/")
    # Strip any remaining extension from the last component
    last = parts[-1]
    for ext in _SCORE_FILE_EXTENSIONS:
        if last.lower().endswith(ext):
            last = last[: -len(ext)]
            break
    parts[-1] = last
    if len(parts) == 2 and parts[0] == "bach":
        return parts[1]   # backward compat
    return "_".join(parts)


# ── Corpus access ──────────────────────────────────────────────────────────

def get_composer_paths(composer: str) -> list[str]:
    """
    Return music21 corpus paths for all MXL/XML scores by the given composer.

    For 'bach', pre-filters to files containing 'bwv' as a cheap path-level
    check.  The full SATB chorale filter (_is_bach_chorale) is applied in
    run_batch() after each score is loaded.
    For all other composers, returns every .mxl / .xml file found.
    """
    try:
        paths = corpus.getComposer(composer)
    except Exception as exc:
        print(f"WARNING: could not enumerate {composer!r} corpus: {exc}", file=sys.stderr)
        return []
    result = []
    for p in paths:
        s = str(p).lower()
        if not any(s.endswith(ext) for ext in _MUSICXML_EXTENSIONS):
            continue
        if composer.lower() == "bach" and "bwv" not in s:
            continue
        result.append(str(p))
    return result


def get_bach_chorale_paths() -> list[str]:
    """Backward-compatible alias for get_composer_paths('bach')."""
    return get_composer_paths("bach")


# ── Single-chorale mode ────────────────────────────────────────────────────

def run_single(name: str) -> None:
    """Process one chorale and print a detailed per-region diagnostic to stdout."""
    print(f"Loading {name!r} from music21 corpus …", file=sys.stderr)
    try:
        score = corpus.parse(name)
    except Exception as exc:
        print(f"ERROR: could not load {name!r}: {exc}", file=sys.stderr)
        sys.exit(1)

    analysis = analyze_chorale(score, name.replace("/", "_"))
    analysis["corpusName"] = name

    print(f"\n{'='*60}")
    print(f"  {name}")
    print(f"  Detected key : {analysis['detectedKey']}  (confidence {analysis['keyConfidence']:.2f})")
    print(f"  Regions      : {len(analysis['regions'])}")
    print(f"{'='*60}\n")

    print(f"  {'Meas':>4}  {'Beat':>5}  {'Ticks':>12}  {'Root':>4}  {'Qual':<15}  {'Symbol':<12}  {'RN':<8}  Key")
    print(f"  {'-'*4}  {'-'*5}  {'-'*12}  {'-'*4}  {'-'*15}  {'-'*12}  {'-'*8}  ---")
    for r in analysis["regions"]:
        tick_range = f"{r['startTick']}-{r['endTick']}"
        print(
            f"  {r['measureNumber']:>4}  {r['beat']:>5.1f}  {tick_range:>12}  "
            f"{r['rootPitchClass']:>4}  {r['quality']:<15}  {r['chordSymbol']:<12}  "
            f"{r['romanNumeral']:<8}  {r['key']}"
        )
    print()


# ── Batch mode ─────────────────────────────────────────────────────────────

def process_chorale(corpus_path: str, output_dir: Path, score=None,
                    allow_version_mismatch: bool = False) -> dict | None:
    """
    Process one chorale: export MusicXML and write a .music21.json analysis.
    Returns the analysis dict on success, None on failure.

    If ``score`` is passed (a pre-loaded music21 Score), it is used directly
    and the corpus.parse() call is skipped — avoids double-loading when the
    caller already parsed the score for filter checks.

    Exits 2 if the installed music21 is not MUSIC21_PIN, unless
    ``allow_version_mismatch`` (OI-130; see enforce_music21_pin).
    """
    enforce_music21_pin(allow_version_mismatch)
    stem = stem_from_corpus_path(corpus_path)

    xml_path  = output_dir / f"{stem}.xml"
    json_path = output_dir / f"{stem}.music21.json"

    if score is None:
        try:
            score = corpus.parse(corpus_path)
        except Exception as exc:
            print(f"  ERROR loading {corpus_path!r}: {exc}", file=sys.stderr)
            return None

    # Export MusicXML (skip if already exported).
    # Some scores contain inexpressible durations that music21 cannot re-encode
    # as standard MusicXML.  Fall back to copying the original MXL — our C++
    # batch_analyze can still open it, and the analysis uses the in-memory score.
    if not xml_path.exists():
        try:
            score.write("musicxml", fp=str(xml_path))
        except Exception as exc:
            print(f"  WARNING: MusicXML export failed for {corpus_path!r}: {exc}; "
                  "trying MXL copy …", file=sys.stderr)
            src = Path(corpus_path)
            if src.exists() and src.suffix.lower() == ".mxl":
                import shutil
                mxl_path = xml_path.with_suffix(".mxl")
                shutil.copy2(src, mxl_path)
                # Point xml_path at the MXL so downstream tools can find it
                xml_path = mxl_path
                print(f"  Copied original MXL to {mxl_path.name}", file=sys.stderr)
            else:
                print(f"  ERROR: no fallback available for {corpus_path!r}", file=sys.stderr)
                return None

    # Analyse (uses the already-loaded in-memory score regardless of export outcome)
    try:
        analysis = analyze_chorale(score, stem)
    except Exception as exc:
        print(f"  ERROR analysing {corpus_path!r}: {exc}", file=sys.stderr)
        traceback.print_exc(file=sys.stderr)
        return None

    analysis["corpusName"] = corpus_path

    # OI-128: a chordify() failure returns {"regions": [], "error": ...}. Writing THAT to
    # {stem}.music21.json creates a FAKE music21 analysis — an empty file that every downstream
    # reader takes as a valid 0-region analysis, silently removing the score from every count
    # filtered by music21 with no failure signal (the OI-123/OI-128 silent-shrink shape). A failed
    # analysis writes a FAILURE RECORD, never a fake analysis file: {stem}.music21.FAILED.json, and
    # returns None (a failure status).
    # The two ways a reader could still take a stale or missing file as valid (H-7.13-4):
    #   (1) a .music21.json an EARLIER successful run left at json_path. It is removed here, and
    #       the removal printed, so after a failure no .music21.json exists for the stem.
    #   (2) the reader's own handling of a stem with no .music21.json. A reader that validates the
    #       corpus manifest (characterise_bir_false.validate_corpus_dir) refuses a stem whose
    #       manifest fingerprints a .music21.json that is missing; a reader that globs the folder
    #       without the manifest skips the stem, and oracle_root_metric.load_dir does so with no
    #       message or count (its own file, not this one).
    if analysis.get("error"):
        fail_path = output_dir / f"{stem}.music21.FAILED.json"
        with open(fail_path, "w", encoding="utf-8") as fh:
            json.dump(analysis, fh, indent=2)
        stale_note = ""
        if json_path.exists():
            json_path.unlink()
            stale_note = f"; removed the stale {json_path.name} an earlier run left"
        print(f"  music21 ANALYSIS FAILED for {stem}: {analysis['error']} "
              f"-> wrote {fail_path.name}, no .music21.json written{stale_note}", file=sys.stderr)
        return None

    with open(json_path, "w", encoding="utf-8") as fh:
        json.dump(analysis, fh, indent=2)

    return analysis


def run_batch(output_dir: Path, composer: str = "bach",
              allow_version_mismatch: bool = False) -> None:
    # OI-130: checked before anything is written (run_validation.py calls this directly).
    enforce_music21_pin(allow_version_mismatch)
    output_dir.mkdir(parents=True, exist_ok=True)

    paths = get_composer_paths(composer)
    if not paths:
        print(f"No scores found for composer {composer!r} in the music21 corpus.",
              file=sys.stderr)
        sys.exit(1)

    total        = len(paths)
    apply_filter = composer.lower() == "bach"
    print(f"Retrieved {total} {composer} path(s) from music21 corpus.")
    if apply_filter:
        print("Applying SATB chorale filter …")

    ok               = 0
    accepted         = 0
    rejected         = 0
    key_failed       = 0
    rn_failed        = 0
    reject_reasons: dict[str, int] = {}

    for idx, path in enumerate(paths, 1):
        stem = stem_from_corpus_path(path)

        # Load the score once — used for both filter check and analysis.
        try:
            score = corpus.parse(path)
        except Exception as exc:
            print(f"  [{idx:>3}/{total}] {stem:<40}  ERROR loading: {exc}",
                  file=sys.stderr)
            continue

        # For Bach: apply the SATB chorale filter before processing.
        if apply_filter and not _is_bach_chorale(path, score):
            reason = _chorale_reject_reason(path, score)
            reject_reasons[reason] = reject_reasons.get(reason, 0) + 1
            rejected += 1
            print(f"  [{idx:>3}/{total}] {stem:<40}  filtered ({reason})")
            continue

        accepted += 1
        result  = process_chorale(path, output_dir, score=score,
                                  allow_version_mismatch=allow_version_mismatch)
        status  = "ok" if result is not None else "FAILED"
        regions = len(result["regions"]) if result else 0
        key     = result.get("detectedKey", "?") if result else "?"
        print(f"  [{idx:>3}/{total}] {stem:<40}  {status}  {regions:>4} regions  key={key}")
        if result is not None:
            ok += 1
            if "keyError" in result:
                key_failed += 1
            rn_failed += result.get("romanNumeralErrors", 0)

    print()
    print(f"{'-'*60}")
    print(f"  Total retrieved : {total}")
    if apply_filter:
        print(f"  Accepted        : {accepted}")
        print(f"  Rejected        : {rejected}")
        for reason, count in sorted(reject_reasons.items(), key=lambda x: -x[1]):
            print(f"    {reason:<30} {count}")
    print(f"  Succeeded       : {ok} / {accepted if apply_filter else total}")
    print(f"  Key analysis failed (key 'unknown') : {key_failed}")
    print(f"  Roman numerals failed (written '?') : {rn_failed}")
    print(f"  Output dir      : {output_dir}/")
    print(f"{'-'*60}")


# ── CLI ─────────────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Export Bach chorales from music21 to MusicXML + harmonic analysis JSON.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--composer", default="bach",
                        help="Composer name as in music21 corpus (default: bach)")
    # OI-130 (DT-24): default output is SCRATCH, never tools/corpus. Regenerating the music21
    # analysis files the corpus readers use is a deliberate re-baseline that must name tools/corpus
    # EXPLICITLY (as REPRODUCIBILITY.md documents), so a bare run can never overwrite them.
    parser.add_argument("--output", default="C:/tmp/music21_batch_out",
                        help="Directory for output files (default: a scratch dir; pass tools/corpus "
                             "EXPLICITLY to re-baseline the music21 analysis files there)")
    parser.add_argument("--single", metavar="NAME",
                        help="Process one score and print diagnostic to stdout")
    parser.add_argument("--allow-version-mismatch", action="store_true",
                        help="OI-130: proceed even if music21 != the pinned %s (a deliberate "
                             "re-baseline of music21's analysis)" % MUSIC21_PIN)
    args = parser.parse_args()

    # OI-130: enforce the music21 pin at run start (run_batch / process_chorale check it again for
    # callers that do not pass through here).
    enforce_music21_pin(args.allow_version_mismatch)

    if args.single:
        run_single(args.single)
    else:
        run_batch(Path(args.output), composer=args.composer,
                  allow_version_mismatch=args.allow_version_mismatch)


if __name__ == "__main__":
    main()
