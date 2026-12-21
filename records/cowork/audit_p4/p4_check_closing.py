#!/usr/bin/env python3
"""The check of the closing run's P4 count: the two branch rows of pickPeaks (the audit's portions 4 to 7, 2026-12-21).

Written 2026-12-21. The rows are the `branches` rows of tools/audit/specaudit/bundle47_closing_rows.csv at --commit
(phraseboundaryview.cpp:261:branches:1 and :276:branches:1). The populations are C (the 361 chorales of
tools/dcml/bach_chorales/MS3/, each run through batch_analyze with --dump-fullspine, an option that
calls computePhraseBoundaryProfile, and so pickPeaks, for every score) and D (the eight batch_analyze drivers of paste 2
that reach phraseBoundaryTicks or computePhraseBoundaryProfile). A and B (the in-app populations) are not counted: in
paste 2's count every row of computePhraseBoundaryProfile, pickPeaks's only caller, was 0 on A and B.

It reads, in --out: predictions.csv `address,population,prediction,reason`; sites.csv `address,site`; runs.csv
`population,run,exit,seconds`; fires.csv `address,population,evaluated,true_count,false_count,mixed`. It checks:
  predictions.csv  the header; one line per row and population (2 x 2), each once; the word one of DEAD,
                   ALWAYS-TRUE, ALWAYS-FALSE, MIXED; a reason; with --instrument, it is the file as committed at
                   --predictions (the predictions were committed before the count);
  sites.csv        one line per row; the site `<file>:<line>` holds, at --instrument, the row's address quoted inside
                   `audit::fire(`, and the address is found in that file exactly once;
  runs.csv         population C has exactly the 361 chorales (`run` the .mscx file name), D exactly the eight drivers;
                   every exit 0 (a non-zero exit is listed as a problem: the count would be partial);
  fires.csv        one line per row and population; evaluated = true_count + false_count; mixed 1 exactly when both
                   are above 0.
It prints, per population, `COUNT <pop>: rows 2, dead <n>, one-sided <n>, mixed <n>, predictions met <n>`, then
`p4 closing check: rows 2, lines 4, predictions met <n>, problems <n>`.

Run:  python -I p4_check_closing.py --repo . --commit HEAD --instrument <commit> --predictions <commit> --out <dir>
Pre-check (before the predictions commit): python -I p4_check_closing.py --repo . --commit HEAD --pre --out <dir>
EXIT STATUS: 0 no problem; 1 problems; 2 usage or input error.
"""
import argparse
import csv
import io
import os
import subprocess
import sys

ROWS = "tools/audit/specaudit/bundle47_closing_rows.csv"
POPS = ["C", "D"]
WORDS = {"DEAD", "ALWAYS-TRUE", "ALWAYS-FALSE", "MIXED"}
DRIVERS = {"ba_fullspine", "ba_fullspine_no_override_section", "ba_dump_l6", "ba_dump_progressions",
           "ba_fullspine_mozart", "ba_writejson_dumps", "ba_writejson_dumps_mozart_stdout", "ba_joint_key_wiring"}
CHORALES = 361
problems = []


def problem(what):
    problems.append(f"PROBLEM {what}")


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True)
    if r.returncode != 0:
        sys.stderr.write(f"git {' '.join(args)} failed: {r.stderr.decode(errors='replace')}\n")
        sys.exit(2)
    return r.stdout


def table(text, name, header):
    rows = list(csv.DictReader(io.StringIO(text)))
    got = text.splitlines()[0].split(",") if text.strip() else []
    if got != header:
        problem(f"{name}: header {got} is not {header}")
    return rows


def read(out, name, header):
    p = os.path.join(out, name)
    try:
        with open(p, encoding="utf-8", newline="") as f:
            return table(f.read(), name, header)
    except OSError as e:
        sys.stderr.write(f"cannot read {p}: {e}\n")
        sys.exit(2)


def outcome(t, f):
    if t + f == 0:
        return "DEAD"
    if t and f:
        return "MIXED"
    return "ALWAYS-TRUE" if t else "ALWAYS-FALSE"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--commit", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--pre", action="store_true")
    ap.add_argument("--instrument")
    ap.add_argument("--predictions")
    a = ap.parse_args()
    if not a.pre and not (a.instrument and a.predictions):
        sys.stderr.write("give --pre, or both --instrument and --predictions\n")
        return 2
    rows = [r for r in csv.DictReader(io.StringIO(git(a.repo, "show", f"{a.commit}:{ROWS}").decode("utf-8")))
            if r["kind"] == "branches"]
    addrs = ["%s:%s:%s:%s" % (r["file"], r["line"], r["kind"], r["n"]) for r in rows]
    if len(addrs) != 2:
        sys.stderr.write(f"the closing row list has {len(addrs)} branch rows, not 2\n")
        return 2
    want = {(ad, p) for ad in addrs for p in POPS}
    ph = ["address", "population", "prediction", "reason"]
    preds = read(a.out, "predictions.csv", ph)
    seen = {}
    for i, r in enumerate(preds, 2):
        k = (r.get("address"), r.get("population"))
        if k not in want:
            problem(f"predictions.csv:{i} {k} is not a row and population of this count")
        elif k in seen:
            problem(f"predictions.csv:{i} {k} appears twice")
        seen[k] = r.get("prediction")
        if r.get("prediction") not in WORDS:
            problem(f"predictions.csv:{i} prediction '{r.get('prediction')}' is not one of {sorted(WORDS)}")
        if not (r.get("reason") or "").strip():
            problem(f"predictions.csv:{i} has no reason")
    for k in sorted(want - set(seen)):
        problem(f"predictions.csv lacks {k}")
    if a.pre:
        for p in problems:
            print(p)
        print(f"p4 closing pre-check: rows 2, lines {len(preds)}, problems {len(problems)}")
        return 1 if problems else 0
    committed = git(a.repo, "show", f"{a.predictions}:tools/audit/specaudit/p4_closing/predictions.csv")
    with open(os.path.join(a.out, "predictions.csv"), "rb") as f:
        if f.read().replace(b"\r\n", b"\n") != committed.replace(b"\r\n", b"\n"):
            problem("predictions.csv differs from the file committed at --predictions")
    for i, r in enumerate(read(a.out, "sites.csv", ["address", "site"]), 2):
        ad, site = r.get("address"), r.get("site", "")
        if ad not in addrs:
            problem(f"sites.csv:{i} '{ad}' is not a branch row")
            continue
        path, _, line = site.rpartition(":")
        text = git(a.repo, "show", f"{a.instrument}:{path}").decode("utf-8", errors="replace").splitlines()
        needle = f'"{ad}"'
        if sum(t.count(needle) for t in text) != 1:
            problem(f"sites.csv:{i} {ad} is not found exactly once in {path} at the instrument commit")
        elif not line.isdigit() or not (1 <= int(line) <= len(text)) or needle not in text[int(line) - 1] \
                or "audit::fire(" not in text[int(line) - 1]:
            problem(f"sites.csv:{i} line {site} does not hold audit::fire( with {ad}")
    sites = {r.get("address") for r in read(a.out, "sites.csv", ["address", "site"])}
    for ad in addrs:
        if ad not in sites:
            problem(f"sites.csv lacks {ad}")
    runs = read(a.out, "runs.csv", ["population", "run", "exit", "seconds"])
    c = [r for r in runs if r.get("population") == "C"]
    d = [r for r in runs if r.get("population") == "D"]
    if len(c) != CHORALES or len({r["run"] for r in c}) != CHORALES or not all(r["run"].endswith(".mscx") for r in c):
        problem(f"runs.csv: population C has {len(c)} runs, not the {CHORALES} chorales once each")
    if {r["run"] for r in d} != DRIVERS or len(d) != len(DRIVERS):
        problem(f"runs.csv: population D is {sorted(r['run'] for r in d)}, not {sorted(DRIVERS)}")
    for r in runs:
        if r.get("population") not in POPS:
            problem(f"runs.csv: population '{r.get('population')}' is not C or D")
        if r.get("exit") != "0":
            problem(f"runs.csv: {r.get('population')} {r.get('run')} exited {r.get('exit')}")
    fh = ["address", "population", "evaluated", "true_count", "false_count", "mixed"]
    fires = {}
    for i, r in enumerate(read(a.out, "fires.csv", fh), 2):
        k = (r.get("address"), r.get("population"))
        if k not in want or k in fires:
            problem(f"fires.csv:{i} {k} is not a row and population, or appears twice")
            continue
        try:
            ev, t, f, mx = (int(r[x]) for x in fh[2:])
        except (TypeError, ValueError):
            problem(f"fires.csv:{i} a count is not a whole number")
            continue
        if ev != t + f or min(t, f) < 0:
            problem(f"fires.csv:{i} evaluated {ev} is not true {t} + false {f}")
        if mx != (1 if t and f else 0):
            problem(f"fires.csv:{i} mixed {mx} does not match true {t} and false {f}")
        fires[k] = (t, f)
    for k in sorted(want - set(fires)):
        problem(f"fires.csv lacks {k}")
    met = 0
    for p in POPS:
        outs = [outcome(*fires[(ad, p)]) for ad in addrs if (ad, p) in fires]
        m_ = sum(outcome(*fires[(ad, p)]) == seen.get((ad, p)) for ad in addrs if (ad, p) in fires)
        met += m_
        print(f"COUNT {p}: rows 2, dead {outs.count('DEAD')}, one-sided "
              f"{outs.count('ALWAYS-TRUE') + outs.count('ALWAYS-FALSE')}, mixed {outs.count('MIXED')}, predictions met {m_}")
    for p in problems:
        print(p)
    print(f"p4 closing check: rows 2, lines {len(preds)}, predictions met {met}, problems {len(problems)}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
