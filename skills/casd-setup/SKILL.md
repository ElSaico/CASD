---
name: casd-setup
description: Install CASD in a project, update a project to this kit version, or start adopting CASD from a project's starting point. Use when the developer asks to set up, install, update or adopt CASD, or wants to start a new project or bring an existing one under CASD.
metadata:
  kit-version: "0.4.6"
---

# Set up CASD

**Outcome:** the project's `AGENTS.md`, `openspec/config.yaml` and `openspec/casd.toml` set up for CASD by `scripts/install`, the placeholders filled with the developer's answers, OpenSpec reading the configuration without warnings, and the setup committed as one change after the developer has reviewed it. Or, when the project does not exist yet, adoption started with the right entry skill.

The CASD skills run from the developer's user-level skills folder, all from the same kit version; nothing is copied into the project. This skill carries the installer in `scripts/install` and the templates it writes in `assets/`, relative to this file's folder.

## Starting an adoption

Use the entry skill for the project's starting point. Each one ends in its convergence step, which sets the project up with this skill when it is ready:

| Starting point | Entry skill |
|---|---|
| Existing project with written specifications | `casd-brownfield-from-specs` |
| Existing project with a story or ticket backlog | `casd-brownfield-from-backlog` |
| Existing project with code but no written specification | `casd-brownfield-from-code` |
| New project from a vague idea | `casd-greenfield-from-idea` |
| New project from a written brief | `casd-greenfield-from-brief` |
| New project from a research question | `casd-greenfield-from-research` |
| New project from a throwaway prototype | `casd-greenfield-from-prototype` |
| New project from an external body of rules or standards | `casd-greenfield-from-rules` |
| New project from a visual design | `casd-greenfield-from-design` |

A new project's concept can grow before any repository exists.

## Installing or updating

1. **Check the prerequisites.** Git, Python 3.11 or newer, and OpenSpec, installed by the developer. Never install, upgrade or pin OpenSpec yourself. The project must be a Git repository with a clean working tree.
2. **Know what you are installing.** This skill's `kit-version` is in its header. For an update, compare it with `kit_version` in the project's `openspec/casd.toml`, and tell the developer what changed between the two. The installer refuses to lower it.
3. **Ask the developer** what the installer cannot know:
   - whether the project operates servers or other infrastructure, which adds the infrastructure guardrails;
   - the hold state: which modules are on hold, who decided it and when, or "No hold.";
   - the next eligible work, or "none until the developer decides". During adoption, this is the adoption itself;
   - the gates: the commands that must pass before an archive and again on its result. Propose the project's existing check commands from its scripts, CI and documentation, and let the developer choose. In a new project, a chosen gate may not be able to pass before the first code exists. Record it all the same, tell the developer which gates cannot run yet, and make the first implementation task of the first change the one that makes them pass;
   - IDs the project retired before adopting CASD, if its sources record any. An adoption skill may add more later.
4. **Run the installer** against the project root:

   ```sh
   python3 <this skill's folder>/scripts/install path/to/project [--infrastructure]
   ```

   If it blocks, fix the cause it names and run it again. If it warns that CASD skills are missing beside this one, or come from another kit version, tell the developer: they should install every CASD skill from the same kit. It never commits.
5. **Do what it reports as `TODO`:**
   - Fill each placeholder with the developer's answers. Put the gates and retired IDs into `openspec/casd.toml`.
   - If `openspec/config.yaml` already existed, merge in `assets/openspec-config.yaml` by hand. Keep the project's `schema` and its own context lines. Add the template's `context` lines, `rules` and `operations`, and keep every `guidance` entry a list of strings, since OpenSpec ignores a plain string.
   - In an update, compare the existing file with the template and carry over any change.
   - If it reports that `AGENTS.md` changed and the project formats Markdown, run the project's formatter on `AGENTS.md`, so the update passes the project's lint gate.
6. **Check that OpenSpec reads it.** In the project:
   - Create a throwaway change with `openspec new change casd-probe`.
   - Run `openspec instructions proposal --change casd-probe` and `openspec instructions apply --change casd-probe`, and confirm the hold state and the archive guidance appear, with no warning.
   - Delete `openspec/changes/casd-probe`.
   - If the project has baseline specs, also run `openspec validate --all --strict`.
7. **Present and commit.** Show the developer `git status` and `git diff`. Commit the setup as one change after they accept it, naming the kit version in the message.

## Informed by

Pocock `setup-matt-pocock-skills` (reading the repository's conventions before writing agent pointers, and asking only what cannot be found) and `wizard` (the developer does only the steps only they can do); Osmani `context-engineering` (rules files kept short and in one place) and `git-workflow-and-versioning` (one reviewable change). Adapted so the skills stay in one user-level installation while each project records the kit version it follows, a script writes the rules the same way every time, and nothing is committed before the developer reviews it.
