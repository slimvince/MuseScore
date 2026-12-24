#!/usr/bin/env python3
"""What the 20 chorales hold that the ten flags' changed code could turn on (read from the MusicXML only;
no analysis run). Usage: python R_scan_scores.py <sample.txt> <corpus-dir> [<legacy ours.json dir>]

Per score: parts, measures, implicit (unnumbered) measures, the displayed measure numbers the tool gives
(locateMeasureByTick: 1 + count of numbered measures before), the numbers two or more measures bear, the
score's end tick, key signature and mode, staves not printed, percussion clefs. With the legacy pass's
folder also: how many of the repeated numbers have an analyzed region starting in each bearing measure,
and how many quarter ticks no region holds."""
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

DIV = 480


def scan(path):
    root = ET.parse(path).getroot()
    names = {p.get("id"): (p.findtext("part-name") or "") for p in root.iter("score-part")}
    part = root.find("part")
    divisions, tick, displayed, rows = 1, 0, 0, []
    for m in part.findall("measure"):
        cur = longest = 0
        for el in m:
            if el.tag == "attributes" and el.find("divisions") is not None:
                divisions = int(el.findtext("divisions"))
            elif el.tag == "note" and el.find("chord") is None and el.find("grace") is None:
                cur += int(el.findtext("duration") or 0)
            elif el.tag == "backup":
                cur -= int(el.findtext("duration"))
            elif el.tag == "forward":
                cur += int(el.findtext("duration"))
            longest = max(longest, cur)
        length = round(longest * DIV / divisions)
        implicit = m.get("implicit") == "yes"
        rows.append({"xml": m.get("number"), "implicit": implicit, "start": tick, "len": length,
                     "shown": displayed + 1})
        tick += length
        if not implicit:
            displayed += 1
    key = root.find(".//key")
    return {"parts": list(names.values()), "rows": rows, "end": tick,
            "key": (key.findtext("fifths"), key.findtext("mode")) if key is not None else None,
            "keyCount": len(part.findall(".//key")),
            "hidden": len([1 for a in root.iter("staff-details") if a.get("print-object") == "no"]),
            "perc": len([1 for c in root.iter("sign") if c.text == "percussion"]),
            "fermatas": len(list(root.iter("fermata")))}


def main():
    sample, corpus = Path(sys.argv[1]), Path(sys.argv[2])
    legacy = Path(sys.argv[3]) if len(sys.argv) > 3 else None
    for stem in [s.strip() for s in sample.read_text(encoding="utf-8").splitlines() if s.strip()]:
        s = scan(corpus / f"{stem}.xml")
        shown = {}
        for r in s["rows"]:
            shown.setdefault(r["shown"], []).append(r)
        dup = {n: rs for n, rs in shown.items() if len(rs) > 1}
        line = (f"{stem}: parts {s['parts']} measures {len(s['rows'])} implicit "
                f"{[(r['xml'], r['start'], r['len']) for r in s['rows'] if r['implicit']]} end {s['end']} key {s['key']} "
                f"x{s['keyCount']} hidden {s['hidden']} perc {s['perc']} fermatas {s['fermatas']} "
                f"repeatedNumbers { {n: [r['start'] for r in rs] for n, rs in dup.items()} }")
        if legacy:
            regs = json.loads((legacy / f"{stem}.ours.json").read_text(encoding="utf-8"))["regions"]
            nums = {}
            for r in regs:
                start = r["startTick"] - round((r["beat"] - 1) * DIV)
                nums.setdefault(r["measureNumber"], {}).setdefault(start, []).append(r["startTick"])
            twice = {n: {k: len(v) for k, v in d.items()} for n, d in nums.items() if len(d) > 1}
            gaps = [t for t in range(0, s["end"], DIV)
                    if not any(r["startTick"] <= t < r["endTick"] for r in regs)]
            line += (f" | legacy regions {len(regs)} [{regs[0]['startTick']}..{regs[-1]['endTick']}] "
                     f"numbers with regions in >1 measure {twice} quarter ticks in no region {gaps}")
        print(line)


main()
