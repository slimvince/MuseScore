# SPDX-License-Identifier: GPL-3.0-only
"""portion1_rows.py: the first portion's row list, as ruled 2026-12-16 (09:05, question 5 B; 11:17, questions 1 to 3).

Run from the repository's root with python -I:
  python -I records/cowork/audit_portion1/scripts/portion1_rows.py <outside_unit_tag_table.csv> <out.csv>

The rows, in three parts:
  A-L0L1   rows of population A that the settling step's reading C leaves audited and whose tag (the unit's tag in a
           mixed file) is L0 or L1 (records/cowork/audit_settling/out/rows_settled_reading_c.csv);
  A-mixed  rows of that file whose unit is tagged mixed with L0 or L1 among its charters, audited (question 2, A);
  outside  the caller units outside the module tagged L0 or L1, or mixed with L0 or L1 among their charters
           (question 3, A; the mixed case read as question 2 reads it), each as one `unit` row on its first line,
           and its branch and literal rows, found as gen_inventory.py --layer specaudit --calls finds them (its own
           functions, imported). Each unit's branch and literal counts must equal the tag table's (from
           calls_callers.csv); otherwise exit 3.
The column `n` numbers rows that share a file, a line and a kind (several literals on one line), so that each row
has its own address: (file, line, kind, n).
"""
import csv
import os
import sys

ROWS = "records/cowork/audit_settling/out/rows_settled_reading_c.csv"
COLS = ["part", "file", "line", "kind", "n", "owner", "unit", "tag", "charters", "file_tag", "file_status"]


def rd(p):
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def first_portion(tag, charters):
    return tag in ("L0", "L1") or (tag == "mixed" and bool(set(charters.split(",")) & {"L0", "L1"}))


def main():
    table, out = sys.argv[1], sys.argv[2]
    sys.argv[1:] = []
    sys.path.insert(0, os.path.join(os.getcwd(), "tools", "audit"))
    import gen_inventory as g
    rows = []
    for r in rd(ROWS):
        if r["settled"] != "audited":
            continue
        if r["tag"] in ("L0", "L1"):
            part = "A-L0L1"
        elif r["tag"] == "mixed" and first_portion("mixed", r["charters"]):
            part = "A-mixed"
        else:
            continue
        rows.append({"part": part, **{c: r[c] for c in COLS[1:] if c != "n"}})
    na = len(rows)
    units = [u for u in rd(table) if first_portion(u["tag"], u["charters"])]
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
    order = {"A-L0L1": 0, "A-mixed": 1, "outside": 2}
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
    print("first portion: rows %d (A-L0L1 %d, A-mixed %d, outside %d)"
          % (len(rows), cnt.get("A-L0L1", 0), cnt.get("A-mixed", 0), cnt.get("outside", 0)))
    print("  rows of A by tag: L0 %d, L1 %d" % (sum(r["tag"] == "L0" for r in rows[:na]), sum(r["tag"] == "L1" for r in rows[:na])))
    print("  outside: units %d (L0 %d, L1 %d, mixed %d), branches %d, literals %d"
          % (len(units), sum(u["tag"] == "L0" for u in units), sum(u["tag"] == "L1" for u in units),
             sum(u["tag"] == "mixed" for u in units), sum(r["kind"] == "branches" for r in rows if r["part"] == "outside"),
             sum(r["kind"] == "literals" for r in rows if r["part"] == "outside")))
    print("reconciliation: " + ("ok" if not mism else "MISMATCH"))
    for m in mism:
        print("  " + m)
    return 3 if mism else 0


if __name__ == "__main__":
    sys.exit(main())
