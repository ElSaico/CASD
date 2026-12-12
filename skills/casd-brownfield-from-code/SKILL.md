---
name: casd-brownfield-from-code
description: Start CASD adoption of an existing project that has working code but no written specification. Use when the developer authorizes adoption and the only record of intended behavior is the code, its tests, its documentation and what users see.
metadata:
  kit-version: "0.4.1"
---

# Adopt an existing project: from code without a written specification

> *Provisional:* not yet carried through a real adoption and one archived change. Record any gap in `openspec/adoption/review.md`.

**Outcome:** the code frozen at a recorded revision, and a draft mapping in `openspec/adoption/mapping.md` listing the observed behaviors, each with its evidence and a disposition the developer can confirm, ready for `casd-brownfield-converge`. The code's behavior does not change.

## Procedure

1. **Confirm the authorization** and record it at the top of `openspec/adoption/review.md`, with the date and where it was given.
2. **Freeze the inputs.** Compare the remote and local revisions, list uncommitted work, and record the reference commit the developer names.
3. **Map the surface.** List the public seams through which behavior is observed: user interface, command line, API endpoints, messages, files written, scheduled jobs. Read the README, the tests, the configuration and the commit history for statements of intent.
4. **Decide the scope with the developer.** Propose which areas become capabilities now and which stay unspecified for later changes. Adopting everything at once is rarely worth it; an area left out is recorded as `deferred`.
5. **Describe what the code does,** one candidate requirement per observable behavior in scope. Give each a new ID, its evidence (code path and revision, existing test, documentation line) and a confidence:
   - `tested`: an existing test observes it at a public seam;
   - `observed`: you saw it by running the code, and say how;
   - `inferred`: read from the code only.
6. **Characterize what is untested.** When a behavior in scope has no test, propose a characterization test at the public seam that pins today's behavior, including behavior that looks wrong. List these as tasks for the adoption candidate; do not fix anything.
7. **Ask what was intended.** Behavior that looks accidental, inconsistent or unsafe is a question for the developer, never a silent correction. Each answer becomes a disposition: accepted as is, a bug to fix in a later change, or unresolved.
8. **Commit the draft** on an adoption branch and continue with `casd-brownfield-converge`.

## Informed by

Pocock `codebase-design` (finding the public seams), `tdd` (tests at a public seam) and `grilling` (batched questions with suggested answers); Osmani `test-driven-development` (pinning existing behavior before changing it) and `documentation-and-adrs` (drift between documents and code). Adapted so that observed behavior becomes a candidate requirement only after the developer confirms it is intended.
