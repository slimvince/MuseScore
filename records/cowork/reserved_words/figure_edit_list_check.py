#!/usr/bin/env python3
"""The check by script of the edit list for the ruling of 2026-12-14, 22:39 (*value* for *figure* where it
names a number, *works out* for the one verb), with the per-row words of the ruling of 2026-12-15, 08:58 (B:
*measured value(s)* on 27 rows) and two staleness fixes (the user's ruling of 2026-09-22), independent of
figure_edit_list_gen.py and of its wordings file: it imports neither, re-derives each bare change from the list's
own text, and takes the 27 rows' words from the rulings log's entry of 2026-12-15, 08:58 itself.

Checks (each failure printed; exit 1 if any):
  K1 the edits run 1, 2, 3, ... and each has one "**File:**" line and exactly two four-backtick fences;
  K2 every current text occurs exactly once in its file at the base folder (the files at the inventory's commit),
     and no two current texts of one file overlap there; each edit keeps its number of lines;
  K3 on a changed line holding no row of the 08:58 entry and not the staleness line, the base and new lines differ
     only where a token starting "figur" becomes, at the same place, "value" for "figure", "values" for "figures",
     or "works" for the "figures" of "figures out";
  K3b on a changed line holding a row of the 08:58 entry, every changed character lies inside an occurrence of
     that entry's quotation for a row of the line, each quotation found exactly once within two lines of its row
     in the edited file (spaces in the quotation matching any run of white space);
  K3c each staleness line is one given in STALE below, changed by exactly its replacement, and the citation's
     new range is where the cited item stands in the base file (its statement's heading line, the item's first
     line, the line before the next item); each staleness edit found once;
  K4 the changes found are exactly the rows the rulings edit: the sorted inventory's "number" rows, less those of
     FRAMEWORK.md from its "# APPENDIX B" heading on, plus its "verb" row; each once; every row of the 08:58
     entry is one of them;
  K5 no change touches a row of any other sense: every token the edits leave on a changed line is a row of the
     inventory of another sense, and on a line of K3b the tokens left are exactly those rows.
Run: python3 -I figure_edit_list_check.py <edit list> <sorted tsv> <base folder> <rulings log>
"""
import re
import sys

TOK = re.compile(r"[Ff]igur[A-Za-z]*")
ENTRY = "## 2026-12-15, 08:58:"
MD = "cowork_derived_specification_measurement_design_2026_12_09.md"
# The staleness edits: file, line, old, new; then the cited item's heading line and its prefix, the item's first
# line and its prefix, and the line after its last and that line's prefix, read in the base file.
STALE = [(MD, 4612, "[checked: lines 1833 to 1836]", "[checked: lines 1753 to 1757]",
          1740, "**M-S33.", 1753, "- (c)", 1758, "- (d)"),
         (MD, 4619, "[checked: lines 1951 to 1953]", "[checked: lines 1871 to 1875]",
          1868, "**M-S38.", 1871, "- (a)", 1876, "- (b)")]


def ruled_quotes(log):
    L = open(log, encoding="utf-8").read().split("\n")
    i = next(x for x, l in enumerate(L) if l.startswith(ENTRY))
    j = next((x for x in range(i + 1, len(L)) if L[x].startswith("## ")), len(L))
    body = " ".join(L[i:j])
    a = body.index("**What is ruled:**")
    b = body.index("**Algorithm:**")
    para = re.sub(r"\s+", " ", body[a + len("**What is ruled:**"):b])
    out, pending = {}, []
    for m in re.finditer(r"(F\d{4})|\*([^*]+?)\*", para):
        if m.group(1):
            pending.append(m.group(1))
        elif pending:
            q = m.group(2)
            if q.startswith('"') and q.endswith('"'):
                q = q[1:-1]
            for k in pending:
                out[k] = q
            pending = []
    return out


def main():
    lst, tsv, base, log = sys.argv[1:5]
    fails = []
    text = open(lst, encoding="utf-8").read()
    L = text.split("\n")
    heads = [(i, int(m.group(1))) for i, l in enumerate(L) if (m := re.match(r"^### Edit (\d+) — ", l))]
    if [n for _, n in heads] != list(range(1, len(heads) + 1)):
        fails.append("K1: numbering")
    rows = [l.split("\t", 9) for l in open(tsv, encoding="utf-8").read().rstrip("\n").split("\n")[2:]]
    byloc = {(r[2], int(r[3]), int(r[4])): r for r in rows}
    byid = {r[0]: r for r in rows}
    byline = {}
    for r in rows:
        byline.setdefault((r[2], int(r[3])), []).append(r)
    quotes = ruled_quotes(log)
    files = {}

    def ft(f):
        if f not in files:
            files[f] = open(base + "/" + f, encoding="utf-8", newline="").read()
        return files[f]

    # K1, K2: read the edits and place them in the base text.
    placed = {}
    for k, (i, n) in enumerate(heads):
        j = heads[k + 1][0] if k + 1 < len(heads) else len(L)
        j = next((x for x in range(i + 1, j) if L[x].startswith("## ")), j)
        body = L[i + 1:j]
        fl = [l for l in body if l.startswith("**File:**")]
        fences = [x for x, l in enumerate(body) if l == "````"]
        if len(fl) != 1 or len(fences) != 4:
            fails.append(f"K1: edit {n}")
            continue
        f = re.match(r"\*\*File:\*\* `([^`]+)`", fl[0]).group(1)
        cur = "\n".join(body[fences[0] + 1:fences[1]])
        new = "\n".join(body[fences[2] + 1:fences[3]])
        t = ft(f)
        if t.count(cur) != 1:
            fails.append(f"K2: edit {n} occurs {t.count(cur)} times")
            continue
        if cur.count("\n") != new.count("\n"):
            fails.append(f"K2: edit {n} changes its number of lines")
            continue
        placed.setdefault(f, []).append((t.find(cur), cur, new, n))

    found = []
    stale_found = []
    for f, eds in placed.items():
        t = ft(f)
        eds.sort()
        for a, b in zip(eds, eds[1:]):
            if b[0] < a[0] + len(a[1]):
                fails.append(f"K2: edits {a[3]} and {b[3]} of {f} overlap")
        nt, p = [], 0
        for off, cur, new, n in eds:
            nt.append(t[p:off])
            nt.append(new)
            p = off + len(cur)
        nt.append(t[p:])
        nt = "".join(nt)
        BL, NL = t.split("\n"), nt.split("\n")
        if len(BL) != len(NL):
            fails.append(f"K2: {f} changes its number of lines")
            continue
        starts = [0]
        for l in NL:
            starts.append(starts[-1] + len(l) + 1)
        for x, (bl, nl) in enumerate(zip(BL, NL)):
            if bl == nl:
                continue
            ln = x + 1
            here = byline.get((f, ln), [])
            ruled = [r for r in here if r[0] in quotes]
            st = [s for s in STALE if s[:2] == (f, ln)]
            if st:
                _, _, old, rep, hl, hp, al, ap, nl2, np2 = st[0]
                Bf = t.split("\n")
                lo, hi = map(int, re.findall(r"\d+", rep))
                ok = (bl.count(old) == 1 and nl == bl.replace(old, rep) and not here
                      and Bf[hl - 1].startswith(hp) and Bf[al - 1].startswith(ap) and Bf[nl2 - 1].startswith(np2)
                      and (lo, hi) == (al, nl2 - 1))
                if not ok:
                    fails.append(f"K3c: the staleness line {f}:{ln}")
                stale_found.append(ln)
                continue
            if ruled:
                cov = []
                for r in ruled:
                    pat = re.compile(r"\s+".join(re.escape(w) for w in quotes[r[0]].split(" ")))
                    lo, hi = starts[max(0, x - 2)], starts[min(len(NL), x + 3)]
                    ms = [m for m in pat.finditer(nt, lo, hi)]
                    if len(ms) != 1:
                        fails.append(f"K3b: {r[0]}'s quotation found {len(ms)} times near {f}:{ln}")
                        continue
                    cov.append((ms[0].start(), ms[0].end()))
                    found.append((r[2], int(r[3]), int(r[4]), "number"))
                pre = 0
                while pre < min(len(bl), len(nl)) and bl[pre] == nl[pre]:
                    pre += 1
                suf = 0
                while suf < min(len(bl), len(nl)) - pre and bl[-1 - suf] == nl[-1 - suf]:
                    suf += 1
                ca, cb = starts[x] + pre, starts[x] + len(nl) - suf
                if not any(a <= ca and cb <= b for a, b in cov):
                    fails.append(f"K3b: {f}:{ln} changes outside its rows' quotations")
                left = [m.start() for m in TOK.finditer(nl)]
                keep = [r for r in here if r[6] not in ("number", "verb")]
                if len(left) != len(keep):
                    fails.append(f"K5: {f}:{ln} leaves {len(left)} tokens, {len(keep)} rows of another sense")
                if [r for r in here if r[6] in ("number", "verb") and r[0] not in quotes]:
                    fails.append(f"K3b: {f}:{ln} holds a bare row beside a ruled one; not provided for")
                continue
            p = q = 0
            for m in TOK.finditer(bl):
                s, tok = m.start(), m.group(0)
                if bl[p:s] != nl[q:q + s - p]:
                    fails.append(f"K3: {f}:{ln} differs outside a token before column {s + 1}")
                    break
                q += s - p
                col = s + 1
                rep = {"figure": "value", "figures": "values"}.get(tok)
                verb = tok == "figures" and bl[m.end():m.end() + 4] == " out"
                if nl[q:q + len(tok)] == tok and not (nl[q:].startswith("values") or nl[q:].startswith("works")):
                    q += len(tok)
                    if (f, ln, col) not in byloc:
                        fails.append(f"K5: unchanged token at {f}:{ln}:{col} is no inventory row")
                elif verb and nl[q:].startswith("works"):
                    found.append((f, ln, col, "verb"))
                    q += 5
                elif rep and nl[q:].startswith(rep):
                    found.append((f, ln, col, "number"))
                    q += len(rep)
                else:
                    fails.append(f"K3: token {tok} at {f}:{ln}:{col}")
                p = m.end()
            else:
                if bl[p:] != nl[q:]:
                    fails.append(f"K3: {f}:{ln} differs after its last token")
    if sorted(stale_found) != sorted(s[1] for s in STALE):
        fails.append("K3c: a staleness edit is missing or repeated")
    want = set()
    appb = next(x for x, l in enumerate(ft("FRAMEWORK.md").split("\n"), 1) if l.startswith("# APPENDIX B"))
    for r in rows:
        if r[6] == "verb":
            want.add((r[2], int(r[3]), int(r[4]), "verb"))
        elif r[6] == "number":
            if r[2] == "FRAMEWORK.md" and int(r[3]) >= appb:
                continue
            want.add((r[2], int(r[3]), int(r[4]), "number"))
    for k in quotes:
        r = byid.get(k)
        if not r or (r[2], int(r[3]), int(r[4]), "number") not in want:
            fails.append(f"K4: {k} of the 08:58 entry is no edited number row")
    if len(found) != len(set(found)):
        fails.append("K4: a row changed twice")
    for x in sorted(set(found) - want):
        fails.append(f"K4/K5: changed but not ruled: {x} sense {byloc.get(x[:3], ['?'] * 7)[6]}")
    for x in sorted(want - set(found)):
        fails.append(f"K4: ruled but not changed: {x}")
    print(f"edits {len(heads)}; changes {len(found)} (of them with the 08:58 entry's words "
          f"{sum(1 for x in found if byloc[x[:3]][0] in quotes)}, quotations read {len(quotes)}); staleness edits "
          f"{len(stale_found)} of {len(STALE)}; rows ruled {len(want)}; failures {len(fails)}")
    for x in fails:
        print("FAIL " + x)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
