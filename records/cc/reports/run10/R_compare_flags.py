#!/usr/bin/env python3
"""Compare two output folders of R_flag_dumps.py, flag by flag (fix plan run 10, piece R; OI-432).

Per flag: the same set of file names; per file, the text after CRLF->LF with the VALUES of the flag's timing
fields (REMOVED below) blanked in place, compared byte for byte. So everything else is compared strictly,
number formatting, field order and white space included. No flag writes a path.

Where two files differ, the differing values are listed. The top-level lists are paired by key, not by place
(KEYED), so that one entry more does not make every later entry differ. Two patterns that commit 28b050e76d
intends are named where a file's differences are ALL of that pattern; they still count as differences:
  repeated-measure   --diagnose-measures: an added block for the 2nd or later measure bearing a number, and
                     "occurrence"/"occurrences" added to the first one's block;
  no-region-tick     --dump-key-candidates: an added {"tick", "error"} entry for a tick no region holds.

Also compared: the two runs' preset, arguments and input files (from the run records), and exit codes.
stderr is not compared; the runs that wrote any are counted.

Exit 0: identical; 1: a difference; 2: a folder, flag or record missing, or a file that does not parse.

Usage: python R_compare_flags.py <folder A> <folder B> [--flags ...] [--report <file.md>] [--max-excerpts 8]
"""
from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import argparse
import json
import re
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from R_flag_dumps import FLAGS  # noqa: E402

# flag -> {field: where it is written} (tools/batch_analyze.cpp at c13a884268 / at bb9bb1dae7)
REMOVED = {
    "dump-fullspine": {"wallTimeLegacyMs": "3859 / 3474", "wallTimeDecodeMs": "3860 / 3475"},
    "reachback-ab": {"offMs": "2961 / 2685", "onMs": "2961 / 2685", "offMsTotal": "2967 / 2691",
                     "onMsTotal": "2968 / 2692"},
}
NUMBER = r"-?(?:\d+(?:\.\d*)?(?:[eE][-+]?\d+)?|inf|nan)"
KEYED = {
    "regions": lambda e: e.get("startTick"),
    "ranges": lambda e: e.get("start"),
    "diagnose_measures": lambda e: f"measure {e.get('measure')} occurrence {e.get('occurrence', 1)}",
    "key_candidate_dump": lambda e: e.get("startTick", f"stub {e.get('tick')}"),
}


def normalized(path: Path, flag: str) -> str:
    text = path.read_bytes().replace(b"\r\n", b"\n").decode("utf-8")
    for field in REMOVED.get(flag, {}):
        text, n = re.subn(rf'("{field}": ){NUMBER}(?=[,}}\n])', r'\1"removed"', text)
        if n == 0 and '"ranges": []' not in text:
            raise ValueError(f"the timing field {field} is not in {path.name}")
    return text


def keyed(name, value):
    if name in KEYED and isinstance(value, list) and all(isinstance(e, dict) for e in value):
        keys = [KEYED[name](e) for e in value]
        if None not in keys and len(set(keys)) == len(keys):
            return dict(zip(keys, value))
    return value


def leaf_diffs(a, b, path, out):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in list(a) + [k for k in b if k not in a]:
            if k not in a or k not in b:
                out.append((f"{path}[{k}]", a.get(k, "<absent>"), b.get(k, "<absent>")))
            else:
                leaf_diffs(a[k], b[k], f"{path}[{k}]", out)
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            leaf_diffs(x, y, f"{path}[{i}]", out)
    elif a != b or type(a) is not type(b):
        out.append((path, a, b))


def pattern_of(flag, diffs):
    """The intended pattern ALL of @p diffs show, or None."""
    if flag == "diagnose-measures":
        ok = all(x == "<absent>" and (re.search(r"occurrence \d+\]\[occurrences?\]$", p)
                                      or re.search(r"occurrence ([2-9]|\d\d+)\]$", p)) for p, x, y in diffs)
        return "repeated-measure" if diffs and ok else None
    if flag == "dump-key-candidates":
        ok = all(x == "<absent>" and re.search(r"\[stub \d+\]$", p) and isinstance(y, dict)
                 and y.get("error") == "no region contains this tick" for p, x, y in diffs)
        return "no-region-tick" if diffs and ok else None
    return None


def short(v):
    s = json.dumps(v, ensure_ascii=False)
    return s if len(s) <= 110 else s[:107] + "..."


def records(folder: Path):
    runs, meta = {}, []
    for p in sorted(folder.glob("_run_record*.json")):
        rec = json.loads(p.read_text(encoding="utf-8"))
        meta.append(f"`{rec['exe']['path']}` sha256 {rec['exe']['sha256'][:16]}, {rec['processes']} process(es), "
                    f"{rec['wallSecondsTotal']} s, started {rec['started']}")
        for r in rec["runs"]:
            runs[(r["flag"], r["stem"])] = dict(r, preset=rec["preset"], input=rec["inputs"][r["stem"]])
    return runs, meta


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("folder_a")
    ap.add_argument("folder_b")
    ap.add_argument("--flags", default=",".join(FLAGS))
    ap.add_argument("--report")
    ap.add_argument("--max-excerpts", type=int, default=8)
    args = ap.parse_args()
    a, b = Path(args.folder_a.rstrip("\r")), Path(args.folder_b.rstrip("\r"))
    flags = [f.strip().lstrip("-") for f in args.flags.split(",") if f.strip()]
    (runs_a, meta_a), (runs_b, meta_b) = records(a), records(b)
    head = [f"# R_compare_flags: A = `{a}`, B = `{b}`", ""]
    head += [f"A: {m}" for m in meta_a] + [f"B: {m}" for m in meta_b] + [""]
    table = ["| Flag | Files | Identical | Differing | Of those, all of an intended pattern | Removed fields |",
             "|---|---|---|---|---|---|"]
    detail, any_diff, bad = [], False, False
    for flag in flags:
        names_a, names_b = ({p.name for p in (f / flag).glob("*.json")} for f in (a, b))
        if not names_a or not names_b:
            detail.append(f"ERROR: --{flag}: no outputs in {'A' if not names_a else 'B'}")
            table.append(f"| `--{flag}` | 0 | - | - | - | - |")
            bad = True
            continue
        differing, patterned = 0, 0
        for name in sorted(names_a | names_b):
            stem = name[:-5]
            notes, pattern = [], None
            if name not in names_a or name not in names_b:
                notes.append(f"the file is only in {'A' if name in names_a else 'B'}")
            else:
                ra, rb = runs_a.get((flag, stem)), runs_b.get((flag, stem))
                if ra is None or rb is None:
                    detail.append(f"ERROR: --{flag} {stem}: no run record")
                    bad = True
                    continue
                notes += [f"the runs' {k} differs: A {short(ra[k])} | B {short(rb[k])}"
                          for k in ("preset", "argument", "input", "exit") if ra[k] != rb[k]]
                try:
                    ta, tb = normalized(a / flag / name, flag), normalized(b / flag / name, flag)
                    if ta != tb:
                        da, db = ({k: keyed(k, v) for k, v in json.loads(t).items()} for t in (ta, tb))
                        found = []
                        leaf_diffs(da, db, "", found)
                        pattern = None if notes else pattern_of(flag, found)
                        notes.append(f"{len(found)} differing value(s)" if found
                                     else "the text differs, every value is equal (format or order)")
                        notes += [f"  {p}: A {short(x)} | B {short(y)}" for p, x, y in found[:args.max_excerpts]]
                except (ValueError, UnicodeDecodeError) as exc:
                    detail.append(f"ERROR: --{flag} {stem}: {exc}")
                    bad = True
                    continue
            if notes:
                differing += 1
                patterned += pattern is not None
                detail.append(f"DIFFERENCE: --{flag} {stem}" + (f" [all of the pattern {pattern}]" if pattern else ""))
                detail += [f"    {n}" for n in notes]
        total = len(names_a | names_b)
        any_diff |= differing > 0
        table.append(f"| `--{flag}` | {total} | {total - differing} | {differing} | {patterned} | "
                     f"{', '.join(REMOVED.get(flag, {})) or 'none'} |")
    err = [sum(1 for (f, _), r in runs.items() if f in flags and r["stderrBytes"]) for runs in (runs_a, runs_b)]
    verdict = "ERROR" if bad else ("DIFFERENT" if any_diff else "IDENTICAL")
    text = "\n".join(head + table + ["", f"Runs that wrote to stderr (not compared): A {err[0]}, B {err[1]}.", ""]
                     + detail + ["", f"VERDICT: {verdict}"]) + "\n"
    sys.stdout.buffer.write(text.encode("utf-8"))
    if args.report:
        Path(args.report.rstrip("\r")).write_text(text, encoding="utf-8")
    return 2 if bad else int(any_diff)


if __name__ == "__main__":
    raise SystemExit(main())
