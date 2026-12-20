"""Structural checks for the skills in skills/ and the rules that point to them.

Each skill folder must work on its own from a user-level skills folder, so
every file a skill names relative to itself must be inside that folder.
"""

import re
import unittest
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
SKILLS = KIT / "skills"
RULES = SKILLS / "casd-setup/assets/AGENTS.md"
LIFECYCLE = ["casd-frame", "casd-depth", "casd-specify", "casd-apply", "casd-accept"]
EXERCISED = {
    "casd-brownfield-from-specs", "casd-brownfield-from-backlog", "casd-brownfield-converge",
    "casd-greenfield-from-idea", "casd-greenfield-from-research", "casd-greenfield-converge",
    "casd-greenfield-from-prototype",
}
PROVISIONAL_MARK = "> *Provisional:*"
OWN_FILE = re.compile(r"`(?:<[^`>]+>/)?((?:scripts|assets)/[^`\s]+)")


def frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        return {}
    return dict(line.split(": ", 1) for line in match.group(1).splitlines() if ": " in line and not line.startswith(" "))


def kit_version(text):
    match = re.search(r'(?m)^metadata:\n\s+kit-version:\s*"([^"]+)"', text)
    return match.group(1) if match else None


def folders():
    return sorted(p for p in SKILLS.iterdir() if p.is_dir())


class Skills(unittest.TestCase):
    def test_each_skill_is_well_formed(self):
        self.assertTrue(folders())
        for folder in folders():
            text = (folder / "SKILL.md").read_text()
            meta = frontmatter(text)
            self.assertEqual(meta.get("name"), folder.name, folder.name)
            self.assertRegex(folder.name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
            self.assertGreater(len(meta.get("description", "")), 40, folder.name)
            self.assertIn("**Outcome:**", text, folder.name)
            self.assertIn("\n## Informed by\n", text, folder.name)

    def test_every_skill_carries_the_kit_version(self):
        version = (KIT / "VERSION").read_text().strip()
        for folder in folders():
            self.assertEqual(kit_version((folder / "SKILL.md").read_text()), version, folder.name)

    def test_files_a_skill_names_are_inside_its_folder(self):
        for folder in folders():
            for path in OWN_FILE.findall((folder / "SKILL.md").read_text()):
                self.assertTrue((folder / path).exists(), f"{folder.name} refers to missing {path}")
        self.assertTrue((SKILLS / "casd-accept/scripts/casd-archive").is_file())
        self.assertTrue((SKILLS / "casd-accept/scripts/verified-openspec.txt").is_file())

    def test_rules_point_to_every_skill_and_nothing_else(self):
        rules = RULES.read_text()
        section = rules[rules.index("### Skills"):]
        pointed = set(re.findall(r"\| `(casd-[a-z-]+)` +\|", section))
        self.assertEqual(pointed, {p.name for p in folders()})
        for name in LIFECYCLE:
            self.assertRegex(section, rf"\| `{name}` +\|")

    def test_installer_knows_every_project_skill(self):
        source = (SKILLS / "casd-setup/scripts/install").read_text()
        start = source.index("KIT_SKILLS")
        listed = set(re.findall(r'"(casd-[a-z-]+)"', source[start:source.index("]", start)]))
        self.assertEqual(listed, {p.name for p in folders()} - {"casd-setup"})

    def test_setup_lists_every_entry_skill(self):
        text = (SKILLS / "casd-setup/SKILL.md").read_text()
        for folder in SKILLS.glob("casd-*field-from-*"):
            self.assertIn(f"`{folder.name}`", text, f"casd-setup does not list {folder.name}")

    def test_adoption_entries_end_in_their_convergence_step(self):
        for kind in ("brownfield", "greenfield"):
            entries = sorted(SKILLS.glob(f"casd-{kind}-from-*/SKILL.md"))
            self.assertTrue(entries, kind)
            for path in entries:
                self.assertIn(f"continue with `casd-{kind}-converge`", path.read_text(), path.parent.name)

    def test_unexercised_adoption_skills_are_marked_provisional(self):
        for path in SKILLS.glob("casd-*field-*/SKILL.md"):
            name = path.parent.name
            body = path.read_text().split("\n**Outcome:**", 1)[0]
            if name in EXERCISED:
                self.assertNotIn(PROVISIONAL_MARK, body, name)
            else:
                self.assertIn(PROVISIONAL_MARK, body, name)

    def test_skills_refer_only_to_existing_skills(self):
        known = {p.name for p in folders()}
        for path in SKILLS.glob("*/SKILL.md"):
            for name in re.findall(r"`(casd-[a-z-]+)`", path.read_text()):
                if name not in ("casd-archive", "casd-probe"):  # the helper, and setup's throwaway change
                    self.assertIn(name, known, f"{path.parent.name} refers to unknown skill {name}")


if __name__ == "__main__":
    unittest.main()
