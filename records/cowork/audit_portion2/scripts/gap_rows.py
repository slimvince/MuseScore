# SPDX-License-Identifier: GPL-3.0-only
"""gap_rows.py: the rows the audit's inventory missed in its headers, found by a corrected field and declaration
scan, and placed in the audit's portions (the ruling of 2026-12-18, 12:31, question 4).

Written 2026-12-18 by the Cowork side. The inventory generator (tools/audit/gen_inventory.py,
extract_fields_and_decls) misses three header forms, found by the second pass over the second portion:
  (1) a class or struct whose opening brace is on a later line than its name (MuseScore's own style): its fields
      get no row, and its member declarations are owned by <namespace>;
  (2) a field with a brace initializer (`int x{0};`, `T y = {1, 2};` passes already): no row;
  (3) a function declaration written over several lines: no row.
This script scans every header of population A with the generator's own blanking and a scan that handles the three
forms, compares with the first version's scan of the same text (the generator as committed at 6160c788ce, read from
git, so the fixed generator on disk does not hide the gap), and writes the rows the first version does not give
(by file, line and kind). Each row is placed by the settling step's reading C
(records/cowork/audit_settling/out/settle_reading_c.csv): the innermost unit (type or function) whose lines hold it
(a declaration: the unit of its definition; a field no unit holds: the settled rows of its own type);
a unit settled `exempt` drops the row (counted); the row's tag is the file's tag, or for a mixed file the tag of the
rows of the same unit in records/cowork/audit_settling/out/rows_settled_reading_c.csv. The portion follows the
tag as the row lists cut it: L0 and L1 the first, L2 (or mixed with L2 earliest) the second, the rest later.

Run from the repository's root:
    python -I records/cowork/audit_portion2/scripts/gap_rows.py <out.csv>
Writes the columns of the portions' row lists (part `gap`; batch 1 the first portion's rows, 2 the second's, `-`
the later portions'), then the row's name, its settling and its source line. Prints a summary, then a reconciliation of the fixed generator on disk (tools/audit/gen_inventory.py): over the same
headers it must give every row the first version gives except the 37 listed in LOST (statements that are no member
and no declaration, each checked against a compiler's list on 2026-12-18: `using` aliases taken as fields, statements
inside inline bodies, one-line inline definitions, a declaration's second line; 15 of them are rows of the first or
second portion), and its added rows must be
exactly this scan's added rows (before placement and exemption). Exit 0; 3 if a row cannot be placed (no unit and no
file tag) or is already listed; 4 if the reconciliation fails.
"""
import csv
import importlib.util
import os
import re
import subprocess
import sys
import types

SETTLE = "records/cowork/audit_settling/out/settle_reading_c.csv"
ROWS = "records/cowork/audit_settling/out/rows_settled_reading_c.csv"
P1 = "tools/audit/specaudit/portion1_rows.csv"
P2 = "tools/audit/specaudit/portion2_rows.csv"
ORDER = ["L0", "L1", "L2", "L3", "voice-leading", "measurement", "write-back", "outside"]
OLD = "6160c788ce"
LOST = {
    ("src/composing/analysis/chord/analysisutils.h", "decls", 40),
    ("src/composing/analysis/chord/analysisutils.h", "decls", 91),
    ("src/composing/analysis/chord/analysisutils.h", "decls", 110),
    ("src/composing/analysis/chord/analysisutils.h", "decls", 114),
    ("src/composing/analysis/chord/chordanalyzer.h", "decls", 120),
    ("src/composing/analysis/chord/chordanalyzer.h", "decls", 162),
    ("src/composing/analysis/chord/chordanalyzer.h", "decls", 183),
    ("src/composing/analysis/chord/chordanalyzer.h", "decls", 204),
    ("src/composing/analysis/chord/chordanalyzer.h", "decls", 205),
    ("src/composing/analysis/chord/chordanalyzer.h", "decls", 241),
    ("src/composing/analysis/chord/chordanalyzer.h", "decls", 248),
    ("src/composing/analysis/chord/chordanalyzer.h", "decls", 560),
    ("src/composing/analysis/chord/chordanalyzer.h", "decls", 601),
    ("src/composing/analysis/chord/chordanalyzer.h", "decls", 752),
    ("src/composing/analysis/chord/chordanalyzer.h", "decls", 753),
    ("src/composing/analysis/decode/chordpathdecoder.h", "decls", 120),
    ("src/composing/analysis/engravingbridge/regiontonecollector.h", "decls", 79),
    ("src/composing/analysis/engravingbridge/regiontonecollector.h", "decls", 86),
    ("src/composing/analysis/engravingbridge/regiontonecollector.h", "decls", 87),
    ("src/composing/analysis/engravingbridge/regiontonecollector.h", "decls", 95),
    ("src/composing/analysis/function/forwardoverride.h", "decls", 140),
    ("src/composing/analysis/function/forwardoverride.h", "decls", 146),
    ("src/composing/analysis/joint/jointadapter.h", "decls", 46),
    ("src/composing/analysis/joint/jointadapter.h", "decls", 70),
    ("src/composing/analysis/key/keymodeanalyzer.h", "decls", 37),
    ("src/composing/analysis/key/keymodeanalyzer.h", "decls", 114),
    ("src/composing/analyzed_section.h", "decls", 67),
    ("src/composing/intonation/just_intonation.h", "fields", 80),
    ("src/composing/intonation/pythagorean.h", "fields", 83),
    ("src/composing/intonation/quarter_comma_meantone.h", "fields", 85),
    ("src/composing/intonation/tuning_system.h", "decls", 63),
    ("src/composing/intonation/tuning_system.h", "decls", 65),
    ("src/composing/intonation/tuning_system.h", "decls", 66),
    ("src/composing/intonation/tuning_system.h", "decls", 68),
    ("src/composing/intonation/tuning_system.h", "decls", 81),
    ("src/composing/intonation/tuning_utils.h", "decls", 128),
    ("src/composing/intonation/tuning_utils.h", "decls", 129),
}
COLS = ["part", "batch", "file", "line", "kind", "n", "owner", "unit", "tag", "charters", "file_tag", "file_status",
        "name", "settled", "context"]

FIELD = re.compile(
    r"^\s*(?:mutable\s+|static\s+|constexpr\s+|inline\s+)*"
    r"(?P<type>[A-Za-z_][\w:<>,\s\*&]*?)\s+"
    r"(?P<name>[A-Za-z_]\w*)\s*(?:\[[^\]]*\]\s*)?(?:=[^,;]+|\{\})?"
    r"(?P<rest>(?:\s*,\s*[A-Za-z_]\w*\s*(?:\[[^\]]*\]\s*)?(?:=[^,;]+|\{\})?)*)\s*;\s*$")


DECL_FUNC2 = re.compile(r"(?:\boperator\s*(?:\(\)|[^\s\w(]+|\w+)|\b[A-Za-z_]\w*)\s*\([^;{]*\)\s*(?:(?:const|noexcept|override|final|&&|&|=\s*0|=\s*default|=\s*delete|->\s*[\w:<>,\s\*&]+?)\s*)*;")


def rd(p):
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _strip_angles(t):
    """A statement with each template argument list `<...>` removed (innermost first), so a type such as
    std::function<bool(int)> carries no parentheses outside its brackets."""
    prev = None
    while prev != t:
        prev = t
        t = re.sub(r"<[^<>;{}]*>", "", t)
    return t


def _field_names(stmt):
    """The declarator names of a field statement (`T a;`, `T a = 1, b{2};`, `T a[3];`), or [] if it is not one."""
    if re.match(r"^\s*(enum|using|typedef|friend|return|public|private|protected|template|namespace|static_assert)\b", stmt):
        return []
    t = _strip_angles(stmt)
    t = re.sub(r"\{[^;{}]*\}", "{}", t)
    if "(" in t or ")" in t:
        return []
    m = FIELD.match(t)
    if not m:
        return []
    return [m.group("name")] + re.findall(r",\s*([A-Za-z_]\w*)\s*(?:\[[^\]]*\]\s*)?(?:=[^,;]+|\{\})?", m.group("rest") or "")


def _scan(blanked, orig_lines, path, DECL_FUNC, CTRL_KW, extract_functions):
    """Header-only: struct/class fields (visible outside the file) + function declarations.
    Tracks a simple class/struct stack so a field row carries its enclosing type.
    Fixed 2026-12-18 (ruled 12:31, question 4) for forms the first version missed: a class or struct whose opening
    brace is on a later line than its name; a one-line struct (`struct X { int a; int b; };`); a field with a brace
    initializer or an array bound; a field whose type has parentheses inside template brackets (std::function); a
    field or a function declaration written over several lines (joined until it ends; a field's row is its first
    line, a declaration's the line that holds its name). A
    field statement declaring several names (`int a = 0, b = 0;`) is one row, named by its first name. Enum, using,
    typedef, friend and return lines are not fields; lines inside an inline function's body give no row; a declaration
    may carry several trailing qualifiers (`const override`), and an operator is a declared name. Reconciled against a compiler's list of record members
    (records/cowork/audit_portion2/pass2_adjudication_portion2_2026_12_18.md §5); the rows the first version missed are
    listed by records/cowork/audit_portion2/scripts/gap_rows.py."""
    fields = []
    decls = []
    if not path.endswith(".h"):
        return fields, decls
    type_stack = []   # (kind_name, brace_depth_at_open)
    depth = 0
    pending = None    # a type named on a line with no '{' yet
    # lines inside an inline function's body hold statements, not members or declarations
    bodies = [(f["start_line"], f["end_line"]) for f in extract_functions(blanked)]
    lines = blanked.split("\n")
    k = 0
    while k < len(lines):
        bl = lines[k]
        ln = k + 1
        stripped = bl.strip()
        m = re.match(r"^(?:template\s*<[^>]*>\s*)?(struct|class)\s+([A-Za-z_]\w*)", stripped)
        cur_type = type_stack[-1][0] if type_stack else None
        text, span = bl, 1
        if any(s0 < ln <= e0 for s0, e0 in bodies):
            depth += bl.count("{") - bl.count("}")
            while type_stack and depth <= type_stack[-1][1]:
                type_stack.pop()
            k += 1
            continue
        # a statement over several lines: join until it ends with ';' (parentheses and brackets balanced) or opens '{'
        if stripped and not m and ";" not in bl and "{" not in bl and "}" not in bl and not stripped.startswith("#") \
                and (bl.count("(") > bl.count(")") or (cur_type is not None and re.search(r"[,<>=]\s*$", bl))):
            j, acc = k, bl
            while j + 1 < len(lines) and j - k < 30 and not acc.rstrip().endswith(";") \
                    and "{" not in acc.replace("{}", "") and "}" not in acc.replace("{}", ""):
                j += 1
                acc += " " + lines[j].strip()
            if acc.count("(") == acc.count(")") and acc.rstrip().endswith(";") and "{" not in acc.replace("{}", ""):
                text, span = acc, j - k + 1
        if m and "{" in bl and "}" in bl[bl.index("{"):]:
            # a one-line struct: its member statements, each a row on this line
            body = bl[bl.index("{") + 1:bl.rindex("}")]
            for st in body.split(";"):
                names = _field_names(st + ";") if st.strip() else []
                if names:
                    fields.append({"line": ln, "type_owner": m.group(2), "field_type": "",
                                   "name": names[0], "context": orig_lines[k].strip()[:160]})
        elif cur_type is not None:
            names = _field_names(text)
            if names:
                fields.append({"line": ln, "type_owner": cur_type,
                               "field_type": _strip_angles(text).strip().split()[0] if text.strip() else "",
                               "name": names[0],
                               "context": orig_lines[k].strip()[:160]})
        dtext = re.sub(r"\{\s*\}", "", text)   # a default argument `= {}` is not a body
        # a one-line inline definition (a body after the parameters) or an initialized variable is not a declaration
        if DECL_FUNC.search(dtext) and "{" not in dtext and not re.match(r"^[^(]*[^=!<>]=[^=]", dtext):
            dm = re.search(r"(\boperator\s*(?:\(\)|[^\s\w(]+|\w+)|[A-Za-z_]\w*)\s*\(", dtext)
            if dm and dm.group(1) not in CTRL_KW:
                # the row is the line that holds the declared name
                kn = next((kk for kk in range(span) if re.search(re.escape(dm.group(1)) + r"\s*\(", lines[k + kk])), 0)
                decls.append({"line": ln + kn, "type_owner": cur_type or "<namespace>",
                              "name": dm.group(1),
                              "context": orig_lines[k + kn].strip()[:160]})
        # update the stack after processing the line(s)
        if m and "{" in bl:
            type_stack.append((m.group(2), depth))
        elif m and ";" not in bl:
            pending = m.group(2)
        elif pending and "{" in bl:
            type_stack.append((pending, depth))
            pending = None
        elif pending and ";" in bl:
            pending = None
        for kk in range(span):
            b2 = lines[k + kk]
            depth += b2.count("{") - b2.count("}")
        while type_stack and depth <= type_stack[-1][1]:
            type_stack.pop()
        k += span
    return fields, decls


def scan(g, blanked, orig_lines, path):
    """The corrected scan (the same text as the fixed generator's extract_fields_and_decls and its declaration
    pattern), with the first version's control words and function extraction."""
    f, d = _scan(blanked, orig_lines, path, DECL_FUNC2, g.CTRL_KW, g.extract_functions)
    for x in f + d:
        x["owner"] = x["type_owner"]
    return f, d


def main():
    out = sys.argv[1]
    sys.argv[1:] = []
    src = subprocess.run(["git", "show", OLD + ":tools/audit/gen_inventory.py"], capture_output=True, text=True,
                         encoding="utf-8", check=True).stdout
    g = types.ModuleType("gen_inventory_first")
    g.__file__ = os.path.join(os.getcwd(), "tools", "audit", "gen_inventory.py")
    exec(compile(src, "gen_inventory@" + OLD, "exec"), g.__dict__)
    spec = importlib.util.spec_from_file_location("gen_inventory_disk", os.path.join("tools", "audit", "gen_inventory.py"))
    gd = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gd)
    lost, mism, added_disk, added_scan = set(), [], 0, 0
    units = {}
    for u in rd(SETTLE):
        units.setdefault(u["file"], []).append(u)
    by_name = {}
    for us in units.values():
        for u in us:
            if u["kind"] == "function":
                by_name.setdefault(u["name"], []).append(u)
    rs = rd(ROWS)
    file_tag, unit_tag = {}, {}
    for r in rs:
        file_tag.setdefault(r["file"], (r["file_tag"], r["file_status"]))
        if r["unit"]:
            unit_tag.setdefault((r["file"], r["unit"]), (r["tag"], r["charters"]))
    have = set()
    for p in (P1, P2):
        for r in rd(p):
            have.add((r["file"], r["line"], r["kind"]))
    files = sorted({r["file"] for r in rs if r["file"].endswith(".h")})
    new, dropped, unplaced, clash = [], 0, [], []
    per = {}
    for p in files:
        with open(p, encoding="utf-8") as f:
            orig = f.read()
        b = g.blank_code(orig)
        ol = orig.split("\n")
        of, od = g.extract_fields_and_decls(b, ol, p)
        nf, nd = scan(g, b, ol, p)
        old = {("fields", x["line"]) for x in of} | {("decls", x["line"]) for x in od}
        df, dd = gd.extract_fields_and_decls(b, ol, p)
        dset = {("fields", x["line"]) for x in df} | {("decls", x["line"]) for x in dd}
        sset = {("fields", x["line"]) for x in nf} | {("decls", x["line"]) for x in nd}
        lost |= {(p, kk, ll) for kk, ll in old - dset}
        if dset - old != sset - old:
            mism.append(p)
        added_disk += len(dset - old)
        added_scan += len(sset - old)
        for kind, xs in (("fields", nf), ("decls", nd)):
            for x in xs:
                if (kind, x["line"]) in old:
                    continue
                ln = x["line"]
                inner = [u for u in units.get(p, []) if int(u["start"]) <= ln <= int(u["end"])]
                inner.sort(key=lambda u: int(u["end"]) - int(u["start"]))
                u = inner[0] if inner else None
                if kind == "decls":
                    # a declaration takes the unit of its definition: a function unit of that name, preferring the
                    # file of the same stem; it must be one unit
                    stem = os.path.splitext(p)[0]
                    defs = [v for v in by_name.get(x["name"], []) if v["file"] != p or int(v["end"]) > int(v["start"])]
                    same = [v for v in defs if os.path.splitext(v["file"])[0] == stem]
                    pick = same or defs
                    if len(pick) == 1:
                        u = pick[0]
                        inner = [u]
                    elif len({(v["settled"], v["file"]) for v in pick}) == 1 and pick:
                        u = pick[0]
                        inner = [u]
                settled = u["settled"] if u else "file-scope"
                fn = None
                if kind == "decls" and not u:
                    # no unit of that name in the settle table: the definition's own row in the settled rows
                    stem = os.path.splitext(p)[0]
                    cand = [r for r in rs if r["kind"] == "functions" and r["owner"] == x["name"]]
                    same = [r for r in cand if os.path.splitext(r["file"])[0] == stem]
                    pick = same or cand
                    if pick and len({(r["settled"], r["tag"], r["charters"]) for r in pick}) == 1:
                        fn = pick[0]
                        settled = fn["settled"]
                tu = None
                if u is None and fn is None and kind == "fields":
                    # no settle unit holds the line: the rows of the field's own type (unit key T:<file>:<type>)
                    tk = "T:%s:%s" % (p, x["owner"])
                    trs = [r for r in rs if r["file"] == p and r["unit"] == tk]
                    if trs and len({(r["settled"], r["tag"], r["charters"]) for r in trs}) == 1:
                        tu = trs[0]
                        settled = tu["settled"]
                if settled == "exempt":
                    dropped += 1
                    continue
                up = u["file"] if u else (fn["file"] if fn else p)
                ft = file_tag.get(up, ("", ""))[0]
                tag, ch = ft, ""
                if fn is not None:
                    tag, ch = fn["tag"], fn["charters"]
                elif tu is not None:
                    tag, ch = tu["tag"], tu["charters"]
                elif ft == "mixed":
                    tag, ch = "", ""
                    for uu in inner:
                        t = unit_tag.get((up, "F:%s:%s:%s" % (up, uu["start"], uu["name"]))) or unit_tag.get((up, uu["name"]))
                        if t:
                            tag, ch = t
                            break
                    if not tag:
                        for r in rs:
                            if r["file"] == up and r["unit"] and inner and r["owner"] in [v["name"] for v in inner]:
                                tag, ch = r["tag"], r["charters"]
                                break
                if not tag:
                    unplaced.append("%s:%d:%s" % (p, ln, kind))
                    continue
                if tag in ("L0", "L1") or (tag == "mixed" and ch and min([c for c in ch.split(",") if c], key=ORDER.index) in ("L0", "L1")):
                    por = "1"
                elif tag == "L2" or (tag == "mixed" and ch and min([c for c in ch.split(",") if c], key=ORDER.index) == "L2"):
                    por = "2"
                else:
                    por = "later"
                if (p, str(ln), kind) in have:
                    clash.append("%s:%d:%s" % (p, ln, kind))
                fts = file_tag.get(p, ("", ""))
                new.append({"part": "gap", "batch": {"1": "1", "2": "2"}.get(por, "-"), "file": p, "line": ln,
                            "kind": kind, "owner": x["owner"], "unit": "", "tag": tag, "charters": ch,
                            "file_tag": fts[0], "file_status": fts[1], "name": x["name"],
                            "settled": settled, "context": x["context"]})
                per[por] = per.get(por, 0) + 1
    new.sort(key=lambda r: ({"1": 0, "2": 1, "-": 2}[r["batch"]], r["file"], r["line"], r["kind"]))
    seen = {}
    for r in new:
        k = (r["file"], r["line"], r["kind"])
        seen[k] = seen.get(k, 0) + 1
        r["n"] = seen[k]
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
        w.writeheader()
        w.writerows(new)
    kinds = {}
    for r in new:
        kinds[(r["batch"], r["kind"])] = kinds.get((r["batch"], r["kind"]), 0) + 1
    print("gap rows: %d (first portion, batch 1: %d; second, batch 2: %d; later portions, batch -: %d); dropped as exempt %d; unplaced %d; already listed %d"
          % (len(new), per.get("1", 0), per.get("2", 0), per.get("later", 0), dropped, len(unplaced), len(clash)))
    print("  by portion and kind: " + ", ".join("%s/%s %d" % (k[0], k[1], v) for k, v in sorted(kinds.items())))
    for x in unplaced:
        print("  unplaced: " + x)
    for x in clash:
        print("  already listed: " + x)
    ok = lost == LOST and not mism and added_disk == added_scan
    print("reconciliation of the fixed generator: added %d (scan %d), lost %d (expected %d), files differing %d: %s"
          % (added_disk, added_scan, len(lost), len(LOST), len(mism), "ok" if ok else "FAILED"))
    for x in sorted(lost ^ LOST):
        print("  lost not as expected: %s:%s:%d" % x)
    for x in mism:
        print("  differs: " + x)
    if unplaced or clash:
        return 3
    return 0 if ok else 4


if __name__ == "__main__":
    sys.exit(main())
