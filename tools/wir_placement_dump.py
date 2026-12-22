#!/usr/bin/env python3
"""wir_placement_dump.py — every graded When-in-Rome label's tick, as the grader places it.

READ-ONLY / MEASUREMENT-ONLY. For each stem a8 grades (a `.ours.json` of the preset with a When in
Rome analysis), it loads the labels through the grader's own loader (dcml_parser.load_wir_regions)
and resolves each label's tick through the grader's own span function
(compare_analyses._dcml_time_spans, against the preset's `.ours.json` regions) — whatever the
grader does at the commit it runs at. It therefore runs unchanged on the grader before the When in
Rome alignment repair (OI-390), after run 2's repair and after run 3's completion of it (the
leave-out list, the unfolding of written-out repeats, the reader's stops), and its dumps are the
input of tools/wir_placement_check.py (block (A) of docs/rules/gate_and_preset_policy.md, bullet
"A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS"). Every newer loader feature is guarded by
signature or attribute, so an older grader is read as it is.

Each label row carries its `pass`: 1, or 2 for the copy of a label that the loader returns a
second time (a written-out repeat's second pass; counted as the label's occurrence in the
loader's list, so the row needs no loader field). A stem the loader stops on
(dcml_parser.WirPlacementStop) is listed under `stops` with its reason, and the tool then exits 1.

The ticks come from the preset `baroque` (the first a8 measures); the tool also resolves them on
`jazz` and `default` and states whether the three presets give the same tick for every label.

Usage (every data folder given explicitly; the grader imported from --tools-dir):
    python -I <copy>/wir_placement_dump.py --tools-dir <dir> --corpus-root tools/corpus \
        --wir-dir tools/dcml/when_in_rome --out <file.json>
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import inspect
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

PRESETS = ["baroque", "jazz", "default"]
TICK_PRESET = "baroque"
LABEL_FIELDS = ["stem", "i", "measure", "beat", "label", "root_pc", "tick", "span_end", "pass"]


def _git_head(repo: Path):
    try:
        r = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True,
                           text=True, timeout=30)
        return r.stdout.strip() or None
    except Exception:
        return None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", required=True, help="the JSON file to write")
    ap.add_argument("--tools-dir", required=True,
                    help="folder to import the grader modules from (a commit's tools/)")
    ap.add_argument("--corpus-root", required=True,
                    help="folder holding <preset>/<stem>.ours.json and the scores")
    ap.add_argument("--wir-dir", required=True, help="the When in Rome clone")
    args = ap.parse_args(argv)

    tools = Path(args.tools_dir).resolve()
    sys.path.insert(0, str(tools))
    import compare_analyses as cmp   # noqa: E402
    import dcml_parser as dcml       # noqa: E402
    for mod in (cmp, dcml):
        if Path(mod.__file__).resolve().parent != tools:
            raise SystemExit(f"grader module {mod.__name__} imported from {mod.__file__}, not {tools}")

    corpus_root = Path(args.corpus_root).resolve()
    wir_dir = str(Path(args.wir_dir).resolve())
    takes_score_root = "score_root" in inspect.signature(dcml.load_wir_regions).parameters
    stop_exc = getattr(dcml, "WirPlacementStop", None)
    left_out_list = dcml.wir_left_out_stems() if hasattr(dcml, "wir_left_out_stems") else {}

    def load(stem):
        if takes_score_root:
            return dcml.load_wir_regions(wir_dir, stem, score_root=str(corpus_root))
        return dcml.load_wir_regions(wir_dir, stem)

    ticks_by_preset = {}
    labels = []
    status = {}
    stops = {}
    left_out = []
    for preset in PRESETS:
        pdir = corpus_root / preset
        per = {}
        for ours_path in sorted(pdir.glob("*.ours.json")):
            stem = ours_path.name[:-len(".ours.json")]
            if dcml.find_wir_file(wir_dir, stem) is None:
                continue
            _, ours = cmp.load_analysis(ours_path)
            if not ours:
                continue
            if stem in left_out_list:
                if preset == TICK_PRESET:
                    left_out.append(stem)
                continue
            try:
                wir = load(stem)
            except Exception as exc:
                if stop_exc is not None and isinstance(exc, stop_exc):
                    stops[stem] = f"{type(exc).__name__}: {exc.reason}"
                    continue
                raise
            if not wir:
                continue
            spans = cmp._dcml_time_spans(ours, wir)
            per[stem] = [s for (s, _e) in spans]
            if preset == TICK_PRESET:
                seen = Counter()
                for i, (r, (s, e)) in enumerate(zip(wir, spans)):
                    ident = (r.measure_number, r.beat, r.chord_symbol)
                    seen[ident] += 1
                    labels.append([stem, i, r.measure_number, r.beat, r.chord_symbol, r.root_pc,
                                   s, e, seen[ident]])
                if hasattr(dcml, "wir_placement_status"):
                    st = dcml.wir_placement_status(wir_dir, stem, score_root=str(corpus_root))
                    status[stem] = {"placed": st["placed"], "reason": st["reason"],
                                    "score": (Path(st["score"]).name if st["score"] else None),
                                    "unfold": st.get("unfold")}
        ticks_by_preset[preset] = per

    base = ticks_by_preset[TICK_PRESET]
    preset_diff = {}
    for preset in PRESETS:
        if preset == TICK_PRESET:
            continue
        other = ticks_by_preset[preset]
        diff = sorted(s for s in set(base) | set(other) if base.get(s) != other.get(s))
        preset_diff[preset] = diff
    same = all(not d for d in preset_diff.values())

    out = {
        "tool": "tools/wir_placement_dump.py",
        "written_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "grader_dir": str(tools),
        "grader_head": _git_head(tools.parent),
        "grader_module_sha256": {
            m: hashlib.sha256((tools / m).read_bytes()).hexdigest()
            for m in ("dcml_parser.py", "compare_analyses.py")},
        "corpus_root": str(corpus_root),
        "wir_dir": wir_dir,
        "tick_preset": TICK_PRESET,
        "loader_takes_score_root": takes_score_root,
        "loader_has_leave_out_list": hasattr(dcml, "wir_left_out_stems"),
        "presets_give_same_ticks": same,
        "stems_whose_ticks_differ_from_baroque": preset_diff,
        "stems": len(base),
        "labels_count": len(labels),
        "left_out": sorted(left_out),
        "stops": stops,
        "placement_status": status or None,
        # one row per graded label, one line each; a span the grader could not resolve is
        # (-1, -1) (compare_analyses._dcml_time_spans)
        "label_fields": LABEL_FIELDS,
        "labels": "@LABELS@",
    }
    rows = ",\n".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) for r in labels)
    text = json.dumps(out, indent=1, ensure_ascii=False, default=str).replace(
        '"@LABELS@"', "[\n" + rows + "\n]")
    Path(args.out).write_text(text + "\n", encoding="utf-8")
    print(f"{len(base)} stems, {len(labels)} labels ({TICK_PRESET}); "
          f"the three presets give the same ticks: {'yes' if same else 'NO'}"
          + ("" if same else f" (differing stems: {preset_diff})"))
    if left_out:
        print(f"left out (the leave-out list): {len(left_out)} — {', '.join(sorted(left_out))}")
    if status:
        unfolded = [s for s, v in status.items() if (v.get("unfold") or {}).get("fired")]
        print(f"placed from the score: {sum(1 for v in status.values() if v['placed'])} stems"
              + (f", of them with a written-out repeat unfolded: {len(unfolded)} — "
                 f"{', '.join(unfolded)}" if unfolded else ""))
        unplaced = {s: v["reason"] for s, v in status.items() if not v["placed"]}
        if unplaced:
            print(f"on the measure-anchor placement: {len(unplaced)}")
            for s, r in unplaced.items():
                print(f"    {s}: {r}")
    if stops:
        print(f"STOP — the loader stops on {len(stops)} stem(s) (neither placed nor left out):")
        for s, r in stops.items():
            print(f"    {s}: {r}")
    print(f"wrote {args.out}")
    return 1 if stops else 0


if __name__ == "__main__":
    sys.exit(main())
