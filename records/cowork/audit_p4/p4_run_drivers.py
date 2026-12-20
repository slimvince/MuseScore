#!/usr/bin/env python3
"""p4_run_drivers.py: run the drivers of the P4 run over the audit's portions 4 to 7, K at once (written 2026-12-20).

Each line of drivers.csv (`driver,kind,command,after,minutes,covers,reason`) is one process:
  kind python   `command` is a Python program and its arguments (`-m <module> ...` allowed); it runs as
                `<this python> -P p4_pybranch.py --rows <the two row lists> --out <scratch>/<driver>/py.csv -- <command>`;
  kind exe      `command` is batch_analyze and its arguments, run as given.
In `command`, `{BA}` is the batch_analyze executable, `{SCRATCH}` the driver's own scratch folder
(<scratch>/<driver>/out, made empty first), `{REPO}` the repository's root; paths use forward slashes; the command
is split as a POSIX shell would split it (quotes kept together), and no shell runs it. Every process gets the
environment variable AUDIT_P4_FIRE_OUT=<scratch>/<driver>/fires, where the counter compiled into batch_analyze
writes one ba_<pid>.csv per batch_analyze process. (A Python program runs with -P, not -I, so that the packages
installed for the user, which the tools import, stay on the path; -P keeps the current folder off it.) A driver starts when every driver its `after` names (`;`-joined; empty when none) has
ended. A driver that runs longer than twice its `minutes` is stopped, with every process it started (`taskkill /T`
on Windows, its process group elsewhere), and recorded as timed out; a stopped driver leaves no py.csv and may leave
no ba_<pid>.csv, so its rows get no count from it.

Run from the repository's root:
    python -I p4_run_drivers.py --drivers <drivers.csv> --scratch <folder> --k <K> --ba <batch_analyze.exe>
It writes <scratch>/driver_runs.csv (`driver,exit,seconds,timed_out,ba_dumps`) and each driver's output into
<scratch>/<driver>/log.txt. `git status --porcelain` is taken before and after: a difference means a driver wrote
into the working tree, and the script prints each changed path and exits 3. Exit 2 on a malformed drivers.csv or a
cycle in `after`; otherwise 0 (a driver's own non-zero exit is recorded, not an error of this script).
"""
import argparse
import csv
import os
import shlex
import shutil
import subprocess
import sys
import threading
import time

HEAD = ["driver", "kind", "command", "after", "minutes", "covers", "reason"]
HERE = os.path.dirname(os.path.abspath(__file__))
ROWLISTS = ["tools/audit/specaudit/bundle47_rows.csv", "tools/audit/specaudit/bundle47_catchup_rows.csv"]


def status():
    return subprocess.run(["git", "status", "--porcelain", "--untracked-files=all"], capture_output=True,
                          text=True).stdout.splitlines()


def kill_tree(p):
    """Stop a timed-out driver and every process it started (a batch_analyze a Python driver runs, for one)."""
    if os.name == "nt":
        subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], capture_output=True)
    else:
        import signal
        try:
            os.killpg(p.pid, signal.SIGKILL)
        except OSError:
            pass
    try:
        p.wait(timeout=60)
    except subprocess.TimeoutExpired:
        p.kill()
        p.wait()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--drivers", required=True)
    ap.add_argument("--scratch", required=True)
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--ba", required=True)
    a = ap.parse_args()
    with open(a.drivers, encoding="utf-8", newline="") as f:
        rd = csv.reader(f)
        head = next(rd, None)
        if head != HEAD:
            print("p4_run_drivers: drivers.csv header must be " + ",".join(HEAD), file=sys.stderr)
            return 2
        ds = [dict(zip(HEAD, r)) for r in rd if r]
    names = [d["driver"] for d in ds]
    if len(set(names)) != len(names) or any(not n or "/" in n or "\\" in n for n in names):
        print("p4_run_drivers: driver names must be unique folder names", file=sys.stderr)
        return 2
    for d in ds:
        d["deps"] = [x for x in d["after"].split(";") if x]
        if any(x not in names for x in d["deps"]) or d["kind"] not in ("python", "exe"):
            print("p4_run_drivers: driver %s: unknown after or kind" % d["driver"], file=sys.stderr)
            return 2
        try:
            d["limit"] = 2 * 60 * float(d["minutes"])
        except ValueError:
            print("p4_run_drivers: driver %s: minutes is not a number" % d["driver"], file=sys.stderr)
            return 2
    repo = os.getcwd().replace("\\", "/")
    scratch = os.path.abspath(a.scratch)
    before = status()
    done, running, results = set(), {}, {}
    lock = threading.Lock()

    def run(d):
        base = os.path.join(scratch, d["driver"])
        shutil.rmtree(base, ignore_errors=True)
        os.makedirs(os.path.join(base, "out"))
        os.makedirs(os.path.join(base, "fires"))
        cmd = d["command"].replace("{BA}", a.ba.replace("\\", "/")).replace("{SCRATCH}", os.path.join(base, "out").replace("\\", "/")).replace("{REPO}", repo)
        args = shlex.split(cmd, posix=True)
        if d["kind"] == "python":
            args = [sys.executable, "-P", os.path.join(HERE, "p4_pybranch.py"), "--rows", ",".join(ROWLISTS),
                    "--out", os.path.join(base, "py.csv"), "--"] + args
        env = dict(os.environ, AUDIT_P4_FIRE_OUT=os.path.join(base, "fires"))
        t0 = time.time()
        timed = 0
        with open(os.path.join(base, "log.txt"), "w", encoding="utf-8", errors="replace") as log:
            log.write("$ " + " ".join(args) + "\n")
            log.flush()
            try:
                p = subprocess.Popen(args, stdout=log, stderr=subprocess.STDOUT, env=env,
                                     start_new_session=(os.name != "nt"))
                try:
                    code = p.wait(timeout=d["limit"])
                except subprocess.TimeoutExpired:
                    kill_tree(p)
                    code, timed = -1, 1
                    log.write("\ntimed out after %d s: the driver and its child processes were stopped\n" % d["limit"])
            except OSError as e:
                log.write("cannot start: %s\n" % e)
                code = -2
        dumps = len([x for x in os.listdir(os.path.join(base, "fires")) if x.startswith("ba_")])
        with lock:
            results[d["driver"]] = (code, round(time.time() - t0, 1), timed, dumps)

    pending = list(ds)
    threads = {}
    while pending or threads:
        for n, t in list(threads.items()):
            if not t.is_alive():
                t.join()
                del threads[n]
                done.add(n)
        started = False
        for d in list(pending):
            if len(threads) >= a.k:
                break
            if all(x in done for x in d["deps"]):
                t = threading.Thread(target=run, args=(d,))
                t.start()
                threads[d["driver"]] = t
                pending.remove(d)
                started = True
        if not threads and pending and not started:
            print("p4_run_drivers: a cycle in after: " + ", ".join(d["driver"] for d in pending), file=sys.stderr)
            return 2
        time.sleep(0.5)
    with open(os.path.join(scratch, "driver_runs.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["driver", "exit", "seconds", "timed_out", "ba_dumps"])
        for n in names:
            w.writerow([n, *results[n]])
    after = status()
    changed = sorted(set(after) ^ set(before))
    for c in changed:
        print("CHANGED " + c)
    print("p4 drivers: %d run, %d exited 0, %d timed out, %d batch_analyze dumps; working tree %s" % (
        len(names), sum(1 for n in names if results[n][0] == 0), sum(results[n][2] for n in names),
        sum(results[n][3] for n in names), "unchanged" if not changed else "CHANGED"))
    return 3 if changed else 0


if __name__ == "__main__":
    sys.exit(main())
