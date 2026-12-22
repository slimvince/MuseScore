"""conventions.py <main_tree> <out_json> — piece N's per-chorale measurement for D1 and D2.

Read-only. Imports piece N's unchanged grader copies (grader_env.load). For every preset and every
stem a8 grades, it runs a8.build_piece_grid UNCHANGED (its self-check against
compare_rn.grid_score_regions stays on), and walks the same union-of-boundaries grid itself to
(1) re-derive every scored cell's verdicts, reconciled per chorale against the PieceGrid sums, and
(2) enumerate every UNSCORED cell with its cause, reconciled per chorale against pg.unscored_dur.
No counting rule of the grader is changed; the conventions C2..C5 are computed from these per-chorale
sums afterwards (analyse_d2.py). Also writes, per chorale, the D1 facts (first key token, the
parser's global key, the longest local key) and the variant-(a) / C1 side values.
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from grader_env import load  # noqa: E402

main_tree, out_json = sys.argv[1], sys.argv[2]
a8, crn, cmp, cbf, dcml = load(main_tree)
corpus_root = Path(main_tree) / "tools" / "corpus"
WIR = str(a8.WIR_DIR)


def key_ident_gt(k):
    t, maj = crn._dcml_key_tonic(k)
    return None if t is None else (t, maj)


def first_key_token(path):
    """The first key token of the file's measure lines (skipping variant lines), as the parser's
    own regexes read it; None if the file has none."""
    header_done = False
    for raw in open(path, encoding="utf-8"):
        line = raw.strip()
        if not header_done:
            if line.startswith("m") and not line.startswith("Note:"):
                header_done = True
            else:
                continue
        if not line.startswith("m"):
            continue
        import re
        mm = re.match(r'^m(\d+)(var\d+)?\s', line)
        if not mm or mm.group(2):
            continue
        for tok in line.split()[1:]:
            if dcml._KEY_TOKEN.match(tok):
                return tok[:-1]
    return None


def label_class(sym):
    s = (sym or "").strip()
    for pre, name in (("Ger", "Ger"), ("Fr", "Fr"), ("It", "It"), ("N", "N"), ("Cad", "Cad")):
        if s.startswith(pre):
            return name
    return "other:" + s[:8]


out = {"presets": {}, "left_out": {}, "no_annotation": {}, "d1": {}}
for preset in a8.PRESETS:
    corpus_dir = corpus_root / preset
    cbf.validate_corpus_dir(corpus_dir, expect_arm=a8.EXPECT_ARM_DEFAULT)
    left_out_list = dcml.wir_left_out_stems()
    per = {}
    lo, na = {}, {}
    for ours_path in sorted(corpus_dir.glob("*.ours.json")):
        stem = ours_path.stem.replace(".ours", "")
        _, ours = cmp.load_analysis(ours_path)
        if not ours:
            continue
        m21_path = corpus_dir / f"{stem}.music21.json"
        m21 = cmp.load_analysis(m21_path)[1] if m21_path.exists() else []
        wir_path = dcml.find_wir_file(WIR, stem)
        span = max(r.end_tick for r in ours) - min(r.start_tick for r in ours)
        if wir_path is None:
            na[stem] = span
            continue
        if stem in left_out_list:
            lo[stem] = span
            continue
        wir = dcml.load_wir_regions(WIR, stem, score_root=str(corpus_root))
        pg = a8.build_piece_grid(stem, ours, wir, m21)      # unchanged; self-check on

        # ── my walk of the same grid ──
        ours_spans = [(r.start_tick, r.end_tick) for r in ours]
        dcml_spans = cmp._dcml_time_spans(ours, wir)
        bounds = set()
        for (s, e) in ours_spans:
            if e > s:
                bounds.add(s); bounds.add(e)
        for (s, e) in dcml_spans:
            if s >= 0 and e > s:
                bounds.add(s); bounds.add(e)
        grid = sorted(bounds)
        c = Counter()
        unread = Counter()
        local_dur = Counter()
        ours_keys = []
        for i in range(len(grid) - 1):
            t0, t1 = grid[i], grid[i + 1]
            w = t1 - t0
            if w <= 0:
                continue
            oi = crn._active_index_at(ours_spans, t0)
            di = crn._active_index_at(dcml_spans, t0)
            if oi is None and di is None:
                c["u_neither"] += w; c["unscored"] += w; continue
            if oi is None:
                d = wir[di]
                if d.root_pc is None:
                    c["u_no_ours_gt_unreadable"] += w
                else:
                    c["u_no_ours"] += w
                    # C2 cells: the GT key is readable? (for the declined-key duration)
                    if key_ident_gt(d.local_key) is None:
                        c["u_no_ours_gt_localkey_unreadable"] += w
                c["unscored"] += w
                continue
            if di is None:
                c["u_no_gt_span"] += w; c["unscored"] += w; continue
            o, d = ours[oi], wir[di]
            pair = crn.classify_pair(o, d)
            ok = crn._our_key_ident(getattr(o, "key", None))
            g = key_ident_gt(d.global_key)
            l = key_ident_gt(d.local_key)
            if pair is None:
                c["u_gt_root_unreadable"] += w; c["unscored"] += w
                unread[label_class(d.chord_symbol)] += w
                # C4' (M-S14 per-axis): the key axis would keep this label if its key reads
                if ok is None:
                    c["u5_key_fail"] += w
                else:
                    if g is not None:
                        c["u5_key_home_den"] += w
                        c["u5_key_home_agree"] += w * (ok == g)
                    if l is not None:
                        c["u5_key_local_den"] += w
                        c["u5_key_local_agree"] += w * (ok == l)
                continue
            # scored cell
            c["scored"] += w
            if l is not None:
                local_dur[d.local_key] += w
            root_agree = cmp.roots_agree(o.root_pc, d.root_pc)
            cls = a8.cell_class(o)
            if root_agree:
                c["root_agree"] += w
            else:
                c["root_dis"] += w
                c["cls_" + cls] += w
            if o.root_pc is None or o.root_pc < 0:
                c["ours_root_abstain"] += w
            if pair.category in ("exact", "partial"):
                c["rn_agree"] += w
            for col, gt in (("home", g), ("local", l)):
                if ok is None:
                    c[f"key_{col}_fail"] += w
                elif gt is None:
                    c[f"key_{col}_gtfail"] += w
                elif ok == gt:
                    c[f"key_{col}_agree"] += w
                else:
                    c[f"key_{col}_dis"] += w
            if g is not None and l is not None and g != l:
                c["gt_home_ne_local"] += w
            if ok is not None and g is not None and l is not None and (ok == g) != (ok == l):
                c["home_local_verdict_differ"] += w
                c["home_agree_local_dis" if ok == g else "home_dis_local_agree"] += w
            ours_keys.append((w, ok))
        # reconcile against the unchanged PieceGrid
        sums = Counter()
        for cell in pg.cells:
            w = cell["w"]
            sums["scored"] += w
            if cell["root_agree"]:
                sums["root_agree"] += w
            else:
                sums["cls_" + cell["cls"]] += w
            if cell["rn_agree"]:
                sums["rn_agree"] += w
            for col, kv in (("home", cell["key_verdict"]), ("local", cell["key_verdict_local"])):
                sums[f"key_{col}_" + {"agree": "agree", "disagree": "dis", "keyfail": "fail"}
                     .get(kv, "gtfail")] += w
            if cell["m21_genuine"]:
                sums["a_root_dis"] += w
                if cell["key_verdict"] == "disagree":
                    sums["a_key_dis"] += w
        for k in ("scored", "root_agree", "cls_a", "cls_b", "rn_agree", "key_home_agree",
                  "key_home_dis", "key_home_fail", "key_home_gtfail", "key_local_agree",
                  "key_local_dis", "key_local_fail", "key_local_gtfail"):
            if sums[k] != c[k]:
                raise AssertionError(f"{preset} {stem} {k}: walk {c[k]} != a8 {sums[k]}")
        if c["unscored"] != pg.unscored_dur:
            raise AssertionError(f"{preset} {stem} unscored: walk {c['unscored']} != a8 {pg.unscored_dur}")
        c["a_root_dis"] = sums["a_root_dis"]
        c["a_key_dis"] = sums["a_key_dis"]
        # longest local key (sensitivity of D1 only) and the home figure against it
        if local_dur:
            longest = max(sorted(local_dur), key=lambda k: local_dur[k])
            li = key_ident_gt(longest)
            c["key_longestlocal_agree"] = sum(w for w, ok in ours_keys if ok is not None and ok == li)
            c["longestlocal_const_agree"] = local_dur[longest]   # M-S27 (d) constant-key reference
        else:
            longest, li = None, None
        rec = {k: int(v) for k, v in c.items()}
        rec["unreadable_by_label"] = dict(unread)
        per[stem] = rec
        if preset == "baroque":
            regs_raw = dcml.parse_rntxt_file(wir_path)
            ftk = first_key_token(wir_path)
            inv = regs_raw[0].global_key if regs_raw else None
            out["d1"][stem] = {
                "first_key_token": ftk, "parser_global_key": inv,
                "c_sentinel_fired": (ftk is not None and inv is not None and ftk != inv),
                "transposition_offset": dcml.wir_transposition_offset(stem),
                "graded_global_key": wir[0].global_key if wir else None,
                "longest_local_key": longest,
                "global_eq_longest_local": (key_ident_gt(wir[0].global_key) == li) if wir else None,
                "local_key_durations": dict(local_dur),
            }
    out["presets"][preset] = per
    out["left_out"][preset] = lo
    out["no_annotation"][preset] = na
Path(out_json).write_text(json.dumps(out, indent=0), encoding="utf-8")
print("wrote", out_json, {p: len(v) for p, v in out["presets"].items()})
