---
name: casd-greenfield-converge
description: Finish CASD adoption of a new project, turning the intake from one or more casd-greenfield-from-* entry skills into a capability map, a glossary where terms matter and a first change that creates the initial capabilities. Use when an intake record exists in openspec/adoption/intake.md and its open questions that block the first capabilities are answered.
metadata:
  kit-version: "0.4.6"
---

# Start a new project: convergence

**Outcome:** the project set up for CASD; a capability map the developer has approved; a glossary for the terms whose meaning affects behavior; and a first change, approved, applied and archived through the lifecycle skills, that creates the initial capabilities with their Purpose. The hold state and next eligible work are set in `openspec/config.yaml`.

## Procedure

1. **Merge the intakes.** If several entry skills ran (a brief and a prototype, say), they share one `openspec/adoption/intake.md`. Where two starting points disagree, show the developer both, with their user-visible consequences, and record the decision. A `leaning` candidate needs the developer's confirmation before it enters the first change.
2. **Draw the capability map** in `openspec/adoption/capability-map.md` (template below). A capability is a coherent area of behavior a user or operator can observe, small enough to own its requirements and large enough to change on its own. Name the dependencies between capabilities and the order in which they become eligible. List requirements that constrain several capabilities separately, each with the capabilities it constrains. Commit the draft, ask the developer to approve it at that commit, then record the approval in the map, naming that commit, and commit again.
3. **Write the glossary** where a term's meaning affects behavior: one entry per term, with its definition, what it is not, and the decision behind it. Use the project's glossary file if it has one, or create `GLOSSARY.md`. Skip it if no term needs it, and say so.
4. **Set the project up** with `casd-setup`. In `openspec/config.yaml`, put every capability except those of the first change on hold, and name the first change as the next eligible work.
5. **Choose the first change.** It creates the capabilities the developer wants first, usually the one other capabilities depend on, and carries the candidate requirements the intake marked as accepted for them, with any cross-cutting requirement that constrains them. Keep it small: one or two capabilities is better than all of them.
6. **Run the lifecycle on it:** `casd-frame` (the Purpose drafts come from the map), `casd-depth`, `casd-specify`, then `casd-apply` for each task and `casd-accept` to archive it. Candidate requirements outside the first change stay in the intake and the map until their own changes.
7. **Record the adoption** in `openspec/adoption/review.md`: the starting points, the approvals, the first change's archive commit, and the gaps you hit in these skills. If an entry skill you used is marked *provisional*, report the archived change and the gaps to the kit's maintainer, who fixes the gaps and lifts the note in a kit release. An adoption that went through several entry skills counts for each of them. Never edit the installed skills. Set the next eligible work.

## Intake template

```markdown
# Adoption intake

Starting points: <idea, brief, research, prototype, rules, design>, with their sources at `<commit>`.

## Candidate requirements

| ID | Statement (observable) | Source | Confidence | Status |
|---|---|---|---|---|
| <C1> | <what a user, operator or test will observe> | <link> | <stated, derived, assumed> | <accepted, leaning, proposed, rejected, open> |

## Terms

- **<term>:** <meaning, and what it is not>. <Mark a placeholder term as such.>

## Out of scope

- <what the developer excluded, and why>.

## Open questions

- <question>: <owner>, <what it blocks>, <what will settle it: research, a prototype, a design session, the developer>.
```

## Capability map template

```markdown
# Capability map

Approved by the developer on <date> in <where>, as drafted at `<commit>`.

| Capability | Purpose (draft) | Depends on | Candidate requirements | Order |
|---|---|---|---|---|
| <name> | <what it is for, at least 50 characters> | <capabilities> | <C1, C4> | <first, then …> |

## Cross-cutting requirements

<Candidate requirements that constrain several capabilities, or "None.">

| Candidate | Constrains | Enters the specs |
|---|---|---|
| <C9> | <every capability, or those named> | <with each capability's first change, as that capability's own requirement> |
```

## Informed by

Osmani `spec-driven-development` (a capability map before specifying, and a scoped first version) and `planning-and-task-breakdown` (dependency order); Pocock `domain-modeling` (a glossary of terms that matter, with their decisions) and `codebase-design` (capabilities as deep modules with small interfaces). Adapted so the map and glossary feed one ordinary first change, and the lifecycle skills, not a separate setup phase, create the baseline.
