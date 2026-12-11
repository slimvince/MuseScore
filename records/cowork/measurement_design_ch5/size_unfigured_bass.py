"""Sizing of M-S43 (b): how much bass duration carries no written figure (measurement design, chapter 5, part 1;
2026-12-11). Read-only; a sizing for a decision surface, not a measurement of the analysis.

1. BCFB: every .musicxml file at the top level of corpora/gt/Bach_chorale_FB/FB_source/musicXML_master. In each file,
   the part holding <figured-bass> elements; its notes in voice 1, grace notes and chord members left out, rests not
   counted. A note is figured when at least one <figured-bass> element stands between it and the previous note of that
   voice. An unfigured note is classed as: "tied" (it carries <tie type="stop">, the continuation of a held note);
   "repeated" (same step, alteration and octave as the previous note); "other". Durations in quarter notes.
2. DCML Corelli, Couperin Concerts and Peri: every chords/*.tsv. The figures stand in rows with event "FiguredBass",
   each with an onset (quarterbeats), a value in a "thoroughbass_level_" column and a thoroughbass_duration in whole
   notes. In each file, the staff holding such rows; its rows with event "Chord" in voice 1 are the bass notes. A bass
   note is figured when a FiguredBass row of that staff has its onset; an unfigured one is classed "inside" when its
   onset lies inside the duration of an earlier figure of that staff (onset plus 4 x thoroughbass_duration quarter
   notes), else "other". Pitches are not in these tables, so repeated notes are not separated here.
Output: one TSV line per corpus: total bass duration, figured, and the unfigured classes, in quarter notes.

Usage: python -I size_unfigured_bass.py <repository root>
"""
import csv
import os
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction

csv.field_size_limit(10**9)


def bcfb(path):
    tot = {"figured": 0.0, "tied": 0.0, "repeated": 0.0, "other": 0.0}
    root = ET.parse(path).getroot()
    for part in root.findall("part"):
        if part.find(".//figured-bass") is None:
            continue
        div = 1
        pending = False
        prev = None
        for meas in part.findall("measure"):
            for el in meas:
                if el.tag == "attributes" and el.find("divisions") is not None:
                    div = int(el.find("divisions").text)
                elif el.tag == "figured-bass":
                    pending = True
                elif el.tag == "note":
                    v = el.findtext("voice") or "1"
                    if v != "1" or el.find("grace") is not None or el.find("chord") is not None:
                        continue
                    d = int(el.findtext("duration") or 0) / div
                    if el.find("rest") is not None:
                        pending = False
                        prev = None
                        continue
                    p = el.find("pitch")
                    key = (p.findtext("step"), p.findtext("alter") or "0", p.findtext("octave"))
                    ties = [t.get("type") for t in el.findall("tie")]
                    if pending:
                        tot["figured"] += d
                    elif "stop" in ties:
                        tot["tied"] += d
                    elif key == prev:
                        tot["repeated"] += d
                    else:
                        tot["other"] += d
                    pending = False
                    prev = key
        break
    return tot


def dcml(path):
    tot = {"figured": 0.0, "inside": 0.0, "other": 0.0}
    with open(path, encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    if not rows:
        return tot
    cols = [c for c in rows[0] if c.startswith("thoroughbass_level_")]
    figs = [r for r in rows if r["event"] == "FiguredBass" and any((r.get(c) or "").strip() for c in cols)]
    if not figs:
        return tot
    staff = max({r["staff"] for r in figs}, key=int)
    spans = []
    for r in figs:
        if r["staff"] == staff and r["quarterbeats"]:
            on = Fraction(r["quarterbeats"])
            fd = r.get("thoroughbass_duration") or "0"
            spans.append((on, on + Fraction(fd) * 4))
    onsets = {s for s, _ in spans}
    for r in rows:
        if r["event"] != "Chord" or r["staff"] != staff or r["voice"] != "1" or not r["quarterbeats"]:
            continue
        on = Fraction(r["quarterbeats"])
        d = float(r["duration_qb"] or 0)
        if on in onsets:
            tot["figured"] += d
        elif any(s < on < e for s, e in spans):
            tot["inside"] += d
        else:
            tot["other"] += d
    return tot


def main():
    root = sys.argv[1]
    print("\t".join(["corpus", "files", "bass_qn", "figured_qn", "unfigured_classes_qn"]))
    mdir = os.path.join(root, "corpora/gt/Bach_chorale_FB/FB_source/musicXML_master")
    agg = {}
    n = 0
    for f in sorted(os.listdir(mdir)):
        if f.endswith(".musicxml"):
            n += 1
            for k, v in bcfb(os.path.join(mdir, f)).items():
                agg[k] = agg.get(k, 0) + v
    print("\t".join(["BCFB", str(n), f"{sum(agg.values()):.1f}", f"{agg['figured']:.1f}",
                     " ".join(f"{k}={v:.1f}" for k, v in agg.items() if k != "figured")]))
    for c in ("corelli", "couperin_concerts", "peri_euridice"):
        cdir = os.path.join(root, "tools/dcml", c, "chords")
        agg = {}
        n = 0
        for f in sorted(os.listdir(cdir)):
            if f.endswith(".tsv"):
                n += 1
                for k, v in dcml(os.path.join(cdir, f)).items():
                    agg[k] = agg.get(k, 0) + v
        print("\t".join([f"dcml/{c}", str(n), f"{sum(agg.values()):.1f}", f"{agg['figured']:.1f}",
                         " ".join(f"{k}={v:.1f}" for k, v in agg.items() if k != "figured")]))


if __name__ == "__main__":
    main()
