"""Checks that the rule templates in rules/ work with the installed OpenSpec.

    OPENSPEC=/path/to/openspec python3 -m unittest discover -s tests
"""

import os
import re
import shutil
import subprocess
import tempfile
import tomllib
import unittest
from pathlib import Path

RULES = Path(__file__).resolve().parent.parent / "skills" / "casd-setup" / "assets"
OPENSPEC = os.environ.get("OPENSPEC") or shutil.which("openspec")


def filled(text):
    """The template with every <...> placeholder replaced by a sample value."""
    return re.sub(r"<[^<>\n]+>", "SAMPLE-VALUE", text)


@unittest.skipUnless(OPENSPEC, "set OPENSPEC or put openspec on PATH")
class ConfigTemplate(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.mkdtemp()
        cls.root = Path(cls.temp)
        subprocess.run(["git", "init", "-q"], cwd=cls.root, check=True)
        (cls.root / "openspec/specs").mkdir(parents=True)
        (cls.root / "openspec/config.yaml").write_text(filled((RULES / "openspec-config.yaml").read_text()))
        subprocess.run([OPENSPEC, "new", "change", "probe"], cwd=cls.root, check=True, capture_output=True)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.temp)

    def instructions(self, *args):
        result = subprocess.run([OPENSPEC, "instructions", *args, "--change", "probe"],
                                cwd=self.root, capture_output=True, text=True)
        return result.stdout + result.stderr

    def template(self):
        # The template is YAML; its rules are plain "- text" lines under each artifact.
        rules, artifact = {}, None
        for line in (RULES / "openspec-config.yaml").read_text().splitlines():
            if match := re.match(r"^  (\w+):$", line):
                artifact = match.group(1)
            elif artifact and (match := re.match(r"^\s+- (.+)$", line)):
                rules.setdefault(artifact, []).append(filled(match.group(1)))
        return rules

    def test_context_and_rules_reach_each_artifact(self):
        rules = self.template()
        for artifact in ("proposal", "specs", "design", "tasks"):
            out = self.instructions(artifact)
            self.assertIn("read the CASD section of AGENTS.md", out, artifact)
            for rule in rules[artifact]:
                self.assertIn(rule, out, f"{artifact} is missing rule: {rule}")

    def test_operation_guidance_reaches_apply_and_archive(self):
        rules = self.template()
        for operation in ("apply", "archive"):
            out = self.instructions(operation)
            self.assertNotIn("must be an array", out)
            for line in rules[operation]:
                self.assertIn(line, out, f"{operation} is missing guidance: {line}")


class OtherTemplates(unittest.TestCase):
    def test_casd_toml_parses_once_filled(self):
        config = tomllib.loads(filled((RULES / "casd.toml").read_text()))
        self.assertEqual(config["retired_ids"], [])
        self.assertEqual(config["archive"]["gates"], [])
        self.assertIn("kit_version", config)

    def test_agents_section_is_delimited_and_covers_each_rule(self):
        text = (RULES / "AGENTS.md").read_text()
        self.assertTrue(text.startswith("<!-- CASD rules."))
        self.assertTrue(text.rstrip().endswith("<!-- End of CASD rules. -->"))
        for heading in ("Where things live", "Authority", "Specifications", "Security note",
                        "Evidence", "Archive", "Working principles", "Skills"):
            self.assertIn(f"### {heading}", text)


if __name__ == "__main__":
    unittest.main()
