#!/usr/bin/env python3
"""The closing run's P4 count runner and merge (the audit's portions 4 to 7, 2026-12-21).

Written 2026-12-21. It runs the instrumented batch_analyze (the default-off counter of paste 2's instrument commit,
re-applied, with pickPeaks's two branches wrapped) on the two populations of records/cowork/audit_p4/p4_check_closing.py
and merges the counts of the two branch rows of tools/audit/specaudit/bundle47_closing_rows.csv:
  C  every .mscx file of tools/dcml/bach_chorales/MS3/ (sorted; 361), as
     `<ba> <score> <scratch>/C/<nnn>/out.json --preset Baroque --dump-fullspine`, K processes at once, <nnn> the
     score's place in sorted order (001 to 361): a folder is never named after the file, since Windows drops a
     trailing dot from a folder name (two chorales end in '...');
  D  the eight drivers of tools/audit/specaudit/p4_bundle47/drivers.csv named in p4_check_closing.DRIVERS, each its
     `command` with {BA}, {REPO} and {SCRATCH} (= <scratch>/D/<driver>/out) replaced and split as a POSIX
     shell would (as records/cowork/audit_p4/p4_run_drivers.py does; no shell runs it), one after another.
Each run gets AUDIT_P4_FIRE_OUT=<its folder>/fires, where batch_analyze writes ba_<pid>.csv (`address,true_count,
false_count`). A run is stopped after --limit seconds (default 600) with its process tree; it is then listed with exit
`timeout`, which the check reports as a problem. The working tree must be unchanged by the runs (`git status
--porcelain` before and after, compared, leaving out IGNORED, the review's folder); otherwise exit 3.

Output, in --out: runs.csv `population,run,exit,seconds` and fires.csv `address,population,evaluated,true_count,
false_count,mixed` (one line per branch row and population, C then D).

Run:  python -I p4_run_closing.py --repo . --ba <batch_analyze.exe> --scratch <folder> --k K --out <dir>
EXIT STATUS: 0 done (whatever the runs' exits); 2 usage or input error; 3 the working tree changed.
"""
import argparse
import concurrent.futures
import csv
import glob
import io
import os
import shlex
import subprocess
import sys
import time

ROWS = "tools/audit/specaudit/bundle47_closing_rows.csv"
DRIVERS_CSV = "tools/audit/specaudit/p4_bundle47/drivers.csv"
CHORALES = "tools/dcml/bach_chorales/MS3"
DRIVERS = ["ba_fullspine", "ba_fullspine_no_override_section", "ba_dump_l6", "ba_dump_progressions",
           "ba_fullspine_mozart", "ba_writejson_dumps", "ba_writejson_dumps_mozart_stdout", "ba_joint_key_wiring"]
# Paths the closing run's review piece and its corrector write while the count runs (by design, at the same time);
# their changes are not the runs' and are left out of the working-tree comparison.
IGNORED = ("tools/audit/specaudit/pass2_bundle47/4.C2/",)


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, check=True).stdout


def tree_state(repo):
    """`git status --porcelain` lines, less those under IGNORED."""
    out = git(repo, "status", "--porcelain", "--untracked-files=all").decode("utf-8", errors="replace")
    return sorted(l for l in out.splitlines() if not any(ig in l.replace("\\", "/") for ig in IGNORED))


def kill_tree(p):
    if os.name == "nt":
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], capture_output=True)
    else:
        p.kill()


def run(argv, folder, limit):
    os.makedirs(os.path.join(folder, "fires"), exist_ok=True)
    env = dict(os.environ, AUDIT_P4_FIRE_OUT=os.path.join(folder, "fires").replace("\\", "/"))
    t0 = time.time()
    with open(os.path.join(folder, "log.txt"), "wb") as log:
        p = subprocess.Popen(argv, stdout=log, stderr=subprocess.STDOUT, env=env)
        try:
            code = str(p.wait(timeout=limit))
        except subprocess.TimeoutExpired:
            kill_tree(p)
            p.wait()
            code = "timeout"
    return code, round(time.time() - t0, 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--ba", required=True)
    ap.add_argument("--scratch", required=True)
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--limit", type=int, default=600)
    a = ap.parse_args()
    repo = os.path.abspath(a.repo)
    rows = [r for r in csv.DictReader(io.StringIO(git(repo, "show", f"HEAD:{ROWS}").decode("utf-8")))
            if r["kind"] == "branches"]
    addrs = ["%s:%s:%s:%s" % (r["file"], r["line"], r["kind"], r["n"]) for r in rows]
    scores = sorted(glob.glob(os.path.join(repo, CHORALES, "*.mscx")))
    if len(addrs) != 2 or len(scores) != 361 or not os.path.isfile(a.ba):
        sys.stderr.write(f"rows {len(addrs)}, chorales {len(scores)}, batch_analyze found {os.path.isfile(a.ba)}\n")
        return 2
    with open(os.path.join(repo, DRIVERS_CSV), encoding="utf-8", newline="") as f:
        drv = {r["driver"]: r for r in csv.DictReader(f)}
    if any(d not in drv or drv[d]["kind"] != "exe" for d in DRIVERS):
        sys.stderr.write("a driver of the closing count is missing from drivers.csv or is not an exe driver\n")
        return 2
    before = tree_state(repo)
    runs = []

    def chorale(item):
        k, s = item
        folder = os.path.join(a.scratch, "C", "%03d" % k)
        code, sec = run([a.ba, s, os.path.join(folder, "out.json"), "--preset", "Baroque", "--dump-fullspine"],
                        folder, a.limit)
        return ("C", os.path.basename(s), code, sec, folder)

    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, a.k)) as ex:
        runs += list(ex.map(chorale, enumerate(scores, 1)))
    for d in DRIVERS:
        folder = os.path.join(a.scratch, "D", d)
        os.makedirs(os.path.join(folder, "out"), exist_ok=True)
        cmd = (drv[d]["command"].replace("{BA}", a.ba.replace("\\", "/")).replace("{REPO}", repo.replace("\\", "/"))
               .replace("{SCRATCH}", os.path.join(folder, "out").replace("\\", "/")))
        code, sec = run(shlex.split(cmd, posix=True), folder, a.limit)
        runs.append(("D", d, code, sec, folder))
    after = tree_state(repo)
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "runs.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["population", "run", "exit", "seconds"])
        for p, r, c, s, _ in runs:
            w.writerow([p, r, c, s])
    cnt = {(ad, p): [0, 0] for ad in addrs for p in ("C", "D")}
    for p, _, _, _, folder in runs:
        for fn in sorted(glob.glob(os.path.join(folder, "fires", "ba_*.csv"))):
            with open(fn, encoding="utf-8", newline="") as f:
                for r in csv.DictReader(f):
                    if (r["address"], p) in cnt:
                        cnt[(r["address"], p)][0] += int(r["true_count"])
                        cnt[(r["address"], p)][1] += int(r["false_count"])
    with open(os.path.join(a.out, "fires.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["address", "population", "evaluated", "true_count", "false_count", "mixed"])
        for p in ("C", "D"):
            for ad in addrs:
                t, fl = cnt[(ad, p)]
                w.writerow([ad, p, t + fl, t, fl, 1 if t and fl else 0])
    bad = sum(c != "0" for _, _, c, _, _ in runs)
    print(f"p4 closing runs: C {sum(p == 'C' for p, *_ in runs)}, D {sum(p == 'D' for p, *_ in runs)}, "
          f"non-zero or timed out {bad}; working tree {'unchanged' if before == after else 'CHANGED'}")
    return 0 if before == after else 3


if __name__ == "__main__":
    sys.exit(main())
