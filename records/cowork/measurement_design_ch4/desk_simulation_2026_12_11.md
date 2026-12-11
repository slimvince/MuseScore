# Chapter 4 desk simulation: chapters 1 to 3's comparison traced on two human annotations of five chorales

> Cowork, 2026-12-11 (Stockholm), `claude-opus-5-5`, the session started on `records/cowork/progress.md` ("Who does
> what" item 1) at `refs/heads/master` = `027dad960f`. **A desk simulation under principle #17 (c), not a measurement.**
> The durations below are read off the files by hand, case by case. They are not a ceiling, not an agreement figure,
> and are not to be summed, averaged or quoted as one (#17 (f), #21). Nothing here changes an algorithm, a ratified
> statement, a measurement tool, a gate or a committed reference.
>
> **Read before this trace:** chapters 1 to 3 of `cowork_derived_specification_measurement_design_2026_12_09.md`;
> `open_items/OI-179.md` and its index row; the ten conventions (`docs/rules/gate_and_preset_policy.md` lines 175 to
> 313); principle #21 in `docs/rules/guiding_principles.md`; handoff entry 1524 §2; `docs/score_inventory.md` lines 100
> to 420. **Declared:** OI-179's detail file describes the 2026-08-08 draft ceiling surface's proposal (its legs and two
> conventions); the draft itself was not opened, and is kept for the comparison after chapter 4's statements are
> written. **Predictions** were written and landed before any case file was opened:
> `predictions_before_opening_2026_12_11.md` in this folder.
>
> **Labels:** [checked] read at the file named; [reading] this sitting's inference, the user's to correct.

## 1. The cases and the files

The five lowest-numbered *When in Rome* chorale folders holding `analysis_BCMH.txt` (001 to 005; rule fixed before
opening). Per case: `analysis.txt` (analyst Andrew Jones, proofreaders Dmitri Tymoczko and Hamish Robb, from the
source `Bach Chorales/riemenschneiderNNN.txt` named in `remote.json`); `analysis_BCMH.txt` (header: automated
translation); the BCMH reduction `tools/BCMH_dataset/annotated/chorNNN_rev.krn` with its `**harm` spine; and the
unmodified KernScores source `tools/BCMH_dataset/original_KernScores/chorNNN.krn` (staged for 001 to 003).
The folders hold no score; `remote.json` points to remote ones. The KernScores source held locally serves as the
full chorale texture for this trace [checked: folder 001's listing and `remote.json`].

| Case | Chorale | Metre | Notated length (quarters, unexpanded) |
|---|---|---|---|
| 001 | BWV 269, *Aus meines Herzens Grunde*, G major | 3/4 | 63 |
| 002 | BWV 347, *Ich dank dir, lieber Herre*, A major | 4/4 | 52 |
| 003 | BWV 153.1, *Ach Gott, vom Himmel sieh' darein*, A minor (the source's key token is `a:dor`) | 4/4 | 40 |
| 004 | BWV 86.6, *Es ist das Heil uns kommen her*, E major | 4/4 | 40 [reading: the last chord's length not read] |
| 005 | BWV 267, *An Wasserflüssen Babylon*, G major | 4/4 | 68 [reading: the last chord's length not read] |

## 2. Does each step of chapters 1 to 3 fire on this pair? (control flow first)

1. **Pairing (M-S9 (c)).** Fires. Folder NNN is BCMH `chorNNN` in all five (title, BWV and, for 001, the `!!!PC#`
   record agree) [checked]. Both annotations number the bars of the unexpanded score, repeat signs included (`:||`
   in the *When in Rome* file, `=:|!` in the kern), so M-S11's one timeline holds on all five [checked].
2. **Reading under each standard (M-S3, M-S23).** Fires, with two defects found.
   - **(a) The meaning of `||` differs inside one corpus.** In these five *When in Rome* files `||` stands before
     the next beat token at fermatas: a phrase end, not a pivot (001 m4, m10, m14, m18; 002 m2, m6, m8, m10; 003 m2,
     m6, m8; 004 m6, m8; 005 m2, m6, m10, m12, m14) [checked]. Their pivots are written as two numerals side by side with a key token
     between, as in `b3 I A: V` (004 m1, m3, m6, m7; 005 m6, m9, m12, m13), and once with `||` between the two
     numerals (005 m8, `b3 I || G: V`) [checked]. M-S3 (e) and M-S28 (f) pin the reading of `||` per corpus, and
     *When in Rome* mixes sources. **As written, M-S28 (f)'s pivot rule does not fire on the side-by-side form**, so
     the key change is placed at the new key token and no contested span is made. Read under the guide's `||` rule,
     the phrase-end marks become malformed pivots [reading].
   - **(b) The translation changes a theory, not only a format.** Where the BCMH `**harm` spine writes `V(64)`, the
     translated `analysis_BCMH.txt` writes `Cad64` (002 m4 and m12; 003 m4; 005 m12) [checked]. Under M-S26 (a)'s
     pinned reading `Cad64` is a tonic six-four, so the translated copy names a tonic root where the original names a
     dominant. Every other label was carried over unchanged [checked label by label for 001, 002 and 003, and for 005 up to m16;
     004's spine was not read].
3. **No harmony, coverage, declines (M-S16, M-S17).** Do not fire. No `NC` and no gap in either annotation of the five.
4. **Contested moments (M-S15).** Fire on the *When in Rome* side only: alternative lines `mNvar1` in 001 (m11,
   m17), 002 (m6, m10, m11), 003 (m4, m6) and 005 (m1). BCMH records no alternative [checked].
5. **Components (M-S24, M-S25).** Fire. Every within-key difference found is one of: quality (a triad against a
   seventh chord), inversion, or a different chord with a different root (§3).
6. **Cadential six-four (M-S26).** Fires on 002, 003 and 005, the cases where the BCMH spine writes `V(64)` and the
   *When in Rome* file writes `I6/4` or `i6/4` [checked]. On the original spine the strict share disagrees on root,
   degree and inversion; the acceptable share credits either reading. On the translated copy both read as tonic.
7. **Key changes (M-S28) and tonicization against modulation (M-S29).** Fire. See §3, item (e).
8. **The mode (M-S4, M-S7).** 003's kern source writes the key token `a:dor` (Dorian); both annotations write A minor
   [checked], as M-S4 (b) expects of an annotation.

## 3. What moves, by cause

Durations are in quarter notes on the unexpanded score, each read at the files.

- **(a) Where the seventh of a seventh chord falls.** Where the full texture brings the seventh in as a passing eighth, the
  *When in Rome* analyst writes the triad on the beat and the seventh chord on the off-beat. The BCMH reduction
  either puts the seventh on the beat (`V7` for the whole beat) or leaves it out. Seen in every case: 001 m6, m15,
  m16, m20; 002 m2, m4, m12 (0.75); 003 m2, m3; 004 m2; 005 m1, m2, m9, m10, m13, m17. Each is 0.5 except where
  shown, on the quality component only [checked at the kern source for 001, 002 and 003; for 004 and 005 read off the
  two annotations only].
- **(b) Whether a moving voice makes a new chord.** 001 m3 b2 (passing bass B: `IV` against BCMH `IV2`); 001 m8 b2
  (*When in Rome* `ii` then `viio6`, where the reduction drops the alto's E and labels `viio6` for the beat); 002 m11
  b3.5 (`V` against `V6`, a bass leap the reduction leaves out); 002 m12 b3.5 (`IVmaj7` on a passing bass); 005 m12 b4
  (`i` in A minor, a pivot, against `viio6`). Each is 0.5. Root differs in 001 m8, 002 m12 and 005 m12 [checked at the
  source for the 001 and 002 items].
- **(c) The cadential six-four.** 002 m4 (1.0) and m12 (0.5); 003 m4 (1.0); 005 m12 (1.0): `V(64)` against `I6/4`. Only
  on the original spine; the translated copy hides it (§2 item 2 (b)).
- **(d) An error in one annotation.**
  - **003, the return to A minor at m7 has no key token in the BCMH spine** [checked: `chor003_rev.krn`, the `**harm`
    line of m7 b1 reads `VI`, and E minor was set at m5 b1.5]. Its numerals from m7 to the end equal the *When in
    Rome* numerals in A minor, so under its standard every one names a chord in E minor that does not sound (m7 b1
    `VI` names C major over the sounding F major). That is 15 of the chorale's 40 quarters, on the key, root and
    whole-label components at once.
  - **002 m6 b1.5, BCMH `viio6` over its own reduction's bass D**, which is the chord's fifth (`viio6/4` by the
    figure). Inversion, 0.5.
- **(e) Where the key changes.**
  - In 004 and 005 the *When in Rome* analyst writes a pivot on a chord, and BCMH changes key on the next chord. In
    each of the nine instances the BCMH change falls at an edge of the pivot's span [checked]. M-S28 (f), if it fired,
    would match them all and give contested spans of 0.5 to 1.0 each. With the strict share's main reading as the new
    key, the strict local key disagrees over the span in eight of the nine (005 m12 is the exception: BCMH changes
    key at the pivot's start), and the acceptable share does not.
  - 002 m1 b4 is a tonicization written against a modulation, the case of M-S29 and OQ-M5. *When in Rome* writes
    `V6/V` in A, and BCMH writes `E: V6`, one beat before *When in Rome*'s own change to E at m2. The chord share and
    the tonicized-key share agree; the local key and the whole label disagree for 1.0.
  - Opening key: the same in all five. Number of key changes: the same in 001, 002, 004 and 005, and differs only in
    003, by the error in (d).

## 4. The predictions, against the trace

| # | Result |
|---|---|
| P1 | Held: 5 of 5 (by title and catalogue number, not by notes). |
| P2 | Held as worded (4 of 5 at most one different label). But its premise was wrong: the differences are the systematic change `V(64)` to `Cad64`, a change of theory, not random noise. |
| P3 | Held for the onsets: every BCMH label checked starts at a note onset of the full texture. Its premise was too narrow: the reduction changes what sounds at an onset (item (a)), not where the onset is. |
| P4 | Not counted exactly; by inspection the *When in Rome* file has more labels in each case, mostly at passing sevenths and pivots [reading]. |
| P5 | Opening key held, 5 of 5. Key-change counts differ in 1 of 5, not in 2 or more, and that one is an error, not a reading. The reading differences show in placement: item (e). |
| P6 | Held: root is the component least affected, and the losses are mostly the quality component. |
| P7 | Failed: none of the five pairs is identical. 004's two files are different texts of equal length. |

## 5. What this hands to the design of chapter 4 (findings, not statements)

1. **Grade BCMH from its `**harm` spines, read under a reading pinned for them** (they use `V(64)`, `%` and inline key
   prefixes), and not from the translated `analysis_BCMH.txt`. The translation's one change found moves the root of
   every cadential six-four. This settles OI-179's translation defect on these five in favor of the original files.
2. **M-S28 (f), ratified with chapter 3, does not fire on the side-by-side pivot form, and its `||` reading cannot be
   pinned per corpus inside *When in Rome*.** The reading needs pinning per source (M-S9 (d)'s provenance record).
   This bears on a ratified statement, so it goes to the user as a finding before anything is written [reading].
3. **One error in one annotation can outweigh every reading difference in a chorale** (003: 15 of 40 quarters, against
   at most a few quarters from (a) to (c) in any case). The design has to say how a detectable inconsistency (labels
   naming chords that do not sound, over a passage) is counted. Convention 1 (iii) bars a correction of ours from
   entering the measurement, so the choice is between publishing the figure with and without such passages, with the
   class shown per annotation, and other forms. This is a real design question for chapter 4 [reading].
4. **The reduction does not need an alignment transform on these five: its onsets are the score's onsets.** Its
   effect is on content (where a passing seventh is placed, whether a moving voice makes a chord). That is pace and
   non-chord-tone judgment (M-S2), filtered through the reduction's own convention. So the proxy's excess over true
   agreement between two annotators is expected mainly in the quality component and in segmentation (M-S13)
   [reading]. This sharpens, and does not discharge, the proxy premise recorded on 2026-08-12.
5. **The two annotations agree closely over long stretches.** Whether the later one was made with the earlier in view
   cannot be told from the files. Their independence is a declared bound (#24) on any figure from this pair
   [reading].
6. **Before the statements, a census is owed.** No dual-annotated corpus outside BCMH has been counted: which *When
   in Rome* pieces hold two or more human analyses from different sources, and whether TAVERN or Dilemmadata are held
   (`docs/score_inventory.md` names neither). It is mechanical, read-only work for Claude Code. Principle #21 leaves
   the choice between a true agreement figure on other music and a proxy on this music to this phase, and the census
   is what that choice needs [reading].

*Provenance: written by the file tools from staged copies; no shell command read a working-tree file. Two shell
searches were attempted early in the sitting, before any file of this trace, and were refused.*
