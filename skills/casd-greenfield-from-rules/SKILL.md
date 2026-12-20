---
name: casd-greenfield-from-rules
description: Start a new CASD project that implements an external body of rules or standards, such as a game's rules, a regulation, a protocol, a file format or an accessibility standard. Use when much of the project's behavior is defined by a document the developer did not write and does not control.
metadata:
  kit-version: "0.4.5"
---

# Start a new project: from external rules or standards

> *Provisional:* not yet carried through a real adoption and one archived change. Record any gap in `openspec/adoption/review.md`.

**Outcome:** the external source identified by edition or version, every clause in scope mapped to a disposition the developer chose, and an intake in `openspec/adoption/intake.md` whose candidate requirements cite the clause they implement, ready for `casd-greenfield-converge`.

## Procedure

1. **Pin the source.** Record its title, edition or version, publisher, date, and where it was obtained. If several editions or variants exist (regional rules, house rules, protocol revisions), ask the developer which one, and record the answer. Check the source's license before copying text into the repository; otherwise link to it and paraphrase.
2. **List the clauses in scope,** keeping the source's own numbering as provenance. If it has none, give each clause a stable reference (section and paragraph) and note it.
3. **Give each clause a disposition** the developer confirms:
   - `adopted`: implemented as written;
   - `adapted`: implemented with a recorded variation and its reason;
   - `excluded`: out of scope, with the reason;
   - `open`: the text is ambiguous or contradicts another clause.
4. **Settle ambiguity with evidence.** For an `open` clause, look for official clarifications, errata, test suites or reference implementations, and cite them. If they do not settle it, the developer decides, and the decision is recorded with the clause.
5. **Look for conformance material:** official test vectors, example files, certification suites or worked examples. List them; they become the checks for the candidate requirements.
6. **Fill the intake** (template in `casd-greenfield-converge`): one candidate requirement per adopted or adapted clause (or per small group of clauses that are only checkable together), stated observably and citing the clause references. Terms the source defines go under *Terms* with its definitions. Commit, and continue with `casd-greenfield-converge`.

## Informed by

Osmani `source-driven-development` (authoritative, versioned sources, with conflicts flagged) and `spec-driven-development` (observable criteria); Pocock `domain-modeling` (the source's vocabulary as the glossary) and `research` (cited notes). Adapted so the source's own clause numbering stays the provenance of each requirement, and every variation is the developer's recorded choice.
