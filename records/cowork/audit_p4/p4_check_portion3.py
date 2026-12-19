#!/usr/bin/env python3
"""The form check of P4's fire counts over the audit's third portion (L3).

Written 2026-12-19 by the Cowork side from the second portion's records/cowork/audit_p4/p4_check_portion2.py (run and
verified 2026-12-18), changed in: the row list and the folder (portion3_rows.csv, p4_portion3/); two branch rows the
inventory missed (GAP below: a plain `if` on a line that also holds an `else if`, the generator's fix of 2026-12-19,
ruled 10:58), which are counted like the rest; and gap_verdicts.csv, the two rows' blind verdicts, whose form it
checks against the blind pass's columns. It checks the FORM of the run's tables (predictions from git; sites, scores,
fires and gap_verdicts from disk) against the portion's 412 branch rows, the instrument commit and the predictions
commit; it never judges a count or a verdict. It decides nothing.

Run, from anywhere:
    python3 -I p4_check_portion3.py --repo <repository folder> --instrument <commit> --predictions <commit> --out <folder>

Read from git: `tools/audit/specaudit/portion3_rows.csv` at the predictions commit (its rows of kind `branches`);
`tools/audit/specaudit/p4_portion3/predictions.csv` at the predictions commit (it must not exist at that commit's
first parent); every instrumented source file at the instrument commit, which must descend from the predictions
commit. Read from disk, in the output folder: sites.csv, scores.csv, fires.csv, gap_verdicts.csv.

A row's address is `<file>:<line>:branches:<n>` as the blind pass's verdicts.csv writes it. The populations are
`A` (the Bach chorales) and `B` (the large scores).

EXIT STATUS: 0 when no problem is printed; 1 when any is; 2 on a usage error, an unreadable input or a failing git
command. Each problem is printed as `PROBLEM <table>:<line> <what>`; then one line per population with the outcome
counts and the predictions met, then one count line.
"""
import argparse
import csv
import io
import os
import re
import subprocess
import sys

ROWS = "tools/audit/specaudit/portion3_rows.csv"
PRED = "tools/audit/specaudit/p4_portion3/predictions.csv"
GAP = ["src/composing/analysis/joint/jointrender.cpp:81:branches:4", "src/composing/analysis/joint/jointrender.cpp:83:branches:2"]
N_BRANCH = 412
GAP_HEADER = ["address", "unit", "kind", "family", "verdict", "tag_check", "compared", "assumes", "publishes",
              "consumers", "edges", "reason", "disagreement", "finding"]
POPS = ("A", "B")
N_SCORES = {"A": 361, "B": 23}
OUTCOMES = ("DEAD", "ALWAYS-TRUE", "ALWAYS-FALSE", "MIXED")
HEADERS = {
    "predictions.csv": ["address", "population", "prediction", "reason"],
    "sites.csv": ["address", "site"],
    "scores.csv": ["population", "score", "events", "run", "note"],
    "fires.csv": ["address", "population", "evaluated", "true_count", "false_count"],
    "gap_verdicts.csv": GAP_HEADER,
}
RUNS = {"full", "skipped", "load-failed"}
FAMILY_WORDS = {
    "code": {"SURVIVES"},
    "constant": {"ESTABLISHED", "UNFIT", "DEAD"},
    "derived": {"PUBLISHED", "SILOED", "TRAPPED", "DUPLICATED", "UNCLEAR"},
    "premise": {"FACT", "THEORY", "RULED", "ASSUMPTION"},
}

problems = []


def problem(table, line, what):
    problems.append(f"PROBLEM {table}:{line} {what}")


def git(repo, *args, ok_fail=False):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True)
    if r.returncode != 0:
        if ok_fail:
            return None
        sys.stderr.write(f"git {' '.join(args)} failed: {r.stderr.decode(errors='replace')}\n")
        sys.exit(2)
    return r.stdout


def parse(name, text):
    rows = list(csv.reader(io.StringIO(text)))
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


def read_disk(out, name):
    path = os.path.join(out, name)
    try:
        with open(path, encoding="utf-8", newline="") as f:
            return parse(name, f.read())
    except (OSError, UnicodeDecodeError) as e:
        sys.stderr.write(f"cannot read {path}: {e}\n")
        sys.exit(2)


def whole(table, line, field, value):
    if not re.fullmatch(r"\d+", value or ""):
        problem(table, line, f"{field} '{value}' is not a whole number")
        return None
    return int(value)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--instrument", required=True)
    ap.add_argument("--predictions", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    for name in ("sites.csv", "scores.csv", "fires.csv", "gap_verdicts.csv"):
        if not os.path.isfile(os.path.join(a.out, name)):
            sys.stderr.write(f"missing table {name} in {a.out}\n")
            sys.exit(2)

    # the commits
    if git(a.repo, "merge-base", "--is-ancestor", a.predictions, a.instrument, ok_fail=True) is None:
        problem("commits", "-", "the instrument commit does not descend from the predictions commit")
    if git(a.repo, "rev-parse", a.predictions) == git(a.repo, "rev-parse", a.instrument):
        problem("commits", "-", "the predictions and the instrument are the same commit")
    if git(a.repo, "cat-file", "-e", f"{a.predictions}^:{PRED}", ok_fail=True) is not None:
        problem("commits", "-", "predictions.csv already exists before the predictions commit")

    rows_text = git(a.repo, "show", f"{a.predictions}:{ROWS}").decode("utf-8")
    branch_rows = []
    for r in csv.DictReader(io.StringIO(rows_text)):
        if r["kind"] == "branches":
            branch_rows.append(f"{r['file']}:{r['line']}:branches:{r['n']}")
    if set(GAP) & set(branch_rows):
        sys.stderr.write("a gap row is already in the row list\n")
        sys.exit(2)
    branch_rows += GAP
    if len(branch_rows) != N_BRANCH:
        sys.stderr.write(f"the row list and the gap rows give {len(branch_rows)} branch rows, not {N_BRANCH}\n")
        sys.exit(2)
    want = set(branch_rows)
    if len(want) != len(branch_rows):
        sys.stderr.write("the row list repeats a branch address\n")
        sys.exit(2)

    # predictions.csv (from git)
    pred_raw = git(a.repo, "show", f"{a.predictions}:{PRED}", ok_fail=True)
    preds = {}
    if pred_raw is None:
        problem("predictions.csv", "-", "is not in the predictions commit")
    else:
        for i, r in parse("predictions.csv", pred_raw.decode("utf-8")):
            key = (r["address"], r["population"])
            if r["address"] not in want:
                problem("predictions.csv", i, f"address '{r['address']}' is not a branch row of the portion")
            if r["population"] not in POPS:
                problem("predictions.csv", i, f"population '{r['population']}' is not A or B")
            if r["prediction"] not in OUTCOMES:
                problem("predictions.csv", i, f"prediction '{r['prediction']}' is not one of {OUTCOMES}")
            if not r["reason"].strip():
                problem("predictions.csv", i, "reason is empty")
            if key in preds:
                problem("predictions.csv", i, f"{key} appears twice")
            preds[key] = r["prediction"]
        for ad in branch_rows:
            for p in POPS:
                if (ad, p) not in preds:
                    problem("predictions.csv", "-", f"no prediction for {ad} in {p}")

    # sites.csv: each row's counter call, at the instrument commit
    file_lines = {}
    sited = set()
    for i, r in read_disk(a.out, "sites.csv"):
        ad = r["address"]
        if ad not in want:
            problem("sites.csv", i, f"address '{ad}' is not a branch row of the portion")
            continue
        if ad in sited:
            problem("sites.csv", i, f"{ad} appears twice")
        sited.add(ad)
        m = re.fullmatch(r"(src/[^:\s]+):(\d+)", r["site"])
        if not m:
            problem("sites.csv", i, f"site '{r['site']}' is not <src path>:<line>")
            continue
        f, ln = m.group(1), int(m.group(2))
        if f != ad.split(":")[0]:
            problem("sites.csv", i, f"site file {f} is not the row's file")
        if f not in file_lines:
            raw = git(a.repo, "show", f"{a.instrument}:{f}", ok_fail=True)
            file_lines[f] = raw.decode("utf-8", errors="replace").split("\n") if raw is not None else None
        lines = file_lines[f]
        if lines is None:
            problem("sites.csv", i, f"{f} is not in the instrument commit")
        elif not 1 <= ln <= len(lines):
            problem("sites.csv", i, f"line {ln} is outside {f}")
        elif f'"{ad}"' not in lines[ln - 1]:
            problem("sites.csv", i, f"line {ln} of {f} at the instrument commit does not carry the counter id \"{ad}\"")
    for ad in sorted(want - sited):
        problem("sites.csv", "-", f"no site for {ad}")
    # every counter id in the instrumented files is a row with a site
    ids_in_code = {}
    for f, lines in file_lines.items():
        if lines is None:
            continue
        for k, text in enumerate(lines, start=1):
            for idm in re.finditer(r'"(src/[^"]+:\d+:branches:\d+)"', text):
                ids_in_code.setdefault(idm.group(1), []).append(f"{f}:{k}")
    for idv, places in ids_in_code.items():
        if len(places) > 1:
            problem("sites.csv", "-", f"counter id {idv} appears {len(places)} times in the code ({'; '.join(places)})")

    # scores.csv
    n_scores = {p: 0 for p in POPS}
    seen_scores = set()
    runs = {p: {} for p in POPS}
    for i, r in read_disk(a.out, "scores.csv"):
        p = r["population"]
        if p not in POPS:
            problem("scores.csv", i, f"population '{p}' is not A or B")
            continue
        if (p, r["score"]) in seen_scores:
            problem("scores.csv", i, f"{p} {r['score']} appears twice")
        seen_scores.add((p, r["score"]))
        n_scores[p] += 1
        if r["run"] not in RUNS:
            problem("scores.csv", i, f"run '{r['run']}' is not one of {sorted(RUNS)}")
        else:
            runs[p][r["run"]] = runs[p].get(r["run"], 0) + 1
        if r["run"] != "load-failed":
            whole("scores.csv", i, "events", r["events"])
        if r["run"] != "full" and not r["note"].strip():
            problem("scores.csv", i, "a score not run in full carries a note saying why")
    for p in POPS:
        if n_scores[p] != N_SCORES[p]:
            problem("scores.csv", "-", f"population {p} has {n_scores[p]} scores, not {N_SCORES[p]}")

    # fires.csv
    fires = {}
    for i, r in read_disk(a.out, "fires.csv"):
        key = (r["address"], r["population"])
        if r["address"] not in want:
            problem("fires.csv", i, f"address '{r['address']}' is not a branch row of the portion")
            continue
        if r["population"] not in POPS:
            problem("fires.csv", i, f"population '{r['population']}' is not A or B")
            continue
        if key in fires:
            problem("fires.csv", i, f"{key} appears twice")
        e = whole("fires.csv", i, "evaluated", r["evaluated"])
        t = whole("fires.csv", i, "true_count", r["true_count"])
        f = whole("fires.csv", i, "false_count", r["false_count"])
        if None not in (e, t, f) and e != t + f:
            problem("fires.csv", i, f"evaluated {e} is not true_count {t} plus false_count {f}")
        fires[key] = (e, t, f)
    for ad in branch_rows:
        for p in POPS:
            if (ad, p) not in fires:
                problem("fires.csv", "-", f"no counts for {ad} in {p}")

    # gap_verdicts.csv: the two rows' blind verdicts, in the blind pass's form (a branch row is of the premise family,
    # as the third portion's blind dispatch §4 and its p3_batch_check.py give it: FACT, THEORY, RULED, ASSUMPTION or
    # UNCLEAR, or `-` with a WRONG:<layer> tag when the row goes to another portion)
    gseen = set()
    for i, r in read_disk(a.out, "gap_verdicts.csv"):
        if r["address"] not in GAP:
            problem("gap_verdicts.csv", i, f"address '{r['address']}' is not one of the two gap rows")
            continue
        if r["address"] in gseen:
            problem("gap_verdicts.csv", i, f"{r['address']} appears twice")
        gseen.add(r["address"])
        if r["kind"] != "branches" or r["family"] != "premise":
            problem("gap_verdicts.csv", i, "kind is branches and family premise")
        elif r["verdict"] == "-":
            if not r["tag_check"].startswith("WRONG:"):
                problem("gap_verdicts.csv", i, "verdict '-' only with a WRONG:<layer> tag")
        elif r["verdict"] not in FAMILY_WORDS["premise"] | {"UNCLEAR"}:
            problem("gap_verdicts.csv", i, f"verdict '{r['verdict']}' is not a premise word, UNCLEAR or -")
        if r["tag_check"] not in ("CONFIRMED",) and not re.fullmatch(r"(WRONG|ADD):[\w-]+", r["tag_check"]):
            problem("gap_verdicts.csv", i, f"tag_check '{r['tag_check']}' is not CONFIRMED, WRONG:<layer> or ADD:<layer>")
        if r["disagreement"] not in ("NONE", "CODE-WRONG", "SPEC-WRONG", "BOTH-WRONG", "BOTH-RIGHT-DIFFERENTLY", "MISSING"):
            problem("gap_verdicts.csv", i, f"disagreement '{r['disagreement']}' is not a word of the rubric")
        if r["disagreement"] != "NONE" and not r["finding"].strip():
            problem("gap_verdicts.csv", i, "a disagreement names its finding in `finding`")
        for col in ("compared", "reason"):
            if not r[col].strip():
                problem("gap_verdicts.csv", i, f"{col} is empty")
    for ad in GAP:
        if ad not in gseen:
            problem("gap_verdicts.csv", "-", f"no verdict for {ad}")

    for x in problems:
        print(x)
    for p in POPS:
        tally = {o: 0 for o in OUTCOMES}
        met = 0
        for ad in branch_rows:
            c = fires.get((ad, p))
            if c is None or None in c:
                continue
            e, t, f = c
            o = "DEAD" if e == 0 else "ALWAYS-TRUE" if f == 0 else "ALWAYS-FALSE" if t == 0 else "MIXED"
            tally[o] += 1
            if preds.get((ad, p)) == o:
                met += 1
        print(f"population {p}: scores {n_scores[p]} ({', '.join(f'{k} {v}' for k, v in sorted(runs[p].items()))}); "
              + ", ".join(f"{o} {tally[o]}" for o in OUTCOMES) + f"; predictions met {met} of {len(branch_rows)}")
    print(f"rows {len(branch_rows)}, sites {len(sited)}, counts {len(fires)}, predictions {len(preds)}, "
          f"problems {len(problems)}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
