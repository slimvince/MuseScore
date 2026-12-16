# SPDX-License-Identifier: GPL-3.0-only
"""outside_units.py: the caller units outside the module that the audit tags by unit, their draw, and their counts.

Written 2026-12-16 for the ruling of that day, 11:17, question 3 (A): the caller scan's caller units outside
src/composing/ are tagged by unit before the first pass, under the unit taggers' brief, with a second tagger's
sample; their L0 and L1 units join the first portion. Run from the repository's root with python -I.

A unit here is a row of tools/audit/specaudit/calls_callers.csv whose `unit` is `caller` and whose file lies under no
`tests/` folder (the scan's own rule), less the units the settling step's reading C exempts
(records/cowork/audit_settling/out/settle_reading_c.csv, ruled 2026-12-16, 11:17, question 1): a function unit is
exempt when that file lists the same file, start line and name with `settled` = `exempt`. A file scope is never
exempt (the settling record, its limit (5)).

  --list <out.tsv>       writes the units to tag (unit, file, kind, name, first_line, last_line, specific,
                         qualified, ambiguous, branches, literals) and prints the counts and the exempt units.
  --draw <units.tsv>     prints the second tagger's sample: 20 units, seed 1117, from the sorted unit identifiers.
  --count <table> [--second <table>] --units <units.tsv> --out-dir <dir>
                         validates a unit tag table (header unit, tag, charters, reason, tab-separated), writes
                         outside_unit_tag_table.csv and, with --second, outside_unit_second_agreement.csv, and
                         prints the units and rows per tag and the agreement with its 95% Wilson interval.
                         Exit 2 on an invalid table. Its sums per tag are identities kept against a slip in the
                         code (exit 3); the reconciliation against the scan is portion1_rows.py's.
"""
import csv
import os
import random
import sys

CALLERS = "tools/audit/specaudit/calls_callers.csv"
HITS = "tools/audit/specaudit/calls_hits.csv"
SETTLE = "records/cowork/audit_settling/out/settle_reading_c.csv"
CHARTERS = ("L0", "L1", "L2", "L3", "voice-leading", "measurement", "write-back", "outside")
COLS = ["unit", "file", "kind", "name", "first_line", "last_line", "specific", "qualified", "ambiguous",
        "branches", "literals"]


def rd(p, **kw):
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, **kw))


def arg(flag):
    return sys.argv[sys.argv.index(flag) + 1] if flag in sys.argv else None


def build():
    exempt = {(r["file"], r["start"], r["name"]) for r in rd(SETTLE)
              if r["in_module"] != "yes" and r["settled"] == "exempt"}
    scope_lines = {}
    for h in rd(HITS):
        if h["func"] == "<file-scope>":
            scope_lines.setdefault(h["file"], []).append(int(h["line"]))
    units, gone = [], []
    for r in rd(CALLERS):
        if r["unit"] != "caller" or "/tests/" in r["file"]:
            continue
        if r["func"] == "<file-scope>":
            ls = scope_lines[r["file"]]
            u = {"unit": "S:%s" % r["file"], "kind": "file-scope", "first_line": min(ls), "last_line": max(ls)}
        else:
            u = {"unit": "F:%s:%s:%s" % (r["file"], r["start_line"], r["func"]), "kind": "function",
                 "first_line": int(r["start_line"]), "last_line": int(r["end_line"])}
        u.update({"file": r["file"], "name": r["func"]})
        for k in ("specific", "qualified", "ambiguous", "branches", "literals"):
            u[k] = int(r[k])
        (gone if (r["file"], r["start_line"], r["func"]) in exempt else units).append(u)
    return units, gone


def read_units(p):
    out = {}
    for r in rd(p, delimiter="\t"):
        for k in ("branches", "literals"):
            r[k] = int(r[k])
        out[r["unit"]] = r
    return out


def read_table(path, units):
    rows, bad = {}, []
    with open(path, encoding="utf-8", newline="") as f:
        lines = [l.rstrip("\r\n") for l in f if l.strip()]
    if not lines or lines[0].split("\t") != ["unit", "tag", "charters", "reason"]:
        return rows, ["header is not: unit, tag, charters, reason (tab-separated)"]
    for n, l in enumerate(lines[1:], 2):
        c = l.split("\t")
        if len(c) != 4:
            bad.append("line %d: %d columns, not 4" % (n, len(c)))
            continue
        uid, tag, charters, reason = [x.strip() for x in c]
        ch = [x.strip() for x in charters.split(",") if x.strip()]
        if uid not in units:
            bad.append("line %d: not a unit of the list: %s" % (n, uid))
        if tag not in CHARTERS + ("mixed",):
            bad.append("line %d: tag %r is not one of %s or mixed" % (n, tag, ", ".join(CHARTERS)))
        if tag == "mixed" and (len(ch) < 2 or len(set(ch)) != len(ch) or any(x not in CHARTERS for x in ch)):
            bad.append("line %d: a mixed unit names two or more distinct charters from %s" % (n, ", ".join(CHARTERS)))
        if tag != "mixed" and ch:
            bad.append("line %d: charters given for a unit that is not mixed" % n)
        if not reason:
            bad.append("line %d: empty reason" % n)
        if uid in rows:
            bad.append("line %d: %s tagged twice" % (n, uid))
        rows[uid] = {"tag": tag, "charters": ",".join(ch), "reason": reason}
    return rows, bad


def wilson(k, n):
    z = 1.959963984540054
    ph = k / n
    d = 1 + z * z / n
    c = (ph + z * z / (2 * n)) / d
    h = z * ((ph * (1 - ph) / n + z * z / (4 * n * n)) ** 0.5) / d
    return max(0.0, c - h), min(1.0, c + h)


def write_csv(path, rows, cols):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    if "--list" in sys.argv:
        units, gone = build()
        with open(arg("--list"), "w", encoding="utf-8", newline="") as f:
            f.write("\t".join(COLS) + "\n")
            for u in units:
                f.write("\t".join(str(u[c]) for c in COLS) + "\n")
        print("outside_units: caller units outside tests %d, exempt under reading C %d, to tag %d (function %d, file-scope %d)"
              % (len(units) + len(gone), len(gone), len(units), sum(u["kind"] == "function" for u in units),
                 sum(u["kind"] == "file-scope" for u in units)))
        print("  rows to tag: branches %d literals %d; exempt: branches %d literals %d"
              % (sum(u["branches"] for u in units), sum(u["literals"] for u in units),
                 sum(u["branches"] for u in gone), sum(u["literals"] for u in gone)))
        for u in gone:
            print("  exempt", u["unit"])
        return 0
    if "--draw" in sys.argv:
        ids = sorted(read_units(arg("--draw")))
        print("candidate units", len(ids))
        for u in sorted(random.Random(1117).sample(ids, 20)):
            print("sample", u)
        return 0
    if "--count" not in sys.argv or not arg("--units") or not arg("--out-dir"):
        sys.stderr.write("usage: --list <out> | --draw <units> | --count <table> [--second <table>] --units <units> --out-dir <dir>\n")
        return 2
    units = read_units(arg("--units"))
    out_dir = arg("--out-dir")
    os.makedirs(out_dir, exist_ok=True)
    tags, bad = read_table(arg("--count"), units)
    bad += ["untagged: %s" % u for u in sorted(units) if u not in tags]
    if bad:
        for b in bad:
            sys.stderr.write("UNIT TABLE INVALID: " + b + "\n")
        return 2
    order = sorted(units)
    table = [{**{c: units[u][c] for c in COLS}, **tags[u]} for u in order]
    write_csv(os.path.join(out_dir, "outside_unit_tag_table.csv"), table, COLS + ["tag", "charters", "reason"])
    groups = {}
    for r in table:
        g = groups.setdefault(r["tag"], {"units": 0, "branches": 0, "literals": 0})
        g["units"] += 1
        g["branches"] += r["branches"]
        g["literals"] += r["literals"]
    mism = []
    for k in ("branches", "literals"):
        if sum(g[k] for g in groups.values()) != sum(u[k] for u in units.values()):
            mism.append("%s: the tags' sum differs from the unit list's" % k)
    if sum(g["units"] for g in groups.values()) != len(units):
        mism.append("units: the tags' sum differs from the unit list's")
    print("outside unit tag table: %d units" % len(table))
    for t in sorted(groups):
        g = groups[t]
        print("  tag %s: units %d rows %d (branches %d literals %d)" % (t, g["units"], g["branches"] + g["literals"],
                                                                       g["branches"], g["literals"]))
    first = [r for r in table if r["tag"] in ("L0", "L1") or
             (r["tag"] == "mixed" and set(r["charters"].split(",")) & {"L0", "L1"})]
    print("  units for the first portion (L0, L1, or mixed with L0 or L1 among its charters): %d" % len(first))
    print("reconciliation: " + ("ok" if not mism else "MISMATCH"))
    for m in mism:
        print("  " + m)
    if "--second" in sys.argv:
        second, bad2 = read_table(arg("--second"), units)
        if bad2:
            for b in bad2:
                sys.stderr.write("SECOND UNIT TABLE INVALID: " + b + "\n")
            return 2
        out, k = [], 0
        for uid in sorted(second):
            f, s = tags[uid], second[uid]
            same = f["tag"] == s["tag"] and set(f["charters"].split(",")) == set(s["charters"].split(","))
            k += same
            out.append({"unit": uid, "first_tag": f["tag"], "first_charters": f["charters"],
                        "second_tag": s["tag"], "second_charters": s["charters"], "agrees": "yes" if same else "no"})
        write_csv(os.path.join(out_dir, "outside_unit_second_agreement.csv"), out,
                  ["unit", "first_tag", "first_charters", "second_tag", "second_charters", "agrees"])
        lo, hi = wilson(k, len(second))
        print("second tagger: units %d agreements %d (95%% Wilson %.3f to %.3f)" % (len(second), k, lo, hi))
    return 3 if mism else 0


if __name__ == "__main__":
    sys.exit(main())
