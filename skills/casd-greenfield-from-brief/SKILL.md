---
name: casd-greenfield-from-brief
description: Start a new CASD project from a written brief, such as a product description, a client request, a pitch or a requirements email. Use when the developer hands over a document describing what to build and no code exists yet.
metadata:
  kit-version: "0.4.3"
---

# Start a new project: from a written brief

> *Provisional:* not yet carried through a real adoption and one archived change. Record any gap in `openspec/adoption/review.md`.

**Outcome:** the brief committed unchanged as a source, and an intake in `openspec/adoption/intake.md` in which every statement of the brief is classified and every ambiguity that could change the result is answered or listed as open, ready for `casd-greenfield-converge`.

## Procedure

1. **Freeze the brief.** Commit it as received, in `docs/sources/` or where the project keeps sources, with its author and date if known. Later answers are recorded beside it, never edited into it. Ask before committing anything the developer marked confidential.
2. **Classify every statement** of the brief:
   - a *requirement*: something a user, operator or test will observe;
   - a *constraint*: a limit on how it is built (platform, budget, deadline, technology);
   - an *assumption*: something taken as true but not shown;
   - a *non-goal*: something explicitly excluded;
   - *context*: background that does not commit to anything.
3. **Find the gaps.** Look for missing users, missing failure behavior, unmeasurable words ("fast", "secure", "simple"), contradictions, and terms used in more than one sense. For a technical constraint, check the dependency's documentation before asking.
4. **Ask in rounds.** Group the independent questions, each with a suggested answer and its consequence, and wait between rounds. Ask a question that depends on another only after the first is answered.
5. **Fill the intake** (template in `casd-greenfield-converge`): each requirement becomes a candidate with a link to its line in the brief, marked `stated`, or `derived` when it rests on an answer. Constraints and non-goals go under *Out of scope* or into the notes the first change's design will need. Unanswered questions go under *Open questions* with what they block.
6. **Commit,** and continue with `casd-greenfield-converge`.

## Informed by

Osmani `spec-driven-development` (clarification, boundaries, observable success criteria) and `source-driven-development` (checking technical claims against versioned documentation); Pocock `grilling` (rounds of prerequisite-ordered questions with suggested answers) and `to-spec` (synthesis from existing material without another interview). Adapted so the brief stays an unedited source and every derived requirement points back to it.
