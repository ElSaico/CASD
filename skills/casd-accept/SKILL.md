---
name: casd-accept
description: Present a finished CASD change for the developer's acceptance, then archive it into the baseline. Use when every task in tasks.md is checked and its evidence recorded.
metadata:
  kit-version: "0.4.7"
---

# Accept and archive

**Outcome:** the developer's written acceptance recorded, the change archived by the helper in this skill's `scripts/casd-archive`, and both committed in one pass. The developer reviews the baseline diff only when the helper finds it differs from the accepted deltas. The project's handoff points at the next eligible work.

## Procedure

1. **Rerun the gates** on the final candidate commit and record the results in `tasks.md`.
2. **Present for acceptance:**
   - the success condition, and whether the evidence shows it;
   - every check that failed, was not run, or was waived, and why;
   - developer-only tasks still open, and any exception the developer must accept, such as a step moved to a later change;
   - the residual risks from the security note, if there is one.
3. **Record the acceptance** in `tasks.md` (template below). If the developer moves a step elsewhere, record it as an exception, not a pass, and note where it now lives.
4. **Archive:**

   ```sh
   python3 <this skill's folder>/scripts/casd-archive <change> --reviewed <revision>
   ```

   Run it from the project root. After OpenSpec's archive, it writes any Purpose the proposal changes into the baseline, since OpenSpec changes no existing capability's Purpose.

   `<revision>` is the one named in the latest recorded approval. If it blocks, fix the cause through the normal steps: an edited input goes back to `casd-specify` for approval; a baseline that moved goes back to review against the current baseline.
5. **Commit the result.** The helper ends in one of three ways:
   - **`done` (exit 0):** the new baseline reads exactly as the accepted deltas, whitespace aside, and nothing else changed beyond the link repairs it lists. The acceptance from step 3 covers it: commit the archive without asking again. Tell the developer what was committed, naming any link the helper repaired.
   - **`DIFF` (exit 4):** the baseline differs from the accepted deltas. Show the developer `git status` and `git diff`, with each difference the helper listed. Commit only once the developer accepts the result, and record that acceptance in the archived `tasks.md`.
   - **`FAIL` (exit 3):** a post-archive check failed. Inspect the result, undo it as the helper says, and fix the cause through the normal steps.
6. **Update the handoff:** set the next eligible work in the `context` of `openspec/config.yaml`.

## Acceptance record

```markdown
- Accepted, <date>: the developer accepted <the change> at `<commit>` in <where>, after seeing <the evidence and exceptions presented>. <Any condition or exception, and where it now lives.>
```

## Informed by

Pocock `code-review` (a fixed diff reviewed against its originating spec) and `handoff` (durable pointers for the next session); Osmani `git-workflow-and-versioning` (one coherent, reviewable change). Adapted so the handoff lives in Git, not a temporary directory, and only the developer's recorded decision accepts the result.
