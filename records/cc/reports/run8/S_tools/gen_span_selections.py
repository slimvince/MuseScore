#!/usr/bin/env python3
"""gen_span_selections.py — the span study's populations, selection files and job lists (run 8, piece S).

Reads the main tree (C:/s/MS) and writes only under --out. Every draw uses random.Random(20261223), one
generator per draw family, walking the pieces in sorted order (deterministic).

Subcommands, in the order the session runs them (commands.md):

  scores      --out DIR
      The three populations (brief item 4) -> DIR/populations.json, and the "measures" jobs (one cheap run
      per score: the adapter's measure table, no decode) -> DIR/jobs_measures.tsv, with
      DIR/measures.request.json. (i) the gate's chorales a8 grades: tools/corpus/baroque/*.ours.json with a
      When in Rome file, less the leave-out list (OI-405) — checked against a8_start's wir_covered when
      --a8-summary is given; (ii) every MS3/*.mscx of the corpora compare_rn.CROSS_CORPORA names that has
      its harmonies table; (iii) the 23 large scores of pipeline_snapshot_tests.cpp's kLargeCorpus, checked
      against tools/notation_seams/large_score_profile_counts.json. The 20 chorales of --sample are added
      to the measures jobs (validation (c) needs their tables; bwv244.40 is not in (i)).

  draw        --out DIR --measures-dir DIR [--thin POP ...] [--ids FILE --tag TAG]
      The study's requests -> DIR/requests/<pop>/<id>.request.json, and DIR/jobs_<tag>_<pop>.tsv (tag
      "study" unless given). (i) every real measure as a one-measure selection (thinned: every second);
      (ii) 20 one-measure and 5 four-measure selections per piece (all, when fewer exist; thinned: a random
      half of the pieces of each corpus); (iii) 10 one-measure selections per score (thinned: 5). Step 1
      measure for (i) and (ii), 2 for (iii); a random fifth of each population's selections also gets the
      second step (2; 4 for (iii)) — the premise check. Caps 900 s per selection and step, 3600 s per score.
      --ids restricts to the ids listed (one per line) — the pilot.

  pilot       --out DIR [--n 5]
      DIR/pilot_<pop>.txt: n ids per population, drawn with the seed (the session then runs
      draw --ids DIR/pilot_<pop>.txt --tag pilot).

  validation  --out DIR --measures-dir DIR --sample FILE
      The validation requests and jobs (brief item 3): (a) growth with no selection on the 20 chorales (the
      reference only) -> jobs_val_a.tsv; (b) fixed-window 4/8/16 on the window study's 109 pieces ->
      jobs_val_b.tsv; (c) facts for every one-measure selection at step 1 on the 20 -> jobs_val_c.tsv;
      (e) the (c) selections in growth mode on the first 5 chorales of the sample, twice -> jobs_val_e.tsv.

  cost        --out DIR --measures-dir DIR [--reps r1 r2 r3]
      Act 7's cost runs (brief item 6): 3 chorales, 3 DCML pieces (one Mozart sonata movement) and
      Brandenburg 4 III, 5 one-measure selections each at the population's step; DIR/jobs_cost_<rep>.tsv.
"""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
from pathlib import Path

MAIN = Path("C:/s/MS")
TOOLS = MAIN / "tools"
sys.path.insert(0, str(TOOLS))

import compare_rn as crn    # noqa: E402  (CROSS_CORPORA, _find_tsv)
import dcml_parser as dcml  # noqa: E402  (find_wir_file, wir_left_out_stems)

SEED = 20261223
STEP = {"i": 1, "ii": 1, "iii": 2}
CAP_SELECTION_S = 900     # brief item 4: 15 minutes per (score, selection, step)
CAP_SCORE_S = 3600        # brief item 4: 60 minutes per score
WIR_DIR = TOOLS / "dcml" / "when_in_rome"
LARGE_CPP = MAIN / "src" / "notation" / "tests" / "pipeline_snapshot_tests" / "pipeline_snapshot_tests.cpp"
LARGE_COUNTS = TOOLS / "notation_seams" / "large_score_profile_counts.json"
WINDOW_DETAIL = TOOLS / "joint_estimator" / "window_study_detail.json"


def fwd(p) -> str:
    """An absolute path with forward slashes (the job lists and requests carry absolute paths only)."""
    return str(Path(p).resolve()).replace("\\", "/")


def population_i() -> list:
    left_out = dcml.wir_left_out_stems()
    out = []
    for p in sorted((TOOLS / "corpus" / "baroque").glob("*.ours.json")):
        stem = p.name.replace(".ours.json", "")
        if dcml.find_wir_file(str(WIR_DIR), stem) is None or stem in left_out:
            continue
        out.append({"pop": "i", "id": stem, "stem": stem, "score": fwd(TOOLS / "corpus" / f"{stem}.xml")})
    return out


def population_ii() -> list:
    out = []
    for label, cfg in crn.CROSS_CORPORA.items():
        tsv_dir = MAIN / cfg["tsv_dir"]
        for score in sorted((tsv_dir.parent / "MS3").glob("*.mscx")):
            tsv = crn._find_tsv(tsv_dir, score.stem)
            if tsv is None:
                continue
            out.append({"pop": "ii", "id": f"{label}__{score.stem}", "corpus": label, "stem": score.stem,
                        "score": fwd(score), "tsv": fwd(tsv)})
    return out


def population_iii() -> list:
    text = LARGE_CPP.read_text(encoding="utf-8")
    block = text.split("constexpr LargeScore kLargeCorpus[] = {", 1)[1].split("};", 1)[0]
    pairs = re.findall(r'\{\s*"([^"]+)",\s*"([^"]+)"\s*\}', block)
    ids = [r["id"] for r in json.loads(LARGE_COUNTS.read_text(encoding="utf-8"))["largeCorpus"]]
    if sorted(i for i, _ in pairs) != sorted(ids):
        raise SystemExit(f"STOP: kLargeCorpus ({len(pairs)}) and large_score_profile_counts.json ({len(ids)}) "
                         "name different scores")
    return [{"pop": "iii", "id": i, "stem": i, "score": fwd(MAIN / rel)} for i, rel in pairs]


def measure_rows(measures_dir: Path, pop: str, pid: str):
    """(header, rows) of a measures-mode output; rows = [measure, first, last+1, start, end]."""
    path = measures_dir / pop / f"{pid}.jsonl"
    lines = [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]
    head = next(x for x in lines if x.get("type") == "header")
    meas = next(x for x in lines if x.get("type") == "measures")
    return head, meas["rows"]


def real_measures(rows: list) -> list:
    """The distinct real measures (>= 1) that have events, in order."""
    seen, out = set(), []
    for r in rows:
        if r[0] >= 1 and r[0] not in seen:
            seen.add(r[0])
            out.append(r[0])
    return out


def write_jobs(path: Path, jobs: list) -> None:
    path.write_text("".join(f"{s}\t{r}\t{o}\n" for s, r, o in jobs), encoding="utf-8")


def request(selections: list) -> dict:
    return {"mode": "growth", "capSelectionS": CAP_SELECTION_S, "capScoreS": CAP_SCORE_S,
            "selections": selections}


def cmd_scores(args) -> None:
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    pops = {"i": population_i(), "ii": population_ii(), "iii": population_iii()}
    if args.a8_summary:
        covered = json.loads(Path(args.a8_summary).read_text(encoding="utf-8"))["baroque"]["coverage"]["wir_covered"]
        if covered != len(pops["i"]):
            raise SystemExit(f"STOP: population (i) has {len(pops['i'])} chorales, a8 grades {covered}")
    sample = []
    if args.sample:
        for stem in Path(args.sample).read_text(encoding="utf-8").split():
            sample.append({"pop": "sample", "id": stem, "stem": stem, "score": fwd(TOOLS / "corpus" / f"{stem}.xml")})
    pops["sample"] = sample
    (out / "populations.json").write_text(json.dumps(pops, indent=1), encoding="utf-8")
    req = out / "measures.request.json"
    req.write_text(json.dumps({"mode": "measures"}), encoding="utf-8")
    jobs = [(p["score"], fwd(req), fwd(Path(args.study) / "measures" / pop / f"{p['id']}.jsonl"))
            for pop, items in pops.items() for p in items]
    write_jobs(out / "jobs_measures.tsv", jobs)
    print({k: len(v) for k, v in pops.items()}, f"{len(jobs)} measures jobs")


def draw_selections(pop: str, items: list, measures_dir: Path, thin: bool) -> dict:
    """{id: [selection, ...]} for one population (see the module docstring)."""
    rng = random.Random(SEED)
    chosen = list(items)
    if pop == "ii" and thin:
        by_corpus = {}
        for p in items:
            by_corpus.setdefault(p["corpus"], []).append(p)
        chosen = []
        for corpus in sorted(by_corpus):
            group = by_corpus[corpus]
            chosen += sorted(rng.sample(group, (len(group) + 1) // 2), key=lambda p: p["id"])
    out = {}
    for p in chosen:
        _, rows = measure_rows(measures_dir, pop, p["id"])
        real = real_measures(rows)
        sels = []
        if pop == "i":
            ms = real[::2] if thin else real
            sels = [{"lo": m, "hi": m} for m in ms]
        elif pop == "ii":
            ones = sorted(rng.sample(real, min(20, len(real))))
            present = set(real)
            fours = [m for m in real if all(m + d in present for d in range(4))]
            sels = [{"lo": m, "hi": m} for m in ones]
            sels += [{"lo": m, "hi": m + 3} for m in sorted(rng.sample(fours, min(5, len(fours))))]
        else:
            sels = [{"lo": m, "hi": m} for m in sorted(rng.sample(real, min(5 if thin else 10, len(real))))]
        out[p["id"]] = sels
    # the premise check: a random fifth of the population's selections also at the second step
    flat = [(pid, i) for pid in sorted(out) for i in range(len(out[pid]))]
    second = set(random.Random(SEED).sample(flat, round(len(flat) / 5))) if flat else set()
    for pid, sels in out.items():
        for i, s in enumerate(sels):
            s["steps"] = [STEP[pop], 2 * STEP[pop]] if (pid, i) in second else [STEP[pop]]
    return out


def cmd_draw(args) -> None:
    out = Path(args.out)
    pops = json.loads((out / "populations.json").read_text(encoding="utf-8"))
    only = None
    if args.ids:
        only = set()
        for f in args.ids:
            only |= set(Path(f).read_text(encoding="utf-8").split())
    manifest = {}
    for pop in ("i", "ii", "iii"):
        items = [p for p in pops[pop] if only is None or p["id"] in only]
        if not items:
            continue
        sels = draw_selections(pop, items, Path(args.measures_dir), pop in (args.thin or []))
        jobs = []
        by_id = {p["id"]: p for p in items}
        for pid in sorted(sels):
            req = out / "requests" / args.tag / pop / f"{pid}.request.json"
            req.parent.mkdir(parents=True, exist_ok=True)
            req.write_text(json.dumps(request(sels[pid])), encoding="utf-8")
            jobs.append((by_id[pid]["score"], fwd(req), fwd(Path(args.study) / args.tag / pop / f"{pid}.jsonl")))
        write_jobs(out / f"jobs_{args.tag}_{pop}.tsv", jobs)
        manifest[pop] = {"pieces": len(sels), "selections": sum(len(v) for v in sels.values()),
                         "second_step": sum(1 for v in sels.values() for s in v if len(s["steps"]) > 1),
                         "thinned": pop in (args.thin or [])}
    (out / f"manifest_{args.tag}.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    print(manifest)


def cmd_pilot(args) -> None:
    out = Path(args.out)
    pops = json.loads((out / "populations.json").read_text(encoding="utf-8"))
    for pop in ("i", "ii", "iii"):
        ids = sorted(random.Random(SEED).sample([p["id"] for p in pops[pop]], args.n))
        (out / f"pilot_{pop}.txt").write_text("\n".join(ids) + "\n", encoding="utf-8")
        print(pop, ids)


def cmd_validation(args) -> None:
    out = Path(args.out)
    study = Path(args.study)
    md = Path(args.measures_dir)
    sample = Path(args.sample).read_text(encoding="utf-8").split()
    reqdir = out / "requests" / "validation"
    reqdir.mkdir(parents=True, exist_ok=True)
    score = {s: fwd(TOOLS / "corpus" / f"{s}.xml") for s in sample}

    req_a = reqdir / "a.request.json"
    req_a.write_text(json.dumps(request([])), encoding="utf-8")
    write_jobs(out / "jobs_val_a.tsv", [(score[s], fwd(req_a), fwd(study / "validation" / "a" / f"{s}.jsonl"))
                                        for s in sample])

    req_b = reqdir / "b.request.json"
    req_b.write_text(json.dumps({"mode": "fixed-window", "spans": [4, 8, 16], "capScoreS": CAP_SCORE_S}),
                     encoding="utf-8")
    detail = json.loads(WINDOW_DETAIL.read_text(encoding="utf-8"))["pieces"]
    write_jobs(out / "jobs_val_b.tsv", [(fwd(TOOLS / "corpus" / f"{s}.xml"), fwd(req_b),
                                         fwd(study / "validation" / "b" / f"{s}.jsonl")) for s in sorted(detail)])

    jobs_c, jobs_e = [], []
    for n, s in enumerate(sample):
        _, rows = measure_rows(md, "sample", s)
        sels = [{"lo": m, "hi": m, "steps": [1]} for m in real_measures(rows)]
        rc = reqdir / f"c_{s}.request.json"
        rc.write_text(json.dumps({"mode": "facts", "selections": sels}), encoding="utf-8")
        jobs_c.append((score[s], fwd(rc), fwd(study / "validation" / "c" / f"{s}.jsonl")))
        if n < 5:
            re_ = reqdir / f"e_{s}.request.json"
            re_.write_text(json.dumps(request(sels)), encoding="utf-8")
            for rep in ("e1", "e2"):
                jobs_e.append((score[s], fwd(re_), fwd(study / "validation" / rep / f"{s}.jsonl")))
    write_jobs(out / "jobs_val_c.tsv", jobs_c)
    write_jobs(out / "jobs_val_e.tsv", jobs_e)
    print(f"a {len(sample)}, b {len(detail)}, c {len(jobs_c)}, e {len(jobs_e)} jobs")


def cmd_cost(args) -> None:
    """Act 7's cost runs (brief item 6): 3 chorales of (i), 3 DCML pieces of (ii) (one Mozart sonata movement,
    two of the other corpora), and Brandenburg 4 III; 5 one-measure selections each at the population's step;
    one job list per repetition (DIR/jobs_cost_<rep>.tsv, outputs <study>/cost/<rep>/<id>.jsonl)."""
    out = Path(args.out)
    pops = json.loads((out / "populations.json").read_text(encoding="utf-8"))
    rng = random.Random(SEED)
    chosen = [("i", p) for p in sorted(rng.sample(pops["i"], 3), key=lambda p: p["id"])]
    mozart = [p for p in pops["ii"] if p["corpus"] == "mozart"]
    others = [p for p in pops["ii"] if p["corpus"] != "mozart"]
    chosen += [("ii", rng.choice(mozart))] + [("ii", p) for p in sorted(rng.sample(others, 2), key=lambda p: p["id"])]
    chosen += [("iii", p) for p in pops["iii"] if p["id"] == "bach_brandenburg4_mvt3"]
    reqdir = out / "requests" / "cost"
    reqdir.mkdir(parents=True, exist_ok=True)
    jobs = {rep: [] for rep in args.reps}
    listing = []
    for pop, p in chosen:
        _, rows = measure_rows(Path(args.measures_dir), pop, p["id"])
        real = real_measures(rows)
        sels = [{"lo": m, "hi": m, "steps": [STEP[pop]]} for m in sorted(rng.sample(real, min(5, len(real))))]
        req = reqdir / f"{p['id']}.request.json"
        req.write_text(json.dumps(request(sels)), encoding="utf-8")
        listing.append(f"({pop}) {p['id']}: {[s['lo'] for s in sels]}")
        for rep in args.reps:
            jobs[rep].append((p["score"], fwd(req), fwd(Path(args.study) / "cost" / rep / f"{p['id']}.jsonl")))
    for rep, js in jobs.items():
        write_jobs(out / f"jobs_cost_{rep}.tsv", js)
    (out / "cost_selections.txt").write_text("\n".join(listing) + "\n", encoding="utf-8")
    print("\n".join(listing))


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scores")
    s.add_argument("--out", required=True)
    s.add_argument("--study", required=True, help="the folder the runs write into (<scratchpad>/S/study)")
    s.add_argument("--sample")
    s.add_argument("--a8-summary")
    d = sub.add_parser("draw")
    d.add_argument("--out", required=True)
    d.add_argument("--study", required=True)
    d.add_argument("--measures-dir", required=True)
    d.add_argument("--thin", nargs="*", choices=["i", "ii", "iii"])
    d.add_argument("--ids", nargs="*")
    d.add_argument("--tag", default="study")
    c = sub.add_parser("cost")
    c.add_argument("--out", required=True)
    c.add_argument("--study", required=True)
    c.add_argument("--measures-dir", required=True)
    c.add_argument("--reps", nargs="+", default=["r1", "r2", "r3"])
    p = sub.add_parser("pilot")
    p.add_argument("--out", required=True)
    p.add_argument("--n", type=int, default=5)
    v = sub.add_parser("validation")
    v.add_argument("--out", required=True)
    v.add_argument("--study", required=True)
    v.add_argument("--measures-dir", required=True)
    v.add_argument("--sample", required=True)
    args = ap.parse_args()
    {"scores": cmd_scores, "draw": cmd_draw, "pilot": cmd_pilot, "validation": cmd_validation,
     "cost": cmd_cost}[args.cmd](args)


if __name__ == "__main__":
    main()
