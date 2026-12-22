import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PackageTest(unittest.TestCase):
    def test_skill_headers(self):
        skills = [p for p in (ROOT / "skills").iterdir() if p.is_dir()]
        self.assertTrue(skills)
        for skill in skills:
            with self.subTest(skill=skill.name):
                text = (skill / "SKILL.md").read_text(encoding="utf-8")
                self.assertTrue(text.startswith("---\n"))
                header, _, body = text[4:].partition("\n---\n")
                self.assertIn(f"name: {skill.name}", header.splitlines())
                self.assertRegex(header, r"(?m)^description:\s*\S")
                self.assertTrue(body.strip())

    def test_manifests(self):
        versions = set()
        for agent in ("claude", "codex"):
            plugin = json.loads((ROOT / f".{agent}-plugin/plugin.json").read_text(encoding="utf-8"))
            self.assertEqual(plugin["name"], "issue-kit")
            versions.add(plugin["version"])
        self.assertEqual(len(versions), 1)
        for path in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
            catalog = json.loads((ROOT / path).read_text(encoding="utf-8"))
            self.assertIn("issue-kit", [p["name"] for p in catalog["plugins"]])

    def test_explicit_invocation_only(self):
        for name in ("sharpen", "reframe"):
            with self.subTest(skill=name):
                folder = ROOT / "skills" / name
                header = (folder / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[1].splitlines()
                self.assertIn("user-invocable: true", header)
                self.assertIn("disable-model-invocation: true", header)
                config = (folder / "agents/openai.yaml").read_text(encoding="utf-8")
                self.assertIn("policy:\n  allow_implicit_invocation: false\n", config)
