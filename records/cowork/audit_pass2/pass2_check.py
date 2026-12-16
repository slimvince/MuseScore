#!/usr/bin/env python3
"""The form check of the audit's second pass (P8, the catalogue sweep) over the first portion.

Written 2026-12-16 by the Cowork side for the second pass's dispatch. It checks the FORM of the pass's five
output tables against the catalogue, the portion's row list, the rewrite's verdicts and findings, and the tree at
<commit>; it never checks the judgment in them. It decides nothing.

Run, from anywhere:
    python3 -I pass2_check.py --repo <repository folder> --commit <commit> --out <output folder>

Read from the git objects of <commit>: `DEFECT_TYPES.md` (the catalogue rows, `| DT-<n> |` at a line's start),
`tools/audit/specaudit/rewrite1_portion1/verdicts.csv` (the 293 rows and their verdicts) and every source file a
table names. Read from disk, in the output folder: catalog.csv, hits.csv, patterns.csv, remainder.csv,
disagreements.csv (UTF-8, comma-separated, one header line each, as the dispatch gives).

EXIT STATUS: 0 when no problem is printed; 1 when any is; 2 on a usage error, an unreadable input or a failing git
command. Each problem is printed on its own line as `PROBLEM <table>:<line> <what>`, then one count line.
"""
import argparse
import csv
import io
import os
import re
import subprocess
import sys

CATALOG = "DEFECT_TYPES.md"
VERDICTS = "tools/audit/specaudit/rewrite1_portion1/verdicts.csv"
N_FINDINGS = 79

HEADERS = {
    "catalog.csv": ["dt", "kind", "rows_checked", "hits", "script", "reason"],
    "hits.csv": ["hit", "dt", "address", "where", "text", "covered_by", "arm", "proposed_class"],
    "patterns.csv": ["pattern", "dt", "regex", "tree_hits", "scope_hits", "remainder"],
    "remainder.csv": ["pattern", "where", "disposition"],
    "disagreements.csv": ["address", "rewrite_verdict", "pass2_verdict", "dt", "hit"],
}
KINDS = {"MECHANICAL", "REVIEW", "NOT-APPLICABLE"}
ARMS = {"live", "legacy-only", "unreached", "none"}
CLASSES = {"1", "2", "3", "4", "5", "6", "7", "NOT-ADJUDICABLE", "APPARATUS"}
FAMILY_WORDS = {
    "code": {"SURVIVES"},
    "constant": {"ESTABLISHED", "UNFIT", "DEAD", "UNCLEAR"},
    "derived": {"PUBLISHED", "SILOED", "TRAPPED", "DUPLICATED", "UNCLEAR"},
    "premise": {"FACT", "THEORY", "RULED", "ASSUMPTION"},
}
RETIRES = re.compile(r"^RETIRES\(R([1-9]|10)\)$")
PLACE = re.compile(r"^((?:src|tools)/[^:;\s]+):(\d+)$")
FREF = re.compile(r"^F-(\d+)$")

problems = []


def problem(table, line, what):
    problems.append(f"PROBLEM {table}:{line} {what}")


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True)
    if r.returncode != 0:
        sys.stderr.write(f"git {' '.join(args)} failed: {r.stderr.decode(errors='replace')}\n")
        sys.exit(2)
    return r.stdout


line_counts = {}


def lines_at(repo, commit, path):
    if path not in line_counts:
        r = subprocess.run(["git", "-C", repo, "cat-file", "-e", f"{commit}:{path}"], capture_output=True)
        if r.returncode != 0:
            line_counts[path] = None
        else:
            line_counts[path] = git(repo, "show", f"{commit}:{path}").count(b"\n") + 1
    return line_counts[path]


def read_table(out, name):
    path = os.path.join(out, name)
    try:
        with open(path, encoding="utf-8", newline="") as f:
            rows = list(csv.reader(f))
    except (OSError, UnicodeDecodeError) as e:
        sys.stderr.write(f"cannot read {path}: {e}\n")
        sys.exit(2)
    if not rows or rows[0] != HEADERS[name]:
        problem(name, 1, f"header is not {','.join(HEADERS[name])}")
        return []
    body = []
    for i, r in enumerate(rows[1:], start=2):
        if len(r) != len(HEADERS[name]):
            problem(name, i, f"has {len(r)} fields, not {len(HEADERS[name])}")
            continue
        body.append((i, dict(zip(HEADERS[name], r))))
    return body


def as_int(table, line, field, value, lo=0, hi=None):
    if not re.fullmatch(r"\d+", value or ""):
        problem(table, line, f"{field} '{value}' is not a whole number")
        return None
    v = int(value)
    if v < lo or (hi is not None and v > hi):
        problem(table, line, f"{field} {v} is outside {lo} to {hi}")
    return v


def check_places(table, line, field, value, repo, commit, allow_dash):
    if value == "-" and allow_dash:
        return True
    ok = True
    for part in value.split(";"):
        m = PLACE.match(part)
        if not m:
            problem(table, line, f"{field} '{part}' is not <path>:<line> under src/ or tools/")
            ok = False
            continue
        n = lines_at(repo, commit, m.group(1))
        if n is None:
            problem(table, line, f"{field} {m.group(1)} is not a file at the commit")
            ok = False
        elif not 1 <= int(m.group(2)) <= n:
            problem(table, line, f"{field} line {m.group(2)} is outside {m.group(1)} (1 to {n})")
            ok = False
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--commit", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    for name in HEADERS:
        if not os.path.isfile(os.path.join(a.out, name)):
            sys.stderr.write(f"missing table {name} in {a.out}\n")
            sys.exit(2)

    dts = sorted({int(m.group(1)) for m in re.finditer(rb"^\| DT-(\d+) \|", git(a.repo, "show", f"{a.commit}:{CATALOG}"), re.M)})
    if not dts:
        sys.stderr.write("no catalogue rows found\n")
        sys.exit(2)
    dt_names = {f"DT-{n}" for n in dts}
    vtext = git(a.repo, "show", f"{a.commit}:{VERDICTS}").decode("utf-8")
    verdict = {}
    family = {}
    for r in csv.DictReader(io.StringIO(vtext)):
        verdict[r["address"]] = r["verdict"]
        family[r["address"]] = r["family"]
    n_rows = len(verdict)

    # catalog.csv
    catalog = {}
    max_checked = 0
    for i, r in read_table(a.out, "catalog.csv"):
        dt = r["dt"]
        if dt not in dt_names:
            problem("catalog.csv", i, f"dt '{dt}' is not a catalogue row")
            continue
        if dt in catalog:
            problem("catalog.csv", i, f"{dt} appears twice")
            continue
        if r["kind"] not in KINDS:
            problem("catalog.csv", i, f"kind '{r['kind']}' is not one of {sorted(KINDS)}")
        checked = as_int("catalog.csv", i, "rows_checked", r["rows_checked"], 0, n_rows)
        hits = as_int("catalog.csv", i, "hits", r["hits"], 0)
        if not r["reason"].strip():
            problem("catalog.csv", i, "reason is empty")
        if r["kind"] == "NOT-APPLICABLE":
            if checked not in (0, None) or hits not in (0, None):
                problem("catalog.csv", i, "a NOT-APPLICABLE row checks no row and has no hit")
        if r["kind"] == "MECHANICAL":
            if not r["script"].startswith("tools/audit/specaudit/"):
                problem("catalog.csv", i, "a MECHANICAL row names its script under tools/audit/specaudit/")
        elif r["script"] != "-":
            problem("catalog.csv", i, "script is '-' unless the row is MECHANICAL")
        catalog[dt] = (r["kind"], hits)
        if checked is not None:
            max_checked = max(max_checked, checked)
    for dt in sorted(dt_names - set(catalog), key=lambda s: int(s[3:])):
        problem("catalog.csv", "-", f"{dt} has no row")

    # hits.csv
    hit_rows = {}
    per_dt = {}
    new = 0
    expect = 1
    for i, r in read_table(a.out, "hits.csv"):
        if r["hit"] != f"H-{expect}":
            problem("hits.csv", i, f"hit '{r['hit']}' is not H-{expect} (numbered from H-1 in order)")
        expect += 1
        dt = r["dt"]
        if dt not in catalog:
            problem("hits.csv", i, f"dt '{dt}' has no catalogue line")
        elif catalog[dt][0] == "NOT-APPLICABLE":
            problem("hits.csv", i, f"{dt} is NOT-APPLICABLE in catalog.csv")
        per_dt[dt] = per_dt.get(dt, 0) + 1
        if r["address"] != "-" and r["address"] not in verdict:
            problem("hits.csv", i, f"address '{r['address']}' is not a row of the portion")
        check_places("hits.csv", i, "where", r["where"], a.repo, a.commit, allow_dash=True)
        if r["address"] == "-" and r["where"] == "-":
            problem("hits.csv", i, "names neither a row nor a place")
        if not r["text"].strip():
            problem("hits.csv", i, "text is empty")
        if r["arm"] not in ARMS:
            problem("hits.csv", i, f"arm '{r['arm']}' is not one of {sorted(ARMS)}")
        cb = r["covered_by"]
        if cb == "NEW":
            new += 1
            if r["proposed_class"] not in CLASSES:
                problem("hits.csv", i, f"a NEW hit's proposed_class '{r['proposed_class']}' is not one of {sorted(CLASSES)}")
        else:
            for part in cb.split(";"):
                m = FREF.match(part)
                if not m or not 1 <= int(m.group(1)) <= N_FINDINGS:
                    problem("hits.csv", i, f"covered_by '{part}' is neither NEW nor F-1 to F-{N_FINDINGS}")
            if r["proposed_class"] != "-":
                problem("hits.csv", i, "a covered hit's proposed_class is '-'")
        hit_rows[r["hit"]] = r
    for dt, (kind, hits) in catalog.items():
        if hits is not None and per_dt.get(dt, 0) != hits:
            problem("catalog.csv", "-", f"{dt} says {hits} hits; hits.csv has {per_dt.get(dt, 0)}")

    # patterns.csv and remainder.csv
    patterns = {}
    pattern_rows = read_table(a.out, "patterns.csv")
    for i, r in pattern_rows:
        p = r["pattern"]
        if not re.fullmatch(r"P-\d+", p):
            problem("patterns.csv", i, f"pattern '{p}' is not P-<n>")
        if p in patterns:
            problem("patterns.csv", i, f"{p} appears twice")
        if r["dt"] not in catalog or catalog[r["dt"]][0] != "MECHANICAL":
            problem("patterns.csv", i, f"dt '{r['dt']}' is not a MECHANICAL catalogue line")
        try:
            re.compile(r["regex"])
        except re.error as e:
            problem("patterns.csv", i, f"regex does not compile: {e}")
        t = as_int("patterns.csv", i, "tree_hits", r["tree_hits"])
        s = as_int("patterns.csv", i, "scope_hits", r["scope_hits"])
        m = as_int("patterns.csv", i, "remainder", r["remainder"])
        if None not in (t, s, m) and t - s != m:
            problem("patterns.csv", i, f"tree_hits {t} less scope_hits {s} is not remainder {m}")
        patterns[p] = m
    listed = {}
    for i, r in read_table(a.out, "remainder.csv"):
        if r["pattern"] not in patterns:
            problem("remainder.csv", i, f"pattern '{r['pattern']}' is not in patterns.csv")
        listed[r["pattern"]] = listed.get(r["pattern"], 0) + 1
        check_places("remainder.csv", i, "where", r["where"], a.repo, a.commit, allow_dash=False)
        if not r["disposition"].strip():
            problem("remainder.csv", i, "disposition is empty")
    for p, m in patterns.items():
        if m is not None and listed.get(p, 0) != m:
            problem("remainder.csv", "-", f"{p}: patterns.csv says remainder {m}; remainder.csv lists {listed.get(p, 0)}")
    mech = {dt for dt, (k, _) in catalog.items() if k == "MECHANICAL"}
    with_pattern = {r["dt"] for _, r in pattern_rows}
    for dt in sorted(mech - with_pattern, key=lambda s: int(s[3:])):
        problem("patterns.csv", "-", f"{dt} is MECHANICAL but has no pattern")

    # disagreements.csv
    n_dis = 0
    seen = set()
    for i, r in read_table(a.out, "disagreements.csv"):
        n_dis += 1
        ad = r["address"]
        if ad not in verdict:
            problem("disagreements.csv", i, f"address '{ad}' is not a row of the portion")
            continue
        if ad in seen:
            problem("disagreements.csv", i, f"{ad} appears twice")
        seen.add(ad)
        if r["rewrite_verdict"] != verdict[ad]:
            problem("disagreements.csv", i, f"rewrite_verdict '{r['rewrite_verdict']}' is not the rewrite's '{verdict[ad]}'")
        words = FAMILY_WORDS.get(family[ad], set())
        pv = r["pass2_verdict"]
        if not (pv in words or (family[ad] == "code" and RETIRES.match(pv))):
            problem("disagreements.csv", i, f"pass2_verdict '{pv}' is not a word of the {family[ad]} family")
        if pv == verdict[ad]:
            problem("disagreements.csv", i, "pass2_verdict equals the rewrite's verdict")
        h = hit_rows.get(r["hit"])
        if h is None:
            problem("disagreements.csv", i, f"hit '{r['hit']}' is not in hits.csv")
        elif h["dt"] != r["dt"] or h["address"] != ad:
            problem("disagreements.csv", i, f"{r['hit']} is not a hit of {r['dt']} on this row")

    for p in problems:
        print(p)
    print(f"catalogue {len(catalog)} of {len(dt_names)}, rows {max_checked} of {n_rows}, hits {len(hit_rows)} "
          f"(new {new}), patterns {len(patterns)}, remainder {sum(listed.values())}, disagreements {n_dis}, "
          f"problems {len(problems)}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
