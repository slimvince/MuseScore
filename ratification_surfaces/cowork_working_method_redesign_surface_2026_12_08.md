# Decision surface: redesign of the working method, 2026-12-08

> Written by the Cowork sitting booted on handoff entry 1591, model `claude-opus-5-5`, under Ruling 1 of
> `records/cowork/rulings/cowork_rulings_2026_12_08_redesign_first_sitting.md`. RULED "B", 12:00 (Ruling 1 of
> `records/cowork/rulings/cowork_rulings_2026_12_08_working_method_redesign_sitting.md`). **Algorithm: none.** Nothing here changes the analysis method; every change acts on how we work.
> [checked] measured at the object this sitting; [reading] this sitting's inference.

## 1. What the present method costs (measured)

**Loaded into every session before any work** [checked]:
- `CLAUDE.md`: 162,239 bytes, 1,870 lines, roughly 40,000 tokens. Claude Code and Cowork both inject it whole at every
  session start; it was in this sitting's context in full. It holds 53 starred blocks and 42 archive pointers. Its
  largest sections: the gate and preset policy (47,603 bytes), the conventions (39,495), the guiding principles (25,281).
  Anthropic's own guidance is under 200 lines.
- The user's saved preferences: about 45 dated entries, also injected every session [reading: size not measured, it is
  outside the repository].

**Read at session start by rule** [checked sizes]: `STATUS.md` 12,041 bytes; `DECISIONS.md` 120,603; the gating file
(178,409 bytes, of which one field is read); the standing file's §2 (24,222); the handoff entry (about 6,000). Together
with `CLAUDE.md` a sitting carries on the order of 80,000 to 90,000 tokens before its first piece of work [reading:
bytes divided by four].

**The standing file** `cowork_rules_and_plan_in_force.md` [checked]: 356,042 bytes. Its §6 (the plan) is 313,084 bytes,
88 percent of the file, because every former Next line is stacked and kept.

**Records against product** [checked at the folder listing]: `records/cowork/handoff/` holds 1,807 files, 24.2 MB (1,512
entries and 295 logs; `cowork_away_returns.md` alone 2.4 MB, `cowork_handoff.md` 1.1 MB). `STATUS_ARCHIVE.md` is
2.2 MB. The five specification files the last phase produced total about 1.06 MB. The record of how we worked is
more than twenty times the size of what the work produced.

**Work per sitting** [checked at the leaner-method surface §1]: the first edit list took 11 sittings for 63 edits
(about 6 per sitting); the second took 7 sittings for 61 (about 9). Each edit is a few lines of documentation.

## 2. Published practice (web search, this sitting)

1. **Context is a finite budget; more context lowers accuracy** ("context rot"). Keep the smallest set of instructions
   that fully describes the expected behavior, start minimal, and add an instruction only to fix an observed failure.
   Load material just in time by file path, not up front. (Anthropic, *Effective context engineering for AI agents*.)
2. **`CLAUDE.md` under 200 lines; longer files lower adherence.** Workflow-specific instructions belong in skills or
   on-demand files, loaded only when needed. (Claude Code docs, *Best practices* and *Manage costs*.)
3. **A rule that must hold every time belongs in a hook, a deny rule or a check, not in prose**; prose instructions
   are guidelines the model may judge inapplicable. Keep the enforced set small. (Claude Code docs, *Best practices*.)
4. **Continuity between sessions comes from git history plus one short progress file**, not from accumulated
   narrative. A new session reads the progress file, the git log, and picks the next item. (Anthropic, *Effective
   harnesses for long-running agents*.)
5. **A model grading its own work is too generous; a separate evaluator with fresh context is the lever**, used only
   where the task is beyond what the model does reliably alone. **Every harness component encodes an assumption about
   what the model cannot do, and should be stress-tested and removed when it goes stale.** (Anthropic, *Harness design
   for long-running application development*.)
6. **Match the model to the job:** the cheaper model for mechanical work, the strongest for design and judgment;
   verbose reading delegated to a subagent that returns a short summary. (Claude Code docs, *Manage costs*.)

**Academia or Antigravity:** not worth asking [reading]. The practice above is public, consistent across sources and
cheap to read; a commissioned compilation would cost your time and then Claude credits to check it.

## 3. The proposal: what is removed first

Each item: what changes; towards the ultimate objective (maximum-precision inference); towards the principles; its
meta level.

**R1. `CLAUDE.md` cut to a core of at most 200 lines.** The core keeps: the 24 principles, each in one or two lines;
the build and test commands; the handful of conventions every session needs. Everything else moves, unchanged, to
named files read only when a task touches them (the gate block to the measurement work, the register mechanics to the
decisions and open-items registers, the writing standards to the template). The starred history blocks and archive pointers are dropped from
the text; git keeps them.
- *Objective:* positive. Every session gets over 30,000 tokens back for the analysis work, and the rules that remain
  are followed more reliably.
- *Principles:* #6 and #12 kept: nothing is deleted, it is moved or left in git, which #12's recomputable clause
  covers. #10 kept: specifications are untouched.
- *Meta level:* governance apparatus, but it removes apparatus.

**R2. The standing file rewritten as the present state only** (target under 30,000 bytes): the rules as pointers, the
plan as a short numbered list of what is next. The stacked Next lines and Added lines go; git keeps them. This is
already owed under the leaner method's point (3) and the retrospective's §4 item 1.
- *Objective:* positive, the same way as R1. *Principles:* #12 by git. *Meta level:* apparatus, a removal.

**R3. One progress file replaces the numbered handoff entries and their logs.** A single file, overwritten each time:
the state, the step in hand with its progress in work per sitting (the retrospective's P-6 in one line), and the next
step with who does what. History lives in git commit messages. Entry 1591 is the last numbered entry.
- *Objective:* positive (start-up cost falls). *Principles:* #12 by git; your 2026-09-27 rule (no counts of the
  sitting's own reads in the record) is met by construction. *Meta level:* apparatus, a removal.

**R4. Rulings go into one append-only rulings log in git**, one dated entry per ruling with your words, instead of one
ruling-record file per sitting.
- *Objective:* neutral. *Principles:* kept; the record of what you ruled is whole. *Meta level:* apparatus, a removal.

**R5. Everything Cowork writes is in git the same day.** Either Claude Code commits at the end of every step, as the
leaner method already says, or you allow Cowork one narrow device-shell act: `git add` and `git commit` of the files it
wrote, nothing else. The second ends the "not yet in git" state, which is what forces the stacked former wordings and
the landing dispatches. Condition: git deletes its own lock files, so the device shell needs your delete permission
for `C:\s\MS`. Cowork still writes dispatches and never runs them (D-252).
- *Objective:* positive. *Principles:* #12 is better served (git is the record). *Meta level:* apparatus.

**R6. A decision surface only where an algorithm changes or a real choice remains.** Working-method and
documentation changes are made and reported. The full surface form (all alternatives, three grounds, recommendation,
question in a later turn, one per turn) stays for algorithm decisions and for anything you name.
- *Objective:* positive (time goes to the analysis). *Principles:* #14 unchanged (behavior changes still ratified).
  This is the `CLAUDE.md` decision-surface order's own step 2 applied. *Meta level:* apparatus, a removal.

**R7. Checks by tool, and a fresh-context reviewer only where judgment is needed.** Mechanical checks (equality of
words, blobs, counts, conventions) are scripts run by the writer. A judgment check is a subagent or a new session
given only the artifact and the question, not a whole sitting with the standing reads. The labels [checked],
[relayed], [reading] stay on claims that carry a decision, and are dropped elsewhere.
- *Objective:* positive. *Principles:* #19 kept (tools established once); #15 kept. *Meta level:* apparatus.

**R8. Model routing.** Opus for design, derivation and decisions; Claude Code with Sonnet (or Codex Sol, by your rule
of 2026-12-03) for mechanical batches; paper reading by a subagent that returns a short summary, checked at the paper
where a claim carries load.
- *Objective:* neutral to positive. *Principles:* kept. *Meta level:* order of work.

**R9. Rules that must never be broken become hooks or guards; the remainder stay guidelines.** The repository already does
this for the read guard and the local-patches check. Candidates: the working-tree read rule, the upstream-push ban,
the bash exit-code rule.
- *Objective:* neutral. *Principles:* #19 strengthened. *Meta level:* apparatus.

**The one addition, said plainly (U-1): R10, a size cap checked by tool.** A small check fails when `CLAUDE.md`
passes 200 lines or the progress file passes a set size, and a new standing rule must name what it replaces. It is a
tool check, not a reading duty, and exists so that the drift you found does not return unseen.

**What stays:** the principles' substance; the specifications and the algorithm; verification of Claude Code runs at
the git objects; your rule that I tell you unprompted when the method grows heavier than the work.

## 4. Alternatives

- **A. All of R1 to R10 in one go:** one Claude Code run (Opus) drafts the new `CLAUDE.md` core, the new standing
  file and the progress file; you review the three diffs once.
- **B. Staged, with measurement:** first R1, R2 and R3 (the three that carry the start-up cost); measure work per
  sitting on the next real step against the 6 to 9 edits per sitting above; then R4 to R10.
- **C. Only what is already owed:** R2 alone; nothing else changes.

*Towards the objective:* A and B return the most capacity to the analysis; C returns little, because `CLAUDE.md` and
the entries remain. *Towards the principles:* all three keep #12 through git; A carries the most risk that a moved
rule is missed in the first sittings after, B bounds that risk by stage; C carries none. *Meta level:* all three act
on apparatus, each removing it.

**Recommendation: B.** It takes the largest cost first, measures whether it paid before the remainder is done (your
measure-before-build habit, and your 2026-09-08 rule that a measured gain is harvested), and any loss is one git revert.

*Provenance: sizes from the staged files and the device folder listings of `C:\s\MS` and
`records/cowork/handoff/`; practice from web search and fetch of the Anthropic and Claude Code pages named above. No
device-shell call was made.*
