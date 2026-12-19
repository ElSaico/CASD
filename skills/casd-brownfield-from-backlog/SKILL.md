---
name: casd-brownfield-from-backlog
description: Start CASD adoption of an existing project whose intended behavior lives in user stories, tickets or issues with acceptance criteria. Use when the developer authorizes adoption and the project's backlog, in files or a tracker, is the main record of what was agreed.
metadata:
  kit-version: "0.4.4"
---

# Adopt an existing project: from a story or ticket backlog

**Outcome:** the backlog frozen at a recorded revision or export date, and a draft mapping in `openspec/adoption/mapping.md` covering every story, ticket, acceptance criterion, dependency edge and decision, ready for `casd-brownfield-converge`. The original backlog stays untouched as history.

## Procedure

1. **Confirm the authorization** and record it at the top of `openspec/adoption/review.md`, with the date and where it was given.
2. **Freeze the inputs.** For a backlog in Git, record the reference commit after comparing remote and local revisions and listing uncommitted work. For a hosted tracker, export it into the repository with the export date and the query used, and keep its access controls in mind: private comments stay private.
3. **Enumerate everything,** and record the counts:
   - stories, tickets and issues, each with its ID, title, status and owner (a person or an agent);
   - each acceptance criterion as its own row, keyed by its ticket ID and position;
   - every dependency edge as originally written, including edges to tickets already resolved;
   - comments that changed scope, the glossary, decision records and research artifacts the tickets cite.
4. **Keep status apart from eligibility.** Record the source's own status counts as they are. Whether a ticket can be worked on next is decided later, from its unresolved blockers and the project hold, not from its label.
5. **Fill the mapping**, one row per criterion or decision (template in `casd-brownfield-converge`). A resolved ticket does not by itself close the stories it served: map each story to the criteria that show it is met, or leave it `partial`.
6. **Record broken references** (a ticket pointing at a file that moved or changed format) with the original text intact and the repaired target in the mapping. Record conflicts between tickets, stories and later comments as `unresolved`, with both sources.
7. **Stop writing to the old tracker as a task list.** From now on, execution state belongs to the `tasks.md` of OpenSpec changes. Discovery items may keep their own status until they are resolved.
8. **Commit the draft** on an adoption branch and continue with `casd-brownfield-converge`.

## Informed by

Pocock `to-tickets` (vertical slices with explicit blocker edges), `triage` (status kept apart from readiness) and `wayfinder` (discovery items with their own claims and resolutions); Osmani `planning-and-task-breakdown` (dependency order). Adapted so historical tickets keep their IDs, criteria and full edges as evidence, while new execution state lives only in `tasks.md`.
