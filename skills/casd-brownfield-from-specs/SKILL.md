---
name: casd-brownfield-from-specs
description: Start CASD adoption of an existing project whose accepted behavior is written down as specifications, rules or requirement documents. Use when the developer authorizes adoption and the project has such documents, with or without tests that refer to them.
metadata:
  kit-version: "0.4.4"
---

# Adopt an existing project: from written specifications

**Outcome:** the adoption inputs frozen at a recorded Git revision, and a draft mapping in `openspec/adoption/mapping.md` with one row per source requirement, criterion, retired ID and decision, ready for `casd-brownfield-converge`. Nothing in the project's behavior, tests or original documents changes.

## Procedure

1. **Confirm the authorization.** Adoption needs the developer's written go-ahead for this project. Record it, with the date and where it was given, at the top of `openspec/adoption/review.md`.
2. **Freeze the inputs.** Compare the remote and local revisions, list any uncommitted work, and ask the developer which revision is the reference. Record that commit. Later developer decisions are recorded as such, never folded silently into the reference.
3. **Find every source.** Specifications, rule documents, requirement lists, acceptance criteria in other files, decision records, and anything the tests or scripts parse for IDs. Note each file's path and status (current, superseded, historical).
4. **Extract IDs the way the project does.** If a script or gate already parses the documents for IDs, run it at the reference revision and record its output and count. Then extract by reading, and compare the two. A difference, or an extraction that returns nothing, is a finding to resolve, not a rounding error.
5. **Fill the mapping**, one row per item (template in `casd-brownfield-converge`). Keep the original ID as the row's identity. Mark retired IDs as retired with their evidence: they stay reserved and go into `retired_ids` in `openspec/casd.toml`. For each item, record how it is verified today (named tests, a gate, manual records), and leave the target column empty.
6. **Record conflicts as found.** When two sources disagree, or a newer observation contradicts an older statement, record both with their revisions and leave the row `unresolved`. Do not pick a winner. The developer resolves material contradictions in `casd-brownfield-converge`.
7. **Commit the draft** on an adoption branch and continue with `casd-brownfield-converge`.

## Informed by

OpenSpec's existing-project guidance (prior documents as source material, no invented past changes); Osmani `documentation-and-adrs` (drift between documents and code, reconciled with the intent owner) and `source-driven-development` (versioned, cited sources); Pocock `domain-modeling` (existing glossary and decision records). Adapted so the project's own ID extraction is checked against a reading, and nothing is converted before it is reconciled.
