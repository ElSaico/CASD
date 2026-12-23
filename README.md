# Computer-aided Software Development

CASD gives a solo developer working with AI coding agents a Git-backed record of three things: what a project should do, what work is authorized, and what evidence supports accepting it. It builds on [OpenSpec](https://github.com/Fission-AI/OpenSpec): the developer owns product intent, agents draft and implement changes, and nothing reaches the accepted baseline without a recorded decision and passing checks.

This kit is what a developer installs to use CASD. It is harness-neutral: the rules and skills are plain files that any coding agent can read.

The kit is a set of seventeen skills in `skills/`. Install them once in your coding agent's user-level skills folder; they work from there in every project. A project keeps only its rules and configuration, which record the kit version it follows.

| Path | Contents | Status |
|---|---|---|
| `skills/casd-setup/` | Sets a project up for CASD or updates it, and points to the adoption skill for each starting point. Carries the installer (`scripts/install`) and the rule templates (`assets/`) | Available |
| `skills/casd-frame/` … `casd-accept/` | Five lifecycle skills. `casd-accept` carries the archive helper (`scripts/casd-archive`) and the OpenSpec versions it is verified with | Available |
| `skills/casd-brownfield-*/`, `skills/casd-greenfield-*/` | Eleven adoption skills for existing and new projects | Available; those marked *provisional* are untried on a real project |
| `tests/` | Fixture tests for the helper, the installer, the rule templates and the skills' structure | Available |
| `VERSION` | The kit version, also recorded in each skill's header | |

## Requirements

- OpenSpec, installed by you, on `PATH` or named by the `OPENSPEC` environment variable. The kit never installs or pins it; see [Verifying a new OpenSpec version](#verifying-a-new-openspec-version).
- Git, and Python 3.11 or newer. The scripts use only the standard library.

## Installing

1. **Install the skills.** Copy or link every folder in `skills/` into the folder where your coding agent looks for user-level skills. Linking them to a clone of this repository keeps them current with `git pull`. Install all of them from the same kit version. An agent without skill support can read each `SKILL.md` as a document.
2. **Ask the agent to set up CASD** in a project. `casd-setup` asks you what it cannot find out (the hold state, the next eligible work, the project's check commands), writes the project's rules and configuration, checks that OpenSpec reads them, and commits the setup once you have reviewed it.

To adopt CASD in a project that does not exist yet, such as one that starts from an idea, ask the agent to start an adoption: `casd-setup` points to the entry skill for the project's starting point.

The installer can also run without an agent, on a project with a clean working tree:

```sh
python3 path/to/skills/casd-setup/scripts/install path/to/project [--infrastructure]
```

It adds the CASD section to the project's `AGENTS.md`, or replaces it between its markers, plus the infrastructure guardrails with `--infrastructure`, for projects that operate servers or other infrastructure. It creates `openspec/config.yaml` and `openspec/casd.toml` from the templates and records the kit version. It warns if the other CASD skills are not installed beside `casd-setup` or come from another version. It never rewrites an existing `openspec/config.yaml` and never commits; it ends by listing what is left to fill in or merge.

To update, update the skills, then ask the agent to set each project up again. The installer replaces the CASD section, keeps the project's own content, and refuses to lower the recorded kit version. When the section differs from the template only in Markdown formatting, such as table padding or emphasis markers, it keeps the project's formatting; when the text changes, it asks you to run the project's formatter on `AGENTS.md`. Until a project is updated, the archive helper warns that its recorded version differs from the skills'.

## Archiving a change

From the project root, on a clean tree:

```sh
python3 path/to/skills/casd-accept/scripts/casd-archive <change> --reviewed <revision>
```

`<revision>` is the Git revision named in the developer's latest recorded approval of the change. Approvals are recorded in the change's `tasks.md`, which the helper does not compare with the approved revision, so recording one never blocks the archive.

- **Before archiving**, the helper checks the change. If anything is wrong, it blocks and changes nothing (exit 1). It blocks when:
  - the approved inputs were edited after the approval;
  - a requirement the change touches changed in the baseline since review;
  - a requirement ID is duplicated or a retired ID is reused;
  - a new capability has no Purpose;
  - a task is unchecked or the tree is not clean;
  - validation or one of the project's gates fails.
- **After archiving**, it repairs links that the move broke and verifies the result, running the project's gates again on it: the archive and the link repairs rewrite files, and a longer link can, for example, widen a formatted table. Then it compares the new baseline with the accepted deltas. If they match, whitespace aside, the result contains nothing you have not already accepted, so your acceptance of the change covers committing it (exit 0). If they differ, it lists each difference and you review the diff before it is committed (exit 4). If a check fails at this stage (exit 3), the result stays in the working tree for inspection. The helper never commits.

The script's header lists every check.

Project settings go in `openspec/casd.toml`:

```toml
kit_version = "0.4.6"
retired_ids = ["R7"]                # optional: IDs retired before adopting CASD
[archive]
gates = ["scripts/check.sh"]        # optional: commands run from the project root, before the archive and on its result
```

## Verifying a new OpenSpec version

```sh
OPENSPEC=/path/to/openspec python3 -m unittest discover -s tests
```

If every test passes, the version works with this kit. Add it to `skills/casd-accept/scripts/verified-openspec.txt` in a reviewed commit. Until then, the archive helper still runs, but it warns that the installed version is unverified.

## Acknowledgements

The kit's procedures were designed after reviewing [Addy Osmani's Agent Skills](https://github.com/addyosmani/agent-skills) and [Matt Pocock's skills](https://github.com/mattpocock/skills). The kit's skills are written independently and do not require either collection.

## License

[MIT](LICENSE).
