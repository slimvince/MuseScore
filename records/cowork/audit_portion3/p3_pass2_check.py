#!/usr/bin/env python3
"""The form check of the audit's second pass (P8, the catalogue) over the third portion (L3), one piece at a time.

Written 2026-12-19 by the Cowork side from the second portion's `records/cowork/audit_portion2/p2_pass2_check.py`
(which ran on nine runs and was verified), changed for a pass written as seven parallel pieces in one run. The
catalogue's classing is fixed here (CLASSES_OF below), not by a run: the sweep piece (`--piece sweep`) runs the
MECHANICAL types by script over all 1,179 rows; each batch piece (`--piece N`, N = 1 to 6) reviews its batch's rows
against the REVIEW types. `--piece all` checks nothing new: it reads the seven folders and prints, as NOTE lines, every
batch hit whose type and places equal a sweep hit's (a repeat for the adjudication) and every row two pieces both give
a disagreement, and one total line: hits, distinct rows with a disagreement, and among them the rows whose only
disagreements rest on hits whose text begins `ruling 2026-12-19 09:22 item 2:` (ruling-driven, not errors). It checks the
FORM of a piece's tables against the catalogue, the row list, the blind pass's verdicts and findings
(`tools/audit/specaudit/portion3/batch1/` to `batch7/`), and the tree at <commit>; never the judgment in them.

Run, from anywhere:
    python3 -I p3_pass2_check.py --repo <repository folder> --commit <commit> --piece <sweep|1..6|all> --out <folder>

For `all`, --out is the parent folder holding sweep/ and batch1/ to batch6/. Read from the git objects of <commit>:
`DEFECT_TYPES.md`, the row list, the blind pass's tables, and every source file a table names. Read from disk, in the
output folder: for the sweep, catalog.csv, hits.csv, patterns.csv, remainder.csv, disagreements.csv; for a batch,
catalog.csv, hits.csv, disagreements.csv. A hit is H-S-<n> (sweep) or H-<N>-<n> (batch N).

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
BLIND = "tools/audit/specaudit/portion3/batch%d/%s.csv"
ROWS = "tools/audit/specaudit/portion3_rows.csv"
MECH = {3, 4, 5, 12, 16, 26, 27}
REVIEW = {1, 2, 6, 8, 9, 10, 17, 19, 21, 22, 23, 28, 29, 30, 31}
NA = {7, 11, 13, 14, 15, 18, 20, 24, 25}
CLASSES_OF = {**{f"DT-{n}": "MECHANICAL" for n in MECH}, **{f"DT-{n}": "REVIEW" for n in REVIEW},
              **{f"DT-{n}": "NOT-APPLICABLE" for n in NA}}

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
FREF = re.compile(r"^F-[1-7]-\d+$")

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


def load(repo, commit):
    """The blind pass's verdicts (batches 1 to 6) and findings (1 to 7), and the catalogue's rows."""
    dts = {f"DT-{m.group(1).decode()}" for m in re.finditer(rb"^\| DT-(\d+) \|", git(repo, "show", f"{commit}:{CATALOG}"), re.M)}
    if dts != set(CLASSES_OF):
        sys.stderr.write(f"the catalogue's rows {sorted(dts)} are not the classed DT-1 to DT-31\n")
        sys.exit(2)
    verdict, family, batch_of = {}, {}, {}
    for b in range(1, 7):
        for r in csv.DictReader(io.StringIO(git(repo, "show", f"{commit}:{BLIND % (b, 'verdicts')}").decode("utf-8"))):
            verdict[r["address"]] = r["verdict"]
            family[r["address"]] = r["family"]
            batch_of[r["address"]] = b
    finding_ids = set()
    for b in range(1, 8):
        for r in csv.DictReader(io.StringIO(git(repo, "show", f"{commit}:{BLIND % (b, 'findings')}").decode("utf-8"))):
            finding_ids.add(r["finding"])
    if len(verdict) != 1179:
        sys.stderr.write(f"the blind pass's verdicts hold {len(verdict)} rows, not 1179\n")
        sys.exit(2)
    return verdict, family, batch_of, finding_ids


def read_hits_only(folder, name="hits.csv"):
    path = os.path.join(folder, name)
    try:
        with open(path, encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    except (OSError, UnicodeDecodeError) as e:
        sys.stderr.write(f"cannot read {path}: {e}\n")
        sys.exit(2)


def check_all(a):
    """Repeats between the batch pieces and the sweep, as NOTE lines; no problem is raised."""
    sweep = read_hits_only(os.path.join(a.out, "sweep"))
    key = {}
    for r in sweep:
        key.setdefault((r["dt"], frozenset(r["where"].split(";"))), r["hit"])
    notes, total, new, dis = [], len(sweep), sum(r["covered_by"] == "NEW" for r in sweep), 0
    for b in range(1, 7):
        folder = os.path.join(a.out, f"batch{b}")
        hs = read_hits_only(folder)
        total += len(hs)
        new += sum(r["covered_by"] == "NEW" for r in hs)
        for r in hs:
            k = (r["dt"], frozenset(r["where"].split(";")))
            if r["where"] != "-" and k in key:
                notes.append(f"NOTE {r['hit']} repeats {key[k]} ({r['dt']}, {r['where']})")
    words, ruled = {}, {}
    for name in ["sweep"] + [f"batch{b}" for b in range(1, 7)]:
        texts = {h["hit"]: h["text"] for h in read_hits_only(os.path.join(a.out, name))}
        for r in read_hits_only(os.path.join(a.out, name), "disagreements.csv"):
            words.setdefault(r["address"], []).append((name, r["pass2_verdict"]))
            ok = texts.get(r["hit"], "").startswith("ruling 2026-12-19 09:22 item 2:")
            ruled[r["address"]] = ruled.get(r["address"], True) and ok
    for ad, ws in sorted(words.items()):
        if len(ws) > 1:
            notes.append(f"NOTE {ad} has disagreements in two pieces: " + "; ".join(f"{n} {w}" for n, w in ws))
    dis = len(words)
    for n in notes:
        print(n)
    print(f"p3 pass2 all: hits {total} (new {new}), notes {len(notes)}, disagreements on {dis} of 1179 rows, of which ruling-driven {sum(ruled.values())}")
    sys.exit(0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--commit", required=True)
    ap.add_argument("--piece", required=True, choices=["sweep", "all"] + [str(n) for n in range(1, 7)])
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    if a.piece == "all":
        check_all(a)
    sweep = a.piece == "sweep"
    tag = "S" if sweep else a.piece
    names = list(HEADERS) if sweep else ["catalog.csv", "hits.csv", "disagreements.csv"]
    for name in os.listdir(a.out) if os.path.isdir(a.out) else []:
        if name not in names:
            problem(name, "-", f"the {'sweep' if sweep else 'batch'} piece writes only {', '.join(names)}")
    for name in names:
        if not os.path.isfile(os.path.join(a.out, name)):
            sys.stderr.write(f"missing table {name} in {a.out}\n")
            sys.exit(2)
    verdict, family, batch_of, finding_ids = load(a.repo, a.commit)
    mine = set(verdict) if sweep else {ad for ad, b in batch_of.items() if b == int(a.piece)}
    n_rows = len(mine)
    want = {dt for dt, k in CLASSES_OF.items() if k == ("MECHANICAL" if sweep else "REVIEW")}
    mech = {dt for dt, k in CLASSES_OF.items() if k == "MECHANICAL"}

    # catalog.csv: one line for each type of the piece's kind, each checking every row of the piece
    catalog = {}
    for i, r in read_table(a.out, "catalog.csv"):
        dt = r["dt"]
        if dt not in CLASSES_OF:
            problem("catalog.csv", i, f"dt '{dt}' is not a catalogue row")
            continue
        if dt in catalog:
            problem("catalog.csv", i, f"{dt} appears twice")
            continue
        if dt not in want:
            problem("catalog.csv", i, f"{dt} is {CLASSES_OF[dt]}, not a type of this piece")
        if r["kind"] != CLASSES_OF[dt]:
            problem("catalog.csv", i, f"kind '{r['kind']}' is not {CLASSES_OF[dt]}")
        checked = as_int("catalog.csv", i, "rows_checked", r["rows_checked"], 0, n_rows)
        hits = as_int("catalog.csv", i, "hits", r["hits"], 0)
        if checked is not None and checked != n_rows:
            problem("catalog.csv", i, f"{dt} checks {checked} rows; this piece checks all {n_rows}")
        if not r["reason"].strip():
            problem("catalog.csv", i, "reason is empty")
        if sweep and not r["script"].startswith("tools/audit/specaudit/"):
            problem("catalog.csv", i, "a MECHANICAL line names its script under tools/audit/specaudit/")
        if not sweep and r["script"] != "-":
            problem("catalog.csv", i, "script is '-' in a batch piece")
        catalog[dt] = hits
    for dt in sorted(want - set(catalog), key=lambda s: int(s[3:])):
        problem("catalog.csv", "-", f"{dt} has no line")

    # hits.csv
    hit_rows, per_dt, new, expect = {}, {}, 0, 1
    for i, r in read_table(a.out, "hits.csv"):
        if r["hit"] != f"H-{tag}-{expect}":
            problem("hits.csv", i, f"hit '{r['hit']}' is not H-{tag}-{expect} (numbered from H-{tag}-1 in order)")
        expect += 1
        dt = r["dt"]
        if dt not in CLASSES_OF:
            problem("hits.csv", i, f"dt '{dt}' is not a catalogue row")
        elif sweep and dt not in mech:
            problem("hits.csv", i, f"{dt} is not MECHANICAL; the sweep writes MECHANICAL hits only")
        elif not sweep and CLASSES_OF[dt] == "NOT-APPLICABLE":
            problem("hits.csv", i, f"{dt} is NOT-APPLICABLE")
        per_dt[dt] = per_dt.get(dt, 0) + 1
        if r["address"] != "-" and r["address"] not in mine:
            problem("hits.csv", i, f"address '{r['address']}' is not a row of this piece")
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
    for dt, hits in catalog.items():
        if hits is not None and per_dt.get(dt, 0) != hits:
            problem("catalog.csv", "-", f"{dt} says {hits} hits; hits.csv has {per_dt.get(dt, 0)}")

    # patterns.csv and remainder.csv (the sweep only)
    patterns, listed = {}, {}
    pattern_rows = read_table(a.out, "patterns.csv") if sweep else []
    for i, r in pattern_rows:
        p = r["pattern"]
        if not re.fullmatch(r"P-\d+", p):
            problem("patterns.csv", i, f"pattern '{p}' is not P-<n>")
        if p in patterns:
            problem("patterns.csv", i, f"{p} appears twice")
        if r["dt"] not in mech:
            problem("patterns.csv", i, f"dt '{r['dt']}' is not a MECHANICAL type")
        try:
            re.compile(r["regex"])
        except re.error as e:
            problem("patterns.csv", i, f"regex does not compile: {e}")
        t = as_int("patterns.csv", i, "tree_hits", r["tree_hits"])
        sc = as_int("patterns.csv", i, "scope_hits", r["scope_hits"])
        m = as_int("patterns.csv", i, "remainder", r["remainder"])
        if None not in (t, sc, m) and t - sc != m:
            problem("patterns.csv", i, f"tree_hits {t} less scope_hits {sc} is not remainder {m}")
        patterns[p] = m
    for i, r in (read_table(a.out, "remainder.csv") if sweep else []):
        if r["pattern"] not in patterns:
            problem("remainder.csv", i, f"pattern '{r['pattern']}' is not in patterns.csv")
        listed[r["pattern"]] = listed.get(r["pattern"], 0) + 1
        check_places("remainder.csv", i, "where", r["where"], a.repo, a.commit, allow_dash=False)
        if not r["disposition"].strip():
            problem("remainder.csv", i, "disposition is empty")
    for p, m in patterns.items():
        if m is not None and listed.get(p, 0) != m:
            problem("remainder.csv", "-", f"{p}: patterns.csv says remainder {m}; remainder.csv lists {listed.get(p, 0)}")
    if sweep:
        for dt in sorted(mech - {r["dt"] for _, r in pattern_rows}, key=lambda s: int(s[3:])):
            problem("patterns.csv", "-", f"{dt} is MECHANICAL but has no pattern")

    # disagreements.csv
    n_dis, seen = 0, set()
    for i, r in read_table(a.out, "disagreements.csv"):
        n_dis += 1
        ad = r["address"]
        if ad not in mine:
            problem("disagreements.csv", i, f"address '{ad}' is not a row of this piece")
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
    print(f"p3 pass2 {'sweep' if sweep else 'batch ' + a.piece}: catalogue {len(catalog)} of {len(want)}, rows {n_rows}, "
          f"hits {len(hit_rows)} (new {new}), patterns {len(patterns)}, remainder {sum(listed.values())}, "
          f"disagreements {n_dis}, problems {len(problems)}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
