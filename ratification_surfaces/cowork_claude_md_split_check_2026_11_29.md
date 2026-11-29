# The `CLAUDE.md` split — the check of what MOVES, and how the moves are to be carried (2026-11-29)

> **What this is.** The check of sitting B of the user's ruling of 2026-11-29, 12:16 (Ruling 1 of
> `records/cowork/rulings/cowork_rulings_2026_11_29_split_speed_sitting.md`, whose words govern), written by the Cowork
> sitting booted on `records/cowork/handoff/cowork_handoff_entry_one_thousand_three_hundred_five.md`, which wrote no part
> of the classification (Ruling 2, "2a"). It checks the moving passages of
> `ratification_surfaces/cowork_claude_md_split_classification_2026_11_29.md` as Ruling 1 (3) narrows the check, and
> settles from the record whether the moves go by an edit list or a plain dispatch. **It moves no text and edits no
> tracked document. Documentation and working procedure only; no algorithm is defined, decided or changed.**
>
> **The copies used.** `CLAUDE.md` staged 2026-11-29: 170,510 bytes, modification time 1793606402538, equal to the values
> the classification was made at. The classification file: 76,447 bytes, modification time 1795950981611.
>
> **Labels.** **[checked]** done at the object by this sitting; **[reading]** this sitting's judgment, open to the user.

## 1. How the check was made

For every moving passage, the opening and closing runs the classification gives were searched in the staged `CLAUDE.md`
by a read-only `python3 -I` script in the container, with each run's spaces and line breaks matched as any run of white
space. The script counted each run, cut the passage from its opening to the first match of its closing run after it (or
to the end of the named line, for the three passages closed by line), and printed the passage's first and last lines,
its length, and the text on each side of it. Every passage was then read in full, and searched for wording a session
acts on (*must*, *never*, *do not*, *may not*, *forbid*, *always*, *binds*, *is owed*), and each hit was read in its
sentence [checked]. The doubt lists were skimmed and the STAY rows were not re-checked, as Ruling 1 (3) says.

## 2. The result, per moving passage

"Once" means the run occurs exactly once in the staged copy. "Class" means the class is right under the classification's
§0. "Nothing to act on" means no rule, scope, caveat or purpose a session acts on goes with the passage.

| Passage | Lines | Opening once | Closing once | Class | Nothing to act on |
|---|---|---|---|---|---|
| M1-1 | 35–39 | yes | yes | history: right | yes; the classification's note that the stamp keep "D-172" stands |
| M1-2 | 77–79 | yes | yes | reason: right | yes |
| M1-3 | 106–108 | yes | yes | reason: right | yes |
| M1-4 | 181–183 | yes | yes | reason: right | yes; see §3 item 2 |
| M1-5 | 202–220 | yes | yes | history and reason: right | yes |
| M1-6 | 254–255 | yes | yes | reason: right | yes |
| M2-1 | 338–343 | yes | by line 343 | history: right | yes |
| M2-2 | 345–350 | yes | yes | history: right | yes |
| M2-3 | 400–413 | yes | yes | reason: right | yes; its two *forbids* restate #19 and #10 as the excluded resolution's grounds, and the rule "a lapse is not a resolution" stays before it |
| M2-4 | 437–445 | yes | yes | reason: right | yes; *forbidding* names a declined alternative |
| M3-1 | 516–519 | yes | yes | reason: right | yes; *must* is inside the declined strict reading |
| M3-2 | 520–523 | yes | yes | reason: right | yes |
| M3-3 | 544–553 | yes | **by line 553: wrong, see §3 item 1** | reason and history: right | yes |
| M3-4 | 568–574 | yes | yes | history: right | yes |
| M3-5 | 590–593 | yes | yes | reason: right | yes |
| M3-6 | 631–634 | yes | yes | reason: right | yes |
| M4-1 | 714–720 | yes | by line 720 | history: right | yes |
| M4-2 | 722–727 | yes | yes | reason: right | yes; *must*, *bind* and *never* are inside the ground for declining the demotion, and the staying D4-1 says the read is unchanged |
| M4-3 | 758–765 | yes | yes | history and reason: right | yes |
| M5-1 | 1553–1559 | yes | yes | reason: right | yes |
| M5-2 | 1651–1653 | yes | yes | reason: right | yes |
| M5-3 | 1703–1706 | yes | yes | reason: right | yes |
| M5-4 | 1734–1737 | yes | yes | reason: right | yes |
| M5-5 | 1751–1752 | yes | yes | reason: right | yes |
| M5-6 | 1789–1804 | yes | yes | history: right | yes; *bind* and *is owed* are inside the preserved former text |
| M5-7 | 1832–1834 | yes | yes | reason: right | yes |
| M5-8 | 1847–1848 | yes | yes | reason: right | yes |
| M5-9 | 1893–1894 | yes | yes | reason: right | yes |
| M5-10 | 1982–1983 | yes | yes | reason: right | yes |

**29 moving passages, counted from the list above** [checked]. All 29 opening runs occur once. The 26 closing runs occur
once; the other three passages (M2-1, M3-3, M4-1) are closed by line as the classification says, and M3-3's close by
line is wrong (§3 item 1).

## 3. What the check found

1. **M3-3's end, as written, would move a staying rule.** The classification says M3-3 *"runs to the run `#12.)*` at the
   start of line 553"* and *"is closed by line, not by that run"*. Line 553 continues past that run with
   `**(i) IS APPLIED (user, 2026-08-03, at OI-291):** the`, the opening of D3-4, which stays. Closed at the end of line
   553, the move would take that opening with it. The end meant is the run `#12.)*` on line 553. **The closing run to use
   is `preserved in D-432's provenance, #12.)*`** (its line break matched as white space), **which occurs once** [checked].
   The class is unchanged.
2. **One more place where a staying sentence leans on a moving one**, of the kind the classification's §4.4 names: after
   M1-4 moves, the staying sentence at line 183, `**So BCMH joins the class this principle already names …`, opens with
   "So", whose premise (the laboratory's answer) is in M1-4 [checked at the text around the passage]. As at §4.4, how
   the pointer is worded around it is the dispatch writer's.
3. **The doubt lists, skimmed:** nothing found that should move instead of staying [reading].

## 4. Edit list or plain dispatch — settled from the record: a plain dispatch

Ruling 1 (2) B asks whether `tools/audit/stretch_verify/apply_edit_list.py` *"can carry the moves as an edit list"*,
including its known limits and the tie between its first run and removing `rebuild.py`. The record answers it:

- **The tie.** Ruling 1 of `records/cowork/rulings/cowork_rulings_2026_11_29_rebuild_transition_sitting.md` ("A"):
  `rebuild.py` *"is removed in the first applier run after that establishment, and the README's applier section and its
  `rebuild.py` row are updated in the same commit"* [checked]. The applier is established (standing file §3 item 2). So
  if the split ran the applier, the split's commit would be the first applier run, and would have to remove `rebuild.py`
  and rewrite the README too.
- **The ruled order keeps those apart.** Ruling 2 ("2b") of `records/cowork/rulings/cowork_rulings_2026_11_28_reading_list_sitting.md`
  orders the split as act 3, *"by a Claude Code dispatch of its own"*, and *"the later applier runs"* as act 4 [checked].
  The standing file §6 item 2 places the removal of `rebuild.py` with the standing applier-run instruction and the first
  applier run, after the split [checked].
- **The applier's own limits** [checked at its docstring and code]: it reads every named file and refuses if one is
  missing, so it cannot create the companion file; it replaces one occurrence of a current text with a new text, and
  refuses an edit whose current text overlaps text an earlier edit placed, so the companion could be filled only by one
  edit against a seed file that Claude Code would first have to create by hand; and its checks C1 to C4 test that the
  replacements were placed, not that the text put into the companion is the text taken out of `CLAUDE.md`.
  **★ Correction (2026-11-29, the sitting booted on entry 1306; the wording above is kept):** the companion is not a
  new file. It is `CLAUDE_ARCHIVE.md`, which already exists, as derived in
  `ratification_surfaces/cowork_claude_md_split_surface_2026_11_29.md` §2 item 2 and recorded in §0 of
  `records/cowork/rulings/cowork_rulings_2026_11_29_claude_md_split_sitting.md` [checked at both]. So the words
  "cannot create the companion file" do not apply. The plain-dispatch conclusion below still holds on the first two
  points and on the applier's checks C1 to C4, which do not test that the text moved is the text removed.

**So the moves go by a plain dispatch** [reading on the first two points, which the record states; checked on the
third]. No real choice remains that would go to the user. *Towards the objective:* neither route changes any algorithm.
*Towards the principles:* the plain dispatch keeps #23's declared transition bounded where it was ruled, and keeps #6's
"one path" for the applier's first run. *Meta level:* the act is on the governance apparatus, and the plain route adds no
apparatus.

**For the dispatch writer [reading]:** a plain dispatch loses the applier's exact-once refusal, so the dispatch should
give Claude Code each passage's opening and closing runs as in §2 (with §3 item 1's correction), require each to be
found once before anything is cut, and have the cutting and the writing of the companion done by one short script whose
output is checked: the companion's moved texts, joined, equal the texts removed, character for character; and the new
`CLAUDE.md`, with each pointer replaced by its moved text, equals the old one.

## 5. Untracked writing-side files — what was established, and what was not

The current commit is `d7b7756b66b6faaa063e503c84adab246610daef` on both `refs/heads/master` and
`refs/remotes/origin/master`, its commit object read with `gitobj.py` (hash ok; committed 1795910551, Unix seconds;
root tree `24947111a92a61c39bfed80d3e0d157dbc16f75f`) [checked]. That tree's `ratification_surfaces` tree
(`1297cdb42631ad5e1a6d2d7e49a337ba1ccd42f0`) does **not** hold `cowork_claude_md_split_surface_2026_11_29.md` or
`cowork_claude_md_split_classification_2026_11_29.md`, so both are untracked [checked]. **The handoff and rulings folders
were not compared with their trees** by this sitting; that is owed to the dispatch writer. The `records` tree is
`9e8310a11ac93058d7fc0886bd136c2310ca0197`, its `cowork` tree `d79ef7cd5911026465cc8e352c6a6724a8731610` [checked].

*Provenance: Cowork, 2026-11-29 (Stockholm), the sitting booted on entry 1305. Nothing in this file is ruled.*
