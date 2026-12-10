# Computer-aided Software Development

CASD gives a solo developer working with AI coding agents a Git-backed record of three things: what a project should do, what work is authorized, and what evidence supports accepting it. It builds on [OpenSpec](https://github.com/Fission-AI/OpenSpec): the developer owns product intent, agents draft and implement changes, and nothing reaches the accepted baseline without a recorded decision and passing checks.

This kit is the part a project installs. It is harness-neutral: the rules and skills are plain files that any coding agent can read.

| Path | Contents | Status |
|---|---|---|
| `bin/casd-archive` | Archive helper: checks an approved change, archives it with OpenSpec and verifies the result | Available |
| `tests/` | Fixture tests for the archive helper, the rule templates and the skills' structure | Available |
| `verified-openspec.txt` | OpenSpec versions the fixture tests have passed on | 2.3.0 |
| `rules/` | Project rules: an `AGENTS.md` section, an optional infrastructure block, and templates for `openspec/config.yaml` and `openspec/casd.toml` | Available |
| `skills/` | Five lifecycle skills, and eleven adoption skills for existing and new projects | Available; adoption skills marked *provisional* are untried on a real project |

## Requirements

- OpenSpec, installed by you, on `PATH` or named by the `OPENSPEC` environment variable. The kit never installs or pins it; see [Verifying a new OpenSpec version](#verifying-a-new-openspec-version).
- Git, and Python 3.11 or newer. The helper uses only the standard library.

## Installing in a project

From the project root, with the kit checked out at `path/to/kit`:

1. Copy the helper and the skills into the project, so it works on any machine without the kit:

   ```sh
   mkdir -p casd && cp -r path/to/kit/bin path/to/kit/skills casd/
   ```

2. Add the contents of `rules/AGENTS.md` to the project's `AGENTS.md`, creating the file if needed. If the project operates servers or other infrastructure, add `rules/AGENTS-infrastructure.md` below it.
3. Create `openspec/config.yaml` from `rules/openspec-config.yaml`, and fill in the hold state and the next eligible work. If the file exists, keep its `schema` and merge in the template's `context`, `rules` and `operations`.
4. Create `openspec/casd.toml` from `rules/casd.toml`. Set `kit_version` to the kit's `VERSION`, list the project's check commands under `gates`, and list any IDs retired before adoption.
5. Commit the installation as one change, after the developer has reviewed it.

To update, repeat steps 1–4 with the new kit, and review the diff before committing.

To adopt CASD in a project, start with the adoption skill for its starting point, listed at the end of `rules/AGENTS.md`. Each one ends in a convergence step that installs the kit as above if it is not installed yet.

## Archiving a change

From inside the project, on a clean tree:

```sh
casd/bin/casd-archive <change> --reviewed <revision>
```

`<revision>` is the Git revision named in the developer's latest recorded approval of the change.

- **Before archiving**, the helper checks the change. If anything is wrong, it blocks and changes nothing (exit 1). It blocks when:
  - the approved inputs were edited after the approval;
  - a requirement the change touches changed in the baseline since review;
  - a requirement ID is duplicated or a retired ID is reused;
  - a new capability has no Purpose;
  - a task is unchecked or the tree is not clean;
  - validation or one of the project's gates fails.
- **After archiving**, it repairs links that the move broke and verifies the result. It leaves the result uncommitted for your review. If a check fails at this stage (exit 3), the result stays in the working tree for inspection.

The script's header lists every check.

Project settings go in `openspec/casd.toml`:

```toml
kit_version = "0.1.0"
retired_ids = ["R7"]                # optional: IDs retired before adopting CASD
[archive]
gates = ["scripts/check.sh"]        # optional: commands run from the project root
```

## Verifying a new OpenSpec version

```sh
OPENSPEC=/path/to/openspec python3 -m unittest discover -s tests
```

If every test passes, the version works with this kit. Add it to `verified-openspec.txt` in a reviewed commit. Until then, the archive helper still runs, but it warns that the installed version is unverified.

## Acknowledgements

The kit's procedures were designed after reviewing [Addy Osmani's Agent Skills](https://github.com/addyosmani/agent-skills) and [Matt Pocock's skills](https://github.com/mattpocock/skills). The kit's skills are written independently and do not require either collection.

## License

[MIT](LICENSE).
