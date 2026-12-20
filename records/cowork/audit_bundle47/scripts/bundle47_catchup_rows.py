# SPDX-License-Identifier: GPL-3.0-only
"""bundle47_catchup_rows.py: the catch-up rows of the audit's portions 4 to 7 (the ruling of 2026-12-20, 09:05, and the
adjudication records/cowork/audit_bundle47/adjudication_bundle47_2026_12_20.md, its group D and its section 6).

Run from the repository's root with python -I, after the fixed inventory generator is in the working tree:
  python -I records/cowork/audit_bundle47/scripts/bundle47_catchup_rows.py <out.csv>

The rows, in five parts (the column `part`):
  float   the Python literals 0.0 and 1.0 (written as floats) of the 46 measurement tools, which the inventory
          generator skipped until its fix of 2026-12-20 (tools/audit/gen_inventory.py now skips only the integers 0
          and 1). They are found by the fixed generator's own Python reader (extract_python) over the files of the
          row list's part B; each line's literal rows of the row list plus these must equal the fixed reader's count
          for that line (exit 3 otherwise). Their `n` continues after the row list's literal rows of the same line;
  moved   rows of the row list whose blind verdict (tools/audit/specaudit/bundle47/<batch>/verdicts.csv) has a
          tag_check `WRONG:<another of the four layers>`: they go to that layer's portion; and the rows the
          adjudication moves from the certified portions: the 121 rows of the unit emitImplodedChordTrack (in
          tools/audit/specaudit/portion3_rows.csv) to portion 5 (F-5.3-1), and the include row
          harmonicfunctionlayer.cpp:26 (in tools/audit/specaudit/portion2_rows.csv) to portion 7 (F-7.1-6);
  back    rows of the row list whose blind verdict has a tag_check `WRONG:L1`, `WRONG:L2` or `WRONG:L3`: they are
          carried back to the portion of that layer (1 for L0 and L1, 2, 3), except a row whose verdict names a
          finding the adjudication keeps where it is (NO_CARRY);
  unit    the rows of the eight units the adjudication owes to portion 4 (F-4.1-9 to F-4.1-16), from the settled
          table records/cowork/audit_settling/out/rows_settled_reading_c.csv, where the settling step exempted them.
A moved or back row keeps its address (file, line, kind and n as its source list gives them). A float or unit row
must not be a row of any list (portions 1 to 3, the row list); exit 4 otherwise.

The column `batch` is the catch-up batch of the row's portion: `<portion>.C1`. The columns are the row list's.
"""
import csv
import glob
import os
import sys

ROWS = "tools/audit/specaudit/bundle47_rows.csv"
PRIOR = {"1": "tools/audit/specaudit/portion1_rows.csv", "2": "tools/audit/specaudit/portion2_rows.csv",
         "3": "tools/audit/specaudit/portion3_rows.csv"}
SETTLED = "records/cowork/audit_settling/out/rows_settled_reading_c.csv"
COLS = ["portion", "part", "batch", "file", "line", "kind", "n", "owner", "unit", "tag", "charters", "file_tag",
        "file_status"]
HOME = {"voice-leading": "4", "write-back": "5", "outside": "6", "measurement": "7", "L1": "1", "L2": "2", "L3": "3"}
NO_CARRY = {"F-6.5-7"}
UNIT_5 = "F:src/notation/internal/notationimplodebridge.cpp:538:emitImplodedChordTrack"
INCLUDE_7 = "src/composing/analysis/function/harmonicfunctionlayer.cpp:26:crosslayer:1"
UNITS_4 = [
    "F:src/composing/analysis/engravingbridge/phraseboundaryview.cpp:61:isEligible",
    "F:src/composing/analysis/engravingbridge/phraseboundaryview.cpp:70:collectVoiceLines",
    "F:src/composing/analysis/engravingbridge/phraseboundaryview.cpp:222:changeRatio",
    "F:src/composing/analysis/engravingbridge/phraseboundaryview.cpp:231:localChangeProfile",
    "F:src/composing/analysis/engravingbridge/phraseboundaryview.cpp:285:computePhraseBoundaryProfile",
    "T:src/composing/analysis/engravingbridge/phraseboundaryview.h:PhraseBoundaryParams",
    "T:src/composing/analysis/engravingbridge/phraseboundaryview.h:VoiceBoundaryProfile",
    "T:src/composing/analysis/engravingbridge/phraseboundaryview.h:PhraseBoundaryProfile",
]


def rd(p):
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def addr(r):
    return "%s:%s:%s:%s" % (r["file"], r["line"], r["kind"], r["n"])


def main():
    out = sys.argv[1]
    sys.argv[1:] = []
    sys.path.insert(0, os.path.join(os.getcwd(), "tools", "audit"))
    import gen_inventory as g
    rows = rd(ROWS)
    byaddr = {addr(r): r for r in rows}
    prior = {k: {addr(r): r for r in rd(p)} for k, p in PRIOR.items()}
    known = set(byaddr) | {a for d in prior.values() for a in d}
    known3 = {(r["file"], str(r["line"]), r["kind"]) for d in [byaddr] + list(prior.values()) for r in d.values()}
    mism, clash, outrows = [], [], []

    def emit(part, portion, src, **over):
        x = {c: src.get(c, "") for c in COLS}
        x.update(over)
        x.update({"portion": portion, "part": part, "batch": "%s.C1" % portion})
        if not x["unit"]:
            x["unit"] = x["file"]
        outrows.append(x)

    # float: the fixed reader over the files of part B
    bfiles = sorted({r["file"] for r in rows if r["part"] == "B" and r["file"].endswith(".py")})
    have = {}
    maxn = {}
    for r in rows:
        if r["kind"] == "literals":
            k = (r["file"], int(r["line"]))
            have[k] = have.get(k, 0) + 1
            maxn[k] = max(maxn.get(k, 0), int(r["n"]))
    nfloat = 0
    for f in bfiles:
        with open(f, encoding="utf-8") as fh:
            text = fh.read()
        lits = g.extract_python(text, f)[1]
        per = {}
        for x in lits:
            per[int(x["line"])] = per.get(int(x["line"]), 0) + 1
        floats = [x for x in lits if x["value"] in ("0.0", "1.0")]
        for ln, c in per.items():
            nf = sum(1 for x in floats if int(x["line"]) == ln)
            if have.get((f, ln), 0) + nf != c:
                mism.append("%s:%d: the row list has %d literal rows, the fixed reader %d literals of which %d are "
                            "0.0 or 1.0" % (f, ln, have.get((f, ln), 0), c, nf))
        fspans = [r for r in rows if r["file"] == f]
        for x in floats:
            ln = int(x["line"])
            maxn[(f, ln)] = maxn.get((f, ln), 0) + 1
            n = maxn[(f, ln)]
            same = [r for r in fspans if int(r["line"]) == ln]
            unit = same[0]["unit"] if same else ""
            owner = same[0]["owner"] if same else (x.get("func") or "")
            if not unit:
                # the innermost function row of the row list that holds the line, else the file's scope
                best = None
                for r in fspans:
                    if r["kind"] == "functions" and r["unit"].startswith("F:"):
                        s = int(r["unit"].split(":")[2])
                        if s <= ln and (best is None or s > best[0]):
                            best = (s, r["unit"], r["owner"])
                unit, owner = (best[1], best[2]) if best else ("S:%s" % f, "")
            a = "%s:%d:literals:%d" % (f, ln, n)
            if a in known:
                clash.append(a)
            emit("float", "7", {"file": f, "tag": "measurement"}, line=str(ln), kind="literals", n=str(n),
                 unit=unit, owner=owner)
            nfloat += 1

    # moved and back: the blind verdicts' wrong tags
    vfiles = sorted(p.replace(os.sep, "/") for p in glob.glob("tools/audit/specaudit/bundle47/*/verdicts.csv"))
    nmoved = nback = 0
    for vf in vfiles:
        for v in rd(vf):
            tc = v["tag_check"]
            if not tc.startswith("WRONG:"):
                continue
            if set(x.strip() for x in v["finding"].split(";")) & NO_CARRY:
                continue
            r = byaddr.get(v["address"])
            if r is None or tc[6:] not in HOME:
                mism.append("verdict %s of %s: not a row, or layer %s has no portion" % (v["address"], vf, tc[6:]))
                continue
            po = HOME[tc[6:]]
            back = po in ("1", "2", "3")
            emit("back" if back else "moved", po, r, tag=tc[6:])
            nback += back
            nmoved += not back
    for a, r in prior["3"].items():
        if r["unit"] == UNIT_5:
            emit("moved", "5", r, tag="write-back")
            nmoved += 1
    if INCLUDE_7 in prior["2"]:
        emit("moved", "7", prior["2"][INCLUDE_7], tag="measurement")
        nmoved += 1
    else:
        mism.append("the include row %s is not a row of portion 2" % INCLUDE_7)

    # unit: the eight units owed to portion 4
    seen = {}
    nunit = 0
    for r in rd(SETTLED):
        if r["unit"] in UNITS_4:
            k = (r["file"], r["line"], r["kind"])
            if k in known3:
                clash.append("%s:%s:%s" % k)
            seen[k] = seen.get(k, 0) + 1
            emit("unit", "4", r, n=str(seen[k]), tag="voice-leading")
            nunit += 1
    for u in UNITS_4:
        if not any(x["unit"] == u for x in outrows):
            mism.append("unit %s has no row in the settled table" % u)

    outrows.sort(key=lambda r: (r["portion"], r["part"], r["file"], int(r["line"]), r["kind"], int(r["n"])))
    alla = [addr(r) for r in outrows]
    if len(set(alla)) != len(alla):
        mism.append("an address is listed twice")
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(outrows)
    print("catch-up rows %d: float %d, moved %d, back %d, unit %d" % (len(outrows), nfloat, nmoved, nback, nunit))
    for b in sorted({r["batch"] for r in outrows}):
        br = [r for r in outrows if r["batch"] == b]
        parts = {}
        for r in br:
            parts[r["part"]] = parts.get(r["part"], 0) + 1
        print("  batch %s: rows %d (%s); files %d, units %d" % (b, len(br), ", ".join("%s %d" % kv for kv in sorted(parts.items())),
              len({r["file"] for r in br}), len({r["unit"] for r in br})))
    print("reconciliation: " + ("ok" if not mism else "MISMATCH"))
    for m in mism:
        print("  " + m)
    for c in clash:
        print("  already a row: " + c)
    return 4 if clash else (3 if mism else 0)


if __name__ == "__main__":
    sys.exit(main())
