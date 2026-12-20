# SPDX-License-Identifier: GPL-3.0-only
"""bundle47_rows.py: the row list of the audit's portions 4 to 7, cut together for one blind pass (the plan
records/cowork/audit_plan_portions4to7_2026_12_19.md, approved 2026-12-19, 22:49; the rulings log, 2026-12-20, 01:26).

Run from the repository's root with python -I:
  python -I records/cowork/audit_bundle47/scripts/bundle47_rows.py <out.csv>

The portions: 4 voice-leading, 5 write-back, 6 outside, 7 measurement. A row's portion is its tag's, or for a `mixed`
row the portion of its earliest charter in the audit's order of layers (L0, L1, L2, L3, voice-leading, measurement,
write-back, outside); rows whose earliest charter is L0 to L3 belong to the certified portions and are not listed.

The rows, in seven parts:
  A        rows of population A that the settling step's reading C leaves audited
           (records/cowork/audit_settling/out/rows_settled_reading_c.csv), tagged with one of the four layers;
  A-mixed  rows of that file whose unit is tagged mixed and whose earliest charter is one of the four;
  outside  the caller units outside the module (tools/audit/specaudit/outside_unit_tag_table.csv) placed the same way,
           each as one `unit` row and its branch and literal rows, as portion3_rows.py finds them; the counts must
           equal the tag table's (exit 3 otherwise);
  gap      the rows tools/audit/specaudit/gap_rows.csv lists for later portions (batch `-`) placed the same way;
  moved    rows of the certified portions that their blind passes, gap run or accepted second-pass hits sent to one
           of the four layers: every verdicts.csv line under tools/audit/specaudit/portion2/, portion3/ and gap/
           whose tag_check is WRONG:<one of the four>; and the rows at the `where` lines of the second-portion hits
           the second pass's adjudication accepted as routes to these layers (H-2-23, H-6-30, H-6-31; its §4; the
           routes of H-3-5, H-3-35 and H-4-3 were not accepted). The row's portion is the layer it was sent to;
  B        rows of the 46 measurement tools the ruling of 2026-12-16, 09:05 (question 2, B) admits: population B's
           files outside the flagged class of tools/audit/retirement_caller_check.json, and tools/stage5_fit_driver.py,
           which a caller holds; tagged measurement, from the inventory's tables (tools/audit/specaudit/specaudit_*.csv);
  B-file   one `file` row for each of those files that has no row (the data files), so each gets a disposition.
Rows of A and A-mixed that the fixed inventory generator does not give (gap_rows.py's LOST) are dropped. Every row of
A, A-mixed, gap, outside and B is checked not to be a row of portions 1 to 3 (exit 4 otherwise); a moved row must be
one (exit 4 otherwise). A row listed twice (moved by two routes) is kept once.

The column `unit` is the settled table's or the tag table's unit, or for B rows the innermost function of the
inventory that holds the line (`F:<file>:<start>:<name>`), else `S:<file>`. The column `batch` places each row in one
of the blind pass's parallel batches, `<portion>.<k>`: the portion's files in path order (B and A files apart),
packed whole into batches of at most CAP rows, a file over CAP split between its units in line order (a unit over
CAP in runs of CAP rows), a batch under SMALL rows joined to its neighbor; the
statements of portions 4 and 7 are located by the batches `4.S` and `7.S`, which have no rows here. The column `n`
numbers rows that share a portion, a file, a line and a kind.
"""
import csv
import glob
import json
import os
import sys

ROWS = "records/cowork/audit_settling/out/rows_settled_reading_c.csv"
TABLE = "tools/audit/specaudit/outside_unit_tag_table.csv"
PRIOR = ["tools/audit/specaudit/portion1_rows.csv", "tools/audit/specaudit/portion2_rows.csv",
         "tools/audit/specaudit/portion3_rows.csv"]
GAP = "tools/audit/specaudit/gap_rows.csv"
RCC = "tools/audit/retirement_caller_check.json"
FILES = "tools/audit/specaudit/file_list.csv"
SPEC = "tools/audit/specaudit/specaudit_%s.csv"
HITS = "tools/audit/specaudit/pass2_portion2/run%d/hits.csv"
ACCEPTED = {(2, "H-2-23"): "measurement", (6, "H-6-30"): "write-back", (6, "H-6-31"): "measurement"}
COLS = ["portion", "part", "batch", "file", "line", "kind", "n", "owner", "unit", "tag", "charters", "file_tag",
        "file_status"]
ORDER = ["L0", "L1", "L2", "L3", "voice-leading", "measurement", "write-back", "outside"]
PORTION = {"voice-leading": 4, "write-back": 5, "outside": 6, "measurement": 7}
KINDS_B = ["functions", "literals", "branches", "fields", "crosslayer", "io"]
CAP = 320
SMALL = 60


def rd(p):
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def earliest(charters):
    cs = [c for c in charters.split(",") if c]
    if not cs or any(c not in ORDER for c in cs):
        raise SystemExit("unknown charter in %r" % charters)
    return min(cs, key=ORDER.index)


def portion_of(tag, charters):
    if tag in PORTION:
        return PORTION[tag]
    if tag == "mixed":
        return PORTION.get(earliest(charters))
    return None


def addr3(r):
    return "%s:%s:%s:%s" % (r["file"], r["line"], r["kind"], r["n"])


def main():
    out = sys.argv[1]
    sys.argv[1:] = []
    sys.path.insert(0, os.path.join(os.getcwd(), "tools", "audit"))
    sys.path.insert(0, os.path.join(os.getcwd(), "records", "cowork", "audit_portion2", "scripts"))
    import gen_inventory as g
    from gap_rows import LOST
    prior_rows = {}
    for p in PRIOR:
        for r in rd(p):
            prior_rows.setdefault(addr3(r), r)
    earlier = {(r["file"], r["line"], r["kind"]) for r in prior_rows.values()}
    rows, clash, mism = [], [], []
    dropped = 0
    base_cols = COLS[3:]

    def add(part, portion, r, **over):
        x = {c: r.get(c, "") for c in base_cols if c != "n"}
        x.update(over)
        x.update({"portion": portion, "part": part})
        rows.append(x)

    for r in rd(ROWS):
        po = portion_of(r["tag"], r["charters"])
        if r["settled"] != "audited" or po is None:
            continue
        if (r["file"], r["kind"], int(r["line"])) in LOST:
            dropped += 1
            continue
        if (r["file"], r["line"], r["kind"]) in earlier:
            clash.append("%s:%s:%s" % (r["file"], r["line"], r["kind"]))
        add("A" if r["tag"] != "mixed" else "A-mixed", po, r)

    units = [u for u in rd(TABLE) if portion_of(u["tag"], u["charters"])]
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
        base = {"file": p, "owner": u["name"], "unit": u["unit"], "tag": u["tag"], "charters": u["charters"]}
        po = portion_of(u["tag"], u["charters"])
        add("outside", po, base, line=int(u["first_line"]), kind="unit")
        nb = nl = 0
        for kind, src in (("branches", brs), ("literals", lits)):
            for x in src:
                if unit(x["line"]) == key:
                    add("outside", po, base, line=x["line"], kind=kind)
                    nb += kind == "branches"
                    nl += kind == "literals"
        if nb != int(u["branches"]) or nl != int(u["literals"]):
            mism.append("%s: branches %d literals %d, the table %s and %s" % (u["unit"], nb, nl, u["branches"], u["literals"]))

    for r in rd(GAP):
        po = portion_of(r["tag"], r["charters"])
        if r["batch"] == "-" and po:
            if (r["file"], r["line"], r["kind"]) in earlier:
                clash.append("%s:%s:%s" % (r["file"], r["line"], r["kind"]))
            add("gap", po, r)

    # moved rows
    gaprows = {"%s:%s:%s:%s" % (r["file"], r["line"], r["kind"], r["n"]): r for r in rd(GAP)}
    moved = {}
    # glob joins with os.sep (a backslash on Windows); paths are compared with "/" below
    vfiles = [f.replace(os.sep, "/") for f in
              sorted(glob.glob("tools/audit/specaudit/portion2/batch*/verdicts.csv")) +
              sorted(glob.glob("tools/audit/specaudit/portion3/batch*/verdicts.csv")) +
              sorted(glob.glob("tools/audit/specaudit/gap/batch*/verdicts.csv"))]
    for vf in vfiles:
        for v in rd(vf):
            tc = v["tag_check"]
            if tc.startswith("WRONG:") and tc[6:] in PORTION:
                src = gaprows if "/gap/" in vf else prior_rows
                r = src.get(v["address"])
                if r is None:
                    mism.append("moved: %s of %s is not a row" % (v["address"], vf))
                    continue
                moved.setdefault(v["address"], (r, PORTION[tc[6:]], vf))
    p2 = rd(PRIOR[1])
    byline = {}
    for r in p2:
        byline.setdefault("%s:%s" % (r["file"], r["line"]), []).append(r)
    nacc = {}
    for (run, hid), layer in ACCEPTED.items():
        h = [h for h in rd(HITS % run) if h["hit"] == hid]
        if len(h) != 1:
            mism.append("accepted hit %s not found once in run %d" % (hid, run))
            continue
        n = 0
        for w in h[0]["where"].split(";"):
            for r in byline.get(w.strip(), []):
                moved.setdefault(addr3(r), (r, PORTION[layer], hid))
                n += 1
        nacc[hid] = n
    for a, (r, po, src) in sorted(moved.items()):
        add("moved", po, r)

    # population B: the 46 measurement tools
    rcc = json.load(open(RCC, encoding="utf-8"))
    cand = [c for c in rcc["candidacies"] if c["candidacy"] == "measurement-and-analysis-tools"][0]
    flagged = {(m["path"] if isinstance(m, dict) else m) for m in cand["every_member"]}
    held = set(cand["members_held_by_callers"])
    bfiles = sorted(r["file"] for r in rd(FILES) if r["population"] == "B" and (r["file"] not in flagged or r["file"] in held))
    if len(bfiles) != 46:
        mism.append("population B gives %d files, the ruling 46" % len(bfiles))
    fspans = {}
    for r in rd(SPEC % "functions"):
        if r["file"] in bfiles:
            fspans.setdefault(r["file"], []).append((int(r["start_line"]), int(r["end_line"]), r["name"]))

    def bunit(f, ln):
        best = None
        for s, e, nm in fspans.get(f, []):
            if s <= ln <= e and (best is None or (e - s) < (best[1] - best[0])):
                best = (s, e, nm)
        return ("F:%s:%d:%s" % (f, best[0], best[2]), best[2]) if best else ("S:%s" % f, "")

    nb_rows = 0
    have = set()
    for k in KINDS_B:
        for r in rd(SPEC % k):
            if r["file"] not in bfiles:
                continue
            ln = int(r["start_line"] if k == "functions" else r["line"])
            u, own = bunit(r["file"], ln)
            if (r["file"], str(ln), k) in earlier:
                clash.append("%s:%s:%s" % (r["file"], ln, k))
            add("B", 7, {"file": r["file"], "tag": "measurement"}, line=ln, kind=k, unit=u, owner=own)
            have.add(r["file"])
            nb_rows += 1
    for f in bfiles:
        if f not in have:
            add("B-file", 7, {"file": f, "tag": "measurement"}, line=1, kind="file", unit="S:%s" % f, owner="")

    # moved rows must be rows of the certified portions; nothing else may be
    seen = set()
    final = []
    for r in rows:
        k = (r["portion"], r["file"], str(r["line"]), r["kind"], r["part"] == "moved", r.get("owner", ""))
        final.append(r)
    rows = final

    # units for A rows with an empty unit column
    for r in rows:
        if not r["unit"]:
            r["unit"] = r["file"]

    # batches
    bc = {}
    for po in (4, 5, 6, 7):
        pr = [r for r in rows if r["portion"] == po]
        pr.sort(key=lambda r: (r["part"] in ("B", "B-file"), r["file"], int(r["line"]), r["kind"]))
        files = []
        for r in pr:
            if not files or files[-1][0] != r["file"]:
                files.append((r["file"], []))
            files[-1][1].append(r)
        atoms = []
        for f, fr in files:
            byu = []
            for r in fr:
                if not byu or byu[-1][0] != r["unit"]:
                    byu.append((r["unit"], []))
                byu[-1][1].append(r)
            if len(fr) <= CAP:
                atoms.append(fr)
                continue
            for u, ur in byu:
                for i in range(0, len(ur), CAP):
                    atoms.append(ur[i:i + CAP])
        k, size = 1, 0
        for at in atoms:
            if size and size + len(at) > CAP:
                k, size = k + 1, 0
            for r in at:
                r["batch"] = "%d.%d" % (po, k)
            size += len(at)
        # a batch under SMALL rows joins its neighbor (the next, or the one before for the last)
        ks = sorted({int(r["batch"].split(".")[1]) for r in pr})
        sizes = {kk: sum(1 for r in pr if r["batch"] == "%d.%d" % (po, kk)) for kk in ks}
        for kk in list(ks):
            if sizes[kk] < SMALL and len(ks) > 1:
                i = ks.index(kk)
                tgt = ks[i + 1] if i + 1 < len(ks) else ks[i - 1]
                for r in pr:
                    if r["batch"] == "%d.%d" % (po, kk):
                        r["batch"] = "%d.%d" % (po, tgt)
                sizes[tgt] += sizes.pop(kk)
                ks.remove(kk)
        ren = {kk: j for j, kk in enumerate(ks, 1)}
        for r in pr:
            r["batch"] = "%d.%d" % (po, ren[int(r["batch"].split(".")[1])])
        bc.update({b: sum(1 for r in pr if r["batch"] == b) for b in {r["batch"] for r in pr}})

    rows.sort(key=lambda r: (r["portion"], [int(x) for x in r["batch"].split(".")][1], r["part"], r["file"],
                             int(r["line"]), r["kind"]))
    seenn = {}
    out_rows = []
    dup = 0
    keyset = set()
    for r in rows:
        ident = (r["portion"], r["file"], int(r["line"]), r["kind"], r["part"], r["owner"], r["unit"])
        k = (r["portion"], r["file"], int(r["line"]), r["kind"])
        seenn[k] = seenn.get(k, 0) + 1
        r["n"] = seenn[k]
        out_rows.append(r)
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(out_rows)
    parts = ["A", "A-mixed", "gap", "outside", "moved", "B", "B-file"]
    print("portions 4 to 7: rows %d; dropped as not members %d" % (len(out_rows), dropped))
    for po in (4, 5, 6, 7):
        pr = [r for r in out_rows if r["portion"] == po]
        cnt = {p: sum(1 for r in pr if r["part"] == p) for p in parts}
        print("  portion %d: rows %d (%s); files %d, units %d" % (po, len(pr), ", ".join("%s %d" % (p, cnt[p]) for p in parts if cnt[p]),
              len({r["file"] for r in pr}), len({r["unit"] for r in pr})))
        print("    batches: " + ", ".join("%s: %d" % (b, bc[b]) for b in sorted({r["batch"] for r in pr}, key=lambda b: int(b.split(".")[1]))))
    print("  measurement tools %d files, %d rows; outside units %d; accepted second-pass routes %d, rows %s" % (len(bfiles), nb_rows, len(units),
          len(nacc), ", ".join("%d" % nacc[k] for k in sorted(nacc))))
    print("reconciliation: " + ("ok" if not mism else "MISMATCH"))
    for m in mism:
        print("  " + m)
    for c in clash:
        print("  in an earlier portion: " + c)
    return 4 if clash else (3 if mism else 0)


if __name__ == "__main__":
    sys.exit(main())
