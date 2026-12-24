#!/usr/bin/env python3
"""Compare two folders of R's legacy dump outputs (fix plan run 9, piece R; OI-432).

Given two output folders (each written by R_legacy_dump.py, or any folder of <stem>.ours.json), it
compares file by file and section by section, after rule 12's removals:

  * the same set of <stem>.ours.json names (a name on one side only is a difference);
  * per file, the bytes after CRLF->LF, with the timing fields R_legacy_dump.TIMING_FIELDS removed
    (that list is empty: the legacy writeJson output carries no timing field, so the comparison is
    byte for byte; were it not empty, the files would be compared as parsed JSON with those keys
    removed at every depth);
  * when two files differ, per top-level section -- the ordinary output's keys (source, preset,
    analysisPath, detectedKey, keyConfidence, regions) and the five appended sections (cadenceAnchor,
    modulation, jointKey, tonicizations, l5) -- each differing section with the number of differing
    values and an excerpt (the first few differing paths, with both values). A file whose bytes
    differ while every section parses equal is listed as a byte-only difference (number formatting
    or white space), with the first differing line.

If both folders carry _run_record.json, the scores' input sha256 are compared too (a difference
there means the two runs did not read the same scores, and is listed first), and the two runs'
flags and presets are shown.

--only-common-sections compares only the sections both files carry (for checking the ordinary part
of a dump output against a legacy pass's .ours.json, which has no appended section); --only-a-names
compares only the files folder A holds (B may be a whole corpus pass).

Exit 0: no difference; 1: at least one difference; 2: a folder is missing or a file does not parse.

Usage:
    python R_compare_dumps.py <folder A> <folder B> [--report <file.md>] [--only-common-sections]
           [--only-a-names] [--max-excerpts 5]
"""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import argparse
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from R_legacy_dump import ORDINARY_KEYS, OUTPUT_SUFFIX, SECTIONS, TIMING_FIELDS  # noqa: E402  (one home)

SECTION_ORDER = tuple(ORDINARY_KEYS) + tuple(key for key, _, _ in SECTIONS)
EXCERPT_CHARS = 120


def lf_bytes(path: Path) -> bytes:
    return path.read_bytes().replace(b"\r\n", b"\n")


def strip_timing(value):
    """@p value with every key named in TIMING_FIELDS removed, at every depth."""
    if isinstance(value, dict):
        return {k: strip_timing(v) for k, v in value.items() if k not in TIMING_FIELDS}
    if isinstance(value, list):
        return [strip_timing(v) for v in value]
    return value


def short(value) -> str:
    text = json.dumps(value, ensure_ascii=False)
    return text if len(text) <= EXCERPT_CHARS else text[:EXCERPT_CHARS - 3] + "..."


def leaf_diffs(a, b, path: str, out: list) -> None:
    """Append (path, a value, b value) for every differing value under @p path."""
    if isinstance(a, dict) and isinstance(b, dict):
        for k in list(a) + [k for k in b if k not in a]:
            if k not in a:
                out.append((f"{path}.{k}", "<absent>", b[k]))
            elif k not in b:
                out.append((f"{path}.{k}", a[k], "<absent>"))
            else:
                leaf_diffs(a[k], b[k], f"{path}.{k}", out)
        return
    if isinstance(a, list) and isinstance(b, list):
        for i in range(max(len(a), len(b))):
            if i >= len(a):
                out.append((f"{path}[{i}]", "<absent>", b[i]))
            elif i >= len(b):
                out.append((f"{path}[{i}]", a[i], "<absent>"))
            else:
                leaf_diffs(a[i], b[i], f"{path}[{i}]", out)
        return
    if a != b or type(a) is not type(b):
        out.append((path, a, b))


def first_differing_line(a: bytes, b: bytes) -> str:
    la, lb = a.split(b"\n"), b.split(b"\n")
    for i in range(max(len(la), len(lb))):
        x = la[i] if i < len(la) else b"<absent>"
        y = lb[i] if i < len(lb) else b"<absent>"
        if x != y:
            return (f"line {i + 1}: A {x.decode('utf-8', 'replace')[:EXCERPT_CHARS]!r} | "
                    f"B {y.decode('utf-8', 'replace')[:EXCERPT_CHARS]!r}")
    return "no differing line"


def compare_file(pa: Path, pb: Path, only_common: bool, max_excerpts: int):
    """[(section, summary, [excerpt lines])] for one stem; [] when equal. Raises ValueError on a parse error."""
    ba, bb = lf_bytes(pa), lf_bytes(pb)
    if not TIMING_FIELDS and not only_common and ba == bb:
        return []
    da = strip_timing(json.loads(ba.decode("utf-8")))
    db = strip_timing(json.loads(bb.decode("utf-8")))
    keys = [k for k in SECTION_ORDER if k in da or k in db]
    keys += [k for k in list(da) + list(db) if k not in keys]
    seen = set()
    diffs = []
    for key in keys:
        if key in seen:
            continue
        seen.add(key)
        if key not in da or key not in db:
            if only_common:
                continue
            side = "A" if key in da else "B"
            diffs.append((key, f"section only in {side}", []))
            continue
        found = []
        leaf_diffs(da[key], db[key], key, found)
        if found:
            excerpts = [f"{p}: A {short(x)} | B {short(y)}" for p, x, y in found[:max_excerpts]]
            diffs.append((key, f"{len(found)} differing value(s)", excerpts))
    if not diffs and not only_common and not TIMING_FIELDS and ba != bb:
        diffs.append(("(bytes)", "bytes differ, every section parses equal", [first_differing_line(ba, bb)]))
    return diffs


def load_record(folder: Path):
    p = folder / "_run_record.json"
    if not p.is_file():
        return None
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except ValueError:
        return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("folder_a")
    ap.add_argument("folder_b")
    ap.add_argument("--report", help="also write the result to this markdown file")
    ap.add_argument("--only-common-sections", action="store_true",
                    help="compare only the sections both files carry")
    ap.add_argument("--only-a-names", action="store_true",
                    help="compare only the files folder A holds (B may hold more, e.g. a whole legacy pass)")
    ap.add_argument("--max-excerpts", type=int, default=5, help="differing paths shown per section")
    args = ap.parse_args()

    a, b = Path(args.folder_a.rstrip("\r")), Path(args.folder_b.rstrip("\r"))
    for f in (a, b):
        if not f.is_dir():
            print(f"ERROR: no folder {f}", file=sys.stderr)
            return 2

    lines = [f"# R_compare_dumps: A = `{a}`, B = `{b}`", ""]
    lines.append(f"Removed before comparing (rule 12, timing fields): {list(TIMING_FIELDS) or 'none'}; "
                 f"CRLF->LF on both sides; sections compared: "
                 f"{'only those both files carry' if args.only_common_sections else 'all'}.")
    lines.append("")
    n_diff = 0
    bad = False

    ra, rb = load_record(a), load_record(b)
    if ra and rb:
        lines.append(f"A: exe `{ra['exe']['path']}` sha256 {ra['exe']['sha256'][:16]}..., preset {ra['preset']}, "
                     f"flags {' '.join(ra['flags'])}")
        lines.append(f"B: exe `{rb['exe']['path']}` sha256 {rb['exe']['sha256'][:16]}..., preset {rb['preset']}, "
                     f"flags {' '.join(rb['flags'])}")
        if (ra["preset"], ra["flags"]) != (rb["preset"], rb["flags"]):
            lines.append("DIFFERENCE (runs): the two runs used different presets or flags")
            n_diff += 1
        for stem in sorted(set(ra["inputs"]) & set(rb["inputs"])):
            if ra["inputs"][stem] != rb["inputs"][stem]:
                lines.append(f"DIFFERENCE (input): {stem}: the two runs read different scores (sha256)")
                n_diff += 1
        lines.append("")

    names_a = {p.name for p in a.glob(f"*{OUTPUT_SUFFIX}")}
    names_b = {p.name for p in b.glob(f"*{OUTPUT_SUFFIX}")}
    if args.only_a_names:
        names_b &= names_a
    for name in sorted(names_a - names_b):
        lines.append(f"DIFFERENCE: {name[:-len(OUTPUT_SUFFIX)]} | (file) | only in A")
        n_diff += 1
    for name in sorted(names_b - names_a):
        lines.append(f"DIFFERENCE: {name[:-len(OUTPUT_SUFFIX)]} | (file) | only in B")
        n_diff += 1

    common = sorted(names_a & names_b)
    files_differing = 0
    for name in common:
        stem = name[:-len(OUTPUT_SUFFIX)]
        try:
            diffs = compare_file(a / name, b / name, args.only_common_sections, args.max_excerpts)
        except (ValueError, UnicodeDecodeError) as exc:
            lines.append(f"ERROR: {stem}: does not parse: {exc}")
            bad = True
            continue
        if diffs:
            files_differing += 1
        for section, summary, excerpts in diffs:
            lines.append(f"DIFFERENCE: {stem} | {section} | {summary}")
            lines.extend(f"    {e}" for e in excerpts)
            n_diff += 1

    lines.append("")
    lines.append(f"Files compared: {len(common)} (A {len(names_a)}, B {len(names_b)}); files differing: "
                 f"{files_differing}; differences listed: {n_diff}.")
    verdict = "ERROR" if bad else ("IDENTICAL" if n_diff == 0 else "DIFFERENT")
    lines.append(f"VERDICT: {verdict}")
    text = "\n".join(lines) + "\n"
    print(text, end="")
    if args.report:
        Path(args.report.rstrip("\r")).write_text(text, encoding="utf-8")
    return 2 if bad else (0 if n_diff == 0 else 1)


if __name__ == "__main__":
    raise SystemExit(main())
