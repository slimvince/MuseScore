#!/usr/bin/env python3
"""Regression checks for batch_analyze smoke scenarios, on its default (joint) output.

1. Windows backslash-path MSCX loading remains functional (loads, returns valid JSON).
2. MusicXML loading remains functional (loads, returns valid JSON).
"""

from __future__ import annotations

import argparse
import json
import subprocess
import tempfile
from pathlib import Path


def run_batch_analyze(batch_analyze: Path, input_path: str, output_path: Path,
                      preset: str = "Standard") -> dict:
    completed = subprocess.run(
        [str(batch_analyze), input_path, str(output_path), "--preset", preset],
        check=False,
        capture_output=True,
        text=True,
    )
    if completed.returncode != 0:
        raise AssertionError(
            f"batch_analyze failed for {input_path}\n"
            f"stdout:\n{completed.stdout}\n"
            f"stderr:\n{completed.stderr}"
        )
    with output_path.open(encoding="utf-8") as handle:
        return json.load(handle)


def assert_load_result(data: dict, expected_source: str) -> None:
    """Assert that a score loaded successfully and returned a valid JSON structure."""
    if data.get("source") != expected_source:
        raise AssertionError(f"Unexpected source: {data.get('source')!r} != {expected_source!r}")
    if "regions" not in data:
        raise AssertionError(f"Missing 'regions' key in output for {expected_source}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch-analyze", required=True)
    parser.add_argument("--repo-root", required=True)
    args = parser.parse_args()

    batch_analyze = Path(args.batch_analyze)
    repo_root = Path(args.repo_root)

    mscx_path = repo_root / "src" / "composing" / "tests" / "data" / "mono_smoke_test.mscx"
    musicxml_path = repo_root / "src" / "composing" / "tests" / "data" / "mono_smoke_test.musicxml"

    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp = Path(tmp_dir)

        # Regression 1: Windows backslash paths for MSCX should load without crashing.
        mscx_output = tmp / "mono_smoke_test_mscx.json"
        mscx_input = str(mscx_path)
        if "\\" not in mscx_input:
            mscx_input = mscx_input.replace("/", "\\")
        mscx_data = run_batch_analyze(batch_analyze, mscx_input, mscx_output,
                                      preset="Standard")
        assert_load_result(mscx_data, "mono_smoke_test.mscx")

        # Regression 2: MusicXML loading should succeed and return a valid structure.
        musicxml_output = tmp / "mono_smoke_test_musicxml.json"
        musicxml_data = run_batch_analyze(batch_analyze, str(musicxml_path), musicxml_output,
                                          preset="Standard")
        assert_load_result(musicxml_data, "mono_smoke_test.musicxml")

    print("batch_analyze regressions passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())