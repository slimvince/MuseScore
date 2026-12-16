#!/usr/bin/env python3
"""The withholding check of a blind pass's dispatch (P5, DT-20).

Ruled by the rulings log, 2026-12-16, 01:39, question 1 (A): each blind pass of the audit is a
dispatch to an executing session that boots from `CLAUDE.md` and its dispatch alone, and before
release a script cross-checks the dispatch's required reads and its body against every withholding
requirement. This is that script. It decides nothing: every row it prints is for the dispatch's
writer to resolve before the dispatch is released.

Run, from anywhere:
    python3 -I withholding_check.py --repo <repository folder> --commit <commit>
        --requirements <withholding_requirements.tsv> <dispatch file>
          [--freeze-marker <regex>] [--device-prefix <prefix>]

The dispatch is read from the file named (it need not be in git yet). Every other file is read from
the git objects of <commit> (`git ls-tree` and `git show`), never from the working tree.

WHAT IS CHECKED.
  The dispatch's REQUIRED READS are the boot reads, `CLAUDE.md` and `STATUS.md` (the second says
  of itself that Claude Code reads it at the start of every session), and every file of the tree at
  <commit> that the dispatch names before its freeze marker. A path is named when a token of the
  dispatch, stripped of backticks and of trailing punctuation, with backslashes read as slashes and
  a leading device prefix (default `C:/s/MS/`), a leading `/` and leading `../` parts removed, is a
  file of the tree or a folder of it (a colon is admitted only after a drive letter, so `path:line`
  names the path). A folder counts when it is written with its closing slash, or
  without it when it holds a slash or is a withheld folder (`open_items`). Text from the freeze
  marker's line to the end is what the session does after its freeze commit; it is not checked, and
  its named paths are not required reads (they are printed with the kind "after-freeze", for the
  writer to see). The default marker is a heading that begins with "after the freeze commit" (any
  case); more than one line matching the marker is refused (exit 2), so that a marker cannot be
  met early by accident. The marker's line is printed in the count line.

  The requirements file is tab-separated with the header `kind pattern source`:
    path    a withheld file, or a folder when the pattern ends in "/";
    token   a regular expression for withheld content (an identifier or a name);
    review  a regular expression for a word the writer must read in its place.

  Rows printed, one per hit, tab-separated: kind, where (`dispatch:<line>` or `<path>:<line>`),
  the hit, the source of the requirement, and the line (cut to 160 characters):
    CONFLICT-READ   the dispatch names a withheld path before its freeze marker;
    CONFLICT-TOKEN  a token requirement matches in the dispatch before its freeze marker, or in a
                    required read;
    POINTER         a required read other than the dispatch names a withheld path (P5's pointer
                    pattern allows it; the writer checks that the read does not make it mandatory
                    before the freeze commit);
    REVIEW          a review requirement matches in the dispatch before its freeze marker;
    AFTER-FREEZE    a withheld path named after the freeze marker (allowed; listed);
    READ            each required read, with its blob (so the record can cite what was checked).
  Then one count line. A path the dispatch names that is not in the tree is not a required read and
  is not printed.

EXIT STATUS: 0 when no CONFLICT row is printed; 1 when any is; 2 on a usage error, an unreadable
input, a failing git command, or more than one freeze marker. A required read is scanned whole: a specification read only at some statements is still
scanned whole, and its hits are the writer's to settle.

LIMITS. The check is textual. It finds the withheld content its requirements file names and
nothing else: a suspect described in words that no token pattern matches is not found, so the
writer still reads the dispatch for P5 (no suspects) and the REVIEW rows are only prompts. It
follows no pointer: a file that a required read points to is not itself scanned. A path holding a
space is not recognized; a dispatch writes paths without spaces.
"""
import argparse
import csv
import re
import subprocess
import sys

DEFAULT_MARKER = r"^#+\s*after the freeze commit\b"
BOOT = ["CLAUDE.md", "STATUS.md"]
PATH_TOKEN = re.compile(r"(?:\b[A-Za-z]:)?[A-Za-z0-9_.\-/\\]+")
STRIP = "`'\"()[]{}<>,;:*"


def git(repo, *args):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True)
    if r.returncode != 0:
        raise RuntimeError("git %s: %s" % (" ".join(args), r.stderr.decode("utf-8", "replace").strip()))
    return r.stdout


def load_requirements(path):
    reqs = {"path": [], "token": [], "review": []}
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f, delimiter="\t"))
    if not rows or [c.strip() for c in rows[0]] != ["kind", "pattern", "source"]:
        raise ValueError("requirements file: the header must be kind, pattern, source")
    for n, row in enumerate(rows[1:], start=2):
        if not row or not "".join(row).strip():
            continue
        if len(row) != 3 or row[0] not in reqs or not row[1]:
            raise ValueError("requirements file line %d: expected kind (path, token or review), pattern, source" % n)
        kind, pat, src = row
        if kind == "path":
            reqs["path"].append((pat, src))
        else:
            reqs[kind].append((re.compile(pat, re.IGNORECASE if kind == "review" else 0), pat, src))
    return reqs


def withheld(path, reqs):
    """The source of the path requirement that withholds `path`, or None."""
    for pat, src in reqs["path"]:
        if pat.endswith("/"):
            if path == pat or path.startswith(pat):
                return pat, src
        elif path == pat:
            return pat, src
    return None


def named_paths(line, files, folders, reqs, prefix):
    out = []
    for tok in PATH_TOKEN.findall(line):
        t = tok.replace("\\", "/").strip(STRIP).rstrip(".")
        if re.match(r"[A-Za-z]:[^/]", t):
            t = t[2:]  # a letter and a colon not followed by a slash is a label (F:src/...), not a drive
        if prefix and t.lower().startswith(prefix.lower()):
            t = t[len(prefix):]
        while t.startswith(("./", "../", "/")):
            t = t[t.index("/") + 1:]
        if not t:
            continue
        if t in files or (t.endswith("/") and t in folders):
            out.append(t)
        elif t + "/" in folders and ("/" in t or withheld(t + "/", reqs)):
            out.append(t + "/")
    return out


def cut(s):
    s = s.rstrip("\r\n")
    return s if len(s) <= 160 else s[:157] + "..."


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--repo", required=True)
    ap.add_argument("--commit", required=True)
    ap.add_argument("--requirements", required=True)
    ap.add_argument("--freeze-marker", default=DEFAULT_MARKER)
    ap.add_argument("--device-prefix", default="C:/s/MS/")
    ap.add_argument("dispatch")
    a = ap.parse_args()
    try:
        reqs = load_requirements(a.requirements)
        marker = re.compile(a.freeze_marker, re.IGNORECASE)
        with open(a.dispatch, encoding="utf-8") as f:
            dlines = f.read().splitlines()
        tree = git(a.repo, "ls-tree", "-r", "--name-only", a.commit).decode("utf-8").splitlines()
    except (OSError, ValueError, RuntimeError, re.error) as e:
        print("withholding_check: %s" % e, file=sys.stderr)
        return 2
    files = set(tree)
    folders = set()
    for p in tree:
        parts = p.split("/")[:-1]
        for i in range(1, len(parts) + 1):
            folders.add("/".join(parts[:i]) + "/")

    rows = []
    counts = {}

    def emit(kind, where, hit, src, line):
        counts[kind] = counts.get(kind, 0) + 1
        rows.append("\t".join([kind, where, hit, src, cut(line)]))

    marks = [i for i, line in enumerate(dlines, start=1) if marker.search(line)]
    if len(marks) > 1:
        print("withholding_check: the freeze marker matches %d lines (%s); one is allowed" % (len(marks), ", ".join(map(str, marks))), file=sys.stderr)
        return 2
    freeze_at = None
    reads = list(BOOT)
    for i, line in enumerate(dlines, start=1):
        if freeze_at is None and marks and i == marks[0]:
            freeze_at = i
        before = freeze_at is None
        for p in named_paths(line, files, folders, reqs, a.device_prefix):
            w = withheld(p, reqs)
            if before:
                if w:
                    emit("CONFLICT-READ", "dispatch:%d" % i, p, w[1], line)
                elif p in files and p not in reads:
                    reads.append(p)
            elif w:
                emit("AFTER-FREEZE", "dispatch:%d" % i, p, w[1], line)
        if before:
            for rx, _pat, src in reqs["token"]:
                for m in rx.finditer(line):
                    emit("CONFLICT-TOKEN", "dispatch:%d" % i, m.group(0), src, line)
            for rx, _pat, src in reqs["review"]:
                for m in rx.finditer(line):
                    emit("REVIEW", "dispatch:%d" % i, m.group(0), src, line)

    for path in reads:
        if path not in files:
            print("withholding_check: required read %s is not in the tree at %s" % (path, a.commit), file=sys.stderr)
            return 2
        try:
            blob = git(a.repo, "rev-parse", "%s:%s" % (a.commit, path)).decode().strip()
            text = git(a.repo, "show", "%s:%s" % (a.commit, path)).decode("utf-8", "replace")
        except RuntimeError as e:
            print("withholding_check: %s" % e, file=sys.stderr)
            return 2
        emit("READ", path, blob, "required read", "")
        for i, line in enumerate(text.splitlines(), start=1):
            for p in named_paths(line, files, folders, reqs, a.device_prefix):
                w = withheld(p, reqs)
                if w:
                    emit("POINTER", "%s:%d" % (path, i), p, w[1], line)
            for rx, _pat, src in reqs["token"]:
                for m in rx.finditer(line):
                    emit("CONFLICT-TOKEN", "%s:%d" % (path, i), m.group(0), src, line)

    for r in rows:
        print(r)
    conflicts = counts.get("CONFLICT-READ", 0) + counts.get("CONFLICT-TOKEN", 0)
    print("withholding check: required reads %d, freeze marker %s, conflicts %d (read %d, token %d), "
          "pointers %d, review %d, after-freeze %d" % (
              len(reads), ("line %d: %s" % (freeze_at, dlines[freeze_at - 1].strip())) if freeze_at else "none", conflicts,
              counts.get("CONFLICT-READ", 0), counts.get("CONFLICT-TOKEN", 0), counts.get("POINTER", 0),
              counts.get("REVIEW", 0), counts.get("AFTER-FREEZE", 0)))
    return 1 if conflicts else 0


if __name__ == "__main__":
    sys.exit(main())
