"""Owed item 7's read-only check (the standing file §4; entry 1548 §2 item 5): how music21 roots a sharp before a
lower-case vi or vii in a minor key under RomanText's four settings, against `tools/dcml_parser.py`'s
`_compute_root_pc`, and whether the regression stop's ground truth writes such numerals.

Usage:  python -I item7_minor_sharp_check.py <repository root>

Reads only; writes nothing. Part A needs music21. Part B reads the When in Rome files that the regression stop's
instrument (`tools/a8_rebaseline_measure.py`) reads: one per stem of `tools/corpus/<preset>/*.ours.json`, found by
`dcml_parser.find_wir_file` under `tools/dcml/when_in_rome`, parsed by `dcml_parser.parse_rntxt_file` (the
transposition correction of `load_wir_regions` moves roots, not what is written, so it is not applied here).
Part C, beyond the placement's two questions and looked at once, cheaply (#10's second carve-out, #5): the
DCML tables under `tools/dcml/*/harmonies/*.harmonies.tsv`, whose convention for a minor key's sixth and seventh
degrees entry 1548 found stated in words by none of the papers read; for each 6th- or 7th-degree numeral rooted in a
minor key (`_resolve_effective_dcml_key`), the tool's root against music21's under each of the four settings.
Exit 0 when the parts ran; 2 on a STOP (a missing folder, differing stem sets, music21 not importable).
"""
import collections
import csv
import glob
import os
import re
import sys

root = os.path.abspath(sys.argv[1])
sys.path.insert(0, os.path.join(root, "tools"))
import dcml_parser as dcml  # noqa: E402

try:
    import music21
    from music21 import roman
    from music21.romanText import rtObjects, translate
except ImportError as exc:
    sys.exit(f"STOP: music21 is not importable: {exc}")

SETTINGS = list(roman.Minor67Default)
DEGREE = re.compile(r"^([#b]?)(VII|VI|vii|vi)(?![IViv])")
TAG = re.compile(r"^\s*(sixth|seventh)\s*minor\s*:", re.IGNORECASE)


def m21_key(k):
    """A dcml_parser key string ('a', 'f#', 'Bb', 'bb') as music21 writes it ('a', 'f#', 'B-', 'b-')."""
    return k[0] + k[1:].replace("b", "-")


def m21_rel(prefix, degree, k, sixth, seventh):
    """music21's root, in semitones above music21's own tonic of the key."""
    key = music21.key.Key(m21_key(k))
    rn = roman.RomanNumeral(prefix + degree, key, sixthMinor=sixth, seventhMinor=seventh)
    return (rn.root().pitchClass - key.tonic.pitchClass) % 12


# ---- Part A: the table, in A minor, relative to the tonic ----
print(f"music21 {music21.__version__}")
print("RomanNumeral's defaults: sixthMinor and seventhMinor =",
      roman.RomanNumeral.__init__.__kwdefaults__["sixthMinor"].name)
print("RomanText reader's default:", translate.PartTranslator().seventhMinor.name)
print("PART A  figure in A minor | semitones above the tonic: _compute_root_pc | music21 " +
      " ".join(s.name for s in SETTINGS))
for fig in ["vi", "#vi", "bvi", "VI", "bVI", "#VI", "vii", "#vii", "bvii", "VII", "bVII", "#VII"]:
    m = DEGREE.match(fig)
    tool = (dcml._compute_root_pc(fig, "a") - 9) % 12
    m21 = [m21_rel(m.group(1), m.group(2), "a", s, s) for s in SETTINGS]
    print(f"  {fig:5} | {tool:2} | " + " ".join(f"{v:2}" for v in m21))

# ---- Part B: the regression stop's ground truth ----
wir = os.path.join(root, "tools", "dcml", "when_in_rome")
stem_sets = {}
for preset in ("baroque", "jazz", "default"):
    d = os.path.join(root, "tools", "corpus", preset)
    if not os.path.isdir(d) or not os.path.isdir(wir):
        sys.exit(f"STOP: {d} or {wir} is not a folder")
    stem_sets[preset] = sorted(f[: -len(".ours.json")] for f in os.listdir(d) if f.endswith(".ours.json"))
if len({tuple(v) for v in stem_sets.values()}) != 1:
    sys.exit("STOP: the three presets' stem sets differ")
stems = stem_sets["baroque"]

no_wir = 0
files = 0
tags = []                                     # (stem, line number, line)
primary = collections.Counter()               # (degree, prefix) in a minor effective key
target = collections.Counter()                # (degree, prefix) of a tonicization target in a minor key
compared = 0
unrooted = []                                 # regions either route could not root
disagree = collections.Counter()              # (written primary, tool's semitones, music21's semitones)
target_disagree = collections.Counter()       # (written target, tool's semitones, music21's or None)
examples = []
for stem in stems:
    path = dcml.find_wir_file(wir, stem)
    if path is None:
        no_wir += 1
        continue
    files += 1
    sixth = seventh = roman.Minor67Default.CAUTIONARY
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            if TAG.match(line):
                tags.append((stem, n, line.strip()))
                pt = translate.PartTranslator()
                pt.setMinorRootParse(rtObjects.RTTagged(line.strip()))
                sixth, seventh = pt.sixthMinor, pt.seventhMinor
    for r in dcml.parse_rntxt_file(path):
        prim, tgt = dcml._split_rntxt_applied(r.chord_symbol)
        if tgt and r.local_key[:1].islower():
            mt = DEGREE.match(tgt)
            if mt:
                target[(mt.group(2), mt.group(1))] += 1
                # The target's tonic: _resolve_dcml_key's, against music21's root of the target degree.
                t_tool = (dcml._key_to_tonic_pc(dcml._resolve_dcml_key(tgt, r.local_key))
                          - dcml._key_to_tonic_pc(r.local_key)) % 12
                try:
                    t_m21 = m21_rel(mt.group(1), mt.group(2), r.local_key, sixth, seventh)
                except Exception:  # counted as not rooted below, never fatal
                    t_m21 = None
                if t_m21 is None or t_tool != t_m21:
                    target_disagree[(mt.group(1) + mt.group(2), t_tool, t_m21)] += 1
        eff = dcml._resolve_dcml_key(tgt, r.local_key) if tgt else r.local_key
        mp = DEGREE.match(prim)
        if not mp or not eff[:1].islower():
            continue
        primary[(mp.group(2), mp.group(1))] += 1
        where = f"{stem} m{r.measure_number} b{r.beat:g} {r.chord_symbol} in {r.local_key}"
        tool = dcml._compute_root_pc(prim, eff)
        try:
            m21 = m21_rel(mp.group(1), mp.group(2), eff, sixth, seventh)
        except Exception as exc:  # reported, never fatal: the check reads, it does not judge the corpus
            m21 = None
            where += f" (music21: {type(exc).__name__})"
        if tool is None or m21 is None:
            unrooted.append(where)
            continue
        tool = (tool - dcml._key_to_tonic_pc(eff)) % 12
        compared += 1
        if tool != m21:
            disagree[(mp.group(1) + mp.group(2), tool, m21)] += 1
            if len(examples) < 20:
                examples.append(where)

print(f"PART B  stems {len(stems)}, with a When in Rome file {files}, without {no_wir}")
print(f"  setting tags (Sixth Minor: / Seventh Minor:) found: {len(tags)}")
for t in tags[:20]:
    print("   ", *t)
print("  lower- and upper-case 6th and 7th degrees rooted in a minor key, by degree and sign:")
for (deg, pre), c in sorted(primary.items()):
    print(f"    {pre + deg:5} {c}")
print("  tonicization targets on a 6th or 7th degree, in a minor key, by degree and sign:")
for (deg, pre), c in sorted(target.items()):
    print(f"    {pre + deg:5} {c}")
print(f"  targets whose tonic differs from music21's root of the target degree: {sum(target_disagree.values())}")
for (fig, t, m), c in sorted(target_disagree.items(), key=str):
    print(f"    {fig:5} _resolve_dcml_key +{t}, music21 {m if m is None else '+' + str(m)}: {c}")
print(f"  compared with music21 under each file's setting: {compared}; the two roots differ on "
      f"{sum(disagree.values())}; not rooted by one route: {len(unrooted)}")
for u in unrooted[:20]:
    print("    not rooted:", u)
for (fig, t, m), c in sorted(disagree.items()):
    print(f"    {fig:5} _compute_root_pc +{t}, music21 +{m}: {c}")
for e in examples:
    print("    e.g.", e)

# ---- Part C: the DCML tables ----
print("PART C  DCML tables: 6th- and 7th-degree numerals rooted in a minor key, by corpus")
print("  corpus | written: count | agreeing with _compute_root_pc, under music21 " + " ".join(s.name for s in SETTINGS))
total = collections.Counter()
agree_total = collections.Counter()
signed_context = collections.Counter()        # signed lower-case vi/vii as a local key or a tonicization target
for d in sorted(glob.glob(os.path.join(root, "tools", "dcml", "*", "harmonies"))):
    corpus = os.path.basename(os.path.dirname(d))
    written = collections.Counter()
    agree = collections.Counter()
    for path in sorted(glob.glob(os.path.join(d, "*.harmonies.tsv"))):
        with open(path, encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                numeral = (row.get("numeral") or "").strip()
                gk, lk = (row.get("globalkey") or "").strip(), (row.get("localkey") or "").strip()
                rr = (row.get("relativeroot") or "").strip()
                try:
                    local = dcml._resolve_dcml_key(lk, gk) if gk else ""
                except Exception:  # a row the tool cannot key is not this check's question
                    local = ""
                for tok, ctx, where in ((lk, gk, "local key"), (rr, local, "target")):
                    mt = DEGREE.match(tok)
                    if mt and mt.group(1) and mt.group(2).islower() and ctx[:1].islower():
                        signed_context[(corpus, where, mt.group(0))] += 1
                mp = DEGREE.match(numeral)
                if not mp or not gk:
                    continue
                try:
                    eff = dcml._resolve_effective_dcml_key(lk, gk, rr)
                except Exception:  # a row the tool cannot key is not this check's question
                    continue
                if not eff[:1].islower():
                    continue
                tool = dcml._compute_root_pc(numeral, eff)
                if tool is None:
                    continue
                tool = (tool - dcml._key_to_tonic_pc(eff)) % 12
                fig = mp.group(1) + mp.group(2)
                written[fig] += 1
                for st in SETTINGS:
                    try:
                        same = m21_rel(mp.group(1), mp.group(2), eff, st, st) == tool
                    except Exception:
                        same = False
                    agree[(fig, st)] += same
    if written:
        for fig in sorted(written):
            print(f"  {corpus} | {fig}: {written[fig]} | " + " ".join(str(agree[(fig, st)]) for st in SETTINGS))
            total[fig] += written[fig]
            for st in SETTINGS:
                agree_total[(fig, st)] += agree[(fig, st)]
print("  all corpora:")
for fig in sorted(total):
    print(f"    {fig}: {total[fig]} | " + " ".join(str(agree_total[(fig, st)]) for st in SETTINGS))
print(f"  signed lower-case 6th or 7th degree written as a local key in a minor global key, or as a tonicization "
      f"target in a minor local key: "
      f"{sum(signed_context.values())}")
for (corpus, where, tok), c in sorted(signed_context.items()):
    print(f"    {corpus} {where} {tok}: {c}")
