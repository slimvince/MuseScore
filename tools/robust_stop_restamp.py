#!/usr/bin/env python3
"""Re-stamp the committed robust-stop reference from a candidate a8 measurement.

Guiding principle #17(f): no hand-transcribed measurement numbers. Every measured figure in
`tools/robust_stop/manifest.json` (each preset block, `reproduce_status`'s columns, and the
provenance block's counts) is DERIVED here from the candidate `summary.json` that
`tools/a8_rebaseline_measure.py` produced — the same derivation the consuming instrument
`tools/robust_stop_diff.py` uses (all four agreement columns are duration fractions of
`scored_dur`, by `robust_stop_diff.pct_of_scored`; the key columns therefore carry their abstain
duration in the denominator, the OI-33 convention).

NOT derived — DECLARED by the operator's arguments, and recorded as declared (the provenance
block's `declared_note` names them): `head_at_generation_short` (--head), `adoption_commit`,
`corpus_git_hash` (--corpus-hash), `outgoing_reference_snapshot` (--snapshot) and
`user_ratified`. The a8 summary records neither the head it ran at nor the identity of the corpus
it read, so these cannot be derived from it; this script checks none of them beyond the snapshot
guard below. The provenance counts (`corpus_scores`, `wir_coverage`, `wir_excluded_no_annotation`)
are taken over all presets (one number when the presets agree, else each preset's), and
`corpus_complete` is derived from the summary's own load-failure counts (its basis is recorded
beside it), never written true unconditionally.

This script does NOT decide whether a re-baseline is allowed. Run `robust_stop_diff.py`
first and read its verdict: the hard stop is the class-(b) root-disagree duration
non-increase on every preset, plus an explained run-level set-diff (CLAUDE.md gate block (A)).
Snapshot the outgoing reference (O-12) before invoking this. A write is refused when
--snapshot is missing or is the reference folder itself, and when the outgoing reference's
columns would be dropped (no --supersedes-key while the outgoing manifest has preset columns),
kept under a key the next re-stamp would not carry (one not beginning `superseded_`), or written
over a record already carried (#12).

The input fingerprints in `generated_by` are DERIVED on every run too (#16), never carried
forward: the offsets file's hash and, when the file exists, the When in Rome leave-out list's
(`tools/wir_placement_exclusions.json`), each over the file's bytes with CRLF replaced by LF (the
content git stores, so a checkout's line-ending setting does not change it; fix plan run 4,
reviewer 2, point 8); the installed music21's version; and the self-validation's piece count,
from the summary's covered pieces. Each preset's `coverage` also records the candidate summary's
`wir_score_sha256`, `wir_left_out` and `wir_left_out_stems` when the summary has them (the gate
protocol of 2026-12-22, 00:22, block (A) of docs/rules/gate_and_preset_policy.md).

Usage:
    python tools/robust_stop_restamp.py --candidate <a8-out-dir> \
        --artifact "<what this reference is>" --dispatch "<the instruction>" \
        --date 2026-07-14 --head <short-sha> --corpus-hash <short-sha> \
        --snapshot tools/robust_stop/snapshot_.../ --ratified 2026-07-14 \
        [--reproduce-note "..."] [--dry-run]
"""
import argparse
import hashlib
import importlib.metadata
import json
import shutil
from pathlib import Path

# The one CRLF -> LF canonicalization the tools use for git-stored content (OI-195; #6).
from joint_estimator.gen_embedded_tables import canonicalize_lf

REF_DIR = Path("tools/robust_stop")
# The graded presets are the ones the A-8 instrument measures: its one list, read here, never
# typed again (#6; a preset added to a8 reaches the re-stamp with it).
from a8_rebaseline_measure import PRESETS  # noqa: E402
# The one derivation of a column as a share of scored_dur, shared with the consuming diff (#6).
from robust_stop_diff import pct_of_scored  # noqa: E402

# The input files whose identity the manifest records (#16). Both are read by
# dcml_parser.load_wir_regions; the leave-out list exists only once the alignment repair lands.
OFFSETS_FILE = REF_DIR / "corpus_transposition_offsets.json"
LEAVE_OUT_LIST = Path("tools/wir_placement_exclusions.json")
HASH_NOTE = ("offsets_file_sha256 and leave_out_list_sha256 (when recorded) are each the sha256 of "
             "the file's bytes with CRLF replaced by LF, i.e. of the content git stores "
             "(.gitattributes text=auto), so a checkout's line-ending setting does not change them.")
SELF_VALIDATION = ("variant-(b) 5-bucket duration decomposition asserted byte-identical to "
                   "compare_rn.grid_score_regions() on every covered piece ({count}) at generation")
# Coverage fields the candidate summary carries once the alignment repair (OI-390, OI-405) lands;
# recorded in the manifest only when present, so an older summary's preset blocks stay as they were.
OPTIONAL_COVERAGE_KEYS = ("wir_score_sha256", "wir_left_out", "wir_left_out_stems")


def sha256_lf(path) -> str:
    """sha256 of a file's bytes with CRLF replaced by LF (the git-stored content)."""
    return hashlib.sha256(canonicalize_lf(Path(path).read_bytes())).hexdigest()


def installed_music21_version() -> str:
    """The installed music21 package's version (read from its metadata, without importing it)."""
    try:
        return importlib.metadata.version("music21")
    except importlib.metadata.PackageNotFoundError:
        return "not installed"


def self_validation_count(summary: dict) -> str:
    """The covered-piece count per preset, from the summary: 'NxP' when every preset covers the
    same N pieces, else each preset's count named."""
    counts = [summary[p]["coverage"]["wir_covered"] for p in PRESETS]
    if len(set(counts)) == 1:
        return f"{counts[0]}x{len(PRESETS)}"
    return ", ".join(f"{p} {n}" for p, n in zip(PRESETS, counts))


CORPUS_COMPLETE_BASIS = (
    "derived from the candidate summary: true when every preset read the same number of "
    ".ours.json files (coverage total_ours_files) and in every preset none failed to load "
    "(ours_load_fail 0) and none held no region (empty_ours 0); false otherwise; null when the "
    "summary predates those counts (OI-123). It does not compare the file count with the score "
    "inventory.")
DECLARED_NOTE = (
    "head_at_generation_short, adoption_commit, corpus_git_hash, outgoing_reference_snapshot and "
    "user_ratified are declared by the operator's arguments to tools/robust_stop_restamp.py, not "
    "derived (the a8 summary records neither its head nor the corpus's identity); every other "
    "entry is derived from the candidate summary.")


def over_presets(summary: dict, field: str):
    """One coverage count over the presets: the number when every preset records the same, else
    each preset's count by name (one preset's count never stands for all)."""
    counts = {p: summary[p]["coverage"][field] for p in PRESETS}
    if len(set(counts.values())) == 1:
        return counts[PRESETS[0]]
    return counts


def corpus_complete(summary: dict):
    """corpus_complete by CORPUS_COMPLETE_BASIS: True, False, or None (the summary predates the
    load-failure counts)."""
    covs = [summary[p]["coverage"] for p in PRESETS]
    if any(k not in c for c in covs for k in ("total_ours_files", "ours_load_fail", "empty_ours")):
        return None
    if len({c["total_ours_files"] for c in covs}) != 1:
        return False
    return all(c["ours_load_fail"] == 0 and c["empty_ours"] == 0 for c in covs)


def derived_generated_by(old_generated_by: dict, summary: dict, instrument_note: str) -> dict:
    """The manifest's generated_by: the outgoing block with every input fingerprint re-derived."""
    gb = dict(old_generated_by, instrument_note=instrument_note)
    gb["offsets_file"] = OFFSETS_FILE.as_posix()
    gb["offsets_file_sha256"] = sha256_lf(OFFSETS_FILE)
    gb.pop("leave_out_list", None)
    gb.pop("leave_out_list_sha256", None)
    if LEAVE_OUT_LIST.is_file():
        gb["leave_out_list"] = LEAVE_OUT_LIST.as_posix()
        gb["leave_out_list_sha256"] = sha256_lf(LEAVE_OUT_LIST)
    gb["hash_note"] = HASH_NOTE
    gb["music21_version"] = installed_music21_version()
    gb["self_validation"] = SELF_VALIDATION.format(count=self_validation_count(summary))
    return gb

# The enumeration/mapping artifacts the reference carries, per preset. The `_cells` files the
# instrument also emits are diagnostics and are deliberately NOT part of the committed reference
# (only the run-level enumerations are — the run is the stop's identity unit).
PER_PRESET_FILES = (
    "{p}_variant_a_root_fail_runs.txt",
    "{p}_variant_b_root_fail_runs.txt",
    "{p}_mapping.json",
)


def preset_block(summary: dict, preset: str) -> dict:
    """Derive one manifest preset block from the candidate summary. Denominator = scored_dur
    for every agreement column — verified to reproduce the committed reference exactly."""
    s = summary[preset]
    a = s["agg"]
    sd = a["scored_dur"]

    def pct(field: str) -> float:
        # The one derivation of a column from the summary (robust_stop_diff.pct_of_scored, #6),
        # stored at 4 dp. A field the summary lacks stops the re-stamp: a reference column is
        # never written from a missing figure.
        v = pct_of_scored(a, field)
        if v is None:
            raise KeyError(f"{preset}: the candidate summary's agg has no {field!r}")
        return round(v, 4)

    return {
        "scored_dur": sd,
        "unscored_dur": a["unscored_dur"],
        "root_agree_pct": pct("b_root_agree"),
        "rn_agree_pct": pct("b_rn_agree"),
        "key_agree_pct": pct("b_key_agree"),
        "key_agree_pct_local": pct("b_key_agree_local"),
        "key_parse_fail_pct": pct("b_key_fail"),
        "root_disagree_dur": a["b_root_dis"],
        "root_disagree_cells": a["b_root_dis_cells"],
        "class_b_root_disagree_dur": a["b_cls_b_dur"],
        "class_b_root_disagree_cells": a["b_cls_b_cells"],
        "class_a_root_disagree_dur": a["b_cls_a_dur"],
        "class_a_root_disagree_cells": a["b_cls_a_cells"],
        "variant_b_root_fail_runs": s["grid_b_root_fail_runs"],
        "variant_b_root_fail_cells": s["grid_b_root_fail_cells"],
        "variant_a_root_fail_runs": s["grid_a_root_fail_runs"],
        "variant_a_root_fail_cells": s["grid_a_root_fail_cells"],
        "variant_a_root_disagree_dur": a["a_root_dis_dur"],
        "variant_a_class_b_dur": a["a_cls_b_dur"],
        "variant_a_class_a_dur": a["a_cls_a_dur"],
        "batch_stop_count": s["batch_gate_count"],
        "mapping_summary": s["mapping_summary"],
        "coverage": dict(
            {k: s["coverage"][k]
             for k in ("total_ours_files", "wir_covered", "m21_and_wir", "no_wir",
                       "wir_no_annotation", "wir_parse_fail", "wir_source_sha256")},
            **{k: s["coverage"][k] for k in OPTIONAL_COVERAGE_KEYS if k in s["coverage"]}),
        "run_enumeration_file": f"{preset}_variant_b_root_fail_runs.txt",
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--candidate", required=True, type=Path,
                    help="a8_rebaseline_measure.py --out-dir of the ADOPTED candidate")
    ap.add_argument("--artifact", required=True)
    ap.add_argument("--dispatch", required=True)
    ap.add_argument("--date", required=True)
    ap.add_argument("--head", required=True, help="short sha of HEAD at generation")
    ap.add_argument("--corpus-hash", required=True)
    ap.add_argument("--snapshot", required=True, help="the O-12 outgoing-reference snapshot dir")
    ap.add_argument("--ratified", required=True)
    ap.add_argument("--adoption-commit", default="")
    ap.add_argument("--instrument-note", default="")
    ap.add_argument("--reproduce-note", default="")
    ap.add_argument("--supersedes-key", default="",
                    help="reproduce_status key under which to preserve the OUTGOING columns, "
                         "e.g. superseded_oi132_oi144 (#12 — never drop a replaced column)")
    ap.add_argument("--supersedes-note", default="")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    summary = json.load(open(args.candidate / "summary.json", encoding="utf-8"))
    old = json.load(open(REF_DIR / "manifest.json", encoding="utf-8"))

    # DT-24 guard (destructive write to a COMMITTED reference). This tool overwrites
    # tools/robust_stop/ by design — that is what a re-baseline is — so part of the O-12
    # discipline is checked here rather than left to convention: refuse to write unless the
    # named outgoing-reference snapshot exists on disk as a folder holding a manifest.json, and is
    # not the reference folder itself. `--snapshot` is a required argument, so a no-arg invocation
    # cannot reach this point at all.
    # What this guard does NOT check (its false-negative path): that the folder holds the
    # OUTGOING reference. An older snapshot, or any folder with a manifest.json, passes; that it
    # is this re-baseline's snapshot is the operator's declaration, recorded as declared.
    if not args.dry_run:
        snap = Path(args.snapshot.split(" (")[0].rstrip("/"))
        if not (snap.is_dir() and (snap / "manifest.json").is_file()):
            print(f"REFUSING to re-stamp {REF_DIR}/: the O-12 outgoing-reference snapshot "
                  f"'{snap}' does not exist (expected a directory containing manifest.json).\n"
                  f"Snapshot the outgoing reference FIRST (guiding principle #16 / O-12), or "
                  f"pass --dry-run to preview.")
            return 2
        if snap.resolve() == REF_DIR.resolve():
            print(f"REFUSING to re-stamp {REF_DIR}/: --snapshot names the reference folder "
                  f"itself, which this re-stamp overwrites, so it is no snapshot of the outgoing "
                  f"reference. Snapshot the outgoing reference into its own folder FIRST "
                  f"(guiding principle #16 / O-12), or pass --dry-run to preview.")
            return 2

        # DT-4 guard (#12): the outgoing reference's columns are carried into the new manifest
        # only under --supersedes-key, and the carry-forward loop below keeps only keys that begin
        # "superseded_". So refuse a write that would drop them (no key while the outgoing manifest
        # has preset columns), keep them where the next re-stamp drops them (a key not beginning
        # "superseded_"), or write over a record already carried (a key already present).
        outgoing = [p for p in PRESETS if p in old.get("presets", {})]
        key = args.supersedes_key
        if not key and outgoing:
            print(f"REFUSING to re-stamp {REF_DIR}/: the outgoing manifest carries columns for "
                  f"{', '.join(outgoing)}, and without --supersedes-key they would be dropped from "
                  f"the new manifest (#12). Name the record, e.g. --supersedes-key "
                  f"superseded_<what this re-baseline replaces>, or pass --dry-run to preview.")
            return 2
        if key and not key.startswith("superseded_"):
            print(f"REFUSING to re-stamp {REF_DIR}/: --supersedes-key '{key}' does not begin "
                  f"'superseded_', so the next re-stamp would not carry it forward (#12).")
            return 2
        if key and key in old.get("reproduce_status", {}):
            print(f"REFUSING to re-stamp {REF_DIR}/: --supersedes-key '{key}' is already a "
                  f"record of the outgoing manifest's reproduce_status; writing it again would "
                  f"replace that record (#12). Choose a new key.")
            return 2

    manifest = {
        "schema": old["schema"],
        "artifact": args.artifact,
        "date": args.date,
        "dispatch": args.dispatch,
        # Convention notes are the reference's standing contract, not per-event figures: carried
        # forward verbatim (they describe how the columns are defined, and that has not changed).
        "coverage_hardening_note": old["coverage_hardening_note"],
        "abstain_convention_note": old["abstain_convention_note"],
        "unit": old["unit"],
        "identity": old["identity"],
        "generated_by": derived_generated_by(old["generated_by"], summary,
                                             args.instrument_note
                                             or old["generated_by"]["instrument_note"]),
        "provenance": {
            "head_at_generation_short": args.head,
            "adoption_commit": args.adoption_commit
            or "see the adoption report (the revertible commit that lands this reference)",
            "corpus_git_hash": args.corpus_hash,
            "corpus_complete": corpus_complete(summary),
            "corpus_complete_basis": CORPUS_COMPLETE_BASIS,
            "corpus_scores": over_presets(summary, "total_ours_files"),
            "wir_coverage": over_presets(summary, "wir_covered"),
            "wir_excluded_no_annotation": over_presets(summary, "no_wir"),
            "outgoing_reference_snapshot": args.snapshot,
            "user_ratified": args.ratified,
            "declared_note": DECLARED_NOTE,
        },
        "reproduce_status": {
            "note": args.reproduce_note or old["reproduce_status"]["note"],
            "root": {p: preset_block(summary, p)["root_agree_pct"] for p in PRESETS},
            "rn": {p: preset_block(summary, p)["rn_agree_pct"] for p in PRESETS},
            "key_home": {p: preset_block(summary, p)["key_agree_pct"] for p in PRESETS},
            "key_local": {p: preset_block(summary, p)["key_agree_pct_local"] for p in PRESETS},
        },
        "presets": {p: preset_block(summary, p) for p in PRESETS},
    }

    # #12 (no information loss): every superseded-column record the outgoing manifest carried is
    # carried forward verbatim, and THIS event's outgoing columns are appended as one more. A
    # re-baseline must never silently drop the history of the columns it replaces (a write without
    # a usable --supersedes-key is refused by the DT-4 guard above; a --dry-run writes nothing).
    for k, v in old["reproduce_status"].items():
        if k.startswith("superseded_"):
            manifest["reproduce_status"][k] = v
    if args.supersedes_key:
        manifest["reproduce_status"][args.supersedes_key] = {
            "note": args.supersedes_note,
            "root": {p: old["presets"][p]["root_agree_pct"] for p in PRESETS},
            "rn": {p: old["presets"][p]["rn_agree_pct"] for p in PRESETS},
            "key_home": {p: old["presets"][p]["key_agree_pct"] for p in PRESETS},
            "key_local": {p: old["presets"][p]["key_agree_pct_local"] for p in PRESETS},
            "class_b_root_disagree_dur": {p: old["presets"][p]["class_b_root_disagree_dur"]
                                          for p in PRESETS},
            "variant_b_root_fail_runs": {p: old["presets"][p]["variant_b_root_fail_runs"]
                                         for p in PRESETS},
        }

    if args.dry_run:
        print(json.dumps(manifest["presets"], indent=1))
        return 0

    for p in PRESETS:
        for tpl in PER_PRESET_FILES:
            name = tpl.format(p=p)
            shutil.copyfile(args.candidate / name, REF_DIR / name)
    shutil.copyfile(args.candidate / "summary.json", REF_DIR / "summary.json")
    with open(REF_DIR / "manifest.json", "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1, ensure_ascii=False)
        f.write("\n")

    for p in PRESETS:
        b = manifest["presets"][p]
        print(f"  {p:<8} root {b['root_agree_pct']:.4f}  rn {b['rn_agree_pct']:.4f}  "
              f"key(home) {b['key_agree_pct']:.4f}  key(local) {b['key_agree_pct_local']:.4f}  "
              f"class-(b) dur {b['class_b_root_disagree_dur']}  runs {b['variant_b_root_fail_runs']}")
    print(f"re-stamped {REF_DIR}/ from {args.candidate}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
