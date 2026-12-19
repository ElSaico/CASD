---
name: casd-brownfield-converge
description: Finish CASD adoption of an existing project, turning a draft adoption mapping into reviewed baseline specs, proposed changes and a verified handoff. Use after one or more casd-brownfield-from-* entry skills have produced a draft mapping at a frozen revision.
metadata:
  kit-version: "0.4.4"
---

# Adopt an existing project: convergence

**Outcome:** an adoption candidate with the accepted behavior as baseline specs, pending behavior as proposed changes, every source item mapped to a disposition, the project's own preservation verifier passing and failing where it should, and the developer's recorded acceptance with the hold state and next eligible work in `openspec/config.yaml`.

## Procedure

1. **Check the entry.** The mapping names a frozen reference revision and the developer's authorization. If several entry skills ran (specs and a backlog, say), their rows share one mapping and one reference.
2. **Reconcile before converting.** Give every row a disposition and a target:

   | Disposition | Target |
   |---|---|
   | `accepted` | a baseline requirement |
   | `active` | a requirement in a proposed change |
   | `partial` | both, with what remains named |
   | `deferred` | the module or change it waits for |
   | `retired` | reserved in `retired_ids`, with evidence |
   | `historical` | kept as evidence only |
   | `unresolved` | the open question and its owner |

   A row may point to several targets, and several rows to one target. Show the developer every material contradiction with its user-visible alternatives, and record who settled it and on what basis. A reinterpretation of meaning is the developer's decision, never yours.
3. **Prepare the candidate:**
   - Set the project up with `casd-setup`, if it is not set up yet.
   - Write `openspec/specs/<capability>/spec.md` for accepted behavior only. Each starts with a `## Purpose` of at least 50 characters. Requirement headings carry the original ID; give new IDs only to contracts that had none, and say so in the mapping.
   - Put pending behavior into proposed changes under `openspec/changes/`, each still needing its own approval.
   - Leave the original documents in place, marked historical, superseded at the reference revision, or kept for another named purpose. Do not invent past OpenSpec changes.
   - This import is the one time the baseline is written directly. It is reviewed as a whole, like an archive.
4. **Verify preservation in isolation.** Write or extend the project's own verifier, in `openspec/adoption/`, that compares the mapping's expected IDs, links and dependency edges with what it extracts from the candidate. In a disposable copy, remove an active ID, a required test and a source row, and break the extraction so it returns nothing: each must fail. Run `openspec validate --all --strict` and the project's existing checks at the candidate revision, and record the exact results. Keep changes to traceability tools apart from application behavior in the review.
5. **Record the acceptance and handoff** in `openspec/adoption/review.md`: present the differences, the withheld records, and every check that failed or did not run. A failed required check blocks the acceptance it covers; an exception the developer permits is recorded as an exception. Then set the hold state and the next eligible work in the `context` of `openspec/config.yaml`, and `kit_version` in `openspec/casd.toml`.

## Mapping template

```markdown
# Adoption mapping

Reference revision `<commit>`, authorized by the developer on <date> in <where>.

| Source ID | Source (path at revision) | Source status | Disposition | Target | Verification | Notes |
|---|---|---|---|---|---|---|
| <ID> | `<path>` | <current, superseded, …> | <disposition> | <link or module> | <tests, gate or record> | <blockers, conflicts, who settled them> |
```

## Informed by

OpenSpec's existing-project guidance (accepted behavior imported as baseline, pending work as changes); Osmani `documentation-and-adrs` (intent conflicts reconciled with their owner) and `git-workflow-and-versioning` (one reviewable candidate); Pocock `code-review` (the candidate reviewed against its sources) and `handoff` (next action and blockers in durable pointers). Adapted so the mapping, not a converter, is the record of preservation, and each project keeps a verifier fitted to its own sources.
