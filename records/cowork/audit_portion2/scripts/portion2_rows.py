# SPDX-License-Identifier: GPL-3.0-only
"""portion2_rows.py: the second portion's row list, the L2 rows, cut as the first portion's was
(records/cowork/audit_portion1/scripts/portion1_rows.py) under the rulings of 2026-12-16 (09:05, question 5 B;
11:17, questions 1 to 3; 13:07, question 1).

Run from the repository's root with python -I:
  python -I records/cowork/audit_portion2/scripts/portion2_rows.py <out.csv>

The rows, in four parts:
  A-L2       rows of population A that the settling step's reading C leaves audited and whose tag (the unit's tag in
             a mixed file) is L2 (records/cowork/audit_settling/out/rows_settled_reading_c.csv);
  A-mixed    rows of that file whose unit is tagged mixed and whose earliest charter, in the audit's order of layers
             (L0, L1, L2, L3, voice-leading, measurement, write-back, outside), is L2: the writer's reading of ruling
             (2) of 11:17, which put the mixed units with an L0 or L1 charter whole in the first portion, carried to
             the second (a mixed unit is audited whole in the portion of its earliest charter);
  outside    the caller units outside the module (tools/audit/specaudit/outside_unit_tag_table.csv) tagged L2, or
             mixed with L2 as their earliest charter, each as one `unit` row on its first line, and its branch and
             literal rows, found as portion1_rows.py finds them; each unit's branch and literal counts must equal the
             tag table's, otherwise exit 3;
  from-P1    the rows of the first portion whose tag the first portion's blind pass checked at the code as WRONG:L2
             (tools/audit/specaudit/rewrite1_portion1/verdicts.csv), carried with their first-portion columns (rule 2
             of the audit's rules: such a row goes to the portion of its layer).
Every row of A-L2 and A-mixed is checked not to be a row of the first portion (exit 4 otherwise).
The column `n` numbers rows that share a file, a line and a kind, as in the first portion's list.
The column `batch` (1 to 8) places each row in one of the blind pass's runs, whole files together, by folder: 1 the
shared types (`types/`, `analyzed_section.h`); 2 the joint estimator's primitives (`joint/` but 3's files); 3 its
adapter and decoder (`joint/jointadapter.*`, `joint/jointdecoder.*`, `joint/jointnotationrecord.h`); 4 `key/`;
5 `function/`; 6 `chord/` and `decode/`; 7 `engravingbridge/`, `harmony/`, `scoreharvest/` and the outside units;
8 `region/` and `section/`. A row no rule places is an error (exit 5).
"""
import csv
import os
import sys

ROWS = "records/cowork/audit_settling/out/rows_settled_reading_c.csv"
TABLE = "tools/audit/specaudit/outside_unit_tag_table.csv"
P1 = "tools/audit/specaudit/portion1_rows.csv"
P1V = "tools/audit/specaudit/rewrite1_portion1/verdicts.csv"
COLS = ["part", "batch", "file", "line", "kind", "n", "owner", "unit", "tag", "charters", "file_tag", "file_status"]
ORDER = ["L0", "L1", "L2", "L3", "voice-leading", "measurement", "write-back", "outside"]


def rd(p):
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def earliest(charters):
    cs = [c for c in charters.split(",") if c]
    known = [c for c in cs if c in ORDER]
    if len(known) != len(cs) or not known:
        raise SystemExit("unknown charter in %r" % charters)
    return min(known, key=ORDER.index)


def batch_of(r):
    f = r["file"]
    a = "src/composing/analysis/"
    if r["part"] == "outside":
        return 7
    if f.startswith(a + "types/") or f == "src/composing/analyzed_section.h":
        return 1
    if f.startswith(a + "joint/"):
        three = ("jointadapter.cpp", "jointadapter.h", "jointdecoder.cpp", "jointdecoder.h", "jointnotationrecord.h")
        return 3 if f[len(a + "joint/"):] in three else 2
    for b, folders in ((4, ("key/",)), (5, ("function/",)), (6, ("chord/", "decode/")),
                       (7, ("engravingbridge/", "harmony/", "scoreharvest/")), (8, ("region/", "section/"))):
        if any(f.startswith(a + d) for d in folders):
            return b
    return 0


def this_portion(tag, charters):
    return tag == "L2" or (tag == "mixed" and earliest(charters) == "L2")


def main():
    out = sys.argv[1]
    sys.argv[1:] = []
    sys.path.insert(0, os.path.join(os.getcwd(), "tools", "audit"))
    import gen_inventory as g
    p1 = rd(P1)
    p1keys = {(r["file"], r["line"], r["kind"]) for r in p1}
    rows = []
    clash = []
    for r in rd(ROWS):
        if r["settled"] != "audited" or not this_portion(r["tag"], r["charters"]):
            continue
        part = "A-L2" if r["tag"] == "L2" else "A-mixed"
        if (r["file"], r["line"], r["kind"]) in p1keys:
            clash.append("%s:%s:%s" % (r["file"], r["line"], r["kind"]))
        rows.append({"part": part, **{c: r[c] for c in COLS[2:] if c != "n"}})
    units = [u for u in rd(TABLE) if this_portion(u["tag"], u["charters"])]
    mism = []
    cache = {}
    for u in units:
        p = u["file"]
        if p not in cache:
            text = g.spec_calls_read(p)
            b = g.blank_code(text)
            funcs = g.extract_functions(b)
            cache[p] = (g.spec_calls_units(funcs), g.extract_literals(b, text.split("\n"), funcs),
                        g.extract_branches(b, text.split("\n"), funcs))
        unit, lits, brs = cache[p]
        key = ("<file-scope>", "", "") if u["kind"] == "file-scope" else (u["name"], int(u["first_line"]), int(u["last_line"]))
        base = {"file": p, "owner": u["name"], "unit": u["unit"], "tag": u["tag"], "charters": u["charters"],
                "file_tag": "", "file_status": ""}
        rows.append({"part": "outside", "line": int(u["first_line"]), "kind": "unit", **base})
        nb = nl = 0
        for kind, src in (("branches", brs), ("literals", lits)):
            for x in src:
                if unit(x["line"]) == key:
                    rows.append({"part": "outside", "line": x["line"], "kind": kind, **base})
                    if kind == "branches":
                        nb += 1
                    else:
                        nl += 1
        if nb != int(u["branches"]) or nl != int(u["literals"]):
            mism.append("%s: branches %d literals %d, the table %s and %s" % (u["unit"], nb, nl, u["branches"], u["literals"]))
    moved = {v["address"] for v in rd(P1V) if v["tag_check"] == "WRONG:L2"}
    nmoved = 0
    for r in p1:
        if "%s:%s:%s:%s" % (r["file"], r["line"], r["kind"], r["n"]) in moved:
            rows.append({"part": "from-P1", **{c: r[c] for c in COLS[2:] if c != "n"}})
            nmoved += 1
    if nmoved != len(moved):
        mism.append("from-P1: %d rows found of %d addresses" % (nmoved, len(moved)))
    for r in rows:
        r["batch"] = batch_of(r)
    unplaced = [r for r in rows if not r["batch"]]
    if unplaced:
        for r in unplaced:
            print("no batch: %s:%s:%s" % (r["file"], r["line"], r["kind"]))
        return 5
    order = {"A-L2": 0, "A-mixed": 1, "outside": 2, "from-P1": 3}
    rows.sort(key=lambda r: (order[r["part"]], r["file"], int(r["line"]), r["kind"]))
    seen = {}
    for r in rows:
        k = (r["file"], int(r["line"]), r["kind"])
        seen[k] = seen.get(k, 0) + 1
        r["n"] = seen[k]
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    cnt = {}
    for r in rows:
        cnt[r["part"]] = cnt.get(r["part"], 0) + 1
    print("second portion: rows %d (A-L2 %d, A-mixed %d, outside %d, from-P1 %d)"
          % (len(rows), cnt.get("A-L2", 0), cnt.get("A-mixed", 0), cnt.get("outside", 0), cnt.get("from-P1", 0)))
    print("  files %d, units %d" % (len({r["file"] for r in rows}), len({r["unit"] or r["file"] for r in rows})))
    kinds = {}
    for r in rows:
        kinds[r["kind"]] = kinds.get(r["kind"], 0) + 1
    print("  by kind: " + ", ".join("%s %d" % (k, kinds[k]) for k in sorted(kinds)))
    bc = {}
    for r in rows:
        bc[r["batch"]] = bc.get(r["batch"], 0) + 1
    print("  by batch: " + ", ".join("%d: %d" % (b, bc[b]) for b in sorted(bc)))
    print("  outside: units %d (L2 %d, mixed %d)" % (len(units), sum(u["tag"] == "L2" for u in units),
                                                    sum(u["tag"] == "mixed" for u in units)))
    print("reconciliation: " + ("ok" if not mism else "MISMATCH"))
    for m in mism:
        print("  " + m)
    for c in clash:
        print("  in the first portion: " + c)
    return 4 if clash else (3 if mism else 0)


if __name__ == "__main__":
    sys.exit(main())
