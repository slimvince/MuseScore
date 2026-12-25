"""read_score.py - an independent reader of a score's written notes (not the analysis code): .mscx, .mscz, .xml.
Used for bar 0's notes, which the facts mode leaves out, for nominal bar lengths, and for the establishment (brief M, item 7).
read(path) -> dict(notes=[(onset, dur, midi, staff, voice)] without grace notes, bars=[(start, actual, nominal)]); ticks, 480 per quarter."""
import sys, zipfile
import xml.etree.ElementTree as ET
from fractions import Fraction as F

Q = 480
BASE = {"long": F(4), "breve": F(2), "whole": F(1), "half": F(1, 2), "quarter": F(1, 4), "eighth": F(1, 8), "16th": F(1, 16),
        "32nd": F(1, 32), "64th": F(1, 64), "128th": F(1, 128), "256th": F(1, 256), "512th": F(1, 512), "1024th": F(1, 1024)}
GRACE = {"acciaccatura", "appoggiatura", "grace4", "grace16", "grace32", "grace8after", "grace16after", "grace32after"}
T = lambda x: int(round(x * 4 * Q))


def _dotted(el, base="durationType"):
    d = BASE[el.findtext(base)]
    n = int(el.findtext("dots") or 0)
    return d * (2 - F(1, 2 ** n))


def read_mscx(root):
    score = root.find("Score")
    staves = [s for s in score.findall("Staff")]
    notes, bars = [], []
    for si, st in enumerate(staves):
        sig, pos, stretch = F(4, 4), F(0), F(1)              # stretch: a staff's own time signature against the score's
        for mi, m in enumerate(st.findall("Measure")):
            voices = m.findall("voice")
            old = not voices                                   # format 2: one list per bar, <tick> moves, tuplets by id
            if old:
                voices = [m]
            for v in voices:                                   # the time signature of this bar
                ts = v.find("TimeSig")
                if ts is not None:
                    stretch = F(int(ts.findtext("stretchN") or 1), int(ts.findtext("stretchD") or 1))
                    sig = F(int(ts.findtext("sigN")), int(ts.findtext("sigD"))) / stretch
                    break
            if si > 0 and mi < len(bars):
                start, length = bars[mi][3], bars[mi][4]
            else:
                start, length = pos, F(m.get("len")) if m.get("len") else sig
                bars.append((T(start), T(length), T(sig), start, length))
            for vi, v in enumerate(voices):
                t, tup, byid = start, [], {}
                for el in v:
                    if old and el.tag == "tick":
                        t = F(int(el.text), 4 * Q)
                    elif old and el.tag == "Tuplet":
                        up = byid.get(el.findtext("Tuplet"), F(1))
                        byid[el.get("id")] = up * F(int(el.findtext("normalNotes")), int(el.findtext("actualNotes")))
                    elif el.tag == "location":
                        t += F(el.findtext("fractions") or 0) / stretch + F(el.findtext("measures") or 0) * length
                    elif el.tag == "Tuplet":
                        tup.append(F(int(el.findtext("normalNotes")), int(el.findtext("actualNotes"))))
                    elif el.tag == "endTuplet":
                        tup.pop()
                    elif el.tag in ("Chord", "Rest"):
                        if el.tag == "Chord" and any(c.tag in GRACE for c in el):
                            continue
                        if el.findtext("durationType") == "measure":
                            d = F(el.findtext("duration")) / stretch if el.findtext("duration") else length
                        else:
                            d = _dotted(el) / stretch
                            for r in tup:
                                d *= r
                            if old:
                                d *= byid.get(el.findtext("Tuplet"), F(1))
                        if el.tag == "Chord":
                            for n in el.findall("Note"):
                                notes.append((T(t), T(t + d) - T(t), int(n.findtext("pitch")), si, vi))
                        t += d
            pos = start + length
    return dict(notes=sorted(notes), bars=[b[:3] for b in bars])


STEP = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def read_xml(root):
    notes, bars = [], []
    for pi, part in enumerate(root.findall("part")):
        div, sig, pos = 1, F(4, 4), F(0)
        for mi, m in enumerate(part.findall("measure")):
            t = top = last = F(0)
            here = []
            for el in m:
                if el.tag == "attributes":
                    if el.findtext("divisions"):
                        div = int(el.findtext("divisions"))
                    if el.find("time") is not None:
                        sig = F(int(el.find("time").findtext("beats")), int(el.find("time").findtext("beat-type")))
                elif el.tag == "backup":
                    t -= F(int(el.findtext("duration")), 4 * div)
                elif el.tag == "forward":
                    t += F(int(el.findtext("duration")), 4 * div)
                elif el.tag == "note":
                    if el.find("grace") is not None:
                        continue
                    d = F(el.findtext("duration")) / (4 * div)
                    on = last if el.find("chord") is not None else t
                    if el.find("chord") is None:
                        last, t = t, t + d
                    p = el.find("pitch")
                    if p is not None:
                        midi = 12 * (int(p.findtext("octave")) + 1) + STEP[p.findtext("step")] + int(F(p.findtext("alter") or 0))
                        here.append((on, d, midi, int(el.findtext("voice") or 1)))
                top = max(top, t)
            if pi > 0 and mi < len(bars):
                pos = bars[mi][3]
            else:
                bars.append((T(pos), T(top), T(sig), pos))
            notes += [(T(pos + o), T(pos + o + d) - T(pos + o), k, pi, v) for o, d, k, v in here]
            pos += top
    return dict(notes=sorted(notes), bars=[b[:3] for b in bars])


def read(path):
    path = str(path)
    if path.endswith(".mscz"):
        with zipfile.ZipFile(path) as z:
            name = next(n for n in z.namelist() if n.endswith(".mscx") and "/" not in n)
            return read_mscx(ET.fromstring(z.read(name)))
    root = ET.parse(path).getroot()
    return read_mscx(root) if root.tag == "museScore" else read_xml(root)


if __name__ == "__main__":
    r = read(sys.argv[1])
    print(len(r["notes"]), r["notes"][:6], r["bars"][:3])
