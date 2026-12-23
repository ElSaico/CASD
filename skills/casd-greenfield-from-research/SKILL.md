---
name: casd-greenfield-from-research
description: Start a new CASD project from a research question whose answer decides what to build, such as whether an approach is feasible, what an external system allows, or what users need. Use when the developer cannot say what the project should do until something is found out.
metadata:
  kit-version: "0.4.6"
---

# Start a new project: from a research question

**Outcome:** a committed research note answering the question with cited, dated sources and a confidence for each finding, and an intake in `openspec/adoption/intake.md` whose candidate requirements come only from findings the developer accepted, ready for `casd-greenfield-converge`.

## Procedure

1. **State the question** with the developer: what decision depends on it, what answer would change the project, and when to stop looking. Write it at the top of a note in `research/`, or where the project keeps research.
2. **Go to primary sources:** official documentation for the version that would be used, specifications, source code, papers, data, or direct observation. Record for each source its link, its version or retrieval date, and what it says. Secondary sources may point the way; cite them as such. If a primary source is temporarily unavailable, record what you tried, when and what happened, continue with what does not depend on it, and keep the affected claims as open questions until the source is back. Do not settle them from memory or from a secondary source.
3. **Observe when you can.** If a claim can be checked by running something small, run it and record the command, the environment and the result, dated. Never present an inference as an observation.
4. **Write the findings,** each with a confidence: `confirmed` (a primary source or an observation), `likely` (consistent secondary evidence), or `unknown` (no evidence either way, or sources conflict). Keep conflicting sources side by side.
5. **Spread across sessions when needed.** If the question splits into sub-questions that take more than one session, keep a short map in the note: each sub-question, its status, what it depends on, and a link to its resolution.
6. **Present the answer** to the developer with its limits, and ask which findings the project should build on.
7. **Fill the intake** (template in `casd-greenfield-converge`). If another entry skill sent you here, such as `casd-greenfield-from-idea` with a parked question, commit the note and return to that skill instead: it fills the one intake, from its own notes and the accepted findings together. Otherwise: candidate requirements only from accepted findings, each linking to the finding. Findings marked `unknown` become open questions, or a riskiest assumption to test with `casd-greenfield-from-prototype`. Commit, and continue with `casd-greenfield-converge`.

## Informed by

Pocock `research` (primary sources captured as one cited note in the project's research location) and `wayfinder` (a map of sub-questions across sessions); Osmani `source-driven-development` (versioned, authoritative sources, with unavailable or conflicting evidence flagged). Adapted so the note is committed with the project, and only findings the developer accepts become requirements.
