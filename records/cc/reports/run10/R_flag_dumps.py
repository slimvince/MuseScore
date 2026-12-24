#!/usr/bin/env python3
"""The ten diagnostic flags of batch_analyze on the 20 chorales (fix plan run 10, piece R; OI-432).

One process per flag and score, launched through Git Bash with run_bach_preset.py's own path and
environment helpers (the launch the corpus passes use), but keeping the exit code, which its
_run_batch_analyze does not return:

    <exe> <score.xml> <out>/<flag>/<stem>.json --preset Baroque --<flag> [<argument>]

Arguments the flags need, read from the MusicXML so that they do not depend on the program run:
  diagnose-measures    every number from 0 to the score's measure count (0, and the count itself on a
                       score with a pickup, are borne by no measure: both programs write a stub);
  dump-key-candidates  every quarter tick (480) from 0 up to, not including, the score's end tick.
The other eight take none. --joint-inference is never passed.

Outputs: <out>/<flag>/<stem>.json (the only files the comparison reads), <out>/_stderr/<flag>/<stem>.txt,
<out>/_run_record.json (program and its sha256, flags, arguments, inputs' sha256, exit codes, wall times).
An <out> that already holds outputs for a flag to be run is refused.

Exit 0: every process exited 0 and every output parses; 1 otherwise.

Usage:
    python R_flag_dumps.py --exe <batch_analyze.exe> --out-dir <folder> --processes <n>
           [--flags dump-fullspine,...] [--sample <list>] [--corpus-dir <folder>] [--first N]
           [--repo-root C:/s/MS] [--timeout 300] [--quota-file <quota.json> --quota-key R]
"""
from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import argparse
import concurrent.futures
import datetime
import hashlib
import json
import os
import subprocess
import threading
import time
import xml.etree.ElementTree as ET
from pathlib import Path

SCRATCH = Path(__file__).resolve().parent.parent
FLAGS = ("dump-fullspine", "decode-keymode", "decode-chords", "reachback-ab", "diagnose-measures",
         "dump-key-candidates", "dump-region-keymargin", "dump-vl", "dump-fanout", "dump-joint-probe")
PRESET = "Baroque"
TICKS_PER_QUARTER = 480
PROBE_ENV = "MU_KEY_COLLECTION_PROBE"   # set => the tool also writes <out>.probe.json


def sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def score_extent(path: Path):
    """(measure count, end tick) of the first part."""
    part = ET.parse(path).getroot().find("part")
    divisions, tick, count = 1, 0, 0
    for measure in part.findall("measure"):
        count += 1
        cursor = longest = 0
        for el in measure:
            if el.tag == "attributes" and el.find("divisions") is not None:
                divisions = int(el.findtext("divisions"))
            elif el.tag == "note" and el.find("chord") is None and el.find("grace") is None:
                cursor += int(el.findtext("duration") or 0)
            elif el.tag == "backup":
                cursor -= int(el.findtext("duration"))
            elif el.tag == "forward":
                cursor += int(el.findtext("duration"))
            longest = max(longest, cursor)
        tick += round(longest * TICKS_PER_QUARTER / divisions)
    return count, tick


def flag_argument(flag: str, extent) -> str:
    count, end = extent
    if flag == "diagnose-measures":
        return ",".join(str(n) for n in range(0, count + 1))
    if flag == "dump-key-candidates":
        return ",".join(str(t) for t in range(0, end, TICKS_PER_QUARTER))
    return ""


class Gate:
    """Starts a process only while fewer than min(processes, quota) run; the quota file is read each time."""

    def __init__(self, processes, quota_file, quota_key):
        self.processes, self.file, self.key = processes, quota_file, quota_key
        self.running, self.lock = 0, threading.Lock()

    def limit(self):
        if not self.file:
            return self.processes
        try:
            return min(self.processes, int(json.loads(Path(self.file).read_text(encoding="utf-8"))[self.key]))
        except (OSError, ValueError, KeyError):
            return 0   # unreadable while it is being rewritten: wait, start nothing

    def __enter__(self):
        while True:
            with self.lock:
                if self.running < self.limit():
                    self.running += 1
                    return self
            time.sleep(15 if self.file else 0.05)

    def __exit__(self, *_):
        with self.lock:
            self.running -= 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--exe", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--processes", required=True, type=int)
    ap.add_argument("--flags", default=",".join(FLAGS), help="comma-separated subset of: " + ", ".join(FLAGS))
    ap.add_argument("--sample", default=str(SCRATCH / "F" / "sample20.txt"))
    ap.add_argument("--corpus-dir", default=str(SCRATCH / "F" / "sample20_corpus"))
    ap.add_argument("--first", type=int, default=0)
    ap.add_argument("--repo-root", default="C:/s/MS", help="its tools/run_bach_preset.py gives the launch helpers")
    ap.add_argument("--timeout", type=int, default=300)
    ap.add_argument("--quota-file")
    ap.add_argument("--quota-key", default="R")
    args = ap.parse_args()

    exe, out_dir, corpus = (Path(p.rstrip("\r")).resolve() for p in (args.exe, args.out_dir, args.corpus_dir))
    flags = [f.strip().lstrip("-") for f in args.flags.split(",") if f.strip()]
    unknown = [f for f in flags if f not in FLAGS]
    if unknown or args.processes < 1 or not exe.is_file():
        ap.error(f"unknown flags {unknown}, or --processes below 1, or no program at {exe}")
    stems = [s.strip() for s in Path(args.sample.rstrip("\r")).read_text(encoding="utf-8").splitlines() if s.strip()]
    if args.first:
        stems = stems[:args.first]
    missing = [s for s in stems if not (corpus / f"{s}.xml").is_file()]
    if missing or not stems:
        ap.error(f"no score for {missing} in {corpus}, or an empty sample")
    for flag in flags:
        if list((out_dir / flag).glob("*.json")):
            ap.error(f"{out_dir / flag} already holds outputs; give an empty folder")
        (out_dir / flag).mkdir(parents=True, exist_ok=True)
        (out_dir / "_stderr" / flag).mkdir(parents=True, exist_ok=True)

    sys.path.insert(0, str(Path(args.repo_root) / "tools"))
    import run_bach_preset as rbp
    bash = rbp._find_git_bash()
    env = rbp._qt_subprocess_env()
    env.pop(PROBE_ENV, None)
    if not bash:
        ap.error("no Git Bash (the program must be launched through it on Windows)")

    extents = {s: score_extent(corpus / f"{s}.xml") for s in stems}
    gate = Gate(args.processes, args.quota_file, args.quota_key)

    def run_one(job):
        flag, stem = job
        out = out_dir / flag / f"{stem}.json"
        arg = flag_argument(flag, extents[stem])
        cmd = (f'{rbp._to_unix_path(exe)} "{rbp._to_win_path(corpus / (stem + ".xml"))}" "{rbp._to_win_path(out)}"'
               f' --preset {PRESET} --{flag}{" " + arg if arg else ""}')
        with gate:
            t0 = time.perf_counter()
            try:
                r = subprocess.run([str(bash), "-c", cmd], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE,
                                   timeout=args.timeout, env=env)
                code, err = r.returncode, r.stderr
            except subprocess.TimeoutExpired as exc:
                code, err = "timed out", exc.stderr or b""
            secs = time.perf_counter() - t0
        (out_dir / "_stderr" / flag / f"{stem}.txt").write_bytes(err)
        try:
            json.loads(out.read_text(encoding="utf-8"))
            state = "parses"
        except OSError:
            state = "no output"
        except ValueError as exc:
            state = f"does not parse: {exc}"
        return {"flag": flag, "stem": stem, "argument": arg, "exit": code, "output": state,
                "wallSeconds": round(secs, 3), "stderrBytes": len(err)}

    started = datetime.datetime.now().isoformat(timespec="seconds")
    t_all = time.perf_counter()
    runs = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.processes) as pool:
        for r in pool.map(run_one, [(f, s) for f in flags for s in stems]):
            runs.append(r)
            print(f"  {r['flag']:<22} {r['stem']:<10} exit {r['exit']}  {r['output']}  {r['wallSeconds']:.2f} s",
                  flush=True)
    wall = time.perf_counter() - t_all
    per_flag = {f: {"processes": sum(r["flag"] == f for r in runs),
                    "wallSeconds": round(sum(r["wallSeconds"] for r in runs if r["flag"] == f), 1)} for f in flags}
    record = {"command": "R_flag_dumps.py (fix plan run 10, piece R)", "started": started,
              "wallSecondsTotal": round(wall, 1), "processes": args.processes, "quotaFile": args.quota_file,
              "exe": {"path": str(exe), "size": exe.stat().st_size, "sha256": sha256_of(exe)},
              "preset": PRESET, "flags": flags, "perFlag": per_flag,
              "inputs": {s: sha256_of(corpus / f"{s}.xml") for s in stems}, "runs": runs}
    # one record per call, so a later call for other flags into the same folder keeps the earlier one
    name = "_run_record.json" if flags == list(FLAGS) else f"_run_record_{'+'.join(flags)}.json"
    (out_dir / name[:120]).write_text(json.dumps(record, indent=1), encoding="utf-8")
    bad = [r for r in runs if r["exit"] != 0 or r["output"] != "parses"]
    print(f"\n{len(runs) - len(bad)} of {len(runs)} runs good; wall {wall:.1f} s with {args.processes} process(es)")
    for f in flags:
        print(f"  {f:<22} {per_flag[f]['wallSeconds']:8.1f} s")
    for r in bad:
        print(f"NOT OK: {r['flag']} {r['stem']}: exit {r['exit']}, {r['output']}", file=sys.stderr)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
