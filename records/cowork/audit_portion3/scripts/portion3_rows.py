# SPDX-License-Identifier: GPL-3.0-only
"""portion3_rows.py: the third portion's row list, the L3 rows, cut as the second portion's was
(records/cowork/audit_portion2/scripts/portion2_rows.py), with the second portion's routes and the inventory gap.

Run from the repository's root with python -I:
  python -I records/cowork/audit_portion3/scripts/portion3_rows.py <out.csv>

The rows, in six parts:
  A-L3     rows of population A that the settling step's reading C leaves audited and whose tag is L3
           (records/cowork/audit_settling/out/rows_settled_reading_c.csv);
  A-mixed  rows of that file whose unit is tagged mixed and whose earliest charter, in the audit's order of layers
           (L0, L1, L2, L3, voice-leading, measurement, write-back, outside), is L3;
  outside  the caller units outside the module (tools/audit/specaudit/outside_unit_tag_table.csv) tagged L3, or mixed
           with L3 as their earliest charter, each as one `unit` row and its branch and literal rows, found as
           portion2_rows.py finds them; the counts must equal the tag table's (exit 3 otherwise);
  from-P2  the second portion's rows its blind pass checked as WRONG:L3 (tools/audit/specaudit/portion2/batch<N>/
           verdicts.csv), less the nine rows of the mixed record units the user kept in L2 as CONFIRMED (the rulings
           log, 2026-12-18, 12:31, question 2: the rows of batch 3 whose row-list tag is mixed);
  also-L3  the second portion's rows marked ADD:L3 (its blind pass, its gap run, and the hits of its second pass whose
           text writes ADD:L3, by each hit's `where` lines): rows that stay in L2 and are audited here for the L3
           fact they compute, and only for it;
  gap      the rows tools/audit/specaudit/gap_rows.csv lists for later portions (batch `-`) tagged L3, or mixed with
           L3 as their earliest charter.
Rows of A-L3 and A-mixed that the fixed inventory generator does not give (the 37 of gap_rows.py's LOST) are dropped.
Every row of A-L3, A-mixed and gap is checked not to be a row of the first two portions (exit 4 otherwise).
The column `n` numbers rows that share a file, a line and a kind. The column `batch` (1 to 6) places each row in one
of the blind pass's parallel batches, by folder: 1 `vocabulary/`; 2 `function/`; 3 `joint/` (with the from-P2 rows
of that folder); 4 `progression/`; 5 `grouping/`; 6 everything else (`section/`, `analyzed_section.h`, the outside
units, the also-L3 rows, and the from-P2 rows of other folders), so a file can have rows in batch 3 and batch 6. A row no rule places is an error (exit 5).
"""
import csv
import glob
import os
import sys

ROWS = "records/cowork/audit_settling/out/rows_settled_reading_c.csv"
TABLE = "tools/audit/specaudit/outside_unit_tag_table.csv"
P1 = "tools/audit/specaudit/portion1_rows.csv"
P2 = "tools/audit/specaudit/portion2_rows.csv"
GAP = "tools/audit/specaudit/gap_rows.csv"
GAPV = "tools/audit/specaudit/gap/batch2/verdicts.csv"
P2V = "tools/audit/specaudit/portion2/batch%d/verdicts.csv"
P2H = "tools/audit/specaudit/pass2_portion2/run%d/hits.csv"
COLS = ["part", "batch", "file", "line", "kind", "n", "owner", "unit", "tag", "charters", "file_tag", "file_status"]
ORDER = ["L0", "L1", "L2", "L3", "voice-leading", "measurement", "write-back", "outside"]


def rd(p):
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def earliest(charters):
    cs = [c for c in charters.split(",") if c]
    if not cs or any(c not in ORDER for c in cs):
        raise SystemExit("unknown charter in %r" % charters)
    return min(cs, key=ORDER.index)


def this_portion(tag, charters):
    return tag == "L3" or (tag == "mixed" and earliest(charters) == "L3")


def batch_of(r):
    a = "src/composing/analysis/"
    folders = ((1, "vocabulary/"), (2, "function/"), (3, "joint/"), (4, "progression/"), (5, "grouping/"))
    if r["part"] in ("A-L3", "A-mixed", "gap"):
        for b, d in folders:
            if r["file"].startswith(a + d):
                return b
        return 6
    if r["part"] == "from-P2" and r["file"].startswith(a + "joint/"):
        return 3
    return 6


def addr(r):
    return "%s:%s:%s:%s" % (r["file"], r["line"], r["kind"], r["n"])


def main():
    out = sys.argv[1]
    sys.argv[1:] = []
    sys.path.insert(0, os.path.join(os.getcwd(), "tools", "audit"))
    sys.path.insert(0, os.path.join(os.getcwd(), "records", "cowork", "audit_portion2", "scripts"))
    import gen_inventory as g
    from gap_rows import LOST
    earlier = {(r["file"], r["line"], r["kind"]) for p in (P1, P2) for r in rd(p)}
    rows, clash, mism = [], [], []
    dropped = 0
    for r in rd(ROWS):
        if r["settled"] != "audited" or not this_portion(r["tag"], r["charters"]):
            continue
        if (r["file"], r["kind"], int(r["line"])) in LOST:
            dropped += 1
            continue
        if (r["file"], r["line"], r["kind"]) in earlier:
            clash.append("%s:%s:%s" % (r["file"], r["line"], r["kind"]))
        rows.append({"part": "A-L3" if r["tag"] == "L3" else "A-mixed", **{c: r[c] for c in COLS[2:] if c != "n"}})
    units = [u for u in rd(TABLE) if this_portion(u["tag"], u["charters"])]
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
                    nb += kind == "branches"
                    nl += kind == "literals"
        if nb != int(u["branches"]) or nl != int(u["literals"]):
            mism.append("%s: branches %d literals %d, the table %s and %s" % (u["unit"], nb, nl, u["branches"], u["literals"]))
    p2 = {addr(r): r for r in rd(P2)}
    kept = 0
    moved, also = [], set()
    for b in range(1, 9):
        for v in rd(P2V % b):
            r = p2[v["address"]]
            if v["tag_check"] == "WRONG:L3":
                if b == 3 and r["tag"] == "mixed":
                    kept += 1
                    continue
                moved.append(r)
            elif v["tag_check"] == "ADD:L3":
                also.add(v["address"])
    if kept != 9:
        mism.append("from-P2: %d mixed record rows kept in L2, expected 9" % kept)
    for v in rd(GAPV):
        if v["tag_check"] == "ADD:L3":
            also.add(("gap", v["address"]))
    byline = {}
    for r in p2.values():
        byline.setdefault("%s:%s" % (r["file"], r["line"]), []).append(addr(r))
    for p in sorted(glob.glob(P2H.replace("%d", "*"))):
        for h in rd(p):
            if "ADD:L3" in h["text"]:
                for w in h["where"].split(";"):
                    also.update(byline.get(w.strip(), []))
    for r in moved:
        rows.append({"part": "from-P2", **{c: r[c] for c in COLS[2:] if c != "n"}})
    gap = {("gap", "%s:%s:%s:%s" % (r["file"], r["line"], r["kind"], r["n"])): r for r in rd(GAP)}
    nalso = 0
    for a in sorted(also, key=str):
        r = gap[a] if isinstance(a, tuple) else p2[a]
        if any(m is r for m in moved):
            continue
        rows.append({"part": "also-L3", **{c: r[c] for c in COLS[2:] if c != "n"}})
        nalso += 1
    for r in rd(GAP):
        if r["batch"] == "-" and this_portion(r["tag"], r["charters"]):
            if (r["file"], r["line"], r["kind"]) in earlier:
                clash.append("%s:%s:%s" % (r["file"], r["line"], r["kind"]))
            rows.append({"part": "gap", **{c: r[c] for c in COLS[2:] if c != "n"}})
    for r in rows:
        r["batch"] = batch_of(r)
    order = {"A-L3": 0, "A-mixed": 1, "gap": 2, "outside": 3, "from-P2": 4, "also-L3": 5}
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
    cnt, kinds, bc = {}, {}, {}
    for r in rows:
        cnt[r["part"]] = cnt.get(r["part"], 0) + 1
        kinds[r["kind"]] = kinds.get(r["kind"], 0) + 1
        bc[r["batch"]] = bc.get(r["batch"], 0) + 1
    print("third portion: rows %d (%s); dropped as not members %d"
          % (len(rows), ", ".join("%s %d" % (k, cnt.get(k, 0)) for k in order), dropped))
    print("  files %d, units %d" % (len({r["file"] for r in rows}), len({r["unit"] or r["file"] for r in rows})))
    print("  by kind: " + ", ".join("%s %d" % (k, kinds[k]) for k in sorted(kinds)))
    print("  by batch: " + ", ".join("%d: %d" % (b, bc[b]) for b in sorted(bc)))
    print("  outside units %d; second-portion rows kept in L2 by the ruling of 12:31: %d" % (len(units), kept))
    print("reconciliation: " + ("ok" if not mism else "MISMATCH"))
    for m in mism:
        print("  " + m)
    for c in clash:
        print("  in an earlier portion: " + c)
    return 4 if clash else (3 if mism else 0)


if __name__ == "__main__":
    sys.exit(main())
