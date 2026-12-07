"""The per-file list of the coherence review's group E, sitting 2: the statements in each of the five specification
files that name another layer, so that each can be read at its source against FRAMEWORK.md section 5's charters.

Usage: python3 -I per_file_list.py <dir with the five files as the edit list leaves them> <out.md> [--only FILE]

A finding aid only (the standing file section 2 item 16): nothing is judged or quoted from this list; each listed
sentence is read at its lines.

THE RULE (declared; checked once by hand on the L0/L1 file before it carries load, principle #19):
1. Each file is cut into paragraphs (blank-line separated) and each paragraph into sentences: a new sentence starts at
   a line beginning with a list marker or a table bar, and after '.', ';' or ':' followed by whitespace and a capital,
   an asterisk, a quotation mark or an opening parenthesis. Whitespace, line breaks included, is joined to one space.
2. A sentence is LISTED when it names, as a layer, a layer other than the file's own (OWN below): by its label (L0, L1,
   L2, L3) or by a role name (ROLES below). The hand check found that in this corpus a sentence naming another layer
   as a layer almost always names something that layer publishes, decides or reads, so the label is the selector and
   the reader decides; a co-occurrence test of label and charter name was rejected because it misses names the charter
   does not carry (for example "L2's harmonic span"), which are the cases the list exists to find. The axis and the
   spine are matched by the bare word (after "time axis" is removed): the hand check found "any layer or axis" missed
   when "the axis" was required.
3. NOT a naming of a layer (declared, removed before the test): identifiers (OQ-L2-11, L2-S27, L3-12, OQ-L3-7 ...);
   "time axis"; a label followed by specification, sitting, record, file, surface or derivation (a document); and in
   FRAMEWORK.md, which belongs to no single layer, every label counts.
4. For each listed sentence the tool prints: the file's line range; the enclosing indexed record (as
   gen_spec_index.py's rule cuts records: heading, bold identifier, bold item, table row); the other layers named; the
   charter names of those layers found in it (FACTS below, from interface_check.py's parse of the replayed
   FRAMEWORK.md, checked present in FRAMEWORK.md section 5 at every run, else STOP); every possessive or attribution
   phrase ("L2's x y z", "which L3 publishes", "L1 publishes x y z"); whether the sentence carries a former-wording
   mark; and whether it lies in FRAMEWORK.md section 5 (the charters themselves).
"""
import re, sys

FILES = {
    "FRAMEWORK.md": set(),
    "cowork_derived_specification_l0_l1_2026_09_03.md": {"L0", "L1"},
    "cowork_derived_specification_l2_2026_10_10.md": {"L2"},
    "cowork_derived_specification_l3_2026_11_08.md": {"L3"},
    "cowork_derived_specification_voice_leading_axis_2026_12_02.md": {"AX"},
}
LABELS = {"L0": r"\bL0\b", "L1": r"\bL1\b", "L2": r"\bL2\b", "L3": r"\bL3\b"}
# role names (declared; [reading] for the first three, from the files' own use)
ROLES = {
    "L3": [r"\bgrouping layer\b"],
    "L2": [r"\bchord layer\b", r"\btonality layer\b"],
    "AX": [r"\bsecond axis\b", r"\bvoice[- ]leading axis\b", r"\baxis\b", r"\baxis's\b"],
    "SPINE": [r"\bspine\b", r"\bspine's\b"],
}
FACTS = {
    "L0": ["spelled pitch", "duration", "voice membership", "metric position and bar", "time signature",
           "key signature", "bar lines", "repeats", "fermatas", "ties", "pedal marks",
           "whether each note sounds and is visible"],
    "L1": ["slices", "lowest sounding pitch", "highest sounding pitch", "restatement relation", "spelled intervals",
           "per-voice relations", "chordal count", "metric strength class", "notated boundary evidence",
           "local cadence cues"],
    "L2": ["segmentation", "tonality", "chord", "chord-tone assignment", "elaboration relation", "rivals"],
    "L3": ["cadence", "phrase and section grouping", "chord symbol", "figured bass", "harmonic rhythm",
           "form-function names", "key areas", "pivot label", "catalog matches", "modal counts",
           "chord member of the lowest sounding note"],
}
NOT_LAYER = [
    r"\b[A-Z]{1,4}-L[0-3](?:-[A-Za-z0-9]+)*\b",       # OQ-L2-11, OQ-L3-7
    r"\bL[0-3]-[A-Z]*[0-9]+[a-z]?\b",                 # L2-S27, L3-12, L3-S9
    r"\bL[0-3](?:/L[0-3])?\s+(?:specification|sitting|record|file|surface|derivation)s?\b",
    r"\btime axis\b",
]
POSS = re.compile(r"\b(?:L[0-3]|axis|spine|grouping layer)'s\s+(?:\*+)?([\w\-]+(?:\s+[\w\-]+){0,2})")
ATTR = re.compile(r"\b(?:which|that)\s+(L[0-3])\s+(publishes|decides|supplies|reads|consumes)\b|"
                  r"\b(L[0-3])\s+(publishes|decides|supplies|reads|consumes|receives)\s+([\w\-]+(?:\s+[\w\-]+){0,2})")
FORMER = re.compile(r"former wording|\(was:|earlier was:|\(formerly|formerly \"", re.I)


def die(m):
    sys.stderr.write("STOP: " + m + "\n")
    sys.exit(2)


def sentences(lines):
    out, buf, s0 = [], [], None

    def flush(end):
        nonlocal buf, s0
        if buf:
            t = re.sub(r"\s+", " ", " ".join(buf)).strip()
            if t:
                out.append((s0, end, t))
        buf, s0 = [], None

    for i, l in enumerate(lines, 1):
        if l.strip() == "":
            flush(i - 1)
            continue
        if re.match(r"\s*(?:[-*+]\s|\d+\.\s|\|)", l):
            flush(i - 1)
        pieces = re.split(r"(?<=[.;:])\s+(?=[A-Z*\"(“])", l.strip())
        for k, p in enumerate(pieces):
            if k > 0:
                flush(i)
            if s0 is None:
                s0 = i
            buf.append(p)
    flush(len(lines))
    return out


BOLD_ID = re.compile(r"^(?:[-|>]\s*)?\*\*\*?((?:[A-Z][A-Za-z0-9]*)(?:-[A-Za-z]*[0-9]+[a-z]?)+)[.:*\s]")
HEADING = re.compile(r"^(#{1,6})\s+(.*\S)")


def record_starts(lines):
    st = []
    for i, l in enumerate(lines, 1):
        m = HEADING.match(l)
        if m:
            st.append((i, "§ " + m.group(2)[:60]))
            continue
        m = BOLD_ID.match(l)
        if m:
            st.append((i, m.group(1)))
            continue
        m = re.match(r"^\s{0,3}(\d+)\.\s+\*\*", l)
        if m:
            st.append((i, "item " + m.group(1)))
            continue
        m = re.match(r"^\|\s*\*{0,2}#?(\d+[a-z]?)\*{0,2}\s*\|", l)
        if m:
            st.append((i, "row " + m.group(1)))
    return st


def main():
    d, outp = sys.argv[1], sys.argv[2]
    only = sys.argv[sys.argv.index("--only") + 1] if "--only" in sys.argv else None
    fw = open(d + "/FRAMEWORK.md", encoding="utf-8").read().split("\n")
    s5a = next(i for i, l in enumerate(fw, 1) if l.startswith("## 5"))
    s5b = next(i for i, l in enumerate(fw, 1) if i > s5a and l.startswith("## "))
    s5 = re.sub(r"\s+", " ", " ".join(fw[s5a - 1:s5b - 1])).lower()
    for lay, ns in FACTS.items():
        for n in ns:
            if n not in s5:
                die(f"{lay}'s charter name '{n}' is not in FRAMEWORK.md section 5")
    w = ["# The per-file list — statements naming another layer (generated)", "",
         "> Generated by `reading_pass/tools/per_file_list.py`; a finding aid only. Each row is read at its lines "
         "against `FRAMEWORK.md` §5's charters; nothing is judged from this list.", ""]
    total = 0
    for f, own in FILES.items():
        if only and f != only:
            continue
        lines = open(d + "/" + f, encoding="utf-8").read().split("\n")
        starts = record_starts(lines)
        rows = []
        for a, b, t in sentences(lines):
            u = t
            for p in NOT_LAYER:
                u = re.sub(p, " ", u)
            named = [k for k, p in LABELS.items() if k not in own and re.search(p, u)]
            for k, ps in ROLES.items():
                if k in own or (k == "SPINE" and "AX" not in own and f != "FRAMEWORK.md"):
                    continue
                if k not in named and any(re.search(p, u, re.I) for p in ps):
                    named.append(k)
            if not named:
                continue
            tl = u.lower()
            facts = sorted({n for k in named if k in FACTS for n in FACTS[k] if n in tl})
            if "SPINE" in named:
                facts = sorted(set(facts) | {n for k in ("L0", "L1", "L2", "L3") for n in FACTS[k] if n in tl})
            poss = [m.group(0) for m in POSS.finditer(u)] + [m.group(0) for m in ATTR.finditer(u)]
            rec = ""
            for s, idt in starts:
                if s <= a:
                    rec = idt
                else:
                    break
            flags = []
            if FORMER.search(t):
                flags.append("former")
            if f == "FRAMEWORK.md" and s5a <= a < s5b:
                flags.append("§5")
            rows.append((a, b, rec, named, facts, poss, flags, t))
        total += len(rows)
        w.append(f"## `{f}` — {len(rows)} sentences")
        w.append("")
        w.append("| # | Lines | Record | Layers | Charter names | Attributions | Flags | Opening |")
        w.append("|---|---|---|---|---|---|---|---|")
        for k, (a, b, rec, named, facts, poss, flags, t) in enumerate(rows, 1):
            op = t[:150].replace("|", "\\|")
            w.append(f"| {k} | {a}–{b} | {rec.replace('|', '/')} | {', '.join(named)} | {'; '.join(facts)} | "
                     f"{'; '.join(poss).replace('|', '/')} | {', '.join(flags)} | {op} |")
        w.append("")
    open(outp, "w", encoding="utf-8", newline="\n").write("\n".join(w) + "\n")
    print("sentences listed:", total)


main()
