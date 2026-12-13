---
name: casd-greenfield-from-design
description: Start a new CASD project from a visual design, such as mockups, wireframes, design-tool exports or sketches of screens. Use when the developer brings pictures of what the product should look like before any behavior is written down.
metadata:
  kit-version: "0.4.3"
---

# Start a new project: from a visual design

> *Provisional:* not yet carried through a real adoption and one archived change. Record any gap in `openspec/adoption/review.md`.

**Outcome:** the design frozen as exported files at a known revision, an inventory of its screens, states and interactions, and an intake in `openspec/adoption/intake.md` that separates observable behavior from visual detail and lists the states the design does not show, ready for `casd-greenfield-converge`.

## Procedure

1. **Freeze the design.** Export each screen or frame into `docs/design/`, with the source's name, version or date, and a link to the original file. A live design link alone can change under you; ask before committing anything the developer marked confidential.
2. **Inventory it:** each screen, the elements on it, the content it shows, the actions it offers and where each action leads. Draw the flow between screens as a list or a small diagram.
3. **Separate behavior from appearance.** Behavior becomes candidate requirements: what is shown, what each action does, what is validated, what the user can and cannot do. Appearance (colors, spacing, type, imagery) stays with the design files as the visual reference; it becomes a requirement only when the developer says it is one, such as brand colors or a minimum contrast.
4. **Find the missing states.** For each screen, ask what happens when the data is empty, loading, too long, or fails to load; when the user is not signed in or lacks permission; on a small or large screen; and with a keyboard or screen reader. Ask in rounds, each question with a suggested answer.
5. **Note what is accessible by design and what is not,** such as contrast, target sizes and reading order, and ask the developer which accessibility level the project commits to.
6. **Fill the intake** (template in `casd-greenfield-converge`): each candidate requirement links to the screen it came from, marked `stated` when the design shows it and `derived` when it rests on an answer. Unanswered states go under *Open questions*. Commit, and continue with `casd-greenfield-converge`.

## Informed by

Osmani `frontend-ui-engineering` (states, responsiveness and interaction beyond the happy path) and `accessibility-engineering` (an explicit accessibility level and its checks); Pocock `grilling` (rounds of questions with suggested answers) and `prototype` (interface variants as design evidence). Adapted so pictures become behavior only through stated or answered requirements, and the design files stay the visual reference.
