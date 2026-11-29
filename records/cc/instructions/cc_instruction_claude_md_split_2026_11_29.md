# Claude Code dispatch — the `CLAUDE.md` split of 2026-11-29

> **What this is.** The one Claude Code run of the `CLAUDE.md` split (ruling 4 of 2026-11-27). It moves 29 passages
> (histories and reasons) word for word from `CLAUDE.md` into `CLAUDE_ARCHIVE.md`, leaves a dated pointer at each place,
> and adds two short texts that say a rule's defense may now stand there and when that file is read. The rulings it
> carries out: ruling 4 of 2026-11-27 (as `records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_sixty.md`
> §0 item 4 carries it); Rulings 1 ("1a") and 2 ("2a") of
> `records/cowork/rulings/cowork_rulings_2026_11_29_claude_md_split_sitting.md`; Ruling 1 of
> `records/cowork/rulings/cowork_rulings_2026_11_29_split_speed_sitting.md`. The passages and their exact ends are those
> of `ratification_surfaces/cowork_claude_md_split_classification_2026_11_29.md`, checked in
> `ratification_surfaces/cowork_claude_md_split_check_2026_11_29.md` (with M3-3's end corrected there, §3 item 1).
>
> **Documentation and working procedure only. No algorithm is defined, decided or changed.** No code under `src/` is
> touched, nothing is built, no test or measurement is run, and no register identity is allocated.
>
> Written by the Cowork sitting booted on `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_six.md`.
> A different Cowork sitting checks this dispatch and is the only one that tells the user to hand it to you.

## Rules for this whole run

1. **Bash rules** (`CLAUDE.md`, VS Code extension section): end every command that may return non-zero with
   `; echo "exit:$?"`. Send any output that may be long to a file under `/tmp/` and read its head.
2. **Do exactly the steps below, in order.** Do not edit, create, move or delete any file the steps do not name. Do not
   run any other generator, guard or check script. In particular, do **not** run `tools/audit/gen_governing_surface_split.py`:
   it reconciles the 2026-08-17 split, and this run's own check is the script in Step 3.
3. **STOP means:** stop the run at once, make no commit and no push (or no further commit and push, if Step 2's commit
   is already made), and report the exact command, its exact output, and the step number. Do not try to repair anything.
4. Use `python -I` for every Python command (Windows). Run every command from the repository root `C:\s\MS`.

## Step 0 — the reads before work

1. You have read this file as your first tool call, alone. Now read `STATUS.md` and `DECISIONS.md`, and the gating
   answer `tools/audit/nongating_apparatus_rows.json` → `★_the_live_gating_answer` → `gating_ids` (the session-start
   reads `CLAUDE.md` mandates). The Cowork side found them at these sizes in bytes: `STATUS.md` 12,041;
   `DECISIONS.md` 120,603; `tools/audit/nongating_apparatus_rows.json` 178,066. If a size differs, say so in your
   report; it is not a STOP.
2. Read `DEFECT_TYPES.md` whole. You will use it in the self-check in Step 6.

## Step 1 — preconditions

Run each command and compare its output with the expected output. Any difference is a STOP.

1. `git rev-parse HEAD; echo "exit:$?"` → `d7b7756b66b6faaa063e503c84adab246610daef`
2. `git rev-parse origin/master; echo "exit:$?"` → `d7b7756b66b6faaa063e503c84adab246610daef`
3. `git status --porcelain -- CLAUDE.md CLAUDE_ARCHIVE.md tools/audit/claude_md_split_2026_11_29.json; echo "exit:$?"`
   → prints nothing but `exit:0` (neither file is modified, and the report file does not exist).
4. `git status --porcelain --untracked-files=all -- records/cowork/handoff records/cowork/rulings ratification_surfaces records/cc/instructions/cc_instruction_claude_md_split_2026_11_29.md tools/audit/gen_claude_md_split_2026_11_29.py > /tmp/split_status.txt 2>&1; echo "exit:$?"`,
   then read `/tmp/split_status.txt`. It must list **exactly** the 33 paths of Step 2's list, each with `?? ` in front, and
   nothing else (no `M`, no other `??`). Any extra line or any missing path is a STOP.
5. Verify the script is the one the Cowork side tested:
   `python -I -c "import hashlib;print(hashlib.sha256(open('tools/audit/gen_claude_md_split_2026_11_29.py','rb').read()).hexdigest())"; echo "exit:$?"`
   → `1570af6903bafac52992d2180dda544a446c3695f1b4441d1446888d468013f3`

## Step 2 — first commit: land the writing-side files (the P-4 clause)

These files were written by Cowork sittings and are untracked. Add exactly these 33 paths, by name, and nothing else:

```
git add -- \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_ninety_four.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_ninety_five.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_ninety_six.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_ninety_seven.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_ninety_seven_log.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_ninety_eight.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_ninety_eight_log.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_ninety_nine.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_two_hundred_and_ninety_nine_log.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_log.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_one.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_one_log.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_two.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_two_log.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_three.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_three_log.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_four.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_four_log.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_five.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_five_log.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_six.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_six_log.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_seven.md \
 records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_seven_log.md \
 records/cowork/handoff/cowork_rules_and_plan_in_force.md \
 records/cowork/rulings/cowork_rulings_2026_11_29_claude_md_split_sitting.md \
 records/cowork/rulings/cowork_rulings_2026_11_29_split_speed_sitting.md \
 ratification_surfaces/cowork_claude_md_split_surface_2026_11_29.md \
 ratification_surfaces/cowork_claude_md_split_classification_2026_11_29.md \
 ratification_surfaces/cowork_claude_md_split_check_2026_11_29.md \
 records/cc/instructions/cc_instruction_claude_md_split_2026_11_29.md \
 tools/audit/gen_claude_md_split_2026_11_29.py; echo "exit:$?"
```

Then `git diff --cached --name-only > /tmp/split_c1.txt; echo "exit:$?"` and read it: exactly those 33 paths, else STOP.
Commit with this message (plus your attribution lines):

```
Land the writing-side records of the CLAUDE.md split (P-4 clause)

Handoff entries 1294-1307 and their logs, the standing file, the two 2026-11-29 split ruling records,
the split's decision surface, classification and check, this dispatch and its script.
Documentation only; no algorithm is defined, decided or changed.
```

## Step 3 — the split itself

1. **Dry run.** `python -I tools/audit/gen_claude_md_split_2026_11_29.py --check; echo "exit:$?"`. Expected, exactly:
   ```
   all checks pass: 29 passages; moved 14384 characters; pointers 4547; added 1247; CLAUDE.md 169182 -> 160592 characters
   new CLAUDE.md blob 14d07eb47acd1b9c194d8459f30a7bf7fa10d7bf ; new CLAUDE_ARCHIVE.md blob db6fb47c2d32b4556cb518c5b92972e351a5c06f
   --check: nothing written
   exit:0
   ```
   Anything else, including any line starting `STOP:`, is a STOP. (The script refuses unless both files are the blobs of
   `d7b7756b66`; finds each passage's opening run exactly once and its closing run after it; requires each passage on the
   lines the classification gives, in order, without overlap; and checks both ways that the archive gains exactly the
   removed texts and that the new `CLAUDE.md`, with each pointer replaced by its moved text and the two added texts
   removed, equals the old one byte for byte. Its docstring says the same.)
2. **Apply.** `python -I tools/audit/gen_claude_md_split_2026_11_29.py --apply; echo "exit:$?"`. Expected: the same
   first two lines as in 1, then
   `--apply: written, read back, and checked again both ways; report at tools/audit/claude_md_split_2026_11_29.json`
   and `exit:0`. Anything else is a STOP.
3. **Confirm at git's own objects.** `git hash-object CLAUDE.md CLAUDE_ARCHIVE.md; echo "exit:$?"` → the two new blob
   hashes of 1, in that order. A difference is a STOP.
4. `git status --porcelain > /tmp/split_status2.txt 2>&1; echo "exit:$?"` and read the lines that name `CLAUDE.md`,
   `CLAUDE_ARCHIVE.md` or `tools/audit/claude_md_split_2026_11_29.json`: exactly ` M CLAUDE.md`, ` M CLAUDE_ARCHIVE.md`
   and `?? tools/audit/claude_md_split_2026_11_29.json`. Then
   `git diff --stat -- CLAUDE.md CLAUDE_ARCHIVE.md; echo "exit:$?"`: only those two files.

## Step 4 — read every passage that moved (2026-08-17 Ruling 1: the executing dispatch reads every span it moves)

Read the section appended at the end of `CLAUDE_ARCHIVE.md` (from the heading
`## The split of 2026-11-29 — histories and reasons moved out of the six session-start sections` to the end of the
file), all 29 passages. For each, then read the place in the new `CLAUDE.md` where its pointer
`*(★ ARCHIVED 2026-11-29 → \`CLAUDE_ARCHIVE.md\`, <id> — …)*` stands, with the sentence before and after it, and the two
added texts (search for `★ AND FOR A RULE OF THIS FILE, ITS DEFENSE MAY STAND` and `★ AND ONE CONDITIONAL READ OF
ANOTHER FILE`).

**Report, do not act:** if any moved passage contains something a session must act on (a rule, a scope statement, a
caveat a session acts on, or what a rule is FOR), name the passage and quote the words, and **STOP before Step 5**. This
is the one judgment this run asks of you. Do not reword, restore or re-cut anything. The fix, if one is owed, is the
Cowork side's.

## Step 5 — second commit, and push

1. `git add -- CLAUDE.md CLAUDE_ARCHIVE.md tools/audit/claude_md_split_2026_11_29.json; echo "exit:$?"`, then
   `git diff --cached --name-only; echo "exit:$?"` → exactly those three paths, else STOP.
2. Commit with this message (plus your attribution lines):
   ```
   Split CLAUDE.md: move 29 histories and reasons word for word to CLAUDE_ARCHIVE.md

   Ruling 4 of 2026-11-27, as ruled 2026-11-29 ("1a", "2a"; the split-speed ruling). Each passage
   is replaced by a dated pointer; the 2026-08-01 defense convention gains a sentence that a rule's
   defense may stand in CLAUDE_ARCHIVE.md behind a pointer; the session-start read block gains the
   conditional read of CLAUDE_ARCHIVE.md. Checked both ways by
   tools/audit/gen_claude_md_split_2026_11_29.py (report: tools/audit/claude_md_split_2026_11_29.json).
   Documentation only; no algorithm is defined, decided or changed. One revertible commit.
   ```
3. Push both commits to the central repository: `git push origin master; echo "exit:$?"`. Then
   `git rev-parse HEAD origin/master; echo "exit:$?"` → the same hash twice. A failed push is a STOP (report it; do not
   force).

## Step 6 — self-check and report

1. **Self-check** (`CLAUDE.md`, the self-check after every coding exercise): run
   `git show --stat HEAD~1 > /tmp/split_show1.txt; git show --stat HEAD > /tmp/split_show2.txt; echo "exit:$?"` and read
   both. Then read the diff of `CLAUDE.md` in the second commit (`git show HEAD -- CLAUDE.md > /tmp/split_diff.txt;
   echo "exit:$?"`, read it in parts). Check it against the guiding principles, the conventions and the problem types in
   `DEFECT_TYPES.md`. Report anything you find. Do not fix it.
2. **Report**, in this order: the two commit hashes; the pushed hash; the outputs of Step 1 items 1, 2 and 5, Step 3
   items 1 to 3, and Step 5 item 3; the Step 0 sizes, with any that differed; your Step 4 finding (either "nothing a
   session must act on moved" or the passages and words); your self-check finding.
3. Then stop. Do not start any other work. The Cowork sitting that is open verifies the commits at the objects.
