#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# MuseScore-Studio-CLA-applies
"""
specaudit_units.py: the tagging units of the code audit's mixed files, and the counts of their layer tags.

Written 2026-12-16 for the ruling of that day, 09:05, question 5 (B): the functions of the files that the sizing
run's tag table tags `mixed` are tagged by layer before the first portion (the L0 and L1 rows) is cut, a second
tagger's sample beside them; the tagging is also DT-21's re-verification of those files' tags at the code. It reads
only the committed artifacts of `gen_inventory.py --layer specaudit` under tools/audit/specaudit/ and writes there.

A UNIT is the grain one tag is given at. Every row of the seven kinds that the inventory lists for a mixed file falls
in exactly one unit:
  - a function: each row of specaudit_functions.csv; a literal or branch row whose `func` names a function falls in
    the innermost function of that name whose lines hold the row's line;
  - a type: in a header, each type_owner of specaudit_fields.csv and specaudit_decls.csv (other than `<namespace>`
    and `<free>`) with those rows, and the file-scope literal, branch and io rows on one of its rows' lines;
  - the file's scope: every other row (include lines, namespace-scope declarations, file-scope literals, branches
    and io rows, which in a .cpp file include those of its types).

  python tools/audit/specaudit_units.py --list <units.tsv>
      writes the unit list (unit, file, kind, name, first_line, last_line, and the unit's rows per kind) and prints
      the reconciliation of every row of the mixed files against tag_table.csv's sums.
  python tools/audit/specaudit_units.py --count <unit tag table> [--second <unit tag table>] [--out-dir <dir>]
      validates a unit tag table (header: unit, tag, charters, reason; tab-separated; tag one of the charters of
      gen_inventory.py's tag set, or `mixed` with two or more of them in `charters`), and writes unit_tag_table.csv,
      unit_counts.csv (rows per tag, and per file and tag), unit_file_check.csv (per file: the tag table's charters
      against the set of its units' tags) and, with --second, unit_second_agreement.csv with the agreement and its 95%
      Wilson interval. Exit 2 on an invalid table, 3 when a sum does not reconcile.
"""
import csv
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SA = os.path.join(ROOT, "tools", "audit", "specaudit")
CHARTERS = ("L0", "L1", "L2", "L3", "voice-leading", "measurement", "write-back", "outside")
KINDS = ("functions", "literals", "branches", "fields", "decls", "crosslayer", "io")


def read(name):
    with open(os.path.join(SA, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def build_units():
    mixed = {r["file"]: r for r in read("tag_table.csv") if r["tag"] == "mixed"}
    units = {}

    def add(uid, path, kind, name, line, row_kind):
        u = units.setdefault(uid, {"unit": uid, "file": path, "kind": kind, "name": name,
                                   "first_line": line, "last_line": line, **{k: 0 for k in KINDS}})
        u["first_line"] = min(u["first_line"], line)
        u["last_line"] = max(u["last_line"], line)
        u[row_kind] += 1

    funcs = {}
    for r in read("specaudit_functions.csv"):
        if r["file"] in mixed:
            s, e = int(r["start_line"]), int(r["end_line"])
            uid = "F:%s:%d:%s" % (r["file"], s, r["name"])
            funcs.setdefault(r["file"], []).append((r["name"], s, e, uid))
            add(uid, r["file"], "function", r["name"], s, "functions")
            units[uid]["last_line"] = max(units[uid]["last_line"], e)
    type_lines = {}
    for kind in ("fields", "decls"):
        for r in read("specaudit_" + kind + ".csv"):
            if r["file"] not in mixed:
                continue
            ln = int(r["line"])
            if r["type_owner"] in ("<namespace>", "<free>"):
                add("S:%s" % r["file"], r["file"], "file-scope", "<file-scope>", ln, kind)
            else:
                uid = "T:%s:%s" % (r["file"], r["type_owner"])
                add(uid, r["file"], "type", r["type_owner"], ln, kind)
                type_lines.setdefault(r["file"], {}).setdefault(ln, uid)
    for kind in ("literals", "branches", "io"):
        for r in read("specaudit_" + kind + ".csv"):
            if r["file"] not in mixed:
                continue
            ln = int(r["line"])
            uid = None
            if r["func"] != "<file-scope>":
                best = None
                for name, s, e, fid in funcs.get(r["file"], []):
                    if name == r["func"] and s <= ln <= e and (best is None or e - s < best[0]):
                        best = (e - s, fid)
                uid = best[1] if best else None
            if uid is None and ln in type_lines.get(r["file"], {}):
                uid = type_lines[r["file"]][ln]
            if uid is None:
                uid = "S:%s" % r["file"]
                add(uid, r["file"], "file-scope", "<file-scope>", ln, kind)
            else:
                units[uid][kind] += 1
    for r in read("specaudit_crosslayer.csv"):
        if r["file"] in mixed:
            add("S:%s" % r["file"], r["file"], "file-scope", "<file-scope>", int(r["line"]), "crosslayer")
    order = sorted(units.values(), key=lambda u: (u["file"], {"file-scope": 0, "type": 1, "function": 2}[u["kind"]],
                                                   u["first_line"], u["unit"]))
    mism = []
    for k in KINDS:
        want = sum(int(r[k]) for r in mixed.values())
        got = sum(u[k] for u in order)
        if want != got:
            mism.append("%s: units hold %d, tag_table.csv's mixed files %d" % (k, got, want))
    for p, r in mixed.items():
        for k in KINDS:
            got = sum(u[k] for u in order if u["file"] == p)
            if got != int(r[k]):
                mism.append("%s %s: units hold %d, tag_table.csv %s" % (p, k, got, r[k]))
    return mixed, order, mism


def wilson(k, n):
    if n == 0:
        return (0.0, 0.0)
    z = 1.959963984540054
    ph = k / n
    d = 1 + z * z / n
    c = (ph + z * z / (2 * n)) / d
    h = z * ((ph * (1 - ph) / n + z * z / (4 * n * n)) ** 0.5) / d
    return (max(0.0, c - h), min(1.0, c + h))


def write_csv(path, rows, cols):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in rows:
            w.writerow(r)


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


def main():
    mixed, units, mism = build_units()
    if "--list" in sys.argv:
        out = sys.argv[sys.argv.index("--list") + 1]
        with open(out, "w", encoding="utf-8", newline="") as f:
            f.write("\t".join(["unit", "file", "kind", "name", "first_line", "last_line"] + list(KINDS)) + "\n")
            for u in units:
                f.write("\t".join(str(u[c]) for c in ["unit", "file", "kind", "name", "first_line", "last_line"] + list(KINDS)) + "\n")
        kinds = {}
        for u in units:
            kinds[u["kind"]] = kinds.get(u["kind"], 0) + 1
        print("specaudit_units: mixed files %d, units %d (%s)" % (len(mixed), len(units),
              ", ".join("%s %d" % (k, kinds[k]) for k in sorted(kinds))))
        print("  rows: " + " ".join("%s %d" % (k, sum(u[k] for u in units)) for k in KINDS))
        print("reconciliation: " + ("ok" if not mism else "MISMATCH"))
        for m in mism:
            print("  " + m)
        return 3 if mism else 0
    if "--count" not in sys.argv:
        sys.stderr.write("usage: --list <units.tsv> | --count <table> [--second <table>] [--out-dir <dir>]\n")
        return 2
    out_dir = sys.argv[sys.argv.index("--out-dir") + 1] if "--out-dir" in sys.argv else SA
    os.makedirs(out_dir, exist_ok=True)
    by_id = {u["unit"]: u for u in units}
    tags, bad = read_table(sys.argv[sys.argv.index("--count") + 1], by_id)
    bad += ["untagged: %s" % u for u in sorted(by_id) if u not in tags]
    if bad:
        for b in bad:
            sys.stderr.write("UNIT TABLE INVALID: " + b + "\n")
        return 2
    table = [{**{c: u[c] for c in ("unit", "file", "kind", "name", "first_line", "last_line")},
              "tag": tags[u["unit"]]["tag"], "charters": tags[u["unit"]]["charters"],
              "reason": tags[u["unit"]]["reason"], **{k: u[k] for k in KINDS}} for u in units]
    write_csv(os.path.join(out_dir, "unit_tag_table.csv"), table,
              ["unit", "file", "kind", "name", "first_line", "last_line", "tag", "charters", "reason"] + list(KINDS))
    groups = {}
    for r in table:
        for gk, g in (("tag", r["tag"]), ("file+tag", r["file"] + " / " + r["tag"])):
            t = groups.setdefault((gk, g), {"units": 0, **{k: 0 for k in KINDS}})
            t["units"] += 1
            for k in KINDS:
                t[k] += r[k]
    write_csv(os.path.join(out_dir, "unit_counts.csv"),
              [{"group_kind": gk, "group": g, **v} for (gk, g), v in sorted(groups.items())],
              ["group_kind", "group", "units"] + list(KINDS))
    for gk in ("tag", "file+tag"):
        for k in ("units",) + KINDS:
            s = sum(v[k] for (g0, _), v in groups.items() if g0 == gk)
            want = len(units) if k == "units" else sum(int(r[k]) for r in mixed.values())
            if s != want:
                mism.append("%s sum of %s is %d, the mixed files have %d" % (gk, k, s, want))
    checks = []
    for p in sorted(mixed):
        declared = set(mixed[p]["charters"].split(","))
        found = set()
        for r in table:
            if r["file"] == p:
                found.update(r["charters"].split(",") if r["tag"] == "mixed" else [r["tag"]])
        checks.append({"file": p, "tag_table_charters": ",".join(sorted(declared)), "unit_tags": ",".join(sorted(found)),
                       "agrees": "yes" if declared == found else "no",
                       "only_in_tag_table": ",".join(sorted(declared - found)),
                       "only_in_units": ",".join(sorted(found - declared))})
    write_csv(os.path.join(out_dir, "unit_file_check.csv"), checks,
              ["file", "tag_table_charters", "unit_tags", "agrees", "only_in_tag_table", "only_in_units"])
    print("unit tag table: %d units in %d files" % (len(units), len(mixed)))
    for (gk, g), v in sorted(groups.items()):
        if gk == "tag":
            print("  tag %s: units %d rows %d (functions %d literals %d branches %d fields %d decls %d crosslayer %d)"
                  % (g, v["units"], sum(v[k] for k in KINDS), v["functions"], v["literals"], v["branches"],
                     v["fields"], v["decls"], v["crosslayer"]))
    print("  files whose units' tags equal the tag table's charters: %d of %d"
          % (sum(1 for c in checks if c["agrees"] == "yes"), len(checks)))
    print("reconciliation: " + ("ok" if not mism else "MISMATCH"))
    for m in mism:
        print("  " + m)
    if "--second" in sys.argv:
        second, bad2 = read_table(sys.argv[sys.argv.index("--second") + 1], by_id)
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
        write_csv(os.path.join(out_dir, "unit_second_agreement.csv"), out,
                  ["unit", "first_tag", "first_charters", "second_tag", "second_charters", "agrees"])
        lo, hi = wilson(k, len(second))
        print("second tagger: units %d agreements %d (95%% Wilson %.3f to %.3f)" % (len(second), k, lo, hi))
    return 3 if mism else 0


if __name__ == "__main__":
    sys.exit(main())
