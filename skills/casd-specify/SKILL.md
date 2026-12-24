---
name: casd-specify
description: Write a CASD change's deltas, design and tasks, and obtain the developer's written approval of its scope. Use after casd-depth, and again whenever scope, behavior or acceptance criteria change materially.
metadata:
  kit-version: "0.4.7"
---

# Specify and get authorization

**Outcome:** a change that passes `openspec validate <change> --type change --strict`, a recorded approval naming the Git revision the developer reviewed, and no implementation started before that approval.

## Procedure

1. **Deltas** in `specs/<capability>/spec.md`, one per affected capability:
   - Clarify boundaries and write observable criteria: each requirement states what SHALL happen, each scenario a **WHEN** and a **THEN** that a test or person can check.
   - Headings carry only the ID. `MODIFIED` repeats the whole requirement, including every existing scenario. A retitle uses `RENAMED`. A removal uses `REMOVED`, and the ID is never reused.
   - A new capability's delta starts with the `## Purpose` drafted in `casd-frame`.
   - An existing capability's Purpose that the change makes stale is rewritten in this change. OpenSpec ignores a delta's `## Purpose` for a capability that already has one, and the archive helper blocks such a delta (observed in OpenSpec 2.4.1). Write the full new text in `proposal.md` instead, under `## Purpose changes`, one `### <capability>` each, at least 50 characters. The helper writes it into the baseline at the archive. A change that only rewrites a Purpose has `skip_specs: true` and no deltas.
   - Keep each requirement's statement, before its scenarios, under 500 characters: strict validation rejects a longer one (observed in OpenSpec 2.4.1). Split a longer requirement into two IDs.
2. **Design** in `design.md`: the decisions and their alternatives, choosing the least complex design that meets the behavior. For a public interface, describe inputs, errors and compatibility. Add the **Security** section when a trust boundary is involved (template below). When a component cannot be observed before approval, because it is not installed yet, name the task that will observe its defaults, and record them in that task's evidence in `tasks.md`, not in the design: an edit to the design after approval blocks the archive.
3. **Tasks** in `tasks.md`, the change's only task list:
   - The first task is the developer's approval of the scope, and it blocks every other task.
   - Vertical slices, each small enough for one fresh session and checkable on its own.
   - Each task names its owner (agent or developer), its explicit blockers and its observable check.
   - Developer-only steps (accounts, purchases, provider settings, production authorization) are tasks owned by the developer.
4. **Validate** strictly, and fix what it reports.
5. **Commit** the change, then ask the developer to review it at that revision. Present the success condition, the deltas, the open questions and, if present, the security note's residual risks.
6. **Record the approval** in `tasks.md`, under the approval task (template below), and commit it. Implementation may start only now.

   If the developer approves from a description before the text exists, write the text, commit it, and record that the approval was of the description, naming the revision that carries the text, and that the developer has not reviewed its wording. Offer them that revision to review.

   The record goes in `tasks.md`, never in `proposal.md`, `design.md` or a delta. The archive helper blocks when those differ from the approved revision, so writing the approval into them would block the change it approves.

If scope, behavior or acceptance criteria change later, update the files, commit, and repeat steps 5 and 6.

## Templates

```markdown
- [x] 0.1 Approve the scope in writing.

  **Approval · <date>.** The developer approved <scope: requirement IDs, design, tasks> in <where: the working conversation, a review comment, …>, after reviewing revision `<commit>`. <One-sentence summary of the decision and any condition attached to it.>
```

```markdown
## Security

- **What is protected:** <assets: credentials, codes, personal data, identities>.
- **What can reach each new component:** <component → who can connect, and what enforces it>.
- **Each hop:** <hop: encryption, authentication, certificate checks>.
- **Pinned defaults, observed on <date>:** <component@version: the relevant defaults as seen on the running component, and which ones this change overrides>.
- **Residual risks, accepted by the developer on <date>:** <risk: why it remains and what limits it>.
```

## Informed by

Osmani `spec-driven-development` (clarification, boundaries, observable success criteria), `api-and-interface-design`, `planning-and-task-breakdown` (checkpoints) and `security-and-hardening`; Pocock `to-spec` (synthesis and test-seam choice), `to-tickets` (vertical slices with blocker edges) and `codebase-design`. Adapted so that everything lands in the change's own files: no plan file, no ticket files, no tracker labels standing in for approval.
