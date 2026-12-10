<!-- CASD rules. Copy this section into the project's AGENTS.md. Keep it intact so a kit update can replace it as a whole. -->

## CASD

This project follows CASD, version as recorded in `openspec/casd.toml`. Read this section before starting any work. Its procedures are skills in `casd/skills/`, listed at the end; a harness that cannot load skills can read them as documents.

### Where things live

- **Hold state and the next eligible work:** the `context` in `openspec/config.yaml`. Work only on modules that are not on hold.
- **Accepted behavior:** `openspec/specs/<capability>/spec.md`. It changes only through an archive (see *Archive*), never by direct edits.
- **An active change:** `openspec/changes/<change>/`, with `proposal.md`, `design.md`, one delta per affected capability under `specs/`, and `tasks.md`.
- **Implementation work:** the change's `tasks.md` is the only task list. It holds task IDs, owners, blockers, checks, completion and evidence. Do not create a second plan or ticket file.
- **Decisions and evidence:** short sections in the change's own files, or a linked record when detail warrants it.

### Authority

- The developer owns product intent. Implementation starts only after the developer has approved the change's scope in writing.
- A written confirmation in the working conversation is enough. Record a summary of it: what was approved, by whom, when, where, and the Git revision the developer reviewed. The exact words are not needed.
- Take the change back to the developer when its scope, behavior or acceptance criteria change materially, and record the new approval the same way.
- Production operations, spending, access to secrets, external services, creating accounts and publishing anything need the developer's explicit authorization each time. An approval in one context does not extend to another.

### Specifications

- A requirement heading carries only its ID, such as `### Requirement: AC1`. Put the title and meaning in the text. To retitle, use `RENAMED`; never reuse an ID that was removed.
- Each requirement has at least one `#### Scenario:` with a **WHEN** and a **THEN**.
- A delta that creates a capability starts with a `## Purpose` of at least 50 characters. OpenSpec copies it into the new baseline.
- Before writing, surface assumptions or readings that could change the result. Record which question stays open when the evidence runs out.

### Security note

When a change adds or alters a trust boundary, its `design.md` has a **Security** section. Trust boundaries include a network service or outbound path, a credential, an external integration, an authentication path, and data crossing a boundary. The section covers:

- what is protected, and what can reach each new component;
- the encryption and authentication on each hop;
- the security defaults of each pinned component, as observed on the running component rather than assumed;
- the residual risks, which the developer accepts in writing.

If the scope later touches a boundary again, update the note before asking for approval again.

### Evidence

- Record what ran, on which Git revision and in which environment, and the result: `passed`, `failed`, `untested` or `inapplicable`. An applicable check that never ran stays `untested`.
- A new candidate commit needs the project's gates run again on that commit.
- A failed required check blocks acceptance. A waiver is a separate record with its authority, scope and reason, and the failed result stays visible.
- A checked task box is not evidence, and OpenSpec's artifact status is only navigation.

### Archive

After the developer accepts the result, archive the change with the kit's helper:

```sh
casd/bin/casd-archive <change> --reviewed <revision>
```

`<revision>` is the one named in the latest recorded approval. The helper never commits. The developer reviews the uncommitted baseline diff before it is committed. Never change the baseline through OpenSpec's generated archive or sync workflows, and never pass bypass options to `openspec archive`.

### Working principles

- **Think before coding:** inspect the evidence and name alternative readings before acting.
- **Simplicity first:** choose the least complex design that meets the approved behavior. Name the need behind any extension.
- **Surgical changes:** every edit traces to approved scope or a necessary consequence. Propose unrelated improvements separately.
- **Goal-driven execution:** start each slice with an observable success condition. End it with evidence, an authorized exception or an explicit failure.

### Skills

| Step | Skill |
|---|---|
| Frame the outcome | `casd/skills/casd-frame/SKILL.md` |
| Choose the review depth | `casd/skills/casd-depth/SKILL.md` |
| Specify and get authorization | `casd/skills/casd-specify/SKILL.md` |
| Apply and verify one slice | `casd/skills/casd-apply/SKILL.md` |
| Accept and archive | `casd/skills/casd-accept/SKILL.md` |

Adopting CASD starts with the skill for the project's starting point. Each one ends in its convergence step.

| Starting point | Skill |
|---|---|
| Existing project with written specifications | `casd/skills/casd-brownfield-from-specs/SKILL.md` |
| Existing project with a story or ticket backlog | `casd/skills/casd-brownfield-from-backlog/SKILL.md` |
| Existing project with code but no written specification | `casd/skills/casd-brownfield-from-code/SKILL.md` |
| Existing project: convergence | `casd/skills/casd-brownfield-converge/SKILL.md` |
| New project from a vague idea | `casd/skills/casd-greenfield-from-idea/SKILL.md` |
| New project from a written brief | `casd/skills/casd-greenfield-from-brief/SKILL.md` |
| New project from a research question | `casd/skills/casd-greenfield-from-research/SKILL.md` |
| New project from a throwaway prototype | `casd/skills/casd-greenfield-from-prototype/SKILL.md` |
| New project from an external body of rules or standards | `casd/skills/casd-greenfield-from-rules/SKILL.md` |
| New project from a visual design | `casd/skills/casd-greenfield-from-design/SKILL.md` |
| New project: convergence | `casd/skills/casd-greenfield-converge/SKILL.md` |

Skills marked *provisional* in their header have not yet carried a real project through adoption and one archived change. Record any gap you hit in the adoption record.

<!-- End of CASD rules. -->
