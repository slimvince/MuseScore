#!/usr/bin/env python3
"""The form check of the audit's second pass (P8, the catalogue) over its portions 4 to 7, one piece at a time.

Written 2026-12-20 by the Cowork side from the third portion's records/cowork/audit_portion3/p3_pass2_check.py (which
ran on seven parallel pieces and was verified), changed for four portions in one run and for the catch-up rows. The
catalogue's classing is fixed here (CLASSES_OF below):
  --piece sweep        the MECHANICAL types by script over the row list's 7,070 rows;
  --piece <batch>      a review batch of the row list (4.1 ... 7.18, the blind pass's batches): the REVIEW types over
                       its rows; a batch of portion 7 also reviews the instrument types DT-15, DT-24 and DT-25;
  --piece <p>.C1       a catch-up review batch (1.C1 ... 7.C1): the same REVIEW types over the catch-up batch's rows,
                       against the catch-up batch's blind verdicts (tools/audit/specaudit/bundle47_catchup/<p>.C1/);
  --piece all          reads every piece's folder and prints, as NOTE lines, every batch hit whose type and places
                       equal a sweep hit's and every row two pieces both give a disagreement, and one total line (a disagreement whose hit's text begins "P6 2026-12-20:" or "adjudication 2026-12-20:" is a
                       correction recorded before this pass, counted apart).
It checks the FORM of a piece's tables against the catalogue, the row lists, the blind verdicts and findings and the
tree at <commit>; never the judgment in them.

Run, from anywhere:
    python3 -I bundle47_pass2_check.py --repo <repository folder> --commit <commit> --piece <piece> --out <folder>

For `all`, --out is the parent folder holding sweep/ and one folder per batch. Read from the git objects of <commit>:
`DEFECT_TYPES.md`, the row list tools/audit/specaudit/bundle47_rows.csv, the catch-up row list
tools/audit/specaudit/bundle47_catchup_rows.csv, the blind tables (tools/audit/specaudit/bundle47/<batch>/ and, for a
catch-up piece, tools/audit/specaudit/bundle47_catchup/<p>.C1/), and every source file a table names. Read from disk,
in the output folder: for the sweep, catalog.csv, hits.csv, patterns.csv, remainder.csv, disagreements.csv; for a
batch, catalog.csv, hits.csv, disagreements.csv. A hit is H-S-<n> (sweep) or H-<batch>-<n> (H-6.4-3, H-5.C1-2).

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
ROWS = "tools/audit/specaudit/bundle47_rows.csv"
CROWS = "tools/audit/specaudit/bundle47_catchup_rows.csv"
BLIND = "tools/audit/specaudit/bundle47/%s/%s.csv"
CBLIND = "tools/audit/specaudit/bundle47_catchup/%s/%s.csv"
MECH = {3, 4, 5, 12, 16, 26, 27, 32}
REVIEW = {1, 2, 6, 8, 9, 10, 17, 19, 21, 22, 23, 28, 29, 30, 31}
INSTRUMENT = {15, 24, 25}          # REVIEW in the batches of portion 7 only
NA = {7, 11, 13, 14, 18, 20}
CLASSES_OF = {**{f"DT-{n}": "MECHANICAL" for n in MECH}, **{f"DT-{n}": "REVIEW" for n in REVIEW | INSTRUMENT},
              **{f"DT-{n}": "NOT-APPLICABLE" for n in NA}}
BATCH = re.compile(r"^([1-7])\.([1-9]\d*|C1)$")
PREFIXES = ("P6 2026-12-20:", "adjudication 2026-12-20:")   # corrections recorded before this pass

HEADERS = {
    "catalog.csv": ["dt", "kind", "rows_checked", "hits", "script", "reason"],
    "hits.csv": ["hit", "dt", "address", "where", "text", "covered_by", "arm", "proposed_class"],
    "patterns.csv": ["pattern", "dt", "regex", "tree_hits", "scope_hits", "remainder"],
    "remainder.csv": ["pattern", "where", "disposition"],
    "disagreements.csv": ["address", "pass1_verdict", "pass2_verdict", "dt", "hit"],
}
ARMS = {"live", "legacy-only", "unreached", "none"}
CLASSES = {"1", "2", "3", "4", "5", "6", "7", "NOT-ADJUDICABLE", "APPARATUS"}
FAMILY_WORDS = {
    "code": {"SURVIVES"},
    "constant": {"ESTABLISHED", "UNFIT", "DEAD"},  # never UNCLEAR (the ruling of 2026-12-16, 20:39)
    "derived": {"PUBLISHED", "SILOED", "TRAPPED", "DUPLICATED", "UNCLEAR"},
    "premise": {"FACT", "THEORY", "RULED", "ASSUMPTION", "UNCLEAR"},
}
RETIRES = re.compile(r"^RETIRES\(R([1-9]|10)\)$")
PLACE = re.compile(r"^((?:src|tools)/[^:;\s]+):(\d+)$")
FREF = re.compile(r"^F-[1-7]\.(?:\d+|S|C1)-\d+$")

problems = []


def problem(table, line, what):
    problems.append(f"PROBLEM {table}:{line} {what}")


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True)
    if r.returncode != 0:
        sys.stderr.write(f"git {' '.join(args)} failed: {r.stderr.decode(errors='replace')}\n")
        sys.exit(2)
    return r.stdout


def exists(repo, commit, path):
    return subprocess.run(["git", "-C", repo, "cat-file", "-e", f"{commit}:{path}"], capture_output=True).returncode == 0


line_counts = {}


def lines_at(repo, commit, path):
    if path not in line_counts:
        line_counts[path] = git(repo, "show", f"{commit}:{path}").count(b"\n") + 1 if exists(repo, commit, path) else None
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


def csv_at(repo, commit, path):
    return list(csv.DictReader(io.StringIO(git(repo, "show", f"{commit}:{path}").decode("utf-8"))))


def load(repo, commit, piece):
    """The catalogue's rows; the pieces' rows; the blind verdicts and the findings a covered hit may name."""
    dts = {f"DT-{m.group(1).decode()}" for m in re.finditer(rb"^\| DT-(\d+) \|", git(repo, "show", f"{commit}:{CATALOG}"), re.M)}
    if dts != set(CLASSES_OF):
        sys.stderr.write(f"the catalogue's rows {sorted(dts, key=lambda s: int(s[3:]))} are not the classed DT-1 to DT-32\n")
        sys.exit(2)
    rows = csv_at(repo, commit, ROWS)
    if len(rows) != 7070:
        sys.stderr.write(f"the row list holds {len(rows)} rows, not 7070\n")
        sys.exit(2)
    batches = sorted({r["batch"] for r in rows})
    verdict, family, batch_of, finding_ids = {}, {}, {}, set()
    for b in batches + ["4.S", "7.S"]:
        if b not in ("4.S", "7.S"):
            for r in csv_at(repo, commit, BLIND % (b, "verdicts")):
                verdict[r["address"]] = r["verdict"]
                family[r["address"]] = r["family"]
                batch_of[r["address"]] = b
        for r in csv_at(repo, commit, BLIND % (b, "findings")):
            finding_ids.add(r["finding"])
    if len(verdict) != 7070:
        sys.stderr.write(f"the blind verdicts hold {len(verdict)} rows, not 7070\n")
        sys.exit(2)
    if piece.endswith(".C1"):
        crows = csv_at(repo, commit, CROWS)
        mine = {"%s:%s:%s:%s" % (r["file"], r["line"], r["kind"], r["n"]) for r in crows if r["batch"] == piece}
        if not mine:
            sys.stderr.write(f"the catch-up row list has no rows of batch {piece}\n")
            sys.exit(2)
        cverdict, cfamily = {}, {}
        for r in csv_at(repo, commit, CBLIND % (piece, "verdicts")):
            cverdict[r["address"]] = r["verdict"]
            cfamily[r["address"]] = r["family"]
        if set(cverdict) != mine:
            sys.stderr.write(f"the catch-up blind verdicts of {piece} do not name exactly the batch's rows\n")
            sys.exit(2)
        for r in csv_at(repo, commit, CBLIND % (piece, "findings")):
            finding_ids.add(r["finding"])
        return mine, cverdict, cfamily, finding_ids, batches
    if piece == "sweep":
        return set(verdict), verdict, family, finding_ids, batches
    mine = {ad for ad, b in batch_of.items() if b == piece}
    if not mine:
        sys.stderr.write(f"batch {piece} has no rows in the row list\n")
        sys.exit(2)
    return mine, verdict, family, finding_ids, batches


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
    rows = csv_at(a.repo, a.commit, ROWS)
    crows = csv_at(a.repo, a.commit, CROWS)
    pieces = ["sweep"] + sorted({r["batch"] for r in rows}, key=lambda b: (b[0], int(b[2:]))) + \
        sorted({r["batch"] for r in crows})
    sweep = read_hits_only(os.path.join(a.out, "sweep"))
    key = {}
    for r in sweep:
        key.setdefault((r["dt"], frozenset(r["where"].split(";"))), r["hit"])
    notes, total, new = [], 0, 0
    words, p6, catch = {}, {}, {}
    for name in pieces:
        folder = os.path.join(a.out, name)
        hs = read_hits_only(folder)
        total += len(hs)
        new += sum(r["covered_by"] == "NEW" for r in hs)
        if name != "sweep":
            for r in hs:
                k = (r["dt"], frozenset(r["where"].split(";")))
                if r["where"] != "-" and k in key:
                    notes.append(f"NOTE {r['hit']} repeats {key[k]} ({r['dt']}, {r['where']})")
        texts = {h["hit"]: h["text"] for h in hs}
        for r in read_hits_only(folder, "disagreements.csv"):
            k = (name.endswith(".C1"), r["address"])
            words.setdefault(k, []).append((name, r["pass2_verdict"]))
            p6[k] = p6.get(k, True) and texts.get(r["hit"], "").startswith(PREFIXES)
    for (c, ad), ws in sorted(words.items()):
        if len(ws) > 1:
            notes.append(f"NOTE {ad} has disagreements in two pieces: " + "; ".join(f"{n} {w}" for n, w in ws))
    main_rows = [k for k in words if not k[0]]
    c_rows = [k for k in words if k[0]]
    for n in notes:
        print(n)
    print(f"bundle47 pass2 all: hits {total} (new {new}), notes {len(notes)}, disagreements on {len(main_rows)} of "
          f"{len(rows)} rows, of which recorded by P6 or the adjudication {sum(p6[k] for k in main_rows)}; catch-up disagreements on "
          f"{len(c_rows)} of {len(crows)} rows")
    sys.exit(0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--commit", required=True)
    ap.add_argument("--piece", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    if a.piece == "all":
        check_all(a)
    sweep = a.piece == "sweep"
    bm = BATCH.match(a.piece)
    if not sweep and not bm:
        sys.stderr.write("--piece is sweep, all, a batch <portion>.<k> or a catch-up batch <portion>.C1\n")
        sys.exit(2)
    tag = "S" if sweep else a.piece
    names = list(HEADERS) if sweep else ["catalog.csv", "hits.csv", "disagreements.csv"]
    for name in os.listdir(a.out) if os.path.isdir(a.out) else []:
        if name not in names:
            problem(name, "-", f"the {'sweep' if sweep else 'batch'} piece writes only {', '.join(names)}")
    for name in names:
        if not os.path.isfile(os.path.join(a.out, name)):
            sys.stderr.write(f"missing table {name} in {a.out}\n")
            sys.exit(2)
    mine, verdict, family, finding_ids, _ = load(a.repo, a.commit, a.piece)
    n_rows = len(mine)
    mech = {dt for dt, k in CLASSES_OF.items() if k == "MECHANICAL"}
    if sweep:
        want = mech
    else:
        want = {f"DT-{n}" for n in REVIEW} | ({f"DT-{n}" for n in INSTRUMENT} if bm.group(1) == "7" else set())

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
            problem("catalog.csv", i, f"{dt} is not a type of this piece")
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
        elif not sweep and dt in {f"DT-{n}" for n in INSTRUMENT} and bm.group(1) != "7":
            problem("hits.csv", i, f"{dt} is reviewed in the batches of portion 7 only")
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
            problem("disagreements.csv", i, f"pass1_verdict '{r['pass1_verdict']}' is not the blind verdict '{verdict[ad]}'")
        words = FAMILY_WORDS.get(family[ad], set())
        pv = r["pass2_verdict"]
        if not (pv in words or (family[ad] == "code" and RETIRES.match(pv))):
            problem("disagreements.csv", i, f"pass2_verdict '{pv}' is not a word of the {family[ad]} family")
        if pv == verdict[ad]:
            problem("disagreements.csv", i, "pass2_verdict equals the blind verdict")
        h = hit_rows.get(r["hit"])
        if h is None:
            problem("disagreements.csv", i, f"hit '{r['hit']}' is not in hits.csv")
        elif h["dt"] != r["dt"] or h["address"] != ad:
            problem("disagreements.csv", i, f"{r['hit']} is not a hit of {r['dt']} on this row")

    for p in problems:
        print(p)
    print(f"bundle47 pass2 {'sweep' if sweep else 'batch ' + a.piece}: catalogue {len(catalog)} of {len(want)}, rows {n_rows}, "
          f"hits {len(hit_rows)} (new {new}), patterns {len(patterns)}, remainder {sum(listed.values())}, "
          f"disagreements {n_dis}, problems {len(problems)}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
