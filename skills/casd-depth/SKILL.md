---
name: casd-depth
description: Choose how much review a CASD change needs, after its outcome is framed. Use right after casd-frame, or when a change's risk or scope shifts during work.
metadata:
  kit-version: "0.4.7"
---

# Choose the review depth

**Outcome:** one line in `proposal.md` stating the review depth and why, so the developer can disagree before work starts.

## Decide

| The change… | Depth | What it adds |
|---|---|---|
| is a typo or wording fix inside already authorized maintenance | **Minimal** | Cite the authorizing scope and show a rendering or diff check. No change folder is needed. |
| has no effect on specified behavior (refactor, tooling, documentation) | **Light** | A change folder with `skip_specs: true` in its `.openspec.yaml`, a short design and tasks. |
| changes behavior within a known capability, with no open conflict | **Standard** | The full change folder with short entries. |
| creates a capability with material uncertainty, has conflicting sources, handles risky data, has external effects, or is costly to reverse | **Deep** | Focused discovery (see `casd-frame`, step 4) and an independent review before approval. |

When in doubt between two depths, pick the deeper one and say why.

A change to the baseline's own text is never Minimal, since the baseline changes only through an archive. A Purpose that no longer fits its capability is rewritten at Light depth, its new text under `## Purpose changes` in the proposal (see `casd-specify`).

## Deep review

- Give a fresh reviewer, with no stake in the draft, the proposal, deltas and design, and ask for omissions, contradictions and failure modes. Repeat at most three rounds, or stop earlier when a round finds nothing material.
- If the last round still finds something material, its fixes have had no review. Either give a fresh reviewer one more round limited to those fixes, asking only whether each finding is resolved and whether the fix introduced a new problem, or present the fixes to the developer marked as unreviewed. Record which, in the proposal with the round's findings.
- Record each finding and its disposition (accepted, rejected with reason, or open) in the proposal.
- The developer decides every unresolved question of intent. A reviewer's agreement is not approval.

A change that adds or alters a trust boundary always needs the security note described in `AGENTS.md`, whatever its depth.

Continue with `casd-specify`.

## Informed by

Osmani `doubt-driven-development` (bounded adversarial rounds with a fresh reviewer) and `code-review-and-quality` (review dimensions); OpenSpec's `skip_specs` marker for behavior-neutral changes. Adapted so the developer, not the reviewer, owns intent.
