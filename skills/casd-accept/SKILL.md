---
name: casd-accept
description: Present a finished CASD change for the developer's acceptance, then archive it into the baseline. Use when every task in tasks.md is checked and its evidence recorded.
metadata:
  kit-version: "0.3.0"
---

# Accept and archive

**Outcome:** the developer's written acceptance recorded, the change archived by the helper in this skill's `scripts/casd-archive`, the baseline diff reviewed by the developer, and both committed. The project's handoff points at the next eligible work.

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

   Run it from the project root.

   `<revision>` is the one named in the latest recorded approval. If it blocks, fix the cause through the normal steps: an edited input goes back to `casd-specify` for approval; a baseline that moved goes back to review against the current baseline.
5. **Show the developer the uncommitted result:** `git status` and `git diff`, especially the baseline changes and any link the helper repaired. Commit it once the developer accepts it, and record that acceptance in the archived `tasks.md`.
6. **Update the handoff:** set the next eligible work in the `context` of `openspec/config.yaml`.

## Acceptance record

```markdown
- Accepted, <date>: the developer accepted <the change> at `<commit>` in <where>, after seeing <the evidence and exceptions presented>. <Any condition or exception, and where it now lives.>
```

## Informed by

Pocock `code-review` (a fixed diff reviewed against its originating spec) and `handoff` (durable pointers for the next session); Osmani `git-workflow-and-versioning` (one coherent, reviewable change). Adapted so the handoff lives in Git, not a temporary directory, and only the developer's recorded decision accepts the result.
