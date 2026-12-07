"""The interface check of the coherence review's group E, sitting 2 (items 12 and 13).

Usage: python3 -I interface_check.py <FRAMEWORK.md as the edit list leaves it> [--boundary L1>L2]

Reads FRAMEWORK.md section 5: each charter's live *Consumes* and *Publishes* bullets (never the quotations inside
the amendment notes), L0's *Given* line, and the boundary table. Two hand inputs, both declared below and printed:
ALIASES (a row's or §3.2's wording -> the bold name a charter publishes) and CONSUMES (each charter's consume line,
quoted verbatim and checked present, resolved by hand into the layers and facts it reads).
Checks: C1 every fact in a row is published by the row's source; C2 every layer reads only from layers with a row to
it; C3 no fact published by two layers; C4 every published fact read by some layer or an end product of §3.2;
plus GAP: what a target consumes from a source that the row does not name (the consume lines govern; the table
summarises them, per the 2026-11-28 note under the table).
Amended 2026-12-07 by the sitting booted on handoff entry 1563 (the record's §5): nested parentheses removed whole;
C4 reads only §3.2's live paragraph (never the former wording in its amendment note) and not a name inside a
"per <...>" qualifier; a NOTE says the axis's rule read is not counted.
"""
import re, sys

src = open(sys.argv[1], encoding="utf-8").read().split("\n")
only = None
if "--boundary" in sys.argv:
    only = tuple(sys.argv[sys.argv.index("--boundary") + 1].split(">"))

def section(head_prefix):
    for i, l in enumerate(src):
        if l.startswith(head_prefix):
            j = i + 1
            while j < len(src) and not src[j].startswith("### ") and not src[j].startswith("## "):
                j += 1
            return i, src[i + 1:j]
    sys.exit("section not found: " + head_prefix)

def bullet(lines, label):
    """The live top-level bullet '- **label:**' and its indented continuation, stopping at a blank line or the next
    top-level bullet. Amendment notes are separate paragraphs, so they are never reached."""
    out = None
    for l in lines:
        if out is None:
            if l.startswith("- **" + label):
                out = [l]
        else:
            if l == "" or l.startswith("- "):
                break
            out.append(l)
    return " ".join(x.strip() for x in out) if out else None

# ---- hand input 1: aliases (declared; each maps a wording to a charter's bold name) ----
ALIASES = {
    "metric strength": "metric strength class",
    "cadence cues": "local cadence cues",
    "tonality per span": "tonality",
    "chord per span": "chord",
    "rivals with mass": "rivals",
    "highest sounding pitch per slice": "highest sounding pitch",
    "spelled intervals above the lowest sounding pitch per slice": "spelled intervals",
    "key-signature value": "key signature",
    "spellings of the notes l2's facts reference": "spelled pitch",
    "chord-tone assignment and elaboration relation per note": ["chord-tone assignment", "elaboration relation"],
}
# bold spans inside a Publishes bullet that are not fact names (declared): emphasis within a definition
NOT_FACTS = {"and every release", "including rivals that differ in where the boundaries fall and not only in the label"}

def norm(s):
    while re.search(r"\([^()]*\)", s):  # innermost parentheses first, so nested ones are removed whole
        s = re.sub(r"\([^()]*\)", "", s)
    s = re.sub(r"\s+", " ", s).strip().lower().rstrip(".;,")
    s = re.sub(r"^the ", "", s).strip()
    return ALIASES.get(s, s)

# ---- published facts per layer ----
pub = {}
i, l0 = section("### L0 ")
txt = " ".join(x.strip() for x in l0)
g = re.search(r"\*\*Given:\*\* (.*?)\.\s", txt).group(1)
pub["L0"] = [x.strip() for x in re.split(r",\s*(?:and\s+)?", g)]
pub["L0"] = [re.sub(r"^and ", "", x) for x in pub["L0"]]
for lay, head in (("L1", "### L1 "), ("L2", "### L2 "), ("L3", "### L3 "), ("AX", "### The second axis")):
    _, lines = section(head)
    b = bullet(lines, "Publishes:")
    if b is None:
        pub[lay] = []
        print(f"NOTE {lay}: its charter carries no *Publishes* line")
        continue
    b = b[len("- **Publishes:**"):]
    names = [x for x in re.findall(r"\*\*(.+?)\*\*", b) if x not in NOT_FACTS]
    pub[lay] = [norm(x) for x in names]
pub["L0"] = [norm(x) for x in pub["L0"]]
for k, v in pub.items():
    print(f"PUBLISHES {k}: {len(v)}: " + "; ".join(v))

# ---- hand input 2: consumes, the verbatim consume text and its resolution ----
CONSUMES = {
    "L1": ("**Consumes:** L0 only.", {"L0": "ALL"}),
    "L2": ("**Consumes:** everything L0 and L1 publish. Nothing else.", {"L0": "ALL", "L1": "ALL"}),
    "L3": ("**Consumes:** L2's published facts, plus L0's and L1's.",
           {"L2": "ALL", "L0": "ALL", "L1": "ALL", "AX": ["per-voice local-change profiles"]}),
    "AX": ("**Consumes:** L0's notated record, and the spine's published facts across the boundary row.",
           {"L0": "ALL", "SPINE": "ROW"}),
}
whole = " ".join(x.strip() for x in src)
for lay, (q, _) in CONSUMES.items():
    if q not in whole:
        sys.exit(f"STOP: the consume text declared for {lay} is no longer in the file: {q}")
print("CONSUMES: every declared consume text found verbatim")

def resolve(lay, srcl):
    r = CONSUMES[lay][1].get(srcl)
    if r == "ALL":
        return set(pub[srcl])
    return set(r or [])

# ---- the boundary table ----
ti = next(k for k, l in enumerate(src) if l.startswith("| From → to |"))
rows = []
for l in src[ti + 2:]:
    if not l.startswith("|"):
        break
    c = [x.strip() for x in l.strip("|").split("|")]
    a, b = [x.strip() for x in re.split(r"→|↔", c[0])]
    m = {"voice-leading axis": "AX", "spine": "SPINE"}
    rows.append((m.get(a, a), m.get(b, b), c[1], c[2]))
print(f"TABLE: {len(rows)} rows")

findings = []
def F(kind, msg):
    findings.append((kind, msg))

for a, b, crosses, direction in rows:
    if only and (a, b) != only:
        continue
    if crosses.startswith("**Nothing"):
        continue
    if a in ("L0",) and crosses.lower().startswith("the notated record, whole"):
        names = set(pub["L0"])
    elif a == "SPINE" or b == "SPINE":
        F("NOTE", f"row {a}->{b}: '{crosses}' names no fact; read as a rule, not a list")
        continue
    else:
        names = set()
        for part in crosses.split(";"):
            n = norm(part)
            names |= set(n) if isinstance(n, list) else {n}
    for n in sorted(names):
        if n not in pub.get(a, []):
            F("C1", f"row {a}->{b}: '{n}' is not among {a}'s published facts")
    if b in CONSUMES:
        cons = resolve(b, a)
        if not cons and CONSUMES[b][1].get("SPINE") != "ROW":
            F("C2", f"row {a}->{b} exists, but {b}'s consume line names no read from {a}")
        gap = sorted(cons - names)
        if gap:
            F("GAP", f"row {a}->{b}: {b} consumes from {a} but the row does not name: " + "; ".join(gap))

# C2: every source a layer consumes has a row
rowpairs = {(a, b) for a, b, _, _ in rows}
for lay, (_, res) in CONSUMES.items():
    for s in res:
        if s == "SPINE":
            continue
        if only and (s, lay) != only:
            continue
        if (s, lay) not in rowpairs and not ({s, lay} <= {"L0", "L1", "L2", "L3", "AX"} and
                                             ("SPINE", "AX") in rowpairs and "AX" in (s, lay)):
            F("C2", f"{lay} consumes from {s}, and the table has no row {s}->{lay}")
        if (s, lay) not in rowpairs and "AX" in (s, lay):
            F("NOTE", f"{lay} reads from {s} only through the row spine<->voice-leading axis")
        if s != "SPINE" and isinstance(res[s], list):
            for n in res[s]:
                if n not in pub.get(s, []):
                    F("C1", f"{lay} consumes '{n}' from {s}, which {s}'s charter does not publish")

# C3: one publisher per fact
if not only:
    seen = {}
    for lay, v in pub.items():
        for n in v:
            seen.setdefault(n, []).append(lay)
    for n, ls in seen.items():
        if len(ls) > 1:
            F("C3", f"'{n}' published by {ls}")
    # C4: read by some layer, or an end product of section 3.2
    _, s32 = section("### 3.2 ")
    live = []
    for x in s32:  # the live paragraph only: stop at the first amendment note, whose former wording quotes old names
        if x.startswith("**★"):
            break
        live.append(x.strip())
    endp = " ".join(live).lower()
    # a name inside a "per <...>" qualifier (per harmonic span, per phrase end, per key area) is not an end product
    endp = re.sub(r"\bper [a-z ]+?(?=[,.;:])", "", endp)
    print("NOTE C4: the axis's read of the spine's facts is a rule, not a list; it is not counted as reading any fact")
    for lay, v in pub.items():
        for n in v:
            read = any(n in resolve(c, lay) for c in CONSUMES if c != lay)
            end = n.rstrip("s") in endp
            if not read and not end:
                F("C4", f"{lay}'s '{n}' is read by no layer's consume line and not named in §3.2")
for k, m in findings:
    print(k, m)
print("FINDINGS:", len(findings))
