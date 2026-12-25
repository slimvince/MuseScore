#!/usr/bin/env python3
"""batch_analyze's default is the joint analysis; the old one runs only with --legacy-analysis (fix plan run 12, T).

Run as the other batch_analyze scripts are run:

    python tools/test_batch_analyze_default_arm.py --batch-analyze <exe> --repo-root .

Exit 0 on pass. Every run reads tools/corpus/bwv227.7.xml and writes only into a temporary folder:

1. The output without a mode flag is byte for byte the output with --joint-inference <dir>.
2. --legacy-analysis writes the old analysis's output ("analysisPath": "batch").
3. Every option only the old analysis reads is refused without --legacy-analysis (exit 1, an ERROR line naming
   the flag, no output), run_bach_preset.py's LEGACY_ONLY_OPTIONS among them; so is --legacy-analysis beside
   --joint-inference, and beside --span-study.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_bach_preset as rbp  # noqa: E402  (its list of options that need --legacy-analysis)

# Every option batch_analyze reads for the old analysis only, with an argument where it takes one.
LEGACY_ONLY = [
    ["--dump-regions", "batch"], ["--dump-regions", "notation"], ["--section-level"],
    ["--diagnose-measures", "1"], ["--dump-key-candidates", "0"], ["--dump-cadence-anchor"],
    ["--dump-modulation"], ["--dump-joint-key"], ["--joint-key-wiring"], ["--dump-tonicization"],
    ["--dump-l5"], ["--dump-region-keymargin"], ["--dump-fanout"], ["--decode-keymode"],
    ["--decode-chords"], ["--reachback-ab"], ["--dump-fullspine"],
    ["--dump-fullspine", "--fullspine-no-override"], ["--dump-fullspine", "--fullspine-fire-trace"],
    ["--dump-l6"], ["--dump-progressions"], ["--dump-joint-probe"],
    ["--dump-joint-probe", "--joint-probe-key-menu"], ["--param-override", "no_such_file.txt"],
    ["--ignore-declared-mode"], ["--fullspine-no-override"], ["--chord-topk", "3"], ["--chord-no-membership"],
    ["--chord-no-two-pass"], ["--seq-topk", "3"], ["--key-in-both", "1"], ["--key-leading-tone", "1"],
]


def run(exe: Path, args: list) -> subprocess.CompletedProcess:
    return subprocess.run([str(exe)] + [str(a) for a in args], check=False, capture_output=True, text=True)


def output_of(exe: Path, score: Path, out: Path, flags: list) -> bytes:
    done = run(exe, [score, out, "--preset", "Baroque"] + flags)
    if done.returncode != 0:
        raise AssertionError(f"{flags}: exit {done.returncode}\nstderr:\n{done.stderr}")
    return out.read_bytes()


def refused(exe: Path, args: list, out: Path, naming: str) -> str | None:
    done = run(exe, args)
    errors = [ln for ln in done.stderr.splitlines() if ln.startswith("ERROR: ")]
    if done.returncode != 1 or len(errors) != 1 or naming not in errors[0] or out.exists():
        out.unlink(missing_ok=True)
        return f"exit {done.returncode}, errors {errors}"
    return None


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

    listed = {a for case in LEGACY_ONLY for a in case}
    missing = sorted(set(rbp.LEGACY_ONLY_OPTIONS) - listed)
    if missing:
        problems.append(f"run_bach_preset.LEGACY_ONLY_OPTIONS not checked here: {missing}")

    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp = Path(tmp_dir)
        default = output_of(exe, score, tmp / "default.json", [])
        if json.loads(default)["analysisPath"] != "joint":
            problems.append(f"the default output's analysisPath is {json.loads(default)['analysisPath']!r}, not 'joint'")
        if default != output_of(exe, score, tmp / "joint.json", joint):
            problems.append("the default output differs from the --joint-inference output")
        done = run(exe, [score, tmp / "legacy.json", "--preset", "Baroque", "--legacy-analysis"])
        if done.returncode != 0:
            problems.append(f"--legacy-analysis: exit {done.returncode}: {done.stderr.strip()[:200]}")
        elif json.loads((tmp / "legacy.json").read_bytes())["analysisPath"] != "batch":
            problems.append("--legacy-analysis: the analysisPath is not 'batch'")

        out = tmp / "refused.json"
        for case in LEGACY_ONLY:
            why = refused(exe, [score, out] + case, out, "--legacy-analysis")
            if why:
                problems.append(f"{' '.join(case)} without --legacy-analysis is not refused: {why}")
        why = refused(exe, ["--dump-param-defaults", out], out, "--legacy-analysis")
        if why:
            problems.append(f"--dump-param-defaults without --legacy-analysis is not refused: {why}")
        why = refused(exe, [score, out, "--legacy-analysis"] + joint, out, "--joint-inference")
        if why:
            problems.append(f"--legacy-analysis beside --joint-inference is not refused: {why}")
        request = tmp / "request.json"
        request.write_text('{"mode": "measures"}', encoding="utf-8")
        why = refused(exe, [score, out, "--span-study", request, "--legacy-analysis"], out, "--span-study")
        if why:
            problems.append(f"--legacy-analysis beside --span-study is not refused: {why}")

    for p in problems:
        print(f"FAIL {p}")
    if problems:
        return 1
    print(f"batch_analyze default-arm checks passed ({len(LEGACY_ONLY) + 6})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
