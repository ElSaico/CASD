---
name: casd-greenfield-from-prototype
description: Start a new CASD project from a throwaway prototype, either one that already exists or one built to answer a design question. Use when the developer wants to try something before committing to what the project should do, or brings a prototype that shaped their thinking.
metadata:
  kit-version: "0.4.4"
---

# Start a new project: from a throwaway prototype

> *Provisional:* not yet carried through a real adoption and one archived change. Record any gap in `openspec/adoption/review.md`.

**Outcome:** the prototype's question and verdict recorded with the prototype at a known revision, and an intake in `openspec/adoption/intake.md` whose candidate requirements and open questions come from that verdict, ready for `casd-greenfield-converge`. The prototype's code does not become the product's code by default.

## Procedure

1. **Name the question** the prototype answers: a state model, an interaction, a performance limit, an integration. One question per prototype. For an existing prototype, ask the developer what it was meant to show.
2. **Keep it apart.** Build or keep it in its own folder (`prototypes/<question>/`) or branch, with its own state and no shared code with the product. Record how to run it.
3. **Build only what answers the question.** Hard-code the rest. For a logic question, a small runnable model is enough; for an interface question, a few variants the developer can compare side by side.
4. **Get the verdict from the developer,** after they have used it: what worked, what did not, what surprised them, and which variant they prefer. A verdict is theirs to give, not yours to infer from the code.
5. **Record it** in `prototypes/<question>/VERDICT.md`: the question, the revision tried, what the developer did with it, the verdict, and what is still unknown. Commit the prototype and the verdict together.
6. **Fill the intake** (template in `casd-greenfield-converge`): each behavior the verdict endorses becomes a candidate requirement, stated as what a user will observe and linked to the verdict; each unknown becomes an open question. Implementation details the prototype happened to use are not requirements. Whether any of its code is reused is a design decision for a later change, with its own review.
7. **Commit,** and continue with `casd-greenfield-converge`.

## Informed by

Pocock `prototype` (a throwaway runnable logic model or interface variants, isolated state, and a verdict); Osmani `idea-refine` (testing the riskiest assumption cheaply) and `frontend-ui-engineering` (interface variants judged by use). Adapted so the verdict, not the code, is what carries forward, and any reuse goes through an approved change.
