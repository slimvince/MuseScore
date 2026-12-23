#!/usr/bin/env python3
"""run_span_study.py — run a job list of batch_analyze --span-study at most K at once (run 8, piece S).

usage: python run_span_study.py --exe EXE --jobs JOBS.tsv [JOBS2.tsv ...] --k K --log LOG.tsv [--threads 1] [--resume]

JOBS.tsv: one job per line, "score<TAB>request<TAB>output". Each job is
    EXE <score> <output> --span-study <request>
with MUSE_JOINT_DECODE_THREADS set to --threads (act 6: 1) unless --threads 0 (left unset), and
QT_QPA_PLATFORM=offscreen unless the caller set it (run_bach_preset's headless environment; run 7's piece L
measured the output unchanged by it and by a direct launch). No job is killed by this script: each
ends at the flag's own caps. --resume skips a job whose output already ends with an "end" or "truncated"
line. LOG.tsv gets one line per job: output, exit code, start, end, wall seconds, K, threads.
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import subprocess
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def finished(out: Path) -> bool:
    if not out.exists():
        return False
    lines = [x for x in out.read_text(encoding="utf-8").splitlines() if x.strip()]
    if not lines:
        return False
    try:
        return json.loads(lines[-1]).get("type") in ("end", "truncated")
    except ValueError:
        return False


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--exe", required=True)
    ap.add_argument("--jobs", required=True, nargs="+", help="one or more job lists, run as one queue")
    ap.add_argument("--k", type=int, required=True)
    ap.add_argument("--log", required=True)
    ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("--resume", action="store_true")
    args = ap.parse_args()

    jobs = [ln.rstrip("\r\n").split("\t") for f in args.jobs
            for ln in Path(f).read_text(encoding="utf-8").splitlines() if ln.strip()]
    env = dict(os.environ)
    env.setdefault("QT_QPA_PLATFORM", "offscreen")
    if args.threads > 0:
        env["MUSE_JOINT_DECODE_THREADS"] = str(args.threads)
    else:
        env.pop("MUSE_JOINT_DECODE_THREADS", None)
    lock = threading.Lock()
    log = Path(args.log)
    log.parent.mkdir(parents=True, exist_ok=True)

    def one(job):
        score, req, out = job
        outp = Path(out)
        if args.resume and finished(outp):
            return
        outp.parent.mkdir(parents=True, exist_ok=True)
        t0 = time.perf_counter()
        start = datetime.datetime.now().isoformat(timespec="seconds")
        r = subprocess.run([args.exe, score, out, "--span-study", req], env=env, capture_output=True, text=True)
        wall = time.perf_counter() - t0
        end = datetime.datetime.now().isoformat(timespec="seconds")
        if r.stderr:
            outp.with_suffix(".stderr.txt").write_text(r.stderr, encoding="utf-8")
        with lock:
            with log.open("a", encoding="utf-8") as fh:
                fh.write(f"{out}\t{r.returncode}\t{start}\t{end}\t{wall:.1f}\t{args.k}\t{args.threads}\n")

    with ThreadPoolExecutor(max_workers=args.k) as pool:
        list(pool.map(one, jobs))
    print(f"{len(jobs)} jobs done; log {log}")


if __name__ == "__main__":
    main()
