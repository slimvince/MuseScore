# The interface check of the coherence review's group E, sitting 2 (items 12 and 13) — the replay, the tool, and its establishment at the L1-to-L2 boundary

> **STATUS: THE PER-FILE LIST READ WHOLE 2026-12-07; ITS LAST FILE, THE AXIS FILE, READ** by the Cowork sitting
> booted on handoff entry 1569, whose handoff entry is **1570**, model `claude-opus-5-5`: the axis file's list rows 1
> to 216 read against §5's charters, five items written up (§11). **Sitting 2's reading is complete**; its items go to
> sitting 4's closing surface (handoff entry 1570 §3).
> *Former status, kept:* "**STATUS: THE PER-FILE LIST'S L3 FILE, PART 2, READ 2026-12-07** by the Cowork sitting booted
> on handoff entry 1568, whose handoff entry is **1569**, model `claude-opus-5-5`: the L3 file's list rows 169 to 343
> read against §5's charters, four items written up (§10). **The axis file's rows are NOT READ** (handoff entry 1569
> §3)."
> *Former status, kept:* "**STATUS: THE PER-FILE LIST'S L3 FILE, PART 1, READ 2026-12-07** by the Cowork sitting booted
> on handoff entry 1567, whose handoff entry is **1568**, model `claude-opus-5-5`: the L3 file's list rows 1 to 168 read
> against §5's charters, five items written up (§9). **The L3 file's rows 169 to 343 and the axis file's rows are NOT
> READ** (handoff entry 1568 §3)."
> *Former status, kept:* "**STATUS: THE PER-FILE LIST'S L2 FILE READ 2026-12-07** by the Cowork sitting booted on
> handoff entry 1566, whose handoff entry is **1567**, model `claude-opus-5-5`: the L2 file's 107 listed sentences
> read against §5's charters, five items written up (§8). **The L3 and axis files' rows are NOT READ** (handoff entry
> 1567 §3)."
> *Former status, kept:* "**STATUS: THE PER-FILE LIST'S FIRST TWO FILES READ 2026-12-07** by the Cowork sitting booted
> on handoff entry 1565, whose handoff entry is **1566**, model `claude-opus-5-5`: `FRAMEWORK.md` and the L0/L1 file
> read against §5's charters, eight items written up (§7). **The L2, L3 and axis files' rows are NOT READ** (handoff
> entry 1566 §3)."
> *Former status, kept:* "**STATUS: SECOND PORTION, SECOND PART DONE 2026-12-07** by the Cowork sitting booted on
> handoff entry 1564, whose handoff entry is **1565**, model `claude-opus-5-5`: the per-file list written by a second
> tool, checked once by hand on the L0/L1 file, and generated over all five files (§6). **The reading of the listed
> sentences at their sources against `FRAMEWORK.md` §5's charters is NOT DONE** (handoff entry 1565 §3)."
> *Former status, kept:* "**STATUS: SECOND PORTION, FIRST PART DONE 2026-12-07** by the Cowork sitting booted on
> handoff entry 1563, whose handoff entry is **1564**, model `claude-opus-5-5`: the parse at every row, C3 and C4
> checked by hand; the tool amended where the hand check disagreed with it; the full run made and each finding read at
> its source (§5). **The per-file list of statements naming another layer's facts is NOT DONE** (handoff entry 1564
> §3)."
> *Former status, kept:* "**STATUS: FIRST PORTION DONE 2026-12-07** by the Cowork sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_sixty_two.md`, whose handoff entry is
> **1563**, model `claude-opus-5-5`. **The full run, the reading of its findings at their sources, and the per-file
> list of statements naming another layer's facts are NOT DONE** (handoff entry 1563 §3)." Nothing here edits a
> specification, rules anything, or changes the algorithm; it is a measurement of the files as the edit list
> `records/cowork/edit_lists/edit_list_coherence_review_joint_ratification_2026_12_07.md` would leave them.
>
> **Labels.** **[checked]** read or run at the object by this sitting; **[reading]** this sitting's inference.

## 1. The replay [checked]

`reading_pass/tools/replay_edit_list.py` (SHA-256 `7a0645acdba979583f1d65de5d25797888d9486f185b9c97b39cccd52d41f7f9`),
written afresh by this sitting, run with `python3 -I` on container copies of the five specification files staged at
the modification times the edit list's §A records. All 63 edits applied in number order, each current text found
exactly once in its turn. The five start blobs and the five resulting blobs, byte sizes and line-feed counts equal the
edit list's §0 H4, each of the ten figures. The check below is run on those resulting copies.

## 2. The tool [checked]

`reading_pass/tools/interface_check.py` (SHA-256 `e03ffb8248ae8162cd42f6f9ecf9d2543ced6ffe83d6e4c17fd75cada2873c10`),
run with `python3 -I` on `FRAMEWORK.md` as the replay leaves it (blob `1dd0c7626467cca8af441a865be468bea9c3b1a7`). It
reads the live *Consumes* and *Publishes* bullets of §5's charters and never the quotations in the amendment notes
under them, which carry the same bold names; L0's *Given* line; the boundary table; and §3.2 for the end products.
Two inputs are written by hand and stand in the tool, printed in it: **the alias list** (a row's wording mapped to
the bold name a charter publishes; ten entries) and **the consume resolution** (each charter's consume line, quoted
verbatim, which the tool STOPS on if it is no longer in the file, resolved into the layers and facts it reads; the
axis's read of *"the spine's published facts across the boundary row"* is left as a rule, not a list). A name no
alias covers is reported, never guessed. Checks: **C1** every fact in a row is published by the row's source;
**C2** every layer reads only from layers with a row to it; **C3** no fact published by two layers; **C4** every
published fact read by some layer's consume line or named in §3.2; and **GAP**, what a target consumes from a source
that the row does not name (the note of 2026-11-28 under the table says the consume lines govern and the table
summarises them, so a GAP is a gap in the summary, not a breach). The tool's own first line of output, already, is
that the axis's charter carries no *Publishes* line.

**What is established and what is not (#19).** Established at the L1-to-L2 boundary only: the parse of L1's and L2's
published facts, the row's parse and aliases, C1, C2 and GAP, by the hand result in §3 and by the negative test in
§4. **Not established:** C3 and C4, which run only over the whole and have no hand result yet; the parse at every
other row (L0's *Given* line, the L2-to-L3 and L1-to-L3 rows and their aliases, the axis rows). The next sitting
checks these by hand before any finding of theirs carries load [reading]. *(All established since, with the tool amended, §5.3.)*

## 3. The hand result, written before the tool

Written 2026-12-07 by the Cowork sitting booted on handoff entry 1562, BEFORE the interface-check tool was written,
from the replayed copy (blob `1dd0c7626467cca8af441a865be468bea9c3b1a7`). Lines are those of that copy.

### What L1 publishes (its charter, lines 371 to 391; the live bullets only, not the quotations in the notes below them)

Ten facts, each by its bold name: (1) **slices**; (2) **lowest sounding pitch** per slice; (3) **highest sounding
pitch** per slice; (4) **restatement relation**; (5) **spelled intervals** above the lowest sounding pitch per slice;
(6) **per-voice relations** per onset change point and voice; (7) **chordal count**; (8) **metric strength class** per
change point; (9) **notated boundary evidence** per change point; (10) **local cadence cues**.

### What L2 consumes (line 513)

*"everything L0 and L1 publish. Nothing else."* So L2 consumes all ten L1 facts.

### The boundary table's row L1 → L2 (line 707)

What crosses: *"Slices; metric strength; notated boundary evidence; cadence cues"*.

### The checks, by hand

1. **Every fact in the row is published by L1:** yes, all four. *Slices* = (1); *notated boundary evidence* = (9);
   *metric strength* = (8) under the alias *metric strength class*; *cadence cues* = (10) under the alias *local
   cadence cues*. No unmatched fact.
2. **L2 reads from L1 only where a row L1 → L2 exists:** the row exists. (L2 also reads L0; row L0 → L2 exists.)
3. **What L2 consumes from L1 that the row does not name:** six facts — (2) lowest sounding pitch, (3) highest
   sounding pitch, (4) restatement relation, (5) spelled intervals, (6) per-voice relations, (7) chordal count. The
   note of 2026-11-28 under the table says the consume lines govern and the table summarises them, so this is a gap in
   the summary, not a breach. One of the six is stated in the charter as added FOR L2: the note at lines 394 to 407
   gives the ground of the lowest sounding pitch as *"the figure term gets its evidence at every slice"*, and the figure
   is L2's (line 518). So the row's omission of (2) is a staleness in the row [reading: whether L2 reads the other five
   is for the per-file list of L2's statements naming another layer's facts].
4. **Facts the row names that L1 does not publish:** none.
5. **One publisher per fact, at this boundary:** none of L1's ten facts appears in L2's published list (lines 515 to 523:
   segmentation, tonality, chord, chord-tone assignment, elaboration relation, rivals).
6. **The row's "may NOT cross":** *"No decided boundary — L1 decides none. No tonality claim."* L1's charter: *"Decides
   nothing about the music"* (line 392). The cadence cue *"the sounding together of the fourth and seventh degrees of a
   candidate tonality"* names a candidate, not a claim [reading].

Expected tool output at this boundary: row facts all matched (two through aliases); summary gap = the six facts of
check 3; nothing published twice; no row fact unpublished.

## 4. The tool against the hand result, and the negative test [checked]

Run with `--boundary L1>L2`. The tool's output equals the hand result: L1's ten facts as listed there; the row's four
facts all matched, *metric strength* and *cadence cues* through the alias list; no C1 or C2 finding; one GAP, the
same six facts as check 3. Two faults planted in copies, each caught: a fact L1 does not publish (*key profile*)
added to the row gives a C1 finding naming it; the row deleted gives a C2 finding (*"L2 consumes from L1, and the
table has no row L1->L2"*).

## 5. The second portion, first part: the hand checks, the tool amended, the full run and its findings read [checked unless marked]

Done 2026-12-07 by the Cowork sitting booted on handoff entry 1563. The replay was re-run on copies of the five files
staged at §A's modification times: all ten H4 figures reproduced. Both tools staged and their SHA-256 equal §1 and §2.

### 5.1 The parse at every other row, by hand, against the replayed `FRAMEWORK.md` (blob `1dd0c762…`)

Hand result first, then the tool. Lines are those of the replayed copy.

- **L0's *Given* line (lines 342 to 344):** twelve items, as the tool parses them: spelled pitch; duration; voice
  membership; metric position and bar; time signature; key signature; bar lines; repeats; fermatas; ties; pedal marks;
  whether each note sounds and is visible. Agrees.
- **L2's *Publishes* (lines 514 to 523):** six, as the tool parses them (the bold *"including rivals that differ in
  where the boundaries fall…"* is emphasis, excluded by the tool's declared list). Agrees.
- **L3's *Publishes* (lines 578 to 588):** eleven, as the tool parses them. Agrees.
- **Row L0 → L1** (*"The notated record, whole"*): all twelve; L1 reads L0 whole; no finding. Agrees.
- **Row L0 → L2** (*"The key-signature value"*, alias to key signature): L2 reads L0 whole, so a gap in the summary of
  the other eleven. Agrees.
- **Row L2 → L3:** all six L2 facts named (four through aliases, one alias naming two facts); no finding. Agrees.
- **Row L3 → L2** (*"Nothing."*): no fact; L2's consume line names no read from L3. Agrees.
- **Row L1 → L3:** *notated phrase evidence* is not one of L1's ten names (C1); the other three match (one directly, two
  through aliases); L3 reads L1 whole, so seven facts unnamed (GAP). Agrees.
- **Row L0 → L3:** key signature and spelled pitch match through aliases; *slurs and dynamics* are not on L0's *Given*
  line (C1); ten facts unnamed (GAP). **The tool disagreed in form:** its removal of parentheses stopped at the first
  closing one, so *"(L3-S9 (iv))"* left a stray *")"* in the name. Substance unchanged; amended (§5.3).
- **Row L0 → voice-leading axis:** whole; the axis reads L0 whole; no finding. Agrees.
- **Row spine ↔ voice-leading axis:** names no fact; a rule. Agrees.
- **C2 at every layer:** each layer's sources have a row (L3's read of the axis goes through the spine ↔ axis row).
  None. Agrees.

### 5.2 C3 and C4, by hand

- **C3:** the four lists (L0 12, L1 10, L2 6, L3 11; the axis none) share no name. None. Agrees. (C3 compares names;
  the L2 *chord* and the L3 *chord symbol* are different facts by their charters.)
- **C4:** every L0, L1 and L2 fact is read by a later consume line. L3's facts are read by no consume line the tool
  resolves (the axis reads *"the spine's published facts across the boundary row"*, which stands as a rule; see finding
  7). §3.2's live paragraph (lines 224 to 228) names: tonality, chord, chord-tone assignment, rivals, cadence, phrase and
  section grouping, chord symbols, figured bass, harmonic rhythm, modal counts, catalog matches. So four L3 facts are
  unnamed: form-function names, **key areas**, pivot label, chord member of the lowest sounding note. **The tool found
  three: it counted *key areas* as named because *"modal counts per key area"* contains the words.** Amended (§5.3).

### 5.3 The tool amended, and its negative tests

`reading_pass/tools/interface_check.py` amended in place; former SHA-256 `e03ffb82…` (§2); new SHA-256
`47fd81fd0448c46b9f7bcde604fb85e137e48b1e0f69bf8654dec8f0767f3684`. Three changes, named in its docstring:
(1) nested parentheses removed whole; (2) C4 reads §3.2's live paragraph only, stopping at the first amendment note
— the hand-planted test below showed that the former version also read the former wording quoted in the note, so a name
deleted from the live paragraph still counted as named; (3) a name inside a *"per <…>"* qualifier is not an end
product, and a printed NOTE says the axis's rule read is not counted as reading any fact. After the change the full
output equals the hand result of §5.1 and §5.2 at every row; the L1-to-L2 output is unchanged from §4.
Negative tests on planted copies: **C3** — *chord* added to L3's *Publishes* gives *"'chord' published by ['L2', 'L3']"*;
**C4** — *the figured bass* deleted from §3.2's live paragraph gives a C4 finding naming it (the former version missed
it). Both caught. **Now established (#19):** the parse at every row, C1, C2, C3, C4 and GAP, as defined in §2.

### 5.4 The full run's thirteen findings, each read at its source

Classes: **GAP** is a gap in the table's summary, not a breach (the note of 2026-11-28 under the table: *"The consume
lines remain the governing text; the table summarises them"*, line 720). The rest are [reading] as stated. Nothing
here is acted on; the findings go to the per-file list's sitting and then to the closing surface.

1. **GAP, row L0 → L2:** eleven L0 facts unnamed. L2's consume line (line 513) reads everything L0 publishes. Summary
   gap.
2. **GAP, row L1 → L2:** six L1 facts unnamed (§3, check 3). Summary gap; the lowest sounding pitch's omission a
   staleness in the row (entry 1563 §2 item 5).
3. **C1, row L1 → L3: *"Notated phrase evidence"*** names no L1 fact. L1 publishes **notated boundary evidence** (lines
   387 and 388: bar line, fermata, rest, repeat sign, double bar). The L3 file's L3-S9 (i) cites the row by that name
   (its line 423, *"The charter routes "Notated phrase evidence" from L1 to L3"*) and lists under it flags wider than
   L1's charter states — TIME-SIGNATURE-CHANGE, KEY-SIGNATURE-CHANGE, BREATH-MARK, CAESURA, TEMPO-CHANGE, and a
   positioned marks list with section labels and rehearsal letters (its lines 412 to 415) [checked]. [reading] The row
   carries its 2026-11-03 wording under a name L1 does not publish; whether L3-S9 (i)'s wider list is L1's is for the
   per-file list.
4. **GAP, row L1 → L3:** seven L1 facts unnamed; L3 reads L1 whole (line 569). Summary gap.
5. **C1, row L0 → L3: slurs and dynamics** are not on L0's *Given* line (lines 342 to 344). The L0/L1 file's S-7
   supplies them, with breath marks, caesuras and tempo markings (its lines 364 to 369), and says L1 does not read them,
   *"which L0 supplies for other consumers"* (its lines 429 to 431) [checked]. [reading] `FRAMEWORK.md`'s *Given* line
   is narrower than S-7, which is the staleness; the row itself agrees with S-7 and with L3-S9 (iv).
6. **GAP, row L0 → L3:** ten L0 facts unnamed; L3 reads L0 (line 569). Summary gap.
7. **C1, L3's read of the axis's profiles:** L3's consume line (lines 573 to 577) reads *"one fact the axis publishes"*,
   the three per-voice local-change profiles, but the axis's charter (lines 666 to 690) has no *Publishes* line. The
   axis file says the axis publishes them (its banner, lines 24 to 26, Ruling 1 "D" of the melodic-phrase record; its
   line 220) [checked]. The edit list touches no *Publishes* line for the axis [checked by search]. [reading] A gap in
   the charter: what the axis publishes is stated only in the axis file.
8. **C4, L3's form-function names, key areas, pivot label, and chord member of the lowest sounding note:** none is named
   in §3.2's live paragraph, whose last amendment (lines 230 to 240) added modal counts and catalog matches and not
   these four, all four of which L3's charter publishes under rulings of 2026-11-03 and 2026-11-08 (lines 581 to 588).
   Under the rule reading of the axis's consume line the axis reads every L3 fact (the axis file's statement 2 (d),
   its lines 148 and 149, *"from L3, its published facts"*), so C4 in the strict sense turns on that reading; §3.2's
   omission stands either way. [reading] A staleness in §3.2.
9. **NOTE, the axis's charter carries no *Publishes* line** — the ground of finding 7.
10. **NOTE, row spine ↔ axis** names no fact; a rule.
11. **NOTE, L3 reads from the axis only through the spine ↔ axis row** — consistent with that row.

(The tool prints thirteen lines under *FINDINGS*: the four GAPs, three C1s, four C4s and two NOTEs. The axis NOTE of
item 9 is printed before the count.)

**Seen in passing, for the per-file list** [checked at the line, not yet weighed]: the axis file's statement 2 (a)
(its lines 143 and 144) lists *rests* as received from L0, which L0's *Given* line does not name (L1's notated boundary
evidence does); and its 2 (d) names *"the phrase ends"*, not one of L3's bold names.

## 6. The per-file list: the second tool, its hand check, and the list [checked unless marked]

Done 2026-12-07 by the Cowork sitting booted on handoff entry 1564. The replay was re-run on copies of the five files
staged at §A's modification times: all ten H4 figures reproduced. `reading_pass/tools/replay_edit_list.py` and
`reading_pass/tools/interface_check.py` staged, their SHA-256 equal to §1 and §5.3; the interface check's published-fact
lists, re-run, equal §5.1's.

### 6.1 The tool

`reading_pass/tools/per_file_list.py` (SHA-256 `4ed7ab241be699ad9f699a26fb512f4fd9dd846398ad87b4206625adbcd6e713`),
written by this sitting, run with `python3 -I` on the replayed copies. Its rule is declared in its docstring. In short:
each file is cut into sentences; a sentence is listed when it names, as a layer, a layer other than the file's own, by
its label (L0 to L3) or a declared role name (grouping layer; chord layer and tonality layer; second axis, voice-leading
axis, axis; spine); identifiers (OQ-L2-11, L2-S27, L3-12 …), *time axis*, and a label naming a document (*the L2
specification*, *sitting*, *record*, *file*, *surface*, *derivation*) are removed first. In `FRAMEWORK.md`, which
belongs to no one layer, every label counts. For each listed sentence it prints the line range, the enclosing record
(cut as `gen_spec_index.py` cuts them), the layers named, the charter names of those layers found in it (checked present
in `FRAMEWORK.md` §5 at every run, else STOP), the possessive and attribution phrases (*"L2's …"*, *"which L3
publishes"*, *"L1 publishes …"*), a former-wording flag, a §5 flag, and the sentence's opening. **A finding aid only**:
nothing is judged or quoted from it.

**Why the label is the selector** [checked at the L0/L1 file, the hand result below]: a co-occurrence test of a label
with a charter name was tried first and rejected, because it misses a thing named under a name the charter does not
carry (line 103's *"L2's harmonic span"*; the charter's name is *segmentation*), and those are the cases the list exists
to find. Over-inclusion (a sentence naming a layer but no fact of it, such as line 29's list of layer names) is
accepted: the reader discards it.

### 6.2 The hand check, on the L0/L1 file, made before the tool

A container search of the replayed L0/L1 file for lines naming L2, L3 or the axis, each line read in its sentence where
the line alone was cut. By hand, nearly every such sentence names something that layer publishes, decides or reads (the
bass note which L3 publishes and the figure L2 decides, lines 78 and 1257 to 1259; L2's harmonic span, line 103; the
phrase-boundary primitive being L3's, line 109; harmonic rhythm as the charter's L3, line 889; L2's cadence factor
reading L1's cues, line 1284; and the weighing or reading of L1's flags by L2 or L3 throughout); the exceptions were the
layer-name list (line 29), *time axis* (lines 46, 47, 824) and identifiers or record file names (lines 796, 1445, 1456
to 1464, 1498, 1556, 1559, 1566).

**The tool against it:** every hand line that names another layer as a layer lies inside a listed sentence, **except
lines 1648 and 1649** (*"any layer or axis … the charter's spine–axis contract"*), which the first version missed by
requiring *"the axis"*. Amended: the axis and the spine are matched by the bare word after *time axis* is removed; the
re-run lists it (sentence 1647 to 1650). The excluded lines are excluded by the declared rule. Two sentence cuts read by
hand (lines 915 to 916; line 1612) are as the rule declares. **Established (#19), for its use as a finding aid:** the
selection rule's recall on the L0/L1 file, and its implementation as declared. **Not established:** recall on the
other four files, where a layer might be named by a role name not in the declared list; the reading sittings note any
such naming met in passing.

### 6.3 The list

`records/cowork/edit_lists/per_file_list_joint_ratification_2026_12_07.md` (SHA-256
`15bacceb7e2e63141484bf3b7c871778c153087924711aa8b0f760a26c003b02`), generated by the tool over the five replayed
files. It lists 871 sentences: `FRAMEWORK.md` 131 (51 inside §5, the charters and the boundary table themselves);
the L0/L1 file 74; the L2 file 107; the L3 file 343; the axis file 216 (counted by tool over the list). Line numbers
are those of the replayed copies (blobs of §1).

**Not done:** reading the listed sentences at their sources against `FRAMEWORK.md` §5's charters. §5.4 items 3, 5 and
7 and its *Seen in passing* paragraph are inputs to that reading (handoff entry 1565 §3).

## 7. Reading the per-file list: `FRAMEWORK.md` and the L0/L1 file [checked unless marked]

Done 2026-12-07 by the Cowork sitting booted on handoff entry 1565. The five files staged at §A's modification times;
the replay re-run (all ten H4 figures reproduced); `reading_pass/tools/per_file_list.py` staged (SHA-256 equal to
§6.1) and re-run over the replayed copies, its output equal to the list (SHA-256 equal to §6.3). Every listed sentence
of these two files was read at its lines in the replayed copies, against `FRAMEWORK.md` §5's charters, which this
sitting read whole (lines 337 to 738). Line numbers are those of the replayed copies. **Not read in this sitting:** the
list's rows for the L2 file (107), the L3 file (343) and the axis file (216). Nothing here edits a specification,
rules anything, or changes the algorithm; the items go to sitting 4's closing surface.

### 7.1 How the two files' sentences fell

- **`FRAMEWORK.md`, 131 sentences.** §5's live bullets were checked by the interface check (§5); its notes were read
  here. Most sentences outside §5 name a layer's fact under its charter name and consistently, or name a layer and no
  fact of it. **Appendix B (from line 1732), the first-stage draft, is not written up:** its banner (lines 1734 and
  1735) says it is never edited after stage two opened, and its different names for L1's facts (*candidate onsets*,
  *cadence features*, *cadence evidence*, lines 2100, 2131, 2162, 2241) are the draft's own. **The word *axis* in
  `FRAMEWORK.md` also names an annotation axis** (R-1, lines 1276 to 1281; DP-Q, line 1174; row 10, line 1534;
  Appendix B's §S2 item 5, lines 1887 to 1903): those hits name no layer.
- **The L0/L1 file, 74 sentences.** Most name an L2 or L3 fact under its charter name and consistently (the chord's
  bass note which L3 publishes, read off the figure L2 decides, lines 77 to 79 and 1257 to 1259; the harmonic rhythm as
  L3's, line 889; L2's harmonic span, line 103), or say that a weighing or a decision is L2's or L3's.
- **Second and third classes:** the items of §7.2 below, eight in all.

### 7.2 The items written up

1. **Third class — L3 publishes a contradiction, which its charter does not carry.** `FRAMEWORK.md` §6.8 (lines 785 to
   787): *"L3 publishes the contradiction as its own fact and does not act on it."* B5's *Not falsified by* (lines 1212
   to 1216) says the same of *"the later layer"*, and §8.4's heading (line 867) states it as a principle. L3's charter
   *Publishes* line (lines 578 to 588) names no contradiction, and the L3 file carries none (a container search for
   *contradict* in it finds one line, 246, in another sense). [reading] Either the charter's list or the L3 file lacks
   a published fact that §6.8, B5 and §8.4 rest on.
2. **Third class — L0's *Given* line is narrower than what the L0/L1 file's L0 supplies** (§5.4 item 5, confirmed and
   widened). `FRAMEWORK.md`'s *Given* (lines 342 to 344) names spelled pitch, duration, voice membership, metric
   position and bar, time and key signatures, bar lines, repeats, fermatas, ties, pedal marks, and whether each note
   sounds and is visible. The L0/L1 file's L0 also supplies: **rests**, per rest (S-4, line 309); **stem direction**
   (S-3, Ruling 44, lines 280 to 283); **tremolo marks** (S-7, line 364); and the **breath mark, caesura, tempo
   markings, slurs, articulation signs, and dynamic markings and hairpins**, each with its span or position (S-7, lines
   364 to 369). [reading] The parts and staves of S-3 (line 225) may be read as covered by *voice membership*. The
   readers are already allowed: L1 reads S-3 to S-7 except the key signature (S-9, line 415), L3 reads slurs and
   dynamics only if measured to help (row L0 → L3, line 712), and the axis reads the notated record whole (line 713).
   **This also settles the first half of §5.4's *Seen in passing*:** the axis file's *rests* from L0 agree with S-4; the
   gap is the *Given* line's.
3. **Third class — L1's *Publishes* line is narrower than S-50, which says what L1 publishes "exactly".** The L0/L1
   file's S-50 (lines 1453 to 1475) and its §0 (lines 65 to 67) carry, beyond the charter's L1 list (lines 371 to 391):
   **notated boundary evidence of ten kinds, not five** — the charter's five plus time-signature change, key-signature
   change, breath mark, caesura and tempo change (S-39, S-43; Rulings 50 and 73) — each flag with the **scope** it was
   read at (Ruling 48, line 1128); the **positioned marks list** (S-41, line 1179), which takes rehearsal letters and
   section labels; the **junction adjacencies** (S-27); the span's **edges** with a record-edge mark, and events marked
   *entered sounding* and *cut by the span* (S-32); the **PEDAL-HELD** attribute (S-54); the **ornamental attachments
   and ornament attributes** (S-16, S-17); the **silent-notes and annotation carriers** (S-2, S-18); the **defect
   flags** (S-10, S-24, S-25); and with each cue, the **interval content** above the lowest sounding pitch (S-49).
   **This answers §5.4 item 3's open question for L1's side:** the time-signature-change, key-signature-change,
   breath-mark, caesura and tempo-change flags and the positioned marks list that L3-S9 (i) lists are L1's by S-39,
   S-41, S-43 and S-50 [checked at the L0/L1 file; L3-S9 not re-read by this sitting]. The readers are allowed: L2 and
   L3 read everything L1 publishes (lines 513 and 569). [reading] Whether the charter should name every S-50 item or
   only kinds of fact is for the closing surface.
4. **Second class — one L1 fact under three names, and an L3 object under a name nobody carries.** L1's charter name
   is **notated boundary evidence** (line 387). `FRAMEWORK.md` also calls it **notated phrase evidence**, in the L1 → L3
   row (line 711; §5.4 item 3) and in the note *"Why the phrase reading is a decision here …"* (line 647). The L0/L1
   file's §0, quoting Ruling 56 (lines 102 to 109), calls it **notated punctuation evidence**, and names **the
   punctuation span** as *"the grouping layer's unit"* and *"the grouping object"*. L3's charter publishes **phrase and
   section grouping** (lines 580 and 581); `FRAMEWORK.md` carries no *punctuation* at all, and the L3 file carries
   *"punctuation-span"* only in quotations of the old text (its lines 1893 to 2008), listing it among the **old names
   not adopted** (its line 1936; adopted rule at its line 1947).
   *The grouping layer* is read as a layer of the outgoing architecture, as the L3 file's line 632 uses it [reading].
   The L0/L1 wording is a ruling's quotation and cannot be edited as such [reading]; a note beside it naming the
   charter's names is one way to close it.
5. **Second class, with a contradiction — `FRAMEWORK.md` Appendix A.5 item 2** (lines 1640 to 1644): *"phrase structure
   moved off the harmonic spine"*, the first-stage draft having *"put phrase structure in its read-off layer"*. L3, the
   read-off layer on the spine, publishes **phrase and section grouping** (lines 580 and 581) and decides where phrases
   end (lines 647 to 654); the axis section names **the accepted melodic phrase** (line 668). [reading] A.5 is a record
   of stage two's changes, and its *phrase structure* is probably the melodic phrase; as written it contradicts L3's
   charter.
6. **Second class — R-4** (lines 1292 to 1298) names L2's fact **the type of an elaboration**; the charter's name is
   **elaboration relation** (line 519 onward). R-4 also says *"no current layer charter claims it"* and names *"the chord
   layer"* and *"the function layer"*, which are the outgoing architecture's layers, while §5's L2 charter does publish
   it. [reading] R-4 is read as about the outgoing record, but its wording does not say so, and its list was brought in
   line with the L2 charter on 2026-10-14 (lines 1300 to 1303).
7. **Third class — a contract the charter does not carry.** The L0/L1 file's note beside S-53, quoting Ruling 62 (lines
   1647 to 1650), calls the acyclicity rule *"the charter's spine–axis contract in one sentence"*. The spine ↔ axis row
   (line 714) and the axis section (lines 666 to 690) state no acyclicity condition (a container search for *acycl* in
   `FRAMEWORK.md` finds none); the axis file states one (its lines 655 and 751). [reading] The quotation is the ruling's.
8. **Third class, minor — a read L2's consume line does not carry.** The L0/L1 file beside S-45 (lines 1323 to 1325):
   Row 11.8's *"not in the first structure"* *"being L2's choice not to consume it"*. L2 consumes everything L1
   publishes (line 513), and L2-S37 (the L2 file's lines 1615 to 1618) reads the falling-fifth cue once its window is
   established. [reading] The sentence describes the outgoing Row 11.8, not L2 as now specified.

### 7.3 Seen in passing [checked at the line, not yet weighed]

- The L0/L1 file beside S-1 and S-2 (lines 186 to 190, Ruling 57) leaves the declared-mode tag's use as a fitted prior
  *"flagged, not decided"* for L2; the L2 file has since decided the key-signature prior (L2-S17 and its rulings of
  2026-10-05, its lines 700 to 760). A staleness in the note's state [reading].
- The L0/L1 file's line 1275 to 1278 quotes Ruling 42's *"the chord's bass note decided at L3"*, which Ruling 2 of the
  2026-10-08 structural-bass record corrected in §0 and S-44; it is a quotation.
- **For the later sittings:** the tool's role names *chord layer* and *grouping layer* also name the outgoing
  architecture's layers (`FRAMEWORK.md` R-4 and A.4; the L3 file's line 632); hits under them are read with that in
  mind. And three relocations the L0/L1 file makes are checked at the receiving file: S-13's census stance to the axis
  (lines 509 to 513); S-39's phrase-boundary machinery and D-476 to D-485 to L3 (lines 1128 to 1133); OQ-1's remainder
  to L2's surface (lines 1690 to 1698).

**Not done:** the list's rows for the L2, L3 and axis files; §5.4 item 7 and the second half of its *Seen in passing*
are read with the axis file.

## 8. Reading the per-file list: the L2 file [checked unless marked]

Done 2026-12-07 by the Cowork sitting booted on handoff entry 1566. The five files staged at §A's modification times;
the replay re-run (all ten H4 figures reproduced); `reading_pass/tools/replay_edit_list.py`,
`reading_pass/tools/interface_check.py` and `reading_pass/tools/per_file_list.py` staged, their SHA-256 equal to §1,
§5.3 and §6.1; the list tool re-run over the replayed copies, its output equal to the list (SHA-256 equal to §6.3).
Every listed sentence of the L2 file (107) was read at its lines in the replayed copy, against `FRAMEWORK.md` §5's
charters (the L1, L2 and L3 charters, the axis section and the boundary table, lines 367 to 446 and 505 to 728, read in
this sitting). Line numbers are those of the replayed copies. **Not read in this sitting:** the list's rows for the L3
file (343) and the axis file (216). Nothing here edits a specification, rules anything, or changes the algorithm; the
items go to sitting 4's closing surface.

### 8.1 How the file's sentences fell

- Most name an L1 or L3 fact under its charter name and consistently: the boundaries as a subset of L1's change points
  (L2-S7, L2-S11, lines 401 and 541 to 548); the metric strength class and its period (L2-S12, lines 564 to 591); the
  per-voice relations and the chordal count (L2-S24, lines 1039 to 1071); the lowest sounding pitch, with the beside
  entries that record the want met at L1 (L2-S28, lines 1198 to 1238); the silent slice (L2-S44, lines 1934 to 1940);
  L2's own list to L3 (L2-S45, lines 1990 to 2039); L3's cadence reading and phrase grouping (lines 651 to 653, 826,
  1273, 2007). Others name a layer and no fact of it (the input contract's L0 and L1, lines 48 and 75; the rule that L3
  reads L2, line 2178).
- **Role names outside the tool's declared list, met in passing:** *the chord-and-key layer* (lines 735, 1871, 1954,
  1980) names L2 itself, in rulings' words, so it is the file's own layer and not a list hit; *the measurement layer*
  (line 653) names the measurement of the analysis, which the charter lists under *NOT A LAYER* (lines 692 and 698),
  using the same words there (line 699). *"The same axis"* (line 1353) is an
  annotation axis and names no layer.

### 8.2 The items written up

1. **Second class — L1's notated boundary evidence under the name *notated phrase evidence*.** L2-S49's falsifier
   (line 2192, *"Not falsified by: L2 reading L1's notated phrase evidence"*) and an entry beside L2-S49 (lines
   2200 to 2204, Ruling 2 of the 2026-10-07 nothing-from-L3 record, *"stated with the ruling, not ruled"*: *"L1's
   notated phrase evidence enters as L1's flags (L2-S13)"*). L1's charter name is **notated boundary evidence** (line 387), which L2-S13 itself uses (line
   596). The same name defect as §7.2 item 4, at two further sites; the second is quoted from the record [reading].
2. **Third class, confirming §7.2 item 3 from the reader's side — L2 reads L1 items the charter's L1 list does not
   carry.** L2-S13 reads *"the flags with their scope, the positioned marks"* (lines 596 to 599, citing IC S-39, S-41,
   S-50); L2-S46 reads the **junction adjacencies** (lines 2048 to 2053 and 2089 to 2091, citing S-27 and S-42);
   L2-S26 reads a grace note *"through the attachment"* (line 1153), its ruled entry names *"L1's published
   attachment"* (lines 1161 to 1163), and an entry beside it says the grace note's *"pitch, form and host stay
   published by L1"* (lines 1170 to 1172). Each is on the L0/L1 file's S-50 (its lines 1468 to 1474: each flag
   with its scope, the positioned marks list, the junction adjacencies, the ornamental attachments and ornament
   attributes); none is on the charter's L1 list (lines 371 to 391). L2 consumes everything L1 publishes (line 513),
   so the read is allowed; the gap is the charter's, as §7.2 item 3 states, and no new gap is found.
3. **Third class — L1 named as doing what its charter does not.** L2-S1's premise (lines 142 and 143): *"Under L1
   these become one chord plus an elaboration assignment"*. The chord and the elaboration relation are L2's (lines
   518 to 521); L1 *"Decides nothing about the music"* (line 392). The sentence is unchanged by the edit list (the
   staged copy's lines 140 to 145 equal the replayed copy's). [reading] A slip for L2 or for L2-S1, the statement
   it stands in.
4. **Second class, minor — three lists of another layer's facts that stand at older charter wordings.** (a) The
   Terms row for the layers (line 46): *"L1 publishes slices, the lowest sounding pitch per slice, metric strength,
   notated boundary evidence and cadence cues"* — five of the charter's ten (lines 371 to 391), without the highest
   sounding pitch, the restatement relation, the spelled intervals, the per-voice relations and the chordal count;
   the file itself reads the last two (L2-S24). (b) L2-S27 (line 1178): the chord symbol *"(root pitch class, quality
   and bass note)"*, the charter's former wording (line 597); the live wording is *"root (spelled), with its pitch
   class, quality and bass note"* (line 580). (c) L2-S49 (line 2176): *"L2 consumes nothing L3 publishes: no cadence
   type, phrase or section grouping, chord symbol, figured bass or harmonic rhythm"* — the charter's former five
   (lines 596 and 597), without the form-function names, key areas, pivot label, catalog matches, modal counts and
   the chord member of the lowest sounding note (lines 581 to 588). [reading] In (c) the governing words *"nothing L3
   publishes"* cover the six, so the staleness is in the list, not in the rule.
5. **Third class — an L0 item the *Given* line does not carry.** The ruled entry beside L2-S17 (lines 734 to 739,
   Ruling 1 of the 2026-10-05 key-signature-prior record): the record file's declared-mode tag stays *"carried at L0,
   labelled as read, for a reader outside the analysis"*. L0's *Given* line (lines 342 to 344) names no such tag.
   [reading] It widens §7.2 item 2 by one item; no layer reads the tag (the same entry), so no consume line is
   affected.

### 8.3 §7.3's notes, read at this file, and seen in passing [checked at the line, not yet weighed]

- **§7.3's first note confirmed:** the ruled entry beside L2-S17 says *"This resolves the flag Ruling 57 left to L2's
  surface"* (line 739); so the L0/L1 file's note beside S-1 and S-2 (its lines 186 to 190) carries a flag since
  resolved, as §7.3 read it.
- **The OQ-1 relocation is received:** L2-S46 (lines 2048 to 2056) takes the order the analysis decides over (notated
  order, each repeat junction's predecessors scored) and puts the ground truth's alignment to the user as OQ-L2-16,
  citing the L0/L1 file's OQ-1 answer (its lines 1694 to 1697). Consistent.
- **§7.2 item 8:** L2-S37 (line 1615) reads L1's cadence cues as their establishment status allows, as §7.2 item 8
  read it.
- **Seen in passing:** a ruled entry beside L2-S19 (lines 840 to 843, *"carried, UNSETTLED"*) says that whether the
  pivot label is published is carried to L3's specification and *"L3's charter list is not amended"*; L3's charter
  now publishes the **pivot label** (lines 582 and 583, Ruling 1 of the 2026-11-03 pivot-label record). A staleness
  in the entry's state; the entry quotes a ruling [reading].
- §7.3's other two relocations (S-13's census stance to the axis; S-39's phrase-boundary machinery and D-476 to D-485
  to L3) are for the axis and L3 files.

**Not done:** the list's rows for the L3 and axis files; §5.4 item 7 and the second half of its *Seen in passing*
are read with the axis file; §7.3's notes for the L3 and axis files with those files.

## 9. Reading the per-file list: the L3 file, part 1 (list rows 1 to 168) [checked unless marked]

Done 2026-12-07 by the Cowork sitting booted on handoff entry 1567. The five files staged at §A's modification times;
the replay re-run (all ten H4 figures reproduced); `reading_pass/tools/replay_edit_list.py`,
`reading_pass/tools/interface_check.py` and `reading_pass/tools/per_file_list.py` staged, their SHA-256 equal to §1,
§5.3 and §6.1; the list tool re-run over the replayed copies, its output equal to the list (SHA-256 equal to §6.3).
**Capacity, judged before reading:** the L3 file's 343 rows did not fit one sitting with the charters, so the file is
read in two parts, cut at a section boundary. **Part 1 is the list's L3 rows 1 to 168**, every listed sentence at lines
51 to 1031 (the file's §0 to §2 and faces (a) to (d), lines 39 to 1034, read whole in the replayed copy). Read against
`FRAMEWORK.md` §5's charters (lines 337 to 446 and 505 to 728, read in this sitting). Line numbers are those of the
replayed copies. **Not read in this sitting:** the L3 file's rows 169 to 343 (lines 1035 onward: faces (e) to (h),
§4, the added statements and the notes), and the axis file's 216. Nothing here edits a specification, rules anything,
or changes the algorithm; the items go to sitting 4's closing surface.

### 9.1 How part 1's sentences fell

- Most name an L2 fact under its charter name and consistently: L2's chord and its four fields (L3-S1 to L3-S5, lines
  156 to 296); the tonality, per span and its changes (L3-S7, L3-S23 (iii)); the chord-tone assignment and the
  elaboration relation, read as L2 assigns them (L3-S5 (ii), L3-S16 (4)); the segmentation and its boundaries (§1 item 5,
  L3-S8, L3-S9 (v)); L2's rivals (L3-S6, L3-S13, L3-S19, L3-S20). The L1 facts read are named under their charter names:
  the metric strength class, the per-voice relations and the chordal count (L3-S9 (i)); the highest sounding pitch
  (L3-S16 (6)); the restatement relation (L3-S9 (v), L3-S23 (iv)); the local cadence cues (L3-S21). *The structural
  bass* (lines 59, 240, 262) is the file's own term, defined as the chord member L2's figure names, so it names L2's
  figure and is not a second name for an L2 fact. Others name a layer and no fact of it (§1's subject, lines 102 and
  103; the charter-heading relocations beside L3-S16 and L3-S17, lines 673 and 730).
- **Role names met in passing:** *the old function layer* and *the grouping layer* (beside L3-S15, line 632) name the
  outgoing architecture's layers, as §7.3 said they would; *the measurement-design stage* (lines 584 and 1531) and *the measurement stage* (line
  598) name no layer.
- **Second and third classes:** the five items below.

### 9.2 The items written up

1. **Second class — L1's notated boundary evidence under two other names.** The Terms row for *L3 decision* (line 67)
   speaks of *"which notated phrase evidence marks a phrase end"*, and L3-S9's Defense (line 423) quotes the boundary
   table's L1 → L3 row: *"The charter routes "Notated phrase evidence" from L1 to L3"*. L3-S23 (i) (line 964) names its
   family **Notated section evidence** from L1. L1's charter name is **notated boundary evidence** (line 387). The same
   name defect as §7.2 item 4 and §8.2 item 1, at three further sites; the second follows the row, which §5.4 item 3
   already gives [reading: *notated section evidence* reads as the name of an evidence family L3 forms from L1's items,
   not as a second name L3 gives L1's fact, but it carries the same ambiguity].
2. **Third class, confirming §7.2 item 3 from L3's side — L3 reads L1 items the charter's L1 list does not carry.**
   L3-S9 (i) (lines 412 to 417) reads the boundary flags with their scope, ten flag names: the charter's fermata,
   rest, repeat sign and bar line, the rest as REST-BEGINS by voice and ALL-SILENT and the double bar as a bar line's
   type, and beyond them TIME-SIGNATURE-CHANGE, KEY-SIGNATURE-CHANGE, BREATH-MARK, CAESURA and TEMPO-CHANGE; and the
   positioned marks list with section labels and rehearsal letters, citing IC-L1
   S-39, S-41, S-50 (line 422). L3-S23 (i) (lines 964 to 966) reads the REPEAT flags with the **junction adjacencies**,
   the key-, time-signature and tempo changes and the marks list, citing S-39, S-41, S-42, S-43 (line 972); the
   falsifier of L3-S24 (line 1031) names a notated section label as *"an L1 mark referenced by identity"*. Each is on
   the L0/L1 file's S-50 (§7.2 item 3); none is on the charter's L1 list (lines 371 to 391). L3 reads everything L1
   publishes (line 569), so the read is allowed; the gap is the charter's, and no new gap is found. **This answers
   §5.4 item 3's open question from L3's side:** L3-S9 (i)'s wider list is L1's, by the IC-L1 statements it cites.
3. **Third class — L3 reads L2 publications the charter's L2 list does not name.** The Terms rows (lines 61 to 64) say
   L2 publishes *"three rival forms"* — span-rivals, **rival objects** covering several consecutive spans, and
   **ranked whole readings** listed down to a bound (L2-S40 to L2-S42) — and the **withheld mass** per span (L2-S42).
   L3-S6 (lines 298 to 303) references the rival objects and whole readings; L3-S7 (line 340) gives a pivot-label set
   per rival whole reading; L3-S19 (lines 845 to 856) computes a cadence's mass from the rival objects and ranked whole
   readings and carries the withheld mass, and the entry beside it (line 877) says this publication *"is ruled at
   Ruling 1 of `cowork_rulings_2026_10_05_l2_rival_publication_sitting.md`"*. The charter's L2 list (lines 522 and
   523) names **per span, the rivals with their mass — including rivals that differ in where the boundaries fall**, and
   the L2 → L3 row (line 709) *"rivals with mass"*. [reading] The bullet's *"rivals that differ in where the boundaries
   fall"* may be read as covering the rival objects and whole readings, which are not per span; the withheld mass is
   not a rival, and the bullet does not name it. Whether the charter names them is for the closing surface.
4. **Third class — L3-S9 does not carry a read L3's consume line carries, and its falsifier forbids it.** L3's
   *Consumes* line (lines 573 to 577) reads, across the spine ↔ axis row, the three per-voice local-change profiles the
   axis publishes, *"as fitted terms, in place of computing them"* (Ruling 1 of the 2026-12-02 melodic-phrase record);
   L3-S42 (i) says the same (lines 1527 to 1529), and the entry beside it (lines 1548 to 1551) places those terms in
   *"its own phrase decision (L3-S9 (i))"*. L3-S9 (i) (lines 415 to 417) still names the per-voice relations as L1's
   evidence and names no profile of the axis; its falsifier (lines 453 to 456) is *"falsified if any term reads a
   quantity not published by L0, L1 or L2"*. L3-S9 carries no amendment of 2026-12-02 [checked at its lines; a
   container search for *profile* in the file finds the axis profiles only at L3-S42 and beside it]. [reading] As
   written, the ruled read falsifies L3-S9; a staleness in L3-S9 left by the 2026-12-02 ruling. (L3-S42 lies in part 2's
   range; it was read here only at those lines, to judge L3-S9.)
5. **Second class, minor — the Terms row for the layers lists another layer's facts at an older width.** Line 51:
   *"L1 publishes slices, the lowest sounding pitch per slice, metric strength, notated boundary evidence, per-voice
   relations and cadence cues"* — six of the charter's ten (lines 371 to 391), without the highest sounding pitch, the
   restatement relation, the spelled intervals and the chordal count, all four of which this file reads (L3-S16 (6);
   L3-S9 (v) and L3-S23 (iv); L3-S9 (i) for the chordal count; the spelled intervals in face (e), part 2's range, found
   by container search at line 1136 and not read here);
   and *"L2 makes the one entangled decision: segmentation, tonality, chord, chord-tone assignment, with rivals"*,
   without the elaboration relation, which the file reads (line 60; L3-S5 (ii); L3-S16 (4)). The row is unchanged by
   the edit list (the staged copy's line 49 equals the replayed copy's line 51). The same kind as §8.2 item 4 (a).

### 9.3 Notes read at this file, and seen in passing [checked at the line, not yet weighed]

- **§7.3's note on S-39's phrase-boundary machinery and D-476 to D-485, partly received:** the entry beside L3-S8
  supersedes D-478 and D-481 at L3 and keeps D-477 in a narrower reading (lines 407 to 409); entry h beside L3-S9 has
  D-485 lose its subject at L3 (line 464). By container search the file also names D-479 (line 1551) and D-480 (line
  2204), both in part 2's range, and names none of D-476, D-482, D-483 or D-484. Whether those four are received under
  other words is for part 2 [reading].
- **§8.3's stale entry beside L2-S19 is received:** L3-S7 (lines 337 to 345) publishes the pivot label as a view under
  Ruling 1 of the pivot-label record, quoting the carried question from beside L2-S19; consistent with the charter
  (lines 582 and 583).
- **Three quotations of L3's own charter at its former wording** (outside the four classes, which concern another
  layer's facts): L3-S8's Defense (lines 377 and 378), *"Which of those are phrase ends, and how they group into
  sections, is decided here"*; L3-S9's Defense (lines 432 and 433), *"… that span is circular"*; and L3-S10's Defense
  (lines 473 and 474), *"the span's boundaries come from the notated cues, and the cadence is aligned to them"*. All
  three are the charter paragraph's former wording (`FRAMEWORK.md` lines 660 to 664); its live wording (lines 647 to
  654) reads *"Where phrases end, at a notated cue or not, …"*, *"would be circular. It is not, because …"*, and *"the
  cadence is aligned to the boundaries so decided"*. L3-S8's Status (lines 393 to 395) records that the 2026-11-02
  phrase-ends Ruling 2 ordered the rewording. [reading] The substance each Defense draws on stands under the live
  wording; the quotations are stale.
- L3-S8's quotation of L1's *"Why a layer"* (line 386, *"no change in the sounding set is ever missed"*) matches the
  replayed charter (line 448).

**Not done:** the L3 file's rows 169 to 343 (part 2), with the D-476 to D-485 note above; the axis file's rows, with
§5.4 item 7 and the second half of its *Seen in passing* and §7.3's note on S-13's census stance.

## 10. Reading the per-file list: the L3 file, part 2 (list rows 169 to 343) [checked unless marked]

Done 2026-12-07 by the Cowork sitting booted on handoff entry 1568. The five files staged at §A's modification times;
the replay re-run (all ten H4 figures reproduced); `reading_pass/tools/replay_edit_list.py`,
`reading_pass/tools/interface_check.py` and `reading_pass/tools/per_file_list.py` staged, their SHA-256 equal to §1,
§5.3 and §6.1; the list tool re-run over the replayed copies, its output equal to the list (SHA-256 equal to §6.3).
**Capacity, judged before reading:** part 2 fitted one sitting when read in two ways. The list's L3 rows 169 to 294
(faces (e) to (h), lines 1035 to 1568) were read whole in the replayed copy. Rows 295 to 343 (§4, the added statements
and the notes, lines 1569 onward) were each read at their lines, inside the statement or quoted record that holds them.
Read against `FRAMEWORK.md` §5's charters (lines 337 to 446 and 505 to 600, the boundary table at lines 702 to 714,
and L3's phrase paragraph at lines 647 to 654, read in this sitting). Line numbers are those of the replayed copies. With
this, all 343 of the list's rows for the L3 file are read. **Not read in this sitting:** the axis file's 216 rows. Nothing here edits a
specification, rules anything, or changes the algorithm; the items go to sitting 4's closing surface.

### 10.1 How part 2's sentences fell

- Most name an L2 or L1 fact under its charter name and consistently: the span figure as the spelled intervals of L2's
  chord above the structural bass, and the suspension and appoggiatura figures from L2's elaboration relation (L3-S25);
  the continuo-grain figure read off the **spelled intervals** above the lowest sounding pitch that L1 publishes at
  every slice (L3-S28, lines 1134 to 1137; this is the read §9.2 item 5 found by search and did not read, now read and
  consistent); L2's harmonic boundaries and L1's metric strength class (L3-S30); L2's rivals with their mass and the
  segmentation (L3-S31, L3-S34, L3-S35); the key-signature value as an L0 fact, consistent with the L0 → L3 row
  (L3-S26, L3-S37); the restatement relation as L1's (OQ-L3-5's answer, L3-S42's premise); L2's principal reading, its
  tonality per span and segmentation for key areas, the pivot label and the modal counts (§4, the added statements). The
  span-kinds and architecture-rules records (lines 1874 to 2230) name L2's spans and L3's own units against each other
  and name no other layer's fact under another name. Others name a layer and no fact of it (L3-S38's bar on revision;
  the 2C list beside the decomposition-rules ruling, line 2339).
- **Role names met in passing:** *the measurement layer* (L3-S29, line 1175: *"A comparison is the measurement layer's
  act or a display's"*) names no layer of the charter, whose measurement of the analysis is *"a later stage's business"*
  (as L3-S42's Defense quotes it, line 1537); *the measurement-design stage* (line 1531), as part 1 noted.
- **Second and third classes:** the four items below.

### 10.2 The items written up

1. **Third class — L3-S37 does not carry the axis read L3's consume line carries, and its falsifier forbids it.** L3-S37
   (lines 1401 to 1405) reads *"L3 consumes what L0, L1 and L2 publish, and nothing else"*; its falsifier (lines 1420 and
   1421) is *"falsified if L3 reads any value not published by L0, L1 or L2, or any intermediate quantity of L2"*. L3's
   *Consumes* line (`FRAMEWORK.md` lines 573 to 577) reads, across the spine ↔ axis row, the three per-voice local-change
   profiles the axis publishes (Ruling 1 of the 2026-12-02 melodic-phrase record), and L3-S42 (i) says the same (lines
   1527 to 1529). L3-S37 carries no amendment of 2026-12-02 [checked: a container search of the replayed file finds
   records of 2026-12-02 cited only at lines 1529 and 1547, both at L3-S42]. As written, the ruled read falsifies
   L3-S37: the same staleness as §9.2 item 4 at L3-S9, here at the statement that states L3's inputs. Two related points
   [reading]: L3-S39's rule (line 1450, *"never re-derives a fact a layer beneath it publishes"*) does not name the
   spine ↔ axis row's bar on re-deriving a fact the axis publishes (line 714); the consume line's *"in place of computing
   them"* carries it for the three profiles, so no read is left unbarred. And the consume line's read of the catalog of
   named progressions is exempted from §3.1's *"And nothing else"* (lines 570 to 573), but not from L3-S37's own
   *"nothing else"* or its falsifier; whether a catalog entry is a "value" under that falsifier is for the closing surface.
   Two quoted records state the method as it stood before 2026-12-02 (beside L3-S38, line 1448; Part C of the
   architecture-rules record, lines 2137 and 2138); they are dated quotations and not stale as such.
2. **Third class, adding sites to §9.2 item 3 — L3 reads L2 publications the charter's L2 list does not name, and one
   more of them.** The rival objects, the ranked whole readings and the withheld mass are read again at L3-S31 (lines
   1236 to 1239; its premise, lines 1254 to 1256) and L3-S34 (lines 1316 to 1325); a set or sequence per rival whole
   reading at OQ-L3-8's answer (line 1663), K2 (line 1711) and the modal counts' entry beside (line 2250). **New:** L3-S36
   (lines 1386 and 1387) has L3's views *"inherit L2's tie flag where they are read off a tied reading"*, citing L2-S43.
   The charter's L2 list (lines 515 to 523) and the L2 → L3 row (line 709) name no tie flag. [reading] Like the withheld
   mass, it is not a rival, and the bullet on rivals with their mass does not name it.
3. **Third class, confirming §7.2 item 3 from L3's side again — L1 items the charter's L1 list does not carry.** L3
   reads four: the **witness** of the lowest sounding pitch (L3-S25, lines 1042 and 1043; the bass-role ruling, line
   2256, *"L1's lowest sounding pitch per slice and its witness note"*), which the L0/L1 file's S-50 publishes (its lines
   1454 and 1455); the metric level's **period** with the metric strength class (L3-S30, lines 1197 and 1198, citing IC-L1
   S-35), which S-35 publishes (its lines 1004 and 1005); **L1's defect flag** on change points (L3-S33's premise, line
   1307, citing IC-L1 S-10), which S-10 has L1 carry (its lines 437 and 438); and, as a historical Defense marked as such,
   the **interval content published with each cue** at slices Y and Z (L3-S28, lines 1142 and 1143; OQ-L3-7's question,
   line 1652, citing IC-L1 S-49, the L0/L1 file's line 1424). None is named on the charter's L1 list (lines 371 to 391),
   whose per-voice relations bullet is the only one naming witnesses. L3 reads everything L1 publishes (line 569), so
   each read is allowed; the gap is the charter's, and no new gap is found.
4. **Second class — *"L1's published note facts"*.** The modal-counts ruling as quoted (line 2248) has the counts
   *"computed from L1's published note facts relative to L2's tonic and mode"*. L1's charter publishes nothing under that
   name; the facts the counts need, the spelled pitch and duration of each note, are on L0's *Given* line (lines 342 to
   344), and L1 publishes each slice's sounding set by event identity (the L0/L1 file's S-50, line 1453). [reading] The
   ruled words name L0's facts, or L1's slices and sounding sets, under a name neither charter carries; the read itself
   is allowed (L3 reads L0 and L1). It is the ruling's own wording, so whether it is reworded is for the closing surface.

### 10.3 Notes read at this file, and seen in passing [checked at the line, not yet weighed]

- **§9.3's note on D-476 to D-485, closed for this file:** besides D-477, D-478, D-481 and D-485 (part 1), the file
  names D-479 (line 1551: its texture half L3's, its per-voice half the axis's) and D-480 (lines 2213 and 2230: the
  phrase-boundary primitive not an accuracy requirement, one ground of the ruling that L3's phrase and section grouping is
  an explanatory output, not an accuracy requirement on it). It names none of D-476, D-482, D-483
  or D-484, and a container search for their words (*max-normal*, *ground truth*, *fermata scan*, *no extension*,
  *notation-derived*, *phrase marks*) finds only line 1291. Their entries in `DECISIONS.md` (lines 467, 473 to 475) were
  read. [reading] Two are met in substance and not named: D-484's *"requests no extension of its own"* stands against
  L3-S40, where L3 asks for more music (OQ-L3-10's answer), and its *"max-normalised boundary confidence"* against the
  entry beside L3-S32 (line 1291), which replaces max-normalised strengths for L3 with the model's own distribution;
  D-483's grading against analysts' phrase marks is close to L3-S42 (ii)'s measurement-design stage (OQ-L3-12). D-476
  (who owns the primitive) is answered by the relocation itself, and D-482 (a code retirement) is not a specification
  matter. Whether the register's route records these is for the closing surface.
- **The display ruling's part D as quoted** (lines 1859 and 1860): *"the score is L0's notated record, which the layers
  beneath L3 read and L3 reads through them"*. L3 also reads L0 directly (its consume line, line 569; L3-S37's *"Not
  falsified by: L3 reading an L0 fact directly"*, lines 1421 and 1422). [reading] The ground the record draws from it,
  that L3 writes nothing into the score, stands; the clause is loose and is a quotation.
- **Row 19.56 (iii)'s old text** (lines 2117 and 2118) credits L1 with notated spelling and voice, which L0's *Given*
  line carries (lines 342 to 344); the ruling adopted *"all the information the layers beneath it publish"* (line 2169),
  and its weak point leaves the attribution to the input contracts (lines 2156 and 2157). No item.
- **L3-S42's Defense** (lines 1535 and 1536) quotes IC-L2's *"neither L2's nor L3's consume line names the axis"*; the
  two entries beside it (lines 1552 to 1554 and 1556 to 1563) settle it for the one fact and then generally, so read
  with them it is not stale.
- **For the axis file:** L3-S42's entry beside (lines 1549 and 1550) says the axis computes the three profiles *"for
  every notated voice from L1's facts alone"*; checked at the axis file with §5.4 item 7.

**Not done:** the axis file's rows, with §5.4 item 7, the second half of its *Seen in passing*, §7.3's note on S-13's
census stance, and §10.3's last note.

## 11. Reading the per-file list: the axis file (list rows 1 to 216) [checked unless marked]

Done 2026-12-07 by the Cowork sitting booted on handoff entry 1569. The five files staged at §A's modification times;
the replay re-run (all ten H4 figures reproduced); `reading_pass/tools/replay_edit_list.py`,
`reading_pass/tools/interface_check.py` and `reading_pass/tools/per_file_list.py` staged, their SHA-256 equal to §1,
§5.3 and §6.1; the list tool re-run over the replayed copies, its output equal to the list (SHA-256 equal to §6.3).
**Capacity, judged before reading and again at row 114:** the 216 rows run from line 17 to line 1547 of the replayed
axis file (1,549 lines), so the replayed file was read whole, in order, each row at its lines in its statement. Read
against `FRAMEWORK.md` §5's charters
(lines 337 to 446 and 505 to 600, the second axis and the boundary table at lines 666 to 714, read in this sitting).
Line numbers are those of the replayed copies. With this, every row of the list is read, for all five files. Nothing
here edits a specification, rules anything, or changes the algorithm; the items go to sitting 4's closing surface.

### 11.1 How the file's sentences fell

- The sentences not written up fall in two classes. The first names a fact of another layer under its charter name
  and consistently: L1's per-voice relations with the chordal
  count, its metric strength class, its notated boundary evidence, its highest and lowest sounding pitch per slice and
  its spelled intervals above the lowest sounding pitch (the terms table, shape statements 2, 4, 5 and 7, MP-1, MP-5,
  SP-1, SP-2, PW-2, VC-1, VC-3); L2's segmentation, tonality per span, chord per span, chord-tone assignment,
  elaboration relation and rivals with mass (shape statements 2 (c), 5, 6 and 7, SP-3, PW-4, VC-1); L3's chord member
  of the lowest sounding note, its cadences, its catalog matches and its phrase and section grouping (shape statements
  2 (d) and 7, SP-4, SP-6, VC-1); the bass note as part of L3's chord symbol (§7's terms, lines 770 and 771); and L0's
  given record (shape statement 2 (a), consistent with the L0 → axis row, line 713). PW-4's four dissonance treatments
  are each on the charter's L2 list (lines 519 to 521).
- The second names a layer and no fact of it: the terms table's layer rows; the status and provenance lines; *L3's catalog of
  named progressions* (lines 34, 405 and 980), the reference knowledge L3's consume line says it reads (lines 569 to
  573), not a publication; and the comparison sections, which name the outgoing design's layers by the former numbering
  and say so (§6's note, lines 712 and 713; §8's, lines 1002 and 1003; §11's, lines 1393 and 1394).
- **Role names met in passing**, outside the tool's declared list: *the voice-leading layer* (lines 1034 and 1058) and
  *a future voice-leading layer* (line 1056), each inside a quotation of D-507's or D-408's home, naming the axis as a
  layer; *the key layer* (line 1029, the former numbering, said so) and *that harmonic layer* (line 1031, a quotation of
  the outgoing design's D6).
- **Second and third classes:** the five items below.

### 11.2 The items written up

1. **Third class — the axis publishes many facts, and its charter names none (§5.4 item 7, confirmed and widened).** The
   second-axis section (lines 666 to 683) has a *Consumes* line and no *Publishes* line, and the edit list adds none
   (§5.4 item 7). The axis file publishes: per notated voice, the boundary strength, the candidate boundaries, a
   principal set and rival boundaries, each with its mass (MP-3 (a) to (d), lines 553 to 557), and the three
   weight-free per-voice local-change profiles (MP-3 (e), lines 557 to 561; shape statement 4, lines 219 and 220); the
   stock patterns' structural tones (SP-2, its falsifier, line 860), scale degrees (SP-3) and located instances with
   their rivals and masses (SP-4, SP-5; shape statement 5, lines 250 and 251); for each pair of notated voices the
   relative motion and the two spelled vertical intervals (PW-2, lines 1133 to 1140; shape statement 6, lines 287 to
   289); per slice and per reading of L2 the distribution, the doubled and omitted members and the spacing (VC-1,
   lines 1287 to 1290; shape statement 7, lines 322 and 323); and two stand-ins marking a working span not analysed
   (shape statements 6 and 7, lines 290, 291 and 323, 324). Of the charter's four consume lines (lines 370, 513, 569 to
   577 and 681), one names an axis publication: the three profiles, in L3's (lines 573 to 577). [reading] The gap is the charter's: the axis file says what
   the axis publishes, the charter does not, and C4 (every published fact read or named as an end product) cannot be run
   for the axis while it does not.
2. **Second class — *"L3's phrase ends"* (the second half of §5.4's *Seen in passing*, read).** The axis names, as a
   fact of L3 it may read, *"the phrase ends"* (shape statement 2 (d), lines 149 and 150), *"L3's phrase ends"* (shape
   statement 4, lines 218 and 219, and its premise, lines 236 to 238; MP-6, lines 653 to 656; §6 C-9, lines 748 to 751;
   SP-6, lines 953 and 958; open question 2, line 374; the banner, line 68). L3's charter publishes the **phrase and
   section grouping** and the **cadence** at each phrase end (lines 578 to 580); *phrase end* is not one of its bold
   names. The L3 file itself publishes them under that name: L3-S8 as ruled, *"Every change point and both edges of the
   working span are candidate phrase ends; the principal partition is published with its rivals and their mass"* (the
   L3 file's line 404), and its falsifier's observable, *"published phrase ends"* (line 493). [reading] The phrase ends
   are the boundaries of the phrase grouping the charter names, and the read is allowed (the axis reads the spine's
   published facts, line 681); the name is the L3 file's and not the charter's. Whether the charter's name is widened is
   for the closing surface.
3. **Third class, adding sites to §9.2 item 3 — the axis reads L2's principal reading and its rival whole readings,
   which the charter's L2 list does not name.** SP-2 builds its windows from *"L2's principal segmentation: one window
   per span of L2's principal reading"* (lines 826 and 827); SP-3 reads *"L2's principal reading"* and *"each rival
   whole reading L2 publishes"* (lines 866 and 867); SP-4 matches *"under one of L2's readings"* (line 891) and §7's
   terms carry *"which of L2's whole readings"* (line 781); PW-1's domain is every chord change of L2's principal reading
   *"and the same for each rival whole reading L2 publishes"* (lines 1105 and 1106); VC-1 publishes *"per reading of
   L2"* (lines 1287 and 1290). The charter's L2 list names, per span, *"the rivals with their mass — including rivals
   that differ in where the boundaries fall"* (lines 522 and 523), and shape statement 2 (c) receives them under that
   name (line 149). [reading] As at §9.2 item 3, the whole readings are not per span; the gap is the charter's list,
   and these are further sites of it, on the axis's side.
4. **Third class, confirming §7.2 item 3 from the axis's side — L1 items the charter's L1 list does not carry.** The
   axis reads three: **the sounding set of each slice, by event identity** (shape statement 5, lines 245 and 246; §7's
   terms, line 775; SP-1, lines 786, 787 and 794 to 796; PW-2's held-note domain, line 1162; VC-1's spacing premise,
   line 1305), which the L0/L1 file's S-50 publishes (§10.2 item 4); **the witness of the lowest sounding pitch** (SP-1's
   Defense, lines 791 and 792, quoting IC S-50 as amended, and noting that the highest-pitch item's witness is not
   stated, lines 795 and 796); and **boundary flags beyond the charter's five, with their scope**: *"REST-BEGINS naming
   it, FERMATA, BREATH-MARK, CAESURA on its staff or voice"* and *"the flags of whole-texture scope"* (MP-6, lines 649 and
   650). The charter's L1 list (lines 372 to 391) names each slice and its lowest and highest sounding pitch *"of its
   sounding set"* but not the set as published, no witness on those two bullets, and five kinds of notated boundary
   evidence with no scope. Each read is allowed (the axis reads the spine's published facts); no new gap is found.
5. **Second class — *"its chords-only mark"*, attributed to L3.** SP-6's addition at §8 C-13 reads *"If L3 comes to read
   this object's instances, to retire its chords-only mark, L3's catalog matches cannot enter"* (lines 960 and 961).
   Neither L3's charter (lines 578 to 588) nor the L3 file carries a chords-only mark [checked: a container search of the
   replayed L3 file and `FRAMEWORK.md` for *chords-only*, *chord-only* and *D-507* finds nothing]. The axis file's own
   account puts the mark on the entries of the catalog of named progressions, by D-507's home (§7's closing section,
   lines 982 to 984; §8 C-13 and C-17, lines 1034 and 1058). [reading] The mark is a property of the catalog's entries,
   the reference knowledge L3 reads, and *"its"* names it as L3's; the condition SP-6 states (no L3 term from catalog
   matches if L3 reads the instances) is unaffected. It is a hypothetical: L3's consume line reads the three profiles and
   no other axis fact (lines 573 to 577; open question 4's answer, lines 402 and 403).

### 11.3 Notes read at this file, and seen in passing [checked at the line, not yet weighed]

- **§10.3's last note, closed:** L3-S42's entry beside says the axis computes the three profiles *"for every notated
  voice from L1's facts alone"*. At the axis: MP-1 reads only L1's per-voice relations and computes nothing from L0
  (lines 490 to 494; its falsifier, lines 509 and 510); MP-3 (e) publishes the profiles for every notated voice (lines
  557 to 561); MP-5's chordal mark reads L1's chordal count (line 625); MP-6 keeps L3's phrase ends and cadences out of
  the profiles (lines 653 to 656). Consistent.
- **§7.3's note on S-13's census stance, closed:** the L0/L1 file beside S-3 and S-13 (its lines 508 to 513) relocates
  *"the census's acceptance for keyboard music"* to the axis *"with its ground"*. The axis receives it at shape statement
  3, quoting the relocation (lines 194 to 196), taking S-13's premise as its own (line 207) and its false-negative path
  for keyboard writing (lines 207 and 208); the ground (the keyboard files' two notated voices per staff, S-13's
  Defense, its lines 496 and 497) is carried by the pointer to IC S-13 and not restated. [reading] Received; no item.
- **The rests of shape statement 2 (a)**, the first half of §5.4's *Seen in passing*, were settled at §7.2 item 2.
- **Shape statement 2's Defense** (lines 159 to 163) still says, in the present tense, *"the charter gives the axis no
  consume line, and the boundary table has no row from L0 to the axis"*. Its Status (lines 169 to 174) records that both
  were written by the applier run of 2026-12-02, and they stand in the replayed charter (lines 681 and 713). [reading] A
  staleness in the Defense, not in the read; the statement as a whole is not misleading.
- **Two citations of the L2 → L3 row as the list of L2's publications** (shape statement 5's Defense, line 264; SP-2's,
  line 843). The row names what crosses to L3; the charter's L2 *Publishes* list is the governing text (the note of
  2026-11-28, line 720). [reading] For the facts cited (tonality per span, segmentation) row and list agree; no item.
- **§11 C-22 and C-28 name the outgoing design's layers under numbers its opening note does not declare:** *"it imports
  no L2 slice"* (lines 1426 and 1427, and line 1477) and *"L1's note model"* (line 1431), where the opening note
  declares only *"L3 for the key"* (lines 1393 and 1394). In the charter's numbering slices are L1's (line 372).
  [reading] Former numbering, as the note says for L3; the declaration is incomplete.

**Not done:** nothing of the per-file list remains. Sitting 2's reading is complete; its items, §7 to §11, go to sitting
4's closing surface.
