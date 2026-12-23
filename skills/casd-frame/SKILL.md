---
name: casd-frame
description: Frame the outcome of a new CASD change before anything is specified. Use when the developer asks for new behavior, a fix with user-visible effect, or a new capability, and no change folder exists for it yet.
metadata:
  kit-version: "0.4.6"
---

# Frame the outcome

**Outcome:** a one-paragraph statement of what will be observably different when the change is done, plus the affected requirement IDs and every question that could change the result, each either answered by the developer or explicitly open. Nothing is written to `openspec/` yet except, at the end, the change's `proposal.md`.

## Procedure

1. **Read before asking.** Read the CASD section of `AGENTS.md`, the hold state in `openspec/config.yaml`, the affected capabilities in `openspec/specs/`, any open changes in `openspec/changes/`, and the project's glossary and decision records where they exist. Stop if the work falls in a module on hold.
2. **Check facts yourself.** Answer what the code, tests, configuration or documentation can answer. When a dependency's behavior matters, read its documentation for the version the project pins, and cite it.
3. **Write the success condition.** Describe what a user, an operator or a test will observe, not how it will be built. Name the existing requirement IDs it touches, and the capabilities it creates. Read the Purpose of each capability it touches: if the change would leave a Purpose describing behavior the capability no longer has, the new Purpose belongs to this change (see `casd-specify`), not to a later one.
4. **Surface what could change the result.** List assumptions and alternative readings of the request, each with its user-visible consequence. Ask the developer only about what you could not settle:
   - Several independent decisions: ask them together, in rounds, each with a suggested answer, and wait between rounds.
   - One consequential ambiguity: ask one question at a time until the intent is confirmed, then stop.
   - Uncertainty that will span several sessions: keep a discovery record in the project's research location, with sources, open questions and resolutions, and link it from the proposal.
5. **Settle vocabulary.** When a term's meaning affects behavior, use the glossary's definition, or propose an entry and record the developer's choice.
6. **New capability:** draft its `## Purpose` now, at least 50 characters, saying what the capability is for. It goes at the top of the capability's delta, written in `casd-specify`.
7. **Write `proposal.md`** in the folder that `openspec new change <name>` creates: *Why* (the success condition), *What Changes*, *Capabilities*, *Impact*, and a short *Open questions* list. Then continue with `casd-depth`.

## Informed by

Pocock `grilling` (rounds of prerequisite-ordered questions with suggested answers), `domain-modeling` (glossary and decision records) and `wayfinder` (multi-session discovery maps); Osmani `interview-me` (one question at a time until intent is confirmed), `idea-refine` and `source-driven-development` (versioned, cited sources). Adapted so that findings land in the change's proposal or the project's research record, never in a tracker label or a temporary file.
