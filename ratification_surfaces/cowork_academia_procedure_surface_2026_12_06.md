# Decision surface — how this project takes in Academia's work from now on, 2026-12-06

> **STATUS: DECISION SURFACE, CHECKED BY ITS WRITER, NOT RULED.** Cowork, 2026-12-06 (Stockholm), the sitting booted on
> `records/cowork/handoff/cowork_handoff_entry_one_thousand_five_hundred_twenty_four.md`, at the user's request of
> 18:56: *"We need a procedure going forward taking care of Academia's work that is efficient (minimizes use of LLM
> credits because that is cost in real money AND takes calendar time), effective (makes sure we take care of what
> Academia tells us / it's work is not wasted) and helps us achieve prime objective."* It asks nothing; the question is
> put alone in a later turn. **Procedure only: no specification text and no algorithm changes.** No act of this sitting
> is a commit.

---

## 1. Where we are

**What Academia has given us** [checked by listing and by reading each report's headings and its answer-in-brief
section's length, in `C:\s\ms-antigravity\academia_chat_2026_12_04\co-scientist-outputs\`]:
- **Eight evidence reports**, one per question, each 34 to 75 KB, each opening with a short answer section (12 to 24
  lines) followed by the evidence, paper by paper: (1) human agreement in harmonic analysis; (2) modulation against
  tonicization; (3) competing readings of identical pitch classes; (4) simultaneous non-chord tones that resemble another
  chord; (5) keyboard music and dense textures; (6) enharmonic modulation and pitch spelling; (7) calibrated confidence,
  ranked alternatives and combining analysers; (8) inferring meter and harmony together. Four come with an audit
  workbook or a second-pass audit.
- **Three other pieces**, two of them in Swedish: a comparison of Chemillier's rewrite rules with the Mapping Tonal
  Harmony product, a study of harmonic variety under those rules, and a map of the research landscape around Mapping
  Tonal Harmony. By their headings they are about generating jazz reharmonisations, not about analysing scores
  [reading].
- **The papers**: 74 distinct papers, placed in the research repository's `external_documents/` (entry 1444 §2 item 3)
  [relayed].

**What the record already says about such material** [checked at the standing file §2]:
- A summary of a paper is an untrusted pointer, never evidence; a claim is checked at the paper when a statement of our
  specifications first comes to rest on it (§2 item 26, your idea of 2026-12-03).
- The research is this project's (§2 item 17).
- Your words of 2026-12-05, 02:10 (entry 1524 §2 item 8 quotes them): fetch and read any source they name before it is
  used.

**What has been spent so far** [checked at entry 1524]: one whole sitting for question 1 alone. It read the report and
four papers, and its result was an input to measurement design plus the confirmation that a finding we already had
still stands. Questions 2 to 8 are unread.

**The risk you name.** Read nothing, and Academia's work is wasted: nobody looks at a report when its subject comes up,
because nothing points there. Read everything now, at question 1's depth, and we spend about seven more sittings
checking papers, many of which no statement of ours may ever rest on [reading].

---

## 2. The alternatives

### A — read every report now, at question 1's depth

Each remaining report gets a sitting of its own: the report read whole, and the papers behind its answer checked.
- **Towards the ultimate objective (#4).** Every finding is checked before anything needs it, so a later design meets
  verified facts. But the check is made before we know which claims will carry load, so much of it buys nothing.
- **Towards the principles.** Meets §2 item 26 more than it asks, and checks claims before a statement rests on them.
  Runs against your cost rule of 2026-12-02 (§2 item 16).
- **Meta level.** Acts on research about the analysis, not on the apparatus.
- **Cost** [reading]: about seven sittings now, and the same for each later batch Academia delivers.

### B — route now, check at first use (recommended)

One sitting does the following for all eight reports. It reads only each report's answer-in-brief section and its
section headings, plus the three other pieces' headings, and writes one routing row per report into the one home our
research already has, `reading_pass/research_sorting.md`, as a batch of its own. Each row gives:
- the question;
- what the answer says, in a sentence;
- the papers the answer rests on, and whether each PDF is held;
- **where in our work it bears**: the specification statement, the open item, the measurement-design list in the
  standing file §6, or the coherence review. The bearing is found with `reading_pass/tools/gen_spec_index.py`, as for
  every other batch;
- **when it is to be read**: the step of the plan at which that statement or item is next worked on.

Nothing in a report is treated as fact until a statement of ours first rests on it. At that moment the sitting doing
that work reads the report's relevant section and checks the claim at the paper, under §2 item 26. The three Swedish or
jazz-generation pieces get one row each saying what they are and that they bear on no part of this project, unless you
say they do.

**For future deliveries from Academia, two additions:**
1. **A fixed answer format, asked for in each question we send.** An answer in brief, then one table row per claim:
   the claim, the paper, the page, the exact sentence quoted, and the file name of the held PDF. With that format,
   checking a claim at first use is one look at one page, not a search of a 60 KB report.
2. **Questions come from our open points only.** When a sitting hits a point where facts are scarce (principle #5),
   it writes the question into one queue file, `reading_pass/academia_question_queue.md`, naming the statement or item
   it serves. You send questions from that queue when it suits you. Each answer enters by the same routing step.

- **Towards the ultimate objective (#4).** Every finding is placed where the work that could use it will meet it, so
  nothing is lost. The checking effort goes to the claims that actually carry load, which is where errors would cost
  inference precision.
- **Towards the principles.** One home for research findings (#6), the sorting file; no claim used unchecked (#18,
  §2 item 26); questions aimed at specific open points (#2); your cost rule (§2 item 16).
- **Meta level.** One apparatus act, the routing batch, in place of seven reading sittings; the queue file is small
  and records where each question came from.
- **Cost** [reading]: one sitting for the eight reports; for each later delivery, a part of one sitting; checking at
  first use is paid only when a statement needs it.
- **What it gives up.** A finding that would have changed our plan, found early, waits until its subject comes up. The
  routing row's one-sentence answer is the guard against that: a sentence that contradicts a ratified statement is
  flagged in the batch at once, not left for later.

### C — as B, but the routing done by Codex and checked by sample

Codex writes the routing rows; a Cowork sitting checks them by a declared sample, as for Codex's file batches (§2 item
27).
- **Towards the ultimate objective.** As B, if the check holds.
- **Towards the principles.** As B.
- **Meta level / cost** [reading]: for eight reports, writing and checking a Codex instruction, the run, and the
  checking sitting cost more Cowork context than B's one sitting. It would pay only for a much larger delivery.

### D — leave the reports as pointers, with no routing

- **Towards the ultimate objective.** The waste you name: no sitting meets a report unless it happens to look.
- **Cost:** none now.
- Not recommended.

---

## 3. Recommendation: B, with the two additions

**Towards the ultimate objective:** every finding reaches the work it bears on, and the claims that carry load are
checked at the paper before they do. **Towards the principles:** one home, no unchecked premise, specific questions,
the cost rule. **Meta level:** one routing act per delivery in place of a reading sitting per question.

**Where it goes in the plan** [reading]: the routing batch is one sitting. It can run before or after the axis
ratification act, since neither depends on the other. Its rows that bear on the axis are read at the coherence review,
where the external research is placed already.

---

## 3a. What Academia and Codex (Astra or Sol) could be given to do in parallel — added at the user's words of 19:00

**Why this is here.** You said on the morning of 2026-12-06, in the session booted on entry 1500, that just before the
Academia step we should consider what Codex and Academia could do in parallel, and that session agreed and offered a
line for the next addendum [checked by a search of past chats]. **That line never reached the record**: the standing
file and entries 1444 and 1524 do not carry it [checked by search], so entry 1524 began on question 1 without the
listing. The listing is made here, before anything more of Academia's work is taken in.

**The rule every candidate keeps** [checked at the standing file §2 items 26 and 27]: what they deliver is an untrusted
pointer, checked here before anything rests on it. Nothing that decides a placement, edits a specification or a tool,
or rules on anything goes to them.

**Costs.** Their own credits are not known here. The cost given is ours: Cowork context to write the request and to
check what comes back [reading, each].

| # | Who | Task | What it saves or gains | Our cost | Verdict, a reading |
|---|---|---|---|---|---|
| 1 | Academia | Re-deliver its own eight reports in the fixed answer format of §2 B: one row per claim, with the paper, the page, the exact sentence and the held file name | Makes every first-use check one look at one page; the exact sentences can be checked against the PDFs by a container script, as Codex's 1,819 quotations were (entry 1444 §2 item 2) | A short request written once; a script check when it returns | **Yes.** Its own work, so it knows where each claim came from; it runs while we work on other things |
| 2 | Academia | Fetch the papers its reports name but did not save, for the claims our routing rows mark as bearing on our work, among them question 1's unfetched leads (Delle Grazie and others 2025; Eerola and Schutz 2025) | A claim whose paper we cannot fetch is discarded under your words of 2026-12-05; fetched papers keep it alive | A list produced by the routing batch | **Yes, after the routing batch**, limited to what the rows mark as bearing |
| 3 | Academia | New questions for the axis's bounded gaps: methods measured on scores for part-writing (PW-3) and chord voicing (VC-2), and the search half of the protovoice derivation (shape statement 5) | Where the reading pass found no method, the gap may be fillable; it serves the coherence review | Writing the questions, in the fixed format | **Yes, through the question queue**, from the open points the axis file names |
| 4 | Codex | Draft the routing rows of §2 B (option C) | Saves part of one Cowork sitting | Writing and checking an instruction, a sampled check | **No** for eight reports; worth it only for a much larger delivery |
| 5 | Codex | Draft traces, at the papers, of sorted ledger rows marked "not traced", measurement inputs first | Prepares checks ahead of first use | Writing an instruction; each trace still checked at the page when used | **Not now.** Under §2 item 26 a claim is checked when a statement first rests on it, and that check must be ours, so drafting ahead saves little |
| 6 | Codex | List the papers held twice, in `docs/research_papers/` and in the research repository's `external_documents/` (entry 1444 §3 item 4) | Prepares a placement question carried for later | A short instruction; a hash check of its list | **Not now.** It is a placement question for later, not on the path to the prime objective |

**What follows for §3's recommendation.** B stays recommended, with tasks 1 and 3 sent to Academia now and task 2 after
the routing batch. Task 1 does not replace the routing batch: the routing says where each answer bears in our work,
which only a sitting holding our specifications can say [reading].

## 4. The question, to be put alone in a later turn

Take in Academia's work by B: one routing batch now, checking at first use, a fixed answer format and a question queue
from now on? Or A, C or D?

**A second question, also alone in its own turn (added with §3a):** give Academia tasks 1 and 3 now and task 2 after the
routing batch, and Codex nothing for now?

**Documentation and algorithm.** Procedure only. It files no specification text and changes no algorithm. The decided
method is as the standing file §4 gives it.

## 5. The check of this surface, run by its writer after writing

- Every figure was read at its object: the reports' sizes and the answer sections' line counts by a container search;
  the 74 distinct papers are relayed from entry 1444; question 1's one sitting is from entry 1524.
- The three other pieces are judged by their headings only, and are marked as a reading.
- B's cost and A's sitting count are readings, labelled as such.
