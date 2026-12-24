#!/usr/bin/env python3
"""B1-1's neutrality on the 20 chorales, one process at a time (rule 10: quota.json key "B" read before each).

usage: python prove_b1_1.py --new <batch_analyze.exe> --out <folder>
  joint    --preset Baroque --joint-inference over the 20, against act 2's baseline F/start/baroque
  legacy   the legacy dump flags over the 20, against --legacy-baseline (R_legacy_dump.py's folder), if given
  menu     --dump-joint-probe --joint-probe-key-menu on two chorales, new against the start build (bin/)
  study    --span-study growth and facts on four chorales, new against the start build, fields ending in Ms removed
Exit 0 iff nothing differs.
"""
import argparse
import io
import json
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
SP = Path(__file__).resolve().parent.parent
sys.path.insert(0, "C:/s/MS/tools")
import run_bach_preset as rbp  # noqa: E402

CORPUS = SP / "F" / "sample20_corpus"
START = SP / "bin" / "batch_analyze.exe"
JOINT = "--joint-inference C:/s/MS/tools/joint_estimator"
LEGACY = "--dump-cadence-anchor --dump-tonicization --dump-l5 --dump-modulation --dump-joint-key"


def wait_quota():
    q = SP / "load" / "quota.json"
    while True:
        try:
            if json.loads(q.read_text(encoding="utf-8")).get("B", 0) >= 1:
                return
        except ValueError:
            pass   # being rewritten
        time.sleep(15)


def lf(p):
    return p.read_bytes().replace(b"\r\n", b"\n")


def drop_ms(v):
    if isinstance(v, dict):
        return {k: drop_ms(x) for k, x in v.items() if not k.endswith("Ms")}
    if isinstance(v, list):
        return [drop_ms(x) for x in v]
    return v


def lines(p):
    return [drop_ms(json.loads(x)) for x in p.read_text(encoding="utf-8").splitlines() if x.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--new", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--legacy-baseline")
    a = ap.parse_args()
    out = Path(a.out)
    new = Path(a.new)
    stems = [s.strip() for s in (SP / "F" / "sample20.txt").read_text(encoding="utf-8").splitlines() if s.strip()]
    bad = 0

    def run(exe, stem, dst, extra, preset="Baroque"):
        wait_quota()
        dst.parent.mkdir(parents=True, exist_ok=True)
        diag = io.StringIO()
        t0 = time.perf_counter()
        ok = rbp._run_batch_analyze(exe, CORPUS / f"{stem}.xml", dst, preset, diag_fh=diag, extra_args=extra,
                                    timeout=3600)
        if not ok or not dst.is_file():
            print("FAILED", stem, extra, diag.getvalue()[-400:])
        return time.perf_counter() - t0

    def verdict(what, same):
        nonlocal bad
        bad += 0 if same else 1
        print(f"  {'same' if same else 'DIFFERENT'}  {what}", flush=True)

    t0 = time.perf_counter()
    for s in stems:
        dst = out / "joint" / f"{s}.ours.json"
        run(new, s, dst, JOINT)
        base = SP / "F" / "start" / "baroque" / f"{s}.ours.json"
        verdict(f"joint {s}", dst.is_file() and lf(dst) == lf(base))
    print(f"joint: {time.perf_counter() - t0:.0f} s", flush=True)

    if a.legacy_baseline:
        t0 = time.perf_counter()
        for s in stems:
            dst = out / "legacy" / f"{s}.ours.json"
            run(new, s, dst, LEGACY)
            verdict(f"legacy {s}", dst.is_file() and lf(dst) == lf(Path(a.legacy_baseline) / f"{s}.ours.json"))
        print(f"legacy: {time.perf_counter() - t0:.0f} s", flush=True)

    t0 = time.perf_counter()
    for s in stems[:2]:
        pair = []
        for tag, exe in (("start", START), ("new", new)):
            dst = out / f"menu_{tag}" / f"{s}.json"
            run(exe, s, dst, "--dump-joint-probe --joint-probe-key-menu")
            pair.append(dst)
        verdict(f"menu {s} ({pair[0].stat().st_size} bytes)", lf(pair[0]) == lf(pair[1])
                and b"jointKeyMenu" in lf(pair[0]))
    print(f"menu: {time.perf_counter() - t0:.0f} s", flush=True)

    t0 = time.perf_counter()
    for s in (stems[0], stems[1], stems[6], stems[9]):
        for mode in ("facts", "growth"):
            req = out / "req" / f"{s}.{mode}.json"
            req.parent.mkdir(parents=True, exist_ok=True)
            req.write_text(json.dumps({"mode": mode, "selections": [
                {"lo": 3, "hi": 3, "steps": [1, 2]}, {"lo": 5, "hi": 6, "steps": [1]}]}), encoding="utf-8")
            pair = []
            for tag, exe in (("start", START), ("new", new)):
                dst = out / f"study_{tag}" / f"{s}.{mode}.jsonl"
                run_study(exe, CORPUS / f"{s}.xml", dst, req)
                pair.append(lines(dst))
            verdict(f"study {mode} {s} ({len(pair[0])} lines)", pair[0] == pair[1] and pair[0][-1]["type"] == "end")
    print(f"study: {time.perf_counter() - t0:.0f} s", flush=True)
    print("RESULT:", "EQUAL" if bad == 0 else f"{bad} DIFFERENT")
    return 0 if bad == 0 else 1


def run_study(exe, score, dst, req):
    import subprocess
    wait_quota()
    dst.parent.mkdir(parents=True, exist_ok=True)
    env = rbp._qt_subprocess_env()
    r = subprocess.run([str(exe), str(score), str(dst), "--span-study", str(req)], env=env, capture_output=True,
                       text=True)
    if r.returncode != 0:
        print("study exit", r.returncode, r.stderr[-400:])


if __name__ == "__main__":
    raise SystemExit(main())
