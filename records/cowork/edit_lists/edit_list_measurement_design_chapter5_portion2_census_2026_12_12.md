# Edit list — the census of the TAVERN pairs and the chorales placed in chapter 5's second portion: three descriptions corrected, the counts and the stamped totals entered, staleness fixed

> **STATUS: WRITTEN and CHECKED 2026-12-12** by the Cowork session started 09:38 on `records/cowork/progress.md`
> ("Next", item 1), model `claude-opus-5-5`. **Checked by tool** by the writing session: every current text was read
> at the file as it stands on the user's computer (a staged copy at H4's start blob, equal to the file at commit
> `7b8cfa0461…`), and the established applier, `tools/audit/stretch_verify/apply_edit_list.py`, run on a copy of the
> file outside the repository, found each current text once in its turn and gave H5 and H4's expected blob. **Not
> given to a fresh reader:** the list is documentation only, its seven edits rest on two generated files whose figures
> were read at the files, and the user saw every contradiction it corrects before it was written (§1 item 1); the
> writing session's own check of completeness, coherence, correctness and absolutes is §1 item 6 [reading: the
> standing rule of 2026-12-02 to fit the procedure to the task].
>
> **Labels.** **[checked]** read or run at the object by this session; **[relayed]** taken from a record not re-read at
> its home; **[reading]** this session's inference, the user's to correct.

## 0. The run's header (route C: H1, H3, H4, a short H5, H7, H8)

- **H1. The ruling this list carries out.** The rulings log `records/cowork/rulings/cowork_rulings_log.md`, entry of
  2026-12-12, 09:50: the user, shown in chat where the census's counts do not bear out descriptions in the ratified
  text, said *"continue"* to the session's stated next step, writing these corrections as documentation. The census
  is the one the entry of 2026-12-11, 21:08 carried as owed before any figure rests on M-S47 to M-S51, and on which it
  rested M-S50 (f)'s reading (*"no figure resting on it until all 27 pairs are counted"*). **What the list does to the
  algorithm:** nothing. It changes no algorithm of the analysis and no rule of the measurement: it corrects what the
  text says the held files contain, enters counts, and narrows the words *"pinned for the folder"* in M-S50 (f) to the
  27 pairs' files, which (f)'s own heading, *The TAVERN conversions*, already limits it to; the four other files of
  the folder were under M-S50 (a) by that heading [reading]. It changes no code.
- **H3. The three session-start values (ruling 2 of 2026-11-27)**, size plus the count of lines ending in a carriage
  return, as `records/cowork/progress.md` records them: `STATUS.md` 12,041; `DECISIONS.md` 122,453;
  `tools/audit/nongating_apparatus_rows.json` 178,409 [checked: each file's `git hash-object` equals its blob at commit
  `7b8cfa0461…`, so the values of the last run's check stand].
- **H4. The file the edits change, with its blob at the start and its expected blob after the edits** [checked by
  tool: the start blob by `git hash-object` on the device, equal to the file at commit `7b8cfa0461…`; the expected blob
  from the applier's run on a copy]:
  - `cowork_derived_specification_measurement_design_2026_12_09.md` (Edits 1 to 7): at the start
    `78284ef323d772c20d0023ee6e1397ca7b291e12` (397,971 bytes, 3,924 line feeds); after the edits
    `139906b4009a72038a8b704f650c6a753ec0d5ee` (402,009 bytes, 3,959 line feeds).
  - No other file. The applier's report must show exactly this file changed.
- **H5. The applier's expected output:** exit 0; outcome `applied`; checks C1 to C4 all `true`; 7 edits, every current
  text found once in its turn (occurrence count 1); `combined` empty [checked by tool: the run on a copy named in the
  banner].
- **H7. The application commit's subject:** `spec: the census of the TAVERN pairs and the chorales placed in chapter 5's
  second portion, three descriptions corrected, no decision changed (ruling of 2026-12-12, 09:50)`.
- **H8. One-off acts:** NO.

## 1. How the edits were made, and what this side chose — declared

1. **What the count contradicted, and what the user saw.** Three descriptions in §C5.13, M-S50 (f) and M-S51 (d),
   written from K025 with the other 26 pairs marked *"to be counted"*, are not borne out by the count: the two files of
   a pair carry the same `||` and `Form:` lines (true in 23 of 27 pairs); every block a `Form:` line opens but a
   piece's last ends at a `||` (16 blocks per side do not); the `Form:` lines are about one per phrase file (1,110 per
   side against the paper's 1,060 phrases). A fourth point: the folder holds four files that are not TAVERN
   conversions, whose 78 `Form:` lines the TAVERN reading's classes do not cover. The session put these to the user in
   chat before writing anything, with its judgment that none changes a decision of the portion and that no
   alternative remained; the user said *"continue"* (the rulings log, 2026-12-12, 09:50).
2. **The sources of every figure** [checked]: `records/cowork/measurement_design_ch5/census_tavern_pairs_chorales_2026_12_11.tsv`
   (commit `4c36321ea7…`, blob `5382f855…`, its first line naming the clone's commit `aa7539f1cf…`), and the listing
   `records/cowork/measurement_design_ch5/listing_tavern_pairs_2026_12_12.txt`, written by this session with the new
   read-only script `listing_tavern_pairs.py` beside it, which reads the clone through git objects only and stamps the
   clone's commit (the same commit); run twice, it gave the same blob, `34dba6fea0…` (#16). The TAVERN paper's Table 1
   [checked: `C:\s\ms-antigravity\academia_chat_2026-12-11\ch5-q3\sources\q3-devaney-et-al-2015-tavern.pdf`, printed
   p. 729]. Three facts were read at single files and are marked so in the new texts: K501's variation names (the
   clone's object for `K501/analysis.txt`), and BCMH's chorale 001 spine
   (`tools/BCMH_dataset/annotated/chor001_rev.krn`, read whole; the folder is not in git, ignored by `.gitignore`
   line 136 [checked]).
3. **Arithmetic behind the new texts** [checked at the two files]: per side, 1,067 `||` and 1,110 `Form:` lines
   (census part 1, the totals row); coinciding, 1,063 `||` and 1,108 `Form:` positions, texts equal at every shared
   position (part 1: `form_same_pos_other_text` 0 in every row); pairs that differ: WoO 66, WoO 76, K613 for `||`, WoO 72
   and WoO 76 for `Form:` (listing §2, §3), so four pairs and 23 alike; 301 first lines, 809 other, 0 unparsed per side
   (part 1 totals; part 2); 16 blocks per side without a closing `||`, in 8 pairs on side A and 6 on side B, 8 and 10
   of them in WoO 66 (listing §1), so 19 and 21 pairs where every block but the last closes with a `||` (27 − 8,
   27 − 6; in each of those pairs the census also gives `||` = `Form:` − 1, so no `||` stands inside a block);
   Table 1's variations plus one theme against each piece's first lines: equal in 26 pieces, K501 6 against 13;
   1,110 − 1,060 = 50; the four other files: 13 + 2 + 19 + 44 = 78 `Form:` lines (listing §6; census part 2: 78, all
   unparsed); totals without `Tests`: 1,661, 4,755 in 558, 3,248 in 337 (census part 4), against 1,663, 4,758 in 559,
   3,252 in 338 with them (§C5.13 as it stands).
4. **Words authored by this side** (the standing file §2 item 5: documentation-only staleness under the leaner
   method's point (2)). No former wording is kept in the file: its history is in git since its first landing (the
   file's line 601; the leaner method's point (3)).
5. **Not in this list.** The standing file §3 and `records/cowork/progress.md`, rewritten in place by the Cowork side
   and landed by the run; the rulings log's entry of 09:50, appended by the Cowork side and landed by the run. M-S47
   (b)'s TAVERN caution (*"whose `||` stand at barlines where the phrase files were cut"*): still true of every `||`
   the pairs carry (listing §5: none in a pair file stands inside a measure line) [checked]. OQ-M7 and OQ-M15: true as
   written; the untraced points are routed to OQ-M7 by the new texts, which it covers (*"how far When in Rome's
   conversion of them departs from them is not established"*) [checked at its line 2069]. L3 line citations: Claude
   Code's report of the last run asked whether any drifted by the L3 file's six added lines; a search of the committed
   tree for citations of L3 line numbers found none outside the three that list updated and dated records (ruling
   surfaces, earlier edit lists), which cite the file at their own date [checked: `git grep` on the commit
   `7b8cfa0461…`]. The British spellings (`records/cowork/progress.md`, "Next" item 4), a step of its own.
6. **The writing session's check of this list** [checked]: each new text re-read against the census, the listing and
   item 3; every absolute word (*all*, *none*, *every*, *same*) checked against the object that established it and its
   reach: *all 371* and *none* in the chorales rest on census part 3, which counts every analysis file of the
   collection; *none names neither* on the census's `unparsed` 0; BCMH's spines are said read at one file only; the
   K025 pattern is now stated per side with its counts.

## 2. The edits

### Edit 1 — §0: the *section beginning* row, the count done

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
| **section beginning** | What a RomanText `Form:` line gives: a section beginning inside the measure it stands before, the line's text kept as the section's name; a line before the measure that holds the piece's first moment is not counted. In the TAVERN conversions, only the first `Form:` line naming the theme or a given variation is read as one: a reading, read at one pair, on which no figure rests until all 27 pairs are counted (statement M-S50 (a), (f)). |
````

New text:

````
| **section beginning** | What a RomanText `Form:` line gives: a section beginning inside the measure it stands before, the line's text kept as the section's name; a line before the measure that holds the piece's first moment is not counted. In the TAVERN conversions, only the first `Form:` line naming the theme or a given variation is read as one: a reading, read at one pair and counted on all 27 (statement M-S50 (a), (f)). |
````

### Edit 2 — §C5.13, *When in Rome*: the pairs' marks counted, the chorales per source, the census stamped

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  The 27 TAVERN pieces held with two annotators' files (`analysis.txt` and `analysis_B.txt`) all write `||` in both
  files (the census); that both files write `Form:` lines follows from all 58 files of the folder holding them carrying
  one, and was read in one pair. Whether BCMH's files write `||` is not established: the census has no split by source
  (finding 12 of §C5.18). The census file carries no commit of the clone (#16); the clone stands at `aa7539f1cf`
  [checked: its `HEAD`, 2026-12-11], the commit M-S32 records, while Academia counted at `1c61fe41…`. Academia's count
````

New text:

````
  The 27 TAVERN pieces held with two annotators' files (`analysis.txt` and `analysis_B.txt`) all write `||` and
  `Form:` lines in both files [checked: `census_tavern_pairs_chorales_2026_12_11.tsv`, from
  `census_tavern_pairs_chorales.py` beside it, part 1]. Of the Bach chorales, the native `analysis.txt` files write `||`
  in all 371 (2,028 times), and the 100 files translated from BCMH (`analysis_BCMH.txt`) write neither `||` nor `Form:`
  [checked: the same file, part 3]; BCMH's own `**harm` spines, from which it is graded (M-S32 (b)), are not read by
  that census (M-S51 (d)). The first census file carries no commit of the clone (#16); the clone stands at `aa7539f1cf`
  [checked: its `HEAD`, 2026-12-11, and the first line of the census of the pairs and chorales], the commit M-S32
  records, while Academia counted at `1c61fe41…`. Academia's count
````

### Edit 3 — §C5.13, *When in Rome*: the totals with the commit stamped

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  the candidate cause there. The commit stays a candidate cause of the `Form:` difference above only [reading]. The census's 1,663 files include the clone's two files under
  `Tests`.
````

New text:

````
  the candidate cause there. The commit stays a candidate cause of the `Form:` difference above only [reading]. The census's 1,663 files include the clone's two files under
  `Tests`. With the commit stamped and `Tests` left out, the census of the pairs and chorales counts 1,661 analysis
  files, `||` 4,755 times in 558 of them, and `Form:` lines 3,248 times in 337 [checked: its part 4]; the difference
  from the figures above is the two files under `Tests` [relayed: checked by the session that wrote the script,
  `records/cowork/progress.md` of 2026-12-11].
````

### Edit 4 — §C5.13, the TAVERN conversions: counted on all 27 pairs

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
  [reading]. The census's 2,298 `Form:` lines in that folder's 58 files are about twice the paper's 1,060 phrases
  [reading: consistent with one line per phrase in each file of a pair; the four files outside the pairs not
  separated]. Academia's *"two independent phrase segmentations"* (MD5-Q3-C45) is not borne out by the held conversion
  of K025, which carries one shared division; whether the originals hold two divisions belongs to OQ-M7 [reading]. The
  other 26 pairs are not read and are to be counted before a figure rests on any of this; the converter's code was not
  read.
````

New text:

````
  [reading]. Academia's *"two independent phrase segmentations"* (MD5-Q3-C45) is not borne out by the held conversion
  of K025, which carries one shared division; whether the originals hold two divisions belongs to OQ-M7 [reading].
  *Counted on all 27 pairs* [checked: `census_tavern_pairs_chorales_2026_12_11.tsv`, parts 1 and 2, and
  `listing_tavern_pairs_2026_12_12.txt`, from `listing_tavern_pairs.py`, both beside the first census; the TAVERN paper,
  Table 1, printed p. 729]. Each side writes 1,067 `||` and 1,110 `Form:` lines. In 23 pairs the two files carry the
  same `||` and the same `Form:` lines at the same measures. In four (WoO 66, WoO 72, WoO 76 and K613) they differ: each
  side has 4 `||` the other lacks, each one measure from a `||` of the other side or with none there, and 2 `Form:`
  lines one measure from the other side's (*Variation 8 e* in WoO 72, *Variation 2 a* in WoO 76). Where both files place
  a `Form:` line at one measure, its text is the same. So 1,063 of each side's 1,067 `||` and 1,108 of its 1,110 `Form:`
  lines coincide: one division but at these places, whose origin, the annotators or the conversion, belongs to OQ-M7
  [reading]. On each side, 16 blocks after a file's first begin without a `||` closing the block before (in 8 pairs on
  side A and 6 on side B; 8 and 10 of them in WoO 66, before its *Variation N d* lines), so K025's pattern, every block
  but a piece's last ending at a `||`, holds in 19 pairs on side A and 21 on side B. Of each side's 1,110 `Form:` lines,
  301 are the first to name the theme or a given variation and 809 name one named before; none names neither. The 301
  equal one theme plus Table 1's count of variations in 26 of the 27 pieces; in K501 the held files name the theme and
  variations 1 to 5, where Table 1 lists 12 variations [checked at the file's object], not traced (OQ-M7). One first
  line does not end in *a*: *Variation 8 b* in K613, which stands directly after variation 7's closing `||`. The 1,110
  lines per side exceed the paper's 1,060 phrases by 50, so the lines do not stand one to one with the dataset's phrase
  files (K501 names *Variation 5 e* twice [checked at the file's object]); the cause is not traced (OQ-M7). The folder's
  four other files, Bach's *Crucifixus* and the chaconne of the partita BWV 1004 and Purcell's Z730 and Z807, are not
  TAVERN conversions: their 78 `Form:` lines (*Iteration 3*, *Ground*, *Major*) name no theme or variation. The
  converter's code was not read.
````

### Edit 5 — M-S50 (f): the count, and the reading pinned for the pairs

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
- (f) *The TAVERN conversions* [checked at K025, read whole; reading for the other 26 pairs, to be counted; §C5.13].
  Their `Form:` lines mark the dataset's phrase files, and every block they open but a piece's last ends at a `||`. The
  first `Form:` line naming the theme or a given variation (*Theme a*, *Variation 1 a*) is read as a section
  beginning, that of the theme or the variation, which the format paper names as a section label; the other lines
  (*Theme b*, *Variation 1 a2*) name phrases and enter no section value, being graded, if at all, as RomanText phrase
  boundaries under M-S47 through their `||` [reading, pinned for the folder with M-S3 (e); a reading that carries a
  decision, listed for ratification]. The file graded is the one M-S47 (c) names. How many of the census's 2,298
  `Form:` lines in that folder fall in each class is counted before any figure (§C5.18).
````

New text:

````
- (f) *The TAVERN conversions* [checked at K025, read whole, and counted on all 27 pairs; §C5.13]. Their `Form:`
  lines mark the dataset's phrase files, though not one to one, and every block they open but a piece's last ends at
  a `||` in 19 pairs on side A and 21 on side B, 16 blocks per side not (§C5.13). The
  first `Form:` line naming the theme or a given variation (*Theme a*, *Variation 1 a*) is read as a section
  beginning, that of the theme or the variation, which the format paper names as a section label; the other lines
  (*Theme b*, *Variation 1 a2*) name phrases and enter no section value, being graded, if at all, as RomanText phrase
  boundaries under M-S47 through their `||` [reading, pinned for the 27 pairs' files with M-S3 (e); a reading that
  carries a decision, ratified with the portion (the rulings log, 2026-12-11, 21:08)]. The file graded is the one
  M-S47 (c) names. Of each side's 1,110 `Form:` lines, 301 are first lines and 809 other lines; none is of neither
  class (§C5.13). The folder's four other files are not TAVERN conversions; their `Form:` lines are read under (a).
````

### Edit 6 — M-S51 (d): the TAVERN count and the chorales per source

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
- (d) *The ceiling, by M-S34's roles* (findings 3 and 4 of §C5.18). **C (2), TAVERN:** in K025, read whole, the two
  encoders' files carry the same `||` and `Form:` lines, the dataset's one division into phrase files, held only as
  *When in Rome*'s automated conversion (M-S32 (b), whose comparison with the originals, OQ-M7, comes before any figure)
  [checked at K025; reading for the other 26 pairs, to be counted]; agreement on those marks would be that division read
  twice, so TAVERN gives no measured ceiling for these values. **C (1), the chorales:** the native analyses are RomanText
  and BCMH is graded from its own spines (M-S32 (b)); whether either side writes a phrase or section mark the other side
  also writes is not established (§C5.13), so no chorale ceiling is claimed, and a chorale value is never read against
  TAVERN's (M-S34's falsifier). **C (3), the sonata pairs:** the DCML side writes phrase marks and cadence labels, the
````

New text:

````
- (d) *The ceiling, by M-S34's roles* (findings 3 and 4 of §C5.18). **C (2), TAVERN:** the two encoders' files carry
  the same `||` and `Form:` lines in K025, read whole, and in 22 of the other 26 pairs, and in the remaining four all
  but 4 `||` and 2 `Form:` lines per side (§C5.13): the dataset's one division into phrase files, held only as
  *When in Rome*'s automated conversion (M-S32 (b), whose comparison with the originals, OQ-M7, comes before any figure)
  [checked: K025 and the count on all 27 pairs]; agreement on those marks would be that division read
  twice, so TAVERN gives no measured ceiling for these values. **C (1), the chorales:** the native analyses are RomanText
  and BCMH is graded from its own spines (M-S32 (b)). The native files write `||` in all 371 chorales and BCMH's
  translated files none (§C5.13). In the one spine file read, chorale 001, no mark of RomanText's or DCML's kind stands,
  and 3 of the 6 harmony labels on chords whose four voices carry a fermata carry the fermata sign `;` [checked:
  `tools/BCMH_dataset/annotated/chor001_rev.krn`, read whole]: a pause sign, a mark of another kind than `||`, which
  gives no ceiling (this statement's falsifier) [reading]; the other 99 spine files are not read, and what `;` on a
  harmony label means belongs to M-S35 (d)'s pinned reading. So no chorale ceiling is claimed, and a chorale value is
  never read against TAVERN's (M-S34's falsifier). **C (3), the sonata pairs:** the DCML side writes phrase marks and cadence labels, the
````

### Edit 7 — §C5.18's last paragraph: *Not yet done* now done

**File:** `cowork_derived_specification_measurement_design_2026_12_09.md`

Current text:

````
which also moved this portion's terms to §0. **Not yet done:** the TAVERN reading counted on all 27 pairs, with the two classes of `Form:` line and BCMH's
`||` per source.
````

New text:

````
which also moved this portion's terms to §0. **Counted since:** the TAVERN reading on all 27 pairs, with the two classes of `Form:` line, and BCMH's
`||` per source, by `records/cowork/measurement_design_ch5/census_tavern_pairs_chorales_2026_12_11.tsv`, with the
listing `listing_tavern_pairs_2026_12_12.txt` beside it. The counts did not bear out three descriptions written from
K025: that the two files of a pair are the same, that every block but a piece's last ends at a `||`, and that the
`Form:` lines stand one to one with the phrase files. The user saw them on 2026-12-12 and said to continue (the
rulings log, 2026-12-12, 09:50); the edit list
`records/cowork/edit_lists/edit_list_measurement_design_chapter5_portion2_census_2026_12_12.md` corrects them in
§C5.13, M-S50 (f) and M-S51 (d), enters the counts, and changes none of the portion's decisions [reading].
````
