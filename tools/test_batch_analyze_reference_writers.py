#!/usr/bin/env python3
"""Re-runnable test of the five batch_analyze options that write tracked result files (OI-404; the
behavior is run 1's M5, bdaf218e85, OI-391).

The five options and the result file each writes into its <artifact-dir> (tools/batch_analyze.cpp,
`jointRefuseOverwrite` and `jointRunStamp`, and the five `runJoint*` drivers that call them):

  --joint-decode-corpus        joint_decode_parity.json            stamp under "provenance"
  --joint-posterior-slice      joint_posterior_slice_parity.json   stamp at the top level
  --joint-spelling-parity      joint_spelling_parity_cpp.json      stamp at the top level
  --joint-adapter-facts        adapter_facts.json                  stamp under "provenance"
  --joint-decode-from-adapter  joint_endtoend_parity.json          stamp under "provenance"

What it proves, for each of the five:
  1. Refusal. In an artifact folder that holds every input the option reads AND an existing result
     file, a run without --update-reference exits non-zero, says `REFUSED: <option>` on stderr, and
     leaves the result file byte-identical. (The inputs are present so that a missing guard would do
     the work and overwrite the file, which this check then catches.)
  2. Stamp inside a repository. The same folder sits inside a one-commit scratch repository (made in a
     temporary folder; inputs and existing result files committed). With --update-reference the run is
     not refused, rewrites the result file, and the file's `head_at_run` equals that repository's HEAD
     and its `tree_clean_at_run` is true. The result file is then restored from the commit.
  3. Stamp outside a repository. A copy of the folder outside any repository: with --update-reference
     the result file is rewritten and `head_at_run` and `tree_clean_at_run` are both null.
And once, on --joint-spelling-parity (the cheapest option): with a tracked file of the scratch
repository modified, `tree_clean_at_run` is false and `head_at_run` is still the HEAD (the stamp
reads the tree; it is not a constant).

The exit code of a run with --update-reference is printed, not asserted: on the one-piece inputs it
depends on the option's own parity verdict, which is not what this test is about.

Inputs: the smallest covered piece (by note count) present in every reference and in tools/corpus,
cut from the repository's tracked tools/joint_estimator files (note_events/note_events.json,
decode_parity_ref.json, posterior_slice_ref.json; tables_all.json, note_tables_all.json,
factor_presence_all.json, fermata_boundary_addendum.json, mode_marginal.json copied byte for byte) and
its score tools/corpus/<stem>.xml (ignored data; present in the main tree only). The two adapter options
read the score at <artifact-dir>/../corpus, so each scratch folder is laid out <root>/joint_estimator and
<root>/corpus.

Writes only under a temporary folder outside --repo-root, removed at the end; never writes a file of
this repository. Every git and batch_analyze process runs with GIT_CEILING_DIRECTORIES set to that
temporary folder (so "outside a repository" holds wherever the temporary folder lives) and with the
user's global and system git configuration switched off (GIT_CONFIG_GLOBAL, GIT_CONFIG_NOSYSTEM), so the
scratch repository and the stamp do not depend on the machine's git settings.

Usage:
  python tools/test_batch_analyze_reference_writers.py --batch-analyze <exe> --repo-root .
Prints one line per check, then `batch_analyze reference writers: PASS` or `... FAIL (n)`;
exit 0 on pass, 1 on a failed check, 2 when the setup cannot be made.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

# option -> (result file, where the stamp sits: None = top level, else the key of the object holding it)
OPTIONS: dict[str, tuple[str, str | None]] = {
    "--joint-decode-corpus": ("joint_decode_parity.json", "provenance"),
    "--joint-posterior-slice": ("joint_posterior_slice_parity.json", None),
    "--joint-spelling-parity": ("joint_spelling_parity_cpp.json", None),
    "--joint-adapter-facts": ("adapter_facts.json", "provenance"),
    "--joint-decode-from-adapter": ("joint_endtoend_parity.json", "provenance"),
}

# the joint tables and mode marginal (JointTables::load / FittedAdapter::load), copied byte for byte
COPIED_INPUTS = (
    "tables_all.json",
    "note_tables_all.json",
    "factor_presence_all.json",
    "fermata_boundary_addendum.json",
    "mode_marginal.json",
)

# what an existing (tracked) result file holds before each run
SENTINEL = b"existing result file: must survive a run without --update-reference\n"

fails = 0


def check(ok: bool, what: str) -> None:
    global fails
    print(("PASS " if ok else "FAIL ") + what, flush=True)
    if not ok:
        fails += 1


def child_env(ceiling: Path) -> dict[str, str]:
    env = dict(os.environ)
    for k in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY", "GIT_COMMON_DIR"):
        env.pop(k, None)
    env["GIT_CEILING_DIRECTORIES"] = str(ceiling)
    env["GIT_CONFIG_GLOBAL"] = os.devnull
    env["GIT_CONFIG_NOSYSTEM"] = "1"
    return env


def git(env: dict[str, str], d: Path, *args: str, check_rc: bool = True) -> subprocess.CompletedProcess:
    r = subprocess.run(["git", "-C", str(d), *args], capture_output=True, text=True, env=env)
    if check_rc and r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} in {d} failed ({r.returncode}): {r.stderr.strip()}")
    return r


def run_exe(exe: Path, env: dict[str, str], *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([str(exe), *args], capture_output=True, text=True, env=env)


def load_json(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def pick_stem(je: Path, corpus: Path, ne: dict, dp: dict, ps: dict) -> str:
    covered = (set(ne["pieces"]) & set(dp["identity"]) & set(dp["selected"]) & set(ps["pieces"]))
    present = [s for s in covered if (corpus / f"{s}.xml").is_file()]
    if not present:
        raise RuntimeError(f"no covered piece has a score in {corpus}")
    return min(present, key=lambda s: (len(ne["pieces"][s]["notes"]), s))


def make_inputs(root: Path, je: Path, corpus: Path, stem: str, ne: dict, dp: dict, ps: dict) -> Path:
    """<root>/joint_estimator (the artifact folder, with every input and an existing result file per
    option) and <root>/corpus/<stem>.xml. Returns the artifact folder."""
    art = root / "joint_estimator"
    (art / "note_events").mkdir(parents=True)
    (root / "corpus").mkdir()

    def dump(p: Path, obj: dict) -> None:
        p.write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")

    dump(art / "note_events" / "note_events.json",
         {"provenance": ne["provenance"], "pieces": {stem: ne["pieces"][stem]}})
    dump(art / "decode_parity_ref.json",
         {"provenance": dp["provenance"], "selected_weights": dp["selected_weights"],
          "identity": {stem: dp["identity"][stem]}, "selected": {stem: dp["selected"][stem]}})
    dump(art / "posterior_slice_ref.json",
         {"key_axis_labels": ps["key_axis_labels"], "chord_axis_labels": ps["chord_axis_labels"],
          "provenance": ps["provenance"], "pieces": {stem: ps["pieces"][stem]}})
    for name in COPIED_INPUTS:
        shutil.copyfile(je / name, art / name)
    shutil.copyfile(corpus / f"{stem}.xml", root / "corpus" / f"{stem}.xml")
    (root / "README.txt").write_text("scratch repository of test_batch_analyze_reference_writers.py\n",
                                     encoding="utf-8")
    for fname, _ in OPTIONS.values():
        (art / fname).write_bytes(SENTINEL)
    return art


def read_stamp(path: Path, where: str | None) -> tuple[dict | None, str]:
    """(the object holding the stamp, "") or (None, why not)."""
    if not path.is_file():
        return None, "no result file"
    raw = path.read_bytes()
    if raw == SENTINEL:
        return None, "result file not rewritten"
    try:
        doc = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as e:
        return None, f"result file is not JSON ({e})"
    holder = doc if where is None else doc.get(where)
    if not isinstance(holder, dict):
        return None, f"no '{where}' object in the result file"
    if "head_at_run" not in holder or "tree_clean_at_run" not in holder:
        return None, "no head_at_run / tree_clean_at_run in the result file"
    return holder, ""


def tail(s: str, n: int = 160) -> str:
    s = " ".join(s.split())
    return s if len(s) <= n else "..." + s[-n:]


def remove_tree(p: Path) -> None:
    def on_error(func, path, _exc):   # git's object files are read-only on Windows
        os.chmod(path, stat.S_IWRITE)
        func(path)
    if sys.version_info >= (3, 12):
        shutil.rmtree(p, onexc=on_error)
    else:
        shutil.rmtree(p, onerror=on_error)


def run_checks(exe: Path, repo_root: Path, tmp: Path) -> None:
    je = repo_root / "tools" / "joint_estimator"
    corpus = repo_root / "tools" / "corpus"
    env = child_env(tmp)

    ne = load_json(je / "note_events" / "note_events.json")
    dp = load_json(je / "decode_parity_ref.json")
    ps = load_json(je / "posterior_slice_ref.json")
    stem = pick_stem(je, corpus, ne, dp, ps)
    print(f"piece: {stem} ({len(ne['pieces'][stem]['notes'])} notes); scratch folder {tmp}", flush=True)

    # the one-commit scratch repository
    repo = tmp / "repo"
    art = make_inputs(repo, je, corpus, stem, ne, dp, ps)
    git(env, repo, "init", "-q")
    git(env, repo, "add", "--", ".")
    git(env, repo, "-c", "user.name=reference-writers-test", "-c", "user.email=test@example.invalid",
        "commit", "-q", "-m", "scratch: inputs and existing result files")
    head = git(env, repo, "rev-parse", "HEAD").stdout.strip()
    tracked = set(git(env, repo, "ls-files").stdout.split())
    if not all(f"joint_estimator/{fname}" in tracked for fname, _ in OPTIONS.values()):
        raise RuntimeError("the scratch repository does not track the five result files")

    # the copy outside any repository
    norepo = tmp / "norepo"
    art_out = make_inputs(norepo, je, corpus, stem, ne, dp, ps)
    if git(env, art_out, "rev-parse", "--is-inside-work-tree", check_rc=False).returncode == 0:
        raise RuntimeError(f"{art_out} is inside a git repository despite GIT_CEILING_DIRECTORIES")

    # 1. refusal without --update-reference (inputs present; the existing result file is tracked)
    for opt, (fname, _) in OPTIONS.items():
        f = art / fname
        r = run_exe(exe, env, opt, str(art))
        check(r.returncode != 0 and f"REFUSED: {opt}" in r.stderr and f.read_bytes() == SENTINEL,
              f"{opt} without --update-reference: refused (exit {r.returncode}), {fname} byte-identical"
              + ("" if f"REFUSED: {opt}" in r.stderr else f"; stderr: {tail(r.stderr)!r}"))

    # 2. inside the repository: --update-reference writes and stamps the repository's HEAD, tree clean
    for opt, (fname, where) in OPTIONS.items():
        f = art / fname
        r = run_exe(exe, env, opt, str(art), "--update-reference")
        holder, why = read_stamp(f, where)
        ok = ("REFUSED" not in r.stderr and holder is not None
              and holder["head_at_run"] == head and holder["tree_clean_at_run"] is True)
        detail = why or f"head_at_run={holder['head_at_run']}, tree_clean_at_run={holder['tree_clean_at_run']}"
        check(ok, f"{opt} with --update-reference in a one-commit repository (exit {r.returncode}): "
                  f"{fname} rewritten, head_at_run == {head[:12]}, tree_clean_at_run true [{detail}]"
                  + ("" if ok else f"; stderr: {tail(r.stderr)!r}"))
        git(env, repo, "checkout", "-q", "--", f"joint_estimator/{fname}")

    # ... and with a tracked file modified, tree_clean_at_run is false (once, on the cheapest option)
    opt = "--joint-spelling-parity"
    fname, where = OPTIONS[opt]
    (repo / "README.txt").write_text("modified\n", encoding="utf-8")
    r = run_exe(exe, env, opt, str(art), "--update-reference")
    holder, why = read_stamp(art / fname, where)
    ok = holder is not None and holder["head_at_run"] == head and holder["tree_clean_at_run"] is False
    detail = why or f"head_at_run={holder['head_at_run']}, tree_clean_at_run={holder['tree_clean_at_run']}"
    check(ok, f"{opt} with a tracked file modified (exit {r.returncode}): head_at_run == {head[:12]}, "
              f"tree_clean_at_run false [{detail}]")
    git(env, repo, "checkout", "-q", "--", "README.txt", f"joint_estimator/{fname}")

    # 3. outside any repository: both stamps null
    for opt, (fname, where) in OPTIONS.items():
        f = art_out / fname
        r = run_exe(exe, env, opt, str(art_out), "--update-reference")
        holder, why = read_stamp(f, where)
        ok = (holder is not None and holder["head_at_run"] is None and holder["tree_clean_at_run"] is None)
        detail = why or f"head_at_run={holder['head_at_run']}, tree_clean_at_run={holder['tree_clean_at_run']}"
        check(ok, f"{opt} with --update-reference outside a repository (exit {r.returncode}): {fname} "
                  f"rewritten, head_at_run and tree_clean_at_run null [{detail}]"
                  + ("" if ok else f"; stderr: {tail(r.stderr)!r}"))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--batch-analyze", required=True, help="the built batch_analyze executable")
    ap.add_argument("--repo-root", required=True, help="the repository (read only)")
    a = ap.parse_args()
    exe = Path(a.batch_analyze).resolve()
    repo_root = Path(a.repo_root).resolve()
    if not exe.is_file():
        print(f"no batch_analyze at {exe}")
        return 2

    tmp = Path(tempfile.mkdtemp(prefix="ba_reference_writers_")).resolve()
    try:
        if tmp == repo_root or repo_root in tmp.parents:
            print(f"the temporary folder {tmp} is inside {repo_root}; set TMP/TEMP elsewhere")
            return 2
        try:
            run_checks(exe, repo_root, tmp)
        except (OSError, KeyError, RuntimeError, json.JSONDecodeError) as e:
            print(f"setup failed: {e}")
            return 2
    finally:
        remove_tree(tmp)

    print("batch_analyze reference writers: " + ("PASS" if fails == 0 else f"FAIL ({fails})"))
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
