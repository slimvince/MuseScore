#!/usr/bin/env python3
"""wir_placement_check.py — the five checks of the gate protocol for a grader-placement change.

READ-ONLY / MEASUREMENT-ONLY. The protocol is the bullet of block (A) of
docs/rules/gate_and_preset_policy.md that begins "A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS
CHECKS" (user-ratified 2026-12-22, 00:22); this tool runs its checks for the When in Rome
alignment repair (OI-390, OI-184's pickup; dcml_parser.load_wir_regions's placement section, with
the leave-out list and the unfolding of written-out repeats ruled 2026-12-22, 06:29) and writes
them, with the before-and-after table, as Markdown (and every detail as JSON):

  (1) our analysis did not change: the two hash maps of every `.ours.json` are equal;
  (2) every moved label is accounted for: its tick before and after (the two placement dumps of
      wir_placement_dump.py), each move classed by cause — split bar, beat unit, pickup, repeat
      unfolded, left out (OI-405), other, label newly read — every label whose root changed classed
      (transposition (T), root changed at an unchanged place), and, in the role `placement`, every
      label whose tick differs from run 2's committed ticks_after.json explained. The two classes
      of OI-410 are assigned only from evidence the checker computes, never by stem: "label newly
      read" from both sides' own parsers (read_tokens, newly_read), "root changed at an unchanged
      place" from the two dumps (same label, same tick, another root, the same offset);
  (3) every label's tick compared with music21's own whole-file placement of the When in Rome
      file, each difference explained (an unfolded chorale's by music21's file-numbered position,
      label by label), and the root test (ruled 2026-12-22, 06:29, Q5): per graded chorale the
      share of its labels whose root sounds at the label's tick (run 2's root_sounding measure,
      unchanged), every chorale under 85 % listed with its share and every label whose root does
      not sound (no cause is assigned: each such chorale is examined before the re-baseline, ruled
      2026-12-22, 11:33, Q6; the root test lists and never judges);
  (4) both lists of root-failing runs and the mapping, before and after, every moved run listed
      with its cause (the classes of check 2, its root classes included, and "transposition (T)"
      for a stem whose committed transposition offset differs between the sides), and every other
      graded figure that moves named;
  (5) every a8 figure before and after with a 95 % interval (resampling the chorales: the union of
      the two sides' stems, a stem graded on one side only entering with zero on the other), the
      scored and unscored durations, the left-out stems' durations, the music21 version, and a
      hash of every score, every When in Rome analysis.txt, the offsets file and the leave-out list
      each side reads (the last two over their bytes with CRLF replaced by LF, so a checkout's
      line endings do not change them).

TWO STATES, EACH THROUGH ITS OWN LOADER. Each side's grader (dcml_parser, a8_rebaseline_measure,
compare_analyses, robust_stop_diff) is imported from that side's tools directory in its OWN
PROCESS (this file run with --side-worker; no module of either side is imported into this
process): the side's per-chorale sums come from its own loader and a8 primitives (so its
leave-out list, unfolding and offsets file apply), and each side must reproduce its own a8
summary.json. Either side may be the grader before run 2's repair (no score_root, no
find_score_file, no wir_placement_status): every newer loader feature is guarded by signature or
attribute. The score, bar, beat, root and note helpers this process uses are its own (below), never
a side's. Every repository file and every grader module is reached through an argument or a side's
tools directory, never through this file's own location (it is run from a scratch copy). The one
import that is not a side's is canonicalize_lf (joint_estimator.gen_embedded_tables, by package
path; #6): a scratch copy is run with the repository's tools/ folder on PYTHONPATH.

Roles: `--role placement` (the repair's runs: all five checks judge; check 2 also compares the
after side with run 2's committed ticks_after.json, given by --run2-ticks-after) and `--role
same-placement` (a change that moves no label, e.g. a transposition offset: checks 1, 2 and 4
judge and no label may move; check 3 is reported, not judged). Exit 0 iff every judged check
holds and both sides reproduce their a8 summaries; 1 otherwise (the Markdown says which).

Usage:
    python <copy>/wir_placement_check.py --role placement \
        --before-tools-dir <dir> --after-tools-dir <dir> \
        --corpus-root tools/corpus --wir-dir tools/dcml/when_in_rome \
        --before-a8 <dir> --after-a8 <dir> --before-dump <json> --after-dump <json> \
        --before-hashes <json> --after-hashes <json> \
        [--run2-ticks-after records/cc/reports/run2_g3/ticks_after.json] --out-dir <dir>
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import inspect
import json
import random
import re
import subprocess
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# The one CRLF -> LF canonicalization the tools use for git-stored content (OI-195; #6), imported by
# its package path from the tools folder this file runs from. It is not a grader module: neither
# side's grader is reached through it. A scratch copy of this file is run with the repository's
# tools/ folder on PYTHONPATH so that this import resolves.
from joint_estimator.gen_embedded_tables import canonicalize_lf  # noqa: E402

PRESETS = ["baroque", "jazz", "default"]
TPQ = 480                     # ticks per quarter (dcml_parser.TICKS_PER_QUARTER, batch_analyze)
ROOT_TEST_THRESHOLD = 0.85    # ruled 2026-12-22, 06:29 (Q5), on run 2's root_sounding measure
LEFT_OUT = "left out (OI-405)"
UNFOLDED = "repeat unfolded"
TRANSPOSED = "transposition (T)"
# OI-410 (Part B item 2 of the surface ruled 2026-12-22, 17:28): the two cause classes of a grader
# change that reads a label differently without placing it differently.
NEWLY_READ = "label newly read"
ROOT_CHANGED = "root changed at an unchanged place"

# The differences check 3 expects in advance (the protocol's surface,
# records/cowork/fix_plan/surface_split_measure_gate_protocol_2026_12_21.md, Question 2 check 3,
# and Question 1 (a)): a pickup with no measure-0 line; the files whose meter differs from the
# score; bwv4.8's three-beat bar; and (ruled 2026-12-22, 06:29) every chorale whose written-out
# repeat the loader unfolds, which music21 places by the file's own numbering.
EXPECTED_CHECK3 = {"bwv62.6", "bwv261", "bwv276", "bwv304", "bwv324", "bwv4.8"}
EXPECTED_CHECK3_CLASSES = ("repeats unfolded by the loader", "skipped measures")


# ══════════════════════════════════════════════════════════════════════════════════════════
# The side worker: one side's grader, in its own process
# ══════════════════════════════════════════════════════════════════════════════════════════

SUM_KEYS = ("scored_dur", "unscored_dur",
            "b_root_agree", "b_root_dis", "b_rn_agree", "b_rn_dis",
            "b_key_agree", "b_key_dis", "b_key_fail", "b_dcml_keyfail",
            "b_key_agree_local", "b_key_dis_local", "b_key_fail_local", "b_dcml_keyfail_local",
            "a_root_dis_dur", "a_root_dis_cells", "a_rn_dis_dur", "a_key_dis_dur",
            "b_root_dis_cells", "b_cls_a_dur", "b_cls_b_dur", "b_cls_a_cells", "b_cls_b_cells",
            "a_cls_a_dur", "a_cls_b_dur", "a_cls_a_cells", "a_cls_b_cells")
RN_BUCKETS = ("exact", "partial", "key_disagree", "quality_disagree", "root_err")
EXTRA_KEYS = ("grid_b_root_fail_runs", "grid_a_root_fail_runs", "batch_gate_count",
              "still_failing_variant_b", "still_failing_variant_a",
              "disappeared_variant_b", "disappeared_variant_a")


def _merge_runs(stem, cells):
    """The run merge of a8_rebaseline_measure.measure_preset (merge_runs), per chorale: adjacent
    same-(stem, our_root, dcml_root) failing cells whose spans touch."""
    runs = []
    cur = None
    for c in sorted(cells, key=lambda c: c["t0"]):
        key = (stem, c["our_root"], c["dcml_root"])
        if cur and cur["key"] == key and cur["end"] == c["t0"]:
            cur["end"] = c["t1"]
            cur["dur"] += c["w"]
        else:
            if cur:
                runs.append(cur)
            cur = {"key": key, "start": c["t0"], "end": c["t1"], "dur": c["w"]}
    if cur:
        runs.append(cur)
    return runs


def _piece_sums(a8, stem, ours, wir, m21):
    pg = a8.build_piece_grid(stem, ours, wir, m21)
    s = Counter()
    s["scored_dur"] = pg.scored_dur
    s["unscored_dur"] = pg.unscored_dur
    for b, v in pg.bucket_dur.items():
        s["bucket_" + b] += v
    bfail, afail = [], []
    for c in pg.cells:
        w = c["w"]
        if c["root_agree"]:
            s["b_root_agree"] += w
        else:
            s["b_root_dis"] += w
            s["b_root_dis_cells"] += 1
            bfail.append(c)
            if c["cls"] == "a":
                s["b_cls_a_dur"] += w; s["b_cls_a_cells"] += 1
            else:
                s["b_cls_b_dur"] += w; s["b_cls_b_cells"] += 1
        s["b_rn_agree" if c["rn_agree"] else "b_rn_dis"] += w
        s[{"agree": "b_key_agree", "disagree": "b_key_dis", "keyfail": "b_key_fail"}
          .get(c["key_verdict"], "b_dcml_keyfail")] += w
        s[{"agree": "b_key_agree_local", "disagree": "b_key_dis_local",
           "keyfail": "b_key_fail_local"}.get(c["key_verdict_local"], "b_dcml_keyfail_local")] += w
        if c["m21_genuine"]:
            s["a_root_dis_dur"] += w
            s["a_root_dis_cells"] += 1
            afail.append(c)
            if c["cls"] == "a":
                s["a_cls_a_dur"] += w; s["a_cls_a_cells"] += 1
            else:
                s["a_cls_b_dur"] += w; s["a_cls_b_cells"] += 1
            if not c["rn_agree"]:
                s["a_rn_dis_dur"] += w
            if c["key_verdict"] == "disagree":
                s["a_key_dis_dur"] += w
    s["grid_b_root_fail_runs"] = len(_merge_runs(stem, bfail))
    s["grid_a_root_fail_runs"] = len(_merge_runs(stem, afail))
    cases = [(stem, c) for c in a8.batch_gate_cases(ours, m21, wir)]
    s["batch_gate_count"] = len(cases)
    mp = a8.build_mapping(cases, {stem: pg})["summary"]
    for k in ("still_failing_variant_b", "still_failing_variant_a",
              "disappeared_variant_b", "disappeared_variant_a"):
        s[k] = mp[k]
    return s


def _summary_totals(summary, preset):
    S = summary[preset]
    t = Counter()
    for k in SUM_KEYS:
        t[k] = S["agg"][k]
    for b, v in S["agg"]["bucket_dur"].items():
        t["bucket_" + b] = v
    t["grid_b_root_fail_runs"] = S["grid_b_root_fail_runs"]
    t["grid_a_root_fail_runs"] = S["grid_a_root_fail_runs"]
    t["batch_gate_count"] = S["batch_gate_count"]
    for k in ("still_failing_variant_b", "still_failing_variant_a",
              "disappeared_variant_b", "disappeared_variant_a"):
        t[k] = S["mapping_summary"][k]
    return t


_MEASURE_LINE = re.compile(r'^m(\d+)(var\d+)?\s')


def measure_line_tokens(path):
    """Every token after the measure number on a When in Rome file's measure lines (a variant
    line, which the readers skip, excluded): the tokens a side's parser reads as labels or skips."""
    toks = set()
    with open(path, encoding="utf-8") as f:
        for raw in f:
            line = raw.strip()
            m = _MEASURE_LINE.match(line)
            if m and not m.group(2):
                toks.update(line.split()[1:])
    return toks


def read_tokens(parse_file, tokens):
    """{token: True | False | None}: whether a side's own RomanText parser (its
    dcml_parser.parse_rntxt_file) reads the token as a label when it stands alone on a measure line
    after a key (`m1 C: <token>`): True when that parse gives a label, False when it gives none (the
    parser skips the token), None when the parse raises (no evidence either way). The evidence of
    OI-410's "label newly read" (newly_read)."""
    import tempfile
    out = {}
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "analysis.txt"
        for tok in sorted(tokens):
            p.write_text(f"m1 C: {tok}\n", encoding="utf-8")
            try:
                out[tok] = bool(parse_file(str(p)))
            except Exception:
                out[tok] = None
    return out


def side_worker(args):
    """One side: import its grader from --tools-dir (and nothing from this file's folder), grade
    every stem as a8 does, and write the per-chorale sums, the run lists, the loader's view of
    every stem, its own parse of every graded When in Rome file and its own reading of every token
    of those files (OI-410), and the dump's agreement with the loader to --worker-out."""
    own = str(Path(__file__).resolve().parent)
    sys.path[:] = [p for p in sys.path if p and str(Path(p).resolve()) != own]
    tools = Path(args.tools_dir).resolve()
    sys.path.insert(0, str(tools))
    import a8_rebaseline_measure as a8    # noqa: E402
    import compare_analyses as cmp        # noqa: E402
    import dcml_parser as dcml            # noqa: E402
    import robust_stop_diff as rsd        # noqa: E402
    for mod in (a8, cmp, dcml, rsd):
        if Path(mod.__file__).resolve().parent != tools:
            raise SystemExit(f"{mod.__name__} imported from {mod.__file__}, not {tools}")
    corpus_root = Path(args.corpus_root).resolve()
    wir_dir = str(Path(args.wir_dir).resolve())
    takes_score_root = "score_root" in inspect.signature(dcml.load_wir_regions).parameters
    stop_exc = getattr(dcml, "WirPlacementStop", None)
    left_out_list = dcml.wir_left_out_stems() if hasattr(dcml, "wir_left_out_stems") else {}
    has_status = hasattr(dcml, "wir_placement_status")
    offset_of = getattr(dcml, "wir_transposition_offset", lambda s: 0)
    parse_file = getattr(dcml, "parse_rntxt_file", None)
    tokens = set()

    def load(stem):
        if takes_score_root:
            return dcml.load_wir_regions(wir_dir, stem, score_root=str(corpus_root))
        return dcml.load_wir_regions(wir_dir, stem)

    out = {"tools_dir": str(tools),
           "modules": {m.__name__: {"file": m.__file__,
                                    "sha256": hashlib.sha256(Path(m.__file__).read_bytes()).hexdigest()}
                       for m in (a8, cmp, dcml, rsd)},
           "loader": {"takes_score_root": takes_score_root,
                      "has_leave_out_list": hasattr(dcml, "wir_left_out_stems"),
                      "has_placement_status": has_status,
                      "has_stop": stop_exc is not None},
           "offsets_file": getattr(dcml, "_TRANSPOSE_OFFSETS_PATH", None),
           "exclusions_file": getattr(dcml, "WIR_EXCLUSIONS_PATH", None),
           "left_out_list": left_out_list,
           "per": {}, "replica": {}, "runs": {}, "stops": {}, "status": {}, "transposition": {},
           "wir_files": {}, "score_files": {}, "left_out_lengths": {}, "loader_ticks": {},
           "parsed": {}, "token_read": {}}
    summary = json.loads((Path(args.a8_dir) / "summary.json").read_text(encoding="utf-8"))
    for preset in PRESETS:
        per = {}
        lengths = {}
        for ours_path in sorted((corpus_root / preset).glob("*.ours.json")):
            stem = ours_path.name[:-len(".ours.json")]
            try:
                _, ours = cmp.load_analysis(ours_path)
            except (OSError, ValueError, KeyError, TypeError):
                continue
            if not ours:
                continue
            m21_path = corpus_root / preset / f"{stem}.music21.json"
            m21 = []
            if m21_path.exists():
                try:
                    m21 = cmp.load_analysis(m21_path)[1]
                except (OSError, ValueError, KeyError, TypeError):
                    m21 = []
            wp = dcml.find_wir_file(wir_dir, stem)
            if wp is None:
                continue
            out["wir_files"][stem] = wp
            if stem in left_out_list:
                lengths[stem] = max(r.end_tick for r in ours) - min(r.start_tick for r in ours)
                continue
            try:
                wir = load(stem)
            except Exception as exc:
                if stop_exc is not None and isinstance(exc, stop_exc):
                    out["stops"][stem] = f"{type(exc).__name__}: {exc.reason}"
                continue
            if not wir:
                continue
            per[stem] = dict(_piece_sums(a8, stem, ours, wir, m21))
            if preset == "baroque":
                spans = cmp._dcml_time_spans(ours, wir)
                out["loader_ticks"][stem] = [[r.measure_number, r.beat, r.chord_symbol, r.root_pc,
                                              s, e] for r, (s, e) in zip(wir, spans)]
                out["transposition"][stem] = offset_of(stem)
                if parse_file is not None:
                    try:
                        out["parsed"][stem] = [[r.measure_number, r.beat, r.chord_symbol]
                                               for r in parse_file(wp)]
                    except Exception:
                        out["parsed"][stem] = None
                    tokens |= measure_line_tokens(wp)
                if has_status:
                    st = dcml.wir_placement_status(wir_dir, stem, score_root=str(corpus_root))
                    out["status"][stem] = {"placed": st["placed"], "reason": st["reason"],
                                           "score": st["score"], "left_out": st.get("left_out"),
                                           "unfold": st.get("unfold")}
                    out["score_files"][stem] = st["score"]
        out["per"][preset] = per
        out["left_out_lengths"][preset] = lengths
        tot = Counter()
        for s in per.values():
            tot.update(s)
        want = _summary_totals(summary, preset)
        diffs = {k: [tot.get(k, 0), v] for k, v in want.items() if tot.get(k, 0) != v}
        out["replica"][preset] = {"reproduces": not diffs, "differences": diffs}
        runs = {}
        for var in ("a", "b"):
            r = rsd.parse_runs(Path(args.a8_dir) / f"{preset}_variant_{var}_root_fail_runs.txt")
            runs[var] = [[k[0], k[1], k[2], k[3], v[0], v[1]] for k, v in r.items()]
        out["runs"][preset] = runs
    if parse_file is not None:
        out["token_read"] = read_tokens(parse_file, tokens)
    # the dump against the loader (baroque ticks, label by label)
    dump = json.loads(Path(args.dump).read_text(encoding="utf-8"))
    rows = defaultdict(list)
    for row in dump["labels"]:
        L = dict(zip(dump["label_fields"], row))
        rows[L["stem"]].append([L["measure"], L["beat"], L["label"], L["root_pc"], L["tick"],
                                L["span_end"]])
    mism = sorted(s for s in set(rows) | set(out["loader_ticks"])
                  if rows.get(s) != out["loader_ticks"].get(s))
    out["dump_matches_loader"] = not mism
    out["dump_mismatch_stems"] = mism
    Path(args.worker_out).write_text(json.dumps(out, default=str), encoding="utf-8")
    return 0


def run_sides(args, out_dir):
    """Run the two side workers in parallel, each in its own process."""
    procs = {}
    for side in ("before", "after"):
        wo = out_dir / f"side_{side}.json"
        cmd = [sys.executable, str(Path(__file__).resolve()), "--side-worker",
               "--tools-dir", getattr(args, f"{side}_tools_dir"),
               "--corpus-root", args.corpus_root, "--wir-dir", args.wir_dir,
               "--a8-dir", getattr(args, f"{side}_a8"), "--dump", getattr(args, f"{side}_dump"),
               "--worker-out", str(wo)]
        log = open(out_dir / f"side_{side}.log", "w", encoding="utf-8")
        procs[side] = (subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT), wo, log)
    res = {}
    for side, (p, wo, log) in procs.items():
        rc = p.wait()
        log.close()
        if rc != 0:
            raise SystemExit(f"the {side} side's worker failed (exit {rc}); see "
                             f"{out_dir / f'side_{side}.log'}")
        res[side] = json.loads(wo.read_text(encoding="utf-8"))
    return res


# ══════════════════════════════════════════════════════════════════════════════════════════
# This process's own helpers: the score, its bars, the beat rule, the notes (never a side's)
# ══════════════════════════════════════════════════════════════════════════════════════════

_STEP_PC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
_SCORE_CACHE = {}


def _musicxml_root(path):
    import xml.etree.ElementTree as ET
    if str(path).lower().endswith(".mxl"):
        import zipfile
        with zipfile.ZipFile(path) as z:
            c = ET.fromstring(z.read("META-INF/container.xml"))
            return ET.fromstring(z.read(c.find(".//rootfile").get("full-path")))
    return ET.parse(path).getroot()


def score_measures_and_notes(path):
    """(written measures [(number, start_q, length_q, ts or None)], notes [(on_tick, off_tick,
    pc)]) of a MusicXML score: a measure's length is the furthest point any part reaches in it,
    the time signature the first part's; notes are every pitched, non-grace note (written pitch)."""
    key = str(Path(path).resolve())
    if key in _SCORE_CACHE:
        return _SCORE_CACHE[key]
    root = _musicxml_root(path)
    parts = root.findall("part")
    per_part_len = []
    per_part_notes = []
    numbers = None
    ts_at = {}
    for pi, part in enumerate(parts):
        div = None
        lens = []
        nums = []
        notes = []
        for mi, meas in enumerate(part.findall("measure")):
            nums.append(meas.get("number"))
            cur = last = far = Fraction(0)
            mnotes = []
            for el in meas:
                if el.tag == "attributes":
                    d = el.find("divisions")
                    if d is not None:
                        div = int(d.text)
                    t = el.find("time")
                    if pi == 0 and t is not None and t.find("beats") is not None:
                        ts_at[mi] = (int(t.find("beats").text), int(t.find("beat-type").text))
                elif el.tag == "note":
                    if el.find("grace") is not None:
                        continue
                    de = el.find("duration")
                    dur = Fraction(int(de.text), div) if de is not None else Fraction(0)
                    if el.find("chord") is not None:
                        on = last
                        far = max(far, last + dur)
                    else:
                        on = cur
                        last = cur
                        cur += dur
                        far = max(far, cur)
                    p = el.find("pitch")
                    if p is not None:
                        alt = p.find("alter")
                        pc = (_STEP_PC[p.find("step").text]
                              + (int(float(alt.text)) if alt is not None else 0)) % 12
                        mnotes.append((on, dur, pc))
                elif el.tag == "backup":
                    cur -= Fraction(int(el.find("duration").text), div)
                elif el.tag == "forward":
                    cur += Fraction(int(el.find("duration").text), div)
                    far = max(far, cur)
            lens.append(far)
            notes.append(mnotes)
        per_part_len.append(lens)
        per_part_notes.append(notes)
        if numbers is None:
            numbers = nums
    measures = []
    pos = Fraction(0)
    ts = None
    for i, num in enumerate(numbers or []):
        if i in ts_at:
            ts = ts_at[i]
        length = max(pl[i] for pl in per_part_len if i < len(pl))
        measures.append((num, pos, length, ts))
        pos += length
    notes = []
    for pn in per_part_notes:
        for mi, mnotes in enumerate(pn):
            if mi >= len(measures):
                break
            base = measures[mi][1]
            for on, dur, pc in mnotes:
                notes.append(((base + on) * TPQ, (base + on + dur) * TPQ, pc))
    _SCORE_CACHE[key] = (measures, notes)
    return measures, notes


def sounding(notes, tick):
    return {pc for (on, off, pc) in notes if on <= tick < off}


_TS_LINE = re.compile(r'^Time\s*Signature\s*:\s*(.*)$', re.IGNORECASE)
_TS_FRAC = re.compile(r'(\d+)\s*/\s*(\d+)')


def file_time_signatures(path):
    """The When in Rome file's meters as change points [(first measure, (n, d))] (music21's
    default 4/4 until a `Time Signature:` line; a line before the first measure applies from the
    start)."""
    changes = [(-1, (4, 4))]
    pending = None
    seen = False
    for raw in open(path, encoding="utf-8"):
        line = raw.strip()
        m = _TS_LINE.match(line)
        if m:
            fr = _TS_FRAC.search(m.group(1))
            if fr:
                pending = (int(fr.group(1)), int(fr.group(2)))
            continue
        mm = re.match(r'^m(\d+)', line)
        if not mm:
            continue
        if pending is not None:
            if seen:
                changes.append((int(mm.group(1)), pending))
            else:
                changes = [(-1, pending)]
            pending = None
        seen = True
    return changes


def ts_at(changes, measure):
    ts = changes[0][1]
    for first, t in changes:
        if first <= measure:
            ts = t
    return ts


def bar_q(ts):
    return Fraction(4 * ts[0], ts[1])


def beat_offset(beat, ts):
    """music21's RomanText beat offset (romanText.rtObjects.RTBeat.getOffset) for a simple n/d
    meter: the meter's own beat, .33/.66 read as thirds, a beat beyond the last beat offset 0."""
    n, d = ts
    count = {2: 2, 6: 2, 9: 3, 4: 4, 12: 4}.get(n, (1 if d >= 8 else 3) if n == 3
                                                 else (n // 3 if n >= 15 and n % 3 == 0 else n))
    unit = bar_q(ts) / count
    whole = int(beat // 1)
    x = beat - whole
    frac = next((v for v in (Fraction(1, 3), Fraction(2, 3), Fraction(1, 6), Fraction(5, 6))
                 if abs(x - float(v)) <= 1e-2), None)
    if frac is None:
        frac = Fraction(x).limit_denominator(1 << 20)
    if whole - 1 > count - 1:
        return Fraction(0)
    return (whole - 1) * unit + unit * frac


def wir_bars(measures, changes):
    """The score's bars counted as When in Rome counts them: {bar: (start_q, length_q, pieces)}
    (a short first measure is bar 0; consecutive written measures adding up to one bar of the
    file's meter are one bar)."""
    bars = {}
    if not measures:
        return bars
    i = 0
    n = 1
    first_ts = measures[0][3] or ts_at(changes, 1)
    if 0 < measures[0][2] < bar_q(first_ts):
        bars[0] = (measures[0][1], measures[0][2], [measures[0]])
        i = 1
    while i < len(measures):
        target = bar_q(ts_at(changes, n))
        total = measures[i][2]
        j = i + 1
        while total < target and j < len(measures) and total + measures[j][2] <= target:
            total += measures[j][2]
            j += 1
        if total != target:
            j = i + 1
            total = measures[i][2]
        bars[n] = (measures[i][1], total, measures[i:j])
        i = j
        n += 1
    return bars


def score_path_for(stem, corpus_root, status):
    p = (status or {}).get("score")
    if p:
        return p
    for suf in (".xml", ".musicxml", ".mxl"):
        q = Path(corpus_root) / f"{stem}{suf}"
        if q.is_file():
            return str(q)
    return None


# ══════════════════════════════════════════════════════════════════════════════════════════
# The checks
# ══════════════════════════════════════════════════════════════════════════════════════════

def sha256_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


LF_HASH_NOTE = ("sha256 of the file's bytes with CRLF replaced by LF (the git object's content), so "
                "a checkout's line endings do not change it")


def sha256_file_lf(p):
    """sha256 of the file's bytes with every CRLF replaced by LF: the same for a CRLF and an LF
    checkout of one content (reviewer 2 of run 4, point 8). The replacement is the tools' one
    CRLF -> LF canonicalization, canonicalize_lf (OI-195; #6), not a second copy of it."""
    return hashlib.sha256(canonicalize_lf(Path(p).read_bytes())).hexdigest()


def input_file_record(path):
    """The fingerprint (#16) of a side's offsets file or leave-out list: its path, its
    line-ending-independent sha256 (None when the side has no such file) and how the hash is taken."""
    ok = bool(path) and Path(path).is_file()
    return {"path": path, "sha256": sha256_file_lf(path) if ok else None,
            "sha256_of": LF_HASH_NOTE}


def load_json(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def fmt_int(x):
    return f"{x:,}"


def pct(n, d):
    return 100.0 * n / d if d else 0.0


def read_dump(path):
    """A placement dump's labels as dicts, each with its pass (the dump's own field, or the
    label's occurrence among the stem's rows when the dump predates it)."""
    d = load_json(path)
    fields = d["label_fields"]
    labels = []
    seen = Counter()
    for row in d["labels"]:
        L = dict(zip(fields, row))
        if "pass" not in L:
            k = (L["stem"], L["measure"], L["beat"], L["label"])
            seen[k] += 1
            L["pass"] = seen[k]
        labels.append(L)
    d["labels"] = labels
    return d


def by_stem(dump):
    out = defaultdict(list)
    for L in dump["labels"]:
        out[L["stem"]].append(L)
    return out


def label_key(L):
    return (L["measure"], L["beat"], L["label"], L["pass"])


def unfolded_stems(side):
    return {s for s, st in side["status"].items() if ((st or {}).get("unfold") or {}).get("fired")}


def passages_of(side, stem):
    u = (side["status"].get(stem) or {}).get("unfold") or {}
    return [{"start": (P["start_bar"], Fraction(P["start_offset"])),
             "end": (P["end_bar"], Fraction(P["end_offset"])),
             "quarters": Fraction(P["quarters"])} for P in u.get("passages", [])]


def unfold_shift_q(passages, pos, pas):
    """The quarters a label at file position `pos` on pass `pas` lies after its file-numbered
    position once the passages are unfolded: every passage ending at or before it, plus its own
    passage on the second pass."""
    q = Fraction(0)
    for P in passages:
        if pos >= P["end"]:
            q += P["quarters"]
        elif pos >= P["start"]:
            if pas == 2:
                q += P["quarters"]
            break
        else:
            break
    return q


def music21_placement(wir_path):
    """{(measure, offset in the nominal bar): flat tick} from music21's own reading of the file."""
    from music21 import converter, roman, stream
    s = converter.parse(wir_path, format="romantext")
    p = s.parts[0] if s.parts else s
    out = {}
    for M in p.getElementsByClass(stream.Measure):
        pad = Fraction(M.paddingLeft).limit_denominator(10000)
        mo = Fraction(M.offset).limit_denominator(10000)
        for rn in M.getElementsByClass(roman.RomanNumeral):
            o = Fraction(rn.offset).limit_denominator(10000)
            out.setdefault((M.number, o + pad), int(round((mo + o) * TPQ)))
    return out


def music21_file_numbered(labels, changes):
    """Predict music21's tick for each label from the file alone: the pickup music21 infers from
    the first measure-0 label, then every bar as long as the file's meter (no unfolding)."""
    m0 = [L for L in labels if L["measure"] == 0]
    ts0 = ts_at(changes, 0)
    first_off = min((beat_offset(L["beat"], ts0) for L in m0), default=Fraction(0))
    pickup = bar_q(ts0) - first_off if m0 else Fraction(0)
    start = {}
    pos = pickup
    for n in range(1, max(L["measure"] for L in labels) + 1):
        start[n] = pos
        pos += bar_q(ts_at(changes, n))
    out = []
    for L in labels:
        n = L["measure"]
        if n == 0:
            out.append(int(round((beat_offset(L["beat"], ts0) - first_off) * TPQ)))
        else:
            out.append(int(round((start[n] + beat_offset(L["beat"], ts_at(changes, n))) * TPQ)))
    return out, pickup


def structural_notes(bars, changes, upto=None):
    """The bars (1 .. upto, the last bar excluded) whose written length is not one bar of the
    score's own meter."""
    last = max(bars)
    out = []
    for n in sorted(bars):
        if n <= 0 or n >= last or (upto is not None and n > upto):
            continue
        start, length, pieces = bars[n]
        sts = pieces[0][3] if pieces else None
        if not sts:
            continue
        if length != bar_q(sts):
            fts = ts_at(changes, n)
            out.append(f"bar {n} written {length} quarters ({' + '.join(p[0] for p in pieces)}), "
                       f"the score's meter {sts[0]}/{sts[1]} gives {bar_q(sts)}, the file's "
                       f"{fts[0]}/{fts[1]}")
    return out


def _places(rows):
    """A side's parse of one file ([measure, beat, label] rows) as {(measure, beat): [labels]}."""
    out = defaultdict(list)
    for m, b, lab in rows:
        out[(m, b)].append(lab)
    return out


def newly_read(stem, before_labels, after_labels, sb, sa):
    """OI-410's "label newly read", from the evidence both sides' own parsers give (the side
    workers' `parsed` and `token_read`; never the stem): {(side, label key): explanation}, side
    "after" for a label the after side reads and the before side did not, "before" for the label
    such a label replaces.

    A label added after (no label with its key before) is newly read when the before side's parser
    does not read its token (read_tokens: False), the after side's does (True), the after side's
    parse of the file has the token at that measure and beat, and the before side has no label at
    its tick (its dump) and its parse none at that measure and beat. It replaces a label X when the
    before side has instead exactly one label at that tick, X, at the same measure and beat, X has
    no label with its key after, the before side's parse has X alone there and the after side's
    parse has no X there: X is then classed with it. Nothing else is classed here."""
    pb_rows = (sb.get("parsed") or {}).get(stem)
    pa_rows = (sa.get("parsed") or {}).get(stem)
    if pb_rows is None or pa_rows is None:
        return {}
    pb, pa = _places(pb_rows), _places(pa_rows)
    rb, ra = sb.get("token_read") or {}, sa.get("token_read") or {}
    keys_b = {label_key(L) for L in before_labels}
    keys_a = {label_key(L) for L in after_labels}
    out = {}
    for y in after_labels:
        ky = label_key(y)
        if ky in keys_b:
            continue
        tok = y["label"]
        place = (y["measure"], y["beat"])
        if rb.get(tok) is not False or ra.get(tok) is not True or tok not in pa.get(place, []):
            continue
        reading = (f"the before side's parser does not read {tok!r} as a label and the after "
                   f"side's does (each alone on a measure line, through its own tools dir); the "
                   f"after side's parse of the file has it at m{place[0]} b{place[1]}")
        at_tick = [x for x in before_labels if x["tick"] == y["tick"]]
        if not at_tick:
            if pb.get(place):
                continue
            out[("after", ky)] = (reading + f"; the before side has no label at tick {y['tick']} "
                                  f"and its parse none at that measure and beat")
            continue
        if len(at_tick) != 1:
            continue
        x = at_tick[0]
        kx = label_key(x)
        if ((x["measure"], x["beat"]) != place or kx in keys_a
                or pb.get(place) != [x["label"]] or x["label"] in pa.get(place, [])):
            continue
        out[("after", ky)] = (reading + f"; it replaces {x['label']!r}, the before side's label "
                              f"at the same tick {y['tick']}")
        out[("before", kx)] = (f"replaced at the same tick {x['tick']} by {tok!r} (m{place[0]} "
                               f"b{place[1]}), a label the before side's parser does not read and "
                               f"the after side's reads")
    return out


def check2(before, after, sb, sa, corpus_root, role):
    """Every moved, added or removed label with its cause; labels whose root changed."""
    B, A = by_stem(before), by_stem(after)
    unf_after = unfolded_stems(sa)
    left_after = set(sa["left_out_list"])
    moved, problems, roots = [], [], []
    for stem in sorted(set(B) | set(A)):
        lb = {label_key(L): L for L in B.get(stem, [])}
        la = {label_key(L): L for L in A.get(stem, [])}
        if stem not in A:
            cause = LEFT_OUT if stem in left_after else "UNEXPLAINED (graded before, not after)"
            for L in B[stem]:
                moved.append({"stem": stem, "measure": L["measure"], "beat": L["beat"],
                              "label": L["label"], "pass": L["pass"], "before": L["tick"],
                              "after": None, "shift": None, "cause": cause})
            continue
        if stem not in B:
            problems.append(f"{stem}: graded after, not before")
            continue
        wp = sa["wir_files"].get(stem) or sb["wir_files"].get(stem)
        changes = file_time_signatures(wp)
        sp = score_path_for(stem, corpus_root, sa["status"].get(stem))
        bars = wir_bars(score_measures_and_notes(sp)[0], changes) if sp else None
        passages = passages_of(sa, stem) if stem in unf_after else []
        m21_pred = None
        if stem in unf_after:
            m21_pred = dict(zip([label_key(L) for L in A[stem]],
                                music21_file_numbered(A[stem], changes)[0]))
        newly = newly_read(stem, B[stem], A[stem], sb, sa)
        for k in sorted(set(lb) | set(la), key=lambda k: (k[0], k[1], k[3])):
            x, y = lb.get(k), la.get(k)
            if x is not None and y is not None and x["root_pc"] != y["root_pc"]:
                off_b = sb["transposition"].get(stem, 0)
                off_a = sa["transposition"].get(stem, 0)
                rr = {"stem": stem, "measure": k[0], "beat": k[1], "label": k[2], "pass": k[3],
                      "before": x["root_pc"], "after": y["root_pc"],
                      "tick_before": x["tick"], "tick_after": y["tick"]}
                if off_b != off_a:
                    rr["cause"] = TRANSPOSED
                elif x["tick"] == y["tick"]:
                    rr["cause"] = ROOT_CHANGED
                    rr["explanation"] = (f"the label {k[2]!r} at the same tick {y['tick']} on both "
                                         f"sides, root pitch class {x['root_pc']} before and "
                                         f"{y['root_pc']} after, the transposition offset "
                                         f"{off_a} on both")
                else:
                    rr["cause"] = "UNEXPLAINED (the root changed, the offset did not)"
                roots.append(rr)
            if x is not None and y is not None and x["tick"] == y["tick"]:
                continue
            rec = {"stem": stem, "measure": k[0], "beat": k[1], "label": k[2], "pass": k[3],
                   "before": x["tick"] if x else None, "after": y["tick"] if y else None}
            rec["shift"] = (rec["after"] - rec["before"]) if (x and y) else None
            if role == "same-placement":
                rec["cause"] = "UNEXPLAINED (no label may move in this run)"
            elif y is None:
                if ("before", k) in newly:
                    rec["cause"] = NEWLY_READ
                    rec["explanation"] = newly[("before", k)]
                else:
                    rec["cause"] = "UNEXPLAINED (a label graded before is missing after)"
            elif ("after", k) in newly and stem not in unf_after:
                rec["cause"] = NEWLY_READ
                rec["explanation"] = newly[("after", k)]
            elif stem in unf_after:
                ts = ts_at(changes, k[0])
                pos = (k[0], beat_offset(k[1], ts))
                shift = unfold_shift_q(passages, pos, k[3])
                want = m21_pred[k] + int(round(shift * TPQ))
                if y["tick"] != want:
                    rec["cause"] = (f"UNEXPLAINED (unfolded chorale: the tick is not music21's "
                                    f"file-numbered position {m21_pred[k]} + the passages before "
                                    f"it, {shift} quarters)")
                elif ("after", k) in newly:
                    rec["cause"] = NEWLY_READ
                    rec["explanation"] = (newly[("after", k)] + f"; its tick is music21's "
                                          f"file-numbered position + {shift} quarters")
                elif x is None:
                    rec["cause"] = UNFOLDED + " (second pass added)"
                    rec["explanation"] = (f"a copy of the label at the second pass: music21's "
                                          f"file-numbered position + {shift} quarters")
                elif shift:
                    rec["cause"] = UNFOLDED
                    rec["explanation"] = (f"after the written-out repeat: music21's file-numbered "
                                          f"position + {shift} quarters")
                else:
                    rec["cause"] = _classify_g3(rec, k, changes, bars)
            else:
                rec["cause"] = _classify_g3(rec, k, changes, bars)
            moved.append(rec)
    return moved, problems, roots


def _classify_g3(rec, k, changes, bars):
    """Run 2's classes for a label moved from the old measure-anchor placement (which put beat b at
    (b − 1) quarters into the bar the analysis numbers m)."""
    m, beat = k[0], k[1]
    if bars is None or rec["before"] is None:
        return "UNEXPLAINED (no score)"
    if m == 0:
        return "pickup"
    ts = ts_at(changes, m)
    off = beat_offset(beat, ts)
    d_beat = int(round(off * TPQ)) - int(round((beat - 1) * TPQ))
    d_bar = rec["after"] - rec["before"] - d_beat
    split = m in bars and len(bars[m][2]) > 1
    if d_bar != 0 and split:
        return "split bar" + (" (and beat unit)" if d_beat else "")
    if d_bar != 0:
        notes = structural_notes(bars, changes, upto=m)
        if notes:
            rec["explanation"] = ("the score writes a bar at or before this one with another "
                                  "length than its own meter, so the old anchors (the analysis's "
                                  "numbering, a count on the score's metrical grid) are off from "
                                  "there on: " + "; ".join(notes))
            return "other"
        return "UNEXPLAINED (the bar start moved, no structural cause found)"
    if d_beat != 0:
        rec["explanation"] = (f"the file's meter {ts[0]}/{ts[1]} beats in a unit other than the "
                              f"quarter; music21 reads .33/.66 as thirds")
        return "beat unit"
    return "UNEXPLAINED (moved without a bar or beat change)"


def against_run2(after, sa, run2_path, before=None, moved=None):
    """Every label whose tick differs from run 2's committed ticks_after.json, explained: only the
    chorales the after side unfolds or leaves out may differ, and a chorale whose every differing
    label is one check 2 classed "label newly read" (`moved`) where run 2's entry equals the before
    dump's (`before`) (OI-410). The comparison is by tick, so a root changed at an unchanged place
    gives no row here."""
    r2 = by_stem(read_dump(run2_path))
    A = by_stem(after)
    Bt = {s: {label_key(L): L["tick"] for L in Ls} for s, Ls in by_stem(before).items()} \
        if before is not None else {}
    newly = {(r["stem"], (r["measure"], r["beat"], r["label"], r["pass"]))
             for r in (moved or []) if r["cause"] == NEWLY_READ}
    unf, left = unfolded_stems(sa), set(sa["left_out_list"])
    rows = []
    for stem in sorted(set(r2) | set(A)):
        a = {label_key(L): L["tick"] for L in A.get(stem, [])}
        b = {label_key(L): L["tick"] for L in r2.get(stem, [])}
        if a == b:
            continue
        differing = [k for k in set(a) | set(b) if a.get(k) != b.get(k)]
        diff = len(differing)
        if stem in left and stem not in A:
            cause = LEFT_OUT + ": its labels are gone"
        elif stem in unf:
            cause = UNFOLDED + ": re-placed (run 2 graded it on the old placement), its second-pass labels added"
        elif stem in Bt and all((stem, k) in newly and b.get(k) == Bt[stem].get(k)
                                for k in differing):
            cause = (NEWLY_READ + ": every differing label is one check 2 classes so, and run 2's "
                     "tick for it equals the before side's")
        else:
            cause = "UNEXPLAINED"
        rows.append({"stem": stem, "labels_differing": diff, "run2_labels": len(b),
                     "labels_here": len(a), "cause": cause})
    return rows


def root_test(dump, sa, corpus_root):
    """Per graded chorale: run 2's root_sounding measure (a label counts when its root pitch class
    sounds in the score at its tick; every label counts in the total), and, under 85 %, every label
    whose root does not sound (stem, measure, beat, pass, label, root pitch class, tick). No cause
    is assigned: every chorale under 85 % is examined before the re-baseline (ruled 2026-12-22,
    11:33, Q6)."""
    A = by_stem(dump)
    out = {}
    n_all = t_all = 0
    for stem, labels in sorted(A.items()):
        sp = score_path_for(stem, corpus_root, sa["status"].get(stem))
        notes = score_measures_and_notes(sp)[1] if sp else []

        def sounds(L):
            t = L["tick"]
            return (L["root_pc"] is not None and t is not None and t >= 0
                    and L["root_pc"] in sounding(notes, t))
        silent = [L for L in labels if not sounds(L)]
        n = len(labels) - len(silent)
        n_all += n
        t_all += len(labels)
        rec = {"sounding": n, "labels": len(labels), "share": n / len(labels) if labels else 1.0}
        if rec["share"] < ROOT_TEST_THRESHOLD:
            rec["not_sounding"] = [{"stem": stem, "measure": L["measure"], "beat": L["beat"],
                                    "pass": L["pass"], "label": L["label"],
                                    "root_pc": L["root_pc"], "tick": L["tick"]} for L in silent]
        out[stem] = rec
    return out, (n_all, t_all)


def check3(after, sa, corpus_root):
    """music21's whole-file placement against every label; each difference explained."""
    import music21
    per_stem = {}
    unf = unfolded_stems(sa)
    for stem, labels in sorted(by_stem(after).items()):
        wp = sa["wir_files"].get(stem)
        m21 = music21_placement(wp)
        changes = file_time_signatures(wp)
        diffs, missing = [], []
        for L in labels:
            key = (L["measure"], beat_offset(L["beat"], ts_at(changes, L["measure"])))
            t = m21.get(key)
            if t is None:
                missing.append(L)
            elif t != L["tick"]:
                diffs.append((L, t))
        if not diffs and not missing:
            continue
        if not sa["loader"]["takes_score_root"]:
            expl = {"ok": False, "expected": False,
                    "text": "the grader before run 2's repair (the old measure-anchor placement, on "
                            "our own analysis's bars): its ticks are not placed from the score, and "
                            "check 3 does not explain them (reported)"}
        else:
            expl = explain_check3(stem, labels, diffs, changes, corpus_root, sa, stem in unf)
        sp = score_path_for(stem, corpus_root, sa["status"].get(stem))
        notes = score_measures_and_notes(sp)[1] if sp else []

        def sounds(L, t):
            return (L["root_pc"] is not None and t is not None and t >= 0
                    and L["root_pc"] in sounding(notes, t))
        rows = [{"measure": L["measure"], "beat": L["beat"], "label": L["label"], "pass": L["pass"],
                 "grader": L["tick"], "music21": t, "root_sounds_grader": sounds(L, L["tick"]),
                 "root_sounds_music21": sounds(L, t)} for L, t in diffs]
        per_stem[stem] = {"labels_differ": len(diffs), "labels_not_in_music21": len(missing),
                          "of": len(labels), "explanation": expl["text"],
                          "explained": expl["ok"], "expected": expl["expected"],
                          "unfolded": stem in unf,
                          "root_sounds_grader": sum(r["root_sounds_grader"] for r in rows),
                          "root_sounds_music21": sum(r["root_sounds_music21"] for r in rows),
                          "labels": rows,
                          "not_in_music21": [{"measure": L["measure"], "beat": L["beat"],
                                              "label": L["label"]} for L in missing]}
    return per_stem, music21.__version__


def decide_check3(after, sa, before, sb, corpus_root):
    """Check 3's record, the music21 version and check 3's verdict.

    The verdict is music21's whole-file placement alone: held iff every chorale whose labels differ
    from music21's placement is an expected one and explained. The root test is run on both sides
    and lists every chorale under 85 % with its labels whose root does not sound; it lists, it does
    not judge: a chorale under 85 % is examined before the re-baseline, never stopped on here
    (ruled 2026-12-22, 11:33, Q6). Without music21 the check cannot run and is not held."""
    try:
        c3, m21v = check3(after, sa, corpus_root)
        outside = sorted(s for s, v in c3.items() if not (v["expected"] and v["explained"]))
        rt, rt_tot = root_test(after, sa, corpus_root)
        rt_b, rt_b_tot = root_test(before, sb, corpus_root)
        under = {s: v for s, v in rt.items() if v["share"] < ROOT_TEST_THRESHOLD}
        record = {"music21": m21v, "stems_differing": c3, "outside_expected": outside,
                  "root_test": {"threshold": ROOT_TEST_THRESHOLD, "after": rt,
                                "after_total": rt_tot, "before_total": rt_b_tot,
                                "before_shares": {s: v["share"] for s, v in rt_b.items()},
                                "under_threshold": sorted(under)}}
        h3 = not outside
    except ImportError:
        m21v = None
        h3 = False
        record = {"music21": None, "error": "music21 is not installed"}
    return record, m21v, h3


def explain_check3(stem, labels, diffs, changes, corpus_root, sa, unfolded):
    """Predict music21's tick for every differing label from the file's own numbering (music21
    sizes each bar by the file's meter, infers the pickup from the first measure-0 label and does
    not unfold) and say which written bars, or which unfolded passages, make the two differ."""
    expected = stem in EXPECTED_CHECK3 or unfolded
    pred_all, m21_pickup = music21_file_numbered(labels, changes)
    pred = {id(L): p for L, p in zip(labels, pred_all)}
    ok = all(pred[id(L)] == t for L, t in diffs)
    reasons = set()
    if unfolded:
        passages = passages_of(sa, stem)
        for L, t in diffs:
            pos = (L["measure"], beat_offset(L["beat"], ts_at(changes, L["measure"])))
            if L["tick"] - t != int(round(unfold_shift_q(passages, pos, L["pass"]) * TPQ)):
                ok = False
        reasons.add(f"the written-out repeat is unfolded ({len(passages)} passage"
                    f"{'s' if len(passages) > 1 else ''}): music21 does not unfold, so its tick is "
                    f"the file-numbered position (equal to the prediction on every differing "
                    f"label: {'yes' if ok else 'NO'}), and the grader's tick is that position plus "
                    f"the passages before the label")
    else:
        sp = score_path_for(stem, corpus_root, sa["status"].get(stem))
        bars = wir_bars(score_measures_and_notes(sp)[0], changes) if sp else {}
        m0 = [L for L in labels if L["measure"] == 0]
        score_pickup = bars[0][1] if 0 in bars else Fraction(0)
        if 0 in bars and not m0:
            reasons.add(f"the score has a pickup of {score_pickup} quarters and the file no "
                        f"measure-0 line, so music21 starts measure 1 at 0")
        elif m0 and m21_pickup != score_pickup:
            reasons.add(f"music21 infers a pickup of {m21_pickup} quarters from the first "
                        f"measure-0 label; the score's pickup is {score_pickup}")
        last = max(bars) if bars else 0
        for n in sorted(x for x in bars if 1 <= x < last):
            file_len = bar_q(ts_at(changes, n))
            if bars[n][1] != file_len:
                reasons.add(f"bar {n} is written {bars[n][1]} quarters "
                            f"({', '.join(p[0] for p in bars[n][2])}); the file's meter gives "
                            f"{file_len}")
    text = "; ".join(sorted(reasons)) if reasons else "no structural difference found"
    if not ok:
        text = "UNEXPLAINED: the prediction does not reproduce music21's ticks; " + text
    return {"ok": ok and bool(reasons), "expected": expected, "text": text}


def cause_class(cause):
    """The class a cause is counted under (check 2's table, check 4's causes)."""
    if cause.startswith("UNEXPLAINED"):
        return "UNEXPLAINED"
    for c in (LEFT_OUT, UNFOLDED, TRANSPOSED, NEWLY_READ, ROOT_CHANGED):
        if cause.startswith(c):
            return c
    return cause.split(" (")[0]


def check4(sb, sa, a8_before, a8_after, moved, roots):
    causes_by_stem = defaultdict(set)
    for r in moved:
        causes_by_stem[r["stem"]].add(r["cause"] if r["cause"].startswith("UNEXPLAINED")
                                      else cause_class(r["cause"]))
    for r in roots:
        causes_by_stem[r["stem"]].add(r["cause"])
    for s in set(sb["transposition"]) & set(sa["transposition"]):
        if sb["transposition"][s] != sa["transposition"][s]:
            causes_by_stem[s].add(TRANSPOSED)
    out = {}
    unexplained = 0
    for preset in PRESETS:
        pr = {}
        for var in ("a", "b"):
            rb = {tuple(x[:4]): (x[4], x[5]) for x in sb["runs"][preset][var]}
            ra = {tuple(x[:4]): (x[4], x[5]) for x in sa["runs"][preset][var]}
            added = sorted(set(ra) - set(rb))
            removed = sorted(set(rb) - set(ra))
            changed = sorted(k for k in set(ra) & set(rb) if ra[k] != rb[k])
            rows = []
            for kind, keys, src in (("added", added, ra), ("removed", removed, rb),
                                    ("duration changed", changed, ra)):
                for k in keys:
                    cs = causes_by_stem.get(k[0], set())
                    if not cs or any(c.startswith("UNEXPLAINED") for c in cs):
                        unexplained += 1
                    rows.append({"kind": kind, "stem": k[0], "start": k[1], "our_root": k[2],
                                 "dcml_root": k[3], "dur": src[k][0], "cls": src[k][1],
                                 "causes_in_stem": (", ".join(sorted(cs)) if cs else
                                                    "UNEXPLAINED (no label of this chorale moved)")})
            pr[var] = {"before": len(rb), "after": len(ra), "added": len(added),
                       "removed": len(removed), "duration_changed": len(changed), "rows": rows}
        mb = load_json(Path(a8_before) / f"{preset}_mapping.json")
        ma = load_json(Path(a8_after) / f"{preset}_mapping.json")

        def idx(m):
            return {(r["stem"], r["tick"], r["our_root"], r["dcml_root"]): r for r in m["rows"]}
        ib, ia = idx(mb), idx(ma)
        mrows = []
        flds = ("b_root_fail", "a_root_fail", "n_overlap_cells")
        for k in sorted(set(ib) | set(ia), key=lambda k: (k[0], k[1], str(k[2]), str(k[3]))):
            b, a = ib.get(k), ia.get(k)
            if b is not None and a is not None and all(b[f] == a[f] for f in flds):
                continue
            cs = causes_by_stem.get(k[0], set())
            if not cs or any(c.startswith("UNEXPLAINED") for c in cs):
                unexplained += 1
            mrows.append({"stem": k[0], "tick": k[1],
                          "before": None if b is None else {f: b[f] for f in flds},
                          "after": None if a is None else {f: a[f] for f in flds},
                          "causes_in_stem": ", ".join(sorted(cs)) if cs else "UNEXPLAINED"})
        pr["mapping"] = {"summary_before": mb["summary"], "summary_after": ma["summary"],
                         "rows_changed": mrows}
        out[preset] = pr
    return out, unexplained


# ── the figures and their intervals ─────────────────────────────────────────────────────────

def figure_defs():
    """(name, function of a totals Counter). The four published columns are shares of the
    scored duration (the manifest's definition)."""
    defs = [
        ("root agreement %", lambda t: pct(t["b_root_agree"], t["scored_dur"])),
        ("Roman-numeral agreement %", lambda t: pct(t["b_rn_agree"], t["scored_dur"])),
        ("key agreement, home %", lambda t: pct(t["b_key_agree"], t["scored_dur"])),
        ("key agreement, local %", lambda t: pct(t["b_key_agree_local"], t["scored_dur"])),
        ("hard-stop duration (class (b) root disagree)", lambda t: t["b_cls_b_dur"]),
        ("class (a) root-disagree duration", lambda t: t["b_cls_a_dur"]),
        ("scored duration", lambda t: t["scored_dur"]),
        ("unscored duration", lambda t: t["unscored_dur"]),
        ("variant (b) root-failing runs", lambda t: t["grid_b_root_fail_runs"]),
        ("variant (a) root-failing runs", lambda t: t["grid_a_root_fail_runs"]),
    ]
    for k in SUM_KEYS:
        if k in ("scored_dur", "unscored_dur", "b_cls_b_dur", "b_cls_a_dur"):
            continue
        defs.append((k, (lambda kk: (lambda t: t[kk]))(k)))
    for b in RN_BUCKETS:
        defs.append(("bucket " + b, (lambda kk: (lambda t: t[kk]))("bucket_" + b)))
    for k in EXTRA_KEYS[2:]:
        defs.append((k, (lambda kk: (lambda t: t[kk]))(k)))
    return defs


def totals(per):
    t = Counter()
    for s in per.values():
        t.update(s)
    return t


def bootstrap(per_before, per_after, stems, defs, seed, draws):
    """Per figure: the 95 % percentile interval of before, after and after − before, resampling
    the chorales (paired; a chorale graded on one side only counts zero on the other)."""
    rng = random.Random(seed)
    keys = sorted(set().union(*[set(s) for s in per_before.values()],
                              *[set(s) for s in per_after.values()]))
    vb = [[(per_before.get(st) or {}).get(k, 0) for k in keys] for st in stems]
    va = [[(per_after.get(st) or {}).get(k, 0) for k in keys] for st in stems]
    samples = defaultdict(lambda: ([], [], []))
    n = len(stems)
    for _ in range(draws):
        mult = [0] * n
        for _k in range(n):
            mult[rng.randrange(n)] += 1
        tb = [0] * len(keys)
        ta = [0] * len(keys)
        for si, m in enumerate(mult):
            if not m:
                continue
            b, a = vb[si], va[si]
            for i in range(len(keys)):
                tb[i] += m * b[i]
                ta[i] += m * a[i]
        cb = Counter(dict(zip(keys, tb)))
        ca = Counter(dict(zip(keys, ta)))
        for name, f in defs:
            x, y = f(cb), f(ca)
            s = samples[name]
            s[0].append(x); s[1].append(y); s[2].append(y - x)
    out = {}
    for name, _f in defs:
        res = []
        for L in samples[name]:
            L = sorted(L)
            res.append((L[int(0.025 * (len(L) - 1))], L[int(round(0.975 * (len(L) - 1)))]))
        out[name] = res
    return out


# ── main ────────────────────────────────────────────────────────────────────────────────────

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--side-worker", action="store_true", help=argparse.SUPPRESS)
    ap.add_argument("--tools-dir", help=argparse.SUPPRESS)
    ap.add_argument("--a8-dir", help=argparse.SUPPRESS)
    ap.add_argument("--dump", help=argparse.SUPPRESS)
    ap.add_argument("--worker-out", help=argparse.SUPPRESS)
    ap.add_argument("--role", choices=("placement", "same-placement"),
                    help="placement: the repair's runs, all five checks judge; same-placement: no "
                         "label may move, checks 1, 2 and 4 judge, check 3 is reported")
    ap.add_argument("--before-tools-dir", help="the before state's tools/ (its grader is imported "
                                               "from there, in its own process)")
    ap.add_argument("--after-tools-dir", help="the after state's tools/")
    ap.add_argument("--corpus-root", required=True,
                    help="the corpus folder (<preset>/<stem>.ours.json and the scores), given to "
                         "both sides")
    ap.add_argument("--wir-dir", required=True, help="the When in Rome clone, given to both sides")
    ap.add_argument("--before-a8", help="the before state's a8 --out-dir")
    ap.add_argument("--after-a8", help="the after state's a8 --out-dir")
    ap.add_argument("--before-dump", help="the before state's wir_placement_dump.py output")
    ap.add_argument("--after-dump", help="the after state's wir_placement_dump.py output")
    ap.add_argument("--before-hashes", help="the before state's {path: sha256} of every .ours.json")
    ap.add_argument("--after-hashes", help="the after state's {path: sha256} of every .ours.json")
    ap.add_argument("--run2-ticks-after", default=None,
                    help="run 2's committed records/cc/reports/run2_g3/ticks_after.json (role "
                         "placement: required)")
    ap.add_argument("--out-dir", help="where the Markdown, the JSON and the workers' files go")
    ap.add_argument("--seed", type=int, default=20261222)
    ap.add_argument("--draws", type=int, default=2000)
    args = ap.parse_args(argv)
    if args.side_worker:
        return side_worker(args)
    need = ("role", "before_tools_dir", "after_tools_dir", "before_a8", "after_a8", "before_dump",
            "after_dump", "before_hashes", "after_hashes", "out_dir")
    miss = [n for n in need if not getattr(args, n)]
    if args.role == "placement" and not args.run2_ticks_after:
        miss.append("run2_ticks_after")
    if miss:
        ap.error("missing: " + ", ".join("--" + m.replace("_", "-") for m in miss))

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    corpus_root = Path(args.corpus_root)
    role = args.role
    sides = run_sides(args, out_dir)
    sb, sa = sides["before"], sides["after"]
    before, after = read_dump(args.before_dump), read_dump(args.after_dump)
    result = {"written_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
              "role": role, "inputs": {k: str(v) for k, v in vars(args).items()
                                       if v is not None and k not in (
                                           "side_worker", "tools_dir", "a8_dir", "dump",
                                           "worker_out")},
              "sides": {s: {k: sides[s][k] for k in ("tools_dir", "modules", "loader",
                                                     "offsets_file", "exclusions_file",
                                                     "left_out_list", "stops",
                                                     "dump_matches_loader", "dump_mismatch_stems")}
                        for s in ("before", "after")}}
    held = {}

    # the replica: each side reproduces its own a8 summary, through its own loader
    result["replica"] = {p: {"before_reproduces_a8": sb["replica"][p]["reproduces"],
                             "after_reproduces_a8": sa["replica"][p]["reproduces"],
                             "before_differences": sb["replica"][p]["differences"],
                             "after_differences": sa["replica"][p]["differences"]}
                         for p in PRESETS}
    held["replica"] = (all(v["before_reproduces_a8"] and v["after_reproduces_a8"]
                           for v in result["replica"].values())
                       and sb["dump_matches_loader"] and sa["dump_matches_loader"]
                       and not sb["stops"] and not sa["stops"])

    # (1)
    hb, ha = load_json(args.before_hashes), load_json(args.after_hashes)
    c1_diff = sorted(k for k in set(hb) | set(ha) if hb.get(k) != ha.get(k))
    held["1"] = (not c1_diff) and len(hb) > 0
    result["check1"] = {"files": len(hb), "differing": c1_diff}

    # (2)
    moved, problems, roots = check2(before, after, sb, sa, corpus_root, role)
    by_cause = Counter(cause_class(r["cause"]) for r in moved)
    pieces_by_cause = defaultdict(set)
    for r in moved:
        pieces_by_cause[cause_class(r["cause"])].add(r["stem"])
    unexplained2 = ([r for r in moved if r["cause"].startswith("UNEXPLAINED")]
                    + [r for r in roots if r["cause"].startswith("UNEXPLAINED")])
    run2_rows = (against_run2(after, sa, args.run2_ticks_after, before, moved)
                 if role == "placement" else None)
    held["2"] = (not problems and not unexplained2
                 and not any(r["cause"] == "UNEXPLAINED" for r in (run2_rows or [])))
    result["check2"] = {"moved": len(moved), "by_cause": dict(by_cause),
                        "pieces_by_cause": {k: sorted(v) for k, v in pieces_by_cause.items()},
                        "problems": problems, "moved_labels": moved, "roots_changed": roots,
                        "against_run2": run2_rows,
                        "left_out_after": sa["left_out_list"],
                        "unfolded_after": {s: sa["status"][s]["unfold"]
                                           for s in sorted(unfolded_stems(sa))}}

    # (4)
    c4, unexplained4 = check4(sb, sa, args.before_a8, args.after_a8, moved, roots)
    held["4"] = unexplained4 == 0
    result["check4"] = c4

    # (3) and the root test
    result["check3"], m21v, held["3"] = decide_check3(after, sa, before, sb, corpus_root)

    # (5)
    defs = figure_defs()
    table = {}
    left_durations = {}
    for preset in PRESETS:
        pb, pa = sb["per"][preset], sa["per"][preset]
        stems = sorted(set(pb) | set(pa))
        ci = bootstrap(pb, pa, stems, defs, args.seed, args.draws)
        Tb, Ta = totals(pb), totals(pa)
        table[preset] = [{"figure": name, "before": f(Tb), "after": f(Ta), "delta": f(Ta) - f(Tb),
                          "ci_before": ci[name][0], "ci_after": ci[name][1],
                          "ci_delta": ci[name][2]} for name, f in defs]
        left_durations[preset] = {
            s: {"ours_length": n, "scored_before": (pb.get(s) or {}).get("scored_dur")}
            for s, n in sa["left_out_lengths"][preset].items()}
    result["table"] = table
    result["left_out_durations"] = left_durations
    result["figures_moving"] = {p: [r["figure"] for r in rows if r["delta"]]
                                for p, rows in table.items()}
    stems_all = sorted(set(sb["wir_files"]) | set(sa["wir_files"]))
    fp = {"scores": {}, "analyses": {}, "sides": {}}
    for s in stems_all:
        sp = score_path_for(s, corpus_root, sa["status"].get(s) or sb["status"].get(s))
        fp["scores"][s] = {"file": Path(sp).name if sp else None,
                           "sha256": sha256_file(sp) if sp else None}
        wp = sa["wir_files"].get(s) or sb["wir_files"].get(s)
        fp["analyses"][s] = {"file": str(Path(wp).resolve().relative_to(Path(args.wir_dir).resolve()))
                             .replace("\\", "/"), "sha256": sha256_file(wp)}
    for side, sd in (("before", sb), ("after", sa)):
        fp["sides"][side] = {
            "reads_scores": sd["loader"]["takes_score_root"],
            "offsets_file": input_file_record(sd["offsets_file"]),
            "leave_out_list": input_file_record(sd["exclusions_file"])}

    def agg(d):
        h = hashlib.sha256()
        for s in sorted(d):
            h.update(s.encode() + b"\0" + (d[s]["sha256"] or "").encode())
        return h.hexdigest()
    fp["scores_fingerprint"] = agg(fp["scores"])
    fp["analyses_fingerprint"] = agg(fp["analyses"])
    result["fingerprints"] = fp
    judged = ["1", "2", "3", "4", "replica"] if role == "placement" else ["1", "2", "4", "replica"]
    result["held"] = {k: v for k, v in held.items()}
    result["judged"] = judged
    ok = all(held[k] for k in judged)
    result["every_judged_check_held"] = ok

    (out_dir / "wir_placement_checks.json").write_text(
        json.dumps(result, separators=(",", ":"), default=str, ensure_ascii=False) + "\n",
        encoding="utf-8")
    md = render_md(result, args, m21v)
    (out_dir / "wir_placement_checks.md").write_text(md, encoding="utf-8")
    print(md.split("\n## ")[1] if "\n## " in md else md[:2000])
    print(f"\nwrote {out_dir / 'wir_placement_checks.md'} and wir_placement_checks.json; role "
          f"{role}; every judged check held: {'yes' if ok else 'NO'}")
    return 0 if ok else 1


def render_md(R, args, m21v):
    L = []
    role = R["role"]
    L.append("# The five checks of the When in Rome alignment repair (OI-390)")
    L.append("")
    L.append(f"Generated {R['written_at']} by `wir_placement_check.py` (no number typed by hand), "
             f"role `{role}`. The protocol: block (A) of `docs/rules/gate_and_preset_policy.md`, the "
             f"bullet that begins \"A GRADER-PLACEMENT CHANGE IS JUDGED BY ITS CHECKS\". Before: "
             f"`{R['sides']['before']['tools_dir']}`; after: `{R['sides']['after']['tools_dir']}`, "
             f"each read through its own loader in its own process.")
    L.append("")
    L.append("## Summary")
    L.append("")
    names = {"1": "our analysis did not change", "2": "every moved label accounted for",
             "3": "judged on music21's whole-file placement alone; the root test only lists the "
                  "chorales under 85 %, it does not judge",
             "4": "every moved run explained",
             "replica": "each side reproduces its own a8 summary, its dump equals its loader, and "
                        "its loader stops on no stem"}
    for k in ("1", "2", "3", "4", "replica"):
        v = R["held"][k]
        L.append(f"- check {k} ({names[k]}): **{'held' if v else 'NOT HELD'}**"
                 + ("" if k in R["judged"] else " (reported, not judged in this role)"))
    L.append("- the replica per preset: " + ", ".join(
        f"{p} before {'yes' if r['before_reproduces_a8'] else 'NO'} / after "
        f"{'yes' if r['after_reproduces_a8'] else 'NO'}" for p, r in R["replica"].items()))
    for side in ("before", "after"):
        sd = R["sides"][side]
        L.append(f"- {side}: dump equals the loader: {'yes' if sd['dump_matches_loader'] else 'NO ' + str(sd['dump_mismatch_stems'][:10])}; "
                 f"the loader stops on: {', '.join(sd['stops']) or 'no stem'}"
                 + (f" ({'; '.join(f'{s}: {r}' for s, r in sd['stops'].items())})" if sd['stops'] else "")
                 + f"; leave-out list: {', '.join(sorted(sd['left_out_list'])) or 'none'}")
    L.append(f"- every judged check held: **{'yes' if R['every_judged_check_held'] else 'NO'}**")
    L.append("")
    c1 = R["check1"]
    L.append("## Check 1 — our analysis did not change")
    L.append("")
    L.append(f"{c1['files']} `.ours.json` hashes compared; differing: {len(c1['differing'])}"
             + (f" ({', '.join(c1['differing'][:20])})" if c1['differing'] else "") + ".")
    L.append("")
    c2 = R["check2"]
    L.append("## Check 2 — every moved label accounted for")
    L.append("")
    L.append("| cause | labels | chorales |")
    L.append("|---|---|---|")
    for cause in ("split bar", "beat unit", "pickup", "other", UNFOLDED, LEFT_OUT, NEWLY_READ,
                  "UNEXPLAINED"):
        L.append(f"| {cause} | {c2['by_cause'].get(cause, 0)} | "
                 f"{len(c2['pieces_by_cause'].get(cause, []))} |")
    L.append(f"| all | {c2['moved']} | {len({r['stem'] for r in c2['moved_labels']})} |")
    L.append("")
    L.append("(`repeat unfolded` counts the labels after a written-out repeat that moved by the "
             "passages' length and the second-pass copies added; `left out (OI-405)` the labels of "
             "the chorales graded before and left out after; `label newly read` the labels the "
             "after side's parser reads and the before side's skipped, with the labels they "
             "replace at the same tick.)")
    L.append("")
    newly = [r for r in c2["moved_labels"] if r["cause"] == NEWLY_READ]
    if newly:
        L.append("Labels newly read (each side's reading through its own parser):")
        L.append("")
        L.append("| chorale | measure | beat | pass | label | tick before | tick after | reading |")
        L.append("|---|---|---|---|---|---|---|---|")
        for r in newly:
            L.append(f"| {r['stem']} | {r['measure']} | {r['beat']} | {r['pass']} | {r['label']} | "
                     f"{'—' if r['before'] is None else r['before']} | "
                     f"{'—' if r['after'] is None else r['after']} | {r['explanation']} |")
        L.append("")
    if c2["unfolded_after"]:
        L.append("Chorales whose written-out repeat the after side unfolds, with the rule's three "
                 "conditions as the loader reported them:")
        L.append("")
        L.append("| chorale | passages | (a) the lengths | (b) the bars | (c) note for note |")
        L.append("|---|---|---|---|---|")
        for s, u in c2["unfolded_after"].items():
            ps = "; ".join(f"{P['from']} to {P['to']} ({P['bars']} bars, {P['quarters']} q; "
                           f"end read from {P['end_read']})" for P in u["passages"])
            L.append(f"| {s} | {ps} | {u['a']['text']} | {u['b']['text']} | {u['c']['text']} |")
        L.append("")
    if c2["left_out_after"]:
        L.append("Chorales on the after side's leave-out list (OI-405), each with its reason:")
        L.append("")
        for s, r in sorted(c2["left_out_after"].items()):
            L.append(f"- {s}: {r}")
        L.append("")
    if c2["roots_changed"]:
        rc = Counter((r["stem"], r["cause"]) for r in c2["roots_changed"])
        L.append("Labels whose root changed: " + "; ".join(
            f"{s}: {n} ({c})" for (s, c), n in sorted(rc.items())) + ".")
        L.append("")
        L.append("| chorale | measure | beat | label | tick before / after | root pitch class "
                 "before / after | cause |")
        L.append("|---|---|---|---|---|---|---|")
        for r in c2["roots_changed"]:
            L.append(f"| {r['stem']} | {r['measure']} | {r['beat']} | {r['label']} | "
                     f"{r.get('tick_before')} / {r.get('tick_after')} | {r['before']} / "
                     f"{r['after']} | {r['cause']} |")
        L.append("")
    others = [r for r in c2["moved_labels"] if r["cause"] == "other"]
    if others:
        L.append("Labels classed 'other', by chorale:")
        L.append("")
        seen = {}
        for r in others:
            seen.setdefault(r["stem"], []).append(r)
        for s, rs in seen.items():
            shifts = Counter(r["shift"] for r in rs)
            L.append(f"- {s}: {len(rs)} labels (shifts " + ", ".join(
                f"{k:+d}×{v}" for k, v in sorted(shifts.items())) + f"); {rs[0]['explanation']}")
        L.append("")
    unex = [r for r in c2["moved_labels"] if r["cause"].startswith("UNEXPLAINED")]
    if unex:
        L.append(f"UNEXPLAINED moves: {len(unex)} (first: " + "; ".join(
            f"{r['stem']} m{r['measure']} b{r['beat']} {r['label']}: {r['cause']}"
            for r in unex[:10]) + ").")
        L.append("")
    if c2["against_run2"] is not None:
        L.append("Against run 2's committed `ticks_after.json` (every chorale with a differing "
                 "label):")
        L.append("")
        L.append("| chorale | labels differing | labels in run 2 | labels here | cause |")
        L.append("|---|---|---|---|---|")
        for r in c2["against_run2"]:
            L.append(f"| {r['stem']} | {r['labels_differing']} | {r['run2_labels']} | "
                     f"{r['labels_here']} | {r['cause']} |")
        L.append("")
    if c2["problems"]:
        L.append("Problems: " + "; ".join(c2["problems"]))
        L.append("")
    c3 = R.get("check3", {})
    L.append("## Check 3 — music21's whole-file placement and the root test"
             + ("" if "3" in R["judged"] else " (reported, not judged in this role)"))
    L.append("")
    L.append(f"music21 {c3.get('music21')}. Expected in advance: "
             f"{', '.join(sorted(EXPECTED_CHECK3))}, and {', '.join(EXPECTED_CHECK3_CLASSES)}.")
    L.append("")
    if "stems_differing" in c3:
        L.append("| chorale | labels differing / not in music21 / of | root sounds on the differing "
                 "labels: grader / music21 | expected | explanation |")
        L.append("|---|---|---|---|---|")
        for s, v in c3["stems_differing"].items():
            L.append(f"| {s} | {v['labels_differ']} / {v['labels_not_in_music21']} / {v['of']} | "
                     f"{v['root_sounds_grader']} / {v['root_sounds_music21']} | "
                     f"{'yes' if v['expected'] else 'no'} | {v['explanation']} |")
        L.append("")
        L.append(f"Outside the expected ones, or not explained: {len(c3['outside_expected'])}"
                 + (f" — {', '.join(c3['outside_expected'])}" if c3['outside_expected'] else "")
                 + ".")
        L.append("")
        rt = c3["root_test"]
        L.append(f"**The root test** (run 2's `root_sounding` measure at the label's tick; threshold "
                 f"{int(rt['threshold'] * 100)} %): after {fmt_int(rt['after_total'][0])} of "
                 f"{fmt_int(rt['after_total'][1])} labels sound, before "
                 f"{fmt_int(rt['before_total'][0])} of {fmt_int(rt['before_total'][1])}. Chorales "
                 f"under {int(rt['threshold'] * 100)} % after: {len(rt['under_threshold'])}. "
                 f"Each is listed with its share and every label whose root does not sound; no "
                 f"cause is assigned here, and each is examined before the re-baseline.")
        L.append("")
        if rt["under_threshold"]:
            L.append("| chorale | sounding / labels | share | share before |")
            L.append("|---|---|---|---|")
            for s in rt["under_threshold"]:
                v = rt["after"][s]
                b = rt["before_shares"].get(s)
                L.append(f"| {s} | {v['sounding']} / {v['labels']} | {100 * v['share']:.1f} % | "
                         f"{'—' if b is None else f'{100 * b:.1f} %'} |")
            L.append("")
            L.append("The labels whose root does not sound at their tick:")
            L.append("")
            L.append("| chorale | measure | beat | pass | label | root pitch class | tick |")
            L.append("|---|---|---|---|---|---|---|")
            for s in rt["under_threshold"]:
                for r in rt["after"][s]["not_sounding"]:
                    L.append(f"| {s} | {r['measure']} | {r['beat']} | {r['pass']} | {r['label']} | "
                             f"{'—' if r['root_pc'] is None else r['root_pc']} | {r['tick']} |")
            L.append("")
    else:
        L.append(f"Not run: {c3.get('error')}")
        L.append("")
    L.append("## Check 4 — the root-failing runs and the mapping")
    L.append("")
    L.append("| preset | variant | runs before | runs after | added | removed | duration changed | "
             "mapping rows changed |")
    L.append("|---|---|---|---|---|---|---|---|")
    for p, v in R["check4"].items():
        for var in ("a", "b"):
            x = v[var]
            L.append(f"| {p} | {var} | {fmt_int(x['before'])} | {fmt_int(x['after'])} | "
                     f"{x['added']} | {x['removed']} | {x['duration_changed']} | "
                     f"{len(v['mapping']['rows_changed']) if var == 'b' else ''} |")
    L.append("")
    for p, v in R["check4"].items():
        causes = Counter()
        for var in ("a", "b"):
            for r in v[var]["rows"]:
                causes[r["causes_in_stem"]] += 1
        L.append(f"- {p}: moved runs by the causes in their chorale: "
                 + (", ".join(f"{k}: {n}" for k, n in causes.most_common()) or "none"))
    L.append("")
    L.append("Every other graded figure that moves (named; values in check 5): "
             + "; ".join(f"{p}: {', '.join(f) or 'none'}" for p, f in R["figures_moving"].items())
             + ".")
    L.append("")
    L.append("Every moved run, with its chorale's causes, is in `wir_placement_checks.json` "
             "(`check4`).")
    L.append("")
    L.append("## Check 5 — the table (every a8 figure, before and after, 95 % intervals)")
    L.append("")
    L.append(f"Intervals: percentile, {args.draws} draws resampling the chorales (paired, over the "
             f"union of the two sides' chorales; a chorale graded on one side only counts zero on "
             f"the other), seed {args.seed}. The before is the a8 run given as `--before-a8`.")
    L.append("")
    for p, rows in R["table"].items():
        L.append(f"### {p}")
        L.append("")
        L.append("| figure | before [95 %] | after [95 %] | change [95 %] |")
        L.append("|---|---|---|---|")
        for r in rows:
            isp = r["figure"].endswith("%")
            f = (lambda x: f"{x:.4f}") if isp else (lambda x: fmt_int(int(x)))
            fd = (lambda x: f"{x:+.4f}") if isp else (lambda x: f"{int(x):+,}")
            L.append(f"| {r['figure']} | {f(r['before'])} [{f(r['ci_before'][0])}, "
                     f"{f(r['ci_before'][1])}] | {f(r['after'])} [{f(r['ci_after'][0])}, "
                     f"{f(r['ci_after'][1])}] | {fd(r['delta'])} [{fd(r['ci_delta'][0])}, "
                     f"{fd(r['ci_delta'][1])}] |")
        L.append("")
    ld = R["left_out_durations"]
    if any(ld.values()):
        L.append("The left-out chorales' durations (ticks; the `.ours.json` length, and the scored "
                 "duration the before side graded):")
        L.append("")
        L.append("| chorale | " + " | ".join(f"{p} length / scored before" for p in PRESETS) + " |")
        L.append("|---|" + "---|" * len(PRESETS))
        stems = sorted(set().union(*[set(v) for v in ld.values()]))
        tot = {p: [0, 0] for p in PRESETS}
        for s in stems:
            cells = []
            for p in PRESETS:
                v = ld[p].get(s)
                if v is None:
                    cells.append("—")
                    continue
                tot[p][0] += v["ours_length"]
                tot[p][1] += v["scored_before"] or 0
                cells.append(f"{fmt_int(v['ours_length'])} / "
                             f"{'—' if v['scored_before'] is None else fmt_int(v['scored_before'])}")
            L.append(f"| {s} | " + " | ".join(cells) + " |")
        L.append("| all | " + " | ".join(f"{fmt_int(tot[p][0])} / {fmt_int(tot[p][1])}"
                                         for p in PRESETS) + " |")
        L.append("")
    fp = R["fingerprints"]
    sides = "; ".join(
        f"{s}: reads the scores {'yes' if v['reads_scores'] else 'no (the grader before run 2)'}, "
        f"offsets file `{v['offsets_file']['path']}` sha256 `{v['offsets_file']['sha256']}`, "
        f"leave-out list `{v['leave_out_list']['path']}` sha256 `{v['leave_out_list']['sha256']}`"
        for s, v in fp["sides"].items())
    L.append("Inputs (#16): music21 " + str(m21v) + "; "
             f"{len(fp['scores'])} score files, combined sha256 `{fp['scores_fingerprint']}`; "
             f"{len(fp['analyses'])} When in Rome analysis.txt files, combined sha256 "
             f"`{fp['analyses_fingerprint']}`; {sides}. The offsets file's and the leave-out "
             f"list's hashes are taken with CRLF replaced by LF (the git object's content), so a "
             f"checkout's line endings do not change them. Every file's own hash is in "
             f"`wir_placement_checks.json` (`fingerprints`).")
    L.append("")
    L.append("Not done here (the protocol's check 5, for the commit run): the outgoing reference "
             "snapshot, the generated manifest and the user's ratification of the re-baseline.")
    L.append("")
    return "\n".join(L)


if __name__ == "__main__":
    sys.exit(main())
