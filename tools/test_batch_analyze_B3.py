#!/usr/bin/env python3
"""Checks for the batch tool's joint render and its command line (run 7 of the fix plan, piece B3).

Run as the other batch_analyze scripts are run:

    python tools/test_batch_analyze_B3.py --repo-root .

Exit 0 on pass; every failed check is printed, then the exit code is 1.

1. H-S-7: the joint render's quality map (jointOursQuality in
   src/composing/analysis/joint/jointrender.cpp) is a copy, value for value, of the Python probe's
   _QUAL_STR (tools/joint_estimator/probe_run.py), the convention the joint corpus was graded under.
   Nothing generates one from the other, so this check ties them: it reads both from source (the
   Python one with ast, without importing the probe) and compares them key for key.

It reads source files only and writes nothing.
"""

from __future__ import annotations

import argparse
import ast
import re
from pathlib import Path

RENDER_CPP = Path("src/composing/analysis/joint/jointrender.cpp")
PROBE_RUN = Path("tools/joint_estimator/probe_run.py")


def python_qual_str(repo_root: Path) -> dict[str, str]:
    """probe_run._QUAL_STR, read with ast (a literal dict)."""
    tree = ast.parse((repo_root / PROBE_RUN).read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "_QUAL_STR" for t in node.targets):
            value = ast.literal_eval(node.value)
            if not isinstance(value, dict):
                raise AssertionError(f"{PROBE_RUN}: _QUAL_STR is not a dict literal")
            return value
    raise AssertionError(f"{PROBE_RUN}: no top-level _QUAL_STR assignment")


def cpp_quality_map(repo_root: Path) -> tuple[dict[str, str], str]:
    """jointOursQuality's kMap and its fallback string, read from the C++ source."""
    text = (repo_root / RENDER_CPP).read_text(encoding="utf-8")
    fn = re.search(r"std::string jointOursQuality\([^)]*\)\s*\{(.*?)\n\}", text, re.S)
    if not fn:
        raise AssertionError(f"{RENDER_CPP}: jointOursQuality's definition not found")
    body = fn.group(1)
    table = re.search(r"kMap\s*=\s*\{(.*?)\};", body, re.S)
    if not table:
        raise AssertionError(f"{RENDER_CPP}: jointOursQuality's kMap initializer not found")
    pairs = re.findall(r'\{\s*"([^"]*)"\s*,\s*"([^"]*)"\s*\}', table.group(1))
    mapping = dict(pairs)
    if len(mapping) != len(pairs):
        raise AssertionError(f"{RENDER_CPP}: kMap names a key twice")
    fallback = re.search(r'std::string\("([^"]*)"\)', body)
    return mapping, (fallback.group(1) if fallback else "")


def check_quality_map(repo_root: Path) -> None:
    py = python_qual_str(repo_root)
    cpp, fallback = cpp_quality_map(repo_root)
    problems = []
    for key in sorted(set(py) | set(cpp)):
        if key not in cpp:
            problems.append(f"{key!r}: in _QUAL_STR ({py[key]!r}) but not in jointOursQuality")
        elif key not in py:
            problems.append(f"{key!r}: in jointOursQuality ({cpp[key]!r}) but not in _QUAL_STR")
        elif py[key] != cpp[key]:
            problems.append(f"{key!r}: jointOursQuality {cpp[key]!r} != _QUAL_STR {py[key]!r}")
    if fallback != "Unknown":
        problems.append(f"jointOursQuality's fallback is {fallback!r}, not 'Unknown'")
    if problems:
        raise AssertionError("quality map drift (H-S-7):\n  " + "\n  ".join(problems))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", required=True)
    args = parser.parse_args()
    repo_root = Path(args.repo_root).resolve()

    checks = [("H-S-7 quality map", lambda: check_quality_map(repo_root))]
    failed = 0
    for name, check in checks:
        try:
            check()
            print(f"PASS {name}")
        except AssertionError as exc:
            failed += 1
            print(f"FAIL {name}: {exc}")
    if failed:
        print(f"{failed} of {len(checks)} checks failed")
        return 1
    print(f"all {len(checks)} checks passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
