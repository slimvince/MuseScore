#!/usr/bin/env python3
"""batch_analyze runs the joint analysis, with or without --joint-inference (fix plan run 12, T; run 14).

Run as the other batch_analyze scripts are run:

    python tools/test_batch_analyze_default_arm.py --batch-analyze <exe> --repo-root .

Exit 0 on pass. Every run reads tools/corpus/bwv227.7.xml and writes only into a temporary folder. The
output without a mode flag is the joint analysis's ("analysisPath": "joint"), and is byte for byte the output
with --joint-inference <dir>.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from pathlib import Path


def run(exe: Path, args: list) -> subprocess.CompletedProcess:
    return subprocess.run([str(exe)] + [str(a) for a in args], check=False, capture_output=True, text=True)


def output_of(exe: Path, score: Path, out: Path, flags: list) -> bytes:
    done = run(exe, [score, out, "--preset", "Baroque"] + flags)
    if done.returncode != 0:
        raise AssertionError(f"{flags}: exit {done.returncode}\nstderr:\n{done.stderr}")
    return out.read_bytes()


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch-analyze", required=True)
    parser.add_argument("--repo-root", required=True)
    args = parser.parse_args()
    exe = Path(args.batch_analyze).resolve()
    repo = Path(args.repo_root).resolve()
    score = repo / "tools" / "corpus" / "bwv227.7.xml"
    joint = ["--joint-inference", repo / "tools" / "joint_estimator"]
    problems = []

    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp = Path(tmp_dir)
        default = output_of(exe, score, tmp / "default.json", [])
        if json.loads(default)["analysisPath"] != "joint":
            problems.append(f"the default output's analysisPath is {json.loads(default)['analysisPath']!r}, not 'joint'")
        if default != output_of(exe, score, tmp / "joint.json", joint):
            problems.append("the default output differs from the --joint-inference output")

    for p in problems:
        print(f"FAIL {p}")
    if problems:
        return 1
    print("batch_analyze default-arm checks passed (2)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
