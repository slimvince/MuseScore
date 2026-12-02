# Rulings — parallel inference paths, the placement of everything the external research offers, and retirement by measurement, 2026-12-02

> **STATUS: RULING RECORD.** Cowork, 2026-12-02 (Stockholm), the sitting that booted on handoff entry 1420. An interim
> carrier, landed in git by the next Claude Code run's first act. **No act of this sitting is a commit.** **[checked]**
> means read at the object by this sitting; **[reading]** means this sitting's inference.

---

## 0. How it arose

After step 1 (b) of the research comparison was written
(`cowork_research_methods_comparison_l2_2026_12_02.md`), the user asked how its knowledge is kept and used. He gave the
rulings below in reply to this sitting's answers, two of which misread him (§4).

The user's words, verbatim, in order:

- 16:13 — "How will you use the comparison files going forward? I am VERY concerned that we lose any small piece of
  knowledge (that knowledge can be anything: confirmation, disagreement, alternate possible but unproven path etc.
  ANYTHING.)."
- 16:17 — "Design a fool-proof method/procedure for us that makes sure that all alternatives that are made possible by
  external research (other paths, parallell paths, other algorithms, WHATEVER) are placed in a PROPER place. That
  place might very well be the current specification -  especially as I think we should allow for concurrent
  parallell paths for inference as suggested in the external  research. A lot has been invested in the external
  research for the purpose of prime objective. That investment should be protected."
- 16:21 — "no handoff has been done. most recent handoff-md can be considered waste. You will eventually write a new
  one. I think you misunderstand parallell paths. Those were: inference in the software. Inference in a separate
  workflow looking at scores and not part of actual product to be shipped."
- 16:24 — "Within the software product, there is one entry to doing inference. Within it we have ALREADY allowed for
  (and WANT) several differing results (somehow weighed if possible) if our algorithms gives us alternatives. Within
  our inference machine - in order to collect as many good inference alternatives - we therefore CANNOT forbid
  parallell paths (mutually exclusive or imcompatible or what you want to  call it)."
- 16:26 — "of course, if it is apparent that an alternative "atomic building block" or entire separate path of such
  block NEVER does inference better than the alternatives it should be scrapped."
- 16:27 — "continue".

## 1. Ruling 1 — no piece of knowledge from the research is lost, and everything it offers gets a proper place

Every alternative the external research makes possible (other paths, parallel paths, other algorithms, anything)
is placed in a proper place, which may be the current specification. Every kind of knowledge counts: a confirmation,
a disagreement, an alternative that is possible but unproven. The investment in the research, made for the prime
objective, is protected. The procedure written on this ruling is
`cowork_research_placement_procedure_2026_12_02.md`.

## 2. Ruling 2 — two places where inference runs, and parallel paths inside the product are not forbidden

1. **Inference in the software product.** There is one entry to inference. Behind it, several differing results are
   allowed and wanted, weighed where possible, when the algorithms give alternatives. To collect as many good
   alternatives as possible, parallel paths inside the inference machine are not forbidden, even where they are
   mutually exclusive or incompatible.
2. **Inference in a separate workflow** that looks at scores and is not part of the shipped product. The record
   already places language models there and only there
   (`records/cowork/rulings/cowork_rulings_2026_11_07_llm_test_only_sitting.md`, Ruling 1) [checked].

**Documentation or algorithm.** This ruling states what the design must allow. The current specifications do not yet
say it: FRAMEWORK and the derived L2 specification were searched for words naming a second method (ensemble,
several, multiple or other methods, combining methods or models, mixture), and none was found [checked]; the L2 specification is written for one method (one candidate score normalised over whole readings,
L2-S35; one search rule, L2-S36; one set of fitted weights, L2-S38; masses comparable only within one publication,
L2-S40) [checked]. Writing the statement that admits parallel methods into the specification, and the rule by which
readings from different methods are weighed, changes the algorithm as the specification defines it. Those wordings
are put to the user later, one decision per turn (the procedure, §5). Until then the currently decided method is the
one the derived specifications and FRAMEWORK state.

## 3. Ruling 3 — retirement by measurement

A building block, or a whole path of such blocks, that is shown never to do inference better than the alternatives is
scrapped. [reading, written into the procedure §4 as its test, the user's to correct: "shown" means measured; "never
better" means better on no part of the measurement corpus, beyond the measurement's uncertainty (#24), not merely worse
on average; and because readings are pooled, the test is whether removing it leaves the pooled result no worse
anywhere. A retired item leaves the product, not the record (#12).]

## 4. Corrections of this sitting's own readings

- This sitting's handoff entry 1421, written at 16:00, is void on the user's word of 16:21. Its file is replaced by
  the sitting's new entry under the same name.
- This sitting first read "parallel paths" as several methods inside the product that conflict with principle #6,
  then, after 16:21, as product inference against a separate workflow only. Ruling 2 states both places, and the
  parallel methods inside the product.
- The comparison file's verdicts "ruled on our side" read as shutting alternatives out. They are corrected to "our
  current method rules otherwise" (its banner states the correction).

## 5. What this ruling does not do

It changes no specification text and no algorithm, writes no dispatch, and allocates no decisions-register identity.
The separate workflow's purpose (development only, or also analysis for its own sake) was asked at 16:21 and is not
yet answered.

*Provenance: Cowork, 2026-12-02 (Stockholm), the sitting booted on entry 1420, model `claude-opus-5-5`. The user's
words are quoted in §0.*
