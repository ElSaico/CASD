---
name: casd-apply
description: Implement and verify one eligible task of an approved CASD change. Use when a change has a recorded approval and tasks.md has an unchecked task whose blockers are resolved.
metadata:
  kit-version: "0.4.7"
---

# Apply and verify one slice

**Outcome:** one task done and checked in `tasks.md`, with an evidence entry naming what ran, on which revision, and the result. Or, when it cannot be done, the failure and the next action recorded instead.

## Procedure

1. **Pick the task.** Take the first unchecked task you own whose blockers are resolved. Confirm the change has a recorded approval and the module is not on hold.
2. **State the check** before writing code: what will be observably true when the task is done.
3. **Find the seam and the commands.** Locate the public interface the behavior is observed through, and the project's own test and check commands. Do not invent a parallel harness when the project has one.
4. **Red, then green.** Write one failing test at that seam, make it pass with the smallest change, then refactor with the test still passing. One behavior at a time.
5. **When something unexpected fails,** stop adding features. Preserve the failure, reproduce it, form hypotheses, isolate the cause, fix it, and keep the reproduction as a regression test. Record any limit on reproducing it.

   The cause may lie in what the check compares against rather than in the code: third-party data, a fixture, a document or a dump that is itself wrong. Do not change the check to make it pass. Record the failure, show the developer the evidence for each case where the reference is wrong, and propose how the check should change. A changed check is a change to the approved task: record the developer's approval as `casd-specify` describes, then run the new check and record it as a new entry, leaving the failure on record.
6. **Stay in scope.** If the task needs behavior the approval does not cover, or a product question comes up, stop and take it to the developer. Note unrelated improvements for a separate change.
7. **Review the diff** before committing: does it meet the project's standards, and does it do what the approved deltas say, no more? For a risky diff, ask a fresh reviewer. Fix what is material.
8. **Commit, run the gates, record the evidence** (template below) and check the task. A new commit after this means the gates run again.

## Evidence entry

Add it to the *Evidence* part of `tasks.md`:

```markdown
- <task ID>, <date>: <what ran> on `<commit>` (<environment>). Result: <passed | failed | untested | inapplicable>. <What it established, and its limits.>
```

- `untested` is for an applicable check that did not run. Say why.
- A failure stays recorded even after a later pass; the later entry names the new commit.
- A waiver is its own entry, naming who authorized it, its scope and its reason.

## Informed by

Osmani `incremental-implementation` (small slices under the project's checks), `test-driven-development` (finding the test commands) and `debugging-and-error-recovery`; Pocock `tdd` (one red–green slice at a public seam), `diagnosing-bugs` and `code-review` (standards and intent reviewed separately). Adapted to a single executor working from `tasks.md`, without parallel workers, extra branches or tracker updates.
