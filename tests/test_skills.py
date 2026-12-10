"""Structural checks for the skills in skills/ and the rules that point to them."""

import re
import unittest
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
SKILLS = KIT / "skills"
LIFECYCLE = ["casd-frame", "casd-depth", "casd-specify", "casd-apply", "casd-accept"]
EXERCISED = {"casd-brownfield-from-specs", "casd-brownfield-from-backlog", "casd-brownfield-converge"}
PROVISIONAL_MARK = "> *Provisional:*"


def frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        return {}
    return dict(line.split(": ", 1) for line in match.group(1).splitlines() if ": " in line)


class Skills(unittest.TestCase):
    def test_each_skill_is_well_formed(self):
        folders = sorted(p for p in SKILLS.iterdir() if p.is_dir())
        self.assertTrue(folders)
        for folder in folders:
            text = (folder / "SKILL.md").read_text()
            meta = frontmatter(text)
            self.assertEqual(meta.get("name"), folder.name, folder.name)
            self.assertRegex(folder.name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
            self.assertGreater(len(meta.get("description", "")), 40, folder.name)
            self.assertIn("**Outcome:**", text, folder.name)
            self.assertIn("\n## Informed by\n", text, folder.name)

    def test_rules_point_to_every_lifecycle_skill(self):
        rules = (KIT / "rules/AGENTS.md").read_text()
        for name in LIFECYCLE:
            self.assertIn(f"`casd/skills/{name}/SKILL.md`", rules)
            self.assertTrue((SKILLS / name / "SKILL.md").is_file(), name)

    def test_rules_point_to_every_skill_and_nothing_else(self):
        rules = (KIT / "rules/AGENTS.md").read_text()
        pointed = set(re.findall(r"`casd/skills/([a-z0-9-]+)/SKILL\.md`", rules))
        folders = {p.name for p in SKILLS.iterdir() if p.is_dir()}
        self.assertEqual(pointed, folders)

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
        known = {p.name for p in SKILLS.iterdir() if p.is_dir()}
        for path in SKILLS.glob("*/SKILL.md"):
            for name in re.findall(r"`(casd-[a-z-]+)`", path.read_text()):
                if name != "casd-archive":  # the helper in casd/bin, not a skill
                    self.assertIn(name, known, f"{path.parent.name} refers to unknown skill {name}")


if __name__ == "__main__":
    unittest.main()
