#!/usr/bin/env python3
"""Is the push address of the `upstream` remote still disabled?  The check that puts R9's push ban into the record.

THE RULING.  R9 of `ratification_surfaces/cowork_working_method_redesign_surface_2026_12_08.md`,
ruled "B" by the user on 2026-12-09 at 08:05 (`records/cowork/rulings/cowork_rulings_log.md`, the
entry of that time): the ban on pushing to `musescore/MuseScore` (`docs/rules/local_patches.md`)
is enforced by `pushurl = disabled` for the `upstream` remote in the local `.git/config`, which is
not in the record; a check is built, like `tools/audit/guard_armed_check.py`, that fails when that
push address is not disabled.  This file is that check.  No algorithm of the analysis is touched.

WHY IT EXISTS.  The same design point as `guard_armed_check.py`: the setting that enforces the
rule lives in a file outside the record (`.git/config` is never committed), so the REQUIREMENT
and the TEST of it enter the record while the setting itself stays local.

WHAT IT CHECKS.  It reads the repository's own `.git/config` as a file and finds the section of
the remote named `upstream`, written either `[remote "upstream"]` or `[remote.upstream]`.  It
passes only when that section exists, holds at least one `pushurl` entry (the lookup key is
matched without regard to letter case, as git matches it), and every `pushurl` value is exactly
`disabled` once surrounding quotes and a trailing comment are removed.  Git pushes to every
`pushurl` a remote carries, so one real address among several fails the check.  An entry written
on a section's header line, after its closing bracket, is read as an entry of that section, as
git reads it.

WHAT IT CANNOT SEE, stated rather than guessed.
  * Configuration outside that file: the user-level and system-level git configuration, and any
    file named by an `include` or `includeIf` section.  Those sections are reported if present;
    they are not followed.
  * Address rewriting by `url.<base>.pushInsteadOf`, and any remote other than `upstream` that
    points at the same repository.  R9 names the `upstream` remote; the check reaches that remote.
  * Whether a push was ever attempted.  A disabled address is a setting, not a record of acts.

Run:
    python tools/audit/upstream_push_disabled_check.py
    python tools/audit/upstream_push_disabled_check.py --config <file>
The second form reads another file in git's configuration format; it exists so the check can be
established on test copies.  Exit 0 when the push address is disabled; exit 1 otherwise.
"""
from __future__ import annotations

import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CONFIG = os.path.join(ROOT, ".git", "config")

sys.path.insert(0, HERE)
from output_encoding import use_utf8_output      # noqa: E402  (path set above)

use_utf8_output()

REMOTE = "upstream"
DISABLED = "disabled"

# `[section "subsection"]` (the subsection keeps its letter case) or `[section.subsection]`.
HEADER = re.compile(r'^\[\s*([A-Za-z0-9.-]+?)\s*(?:"((?:[^"\\]|\\.)*)")?\s*\]')


def value_of(raw: str) -> str:
    """A configuration value with its quotes removed and a trailing comment cut off."""
    out, quoted, i = [], False, 0
    while i < len(raw):
        ch = raw[i]
        if ch == "\\" and i + 1 < len(raw):
            out.append(raw[i + 1])
            i += 2
            continue
        if ch == '"':
            quoted = not quoted
        elif ch in ";#" and not quoted:
            break
        else:
            out.append(ch)
        i += 1
    return "".join(out).strip()


def section_name(line: str) -> tuple[str, str | None] | None:
    m = HEADER.match(line)
    if not m:
        return None
    name, sub = m.group(1), m.group(2)
    if sub is not None:
        return name.lower(), sub
    if "." in name:                      # the old `[remote.upstream]` form
        head, tail = name.split(".", 1)
        return head.lower(), tail.lower()
    return name.lower(), None


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=CONFIG)
    args = ap.parse_args(argv)
    path = os.path.abspath(args.config)

    if not os.path.isfile(path):
        print(f"NOT DISABLED: no configuration file at {path}")
        return 1

    with open(path, encoding="utf-8", errors="replace") as fh:
        lines = fh.read().splitlines()

    current: tuple[str, str | None] | None = None
    found_section = False
    pushurls: list[str] = []
    includes: list[str] = []
    for ln in lines:
        s = ln.strip()
        if not s or s[0] in ";#":
            continue
        if s.startswith("["):
            current = section_name(s)
            if current is None:
                continue
            if current[0] in ("include", "includeif"):
                includes.append(s)
            if current == ("remote", REMOTE):
                found_section = True
            # Git reads an entry written after the header's closing bracket as an entry of that section.
            s = s[HEADER.match(s).end():].strip()
            if not s or s[0] in ";#":
                continue
        if current != ("remote", REMOTE):
            continue
        key, sep, raw = s.partition("=")
        if key.strip().lower() == "pushurl":
            pushurls.append(value_of(raw) if sep else "")

    print(f"configuration read: {path}")
    for inc in includes:
        print(f"  an include section is present and is not followed: {inc}")

    if not found_section:
        print(f'NOT DISABLED: no section for the remote "{REMOTE}"')
        return 1
    if not pushurls:
        print(f'NOT DISABLED: the remote "{REMOTE}" has no pushurl entry, so git pushes to its url')
        return 1
    print(f'  pushurl values of the remote "{REMOTE}": {pushurls}')
    if all(v == DISABLED for v in pushurls):
        print(f'DISABLED: every pushurl of the remote "{REMOTE}" is "{DISABLED}".')
        return 0
    print(f'NOT DISABLED: a pushurl of the remote "{REMOTE}" is not "{DISABLED}"')
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
