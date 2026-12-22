#!/usr/bin/env python3
"""
dcml_parser.py — Parses harmonic annotation files in two formats:

1. DCML TSV format (the ABC Beethoven corpus and the other DCML corpora):
   TSV with columns mn, mn_onset, quarterbeats(_all_endings), globalkey, localkey,
   relativeroot, chord, numeral, … (mn_onset and quarterbeats as whole-note- and
   quarter-fraction strings; see parse_abc_harmonies_file).

2. rntxt format (When in Rome corpus):
   Plain-text Roman numeral annotations with inline key changes.
   Example line: "m3 IV b2.5 viio6 b3 I"

Usage:
    from dcml_parser import parse_abc_harmonies_file, parse_rntxt_file, find_wir_file
    regions = parse_abc_harmonies_file("path/to/bwv66.6.harmonies.tsv")  # DCML TSV
    regions = parse_rntxt_file("path/to/analysis.txt")     # When in Rome rntxt
    regions = load_wir_regions(wir_base, "bwv66.6")          # the graded When in Rome labels:
                                                             # transposition-corrected, each placed
                                                             # at its tick in the score (OI-390),
                                                             # a written-out repeat unfolded; [] for
                                                             # a stem on the leave-out list (OI-405);
                                                             # WirPlacementStop for a stem it can
                                                             # neither place nor find listed
"""

import csv
import json
import os
import re
import sys
from dataclasses import dataclass, field, replace
from fractions import Fraction
from typing import List, Optional


# Ticks per quarter note.  batch_analyze defines region durations as ticks/480,
# so the GT absolute tick from a quarter-position is quarterbeats * 480 (audit
# L4.1: exact, pickup-aware, verified tick-for-tick on 18 pieces / 3 corpora).
TICKS_PER_QUARTER = 480


@dataclass
class DcmlRegion:
    measure_number: int
    # 1 + the label's onset within its measure, in the annotation's OWN unit, so the field has no
    # single unit (F-7.11-8): on the TSV path the DCML `mn_onset`, a fraction of a WHOLE note
    # (beat 1.5 = a half note into the bar); on the RomanText path the file's beat token, counted
    # in the meter's own beat (a half note in 3/2, a dotted quarter in 6/8; music21_beat_offset).
    # Never compare beats across the two paths or read them as quarters: a label is placed by
    # abs_tick (set from `quarterbeats` on the TSV path, and by load_wir_regions on every label
    # it returns).
    beat: float
    global_key: str
    local_key: str
    chord_symbol: str       # raw DCML chord string (e.g. "V65")
    roman_numeral: str      # extracted numeral (e.g. "V")
    root_pc: Optional[int]  # computed from numeral + local key, or None
    # Absolute tick of the annotation onset, derived from the DCML
    # `quarterbeats` column (round(Fraction(quarterbeats) * 480)).  Present on
    # the TSV path (parse_abc_harmonies_file).  On the rntxt path (When in Rome
    # has no absolute-quarter column) parse_rntxt_file leaves it None and
    # load_wir_regions sets it from the stem's score on every label it returns
    # (OI-390; a stem it cannot place is left out or stops the reader, never
    # graded on measure-anchored reconstruction).
    # When present, the comparator aligns by this exact tick instead of
    # rebuilding ticks from measure_number+beat (audit P0/L4.1).
    abs_tick: Optional[int] = None
    # ── L6 oracle columns (additive; TSV path only) ──────────────────────────
    # The DCML `cadence` and `phraseend` GT columns, carried verbatim when the
    # row bears one (else None).  These are the Layer-6 punctuation-span /
    # cadence-location oracles (design §10); they do NOT participate in the RN /
    # root / key read surface — purely additive, so the BIR gate is byte-identical.
    # NOTE: a cadence/phraseend marker may sit on a REST row (empty numeral) that
    # this region stream skips (10.7% of phraseend, 1.1% of cadence markers across
    # the dev beds).  For a COMPLETE marker-tick set independent of the numeral,
    # use parse_cadence_phrase_markers(); these region fields only carry the marker
    # of a region that also bears a scoreable numeral.
    cadence: Optional[str] = None
    phraseend: Optional[str] = None
    # ── L4 / pedal evidence columns (additive; TSV path only) ────────────────
    # The DLC `figbass` and `pedal` GT columns, carried verbatim when the row
    # bears one (else None).  `figbass` = the inversion figured-bass digits
    # (e.g. "6", "64", "7", "65", "43", "2") — the notated-inversion / N10
    # evidence channel.  `pedal` = the pedal-point column (the sustained scale
    # degree beneath the harmony) — the N20 pedal-point-span GT.  Like
    # cadence/phraseend these do NOT participate in the RN / root / key read
    # surface — purely additive, so the BIR gate is byte-identical.  Present on
    # the TSV path (parse_abc_harmonies_file); None on the rntxt path (When in
    # Rome has no figured-bass / pedal columns).  Exposed at the Wave-3 addendum
    # (cc_wave3_addendum_report.md); no consumer reads them yet.
    figbass: Optional[str] = None
    pedal: Optional[str] = None
    # ── A pivot's first reading (additive; RomanText path only; F-7.S-32) ─────
    # A pivot is one chord written in two keys at once: two numerals at one beat, the second
    # preceded by the new key's token (`b4 vi C: ii`, `I || f: III`; M-S28 (f) as amended). This
    # region carries the SECOND numeral in the new key (the measurement names the new key in
    # advance, M-S28 (f)); `pivot_first` carries the FIRST numeral, read in the prevailing key, as
    # a DcmlRegion of its own at the same measure and beat with no tick of its own (the two
    # numerals hold one span). None for every region that is not a pivot. No grader reads it
    # yet: the acceptable share that credits either reading (M-S28 (f), M-S15) is not built.
    pivot_first: Optional["DcmlRegion"] = None


# OI-126: parse_dcml_file (superseded DCML-TSV parser) was DELETED here — it had no live
# consumer (superseded by parse_abc_harmonies_file) and carried a dormant pre-P0 silent-drop
# `except (ValueError, KeyError): continue`. The live TSV parser is parse_abc_harmonies_file.


# Scale degree semitones from tonic for major and minor
_DEGREE_SEMITONES_MAJOR = [0, 2, 4, 5, 7, 9, 11]  # I II III IV V VI VII
_DEGREE_SEMITONES_MINOR = [0, 2, 3, 5, 7, 8, 10]  # i ii bIII iv v bVI bVII

_DEGREE_MAP = {
    'I': 0, 'II': 1, 'III': 2, 'IV': 3, 'V': 4, 'VI': 5, 'VII': 6,
}

# The seven degree tokens as one regex alternation, longest first where one is a prefix of another
# (VII before VI before V, IV before I, III before II before I). The one spelling of the degrees for
# every reader of a numeral: _DEGREE_TOKEN, _NUMERAL_TOKEN, _RNTXT_TARGET_RE (H-7.11-29, #6).
_DEGREE_ALTERNATION = 'VII|VI|IV|V|III|II|I'

_NOTE_TO_PC = {
    'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11,
}

# Canonical pc -> note-name (uppercase = the major spelling). Single-sourced here and
# reused by _resolve_dcml_key and the OI-142 transposition helper (#6). Grading uses only
# tonic pc + major/minor case, so any enharmonic spelling of a pc is faithful.
_PC_TO_NOTE = {0: 'C', 1: 'C#', 2: 'D', 3: 'Eb', 4: 'E', 5: 'F',
               6: 'F#', 7: 'G', 8: 'Ab', 9: 'A', 10: 'Bb', 11: 'B'}


def _key_to_tonic_pc(key: str) -> int:
    """Convert DCML key string (e.g. 'C', 'f#', 'Bb') to tonic pitch class."""
    if not key:
        return 0
    base = key[0].upper()
    pc = _NOTE_TO_PC.get(base, 0)
    suffix = key[1:].lower()
    pc = (pc + suffix.count('#') - suffix.count('b')) % 12
    return pc


# The two rooting conventions for a Roman numeral (fix plan run 1, piece M1).  Every caller of
# _compute_root_pc, _resolve_dcml_key and _resolve_effective_dcml_key names one; there is no default,
# because the two annotation standards root the same written numeral differently in a minor key.
#
# - CONVENTION_DCML: the DCML standard of the TSV corpora, as ms3 implements it (ms3 2.7.1's
#   `roman_numeral2semitones`, as read for the fix lists' row M1,
#   records/cowork/fix_plan/fix_lists_groups1_2_2026_12_21.md): the degree's semitones from the
#   major table or, in a minor key, the natural-minor table, WHATEVER THE NUMERAL'S CASE (case
#   gives the chord's or the key's mode only), plus one semitone per '#' and minus one per 'b',
#   any number of them.  In C minor: vi and VI -> 8, vii and VII -> 10, #vii -> 11, #vi -> 9.
# - CONVENTION_ROMANTEXT: for the When in Rome files; the reading of music21's
#   `roman.RomanNumeral` at its default minor-sixth/seventh setting (QUALITY, per OI-385; music21's
#   own RomanText reader defaults to CAUTIONARY, which differs only on a signed lower-case vi / vii
#   in a minor key): a lower-case vi / vii in a minor key roots a semitone above the natural-minor
#   degree (vi -> +9, vii -> +11), an upper-case VI / VII on it (+8, +10); then one '#' or 'b'
#   prefix.  Two accidentals are not read (None for a numeral; the key resolver falls back to its
#   reference key).  This is the parser's behavior before M1, kept value for value (pinned by
#   tools/tests/test_dcml_root_conventions.py).
CONVENTION_DCML = 'DCML'
CONVENTION_ROMANTEXT = 'RomanText'
_CONVENTIONS = (CONVENTION_DCML, CONVENTION_ROMANTEXT)

_DEGREE_TOKEN = re.compile(rf'^({_DEGREE_ALTERNATION})')
_LEADING_ACCIDENTALS = re.compile(r'^[#b]*')


def _check_convention(convention: str) -> None:
    """Raise on a convention that is not one of the two (outside every fallback `except`, so a
    caller's mistake is never folded into a None root or a fallback key)."""
    if convention not in _CONVENTIONS:
        raise ValueError(f"unknown rooting convention {convention!r}; "
                         f"expected one of {_CONVENTIONS}")


def _numeral_semitones(numeral: str, minor: bool, convention: str) -> Optional[tuple]:
    """The one degree reading shared by _compute_root_pc and _resolve_dcml_key.

    Returns ``(semitones above the tonic, mod 12; the numeral with its leading accidentals
    stripped)``, or None when no degree follows the accidentals.  ``minor`` is the mode of the
    key the numeral is read in.  Figures and quality signs after the degree are ignored.
    """
    semitones = _DEGREE_SEMITONES_MINOR if minor else _DEGREE_SEMITONES_MAJOR
    n = numeral.lstrip()
    if convention == CONVENTION_DCML:
        accidentals = _LEADING_ACCIDENTALS.match(n).group(0)
        n = n[len(accidentals):]
        shift = accidentals.count('#') - accidentals.count('b')
    else:
        shift = 0
        if n.startswith('b'):
            shift = -1; n = n[1:]
        elif n.startswith('#'):
            shift = 1; n = n[1:]

    degree_match = _DEGREE_TOKEN.match(n.upper())
    if not degree_match:
        return None
    degree_token = degree_match.group(1)
    degree_idx = _DEGREE_MAP[degree_token]
    offset = semitones[degree_idx]

    # RomanText only (music21's case rule): a lower-case vi / vii in a minor key is the raised
    # submediant / leading tone, a semitone above the natural-minor degree; the explicit prefix
    # is applied on top (so #vio -> +10, #viio -> +0, as music21).  DCML has no case rule.
    if (convention == CONVENTION_ROMANTEXT and minor and degree_idx in (5, 6)
            and n[:len(degree_token)].islower()):
        offset += 1

    return (offset + shift) % 12, n


def _compute_root_pc(numeral: str, key: str, *, convention: str) -> Optional[int]:
    """
    Compute root pitch class from a Roman numeral and key string, under ``convention``
    (CONVENTION_DCML or CONVENTION_ROMANTEXT; see their comment).
    Returns None if the numeral cannot be parsed.
    Key: uppercase = major (e.g. 'G'), lowercase = minor (e.g. 'g').
    """
    _check_convention(convention)
    try:
        tonic_pc  = _key_to_tonic_pc(key)
        is_minor  = key[0].islower() if key else False
        found = _numeral_semitones(numeral, is_minor, convention)
        if found is None:
            return None
        return (tonic_pc + found[0]) % 12
    except (AttributeError, IndexError, KeyError, TypeError, ValueError):
        # OI-123: narrowed from a bare `except Exception` — the expected failure is a malformed
        # numeral/key string (returns None = "no GT root"); a genuinely unexpected exception now
        # PROPAGATES so a systematic parser bug cannot silently reduce GT root coverage.
        return None


def _parse_fraction(value: str, default: Fraction = Fraction(0)) -> Fraction:
    """Parse a DCML numeric cell as an exact Fraction.

    DCML TSV numeric columns (mn_onset, quarterbeats, duration_qb, …) hold
    *fraction strings* like "1/2", "3/8", "7/16", "9/2", "0": mn_onset counts
    whole notes, quarterbeats and duration_qb count quarter notes (F-7.11-8).
    ``float("1/2")`` raises ValueError — the bug (audit P0) that silently
    dropped 58.9% of all annotations via a bare ``except: continue``.
    ``Fraction("1/2")`` parses them exactly; ``Fraction("0")`` and integer
    strings parse too.  Empty cells return the default.
    """
    s = (value or '').strip()
    if not s:
        return default
    return Fraction(s)


# The row readers shared by the two TSV readers (parse_abc_harmonies_file and
# parse_cadence_phrase_markers), so that a region's tick and a marker's tick come from one
# arithmetic and one fallback rule, and a measure number is read one way (H-7.11-27, #6).

def _other_onset_col(abs_onset_col: str) -> str:
    """The quarterbeats column used when ``abs_onset_col`` is empty for a row."""
    return 'quarterbeats_all_endings' if abs_onset_col == 'quarterbeats' else 'quarterbeats'


def _row_measure_number(row: dict) -> int:
    """The row's measure number (`mn`, else `mc`). Raises ValueError or TypeError when the cell
    cannot be read: an unreadable measure number is never read as 0, which is itself a measure
    (the anacrusis; H-7.11-28)."""
    return int(row.get('mn', row.get('mc', 0)))


def _row_beat(row: dict) -> float:
    """1 + the row's `mn_onset`, a fraction of a WHOLE note (not quarter beats; F-7.11-8)."""
    return float(_parse_fraction(row.get('mn_onset', '0'))) + 1.0


def _row_abs_tick(row: dict, abs_onset_col: str) -> Optional[int]:
    """round(Fraction(<abs_onset_col>) * 480), the other quarterbeats column standing in when the
    chosen one is empty for the row; None when both are empty."""
    qb_raw = row.get(abs_onset_col, '') or row.get(_other_onset_col(abs_onset_col), '')
    if (qb_raw or '').strip():
        return round(_parse_fraction(qb_raw) * TICKS_PER_QUARTER)
    return None


# How many skipped rows a reader's stderr line names by example (H-7.11-26: one constant).
_SKIP_EXAMPLES_SHOWN = 3


def _report_skips(path: str, local_skips: list, skipped: Optional[list], what: str) -> None:
    """Hand a reader's skipped rows to the caller's collector, or name them on stderr when the
    caller gave none, so a skipped row never vanishes silently."""
    if skipped is not None:
        skipped.extend(local_skips)
    elif local_skips:
        print(f"[dcml_parser] {os.path.basename(path)}: skipped "
              f"{len(local_skips)} {what}: "
              f"{local_skips[:_SKIP_EXAMPLES_SHOWN]}"
              f"{' …' if len(local_skips) > _SKIP_EXAMPLES_SHOWN else ''}",
              file=sys.stderr)


def parse_abc_harmonies_file(
        path: str,
        abs_onset_col: str = 'quarterbeats_all_endings',
        skipped: Optional[list] = None,
) -> List[DcmlRegion]:
    """
    Parse an ABC / DCML .harmonies.tsv file (used by ALL TSV corpora — corelli,
    mozart, chopin, beethoven, grieg, schumann, dvorak, tchaikovsky, cpe_bach,
    bach_suites).

    The TSV uses column 'mn' (measure number) and 'mn_onset' (the onset within
    the measure, 0-indexed, as a FRACTION OF A WHOLE NOTE, e.g. "1/4" = one
    quarter note in; F-7.11-8).  ``beat = float(mn_onset) + 1.0``: 1 + a
    whole-note fraction, NOT a quarter beat (DcmlRegion.beat has no single unit;
    the comparators place a label by abs_tick).  Per audit P0, numeric cells are
    parsed with :class:`fractions.Fraction`,
    NOT ``float`` — ``float("1/4")`` raised ``ValueError`` and a bare
    ``except: continue`` discarded every off-downbeat annotation (58.9% of GT).

    Absolute alignment (audit L4.1): each region carries ``abs_tick =
    round(Fraction(<abs_onset_col>) * 480)`` so the comparator aligns by exact
    tick instead of the measure-anchor reconstruction (which only ever saw the
    surviving downbeats and ballooned each span to a whole measure).

    ``abs_onset_col`` defaults to ``'quarterbeats_all_endings'`` — the absolute
    quarter position counting EVERY written ending once, which matches our
    repeat-unexpanded reading (no ``expandRepeats`` anywhere in the pipeline).
    This resolves audit P4 universally and as a real fix, not a quarantine: on
    repeat-bearing movements plain ``quarterbeats`` runs ~bars ahead (it elides
    first-ending material), and using it made Beethoven align ~12pp worse; the
    all-endings column recovers every one of the 29 repeat-bearing Beethoven
    movements (and chopin/mozart/schumann/grieg/bach_suites repeats) while being
    BYTE-IDENTICAL on movements without repeats (where the two columns are
    equal).  If the chosen column is empty for a row, the other quarterbeats
    column is used as a fallback so a sparsely-populated column never silently
    drops abs_tick.

    The 'numeral' column contains the Roman numeral (e.g. 'I', 'V', 'IV'); the
    'localkey' column contains the local key (absolute, or a Roman numeral
    relative to globalkey, resolved before computing root_pc).

    ``skipped``: if a list is supplied, each unparseable/empty-numeral row that
    is NOT a deliberate rest is appended as ``(row_index, reason)`` so no row is
    silently discarded (audit P0: narrow the bare except).  Rows that are
    legitimate rests ('.', '~', '@none', empty numeral) are NOT recorded as
    skips — they carry no harmony to score.
    """
    regions = []
    local_skips: list = []
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f, delimiter='\t')
        for idx, row in enumerate(reader):
            numeral = row.get('numeral', '')
            if not numeral or numeral in ('.', '~', '@none'):
                continue  # deliberate rest / unannotated — not a drop
            try:
                mn = _row_measure_number(row)
                beat = _row_beat(row)  # 1 + a whole-note fraction (F-7.11-8)
                globalkey = row.get('globalkey', '')
                localkey = row.get('localkey', '')
                relativeroot = row.get('relativeroot', '')
                chord = row.get('chord', '')

                abs_tick = _row_abs_tick(row, abs_onset_col)

                # L6 oracle columns (additive) — carried verbatim, None when empty.
                cadence = (row.get('cadence') or '').strip() or None
                phraseend = (row.get('phraseend') or '').strip() or None
                # figbass (N10 inversion figured-bass) + pedal (N20 pedal-point) —
                # additive, carried verbatim, None when empty.  No consumer reads
                # them yet (Wave-3 addendum exposure); the RN read surface is unchanged.
                figbass = (row.get('figbass') or '').strip() or None
                pedal = (row.get('pedal') or '').strip() or None

                # The DCML rooting convention (ms3's rule) for the key, the applied
                # target and the numeral alike (fix plan run 1, M1).
                effective_key = _resolve_effective_dcml_key(
                    localkey, globalkey, relativeroot, convention=CONVENTION_DCML)
                regions.append(DcmlRegion(
                    measure_number=mn,
                    beat=beat,
                    global_key=globalkey,
                    local_key=localkey,
                    chord_symbol=chord,
                    roman_numeral=numeral,
                    root_pc=_compute_root_pc(numeral, effective_key,
                                             convention=CONVENTION_DCML),
                    abs_tick=abs_tick,
                    cadence=cadence,
                    phraseend=phraseend,
                    figbass=figbass,
                    pedal=pedal,
                ))
            except (ValueError, KeyError, ZeroDivisionError) as exc:
                # A genuinely malformed harmony row.  Record it — do NOT let it
                # vanish into a bare `continue` (the P0 failure mode).
                local_skips.append((idx, f"{type(exc).__name__}: {exc}"))
                continue

    # No collector supplied — the count is surfaced so a silent drop can't recur.
    _report_skips(path, local_skips, skipped, "malformed harmony row(s)")

    regions.sort(key=lambda r: (r.measure_number, r.beat))
    return regions


@dataclass
class DcmlMarker:
    """A single L6-oracle marker (a `cadence` or `phraseend` cell) from a DCML
    .harmonies.tsv row, carried with its absolute tick.  Unlike a DcmlRegion this
    is emitted for EVERY row bearing the column — including rest rows (empty
    numeral) that the region stream skips — so the marker-tick set is complete."""
    abs_tick: Optional[int]   # round(Fraction(<quarterbeats col>) * 480), or None
    label: str                # verbatim cell value (e.g. "PAC", "HC.SIM", "}{")
    measure_number: int
    beat: float
    kind: str                 # 'cadence' or 'phraseend'


def parse_cadence_phrase_markers(
        path: str,
        abs_onset_col: str = 'quarterbeats_all_endings',
        skipped: Optional[list] = None,
) -> "tuple[List[DcmlMarker], List[DcmlMarker]]":
    """Extract the DCML `cadence` and `phraseend` GT markers from a
    .harmonies.tsv, INDEPENDENT of the `numeral` column.

    Returns ``(cadence_markers, phraseend_markers)``, each sorted by abs_tick.

    ``skipped``: a marker row whose measure number cannot be read is not placed
    in measure 0 (which is itself the anacrusis; H-7.11-28): it is left out and
    appended as ``(row_index, reason)`` to ``skipped`` when a list is supplied,
    else named on stderr — the region reader's rule.

    Why a dedicated reader (not just the DcmlRegion fields): a marker may sit on a
    REST row (deliberate rest / unannotated harmony — empty numeral) that
    :func:`parse_abc_harmonies_file` skips.  Measured across the L6 dev beds, that
    is **10.7% of phraseend markers** and **1.1% of cadence markers** — dropping
    them would corrupt the punctuation-span-boundary GT set.  This reader visits
    every row and keeps every non-empty cell, so the oracle tick set is complete.

    Tick derivation is the RN read surface's own (_row_abs_tick: the same
    ``round(Fraction(<abs_onset_col>) * TICKS_PER_QUARTER)`` and the same
    all-endings / plain-quarterbeats fallback, one function for both readers), so
    marker ticks and region ticks live on one tick basis.  ``abs_tick`` is None
    only when both quarterbeats columns are empty for the row.
    """
    cadence_markers: List[DcmlMarker] = []
    phrase_markers: List[DcmlMarker] = []
    local_skips: list = []
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f, delimiter='\t')
        for idx, row in enumerate(reader):
            cad = (row.get('cadence') or '').strip()
            phr = (row.get('phraseend') or '').strip()
            if not cad and not phr:
                continue
            try:
                mn = _row_measure_number(row)
            except (ValueError, TypeError) as exc:
                local_skips.append((idx, f"{type(exc).__name__}: {exc}"))
                continue
            beat = _row_beat(row)
            abs_tick = _row_abs_tick(row, abs_onset_col)
            if cad:
                cadence_markers.append(
                    DcmlMarker(abs_tick, cad, mn, beat, 'cadence'))
            if phr:
                phrase_markers.append(
                    DcmlMarker(abs_tick, phr, mn, beat, 'phraseend'))

    _report_skips(path, local_skips, skipped,
                  "marker row(s) with an unreadable measure number")

    _tick_key = lambda m: (m.abs_tick if m.abs_tick is not None else -1,
                           m.measure_number, m.beat)
    cadence_markers.sort(key=_tick_key)
    phrase_markers.sort(key=_tick_key)
    return cadence_markers, phrase_markers


def _resolve_dcml_key(localkey: str, globalkey: str, *, convention: str) -> str:
    """
    Resolve a local key string to an absolute key string suitable for
    _compute_root_pc(), under ``convention`` (CONVENTION_DCML or
    CONVENTION_ROMANTEXT; see their comment).

    localkey is either:
    - An absolute key (e.g. 'F', 'g', 'Bb') — used directly.
    - A relative Roman numeral (e.g. 'I', 'IV', 'vi') — the tonic of the local
      key is the numeral's root in globalkey, by the same rule as
      _compute_root_pc; the numeral's case gives the local key's mode only.
    - A chain of them ('vi/V', 'V/vi', 'bIII/bIII/V') — read right to left: the
      last link is resolved in globalkey, and each link to its left in the key
      the link to its right names (F-7.11-9). This is ms3 2.7.1's rule for a
      chained local key or relativeroot (resolve_relative_keys / rel2abs_key,
      read in its wheel; tools/tests/test_dcml_key_chains.py holds its examples).

    Returns a key string like 'C', 'g', 'f#' etc.
    If resolution fails, falls back to globalkey (for a chain: to the key the
    links to its right name).
    """
    _check_convention(convention)
    if not localkey:
        return globalkey

    # If localkey looks like an absolute key (starts with A-G or a-g followed
    # by optional #/b), use it directly.
    if re.match(r'^[A-Ga-g][#b]?$', localkey):
        return localkey

    if '/' in localkey:
        head, _, last = localkey.rpartition('/')
        return _resolve_dcml_key(
            head, _resolve_dcml_key(last, globalkey, convention=convention),
            convention=convention)

    # Otherwise treat it as a Roman numeral relative to globalkey.
    try:
        global_tonic = _key_to_tonic_pc(globalkey)
        global_minor = globalkey[0].islower() if globalkey else False
        found = _numeral_semitones(localkey, global_minor, convention)
        if found is None:
            return globalkey
        offset, n = found
        local_minor = n[0].islower()
        local_tonic_pc = (global_tonic + offset) % 12

        # Convert pitch class back to a note name (single-sourced module constant, #6)
        note = _PC_TO_NOTE.get(local_tonic_pc, 'C')
        return note.lower() if local_minor else note
    except (AttributeError, IndexError, KeyError, TypeError, ValueError):
        # OI-123: narrowed from a bare `except Exception` — the expected failure is a malformed
        # localkey (falls back to globalkey); an unexpected exception now PROPAGATES.
        return globalkey


def _resolve_effective_dcml_key(localkey: str, globalkey: str, relativeroot: str = '',
                                *, convention: str) -> str:
    """
    Resolve the effective tonic for a DCML row before applying the row's numeral,
    under ``convention`` (both steps use it).

    Resolution order:
      1. Resolve localkey against the global key.
      2. If relativeroot is present (e.g. III, v, or a chain such as V/vi),
         resolve that tonicized area against the already-resolved local key,
         through every link of a chain (_resolve_dcml_key; F-7.11-9).

    This preserves plain rows while giving applied/secondary functions their
    correct absolute root pitch classes.
    """
    effective_key = _resolve_dcml_key(localkey, globalkey, convention=convention)

    if relativeroot and relativeroot not in ('.', '@none'):
        effective_key = _resolve_dcml_key(relativeroot, effective_key, convention=convention)

    return effective_key


# OI-126: find_dcml_file was DELETED here — it had ZERO references anywhere in the repo (TSV
# lookup is done by compare_rn._find_tsv; WiR by find_wir_file). Dead code (#6/#12).


# ══════════════════════════════════════════════════════════════════════════
# rntxt format parser (When in Rome corpus)
# ══════════════════════════════════════════════════════════════════════════

# Matches a key-change token like "G:", "d:", "f#:", "Bb:"
_KEY_TOKEN = re.compile(r'^[A-Ga-g][b#]?:$')

# Matches a beat-position token like "b1", "b2.5", "b3.75"
_BEAT_TOKEN = re.compile(r'^b(\d+(?:\.\d+)?)$')

# Matches the start of a Roman numeral (optionally preceded by b or # alteration)
_NUMERAL_TOKEN = re.compile(
    rf'^[b#]?(?:{_DEGREE_ALTERNATION})',
    re.IGNORECASE
)

# The When in Rome guide's cadential six-four, `Cad64` ("Both 'I64' and 'Cad64' are supported";
# M-S26 (a)): pinned to the reading of `I64` under M-S3 (e), so it is read as the tonic in second
# inversion; its chord_symbol stays `Cad64`. `Cad` and `Cad.` (cadence marks) are skipped below.
_CAD64_TOKEN = re.compile(r'^Cad64(?=$|/)')

# The Neapolitan, `N` / `N6` (and `Nmaj7`), as the When in Rome chorales write it: a major triad on
# the lowered second degree (M-S24 (a) 4), so it is read as `bII` with its figure; its chord_symbol
# stays as written (H-7.11-43). A word that begins with N (`No`) is not a label.
_NEAPOLITAN_TOKEN = re.compile(r'^N(?=$|\d|/|maj)')

# Tokens to silently skip
_SKIP_TOKENS = {'||', ':||', '|', '|:', '||:', 'Cad.', 'Cad'}

# A RomanText measure-range repetition line (`m32-33 = m26-27`: measures 32-33 repeat 26-27). The
# reader does not copy measures (the copy rule is music21's and is not implemented here), so such
# a line is refused, never dropped (H-7.11-37).
_RNTXT_MEASURE_RANGE_LINE = re.compile(r'^m\d+(?:-\d+)?\s*=')

# A tonicization target is a bare Roman-numeral degree (optionally accidental).
# Used to disambiguate the OVERLOADED slash in WiR rntxt: a '/' precedes a
# tonicization ('V/vi') but ALSO appears inside figured-bass inversions
# ('V6/5', '4/3') and the half-diminished sigil ('vii/o7').  Only a trailing
# slash-segment that is a pure degree token is a tonicization.
_RNTXT_TARGET_RE = re.compile(
    rf'^[#b]?(?:{_DEGREE_ALTERNATION}|{_DEGREE_ALTERNATION.lower()})$')


def _split_rntxt_applied(numeral: str) -> tuple[str, str]:
    """Split a WiR rntxt numeral into (primary_chord, tonicization_target).

    The trailing '/'-segment is treated as a tonicization target ONLY when it is
    a bare Roman-numeral degree; otherwise the slash belongs to a figured-bass
    inversion ('V6/5' -> ('V6/5', '')) or the half-dim sigil ('vii/o7' ->
    ('vii/o7', '')).  'V/vi' -> ('V', 'vi'); 'V6/5/iv' -> ('V6/5', 'iv');
    'vii/o7/V' -> ('vii/o7', 'V').  It peels ONE level ('V/V/V' -> ('V/V', 'V'));
    the reader roots a label through the whole chain with
    _split_rntxt_applied_chain, which peels them all.
    """
    if '/' not in numeral:
        return numeral, ''
    head, _, tail = numeral.rpartition('/')
    if _RNTXT_TARGET_RE.match(tail):
        return head, tail
    return numeral, ''


def _split_rntxt_applied_chain(numeral: str) -> tuple[str, str]:
    """Split a WiR rntxt numeral into (base chord, its whole applied chain), peeling every trailing
    target level with _split_rntxt_applied: 'V6/5/V/III' -> ('V6/5', 'V/III'); 'V/vi' ->
    ('V', 'vi'); 'V6/5' -> ('V6/5', ''). The chain is in RomanText's reading order and is resolved
    by _resolve_dcml_key right to left (F-7.11-9). tools/joint_estimator/normalize.py's
    _peel_applied repeats this loop (#6; outside this run's files)."""
    targets: list = []
    cur = numeral
    while True:
        prim, tgt = _split_rntxt_applied(cur)
        if not tgt:
            break
        targets.append(tgt)
        cur = prim
    return cur, '/'.join(reversed(targets))


def _rntxt_reading(tok: str) -> Optional[str]:
    """The numeral a measure-line token is read as, or None when the token is not a label: a
    Roman numeral as written; `Cad64` as `I64` (M-S26 (a)); the Neapolitan `N…` as `bII…`
    (M-S24 (a) 4)."""
    if _NUMERAL_TOKEN.match(tok):
        return tok
    if _CAD64_TOKEN.match(tok):
        return 'I64' + tok[len('Cad64'):]
    if _NEAPOLITAN_TOKEN.match(tok):
        return 'bII' + tok[1:]
    return None


def _rntxt_region(measure_number: int, beat: float, global_key: str, key: str, token: str,
                  reading: str) -> DcmlRegion:
    """One RomanText label as a DcmlRegion: `token` as written (chord_symbol), read as `reading`
    in `key`."""
    # Applied / secondary chords (V/V, viio7/V, V65/IV): resolve the
    # tonicized target to its absolute key BEFORE rooting the primary
    # numeral, exactly as the TSV path does via relativeroot (audit P1).
    # The previous code rooted the primary in the LOCAL key — e.g.
    # 'V/vi' in B-flat was rooted F instead of the true D (877/880
    # applied rntxt rows mis-rooted, 0.3% oracle agreement).
    # The RomanText rooting convention (music21's case rule), unchanged by
    # fix plan run 1, M1. A chain ('V/V/III') is resolved through every level
    # (F-7.11-9; music21's RomanNumeral reads it the same way).
    primary, target = _split_rntxt_applied_chain(reading)
    effective_key = (_resolve_dcml_key(target, key, convention=CONVENTION_ROMANTEXT)
                     if target else key)
    root_pc = _compute_root_pc(primary, effective_key, convention=CONVENTION_ROMANTEXT)
    return DcmlRegion(
        measure_number=measure_number,
        beat=beat,
        global_key=global_key,
        local_key=key,
        chord_symbol=token,
        roman_numeral=primary,
        root_pc=root_pc,
    )


def parse_rntxt_file(path: str) -> List[DcmlRegion]:
    """
    Parse a When-in-Rome rntxt annotation file.
    Returns list of DcmlRegion sorted by measure + beat.

    rntxt format (per measure line):
        m{N} [b{beat}] [Key:] Numeral [b{beat}] [Key:] Numeral ...
    Variant lines (m{N}var{K}) and Note: lines are skipped; a measure-range
    repetition line (`m32-33 = m26-27`) raises ValueError (H-7.11-37).
    Key changes are tracked; the current key applies to all subsequent chords.
    A beat is the file's beat token, in the meter's own beat (F-7.11-8).
    A pivot (two numerals at one beat, the second after the new key's token)
    gives one region: the second numeral in the new key, with the first, in the
    prevailing key, as its `pivot_first` (M-S28 (f) as amended; F-7.S-32).
    """
    global_key = 'C'
    current_key = global_key
    regions: List[DcmlRegion] = []
    header_done = False

    with open(path, encoding='utf-8') as f:
        lines = f.readlines()

    for raw_line in lines:
        line = raw_line.strip()

        if not header_done:
            if line.startswith('m') and not line.startswith('Note:'):
                header_done = True
            else:
                continue

        if not line.startswith('m'):
            continue

        if _RNTXT_MEASURE_RANGE_LINE.match(line):
            raise ValueError(f"{path}: a measure-range repetition line, which this reader does "
                             f"not copy (H-7.11-37): {line!r}")

        # Skip variant lines (mNvarK)
        measure_match = re.match(r'^m(\d+)(var\d+)?\s', line)
        if not measure_match:
            continue
        if measure_match.group(2):
            continue

        measure_number = int(measure_match.group(1))
        tokens = line.split()[1:]

        current_beat = 1.0
        # The last label at each (measure, beat): (key, token, reading, the pivot's first
        # (key, token, reading) or None). A label at a beat that already holds one replaces it;
        # when the new key's token came between the two, the earlier is kept as the pivot's
        # first reading (M-S28 (f); F-7.S-32).
        beat_chords: dict = {}
        key_since_label = False

        i = 0
        while i < len(tokens):
            tok = tokens[i]
            i += 1

            if tok in _SKIP_TOKENS:
                continue

            beat_m = _BEAT_TOKEN.match(tok)
            if beat_m:
                current_beat = float(beat_m.group(1))
                key_since_label = False
                continue

            if _KEY_TOKEN.match(tok):
                current_key = tok[:-1]
                key_since_label = True
                # Update global_key from first key seen (approximate)
                if global_key == 'C' and not regions:
                    global_key = current_key
                continue

            reading = _rntxt_reading(tok)
            if reading is not None:
                earlier = beat_chords.get(current_beat)
                first = earlier[:3] if (earlier is not None and key_since_label) else None
                beat_chords[current_beat] = (current_key, tok, reading, first)
                key_since_label = False
                continue

        for beat, (key, token, reading, first) in sorted(beat_chords.items()):
            region = _rntxt_region(measure_number, beat, global_key, key, token, reading)
            if first is not None:
                region = replace(region, pivot_first=_rntxt_region(
                    measure_number, beat, global_key, *first))
            regions.append(region)

    regions.sort(key=lambda r: (r.measure_number, r.beat))
    return regions


# ══════════════════════════════════════════════════════════════════════════
# When in Rome file lookup
# ══════════════════════════════════════════════════════════════════════════

# Cache: wir_base_dir → {bwv_stem: analysis_txt_path}
_WIR_CACHE: dict[str, dict[str, str]] = {}


def _build_wir_index(wir_base: str) -> dict[str, str]:
    """
    Scan the When-in-Rome Chorales directory and build a bwv_stem → analysis.txt
    path mapping by reading each remote.json for its music21 corpus path.

    A remote.json that cannot be read raises (OSError, or ValueError naming the
    file; H-7.11-46): one unreadable folder never shrinks the index silently.
    A root without the Chorales folder still gives an empty index (H-7.11-44,
    held: tools/tests/test_wir_placement_stops.py pins that behavior).
    """
    chorales_dir = os.path.join(wir_base, "Corpus", "Early_Choral",
                                "Bach,_Johann_Sebastian", "Chorales")
    index: dict[str, str] = {}

    try:
        folders = os.listdir(chorales_dir)
    except OSError:
        return index

    for folder in folders:
        rjson_path = os.path.join(chorales_dir, folder, "remote.json")
        txt_path   = os.path.join(chorales_dir, folder, "analysis.txt")
        if not os.path.exists(rjson_path) or not os.path.exists(txt_path):
            continue
        with open(rjson_path, encoding='utf-8') as f:
            try:
                data = json.load(f)
                m21paths = list(data.get("music21", []))
                stems = [re.sub(r'\.mxl$', '', m21path.split('/')[-1]) for m21path in m21paths]
            except (ValueError, AttributeError, TypeError) as exc:
                raise ValueError(f"{rjson_path}: unreadable remote.json "
                                 f"({type(exc).__name__}: {exc})") from exc
        for stem in stems:
            index[stem] = txt_path

    return index


def find_wir_file(wir_base: str, bwv_stem: str) -> Optional[str]:
    """
    Find the When-in-Rome analysis.txt for a given BWV stem (e.g. 'bwv66.6').
    wir_base: root of the cloned When-in-Rome repository.
    Returns full path to analysis.txt or None if not found.
    """
    if wir_base not in _WIR_CACHE:
        _WIR_CACHE[wir_base] = _build_wir_index(wir_base)
    return _WIR_CACHE[wir_base].get(bwv_stem)


# ══════════════════════════════════════════════════════════════════════════
# OI-142 corpus-transposition correction — the ONE shared WiR loading substrate
# ══════════════════════════════════════════════════════════════════════════
# 13 of 326 WiR-covered Bach-chorale editions are TRANSPOSED relative to their
# When-in-Rome reference (a constant whole-piece root offset; our reading follows
# the notated signature, the WiR edition is in another key — NOT a key-inference
# error). Per the user's 2026-07-12 decision (register OI-142, ARITHMETIC
# CORRECTION), the grading applies each piece's committed offset to the ground
# truth HERE — at the single loading substrate every graded consumer imports — so
# a corrected piece grades identically everywhere with no consumer-side special-
# casing. The offsets + their independent re-verification live in the committed
# data file below (no code carries the numbers). See CLAUDE.md gate block (A),
# cc_key_grading_rebaseline_report.md, cc_key_mode_inference_diagnosis_report.md §5.

_TRANSPOSE_OFFSETS_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "robust_stop",
    "corpus_transposition_offsets.json")
_TRANSPOSE_OFFSETS_CACHE: Optional[dict] = None


def _load_transposition_offsets() -> dict:
    """Load the committed OI-142 offsets file once ({stem: int offset}). A missing or
    malformed file is an error (OSError, ValueError, KeyError or TypeError), never an
    empty map: with no offsets the transposed editions would be graded, silently,
    against an annotation in another key (H-7.11-48; the leave-out list's rule)."""
    global _TRANSPOSE_OFFSETS_CACHE
    if _TRANSPOSE_OFFSETS_CACHE is None:
        with open(_TRANSPOSE_OFFSETS_PATH, encoding='utf-8') as f:
            data = json.load(f)
        _TRANSPOSE_OFFSETS_CACHE = {
            stem: int(entry["offset"]) % 12
            for stem, entry in data["offsets"].items()
        }
    return _TRANSPOSE_OFFSETS_CACHE


def wir_transposition_offset(stem: str) -> int:
    """The committed OI-142 transposition offset (semitones) for `stem`; 0 if not transposed."""
    return _load_transposition_offsets().get(stem, 0)


def wir_transposed_pc(stem: str, pc: int) -> int:
    """A pitch class read from `stem`'s When-in-Rome file by a SECOND parser (music21's
    romanText reader in the diagnostic scripts), moved by the stem's committed OI-142 offset, so
    that reader sees the same transposed edition as load_wir_regions; unchanged for a stem that
    is not transposed. The readers that use it take only pitch classes from the parse (a key's
    tonic, a chord's root, its chord tones) and a transposition keeps every mode, so shifting the
    pitch classes is the whole correction; the music21 parse itself stays as parsed."""
    return (int(pc) + wir_transposition_offset(stem)) % 12


def _transpose_key_string(key: str, offset: int) -> str:
    """Transpose a DCML key string's tonic up by `offset` semitones, preserving mode (case).
    Empty/None passes through unchanged."""
    if not key:
        return key
    tonic = _key_to_tonic_pc(key)
    is_minor = key[0].islower()
    note = _PC_TO_NOTE[(tonic + offset) % 12]
    return note.lower() if is_minor else note


def _transpose_region(r: DcmlRegion, offset: int) -> DcmlRegion:
    """Return a copy of DcmlRegion transposed up by `offset` semitones: root_pc + global_key
    + local_key shift by offset; the Roman-numeral / chord_symbol strings are key-relative and
    stay verbatim (a transposed edition plays the same functional progression). Internally
    consistent: 'V' under the shifted local key roots at the shifted root_pc. A pivot's first
    reading (pivot_first) is transposed the same way."""
    if offset % 12 == 0:
        return r
    return replace(
        r,
        root_pc=(None if r.root_pc is None else (r.root_pc + offset) % 12),
        global_key=_transpose_key_string(r.global_key, offset),
        local_key=_transpose_key_string(r.local_key, offset),
        pivot_first=(None if r.pivot_first is None
                     else _transpose_region(r.pivot_first, offset)),
    )


def load_wir_regions(wir_base: str, stem: str,
                     score_root: Optional[str] = None) -> List[DcmlRegion]:
    """THE shared When-in-Rome ground-truth loading substrate.

    Resolve the analysis.txt for `stem`, parse it (parse_rntxt_file), apply the committed
    OI-142 corpus-transposition correction so the 13 transposed editions grade against what OUR
    score actually contains, and place every label at its tick in the score (OI-390, OI-184's
    pickup; the placement section below) — through this one path, no consumer-side
    special-casing. Every graded consumer (a8_rebaseline_measure, characterise_bir_false,
    measure_joint_probe, classify_key_disagreement, …) loads WiR through here so a corrected
    piece grades identically everywhere. Returns [] when the stem has no WiR reference.

    The placement sets each label's `abs_tick` only (never `measure_number` or `beat`, which
    stay the annotation's own); the comparator already prefers `abs_tick`
    (compare_analyses._dcml_time_spans). `score_root` is the folder searched first for the
    stem's score (find_score_file; the default folder is searched after it). Where the score
    writes out a repeat that the file marks with `:||`, the repeated labels are returned twice,
    the second time as copies at the second pass's ticks, and the regions come back in time order
    (the unfolding section below).

    There is no other placement (the user's rulings of 2026-12-22, 06:29: no third choice). A
    stem is placed by the rules below, or is on the leave-out list (wir_placement_exclusions.json,
    OI-405: [] is returned and the stem is named on stderr at exit), or the reader stops:
    WirScoreMissing when the stem's score is not where find_score_file looks (Q6 (b)),
    WirPlacementStop when the score is there but the labels cannot be placed (a stopped stem is also
    named on stderr at exit, so a reader that catches the stop still lists it). No reader ever
    grades such a stem on the comparator's measure-anchor placement.

    ★ A DECLARED TEMPORARY BREAK (#23; ruled by the user 2026-12-22, 06:29, Q4 (b)): the fitted
    tables and calibration maps made from these labels (the generators under tools/joint_estimator/,
    tools/c1_reliability.py, tools/theta_fit.py) were made with the old placement and are NOT
    re-derived from this code; they are re-derived at the reader unification (group 3, ruled
    2026-12-22, 00:33), which retires this break. Until then their committed outputs and this
    placement differ; there is no old-placement switch."""
    if stem in wir_left_out_stems():
        _note_at_exit(_LEFT_OUT_ASKED, stem)
        return []
    path = find_wir_file(wir_base, stem)
    if not path:
        return []
    regions = parse_rntxt_file(path)
    offset = wir_transposition_offset(stem)
    if offset:
        regions = [_transpose_region(r, offset) for r in regions]
    placements, reason, score, _unfold = _wir_label_ticks_for_stem(stem, path, regions, score_root)
    if score is None:
        _note_at_exit(_STOPPED_ASKED, stem)
        raise WirScoreMissing(stem, reason)
    if placements is None:
        _note_at_exit(_STOPPED_ASKED, stem)
        raise WirPlacementStop(stem, reason)
    return [replace(regions[i], abs_tick=t) for i, t, _pass in placements]


# ══════════════════════════════════════════════════════════════════════════
# The leave-out list and the reader's stops (the user's rulings of 2026-12-22, 06:29: Q1 (b),
# Q2 (b), Q6 (b); OI-405)
# ══════════════════════════════════════════════════════════════════════════

class WirPlacementStop(Exception):
    """A When-in-Rome stem that is neither placed by the rules of this module nor on the leave-out
    list. No reader may grade it (no third choice): the exception names the stem and the reason,
    and a8_rebaseline_measure ends its run on it with a non-zero exit."""

    def __init__(self, stem: str, reason: str):
        super().__init__(f"{stem}: {reason}")
        self.stem = stem
        self.reason = reason


class WirScoreMissing(WirPlacementStop):
    """The stem's score is not where find_score_file looks (the given root, then the default
    folder): a missing score stops the gate (Q6 (b)), so a checkout without the scores never grades
    a stem the old way."""


# The committed leave-out list: the When-in-Rome stems taken out of the graded set until they are
# placed (OI-405), each with its reason. Read once per process; a missing or malformed file is an
# error, not an empty list (an empty list would put the listed stems back into the grading).
WIR_EXCLUSIONS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                   "wir_placement_exclusions.json")
_WIR_EXCLUSIONS_CACHE: Optional[dict] = None
_LEFT_OUT_ASKED: set = set()
_STOPPED_ASKED: set = set()
_EXIT_REPORTER_REGISTERED = False


def wir_left_out_stems() -> dict:
    """{stem: reason} of the committed leave-out list (wir_placement_exclusions.json, OI-405)."""
    global _WIR_EXCLUSIONS_CACHE
    if _WIR_EXCLUSIONS_CACHE is None:
        with open(WIR_EXCLUSIONS_PATH, encoding='utf-8') as f:
            data = json.load(f)
        _WIR_EXCLUSIONS_CACHE = {stem: str(entry["reason"])
                                 for stem, entry in data["stems"].items()}
    return _WIR_EXCLUSIONS_CACHE


def _report_at_exit() -> None:
    if _LEFT_OUT_ASKED:
        print(f"dcml_parser: When in Rome stems left out of the graded set "
              f"(tools/wir_placement_exclusions.json, OI-405), asked for and not graded: "
              f"{', '.join(sorted(_LEFT_OUT_ASKED))}", file=sys.stderr)
    if _STOPPED_ASKED:
        print(f"dcml_parser: When in Rome stems the reader stopped on (neither placed nor on the "
              f"leave-out list; never graded): {', '.join(sorted(_STOPPED_ASKED))}",
              file=sys.stderr)


def _note_at_exit(names: set, stem: str) -> None:
    """Remember a left-out stem a reader asked for, or one the reader stopped on; at exit one
    stderr line names each kind, so every reader lists them without its own code, even one that
    catches the stop (reviewer 3 of run 2, P3)."""
    global _EXIT_REPORTER_REGISTERED
    names.add(stem)
    if not _EXIT_REPORTER_REGISTERED:
        import atexit
        atexit.register(_report_at_exit)
        _EXIT_REPORTER_REGISTERED = True


# ══════════════════════════════════════════════════════════════════════════
# The When-in-Rome label placement: each label anchored to its own bar's start in the score
# (OI-390 and OI-184's pickup; the gate protocol of 2026-12-22, 00:22, block (A) of
# docs/rules/gate_and_preset_policy.md, bullet "A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS
# CHECKS")
# ══════════════════════════════════════════════════════════════════════════
# A When-in-Rome label gives only a measure and a beat. Before this repair the comparator built
# each measure's start tick from OUR OWN analysis's regions (compare_analyses._build_measure_
# anchors), so where a human label landed depended on the output being graded; on split bars,
# beat units other than a quarter and the pickup it landed in the wrong place (run 1 of the fix
# plan, M4). Here each label's tick is found from the SCORE the analysis was made from:
#
#   1. The bar starts are read from the score's MusicXML and counted as When in Rome counts
#      bars: a first measure shorter than its own time signature's bar is the pickup, bar 0;
#      every later bar is one written measure, or several consecutive written pieces whose
#      lengths add up to exactly one bar of the When-in-Rome time signature in force (the two
#      pieces of a split bar, `4` + `4a`, are one bar); bars are numbered in order. The written
#      measure-number attribute is not read: in some graded scores it does not give When in
#      Rome's count (bwv113.8 writes its pickup as measure "1" and a split bar as the numbered
#      measures "5" + "6"; bwv226.2 numbers a split bar "13" + "14" and then repeats 13 and 14;
#      bwv276's file joins the written measures 20 (4/4) and 21 (one beat) into its 5/4 bar 20).
#   2. A label in bar N >= 1 lands at bar N's start plus its beat's offset under music21's
#      RomanText rule (romanText.rtObjects.RTBeat.getOffset -> meter.TimeSignature.
#      getOffsetFromBeat; music21 9.9.1): the beat is the meter's own beat (a half note in 3/2,
#      a dotted quarter in 6/8), .33/.66 are thirds, and a beat beyond the meter's last beat is
#      offset 0. The time signature is the When-in-Rome file's own, in force at that measure
#      (music21's default 4/4 when the file has none).
#   3. A label in bar 0 is offset from the END of the pickup, music21's pickup rule
#      (romanText.translate.fixPickupMeasure): tick = start of bar 1 − (one bar − its offset).
#
# A stem is placed only when every one of its labels lands in a bar of the score AND the
# file's last measure is the score's last bar — the guard that keeps a score's written-out repeat
# from taking the labels that follow the repeat a whole section early (reviewer 3 of run 2, P2) —
# or, where the bar counts differ because the score writes out a repeat that the file marks with
# `:||`, when the unfolding rule below applies. Otherwise (no score, a label outside the score's
# bars, a bar count that differs and no unfolding that applies) the stem is not placed:
# load_wir_regions stops on it (WirScoreMissing, WirPlacementStop) unless it is on the leave-out
# list, and wir_placement_status names it with the reason. A stem is never placed half one way and
# half the other, and there is no old-placement fallback (the user's rulings of 2026-12-22, 06:29).
#
# 4. THE UNFOLDING OF A WRITTEN-OUT REPEAT (ruled 2026-12-22, 06:29, Q1 (b)). The file marks the end
#    of a repeated passage with `:||` inside a measure line (`m6 … b3 I :|| b4 I`); the score writes
#    the passage out a second time. A PASSAGE runs in time from the start of the piece (the pickup,
#    bar 0, included) or from the previous `:||`, to the `:||`; it need not begin or end on a
#    barline. The `:||` stands at the beat written after it on its line; when it ends its line it
#    stands where the passage's second pass begins at the same point of its bar as the first pass
#    began (the start of the next bar when the passage began on a barline; the start of the pickup's
#    copy, one pickup before the bar's end, when it began with the pickup) — a passage repeats a
#    whole number of bars. The second pass begins in the score exactly where the `:||` stands (the
#    pickup is not repeated as a bar of its own: music21's own unfolding repeats it, and puts the
#    second pass a beat late). The rule applies only when (a) the score's total length is the file's
#    plus the passages' lengths; (b) the score's bars, counted as When in Rome counts them with the
#    meter in force at that point of the unfolded sequence, have the lengths of the unfolded sequence
#    (every bar but the pickup and the last a whole bar of its meter, as many bars as the file's plus
#    the passages'), each passage being a whole number of bars and lying where the file's beats say;
#    and (c) the written-out second pass is identical to the first, note for note (the same pitches at
#    the same offsets from the passage's start, in every part; a tied continuation is part of the note
#    it continues, not a note of its own). Each condition's result is reported
#    (wir_placement_status's 'unfold'). The second pass's labels are copies of the first pass's at the
#    shifted ticks (bar starts from the score), and the labels come back in time order
#    (compare_analyses._dcml_time_spans ends each span at the first later entry that starts after
#    it). Variant lines (`m1var1`) are skipped, as parse_rntxt_file skips them; first and second
#    endings are never read by hand (a start-repeat sign, `|:` or `||:`, is not read: such a file is
#    refused).
#
# ★ A DECLARED, LASTING SEPARATION (#23; ruled by the user 2026-12-22, 00:22): this is a second
# bar grid, beside the analysis program's own (src/composing/analysis/joint/jointfactadapter.cpp,
# buildGrid). It is kept so that the ground truth's placement depends on nothing in the program it
# measures (#19, #21, block (A)'s no-self-annotation convention). It has no retirement. It is
# bounded to BAR STARTS: no beat, metric weight or analysis logic of our program enters here,
# only the score's written measure lengths and When in Rome's / music21's own counting and beat
# rules. music21's own whole-file placement is its independent check (#19), run as a test
# (tools/tests/test_wir_placement.py) so the two cannot drift apart unseen, and over the whole
# corpus by tools/wir_placement_check.py (check 3 of the protocol).

# The folder of the scores the graded corpus was made from (run_bach_preset.py --corpus-dir's
# default; every graded .ours.json names its score, `<stem>.xml`, in its "source" field).
DEFAULT_SCORE_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "corpus")
_SCORE_SUFFIXES = (".xml", ".musicxml", ".mxl")

# Each score is parsed once per process (a8 reads every stem once per preset, three presets):
# resolved score path -> the written measures, or the parse failure.
_SCORE_MEASURES_CACHE: dict = {}
# (stem, analysis path, score path) -> (ticks or None, reason); the ticks do not depend on the
# OI-142 transposition (it changes keys and roots, never a measure or a beat).
_PLACEMENT_CACHE: dict = {}
_RNTXT_TS_CACHE: dict = {}


def find_score_file(stem: str, score_root: Optional[str] = None) -> Optional[str]:
    """The MusicXML score of `stem`: `<root>/<stem>.xml`, `.musicxml` or `.mxl`, searched in
    `score_root` first (when given) and then in DEFAULT_SCORE_ROOT. None when neither holds one.
    (A scratch corpus root holds only analyses — `<root>/<preset>/<stem>.ours.json` — made from the
    scores of the default folder, so the default is always searched.)"""
    for root in (score_root, DEFAULT_SCORE_ROOT):
        if not root:
            continue
        for suf in _SCORE_SUFFIXES:
            p = os.path.join(root, stem + suf)
            if os.path.isfile(p):
                return p
    return None


def _read_musicxml_root(path: str):
    import xml.etree.ElementTree as ET
    if path.lower().endswith(".mxl"):
        import zipfile
        with zipfile.ZipFile(path) as z:
            container = ET.fromstring(z.read("META-INF/container.xml"))
            rootfile = container.find(".//rootfile")
            return ET.fromstring(z.read(rootfile.get("full-path")))
    return ET.parse(path).getroot()


def score_written_measures(path: str) -> list:
    """The score's written measures, in order: [(number_attr, start_q, length_q, (num, den) or
    None)], quarters as Fractions. A measure's length is the furthest point any part reaches in it
    (notes advance a part's position, chord notes do not, <backup>/<forward> move it; grace notes
    have no duration); the time signature is the one in force in the first part. Parsed once per
    process. Raises on a score that cannot be read."""
    key = os.path.normcase(os.path.abspath(path))
    hit = _SCORE_MEASURES_CACHE.get(key)
    if hit is not None:
        if isinstance(hit, Exception):
            raise hit
        return hit
    try:
        root = _read_musicxml_root(path)
        parts = root.findall("part")
        if not parts:
            raise ValueError(f"{path}: no <part>")
        numbers = None
        per_part = []
        ts_at = {}
        for pi, part in enumerate(parts):
            div = None
            lengths = []
            nums = []
            for mi, meas in enumerate(part.findall("measure")):
                nums.append(meas.get("number"))
                cur = Fraction(0)
                last = Fraction(0)
                far = Fraction(0)
                for el in meas:
                    if el.tag == "attributes":
                        d = el.find("divisions")
                        if d is not None:
                            div = int(d.text)
                        t = el.find("time")
                        if pi == 0 and t is not None and t.find("beats") is not None:
                            ts_at[mi] = (int(t.find("beats").text), int(t.find("beat-type").text))
                    elif el.tag == "note":
                        if el.find("grace") is not None:
                            continue
                        de = el.find("duration")
                        dur = Fraction(int(de.text), div) if de is not None else Fraction(0)
                        if el.find("chord") is not None:
                            far = max(far, last + dur)
                        else:
                            last = cur
                            cur += dur
                            far = max(far, cur)
                    elif el.tag == "backup":
                        cur -= Fraction(int(el.find("duration").text), div)
                    elif el.tag == "forward":
                        cur += Fraction(int(el.find("duration").text), div)
                        far = max(far, cur)
                lengths.append(far)
            per_part.append(lengths)
            if numbers is None:
                numbers = nums
        out = []
        pos = Fraction(0)
        ts = None
        for i, num in enumerate(numbers):
            if i in ts_at:
                ts = ts_at[i]
            length = max(pl[i] for pl in per_part if i < len(pl))
            out.append((num, pos, length, ts))
            pos += length
    except Exception as exc:  # cached so a bad score is read once and named every time
        _SCORE_MEASURES_CACHE[key] = exc
        raise
    _SCORE_MEASURES_CACHE[key] = out
    return out


_RNTXT_TS_LINE = re.compile(r'^Time\s*Signature\s*:\s*(.*)$', re.IGNORECASE)
_TS_FRACTION = re.compile(r'(\d+)\s*/\s*(\d+)')
_MUSIC21_DEFAULT_TS = (4, 4)   # romanText.translate: tsCurrent = meter.TimeSignature('4/4')


def _rntxt_time_signatures(path: str) -> list:
    """The When-in-Rome file's time signatures as change points [(first_measure, (num, den))],
    the first at measure -1 (music21's default 4/4 until the file names one). A `Time Signature:`
    line applies from the next measure line on; its first n/d is read (music21 reads '4/4?' as
    4/4)."""
    if path in _RNTXT_TS_CACHE:
        return _RNTXT_TS_CACHE[path]
    changes = [(-1, _MUSIC21_DEFAULT_TS)]
    pending = None
    seen_measure = False
    with open(path, encoding='utf-8') as f:
        for raw in f:
            line = raw.strip()
            m = _RNTXT_TS_LINE.match(line)
            if m:
                fr = _TS_FRACTION.search(m.group(1))
                if fr:
                    pending = (int(fr.group(1)), int(fr.group(2)))
                continue
            mm = re.match(r'^m(\d+)', line)
            if not mm:
                continue
            if pending is not None:
                if seen_measure:
                    changes.append((int(mm.group(1)), pending))
                else:                      # a header line: in force from the start
                    changes = [(-1, pending)]
                pending = None
            seen_measure = True
    _RNTXT_TS_CACHE[path] = changes
    return changes


def _ts_for_measure(changes: list, measure: int) -> tuple:
    ts = changes[0][1]
    for first, t in changes:
        if first <= measure:
            ts = t
        else:
            break
    return ts


def _bar_quarters(ts: tuple) -> Fraction:
    return Fraction(4 * ts[0], ts[1])


def _music21_beat_count(ts: tuple) -> int:
    """The number of beats music21 gives a simple n/d time signature
    (meter.TimeSignature._setDefaultBeatPartitions, favorCompound unless n == 3 and d < 8)."""
    n, d = ts
    if n == 2:
        return 2
    if n == 6:
        return 2
    if n == 3:
        return 1 if d >= 8 else 3
    if n == 9:
        return 3
    if n == 4:
        return 4
    if n == 12:
        return 4
    if n >= 15 and n % 3 == 0:
        return n // 3
    return n


def _music21_add_float_precision(x: float):
    """music21 common.addFloatPrecision (grain 1e-2): .33/.66/.17/.83 read as 1/3, 2/3, 1/6, 5/6."""
    for v in (Fraction(1, 3), Fraction(2, 3), Fraction(1, 6), Fraction(5, 6)):
        if abs(x - float(v)) <= 1e-2:
            return v
    return Fraction(x).limit_denominator(1 << 20)


def music21_beat_offset(beat: float, ts: tuple) -> Fraction:
    """music21's offset (quarters) of RomanText beat `beat` from its bar's start under time
    signature `ts` (romanText.rtObjects.RTBeat.getOffset -> meter.TimeSignature.
    getOffsetFromBeat): (whole beats − 1) × the meter's beat + the fraction × the beat; a beat
    beyond the meter's last beat is music21's TimeSignatureException, read as offset 0."""
    count = _music21_beat_count(ts)
    beat_q = _bar_quarters(ts) / count
    whole = int(beat // 1)
    frac = _music21_add_float_precision(beat - whole)
    if whole - 1 > count - 1:
        return Fraction(0)
    return (whole - 1) * beat_q + beat_q * frac


def wir_bar_starts(score_path: str, wir_path: str, file_bar_of=None) -> tuple:
    """The score's bars counted as When in Rome counts them (rule 1 above): ({bar: start_q},
    last_bar). `file_bar_of(n)` is the file's bar whose meter is in force at the score's bar n
    (the same number by default; the unfolded sequence's bar when a written-out repeat is unfolded,
    rule 4). Raises when the score cannot be read."""
    measures = score_written_measures(score_path)
    changes = _rntxt_time_signatures(wir_path)
    if file_bar_of is None:
        def file_bar_of(n):
            return n
    bars: dict = {}
    if not measures:
        return bars, None
    i = 0
    n = 1
    first_ts = measures[0][3] or _ts_for_measure(changes, 1)
    if 0 < measures[0][2] < _bar_quarters(first_ts):
        bars[0] = measures[0][1]
        i = 1
    while i < len(measures):
        target = _bar_quarters(_ts_for_measure(changes, file_bar_of(n)))
        start = measures[i][1]
        total = measures[i][2]
        j = i + 1
        while total < target and j < len(measures) and total + measures[j][2] <= target:
            total += measures[j][2]
            j += 1
        if total != target:
            j = i + 1          # not a split bar: the written measure alone is the bar
        bars[n] = start
        i = j
        n += 1
    return bars, n - 1


def _place_plain(regions: List[DcmlRegion], changes: list, bars: dict, last_bar) -> tuple:
    """Rules 1-3: (placements, None) or (None, reason). A placement is (index of the label in
    `regions`, tick, pass); every label here is on pass 1."""
    file_last = max(r.measure_number for r in regions)
    missing = sorted({r.measure_number for r in regions if r.measure_number not in bars})
    if missing:
        return None, f"labels in measures not among the score's bars: {missing}"
    if file_last != last_bar:
        # the guard of reviewer 3's P2: a score that writes out a repeat has more bars than the
        # file, and the labels after the repeat would otherwise land on the written-out repeat
        return None, (f"the file's last measure ({file_last}) is not the score's last bar "
                      f"({last_bar}): the bar counts differ")
    if 0 in bars and 1 not in bars:
        return None, "the score has no bar after its pickup"
    out = []
    for i, r in enumerate(regions):
        ts = _ts_for_measure(changes, r.measure_number)
        off = music21_beat_offset(r.beat, ts)
        if r.measure_number == 0:
            # music21's pickup rule: offset from the END of the pickup (the start of bar 1)
            q = bars[1] - (_bar_quarters(ts) - off)
        else:
            q = bars[r.measure_number] + off
        out.append((i, int(round(q * TICKS_PER_QUARTER)), 1))
    return out, None


_RNTXT_MEASURE_LINE = re.compile(r'^m(\d+)(var\d+)?\s')
_REPEAT_END = ':||'
_REPEAT_STARTS = ('|:', '||:')


def _rntxt_repeat_signs(path: str) -> list:
    """The When-in-Rome file's repeat signs on its measure lines, in file order (the lines
    parse_rntxt_file reads: after the header, variant lines skipped): [{'measure', 'sign',
    'beat_after' (the beat token that follows the sign on its line, or None), 'next_token' (the
    token that follows it, or None when the sign ends its line), 'beats_before', 'beats_after' (the
    beats of the line's labels before and after the sign)}]."""
    out = []
    header_done = False
    with open(path, encoding='utf-8') as f:
        lines = f.readlines()
    for raw in lines:
        line = raw.strip()
        if not header_done:
            if line.startswith('m') and not line.startswith('Note:'):
                header_done = True
            else:
                continue
        mm = _RNTXT_MEASURE_LINE.match(line)
        if not mm or mm.group(2):
            continue
        tokens = line.split()[1:]
        beat = 1.0
        label_beats = []          # (token index, beat) of every label on the line
        signs = []                # token index of every repeat sign
        for k, tok in enumerate(tokens):
            bm = _BEAT_TOKEN.match(tok)
            if bm:
                beat = float(bm.group(1))
            elif tok == _REPEAT_END or tok in _REPEAT_STARTS:
                signs.append(k)
            elif _rntxt_reading(tok) is not None and not _KEY_TOKEN.match(tok):
                label_beats.append((k, beat))   # a label as parse_rntxt_file reads one (#6)
        for k in signs:
            nxt = tokens[k + 1] if k + 1 < len(tokens) else None
            bm = _BEAT_TOKEN.match(nxt) if nxt else None
            out.append({"measure": int(mm.group(1)), "sign": tokens[k],
                        "beat_after": float(bm.group(1)) if bm else None, "next_token": nxt,
                        "beats_before": [b for kk, b in label_beats if kk < k],
                        "beats_after": [b for kk, b in label_beats if kk > k]})
    return out


def _score_part_notes(path: str) -> list:
    """Per part of the score, its pitched, non-grace notes as (onset in quarters, MIDI pitch), from
    the written measures' starts (score_written_measures); the unfolding's condition (c). A note
    that continues a tie (<tie type="stop"/>) is not a new note and is not listed: the same sound
    written as one quarter or as two tied eighths is the same note."""
    root = _read_musicxml_root(path)
    measures = score_written_measures(path)
    step_pc = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
    parts = []
    for part in root.findall("part"):
        div = None
        notes = []
        for mi, meas in enumerate(part.findall("measure")):
            if mi >= len(measures):
                break
            base = measures[mi][1]
            cur = Fraction(0)
            last = Fraction(0)
            for el in meas:
                if el.tag == "attributes":
                    d = el.find("divisions")
                    if d is not None:
                        div = int(d.text)
                elif el.tag == "note":
                    if el.find("grace") is not None:
                        continue
                    de = el.find("duration")
                    dur = Fraction(int(de.text), div) if de is not None else Fraction(0)
                    if el.find("chord") is not None:
                        on = last
                    else:
                        on = cur
                        last = cur
                        cur += dur
                    p = el.find("pitch")
                    # a tied continuation is not a new note: the note began at its tie's start
                    tied_on = any(t.get("type") == "stop" for t in el.findall("tie"))
                    if p is not None and not tied_on:
                        alt = p.find("alter")
                        midi = (12 * (int(p.find("octave").text) + 1) + step_pc[p.find("step").text]
                                + (int(float(alt.text)) if alt is not None else 0))
                        notes.append((base + on, midi))
                elif el.tag == "backup":
                    cur -= Fraction(int(el.find("duration").text), div)
                elif el.tag == "forward":
                    cur += Fraction(int(el.find("duration").text), div)
        parts.append(notes)
    return parts


def _fmt_pos(pos: tuple) -> str:
    m, off = pos
    return f"m{m} + {off} quarters"


def _place_unfolded(regions: List[DcmlRegion], wir_path: str, score_path: str,
                    signs: list) -> tuple:
    """Rule 4, the unfolding of a written-out repeat: (placements, None, report) when conditions
    (a), (b) and (c) hold, else (None, reason, report). The report gives the passages and each
    condition's result ({'held': bool, 'text': str}, None when it could not be evaluated)."""
    from collections import Counter
    report = {"fired": False, "passages": [], "a": None, "b": None, "c": None}
    changes = _rntxt_time_signatures(wir_path)

    def refuse_b(text):
        report["b"] = {"held": False, "text": text}
        return None, "the written-out repeat is not unfolded: (b) " + text, report

    starts = [s for s in signs if s["sign"] in _REPEAT_STARTS]
    if starts:
        return refuse_b(f"the file has a start-repeat sign ({starts[0]['sign']} in "
                        f"m{starts[0]['measure']}), which the unfolding rule does not read")
    measures = score_written_measures(score_path)
    plain_bars, _ = wir_bar_starts(score_path, wir_path)

    def barlen(m):
        return _bar_quarters(_ts_for_measure(changes, m))

    def offset_of(m, beat):
        return music21_beat_offset(beat, _ts_for_measure(changes, m))

    pickup = measures[0][2] if 0 in plain_bars else Fraction(0)
    start = (0, barlen(0) - pickup) if pickup else (1, Fraction(0))
    passages = []
    for s in signs:
        m = s["measure"]
        if s["next_token"] is not None and s["beat_after"] is None:
            return refuse_b(f"the token after the :|| of m{m} ({s['next_token']}) is not a beat: "
                            f"where the passage ends is not written")
        if s["beat_after"] is not None:
            end = (m, offset_of(m, s["beat_after"]))
            how = f"the beat after the sign (b{s['beat_after']:g})"
        else:
            end = (m, start[1]) if start[1] else (m + 1, Fraction(0))
            how = "the sign ends its line: the second pass begins where the first began in its bar"
        wrong = ([b for b in s["beats_before"] if (m, offset_of(m, b)) >= end]
                 + [b for b in s["beats_after"] if (m, offset_of(m, b)) < end])
        if wrong:
            return refuse_b(f"the :|| of m{m} stands at {_fmt_pos(end)}, but the line's labels "
                            f"at beats {wrong} lie on the other side of it")
        if end <= start:
            return refuse_b(f"the :|| of m{m} does not follow the passage's start")
        if end[1] != start[1]:
            return refuse_b(f"the passage from {_fmt_pos(start)} to {_fmt_pos(end)} is not a "
                            f"whole number of bars")
        length = ((barlen(start[0]) - start[1])
                  + sum((barlen(j) for j in range(start[0] + 1, end[0])), Fraction(0)) + end[1])
        passages.append({"start": start, "end": end, "bars": end[0] - start[0], "quarters": length,
                         "last_bar": end[0] if end[1] else end[0] - 1, "how": how})
        start = end
    report["passages"] = [{"from": _fmt_pos(P["start"]), "to": _fmt_pos(P["end"]),
                           "start_bar": P["start"][0], "start_offset": str(P["start"][1]),
                           "end_bar": P["end"][0], "end_offset": str(P["end"][1]),
                           "bars": P["bars"], "quarters": str(P["quarters"]), "end_read": P["how"]}
                          for P in passages]
    total_shift = sum(P["bars"] for P in passages)

    def file_bar(n):
        """The file's bar that the score's bar n stands for in the unfolded sequence."""
        shift = 0
        for P in passages:
            if n > P["last_bar"] + shift:
                shift += P["bars"]
            else:
                break
        return n - shift

    bars, last = wir_bar_starts(score_path, wir_path, file_bar_of=file_bar)
    file_last = max(r.measure_number for r in regions)
    score_total = measures[-1][1] + measures[-1][2]
    # (a) the lengths
    a_ok = last is not None and last in bars
    if a_ok:
        last_len = score_total - bars[last]
        file_total = (pickup + sum((barlen(j) for j in range(1, file_last)), Fraction(0))
                      + last_len)
        passages_total = sum((P["quarters"] for P in passages), Fraction(0))
        a_ok = score_total == file_total + passages_total
        a_text = (f"the score is {score_total} quarters; the file {file_total} (its last bar as the "
                  f"score writes it) + the passages {passages_total} = "
                  f"{file_total + passages_total}")
    else:
        a_text = "the score has no bars"
    report["a"] = {"held": a_ok, "text": a_text}
    # (b) the bars of the unfolded sequence
    problems = []
    if last != file_last + total_shift:
        problems.append(f"the score counts {last} bars after its pickup, the unfolded sequence "
                        f"{file_last} + {total_shift}")
    order = sorted(bars)
    for k, n in enumerate(order):
        if n == 0 or n == last or k + 1 >= len(order):
            continue
        length = bars[order[k + 1]] - bars[n]
        want = barlen(file_bar(n))
        if length != want:
            problems.append(f"the score's bar {n} (the file's bar {file_bar(n)}) is {length} "
                            f"quarters, its meter gives {want}")
    if 0 in bars and 1 not in bars:
        problems.append("the score has no bar after its pickup")
    b_ok = not problems
    report["b"] = {"held": b_ok,
                   "text": ("; ".join(problems[:5]) + (f"; … {len(problems) - 5} more"
                                                         if len(problems) > 5 else ""))
                   if problems else (f"{last} bars after the pickup = the file's {file_last} + "
                                     f"{total_shift} repeated; every bar but the pickup and the last "
                                     f"a whole bar of its meter")}
    if not b_ok:
        return None, ("the written-out repeat is not unfolded: (b) " + report["b"]["text"]
                      + ("" if a_ok else "; (a) " + a_text)), report

    def score_q(pos, shift):
        m, off = pos
        if m == 0:
            return bars[1] - (barlen(0) - off)
        return bars[m + shift] + off

    # (c) the second pass is the first, note for note, in every part
    parts = _score_part_notes(score_path)
    c_lines = []
    c_ok = True
    shift = 0
    for k, P in enumerate(passages):
        s_q = score_q(P["start"], shift)
        e_q = score_q(P["end"], shift)
        length = e_q - s_q
        if length != P["quarters"]:
            c_ok = False
            c_lines.append(f"passage {k + 1}: {length} quarters in the score, {P['quarters']} in "
                           f"the file")
            shift += P["bars"]
            continue
        differing = 0
        compared = 0
        first_diff = None
        for pi, notes in enumerate(parts):
            one = sorted((on - s_q, midi) for on, midi in notes if s_q <= on < e_q)
            two = sorted((on - e_q, midi) for on, midi in notes if e_q <= on < e_q + length)
            compared += len(one)
            if one != two:
                diff = (Counter(one) - Counter(two)) + (Counter(two) - Counter(one))
                differing += sum(diff.values())
                if first_diff is None:
                    x = min(diff)
                    first_diff = f"part {pi + 1}, {x[0]} quarters into the passage, MIDI {x[1]}"
        if differing:
            c_ok = False
            c_lines.append(f"passage {k + 1} ({_fmt_pos(P['start'])} to {_fmt_pos(P['end'])}): "
                           f"{differing} notes differ between the two passes (first: {first_diff})")
        else:
            c_lines.append(f"passage {k + 1} ({_fmt_pos(P['start'])} to {_fmt_pos(P['end'])}, "
                           f"{length} quarters): the second pass equals the first, {compared} notes "
                           f"in {len(parts)} parts")
        shift += P["bars"]
    report["c"] = {"held": c_ok, "text": "; ".join(c_lines)}
    if not (a_ok and c_ok):
        failed = [f"({x}) {report[x]['text']}" for x in ("a", "b", "c") if not report[x]["held"]]
        return None, "the written-out repeat is not unfolded: " + "; ".join(failed), report
    # the labels: each at its place in the unfolded sequence, a passage's labels twice
    out = []
    missing = set()
    for i, r in enumerate(regions):
        m = r.measure_number
        off = offset_of(m, r.beat)
        pos = (m, off)
        shift = 0
        inside = None
        for P in passages:
            if pos >= P["end"]:
                shift += P["bars"]
            elif pos >= P["start"]:
                inside = P
                break
            else:
                break
        if m != 0 and m + shift not in bars:
            missing.add(m)
            continue
        out.append((i, int(round(score_q(pos, shift) * TICKS_PER_QUARTER)), 1))
        if inside is not None:
            n2 = m + shift + inside["bars"]
            if n2 not in bars:
                missing.add(m)
                continue
            out.append((i, int(round((bars[n2] + off) * TICKS_PER_QUARTER)), 2))
    if missing:
        return None, (f"labels in measures not among the score's bars once unfolded: "
                      f"{sorted(missing)}"), report
    out.sort(key=lambda x: (x[1], x[2], x[0]))
    report["fired"] = True
    return out, None, report


def _place_labels(regions: List[DcmlRegion], wir_path: str, score_path: str) -> tuple:
    """(placements, None, unfold report or None) for every label, or (None, reason, unfold report
    or None) when the stem cannot be placed. A placement is (index of the label in `regions`,
    tick, pass), in time order."""
    bars, last_bar = wir_bar_starts(score_path, wir_path)
    if not regions:
        return [], None, None
    changes = _rntxt_time_signatures(wir_path)
    placed, reason = _place_plain(regions, changes, bars, last_bar)
    if placed is not None:
        return placed, None, None
    signs = _rntxt_repeat_signs(wir_path)
    if not any(s["sign"] == _REPEAT_END for s in signs):
        return None, reason, None
    placed, why, report = _place_unfolded(regions, wir_path, score_path, signs)
    if placed is not None:
        return placed, None, report
    return None, f"{reason}; {why}", report


def place_wir_labels(regions: List[DcmlRegion], wir_path: str, score_path: str) -> tuple:
    """Place the labels of one When-in-Rome file in one score, given explicit paths (the test
    fixtures' entry): (placements, None) or (None, reason); a placement is (index of the label in
    `regions`, tick, pass), in time order (pass 2: a written-out repeat's second pass)."""
    placed, reason, _report = _place_labels_safe(regions, wir_path, score_path)
    return placed, reason


def _place_labels_safe(regions: List[DcmlRegion], wir_path: str, score_path: str) -> tuple:
    try:
        return _place_labels(regions, wir_path, score_path)
    except Exception as exc:
        return None, f"score not readable: {type(exc).__name__}: {exc}", None


def _wir_label_ticks_for_stem(stem: str, wir_path: str, regions: List[DcmlRegion],
                              score_root: Optional[str]) -> tuple:
    """(placements or None, reason, score path or None, unfold report or None)."""
    score = find_score_file(stem, score_root)
    if score is None:
        searched = [r for r in (score_root, DEFAULT_SCORE_ROOT) if r]
        return None, (f"no score found: no {stem} with a suffix {list(_SCORE_SUFFIXES)} in "
                      f"{searched}"), None, None
    key = (stem, os.path.normcase(os.path.abspath(wir_path)), os.path.normcase(os.path.abspath(score)))
    hit = _PLACEMENT_CACHE.get(key)
    if hit is None:
        hit = _place_labels_safe(regions, wir_path, score)
        _PLACEMENT_CACHE[key] = hit
    placed, reason, report = hit
    return (list(placed) if placed is not None else None), reason, score, report


def wir_placement_status(wir_base: str, stem: str, score_root: Optional[str] = None) -> dict:
    """How load_wir_regions treats `stem`: {'placed': bool, 'left_out': bool, 'reason': str or
    None, 'score': path or None, 'unfold': the unfolding's report or None}. 'left_out' True: on
    the leave-out list (OI-405), the reason its entry's; 'placed' False otherwise: load_wir_regions
    stops on the stem (the reason says why; with no When-in-Rome file the reason is 'no When in
    Rome file' and the loader returns []). 'unfold' is set whenever the unfolding rule was tried:
    its passages and conditions (a), (b), (c), each held or not, and 'fired'."""
    if stem in wir_left_out_stems():
        return {"placed": False, "left_out": True,
                "reason": f"left out (OI-405): {wir_left_out_stems()[stem]}",
                "score": find_score_file(stem, score_root), "unfold": None}
    path = find_wir_file(wir_base, stem)
    if not path:
        return {"placed": False, "left_out": False, "reason": "no When in Rome file",
                "score": None, "unfold": None}
    regions = parse_rntxt_file(path)
    placed, reason, score, report = _wir_label_ticks_for_stem(stem, path, regions, score_root)
    return {"placed": placed is not None, "left_out": False, "reason": reason, "score": score,
            "unfold": report}
