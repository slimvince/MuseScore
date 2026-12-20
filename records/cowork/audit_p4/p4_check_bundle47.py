#!/usr/bin/env python3
"""p4_check_bundle47.py: the form check of the P4 run over the audit's portions 4 to 7 (written 2026-12-20).

It reads, in --out: predictions.csv, drivers.csv, sites.csv, fires.csv, scores.csv, driver_runs.csv; the rows and
populations of p4_rows_bundle47.py at --commit; the wrapped files at --instrument; predictions.csv and drivers.csv
as committed at --predictions. It checks:
  predictions.csv  `address,population,prediction,reason`: exactly one line per row and population; a C++ row's word
                   one of DEAD, ALWAYS-TRUE, ALWAYS-FALSE, MIXED, or NOT-DRIVEN (A and B only: code whose only
                   production caller is application start-up, a menu or a preference page, which the test binary
                   does not run); a Python row's word one of DEAD, ONE-WAY, MIXED, or NO-DRIVER (only for a file no
                   driver covers); a reason on every line; the file equal to the committed one;
  drivers.csv      `driver,kind,command,after,minutes,covers,reason`: names unique; kind python or exe; no backslash in
                   `command`; every name in `after` a driver (empty when none); `covers` names
                   files of the rows (a Python file or tools/batch_analyze.cpp); every file with Python rows is
                   covered or all its rows are NO-DRIVER; tools/batch_analyze.cpp is covered; equal to the committed one;
  driver_runs.csv  one line per driver;
  sites.csv        `address,site`: one line per C++ row (src and tool); the site's line in the instrument commit holds
                   the address in double quotes, and the address is in that file exactly once;
  fires.csv        one line per row and population, evaluated equal to true plus false, mixed 0 or 1;
  scores.csv       A: the 361 chorales, B: the 23 large scores, each once, `run` full or skipped, skipped exactly
                   when events exceed 4000.
Then it prints, per group and population, the dead, one-sided and mixed rows and the predictions met, as COUNT lines,
and one last line. It decides nothing.

Run:  python -I p4_check_bundle47.py --repo . --commit HEAD --instrument <commit> --predictions <commit> --out <dir>
Pre-check (before the predictions commit):  python -I p4_check_bundle47.py --repo . --commit HEAD --pre --out <dir>
  checks only predictions.csv and drivers.csv in <dir>, by the same rules, without the committed copies, and prints
  one last line `p4 bundle47 pre-check: ...`.
EXIT STATUS: 0 no problem; 1 problems (each `PROBLEM <table>:<line> <what>`); 2 an unreadable input.
"""
import argparse
import csv
import io
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p4_rows_bundle47 import POPS, p4_rows  # noqa: E402

CPP_WORDS = {"DEAD", "ALWAYS-TRUE", "ALWAYS-FALSE", "MIXED", "NOT-DRIVEN"}
PY_WORDS = {"DEAD", "ONE-WAY", "MIXED", "NO-DRIVER"}
HEAD = {
    "predictions.csv": ["address", "population", "prediction", "reason"],
    "drivers.csv": ["driver", "kind", "command", "after", "minutes", "covers", "reason"],
    "driver_runs.csv": ["driver", "exit", "seconds", "timed_out", "ba_dumps"],
    "sites.csv": ["address", "site"],
    "fires.csv": ["address", "population", "evaluated", "true_count", "false_count", "mixed"],
    "scores.csv": ["population", "score", "events", "run", "note"],
}
problems = []


def bad(t, n, what):
    problems.append("PROBLEM %s:%s %s" % (t, n, what))


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True)
    if r.returncode != 0:
        raise RuntimeError("git %s failed" % " ".join(args))
    return r.stdout


def table(out, name):
    with open(os.path.join(out, name), encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    if not rows or rows[0] != HEAD[name]:
        bad(name, 1, "header is not " + ",".join(HEAD[name]))
        return []
    res = []
    for i, r in enumerate(rows[1:], 2):
        if len(r) != len(HEAD[name]):
            bad(name, i, "has %d fields" % len(r))
            continue
        res.append((i, dict(zip(HEAD[name], r))))
    return res


def main():
    ap = argparse.ArgumentParser()
    for x in ("--repo", "--commit", "--out"):
        ap.add_argument(x, required=True)
    ap.add_argument("--instrument")
    ap.add_argument("--predictions")
    ap.add_argument("--pre", action="store_true")
    a = ap.parse_args()
    if not a.pre and not (a.instrument and a.predictions):
        print("p4_check_bundle47: --instrument and --predictions are required without --pre", file=sys.stderr)
        return 2
    try:
        rows = p4_rows(a.repo, a.commit)
        t = {n: table(a.out, n) for n in (("predictions.csv", "drivers.csv") if a.pre else HEAD)}
        committed = {} if a.pre else {n: git(a.repo, "show", "%s:tools/audit/specaudit/p4_bundle47/%s" % (a.predictions, n)) for n in ("predictions.csv", "drivers.csv")}
    except (OSError, RuntimeError) as e:
        print("p4_check_bundle47: %s" % e, file=sys.stderr)
        return 2
    for n in committed:
        with open(os.path.join(a.out, n), "rb") as f:
            if f.read().replace(b"\r\n", b"\n") != committed[n].replace(b"\r\n", b"\n"):
                bad(n, "-", "differs from the file committed at %s" % a.predictions)
    pyfiles = {f for g, f, _l, _n in rows.values() if g == "py"}
    rowfiles = pyfiles | {f for g, f, _l, _n in rows.values() if g == "tool"}
    covered, names = set(), set()
    for i, d in t["drivers.csv"]:
        if d["driver"] in names:
            bad("drivers.csv", i, "driver %s twice" % d["driver"])
        names.add(d["driver"])
        if d["kind"] not in ("python", "exe"):
            bad("drivers.csv", i, "kind %r" % d["kind"])
        if not d["command"].strip() or not d["reason"].strip():
            bad("drivers.csv", i, "command and reason must not be empty")
        if "\\" in d["command"]:
            bad("drivers.csv", i, "command holds a backslash: use forward slashes")
        try:
            float(d["minutes"])
        except ValueError:
            bad("drivers.csv", i, "minutes is not a number")
        for c in [x for x in d["covers"].split(";") if x]:
            if c not in rowfiles:
                bad("drivers.csv", i, "covers %s, not a file of the rows" % c)
            covered.add(c)
    for i, d in t["drivers.csv"]:
        for x in d["after"].split(";"):
            if x and x not in names:
                bad("drivers.csv", i, "after names %r, not a driver of the file (empty when none)" % x)
    if "tools/batch_analyze.cpp" in rowfiles and "tools/batch_analyze.cpp" not in covered:
        bad("drivers.csv", "-", "no driver covers tools/batch_analyze.cpp")
    runs = names if a.pre else {d["driver"] for _, d in t["driver_runs.csv"]}
    if runs != names:
        bad("driver_runs.csv", "-", "drivers run %s differ from drivers.csv" % sorted(runs ^ names))

    pred = {}
    for i, p in t["predictions.csv"]:
        key = (p["address"], p["population"])
        if p["address"] not in rows:
            bad("predictions.csv", i, "%s is not a row" % p["address"])
            continue
        g, f, _l, _n = rows[p["address"]]
        if p["population"] not in POPS[g]:
            bad("predictions.csv", i, "population %s is not one of the row's %s" % (p["population"], POPS[g]))
            continue
        if key in pred:
            bad("predictions.csv", i, "%s %s twice" % key)
        w = p["prediction"]
        if g == "py":
            if w not in PY_WORDS:
                bad("predictions.csv", i, "%r is not one of %s" % (w, sorted(PY_WORDS)))
            if w == "NO-DRIVER" and f in covered:
                bad("predictions.csv", i, "NO-DRIVER, but a driver covers %s" % f)
            if w != "NO-DRIVER" and f not in covered:
                bad("predictions.csv", i, "no driver covers %s: the word is NO-DRIVER" % f)
        else:
            if w not in CPP_WORDS:
                bad("predictions.csv", i, "%r is not one of %s" % (w, sorted(CPP_WORDS)))
            if w == "NOT-DRIVEN" and p["population"] == "D":
                bad("predictions.csv", i, "NOT-DRIVEN is for A and B only")
        if not p["reason"].strip():
            bad("predictions.csv", i, "reason is empty")
        pred[key] = w
    want = {(ad, p) for ad, (g, *_r) in rows.items() for p in POPS[g]}
    for k in sorted(want - set(pred))[:20]:
        bad("predictions.csv", "-", "no prediction for %s %s" % k)
    if len(want - set(pred)) > 20:
        bad("predictions.csv", "-", "and %d more without a prediction" % (len(want - set(pred)) - 20))
    if a.pre:
        for x in problems:
            print(x)
        print("p4 bundle47 pre-check: rows %d, lines %d, drivers %d, problems %d" % (len(rows), len(want), len(names), len(problems)))
        return 1 if problems else 0

    cpp = [ad for ad, (g, *_r) in rows.items() if g != "py"]
    sites = {}
    texts = {}
    for i, s in t["sites.csv"]:
        if s["address"] not in rows or rows[s["address"]][0] == "py":
            bad("sites.csv", i, "%s is not a C++ row" % s["address"])
            continue
        if s["address"] in sites:
            bad("sites.csv", i, "%s twice" % s["address"])
        sites[s["address"]] = s["site"]
        m = re.match(r"^((?:src|tools)/[^:]+):(\d+)$", s["site"])
        if not m:
            bad("sites.csv", i, "site %r is not <file>:<line>" % s["site"])
            continue
        f = m.group(1)
        if f not in texts:
            try:
                texts[f] = git(a.repo, "show", "%s:%s" % (a.instrument, f)).decode("utf-8", "replace").split("\n")
            except RuntimeError:
                texts[f] = None
        if texts[f] is None:
            bad("sites.csv", i, "%s is not a file at the instrument commit" % f)
            continue
        q = '"%s"' % s["address"]
        ln = int(m.group(2))
        if not (1 <= ln <= len(texts[f])) or q not in texts[f][ln - 1]:
            bad("sites.csv", i, "line %s of %s does not hold %s" % (ln, f, q))
        if sum(x.count(q) for x in texts[f]) != 1:
            bad("sites.csv", i, "%s is not in %s exactly once" % (q, f))
    for ad in cpp:
        if ad not in sites:
            bad("sites.csv", "-", "no site for %s" % ad)

    fires = {}
    for i, r in t["fires.csv"]:
        key = (r["address"], r["population"])
        if key not in want:
            bad("fires.csv", i, "%s %s is not a row and population" % key)
            continue
        if key in fires:
            bad("fires.csv", i, "%s %s twice" % key)
        try:
            ev, tr, fa, mx = int(r["evaluated"]), int(r["true_count"]), int(r["false_count"]), int(r["mixed"])
        except ValueError:
            bad("fires.csv", i, "counts are not whole numbers")
            continue
        if ev != tr + fa or mx not in (0, 1):
            bad("fires.csv", i, "evaluated is not true plus false, or mixed is not 0 or 1")
        fires[key] = (ev, tr, fa, mx)
    for k in sorted(want - set(fires))[:20]:
        bad("fires.csv", "-", "no count for %s %s" % k)

    sc = {"A": set(), "B": set()}
    for i, s in t["scores.csv"]:
        if s["population"] not in sc:
            bad("scores.csv", i, "population %r" % s["population"])
            continue
        if s["score"] in sc[s["population"]]:
            bad("scores.csv", i, "score %s twice" % s["score"])
        sc[s["population"]].add(s["score"])
        try:
            ev = int(s["events"])
        except ValueError:
            bad("scores.csv", i, "events is not a whole number")
            continue
        if s["run"] not in ("full", "skipped") or (s["run"] == "skipped") != (ev > 4000):
            bad("scores.csv", i, "run %r with %d events (skipped exactly above 4000)" % (s["run"], ev))
    if len(sc["A"]) != 361 or len(sc["B"]) != 23:
        bad("scores.csv", "-", "A has %d scores, B %d (361 and 23 expected)" % (len(sc["A"]), len(sc["B"])))

    for p in problems:
        print(p)
    met = 0
    for g in ("src", "tool", "py"):
        for pop in POPS[g]:
            keys = [(ad, pop) for ad, (gg, *_r) in rows.items() if gg == g and (ad, pop) in fires and (ad, pop) in pred]
            dead = one = mixed = ok = 0
            for k in keys:
                ev, tr, fa, mx = fires[k]
                w = pred[k]
                if ev == 0:
                    dead += 1
                elif (g == "py" and mx) or (g != "py" and tr and fa):
                    mixed += 1
                else:
                    one += 1
                if g == "py":
                    hit = (w in ("DEAD", "NO-DRIVER") and ev == 0) or (w == "ONE-WAY" and ev and not mx) or (w == "MIXED" and mx)
                else:
                    hit = (w in ("DEAD", "NOT-DRIVEN") and ev == 0) or (w == "ALWAYS-TRUE" and ev and not fa) or \
                          (w == "ALWAYS-FALSE" and ev and not tr) or (w == "MIXED" and tr and fa)
                ok += bool(hit)
            met += ok
            print("COUNT %s %s: rows %d, dead %d, one-sided %d, mixed %d, predictions met %d" % (g, pop, len(keys), dead, one, mixed, ok))
    print("p4 bundle47 check: rows %d, lines %d, predictions met %d, drivers %d, problems %d" % (len(rows), len(want), met, len(names), len(problems)))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
