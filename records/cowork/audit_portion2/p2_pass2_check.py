#!/usr/bin/env python3
"""The form check of the audit's second pass (P8, the catalogue) over the second portion (L2), one run at a time.

Written 2026-12-17 by the Cowork side from the first portion's `records/cowork/audit_pass2/pass2_check.py` (which
ran and was verified), changed for a pass written in runs. Run 1 (`--run 1`) is the sweep: every catalogue type
classed, the mechanical ones run by script over all 2,643 rows. Each later run (`--run N --batches B[,B]`) reviews
the rows of its batches against the REVIEW types. It checks the FORM of a run's tables against the catalogue, the
row list, the blind pass's verdicts (`tools/audit/specaudit/portion2/batch1/` to `batch8/verdicts.csv`) and
findings (those and `batch9/findings.csv`), and the tree at <commit>; never the judgment in them. It decides nothing.

Run, from anywhere:
    python3 -I p2_pass2_check.py --repo <repository folder> --commit <commit> --run <1 to 9> [--batches 1,2] --out <folder>

Read from the git objects of <commit>: `DEFECT_TYPES.md` (the catalogue rows, `| DT-<n> |` at a line's start), the
blind pass's tables, and every source file a table names. Read from disk, in the output folder: for run 1,
catalog.csv, hits.csv, patterns.csv, remainder.csv, disagreements.csv; for a later run, catalog.csv, hits.csv,
disagreements.csv (UTF-8, comma-separated, one header line each, as the dispatch gives). A hit is H-<run>-<n>.
In run 1 every catalogue type has a line (MECHANICAL, REVIEW or NOT-APPLICABLE; a REVIEW line checks no row there);
in a later run only the REVIEW types have lines: every type that run 1's frozen catalog.csv classes REVIEW, each
checking every row of the run's batches; a later run's hit may also carry a type run 1 classed MECHANICAL (an
instance the sweep missed), with no catalogue line for it (these rules added 2026-12-18, after run 1).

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
BLIND = "tools/audit/specaudit/portion2/batch%d/%s.csv"
RUN1_CATALOG = "tools/audit/specaudit/pass2_portion2/run1/catalog.csv"

HEADERS = {
    "catalog.csv": ["dt", "kind", "rows_checked", "hits", "script", "reason"],
    "hits.csv": ["hit", "dt", "address", "where", "text", "covered_by", "arm", "proposed_class"],
    "patterns.csv": ["pattern", "dt", "regex", "tree_hits", "scope_hits", "remainder"],
    "remainder.csv": ["pattern", "where", "disposition"],
    "disagreements.csv": ["address", "pass1_verdict", "pass2_verdict", "dt", "hit"],
}
KINDS = {"MECHANICAL", "REVIEW", "NOT-APPLICABLE"}
ARMS = {"live", "legacy-only", "unreached", "none"}
CLASSES = {"1", "2", "3", "4", "5", "6", "7", "NOT-ADJUDICABLE", "APPARATUS"}
FAMILY_WORDS = {
    "code": {"SURVIVES"},
    "constant": {"ESTABLISHED", "UNFIT", "DEAD"},  # never UNCLEAR (the ruling of 2026-12-16, 20:39)
    "derived": {"PUBLISHED", "SILOED", "TRAPPED", "DUPLICATED", "UNCLEAR"},
    "premise": {"FACT", "THEORY", "RULED", "ASSUMPTION"},
}
RETIRES = re.compile(r"^RETIRES\(R([1-9]|10)\)$")
PLACE = re.compile(r"^((?:src|tools)/[^:;\s]+):(\d+)$")
FREF = re.compile(r"^F-[1-9]-\d+$")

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
    ap.add_argument("--run", required=True, type=int, choices=range(1, 10))
    ap.add_argument("--batches", default="")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    try:
        batches = sorted({int(x) for x in a.batches.split(",") if x.strip()})
    except ValueError:
        sys.stderr.write("--batches is a comma-separated list of 1 to 8\n")
        sys.exit(2)
    if (a.run == 1) != (not batches) or any(not 1 <= b <= 8 for b in batches):
        sys.stderr.write("run 1 takes no --batches; a later run takes one or more of 1 to 8\n")
        sys.exit(2)
    names = list(HEADERS) if a.run == 1 else ["catalog.csv", "hits.csv", "disagreements.csv"]
    for name in os.listdir(a.out) if os.path.isdir(a.out) else []:
        if name not in names:
            problem(name, "-", f"run {a.run} writes only {', '.join(names)}")
    for name in names:
        if not os.path.isfile(os.path.join(a.out, name)):
            sys.stderr.write(f"missing table {name} in {a.out}\n")
            sys.exit(2)

    dts = sorted({int(m.group(1)) for m in re.finditer(rb"^\| DT-(\d+) \|", git(a.repo, "show", f"{a.commit}:{CATALOG}"), re.M)})
    if not dts:
        sys.stderr.write("no catalogue rows found\n")
        sys.exit(2)
    dt_names = {f"DT-{n}" for n in dts}
    verdict = {}
    family = {}
    batch_of = {}
    for b in range(1, 9):
        for r in csv.DictReader(io.StringIO(git(a.repo, "show", f"{a.commit}:{BLIND % (b, 'verdicts')}").decode("utf-8"))):
            verdict[r["address"]] = r["verdict"]
            family[r["address"]] = r["family"]
            batch_of[r["address"]] = b
    finding_ids = set()
    for b in range(1, 10):
        for r in csv.DictReader(io.StringIO(git(a.repo, "show", f"{a.commit}:{BLIND % (b, 'findings')}").decode("utf-8"))):
            finding_ids.add(r["finding"])
    mine = set(verdict) if a.run == 1 else {ad for ad, b in batch_of.items() if b in batches}
    n_rows = len(mine)

    # catalog.csv
    catalog = {}
    checked_of = {}
    run1_mech = set()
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
        if a.run > 1 and r["kind"] != "REVIEW":
            problem("catalog.csv", i, "a later run writes REVIEW lines only")
        if a.run == 1 and r["kind"] == "REVIEW" and checked not in (0, None):
            problem("catalog.csv", i, "run 1 checks no row for a REVIEW type (the batch runs do)")
        if a.run == 1 and r["kind"] == "MECHANICAL" and checked not in (n_rows, None):
            problem("catalog.csv", i, f"a MECHANICAL line checks all {n_rows} rows")
        catalog[dt] = (r["kind"], hits)
        checked_of[dt] = checked
        if checked is not None:
            max_checked = max(max_checked, checked)
    if a.run == 1:
        for dt in sorted(dt_names - set(catalog), key=lambda s: int(s[3:])):
            problem("catalog.csv", "-", f"{dt} has no row")
    else:
        # A later run reviews every row of its batches against every type run 1 classed REVIEW (added 2026-12-18).
        run1 = csv.DictReader(io.StringIO(git(a.repo, "show", f"{a.commit}:{RUN1_CATALOG}").decode("utf-8")))
        run1 = list(run1)
        review = {r["dt"] for r in run1 if r["kind"] == "REVIEW"}
        run1_mech = {r["dt"] for r in run1 if r["kind"] == "MECHANICAL"}
        for dt in sorted(review - set(catalog), key=lambda s: int(s[3:])):
            problem("catalog.csv", "-", f"{dt} is REVIEW in run 1's catalogue and has no line")
        for dt in sorted(set(catalog) - review, key=lambda s: int(s[3:])):
            problem("catalog.csv", "-", f"{dt} is not REVIEW in run 1's catalogue")
        for dt in sorted(set(catalog) & review, key=lambda s: int(s[3:])):
            if checked_of.get(dt) != n_rows:
                problem("catalog.csv", "-", f"{dt} checks {checked_of.get(dt)} rows; a batch run checks all {n_rows}")

    # hits.csv
    hit_rows = {}
    per_dt = {}
    new = 0
    expect = 1
    for i, r in read_table(a.out, "hits.csv"):
        if r["hit"] != f"H-{a.run}-{expect}":
            problem("hits.csv", i, f"hit '{r['hit']}' is not H-{a.run}-{expect} (numbered from H-{a.run}-1 in order)")
        expect += 1
        dt = r["dt"]
        if dt not in catalog and dt not in run1_mech:
            problem("hits.csv", i, f"dt '{dt}' has no catalogue line" + ("" if a.run == 1 else " and is not MECHANICAL in run 1's catalogue"))
        elif dt in catalog and catalog[dt][0] == "NOT-APPLICABLE":
            problem("hits.csv", i, f"{dt} is NOT-APPLICABLE in catalog.csv")
        per_dt[dt] = per_dt.get(dt, 0) + 1
        if r["address"] != "-" and r["address"] not in mine:
            problem("hits.csv", i, f"address '{r['address']}' is not a row of this run")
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
                if not FREF.match(part) or part not in finding_ids:
                    problem("hits.csv", i, f"covered_by '{part}' is neither NEW nor a finding of the blind pass")
            if r["proposed_class"] != "-":
                problem("hits.csv", i, "a covered hit's proposed_class is '-'")
        hit_rows[r["hit"]] = r
    for dt, (kind, hits) in catalog.items():
        if hits is not None and per_dt.get(dt, 0) != hits:
            problem("catalog.csv", "-", f"{dt} says {hits} hits; hits.csv has {per_dt.get(dt, 0)}")

    # patterns.csv and remainder.csv (run 1 only)
    patterns = {}
    listed = {}
    pattern_rows = read_table(a.out, "patterns.csv") if a.run == 1 else []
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
    for i, r in (read_table(a.out, "remainder.csv") if a.run == 1 else []):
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
        if ad not in mine:
            problem("disagreements.csv", i, f"address '{ad}' is not a row of this run")
            continue
        if ad in seen:
            problem("disagreements.csv", i, f"{ad} appears twice")
        seen.add(ad)
        if r["pass1_verdict"] != verdict[ad]:
            problem("disagreements.csv", i, f"pass1_verdict '{r['pass1_verdict']}' is not the blind pass's '{verdict[ad]}'")
        words = FAMILY_WORDS.get(family[ad], set())
        pv = r["pass2_verdict"]
        if not (pv in words or (family[ad] == "code" and RETIRES.match(pv))):
            problem("disagreements.csv", i, f"pass2_verdict '{pv}' is not a word of the {family[ad]} family")
        if pv == verdict[ad]:
            problem("disagreements.csv", i, "pass2_verdict equals the blind pass's verdict")
        h = hit_rows.get(r["hit"])
        if h is None:
            problem("disagreements.csv", i, f"hit '{r['hit']}' is not in hits.csv")
        elif h["dt"] != r["dt"] or h["address"] != ad:
            problem("disagreements.csv", i, f"{r['hit']} is not a hit of {r['dt']} on this row")

    for p in problems:
        print(p)
    print(f"p2 pass2 run {a.run}: catalogue {len(catalog)} of {len(dt_names)}, rows {max_checked} of {n_rows}, hits {len(hit_rows)} "
          f"(new {new}), patterns {len(patterns)}, remainder {sum(listed.values())}, disagreements {n_dis}, "
          f"problems {len(problems)}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
