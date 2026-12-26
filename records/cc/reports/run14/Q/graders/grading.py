"""grading.py - a click's reading graded against the human analyses, by run 10's graders (brief M, item 4).
A reading is a tuple of segments (start, end, tonicPc, isMajor, classKey, rootPc, quality, romanNumeral, key).
grade -> (root agree, root dis, numeral agree, numeral dis, local key agree, local key dis), in ticks."""
import os

NAMES = ("b_root_agree", "b_root_dis", "b_rn_agree", "b_rn_dis", "b_key_agree_local", "b_key_dis_local")
# the record's quality names and the .ours.json writer's, which are coarser (the triad); check_graders.py checks them
QUALITY = {"Maj": "Major", "Dom7": "Major", "Maj7": "Major", "AugSixth": "Major", "Neapolitan": "Major", "Min": "Minor", "Min7": "Minor",
           "Dim": "Diminished", "Dim7": "Diminished", "HalfDim7": "HalfDiminished", "Aug": "Augmented", "Aug7": "Augmented",
           "AugMaj7": "Augmented"}


def reading(js):
    return tuple((c["start"], c["end"], c["tonicPc"], c["isMajor"], c["classKey"], c["rootPc"], c["quality"], c["romanNumeral"],
                  c["key"]) for c in js)


def regions(rd):
    """Region dicts for the graders: they read the ticks, the root, the numeral and the key."""
    return [{"startTick": s[0], "endTick": s[1], "rootPitchClass": -1 if s[5] is None else s[5], "quality": s[6], "romanNumeral": s[7],
             "key": s[8]} for s in rd]


def tonic(key):
    """'Bbmaj' -> (10, True)"""
    maj = key.endswith("maj")
    name = key[:-3]
    pc = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}[name[0]]
    return (pc + name.count("#") - name[1:].count("b")) % 12, maj


def reading_of_regions(regs, a, b):
    """The whole-score document's reading inside [a, b): its overlapping regions, cut to it (classKey is not in the document)."""
    out = []
    for r in regs:
        s, e = max(r["startTick"], a), min(r["endTick"], b)
        if s < e:
            t, m = tonic(r["key"])
            root = r["rootPitchClass"]
            out.append((s, e, t, m, None, None if root < 0 else root, r["quality"], r["romanNumeral"], r["key"]))
    return tuple(out)


class Grader:
    def __init__(self, pop, piece):
        self.pop, self.piece = pop, piece
        if pop == "i":
            import span_study_grade as g
            self.g, self.w, self.m = g, g.load_wir(piece["stem"]), g.load_m21(piece["stem"])
        else:
            import dcml_grader_adapter as ad
            self.g = ad

    def regions(self, regs, a, b):
        if self.pop == "i":
            t = self.g.grade_document_range(self.piece["stem"], {"regions": regs}, self.w, self.m, a, b)
        else:
            t = self.g.grade(self.piece, regs, a, b)
        return tuple(t.get(k, 0) for k in NAMES)

    def reading(self, rd, a, b):
        return self.regions(regions(rd), a, b)
