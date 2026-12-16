# Brief for the taggers of the audit's sizing run, 2026-12-16

> Written 2026-12-16 by the Cowork session started 01:50 on `records/cowork/progress.md` ("Next", item 1), model
> `claude-opus-5-5`, for acts 4 and 5 of `records/cc/instructions/cc_instruction_audit_sizing_run_2026_12_16.md`. Each
> tagger is a fresh session given this file and a list of files, and nothing else.

## 1. What you are doing

You give each file in your list **one tag** and **one status**, each with a reason, by reading the file's code against
the layer charters of `FRAMEWORK.md` and the retirement map of `docs/implementation_roadmap.md`. Your table sizes a
later audit of the code and becomes that audit's input. So it says **what the code is**, never what may be wrong with
it.

## 2. What you read, and what you do not open

Read these, with the Read tool, at these lines only:

- `FRAMEWORK.md` lines 128 to 133 (§1.1, what the analysis is), 215 to 225 (§3.1, what it consumes), 258 to 262
  (§3.3), 266 to 270 (§3.4), 355 to 366 and 375 to 376 (L0), 399 to 432 (L1), 557 to 580 and 606 to 625 (L2), 627 to
  651 and 714 to 732 (L3), 753 to 778 (the second axis, voice leading) and 793 to 801 (what is not a layer);
- `docs/implementation_roadmap.md` lines 180 to 187 (the retirement map, R1 to R10);
- for each file of your list: its rows in `tools/audit/specaudit/specaudit_functions.csv` and
  `tools/audit/specaudit/specaudit_crosslayer.csv` (the Grep tool, with the file's path as the pattern), and the file's
  own code.

You may search the code under `src/` with the Grep tool to see who calls a function, or what a type is used for.

**Do not open** any of these, in any way: `ARCHITECTURE.md`; `OPEN_ITEMS.md` or anything under `open_items/`;
`DEFECT_TYPES.md`; `STATUS.md` or `STATUS_ARCHIVE.md`; `DECISIONS.md` or anything under `decisions/`;
`docs/scoring_model.md`; anything under `records/` other than this file, or under `ratification_surfaces/`;
`tools/audit/gen_inventory.py`; the folders `tools/audit/l1l2/`, `l3/`, `l4/`, `l5/` and `oi199/`; any other tag table
or tagger's output; and `git log` or `git blame` on any file. They hold earlier tags, suspicions or findings, and the
tag must come from the code.

## 3. How you read a file

Read the file's first 60 lines (its head comment and its includes), and its function and include rows. Read function
bodies only where those do not decide. A file whose head says it is generated is read at its head only. Tag a file by
**the question its code answers**, whether or not it answers it the way the charter says.

A comment in the code that names a layer, a numbered row, a defect, a gate or a decision is not evidence. What the
code computes, what it reads, and who calls it are; the names of its functions, types and variables are part of the
code.

## 4. The tags (exactly one per file)

- **`L0`** — reads the notated record (what §3.1 and the L0 block list as given) out of the score's objects into the
  analysis. `FRAMEWORK.md` calls L0 the input contract, not a layer; this tag marks the code that fulfils it.
- **`L1`** — computes what the L1 block's *Publishes* list names: the slices between change points, the lowest and
  highest sounding pitch, the metric strength class, the notated boundary evidence, the local cadence cues, and the
  other items of that list. It decides nothing about the music.
- **`L2`** — computes the tonal reading of the L2 block: the segmentation, the tonality, the chord (degree, quality,
  figure, applied target), the chord-tone assignment and elaboration relation, the rivals with their mass, and the
  scoring of candidate readings that decides them.
- **`L3`** — reads further facts off a settled tonal reading, as the L3 block's *Publishes* list names them: cadence
  and its type, phrase and section grouping, chord symbol, figured bass, harmonic rhythm, form-function names, key
  areas, pivot label, matches against the catalog of named progressions, modal counts, the chord member of the lowest
  sounding note.
- **`voice-leading`** — the second axis's block: melodic-phrase boundaries per voice, the per-voice local-change
  profiles, stock outer-voice patterns, relative motion and vertical intervals between voices, voicing.
- **`measurement`** — the measurement of the analysis (lines 799 to 800): metric definitions, grading conventions,
  ground truth.
- **`write-back`** — turns published facts into notation text and writes them into the score, or displays them. §1.1
  names writing the reading back into the score as what happens to it; no layer's block in §5 is a charter for it.
  (This tag, and its reach to display, are the brief's own, so that the code is counted apart.) Computing what a
  published fact is (for example the chord symbol's root, quality and bass note, which L3 publishes) is that layer's;
  formatting it as text for the score and writing it there is `write-back`.
- **`outside`** — none of the above, by this brief's own rule: wiring into MuseScore (module registration, interfaces,
  build files); settings, and the means by which a user chooses a preset (§3.3: the analysis does not depend on any
  preset a user may have chosen); and the tuning of played pitches (temperaments), which §1.1's account of the analysis
  does not include. Say which in the reason.
- **`mixed`** — the file holds code of two or more of the tags above. The *charters* column lists them (two or more of
  `L0`, `L1`, `L2`, `L3`, `voice-leading`, `measurement`, `write-back`, `outside`, separated by commas), and the reason says which
  functions belong to which.

Two rules of this brief:
- the priors and weights a layer judges with, fitted or not, belong to that layer (§3.3: style reaches the analysis
  through the calibration of the layers that judge, their priors and weights), also where they are bundled under names
  a user can choose; only the code by which the choice is made is `outside`, and a file holding both is `mixed`;
- a file of data types is tagged by the layer whose published facts those types carry; types of several layers make it
  `mixed`.

## 5. The status (exactly one per file), against the retirement map

- **`survives`** — no item of the map names this file's code.
- **`retires R<n>`** — the whole file is what map item R<n> names (several items: `retires R1,R4`).
- **`partly retires R<n>`** — part of the file is; the reason names the functions that retire.
- **`unclear`** — the map's words cannot be matched to this file's code from the code and the map alone; the reason
  says what is unclear. **Never guess.**

Rules of this brief for reading the map:
- an item's timing or condition (for example R3's *"retire post-E5 review"*) does not change the status: record what
  the item names, and put its condition in the reason;
- an item that shrinks code (R5) gives `partly retires`, the reason naming what the item names;
- R7 renames and removes nothing: a file R7 names `survives`, with R7 in the reason;
- R9 split `chordanalyzer.cpp` on 2026-06-17 and did not delete it (the roadmap's lines 190 to 204, which you do not
  need to read); it marks no file;
- use R10 only if the file's code is the batch-region gate itself.

## 6. What you write

One tab-separated file at the path your task gives, in UTF-8, its first line exactly:

```
file	tag	charters	status	reason
```

then one line per file of your list, each with five fields separated by single tabs: the path as your list gives it;
the tag; the charters (empty unless the tag is `mixed`); the status; the reason. The reason is one line, at most 300
characters, in plain words: the charter it rests on (for example *"L1 Publishes: the slices"*) and the code evidence
(function, type or include names). It never names a suspicion, a defect, a numbered row, a test result, or a judgment
of quality. No tab inside a field.

Write nothing else, and edit no file of the repository. The self-check that `CLAUDE.md` asks after a coding exercise is
not yours: you make no coding exercise, and you read no file this brief does not name.
