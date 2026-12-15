# The tool fixes of the pre-audit Claude Code run: each change exactly, tested, for the dispatch to carry

> Cowork, 2026-12-15, the session started 20:44 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, at `refs/heads/master` = `8f4c24d687…`. **What this file is:** the first portion of the pre-audit
> run's dispatch (the standing file §4 item 3), written as a record of its own so that the dispatch, written by a later
> sitting, carries these changes as they stand here. It holds the tool fixes the placement list
> (`records/cowork/edit_lists/placement_list_owed_and_report_findings_2026_12_15.md` §1 and §3) puts in that run:
> Owed item 14 (A) and (B), Owed item 17 (A) and (B), and the five words' record's finding 2. **Algorithm: none.** Every
> change is to a tool of the working method; no statement of the analysis and no measured value of it changes.
> **Not checked by another sitting yet**; the dispatch's checker checks it with the dispatch.
> **Labels.** [checked] read or run at the object by this session; [relayed] taken from a record not re-read at its
> source; [reading] this session's inference.

## 1. The objects

The blobs below were read on the user's computer [checked: `git rev-parse HEAD:<path>` and `git hash-object <path>`,
equal for each tracked file; the counting script is not in git]. Each expected blob is that of this session's container
copy after the change, all three with line feeds only [checked: no carriage return in any of them].

| File | Blob now | Blob after the change | Change |
|---|---|---|---|
| `tools/audit/upstream_push_disabled_check.py` | `fde352d6afc12ae1d5e01321086692ae9ae48138` | `33ac32ceb6c7e0925b74e1dbd5273b67adafc407` | §2 |
| `tools/audit/gen_retirement_caller_check.py` | `84c12ab4aeb6b48af587020733a215d766a24714` | `38ea9f63fec8b95ebe8fdb04d2f324ec0d6145dd` | §3 |
| `records/cowork/reserved_words/remaining_words_count.py` (untracked) | `9464b19289c9de45eadd42b23b4885d0cd333479` | `d083f570b9a9bd63ea109163292ddaa19100cc4f` | §4 |
| `tools/audit/size_cap_check.py` | `34187c664efb528afc4f4794543c814a08f5c18b` | unchanged | §2 (B) |

The counting script is landed as it stands first (it is listed under *Not yet committed*, and the counts file and the
third gathered list cite results it gave at its present blob), and changed afterwards in a commit of its own, so that
the script that gave those counts stays in git (#12).

## 2. Owed item 14: `upstream_push_disabled_check.py`

**(A) The fix.** Git reads an entry written on a section's header line, after the closing bracket, as an entry of that
section; the check skipped the remainder of such a line (its lines 112 to 120), so `x_same_line_mixed` of the redesign-close
report (`records/cc/reports/cc_report_redesign_close_2026_12_09.md` §7, finding 1) passed while git would also push to
the real address [checked: the report, and the test below]. The check now reads the remainder of a header line as an entry
of that section. Two replacements, each found once:

The code, in `main`, the branch for a header line. Current text:

~~~
            if current == ("remote", REMOTE):
                found_section = True
            continue
~~~

New text:

~~~
            if current == ("remote", REMOTE):
                found_section = True
            # Git reads an entry written after the header's closing bracket as an entry of that section.
            s = s[HEADER.match(s).end():].strip()
            if not s or s[0] in ";#":
                continue
~~~

(`HEADER.match(s)` is not `None` here, since `section_name(s)` returned a section on the line above from the same
match.)

The docstring, under *WHAT IT CHECKS*, which also carries (B). Current text:

~~~
the remote named `upstream`, written either `[remote "upstream"]` or `[remote.upstream]`.  It
passes only when that section exists, holds at least one `pushurl` entry (the key is matched
without regard to letter case, as git matches it), and every `pushurl` value is exactly
`disabled` once surrounding quotes and a trailing comment are removed.  Git pushes to every
`pushurl` a remote carries, so one real address among several fails the check.
~~~

New text:

~~~
the remote named `upstream`, written either `[remote "upstream"]` or `[remote.upstream]`.  It
passes only when that section exists, holds at least one `pushurl` entry (the lookup key is
matched without regard to letter case, as git matches it), and every `pushurl` value is exactly
`disabled` once surrounding quotes and a trailing comment are removed.  Git pushes to every
`pushurl` a remote carries, so one real address among several fails the check.  An entry written
on a section's header line, after its closing bracket, is read as an entry of that section, as
git reads it.
~~~

**(B) The words.** Bare *key* for a configuration entry's name becomes *lookup key*, a qualified form that
`docs/rules/conventions.md` names (its lines 63 to 64) [checked at the git object]. In `size_cap_check.py` the docstring's only
*root* is the option name itself, `--root <folder>` (line 25); lines 26 to 28 say *folder* [checked: the file read
whole]. The option name is a code identifier, carried to OI-229 by the placement list, so the docstring keeps the name
it documents and **`size_cap_check.py` is not changed** [reading: the placement's *"the two docstrings"* reaches no
other bare *root* there].

**How the fix is established (#19)** [checked: run in this session's container, Python 3.13, git 2.43]. The test
script below writes 13 configuration copies: the seven of the redesign-close dispatch, byte for byte (its
`make_cap_tests.py`, read at the git object of `HEAD`), the report's two, and four further forms. On each it runs the
check and `git config --file <copy> --get-all remote.upstream.pushurl`, and calls the two routes in agreement when the
check exits 0 exactly where git prints one or more values, every one of them `disabled` (the redesign-close dispatch's
own rule). Result: **the current check disagrees with git on 3 of the 13** (`x_same_line_mixed` and
`y_same_line_no_space` pass while git would push to the MuseScore address; `y_same_line_disabled` fails while git
pushes nowhere else); **the fixed check agrees on all 13**. On the repository's own `.git/config`, the current check and
the fixed one, patched in memory on the user's computer (blob `33ac32ce…` recomputed there), both print
`['disabled']` and exit 0, and git prints `disabled` [checked]. Bound: the git that answered was 2.43 here and 2.34 in
the user's device shell, not the computer's own; the run's own test, on the computer, settles it there.

~~~python
import os, subprocess, sys
# python test_upstream.py <check script> <empty folder>: writes the configuration copies, runs the check and git on each,
# and prints one row per copy: name, the check's exit, git's printed values and exit, and whether the two routes agree.
check, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
head = b'[core]\n\tbare = false\n[remote "origin"]\n\turl = https://github.com/slimvince/MuseScore\n'
up = b'[remote "upstream"]\n\turl = https://github.com/musescore/MuseScore.git\n\tfetch = +refs/heads/*:refs/remotes/upstream/*\n'
real = b"https://github.com/musescore/MuseScore.git"
configs = {
    # The seven of the redesign-close dispatch (commit HEAD: its make_cap_tests.py), byte for byte.
    "u_disabled": head + up + b"\tpushurl = disabled\n",
    "u_no_pushurl": head + up,
    "u_real_pushurl": head + up + b"\tpushurl = https://github.com/musescore/MuseScore.git\n",
    "u_no_section": head,
    "u_two_pushurls": head + up + b"\tpushurl = disabled\n\tpushurl = https://github.com/musescore/MuseScore.git\n",
    "u_case_quotes_comment": head + up + b'\tpushUrl = "disabled" ; set by hand\n',
    "u_old_form": head + b"[remote.upstream]\n\turl = https://github.com/musescore/MuseScore.git\n\tpushurl = disabled\n",
    # The two of the redesign-close report, section 7, finding 1.
    "x_same_line": head + b'[remote "upstream"] pushurl = ' + real + b"\n\turl = " + real + b"\n",
    "x_same_line_mixed": head + b'[remote "upstream"] pushurl = ' + real + b"\n\turl = " + real + b"\n\tpushurl = disabled\n",
    # Further forms, beyond the report's two.
    "y_same_line_disabled": head + b'[remote "upstream"] pushurl = disabled\n\turl = ' + real + b"\n",
    "y_same_line_no_space": head + b'[remote "upstream"]pushurl=' + real + b"\n\tpushurl = disabled\n",
    "y_same_line_comment": head + b'[remote "upstream"] # a remark\n\turl = ' + real + b"\n\tpushurl = disabled\n",
    "y_other_section_same_line": head + b'[remote "other"] pushurl = ' + real + b"\n" + up + b"\tpushurl = disabled\n",
}
bad = 0
for name, data in configs.items():
    p = os.path.join(out, name + ".config")
    open(p, "wb").write(data)
    c = subprocess.run([sys.executable, check, "--config", p], capture_output=True, text=True)
    g = subprocess.run(["git", "config", "--file", p, "--get-all", "remote.upstream.pushurl"], capture_output=True, text=True)
    vals = g.stdout.splitlines()
    git_disabled = g.returncode == 0 and len(vals) > 0 and all(v == "disabled" for v in vals)
    agree = (c.returncode == 0) == git_disabled
    bad += not agree
    print(f"{name}\tcheck exit {c.returncode}\tgit {vals} exit {g.returncode}\t{'agree' if agree else 'DISAGREE'}")
print(f"copies {len(configs)} disagreements {bad}")
~~~

Its blob, with one line feed after its last line: `78dc4cf12d5d505060a9cd792430a19245f74d8c` [checked]. Expected on the fixed check:
last line `copies 13 disagreements 0`, exit 0.

## 3. Owed item 17: `gen_retirement_caller_check.py --check`

**The cause, established** [checked: on the user's computer, read only]. The committed artifact
`tools/audit/retirement_caller_check.json` (blob `d70d2ab4b6…`) was measured at commit `b6134f41ff…`; `--check`
re-derives at that commit. The population is read live from `tools/audit/artifact_inventory.json` (blob `01ed901c49…`),
re-derived at commit `3666695665…` (its `derived_at_commit`; which of the two commits is the later was not checked). Today's population holds 487 members in 9 candidacies, and **43 of them have
no base name in the tracked tree at `b6134f41ff…`** (41 reports of the class *reports-from-the-coding-side*, and
`EMPIRICAL_FINDINGS_LEDGER.md` and `PHASE_CONSTRAINTS_AND_STOP_RULES.md` of the class of stray files at the repository's top level). `build`
looks each member's base name up in `base_counts` (its line 1187), counted from that tree, so the first of them it
meets, `cc_report_amendment_landing.md`, raises the `KeyError` the reports name. Finding (B) follows from (A) [reading]:
the error output that differs between guard runs is the traceback, whose paths carry the drive letter [relayed: the
landing report of 2026-12-14 §6].

**The fix.** The tool's own STOP, raised as soon as the tracked tree at the measured commit is read and before the
parsing of every tracked Python source, naming every member it cannot measure there. Two replacements, each found once:

The code, in `build`. Current text:

~~~
    tracked = set(tree_paths(commit))
    facts = parse_python_sources(commit, sorted(tracked))
~~~

New text:

~~~
    tracked = set(tree_paths(commit))
    # A member of the live population whose base name the tracked tree at the measured commit does
    # not carry cannot be measured there; it is a STOP, never a KeyError further down.
    tracked_bases = {posixpath.basename(p) for p in tracked}
    absent = sorted(p for p in every_member if posixpath.basename(p) not in tracked_bases)
    if absent:
        raise Stop(f"{len(absent)} member(s) of the live population have no base name in the tracked "
                   f"tree at {commit}, so they cannot be measured there; measure again with --at at a "
                   "commit that carries them:\n  " + "\n  ".join(absent))
    facts = parse_python_sources(commit, sorted(tracked))
~~~

The docstring, its list *THE STOPS*. Current text:

~~~
  * a flagged class the committed inventory does not carry STOPS the tool;
~~~

New text:

~~~
  * a flagged class the committed inventory does not carry STOPS the tool;
  * a member of the live population whose base name the tracked tree at the measured commit does
    not carry STOPS it — it cannot be measured at that commit, and is named rather than met as a
    `KeyError`;
~~~

**How the fix is established** [checked: on the user's computer, the tool patched in memory from its file on disk
with the two replacements, blob `38ea9f63…` recomputed there, nothing written to the repository; run twice with
`--check`]: both runs exit 2; stdout is `STOP: 43 member(s) …` followed by the 43 names, one per line (1,853 bytes
together with the one line the test harness printed first); stderr is empty; the two runs are byte for byte equal.
Bound: the device shell's Python in a Linux VM, not the computer's own; the guard runner's run on the computer settles
it there.

**What the fix does not do.** `--check` still fails, now as a STOP (exit 2) instead of a traceback (exit 1). It cannot
pass until the artifact is measured again with `--at` at a commit that carries the 43 members, which writes the
retirement verdicts anew: a recorded value, not a tool fix, and nothing in the placement list orders it. **Placed by
this record** (R-4's form): **carried to the audit**, since what the retirement candidacies' verdicts become is a
statement the audit reads against the tree [reading]. How the guard runner records the changed exit code and output,
and the prediction of that run in the guard state, are the dispatch's.

## 4. The five words' record, finding 2: `QUALIFIERS` in `remaining_words_count.py`

**The ruling it rests on:** the non-musical uses of *register* are written *the decisions register* and *the citation
register* (the rulings log, 2026-12-15, 19:54) [checked: the entry's heading]. The record's finding 2 made the change
conditional on that approval (`records/cowork/reserved_words/five_words_sort_2026_12_15.md` lines 200 to 204) [checked].

**The fix**, one line, its line 88. Current text:

~~~
    "register": {"open-items"},
~~~

New text:

~~~
    "register": {"open-items", "decisions", "citation"},
~~~

**How it is established** [checked: in this session's container, the script's `classify` run on six phrases]:
*the decisions register* and *the citation register* change from `bare` to `qualified`; *the open-items register* stays
`qualified`; *a high register in the soprano* and *every register of the voice* stay `bare`; *the decisions-register
file* stays `joined`. `records/cowork/edit_lists/added_text_check.py` imports the same list [relayed: the five words'
record, finding 2], so after the change its three prints of *the decisions register* on the third list's added text
(that list's §1 item 8) no longer appear [reading: not run]. Whether the dispatch re-runs the count or the check after
the change is the dispatch's.

## 5. For the dispatch writer

- The three changes are made in one commit of their own, after the counting script has landed as it stands (§1), each
  file's blob checked before and after against §1's table.
- Item 14 (A)'s establishment is the test script of §2, run on the computer against the fixed check: 13 copies, 0
  disagreements.
- Item 17's changed run in the guard (exit 1 → exit 2, traceback → STOP text) is the dispatch's to predict; so is
  whether `upstream_push_disabled_check.py` and the counting script are read by any guard tool [not checked].
