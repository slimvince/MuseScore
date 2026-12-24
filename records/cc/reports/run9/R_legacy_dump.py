#!/usr/bin/env python3
"""R's legacy dump command (fix plan run 9, piece R; OI-432).

Runs batch_analyze WITHOUT --joint-inference, preset Baroque (as the Baroque legacy pass), with the
five appended dumps in one run per score:

    <exe> <score.xml> <out>/<stem>.ours.json --preset Baroque
          --dump-cadence-anchor --dump-tonicization --dump-l5 --dump-modulation --dump-joint-key

over the chorales listed in a sample file (default: run 9's 20 chorales, F/sample20.txt), each read
from a corpus folder (default: F/sample20_corpus/). The launch is run_bach_preset._run_batch_analyze
(Git Bash on Windows, QT_QPA_PLATFORM=offscreen unless already set), imported read-only from
--repo-root, so this command and the corpus passes launch the tool the same way.

Why these flags combine and what each writes (tools/batch_analyze.cpp at c38c69fcb2): the five
flags are parsed at main's option loop and read only by writeJson (its calls in main's standard
output branch) and by the phrase-boundary / notated-signature block before it; none of them starts
an early-return path. writeJson writes the standard regions JSON and then, in this order, the keys
"cadenceAnchor" (object), "modulation" (object), "jointKey" (object), "tonicizations" (array) and
"l5" (array). Under --joint-inference main returns before writeJson, so these flags add nothing there
(OI-432); this command therefore never passes --joint-inference.

Timing fields (rule 12): the legacy writeJson output and its five section writers write NO timing
field, at the landing c38c69fcb2 and at the old state bb9bb1dae7 (the tool's timing fields --
sliceMs, offMs/onMs, wallTimeLegacyMs/wallTimeDecodeMs, the joint arms' seconds -- belong to other
dump paths). TIMING_FIELDS below is therefore empty, and the comparison is byte for byte after
CRLF->LF. The per-score wall times this command measures go to _run_record.json, never into an
output.

Outputs in --out-dir: <stem>.ours.json per score (the only files a comparison reads);
_run_record.json (executable, flags, inputs' sha256, per-score status and wall time, section
counts); _stderr/<stem>.txt (each run's stderr); _sections.md (per section, how many outputs carry
it non-empty). The command refuses an --out-dir that already holds a .ours.json.

Exit 0 when every score ran, every output parses and carries all five sections; 1 otherwise.

Usage:
    python R_legacy_dump.py --exe <batch_analyze.exe> --out-dir <folder> --processes <n>
           [--sample <list.txt>] [--corpus-dir <folder>] [--repo-root C:/s/MS] [--first N]
           [--timeout 120]
"""

from __future__ import annotations

import sys

sys.dont_write_bytecode = True   # rule 3: no __pycache__ anywhere

import argparse
import concurrent.futures
import datetime
import hashlib
import io
import json
import os
import time
from pathlib import Path

SCRATCH = Path(__file__).resolve().parent.parent          # <scratchpad>
DEFAULT_SAMPLE = SCRATCH / "F" / "sample20.txt"
DEFAULT_CORPUS = SCRATCH / "F" / "sample20_corpus"
DEFAULT_REPO = Path("C:/s/MS")

PRESET = "Baroque"
DUMP_FLAGS = ("--dump-cadence-anchor", "--dump-tonicization", "--dump-l5", "--dump-modulation",
              "--dump-joint-key")

# The top-level keys the five flags append, in writeJson's order, each with the member whose
# non-emptiness counts as "carries it non-empty" (None: the section itself is the list) and its flag.
SECTIONS = (
    ("cadenceAnchor", "cadences", "--dump-cadence-anchor"),   # the detected authentic cadences
    ("modulation", "spans", "--dump-modulation"),             # the committed local-key spans
    ("jointKey", "decisions", "--dump-joint-key"),            # one decision per region
    ("tonicizations", None, "--dump-tonicization"),           # one label record per region
    ("l5", None, "--dump-l5"),                                # one would-be L5 record per region
)
assert sorted(f for _, _, f in SECTIONS) == sorted(DUMP_FLAGS)
# The keys writeJson writes before the appended sections (the ordinary legacy output).
ORDINARY_KEYS = ("source", "preset", "analysisPath", "detectedKey", "keyConfidence", "regions")

# Rule 12's removals for this command's outputs: none (see the module docstring).
TIMING_FIELDS: tuple = ()

OUTPUT_SUFFIX = ".ours.json"
PROBE_ENV = "MU_KEY_COLLECTION_PROBE"   # set => the tool also writes <out>.probe.json (main, after writeJson)


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_sample(sample: Path) -> list:
    stems = []
    for line in sample.read_text(encoding="utf-8").splitlines():
        s = line.strip().rstrip("\r")
        if s:
            stems.append(s)
    return stems


def section_nonempty(data: dict, key: str, member) -> bool | None:
    """True/False whether the output carries section @p key non-empty; None when the key is absent."""
    if key not in data:
        return None
    value = data[key]
    if member is not None:
        value = value.get(member) if isinstance(value, dict) else None
    return bool(value)


def section_counts(out_dir: Path, stems: list) -> dict:
    """Per section: how many outputs carry it, carry it non-empty, and the per-stem verdicts."""
    counts = {key: {"present": 0, "nonEmpty": 0, "empty": [], "absent": []} for key, _, _ in SECTIONS}
    extra = {"appliedTonicization": 0, "parseErrors": []}
    for stem in stems:
        path = out_dir / f"{stem}{OUTPUT_SUFFIX}"
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            extra["parseErrors"].append(f"{stem}: {exc}")
            continue
        for key, member, _ in SECTIONS:
            verdict = section_nonempty(data, key, member)
            if verdict is None:
                counts[key]["absent"].append(stem)
                continue
            counts[key]["present"] += 1
            if verdict:
                counts[key]["nonEmpty"] += 1
            else:
                counts[key]["empty"].append(stem)
        if any(t.get("isApplied") for t in data.get("tonicizations", []) if isinstance(t, dict)):
            extra["appliedTonicization"] += 1
    return {"sections": counts, "extra": extra}


def sections_md(counts: dict, n: int) -> str:
    lines = ["| Section | Flag | Non-empty means | Present | Non-empty | Empty (stems) | Absent (stems) |",
             "|---|---|---|---|---|---|---|"]
    for key, member, flag in SECTIONS:
        c = counts["sections"][key]
        means = f"`{key}.{member}` has an entry" if member else f"`{key}` has an entry"
        lines.append(f"| `{key}` | `{flag}` | {means} | {c['present']} of {n} | {c['nonEmpty']} of {n} "
                     f"| {', '.join(c['empty']) or '-'} | {', '.join(c['absent']) or '-'} |")
    lines.append("")
    lines.append(f"Outputs with at least one applied tonicization label (`isApplied` true): "
                 f"{counts['extra']['appliedTonicization']} of {n}.")
    if counts["extra"]["parseErrors"]:
        lines.append("")
        lines.append("Outputs that do not parse: " + "; ".join(counts["extra"]["parseErrors"]))
    lines.append("")
    lines.append(f"Timing fields removed before a comparison (rule 12): {list(TIMING_FIELDS) or 'none'} "
                 "(the legacy writeJson output and its five section writers write no timing field).")
    lines.append("Jazz and Default legacy dumps are not run by this command (D-003: inference is "
                 "preset-independent).")
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--exe", required=True, help="batch_analyze.exe to run")
    ap.add_argument("--out-dir", required=True, help="output folder (must hold no .ours.json yet)")
    ap.add_argument("--processes", required=True, type=int, help="analysis processes at once (>= 1)")
    ap.add_argument("--sample", default=str(DEFAULT_SAMPLE), help="file listing the stems, one per line")
    ap.add_argument("--corpus-dir", default=str(DEFAULT_CORPUS), help="folder holding <stem>.xml")
    ap.add_argument("--repo-root", default=str(DEFAULT_REPO),
                    help="repository whose tools/run_bach_preset.py provides the launcher (read only)")
    ap.add_argument("--first", type=int, default=0, help="run only the first N stems of the sample")
    ap.add_argument("--timeout", type=int, default=120, help="seconds one score may take")
    args = ap.parse_args()

    if args.processes < 1:
        ap.error("--processes must be at least 1")
    exe = Path(args.exe.rstrip("\r"))
    out_dir = Path(args.out_dir.rstrip("\r"))
    corpus = Path(args.corpus_dir.rstrip("\r"))
    if not exe.is_file():
        print(f"ERROR: no executable at {exe}", file=sys.stderr)
        return 1
    stems = read_sample(Path(args.sample.rstrip("\r")))
    if args.first:
        stems = stems[:args.first]
    if not stems:
        print("ERROR: the sample lists no stems", file=sys.stderr)
        return 1
    missing = [s for s in stems if not (corpus / f"{s}.xml").is_file()]
    if missing:
        print(f"ERROR: no score for {missing} in {corpus}", file=sys.stderr)
        return 1
    out_dir.mkdir(parents=True, exist_ok=True)
    stale = sorted(p.name for p in out_dir.glob(f"*{OUTPUT_SUFFIX}"))
    if stale:
        print(f"ERROR: {out_dir} already holds {len(stale)} {OUTPUT_SUFFIX} file(s); give an empty folder",
              file=sys.stderr)
        return 1
    stderr_dir = out_dir / "_stderr"
    stderr_dir.mkdir(exist_ok=True)

    sys.path.insert(0, str(Path(args.repo_root.rstrip("\r")) / "tools"))
    import run_bach_preset as rbp   # the one launcher (Git Bash + offscreen Qt platform)

    probe_was_set = PROBE_ENV in os.environ
    os.environ.pop(PROBE_ENV, None)   # no .probe.json beside the outputs

    extra_args = " ".join(DUMP_FLAGS)

    def run_one(stem: str):
        xml = corpus / f"{stem}.xml"
        out = out_dir / f"{stem}{OUTPUT_SUFFIX}"
        diag = io.StringIO()
        t0 = time.perf_counter()
        ok = rbp._run_batch_analyze(exe, xml, out, PRESET, diag_fh=diag, extra_args=extra_args,
                                    timeout=args.timeout)
        secs = time.perf_counter() - t0
        (stderr_dir / f"{stem}.txt").write_text(diag.getvalue(), encoding="utf-8")
        return stem, bool(ok and out.is_file()), secs

    started = datetime.datetime.now().isoformat(timespec="seconds")
    t_all = time.perf_counter()
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.processes) as pool:
        for stem, ok, secs in pool.map(run_one, stems):
            results[stem] = {"ok": ok, "wallSeconds": round(secs, 3)}
            print(f"  {stem:<14} {'OK' if ok else 'FAILED'}  {secs:7.2f} s", flush=True)
    wall = time.perf_counter() - t_all

    counts = section_counts(out_dir, stems)
    record = {
        "command": "R_legacy_dump.py (fix plan run 9, piece R)",
        "started": started,
        "wallSecondsTotal": round(wall, 3),
        "processes": args.processes,
        "exe": {"path": str(exe.resolve()), "size": exe.stat().st_size,
                "mtime": exe.stat().st_mtime, "sha256": sha256_of(exe)},
        "preset": PRESET,
        "flags": list(DUMP_FLAGS),
        "jointInference": False,
        "launcher": str(Path(rbp.__file__).resolve()),
        "qtPlatform": rbp._qt_subprocess_env().get("QT_QPA_PLATFORM"),
        "probeEnvWasSet": probe_was_set,
        "timingFieldsRemoved": list(TIMING_FIELDS),
        "inputs": {s: sha256_of(corpus / f"{s}.xml") for s in stems},
        "scores": results,
        "sectionCounts": counts,
    }
    (out_dir / "_run_record.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
    (out_dir / "_sections.md").write_text(sections_md(counts, len(stems)), encoding="utf-8")

    failed = [s for s, r in results.items() if not r["ok"]]
    absent = sorted({s for key, _, _ in SECTIONS for s in counts["sections"][key]["absent"]})
    print(f"\n{len(stems) - len(failed)} of {len(stems)} scores ran; wall {wall:.1f} s with "
          f"{args.processes} process(es)")
    for key, _, _ in SECTIONS:
        c = counts["sections"][key]
        print(f"  {key:<14} present {c['present']}/{len(stems)}  non-empty {c['nonEmpty']}/{len(stems)}")
    print(f"  applied tonicization in {counts['extra']['appliedTonicization']}/{len(stems)}")
    if failed or absent or counts["extra"]["parseErrors"]:
        print(f"NOT OK: failed {failed}; a section absent in {absent}; "
              f"parse errors {counts['extra']['parseErrors']}", file=sys.stderr)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
