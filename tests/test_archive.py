"""Fixture tests for bin/casd-archive.

    OPENSPEC=/path/to/openspec python3 -m unittest discover -s tests

Each test builds a throwaway Git project, runs the helper and checks its exit
code, its output and what it changed. Post-archive faults that a correct
OpenSpec never produces are injected through a wrapper around the real CLI.
"""

import os
import shutil
import stat
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

HELPER = Path(__file__).resolve().parent.parent / "skills" / "casd-accept" / "scripts" / "casd-archive"
OPENSPEC = os.environ.get("OPENSPEC") or shutil.which("openspec")
PURPOSE = "Core behavior that the fixture project uses to exercise the CASD archive helper."

CORE = f"""# core Specification

## Purpose

{PURPOSE}

## Requirements

### Requirement: C1

The system SHALL greet the user.

#### Scenario: C1 greeting

- **WHEN** the user arrives
- **THEN** the system greets them

### Requirement: C2

The system SHALL say goodbye.

#### Scenario: C2 farewell

- **WHEN** the user leaves
- **THEN** the system says goodbye
"""

MODIFY_C1 = """## MODIFIED Requirements

### Requirement: C1

The system SHALL greet the user by name.

#### Scenario: C1 greeting

- **WHEN** the user arrives
- **THEN** the system greets them by name
"""

REMOVE_C2 = """## REMOVED Requirements

### Requirement: C2

**Reason**: The fixture no longer says goodbye.

**Migration**: None.
"""

RENAME_C2 = """## RENAMED Requirements

- FROM: `### Requirement: C2`
- TO: `### Requirement: C3`
"""

NEW_PURPOSE = "Core behavior, greeting users by name and saying goodbye, that the fixture uses to exercise the helper."

NEW_THING = """## Purpose

The thing capability exists so the fixture can check how new capabilities are archived.

## ADDED Requirements

### Requirement: {rid}

The system SHALL provide a thing.

#### Scenario: {rid} thing

- **WHEN** asked
- **THEN** a thing appears
"""


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(textwrap.dedent(text))


def git(root, *args):
    return subprocess.run(["git", *args], cwd=root, check=True, capture_output=True, text=True).stdout.strip()


def add_change(root, name, deltas, tasks="- [x] 1.1 Do it\n", links="", purposes=None, skip_specs=False):
    folder = root / "openspec/changes" / name
    write(folder / ".openspec.yaml", "schema: spec-driven\ncreated: 2026-12-10\n" + ("skip_specs: true\n" if skip_specs else ""))
    changes = "".join(f"### {capability}\n\n{text}\n\n" for capability, text in (purposes or {}).items())
    write(folder / "proposal.md", f"## Why\n\nFixture change {name}.{links}\n\n## What Changes\n\n- Fixture.\n\n"
                                  "## Capabilities\n\n### New Capabilities\n\n- None.\n\n### Modified Capabilities\n\n- None.\n\n"
                                  + (f"## Purpose changes\n\n{changes}" if purposes else "")
                                  + "## Impact\n\nNone.\n")
    write(folder / "design.md", "## Context\n\nFixture.\n\n## Decisions\n\n- None.\n")
    write(folder / "tasks.md", f"## 1. Work\n\n{tasks}")
    for capability, text in deltas.items():
        write(folder / "specs" / capability / "spec.md", text)


class Project:
    def __init__(self, temp, casd_toml=""):
        self.root = Path(temp, "project")
        self.root.mkdir()
        git(self.root, "init", "-q", "-b", "main")
        git(self.root, "config", "user.email", "fixture@example.invalid")
        git(self.root, "config", "user.name", "Fixture")
        write(self.root / "openspec/config.yaml", "schema: spec-driven\n")
        write(self.root / "openspec/specs/core/spec.md", CORE)
        write(self.root / "docs/note.md", "# Note\n")
        if casd_toml:
            write(self.root / "openspec/casd.toml", casd_toml)
        self.commit("baseline")

    def commit(self, message):
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", message)
        return git(self.root, "rev-parse", "HEAD")

    def archive(self, change, reviewed, openspec=None):
        env = dict(os.environ, OPENSPEC=str(openspec or OPENSPEC))
        result = subprocess.run([sys.executable, "-I", str(HELPER), change, "--reviewed", reviewed],
                                cwd=self.root, capture_output=True, text=True, env=env)
        return result.returncode, result.stdout + result.stderr

    def clean(self):
        return git(self.root, "status", "--porcelain") == ""


def wrapper(temp, script):
    """An `openspec` stand-in that runs `script` (bash) around the real CLI."""
    path = Path(temp, "openspec-wrapper")
    path.write_text(f"#!/bin/bash\nREAL={OPENSPEC!r}\n{textwrap.dedent(script)}\n")
    path.chmod(path.stat().st_mode | stat.S_IEXEC)
    return path


@unittest.skipUnless(OPENSPEC, "set OPENSPEC or put openspec on PATH")
class ArchiveHelper(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.temp)

    def project(self, casd_toml=""):
        return Project(self.temp, casd_toml)

    def assertBlocked(self, project, result, phrase):
        code, out = result
        self.assertEqual(code, 1, out)
        self.assertIn(phrase, out)
        self.assertTrue(project.clean(), "a blocked archive changed the tree")

    # --- passing paths ---------------------------------------------------

    def test_new_capability_with_purpose_and_a_link_one_level_up(self):
        p = self.project()
        add_change(p.root, "add-thing", {"core": MODIFY_C1, "thing": NEW_THING.format(rid="T1")},
                   links=" See [the note](../../../docs/note.md).")
        head = p.commit("change")
        code, out = p.archive("add-thing", head)
        self.assertEqual(code, 0, out)
        self.assertIn("-> ../../../../docs/note.md", out)
        self.assertIn("exists so the fixture can check", (p.root / "openspec/specs/thing/spec.md").read_text())
        self.assertIn("by name", (p.root / "openspec/specs/core/spec.md").read_text())
        self.assertEqual(git(p.root, "rev-parse", "HEAD"), head, "the helper committed")
        self.assertFalse(p.clean(), "the archive result should be left uncommitted")
        self.assertIn("the new baseline reads exactly as the accepted deltas", out)
        self.assertIn("nothing differs from what the developer accepted", out)

    def test_purpose_change_beside_a_requirement_delta(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1}, purposes={"core": NEW_PURPOSE})
        code, out = p.archive("c", p.commit("change"))
        self.assertEqual(code, 0, out)
        spec = (p.root / "openspec/specs/core/spec.md").read_text()
        self.assertIn(NEW_PURPOSE, spec)
        self.assertNotIn(PURPOSE, spec)
        self.assertIn("by name.", spec)
        self.assertIn("Purpose of core set as the proposal states", out)
        self.assertIn("reads exactly as the accepted deltas", out)

    def test_purpose_change_alone_in_a_change_without_deltas(self):
        p = self.project()
        add_change(p.root, "c", {}, purposes={"core": NEW_PURPOSE}, skip_specs=True)
        code, out = p.archive("c", p.commit("change"))
        self.assertEqual(code, 0, out)
        spec = (p.root / "openspec/specs/core/spec.md").read_text()
        self.assertIn(NEW_PURPOSE, spec)
        self.assertEqual(spec.replace(NEW_PURPOSE, PURPOSE), CORE, "only the Purpose may change")
        self.assertIn("reads exactly as the accepted deltas", out)

    def test_removed_requirement_matches_its_delta(self):
        p = self.project()
        add_change(p.root, "c", {"core": REMOVE_C2})
        code, out = p.archive("c", p.commit("change"))
        self.assertEqual(code, 0, out)
        self.assertNotIn("Requirement: C2", (p.root / "openspec/specs/core/spec.md").read_text())
        self.assertIn("reads exactly as the accepted deltas", out)

    def test_renamed_requirement_matches_its_delta(self):
        p = self.project()
        add_change(p.root, "c", {"core": RENAME_C2})
        code, out = p.archive("c", p.commit("change"))
        self.assertEqual(code, 0, out)
        self.assertIn("Requirement: C3", (p.root / "openspec/specs/core/spec.md").read_text())
        self.assertIn("reads exactly as the accepted deltas", out)

    def test_whitespace_only_rewrite_of_a_touched_requirement_passes(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1})
        head = p.commit("change")
        fake = wrapper(self.temp, """
            "$REAL" "$@" || exit $?
            [ "$1" = archive ] && sed -i 's/^The system SHALL greet the user by name\\.$/The system SHALL greet  the user by name./' openspec/specs/core/spec.md
            exit 0""")
        code, out = p.archive("c", head, openspec=fake)
        self.assertEqual(code, 0, out)
        self.assertIn("reads exactly as the accepted deltas", out)

    def test_link_from_outside_into_the_change_is_repaired(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1})
        write(p.root / "docs/status.md", "See the [change](../openspec/changes/c/proposal.md#why).\n")
        code, out = p.archive("c", p.commit("change"))
        self.assertEqual(code, 0, out)
        self.assertRegex((p.root / "docs/status.md").read_text(),
                         r"\]\(\.\./openspec/changes/archive/\d{4}-\d{2}-\d{2}-c/proposal\.md#why\)")

    def test_link_broken_before_the_archive_does_not_block(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1})
        write(p.root / "docs/old.md", "A [stale link](gone.md) from long ago.\n")
        code, out = p.archive("c", p.commit("change"))
        self.assertEqual(code, 0, out)

    def test_task_edits_after_review_are_allowed(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1}, tasks="- [ ] 1.1 Do it\n")
        reviewed = p.commit("change")
        (p.root / "openspec/changes/c/tasks.md").write_text("## 1. Work\n\n- [x] 1.1 Do it (evidence recorded)\n")
        p.commit("tick")
        code, out = p.archive("c", reviewed)
        self.assertEqual(code, 0, out)

    def test_disjoint_baseline_edit_after_review_passes(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1})
        reviewed = p.commit("change")
        spec = p.root / "openspec/specs/core/spec.md"
        spec.write_text(spec.read_text().replace("say goodbye.", "say goodbye politely."))
        p.commit("another archive touched C2")
        code, out = p.archive("c", reviewed)
        self.assertEqual(code, 0, out)

    def test_whitespace_only_rewrite_outside_the_change_passes(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1})
        head = p.commit("change")
        fake = wrapper(self.temp, """
            "$REAL" "$@" || exit $?
            [ "$1" = archive ] && sed -i 's/^The system SHALL say goodbye\\.$/\\nThe system SHALL say goodbye./' openspec/specs/core/spec.md
            exit 0""")
        code, out = p.archive("c", head, openspec=fake)
        self.assertEqual(code, 0, out)

    def test_overlapping_change_is_reported(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1})
        add_change(p.root, "other", {"core": MODIFY_C1.replace("by name", "warmly")})
        head = p.commit("two changes")
        code, out = p.archive("c", head)
        self.assertEqual(code, 0, out)
        self.assertIn("WARN  active change other also touches core/C1", out)

    def test_unverified_openspec_version_warns(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1})
        head = p.commit("change")
        fake = wrapper(self.temp, '[ "$1" = --version ] && { echo 9.9.9; exit 0; }\nexec "$REAL" "$@"')
        code, out = p.archive("c", head, openspec=fake)
        self.assertEqual(code, 0, out)
        self.assertIn("OpenSpec 9.9.9 is not verified", out)

    def test_project_on_another_kit_version_warns(self):
        p = self.project('kit_version = "0.0.1"\n')
        add_change(p.root, "c", {"core": MODIFY_C1})
        head = p.commit("change")
        code, out = p.archive("c", head)
        self.assertEqual(code, 0, out)
        self.assertIn("the project records kit 0.0.1, but the installed CASD skills are", out)

    def test_project_on_the_skills_kit_version_does_not_warn(self):
        version = (Path(__file__).resolve().parent.parent / "VERSION").read_text().strip()
        p = self.project(f'kit_version = "{version}"\n')
        add_change(p.root, "c", {"core": MODIFY_C1})
        head = p.commit("change")
        code, out = p.archive("c", head)
        self.assertEqual(code, 0, out)
        self.assertNotIn("the project records kit", out)

    def test_passing_gate_runs(self):
        p = self.project('[archive]\ngates = ["true"]\n')
        add_change(p.root, "c", {"core": MODIFY_C1})
        code, out = p.archive("c", p.commit("change"))
        self.assertEqual(code, 0, out)
        self.assertIn("project gate passed: true", out)
        self.assertIn("project gate passed after the archive: true", out)

    # --- blocks before the archive ---------------------------------------

    def test_missing_purpose_blocks(self):
        p = self.project()
        without_purpose = "## ADDED" + NEW_THING.format(rid="T1").split("## ADDED", 1)[1]
        add_change(p.root, "c", {"thing": without_purpose})
        self.assertBlocked(p, p.archive("c", p.commit("change")), "has no '## Purpose' section")

    def test_purpose_change_for_an_unknown_capability_blocks(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1}, purposes={"nowhere": NEW_PURPOSE})
        self.assertBlocked(p, p.archive("c", p.commit("change")), "no capability named nowhere")

    def test_purpose_changes_naming_no_capability_block(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1})
        proposal = p.root / "openspec/changes/c/proposal.md"
        proposal.write_text(proposal.read_text().replace("## Impact", f"## Purpose changes\n\n{NEW_PURPOSE}\n\n## Impact"))
        self.assertBlocked(p, p.archive("c", p.commit("change")), "names no capability")

    def test_short_purpose_change_blocks(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1}, purposes={"core": "Too short."})
        self.assertBlocked(p, p.archive("c", p.commit("change")), "shorter than 50 characters")

    def test_delta_purpose_for_an_existing_capability_blocks(self):
        p = self.project()
        add_change(p.root, "c", {"core": f"## Purpose\n\n{NEW_PURPOSE}\n\n{MODIFY_C1}"})
        self.assertBlocked(p, p.archive("c", p.commit("change")), "'## Purpose changes' in the proposal")

    def test_purpose_changed_since_review_blocks(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1}, purposes={"core": NEW_PURPOSE})
        reviewed = p.commit("change")
        spec = p.root / "openspec/specs/core/spec.md"
        spec.write_text(spec.read_text().replace("exercise the CASD", "test the CASD"))
        p.commit("another change rewrote the Purpose")
        self.assertBlocked(p, p.archive("c", reviewed), "Purpose of core changed since the reviewed revision")

    def test_inputs_edited_after_approval_block(self):  # audit F8
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1})
        reviewed = p.commit("change")
        delta = p.root / "openspec/changes/c/specs/core/spec.md"
        delta.write_text(delta.read_text().replace("by name", "by full name"))
        p.commit("edit after approval")
        self.assertBlocked(p, p.archive("c", reviewed), "reviewed inputs changed since the approval")

    def test_stale_edit_to_a_requirement_changed_since_review_blocks(self):  # audit F5
        p = self.project()
        add_change(p.root, "b", {"core": MODIFY_C1})
        reviewed = p.commit("change B reviewed")
        spec = p.root / "openspec/specs/core/spec.md"
        spec.write_text(spec.read_text().replace("greet the user.", "greet the user warmly."))
        p.commit("change A archived first, same scenario name")
        self.assertBlocked(p, p.archive("b", reviewed), "baseline requirement core/C1 changed")

    def test_duplicate_id_across_capabilities_blocks(self):
        p = self.project()
        add_change(p.root, "c", {"thing": NEW_THING.format(rid="C2")})
        self.assertBlocked(p, p.archive("c", p.commit("change")), "thing/C2 duplicates an ID in core")

    def test_id_retired_by_an_archived_change_blocks(self):
        p = self.project()
        write(p.root / "openspec/changes/archive/2026-12-01-old/specs/core/spec.md",
              "## REMOVED Requirements\n\n### Requirement: C9\n\n**Reason**: retired.\n")
        add_change(p.root, "c", {"thing": NEW_THING.format(rid="C9")})
        self.assertBlocked(p, p.archive("c", p.commit("change")), "thing/C9 reuses a retired requirement ID")

    def test_id_retired_before_adoption_blocks(self):
        p = self.project('retired_ids = ["R7"]\n')
        add_change(p.root, "c", {"thing": NEW_THING.format(rid="R7")})
        self.assertBlocked(p, p.archive("c", p.commit("change")), "thing/R7 reuses a retired requirement ID")

    def test_unchecked_task_blocks(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1}, tasks="- [x] 1.1 Done\n- [ ] 1.2 Not done\n")
        self.assertBlocked(p, p.archive("c", p.commit("change")), "tasks are not all checked (1/2)")

    def test_missing_openspec_executable_blocks(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1})
        self.assertBlocked(p, p.archive("c", p.commit("change"), openspec=Path(self.temp, "absent")),
                           "which is not an executable file")

    def test_dirty_tree_blocks(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1})
        head = p.commit("change")
        (p.root / "scratch.txt").write_text("uncommitted\n")
        code, out = p.archive("c", head)
        self.assertEqual(code, 1, out)
        self.assertIn("the working tree is not clean", out)

    def test_failing_gate_blocks(self):
        p = self.project('[archive]\ngates = ["false"]\n')
        add_change(p.root, "c", {"core": MODIFY_C1})
        self.assertBlocked(p, p.archive("c", p.commit("change")), "project gate failed (1): false")

    def test_reviewed_revision_outside_history_blocks(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1})
        head = p.commit("change")
        git(p.root, "checkout", "-q", "-b", "side", "HEAD~1")
        git(p.root, "commit", "-q", "--allow-empty", "-m", "side")
        side = git(p.root, "rev-parse", "HEAD")
        git(p.root, "checkout", "-q", "main")
        self.assertBlocked(p, p.archive("c", side), "is not an ancestor of HEAD")
        self.assertEqual(git(p.root, "rev-parse", "HEAD"), head)

    # --- failures after the archive --------------------------------------

    def test_real_edit_outside_the_change_fails(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1})
        head = p.commit("change")
        fake = wrapper(self.temp, """
            "$REAL" "$@" || exit $?
            [ "$1" = archive ] && sed -i 's/say goodbye\\./wave goodbye./' openspec/specs/core/spec.md
            exit 0""")
        code, out = p.archive("c", head, openspec=fake)
        self.assertEqual(code, 3, out)
        self.assertIn("core/C2 changed beyond whitespace", out)

    def test_preamble_edit_beside_a_purpose_change_fails(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1}, purposes={"core": NEW_PURPOSE})
        head = p.commit("change")
        fake = wrapper(self.temp, """
            "$REAL" "$@" || exit $?
            [ "$1" = archive ] && sed -i 's/^# core Specification$/# core Specification, retitled/' openspec/specs/core/spec.md
            exit 0""")
        code, out = p.archive("c", head, openspec=fake)
        self.assertEqual(code, 3, out)
        self.assertIn("changed beyond its Purpose", out)

    def test_touched_requirement_unlike_its_delta_needs_review(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1})
        head = p.commit("change")
        fake = wrapper(self.temp, """
            "$REAL" "$@" || exit $?
            [ "$1" = archive ] && sed -i 's/greets them by name/greets them by nickname/' openspec/specs/core/spec.md
            exit 0""")
        code, out = p.archive("c", head, openspec=fake)
        self.assertEqual(code, 4, out)
        self.assertIn("DIFF  core/C1 differs from its accepted delta block", out)
        self.assertIn("the developer reviews `git diff`", out)
        self.assertEqual(git(p.root, "rev-parse", "HEAD"), head, "the helper committed")

    def test_new_capability_without_the_deltas_purpose_needs_review(self):
        p = self.project()
        add_change(p.root, "c", {"thing": NEW_THING.format(rid="T1")})
        head = p.commit("change")
        fake = wrapper(self.temp, """
            "$REAL" "$@" || exit $?
            [ "$1" = archive ] && sed -i 's/exists so the fixture/exists so that the fixture/' openspec/specs/thing/spec.md
            exit 0""")
        code, out = p.archive("c", head, openspec=fake)
        self.assertEqual(code, 4, out)
        self.assertIn("the new capability thing does not carry the delta's Purpose", out)

    def test_removed_requirement_left_in_the_baseline_needs_review(self):
        p = self.project()
        add_change(p.root, "c", {"core": REMOVE_C2})
        head = p.commit("change")
        fake = wrapper(self.temp, """
            "$REAL" "$@" || exit $?
            [ "$1" = archive ] && git show HEAD:openspec/specs/core/spec.md > openspec/specs/core/spec.md
            exit 0""")
        code, out = p.archive("c", head, openspec=fake)
        self.assertEqual(code, 4, out)
        self.assertIn("core/C2 was removed by the delta but is still in the baseline", out)

    def test_unrepairable_link_fails(self):
        p = self.project()
        add_change(p.root, "c", {"core": MODIFY_C1}, links=" See [missing](../../../docs/absent.md).")
        code, out = p.archive("c", p.commit("change"))
        self.assertEqual(code, 3, out)
        self.assertIn("links broken by the archive", out)

    def test_link_repair_that_breaks_a_gate_fails(self):
        # A repaired link once widened a Markdown table cell, so the result failed
        # the project's formatter although the helper said done.
        p = self.project('[archive]\ngates = ["python3 scripts/tables.py"]\n')
        write(p.root / "scripts/tables.py", TABLE_GATE)
        write(p.root / "docs/status.md", """\
            | Change | Proposal                                          |
            | ------ | ------------------------------------------------- |
            | c      | [proposal](../openspec/changes/c/proposal.md#why) |
            """)
        add_change(p.root, "c", {"core": MODIFY_C1})
        code, out = p.archive("c", p.commit("change"))
        self.assertEqual(code, 3, out)
        self.assertIn("project gate passed: python3 scripts/tables.py", out)
        self.assertIn("fix   docs/status.md", out)
        self.assertIn("project gate failed after the archive (1): python3 scripts/tables.py", out)
        self.assertNotIn("done", out)

    def test_gate_that_changes_the_archive_result_fails(self):
        gate = "sh -c 'test ! -d openspec/changes/archive || echo formatted >> docs/note.md'"
        p = self.project(f'[archive]\ngates = ["{gate}"]\n')
        add_change(p.root, "c", {"core": MODIFY_C1})
        code, out = p.archive("c", p.commit("change"))
        self.assertEqual(code, 3, out)
        self.assertIn("a project gate modified the archive result", out)


TABLE_GATE = """\
import pathlib, sys

# Stands in for a formatter check: every row of a Markdown table has one width.
bad = []
for path in pathlib.Path(".").rglob("*.md"):
    rows = [line for line in path.read_text().splitlines() if line.startswith("|")]
    if len({len(row) for row in rows}) > 1:
        bad.append(str(path))
print("unaligned tables: " + ", ".join(bad) if bad else "tables aligned")
sys.exit(1 if bad else 0)
"""


if __name__ == "__main__":
    unittest.main()
