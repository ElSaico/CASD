---
name: casd-greenfield-from-idea
description: Start a new CASD project from a vague idea that the developer has not yet written down, and grow it into a concept over as many sessions as it needs. Use when the developer describes something they want to build in a sentence or two, and there is no brief, prototype or design yet.
metadata:
  kit-version: "0.4.6"
---

# Start a new project: from a vague idea

**Outcome:** a concept the developer has confirmed, written as notes that separate what is settled, what is leaning, and what is parked with what will settle it; then, when the developer is ready to build, those notes frozen in the project's repository and an intake in `openspec/adoption/intake.md` drawn from them, ready for `casd-greenfield-converge`.

## Procedure

1. **Keep the record in notes, not the conversation.** While the concept is in flux it may live wherever the developer keeps notes, such as a notes vault, as one main concept note plus notes for sub-areas and research. Link them to each other and keep the developer's raw idea intact, linked from the concept note.
2. **Settle the frame first.** Ask only what changes everything downstream: what kind of thing it is, what this phase should produce (a concept, a design document, a pitch), and whether any inspiration stays hidden or is shown. One question at a time, each with a suggested answer.
3. **Widen.** Offer many distinct directions, each borrowing one aspect of the idea or inverting it, with why it exists and what it risks. Say plainly when one repeats an existing product. Let the developer accept, reject or reshape each one; do not merge them yet.
4. **Narrow.** Group the survivors into two or three directions. For each, give its value, its feasibility, what sets it apart and its hardest part, then the assumptions hidden in all of them. Recommend one. Name which element is the signature and which only supports it, and let the developer correct it.
5. **Grill in rounds.** Ask every question that can be settled now, each with a suggested answer, and wait between rounds. Accept answers as given:
   - *yes* or a choice: settled;
   - *I lean towards*: leaning, and reopened if anything that depends on it changes;
   - *undecided*, *too early*, *needs research*: parked, with what will settle it: research (continue with `casd-greenfield-from-research` and come back), a prototype (`casd-greenfield-from-prototype`), a later design session, or the developer.
   Stop when every open question is either settled or parked.
6. **Play it back before writing.** Summarize the settled and parked sets and ask whether that is the shared understanding. Write only what the developer confirms. Leave out numbers, thresholds and limits the developer has not given; a design can be settled without them.
7. **Keep the notes consistent.** Treat terms as a glossary, marking placeholders as such. When a term or working title changes, change it in every note and link. When decisions supersede earlier text, rewrite or remove the stale text and duplicates, keeping the decision history short.
8. **When the developer wants to build,** first finish any research or prototype the concept is still waiting for, so that the concept is frozen and the intake filled once, after the last entry skill, with every starting point listed. Then commit the concept notes unchanged to `docs/concept/` in the project's repository, with the date they were frozen, and fill the intake (template in `casd-greenfield-converge`): settled behaviors become candidate requirements marked `stated` or `derived`, leaning ones stay `leaning`, and parked questions keep what will settle them. Commit, and continue with `casd-greenfield-converge`.

## Informed by

Osmani `idea-refine` (divergent then convergent thinking, with assumptions to test and a not-doing list) and `interview-me` (one question at a time for the frame); Pocock `grilling` (rounds of questions with suggested answers), `domain-modeling` (a glossary kept consistent as terms change) and `wayfinder` (open questions parked with what resolves them, across sessions). Adapted so the concept can grow outside the repository while in flux, and enters it frozen only when the developer decides to build.
