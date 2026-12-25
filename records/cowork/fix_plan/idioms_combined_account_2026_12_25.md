# Which idioms are worth knowing when inferring? The combined account

This combines my own research with Academia's reply. It replaces my proposal from earlier this evening, its question, and my first report on the research. Nothing has been measured and nothing in the program has changed.

## 1. The short answer

- **Academia and I reached the same main conclusion independently.** Neither of us found any test showing that knowing the style of a written score makes its chords, keys or Roman numerals more correct. Our five idioms are untested for this purpose.
- **Separate values for each of the five idioms are not a good plan.** In the clearest published test, fully separate models per genre did worse than one common model.
- **Your idea is the best first step:** try different settings and see what happens. It shows which settings matter before we decide anything about idioms.
- **Academia added one thing I had underrated:** for finding the main key of a piece, several alternative methods combined beat the best single one, without anyone knowing the style.
- **Both questions are rephrased** in section 9.

## 2. What the research shows

A point below always means one percentage point.

**Does style knowledge help?**

- **Chords in recordings (2012, 522 songs):** one common program got 63.6 % right. Separate programs per genre got 61.6 %, because some genres had too few songs to learn from. The best version, where the genres partly shared what they had learned, got 67.0 %.
- **That gain may not come from knowing the genre.** When the program had to guess the genre itself, it was right only about one time in ten, and still got 66.8 %.
- **Keys in recordings (2017):** compared with training on mixed music, training on the right style gained 4 to 5 points. Training on the wrong style lost 7 to 12. A year later, a larger program trained on all the music did about as well as the specialised ones, or better.
- **Written scores, mixed training (2021 and 2025):** these studies count fully correct Roman numerals. In one, varied classical music did no harm on Beethoven sonatas. In the other, adding other collections made the result about 5 points worse on one large collection and 1.5 points better on another.
- **The matching composer isn't always the best teacher (2021).** One study learned which notes usually sound in each type of chord. What it learned from art songs named Beethoven's chords better than what it learned from Beethoven himself, 70.2 % against 66.4 %. It was told where each chord began and ended.

**Chord types that suit the music (2019).** In 59 rock scores, allowing suspended and power chords raised the share of correct chords from 66.0 % to 69.4 %. This is the closest thing we found to style knowledge helping on written scores, but nobody told the program the style.

**What helps without any style knowledge?**

- **Combining alternatives (2019, 982 classical pieces, half for learning and half for testing):** the best single method found the main key of the piece in 91.3 % of the pieces. A combination of 18 variants reached 94.4 %. It was tested only on the main key, not on chords or key changes.
- **Strong and weak beats (2019):** without them, the share of correct chords in Bach chorales fell from 83.6 % to 77.7 %. This was a single trial.

**What helps little, or harms?**

- **Which chord follows which** gave about half a point in recordings, once the program knew how long chords tend to last. Our five idioms were found from exactly this kind of information.
- **The program's own guess as a hint.** In one study of classical scores, giving the program its own guess of the key lowered the share of correct chords slightly, from 68.1 % to 67.6 %. In another, which measured scale degrees, its own guess lowered the result from 76.2 % to 74.9 %, while the true key raised it to 85.9 %.

**Which distinctions are real?**

- **Classical, jazz and popular music clearly differ in harmony.** Finer genre names overlap too much.
- **Many differences are a matter of degree:** how often chords are inverted, how common sevenths are, which modes are used. Neither of us found a test of whether telling a program these things makes it more accurate.
- **The number of groups is a choice.** A study of 730 pop songs found no natural number of harmonic groups.

## 3. Where Academia and I agree and differ

**We agree** on the main conclusion, on the most important studies, and on nearly every figure we both quote.

**Where we differ, or one of us adds something:**

- **An early rock experiment (2007).** Academia counts it as weak support for separate values. On recordings of 28 Beatles songs, a program trained on rock got 72.2 % right, against 65.7 % for one trained on all styles. I give it almost no weight. It learned from chord labels made by a machine, and when diminished chords were also allowed, a program trained on blues beat the rock one on the same songs.
- **Folk and early music.** I had found no folk music with written-out parts and human analyses. Academia found polyphonic songs from Epirus in Greece, and a few excerpts by Palestrina. Their analyses are written as simplified scores, not as chord names, and no licence is stated.
- **Jazz.** Academia found no suitable jazz. I found one new collection of 76 standards, but its chords are those on the lead sheet and not an analysis of the notes played. So in practice we agree: jazz can't be tested properly yet.
- **What to compare with.** Academia stresses that one general model, learned from varied music, must always be the comparison. I agree, and have added it to the plan.

**What I checked.** I went back to the original papers or pages for the figures in section 2 and for the rock experiment, and they agree with what both of us report. Several of Academia's 26 sources I have not read, or know only from their summaries. No conclusion here rests on them. I could not confirm how many Epirus and Palestrina files there are.

## 4. Music we could test on

- **We already hold** classical music, early music (among others Monteverdi, Schütz and Frescobaldi) and some late Romantic and early 20th-century music, nearly all with human analyses. Most of these collections may be used for testing, but not for values we distribute.
- **Pop, a correction:** I wrote that we have no full pop scores with human analyses. We still hold none, but two collections might be used:
  - **POP909-CL** has 906 Chinese pop songs with melody and piano. Musicians corrected the chords and keys. Its licence is a free one, but it speaks only of software, so the rights to the songs are unclear.
  - **RWC** has 100 pop songs with all instruments. Its chords describe the recordings, and it may not be used commercially.
- **Their limits:** both are MIDI files, which don't say whether a note is F♯ or G♭. Our analysis uses that. Neither has Roman numerals.

Your ruling of 10 October waits for *licensed* annotated music in a second idiom. Neither collection clearly meets that yet, and nobody has checked which idiom they belong to.

## 5. Your idea: try different settings and see what happens

**Neither of us found anyone who has done all of it for harmony.** Parts of it have been done, and our own signed fitting design planned something close to it for the old analysis. I found no record of it for the new one.

**Where a setting or a hint could go in,** read from the code:

| Place | What it decides, musically |
|---|---|
| Opening key | How much the key signature and a declared mode count |
| Notes against chords | How well the sounding notes must fit a chord |
| Spelling | How much F♯ rather than G♭ says about the key |
| Bass | Which chord note is expected in the bass |
| Chord change | On which beats a new chord is expected |
| Chord succession | Which chord is expected after which |
| Key change | How readily the key changes, and to where |
| First chord in a new key | Which chord a new key tends to begin with |
| Cadence signs | How much the leading note moving to the tonic counts as a cadence. Three other signs are switched off today: the tritone, dominant to tonic in the bass, and the fermata |
| Chord list and modes | Which chords and modes can be answers at all |
| Fixed limits | A chord is considered only if its root is struck in that stretch, so a rootless jazz voicing can't be named correctly. The program also limits how many successive changes of notes one chord can be read across: four. |

The first nine rows hold thirteen settings that can be turned up and down. The last two need a trial version of the program.

**The steps:**

1. **See what moves.** Turn each setting down and up on very different music, then try some random combinations, because settings affect each other. This needs no human analyses. It shows what matters, not what is right.
2. **Try hints at particular places,** which is your finer-grained idea. Compare a right hint, a wrong hint and the program's own guess.
3. **See what improves,** on music with human analyses. Compare with one general set of values, which must first be learned from varied music, and with a method that combines the answers of several analyses. The chorales can't decide this alone, because today's values were learned from them.
4. **Only then look for groups.** If some pieces keep preferring the same settings, that may give us the idioms that make sense when inferring. The groups may be sought only in music that isn't kept back for the final test, which is already decided.

**The trap in step 4:** the best of, say, 27 settings on a piece with 100 chords looks about 4 points better by pure luck, according to a simple simulation. So a setting must be chosen on one half of a piece and judged on the other half, and the groups must beat random groups of the same size.

**The time:** for the chorales, the first look means 24 runs: each setting down and up where possible, plus one normal run. One run over the 352 chorales took 6 to 7½ minutes in the last measurements, and up to 14 in others. That makes about 3 hours, perhaps 6. A hundred random combinations take 10 hours or more. Other music comes on top. I have no figure for it, so a few passages would be timed first. Trying every combination would never finish.

**When:** step 1 can come after the values have been learned again in group 3 of the fix plan, because that changes the settings we would be trying. Step 2 needs a trial version, so its timing depends on your answer about that. Steps 3 and 4 should wait until the known errors that mostly hit other music are fixed, or those errors will look like differences in style.

## 6. What this means for the four approaches

- **The five idioms, each with its own values:** possible, but the evidence speaks against fully separate values.
- **Groups found from what improves the inference:** promising, but nobody has tested it.
- **Properties by degree, such as how chromatic the music is:** they describe music well, but nobody has shown that they improve the inference.
- **One general set of values from varied music:** the comparison that everything else must beat. It doesn't always win.

If style knowledge is used in the end, the evidence points to a common base with some differences on top. That would need a new decision from you, because you have decided that values are fitted per idiom, and that the analysis reads no style label.

## 7. What it changes in the removal list

**Nothing on the list needs to stay in the program for the sake of idioms.** Academia's reply doesn't change that. I would add three things:

- **Write down what the Jazz numbers expected** before they go: a lightly sounding ninth belongs to the chord, C–E–G–A over C is C6, and Dorian, Mixolydian and Lydian dominant are common. They are untested expectations that we can try later.
- **Keep the jazz scores, without the Jazz label.** Our list of extra scores has 134 with that label, and some of them are really pop. Step 1 needs varied scores and no analyses, so they become useful.
- **Don't give the Baroque and Default chord values the name of an idiom.** This departs from your wish to translate where possible. One value was fitted on Bach chorales and the rest were set by hand, and in a small trial the chorales spread over several idioms.

## 8. How sure this is

- **The clearest style tests are on recordings,** where the program must also guess which notes sound. Results may differ for scores.
- **I read the papers through a tool that extracts text,** not page by page. Academia says it read most of its main sources in full, and some of the background ones only as summaries.
- **"We found no test" is not proof that none exists.** My search for work like your idea was cut short by a limit on page requests, but Academia's search didn't find any either.

## 9. The two questions

### Question 1. May Jazz be removed completely, and Baroque and Default as things we test against, with the three additions in section 7?

You have already ordered this for Jazz and Baroque. Default is on the list because it is the same kind of preset. The question is whether the list is right. It includes the Jazz button in the preferences, which users can see. The Baroque button stays until the old analysis is retired.

**(a) Yes, with the three additions.**
- *Objective (inference precision):* no effect on the new analysis, which ignores the presets. Whether the Jazz button still affects anything MuseScore shows today hasn't been checked.
- *Principles:* follows your order, except that the Baroque and Default values are not translated into an idiom. It keeps what may be useful later.
- *Meta:* a little writing before the removal. In both (a) and (b), saved Jazz settings on users' computers must be handled first.

**(b) Yes, exactly as listed.**
- *Objective:* the same as (a).
- *Principles:* follows your order to the letter. Whether the jazz scores stay is still left open.
- *Meta:* slightly less work now, but the expectations are harder to find later.

**(c) Wait until the idioms are settled.**
- *Objective:* the same as (a), with no gain from waiting.
- *Principles:* goes against your order.
- *Meta:* the misleading labels stay.

*I recommend (a)*, because it does what you ordered and keeps the musical ideas behind the numbers.

### Question 2. What should we do first to find out which knowledge about a piece helps?

**(a) Your idea, in the four steps of section 5.**
- *Objective:* unmeasured. It doesn't improve precision by itself, but shows where an improvement is possible.
- *Principles:* follows what you said, that we first need to know what matters. Step 1 only measures. Steps 2 and 3 need trial versions, which touches your rule that nothing is coded to solve inference problems before the refactoring, the design and the methods are finished. I would ask you separately before building one. Groups from step 4 would conflict with the decided way of finding idioms, so they would be kept apart from the five and come to you.
- *Meta:* a few hours of computing for the first look at the chorales. Step 3 is more work, because a general set of values must be learned for the comparison.

**(b) Learn one general set of values from more varied music right away.**
- *Objective:* unmeasured. It could improve precision sooner, since today's values know only chorales. In published tests it sometimes helped and sometimes hurt.
- *Principles:* goes against your decision that values are fitted per idiom, if it is used in the program for several idioms.
- *Meta:* more work before we know which settings matter. Values for the program itself would need freely licensed music.

**(c) Learn separate values for each of the five idioms.**
- *Objective:* unmeasured for us. In the clearest published test, separate programs did worse, because some groups had too little music. We have the same shortage.
- *Principles:* fits your decision that values are fitted per idiom, but relies on groups that were never tested for this.
- *Meta:* needs the most annotated music, and we lack it for most of the five.

**(d) Combine several alternative analyses, without any style knowledge.**
- *Objective:* unmeasured for chords and Roman numerals. It gained 3 points for finding the main key of classical pieces.
- *Principles:* reads no style label. But it adds a new part to the program, which must first prove its worth.
- *Meta:* the program would analyze the same music several times, so each click could take longer. The way of combining must also be learned from annotated music.

**(e) Wait for annotated music in a second idiom.**
- *Objective:* precision stays as it is.
- *Principles:* follows your ruling of 10 October to the letter.
- *Meta:* no work now. There is no date for that music, and the two pop collections have unsolved licence questions.

**Not offered now:** steering by properties such as how chromatic the music is. Your ruling of 10 October set that aside until annotated music in a second idiom arrives. If step 3 points to it, I will ask you.

*I recommend (a)*, because it first shows which settings matter. Step 3 then includes a trial of (b) and (d). A yes approves the plan only. The exact settings and scores come to you before anything is measured, and what to do afterwards will be its own question.
