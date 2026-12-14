"""Move the eleven sections that record the fresh-reader checks out of the measurement-design specification.

Usage: python -I move_checking_records_out_of_measurement_design_2026_12_14.py <repository root> <expected start blob>

Carries out the ruling of 2026-12-14, 16:56 in records/cowork/rulings/cowork_rulings_log.md (proposal (3), "A"):
each of the eleven sections' text, words and bytes unchanged, goes into one record file per chapter under
records/cowork/measurement_design_ch1/ to ch6/ (the folders for chapters 1 to 3 created); each section keeps its
heading in the specification, with one pointer line naming where its text now stands; citations of the sections by
name are not touched. Written by the Cowork session started 16:58 on 2026-12-14 (model claude-opus-5-5).

What it moves: for each heading below, the lines after the heading's following blank line, up to the last line before
the next heading that is neither blank nor "---". Those lines are replaced in the specification by one pointer line.
Every other byte of the specification is kept.

Before writing anything it checks: the specification's blob equals the expected start blob given; each heading occurs
exactly once, as a whole line, and is followed by a blank line; no record file it would write exists already. After
writing, it reads the written files back from disk and proves (1) that each record file holds each of its sections'
moved text byte for byte, and (2) that putting each moved text back in place of its pointer line gives the
specification's start bytes exactly. It prints the blobs of the files it wrote. On any failure before writing it
writes nothing and exits 1; a failure of the proof after writing exits 2 (the files are then left as written, for the
run to restore from git).
"""
import hashlib
import sys
from pathlib import Path

SPEC = "cowork_derived_specification_measurement_design_2026_12_09.md"
RULING = "the rulings log, 2026-12-14, 16:56"
SECTIONS = [
    (1, "### C1.6 The fresh-reader check of chapter 1, and what was done with it"),
    (2, "### C2.6 The fresh-reader check of chapter 2, and what was done with it"),
    (3, "### C3.6 The fresh-reader check of chapter 3, and what was done with it"),
    (4, "### C4.6 The fresh-reader check of chapter 4, and what was done with it"),
    (5, "### C5.6 The fresh-reader check of the first portion, and what was done with it"),
    (5, "### C5.12 The fresh-reader check of the elaborations, and what is done with it"),
    (5, "### C5.18 The fresh-reader checks of the second portion, and where their findings stand"),
    (5, "### C5.24 The fresh-reader checks of the third portion, and where their findings stand"),
    (6, "### C6.6 The fresh-reader checks of the first portion, and where their findings stand"),
    (6, "### C6.12 The fresh-reader checks of the comparisons portion"),
    (6, "### C6.18 The fresh-reader checks of the voice-leading portion"),
]


def blob(data):
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def record_path(chapter):
    return f"records/cowork/measurement_design_ch{chapter}/ch{chapter}_fresh_reader_checks_2026_12_14.md"


def pointer(chapter):
    return (f"*This section's text was moved, words unchanged, to `{record_path(chapter)}` ({RULING}).*").encode("utf-8")


def header(chapter, start_blob):
    return (
        f"# Chapter {chapter} of the measurement-design specification: the records of its fresh-reader checks\n"
        f"\n"
        f"> Moved here, words and bytes unchanged, from `{SPEC}` at blob `{start_blob}` by\n"
        f"> `records/cowork/edit_lists/move_checking_records_out_of_measurement_design_2026_12_14.py`, under the ruling\n"
        f"> of 2026-12-14, 16:56 in `records/cowork/rulings/cowork_rulings_log.md`. Each section below keeps the heading it\n"
        f"> has in the specification, where the heading stands with a pointer line to this file. In the text below, *this\n"
        f"> file* means the specification, *above* means the specification's text before the section's heading, and a\n"
        f"> line number cites the specification as it stood when the passage was written, unless a blob is named with it.\n"
        f"\n"
    ).encode("utf-8")


def fail(msg, code=1):
    print("STOP:", msg)
    sys.exit(code)


def main():
    if len(sys.argv) != 3:
        fail("usage: <repository root> <expected start blob>")
    root = Path(sys.argv[1])
    expected = sys.argv[2]
    spec_path = root / SPEC
    start = spec_path.read_bytes()
    if b"\r" in start:
        fail("a carriage return in the specification")
    if blob(start) != expected:
        fail(f"the specification's blob is {blob(start)}, not {expected}")
    lines = start.split(b"\n")
    heads = [i for i, l in enumerate(lines) if l.startswith(b"#")]
    spans = []
    for chapter, h in SECTIONS:
        hb = h.encode("utf-8")
        found = [i for i, l in enumerate(lines) if l == hb]
        if len(found) != 1:
            fail(f"heading found {len(found)} times: {h}")
        i = found[0]
        if lines[i + 1] != b"":
            fail(f"no blank line after the heading: {h}")
        nxt = [k for k in heads if k > i]
        end = (nxt[0] if nxt else len(lines)) - 1
        while end > i + 1 and lines[end].strip() in (b"", b"---"):
            end -= 1
        first = i + 2
        if end < first:
            fail(f"nothing to move under: {h}")
        spans.append((chapter, h, i, first, end))
    for chapter in sorted({c for c, *_ in spans}):
        if (root / record_path(chapter)).exists():
            fail(f"the record file exists already: {record_path(chapter)}")

    # the new specification: each moved span replaced by one pointer line
    new_lines = []
    pos = 0
    for chapter, h, i, first, end in spans:
        new_lines += lines[pos:first]
        new_lines.append(pointer(chapter))
        pos = end + 1
    new_lines += lines[pos:]
    new_spec = b"\n".join(new_lines)

    # the record files: a header, then per section its heading, a blank line, the moved text, a blank line
    records = {}
    for chapter, h, i, first, end in spans:
        body = b"\n".join(lines[first:end + 1])
        if chapter not in records:
            records[chapter] = header(chapter, expected)
        records[chapter] += h.encode("utf-8") + b"\n\n" + body + b"\n\n"
    for chapter in records:
        records[chapter] = records[chapter][:-1]  # one line feed at the end

    # write
    for chapter, data in records.items():
        p = root / record_path(chapter)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    spec_path.write_bytes(new_spec)

    # prove, from the files as read back from disk
    spec_back = spec_path.read_bytes()
    back_lines = spec_back.split(b"\n")
    rebuilt = []
    k = 0
    for chapter, h, i, first, end in spans:
        rec = (root / record_path(chapter)).read_bytes()
        marker = h.encode("utf-8") + b"\n\n"
        if rec.count(marker) != 1:
            fail(f"heading not found once in the record file: {h}", 2)
        tail = rec.split(marker, 1)[1]
        cut = tail.find(b"\n\n### ")
        body = tail[:cut] if cut >= 0 else tail[:-1]
        if body != b"\n".join(lines[first:end + 1]):
            fail(f"moved text not equal byte for byte: {h}", 2)
        p = pointer(chapter)
        idx = [n for n, l in enumerate(back_lines) if l == p and n > k]
        if not idx or back_lines[idx[0] - 1] != b"" or back_lines[idx[0] - 2] != h.encode("utf-8"):
            fail(f"pointer line not found under its heading: {h}", 2)
        rebuilt += back_lines[k:idx[0]] + body.split(b"\n")
        k = idx[0] + 1
        nl = body.count(b"\n") + 1
        print(f"moved {h.split(' ')[1]}: {len(body)} bytes, {nl} lines -> {record_path(chapter)}")
    rebuilt += back_lines[k:]
    if b"\n".join(rebuilt) != start:
        fail("the specification with the moved texts put back is not the start bytes", 2)
    print("proof: every moved text equal in its record file; the specification rebuilt equals the start bytes")
    lf0, lf1 = start.count(b"\n"), spec_back.count(b"\n")
    print(f"specification {SPEC}: before {expected} {len(start)} bytes {lf0} LF; "
          f"after {blob(spec_back)} {len(spec_back)} bytes {lf1} LF")
    for chapter in sorted(records):
        d = (root / record_path(chapter)).read_bytes()
        lf = d.count(b"\n")
        print(f"record {record_path(chapter)}: {blob(d)} {len(d)} bytes {lf} LF")
    print("outcome moved")


if __name__ == "__main__":
    main()
