"""Fixture tests for skills/casd-setup/scripts/install.

    OPENSPEC=/path/to/openspec python3 -m unittest discover -s tests

Each test builds a throwaway Git project, runs the installer and checks what
it changed. The skills are first copied, one folder each, into a throwaway
user-level skills folder, the way a developer installs them, so a skill that
needs a file outside its own folder fails here.
"""

import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
OPENSPEC = os.environ.get("OPENSPEC") or shutil.which("openspec")
VERSION = (KIT / "VERSION").read_text().strip()
SECTION_START = "<!-- CASD rules."
SECTION_END = "<!-- End of CASD rules. -->"
INFRA_START = "<!-- Optional CASD block"

NEW_CAPABILITY = """## Purpose

The greeting capability exists so the fixture can archive a change with the installed helper.

## ADDED Requirements

### Requirement: G1

The system SHALL greet the user.

#### Scenario: G1 greeting

- **WHEN** the user arrives
- **THEN** the system greets them
"""


def compact(line):
    """A template line as an unformatted project would hold it: tables unpadded, *emphasis*."""
    if line.startswith("|"):
        return "|" + "|".join(" " + cell.strip() + " " if cell.strip(" -") else "---"
                              for cell in line.strip("|").split("|")) + "|"
    return re.sub(r"(?<!\w)_([^_]+)_(?!\w)", r"*\1*", line)


def git(root, *args):
    return subprocess.run(["git", *args], cwd=root, check=True, capture_output=True, text=True).stdout.strip()


def user_skills(temp, only=None):
    """A user-level skills folder holding a copy of each kit skill (or only some)."""
    folder = Path(temp, "user-skills")
    for skill in (KIT / "skills").iterdir():
        if skill.is_dir() and (only is None or skill.name in only):
            shutil.copytree(skill, folder / skill.name, ignore=shutil.ignore_patterns("__pycache__"))
    return folder


class Project:
    def __init__(self, temp, skills, files=None):
        self.skills = skills
        self.root = Path(temp, "project")
        self.root.mkdir()
        git(self.root, "init", "-q", "-b", "main")
        git(self.root, "config", "user.email", "fixture@example.invalid")
        git(self.root, "config", "user.name", "Fixture")
        for name, text in (files or {"README.md": "# Fixture\n"}).items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        self.commit("start")

    def commit(self, message):
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", message)
        return git(self.root, "rev-parse", "HEAD")

    def install(self, *args, target=None):
        env = dict(os.environ)
        if OPENSPEC:
            env["PATH"] = f"{Path(OPENSPEC).parent}{os.pathsep}{env.get('PATH', '')}"
        installer = self.skills / "casd-setup/scripts/install"
        result = subprocess.run([sys.executable, "-I", str(installer), str(target or self.root), *args],
                                cwd=self.root, capture_output=True, text=True, env=env)
        return result.returncode, result.stdout + result.stderr

    def read(self, name):
        return (self.root / name).read_text()

    def clean(self):
        return git(self.root, "status", "--porcelain") == ""


class Installer(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.temp)

    def project(self, files=None, only=None):
        return Project(self.temp, user_skills(self.temp, only), files)

    def test_fresh_install_writes_only_rules_and_configuration(self):
        p = self.project()
        head = git(p.root, "rev-parse", "HEAD")
        code, out = p.install()
        self.assertEqual(code, 0, out)
        self.assertEqual(set(git(p.root, "status", "--porcelain", "-uall").split("\n")),
                         {"?? AGENTS.md", "?? openspec/config.yaml", "?? openspec/casd.toml"})
        self.assertIn(SECTION_START, p.read("AGENTS.md"))
        self.assertNotIn(INFRA_START, p.read("AGENTS.md"))
        assets = KIT / "skills/casd-setup/assets"
        self.assertEqual(p.read("openspec/config.yaml"), (assets / "openspec-config.yaml").read_text())
        self.assertEqual(tomllib.loads(p.read("openspec/casd.toml"))["kit_version"], VERSION)
        self.assertIn("all 16 CASD skills are installed beside casd-setup", out)
        self.assertIn("openspec/config.yaml:7: fill in", out)
        self.assertNotIn("<change>", out, "command syntax reported as a placeholder")
        self.assertEqual(git(p.root, "rev-parse", "HEAD"), head, "the installer committed")

    def test_missing_sibling_skills_warn(self):
        p = self.project(only={"casd-setup", "casd-frame"})
        code, out = p.install()
        self.assertEqual(code, 0, out)
        self.assertRegex(out, r"WARN  not installed beside casd-setup: casd-depth, ")

    def test_sibling_from_another_version_warns(self):
        p = self.project()
        frame = p.skills / "casd-frame/SKILL.md"
        frame.write_text(re.sub(r'kit-version: "[^"]+"', 'kit-version: "0.0.1"', frame.read_text()))
        code, out = p.install()
        self.assertEqual(code, 0, out)
        self.assertIn("from another kit version than casd-setup", out)
        self.assertIn("casd-frame", out)

    @unittest.skipUnless(OPENSPEC, "set OPENSPEC or put openspec on PATH")
    def test_helper_from_the_user_folder_archives_a_change(self):
        p = self.project()
        self.assertEqual(p.install()[0], 0)
        config = p.read("openspec/config.yaml").replace(
            '<"No hold." or the modules on hold, who decided it and when>', "No hold.").replace(
            '<the change or task to pick up next, or "none until the developer decides">', "add-greeting")
        (p.root / "openspec/config.yaml").write_text(config)
        p.commit("set up CASD")
        folder = p.root / "openspec/changes/add-greeting"
        subprocess.run([OPENSPEC, "new", "change", "add-greeting"], cwd=p.root, check=True, capture_output=True)
        (folder / "proposal.md").write_text("## Why\n\nGreet users.\n\n## What Changes\n\n- Greeting.\n\n"
                                            "## Capabilities\n\n### New Capabilities\n\n- greeting\n\n"
                                            "### Modified Capabilities\n\n- None.\n\n## Impact\n\nNone.\n")
        (folder / "design.md").write_text("## Context\n\nFixture.\n\n## Decisions\n\n- None.\n")
        (folder / "tasks.md").write_text("## 1. Work\n\n- [x] 1.1 Greet\n")
        (folder / "specs/greeting").mkdir(parents=True)
        (folder / "specs/greeting/spec.md").write_text(NEW_CAPABILITY)
        head = p.commit("change")
        helper = p.skills / "casd-accept/scripts/casd-archive"
        result = subprocess.run([sys.executable, "-I", str(helper), "add-greeting", "--reviewed", head],
                                cwd=p.root, capture_output=True, text=True, env=dict(os.environ, OPENSPEC=OPENSPEC))
        out = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, out)
        self.assertIn("is a verified version", out)
        self.assertNotIn("the project records kit", out, "a matching kit version was reported as different")
        self.assertTrue((p.root / "openspec/specs/greeting/spec.md").is_file())

    def test_update_replaces_the_section_and_keeps_the_projects_own(self):
        p = self.project({
            "AGENTS.md": f"# Agents\n\nProject rule before.\n\n{SECTION_START} old -->\nOld CASD text.\n{SECTION_END}\n\n"
                         "Project rule after.\n",
            "openspec/config.yaml": "schema: spec-driven\ncontext: |\n  This project follows CASD: custom.\n",
            "openspec/casd.toml": 'kit_version = "0.0.1"\nretired_ids = ["E6"]\n\n[archive]\ngates = ["make check"]\n',
        })
        code, out = p.install()
        self.assertEqual(code, 0, out)
        self.assertIn("updating the kit from 0.0.1", out)
        agents = p.read("AGENTS.md")
        self.assertNotIn("Old CASD text.", agents)
        self.assertEqual(agents.count(SECTION_START), 1)
        self.assertLess(agents.index("Project rule before."), agents.index(SECTION_START))
        self.assertLess(agents.index(SECTION_END), agents.index("Project rule after."))
        self.assertIn("This project follows CASD: custom.", p.read("openspec/config.yaml"))
        self.assertIn("TODO  openspec/config.yaml exists: compare it", out)
        toml = tomllib.loads(p.read("openspec/casd.toml"))
        self.assertEqual(toml["kit_version"], VERSION)
        self.assertEqual(toml["retired_ids"], ["E6"])
        self.assertEqual(toml["archive"]["gates"], ["make check"])

    def test_second_run_changes_nothing(self):
        p = self.project()
        self.assertEqual(p.install("--infrastructure")[0], 0)
        p.commit("install")
        self.assertEqual(p.install()[0], 0)
        self.assertTrue(p.clean(), git(p.root, "diff"))

    def test_update_keeps_the_projects_formatting_of_an_unchanged_section(self):
        # An update once rewrote a project's Prettier-padded tables and _emphasis_
        # in AGENTS.md as the compact template, failing the project's lint.
        assets = KIT / "skills/casd-setup/assets"
        reformatted = "\n".join(compact(line) for line in (assets / "AGENTS.md").read_text().splitlines())
        infra = (assets / "AGENTS-infrastructure.md").read_text().replace("\n- ", "\n-   ")
        agents = f"# Agents\n\n{reformatted}\n\n{infra}"
        p = self.project({"AGENTS.md": agents})
        code, out = p.install()
        self.assertEqual(code, 0, out)
        self.assertEqual(p.read("AGENTS.md"), agents)
        self.assertIn("CASD section unchanged in AGENTS.md, with the infrastructure block", out)
        self.assertNotIn("run its formatter", out)

    def test_changed_section_asks_for_the_projects_formatter(self):
        p = self.project({"AGENTS.md": f"# Agents\n\n{SECTION_START} old -->\nOld CASD text.\n{SECTION_END}\n"})
        code, out = p.install()
        self.assertEqual(code, 0, out)
        self.assertIn("TODO  AGENTS.md changed: if the project formats Markdown, run its formatter", out)

    def test_agents_template_is_in_prettier_style(self):
        # Prettier is the most common Markdown formatter: a template in its default
        # style installs into a Prettier-checked project without a lint failure.
        for name in ("AGENTS.md", "AGENTS-infrastructure.md"):
            lines = (KIT / "skills/casd-setup/assets" / name).read_text().splitlines()
            tables, current = [], []
            for line in lines + [""]:
                if line.startswith("|"):
                    current.append(line)
                elif current:
                    tables.append(current)
                    current = []
            for table in tables:
                self.assertEqual(len({len(row) for row in table}), 1, f"{name}: unpadded table {table[0]}")
            self.assertNotRegex("\n".join(lines), r"(?<![*\w])\*[^*\s][^*]*\*(?!\*)", f"{name}: *emphasis* instead of _emphasis_")

    def test_infrastructure_block_follows_the_section_and_is_kept_on_update(self):
        p = self.project({"AGENTS.md": "# Agents\n"})
        self.assertEqual(p.install("--infrastructure")[0], 0)
        self.assertIn(f"{SECTION_END}\n\n{INFRA_START}", p.read("AGENTS.md"))
        p.commit("install")
        self.assertEqual(p.install()[0], 0)
        self.assertEqual(p.read("AGENTS.md").count(INFRA_START), 1)

    def test_existing_config_without_casd_is_left_for_a_merge(self):
        p = self.project({"openspec/config.yaml": "schema: spec-driven\ncontext: |\n  Our own context.\n"})
        code, out = p.install()
        self.assertEqual(code, 0, out)
        self.assertEqual(p.read("openspec/config.yaml"), "schema: spec-driven\ncontext: |\n  Our own context.\n")
        self.assertIn("exists without CASD: merge in", out)

    def assertBlocked(self, p, result, phrase):
        code, out = result
        self.assertEqual(code, 1, out)
        self.assertIn(phrase, out)
        self.assertTrue(p.clean(), "a blocked install changed the tree")

    def test_dirty_tree_blocks(self):
        p = self.project()
        (p.root / "README.md").write_text("# Edited\n")
        code, out = p.install()
        self.assertEqual(code, 1, out)
        self.assertIn("not clean", out)
        self.assertFalse((p.root / "AGENTS.md").exists())

    def test_subdirectory_blocks(self):
        p = self.project({"src/main.txt": "x\n"})
        self.assertBlocked(p, p.install(target=p.root / "src"), "not the root of a Git repository")

    def test_lowering_the_kit_version_blocks(self):
        p = self.project({"openspec/casd.toml": 'kit_version = "99.0.0"\n'})
        self.assertBlocked(p, p.install(), "newer than this skill's")

    def test_unbalanced_markers_block(self):
        p = self.project({"AGENTS.md": f"# Agents\n\n{SECTION_START} -->\nNo end marker.\n"})
        self.assertBlocked(p, p.install(), "unbalanced")


if __name__ == "__main__":
    unittest.main()
