import pathlib
import re
import unittest
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[1]
FILES = ["README.md", "SKILL.md", "references/routing.md", "references/delivery.md", "references/validation.md"]


class PackageTest(unittest.TestCase):
    def test_skill_manifest_and_explicit_entry(self):
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        self.assertRegex(text, r"\A---\nname: lumbergh\ndescription: [^\n]+\n---\n")
        self.assertIn("$lumbergh", (ROOT / "agents/openai.yaml").read_text(encoding="utf-8"))

    def test_relative_links_resolve_inside_the_package(self):
        for file in FILES:
            p = ROOT / file
            text = p.read_text(encoding="utf-8")
            for link in re.findall(r"\]\(([^)\s]+)\)", text):
                target = link.split("#", 1)[0]
                if target and not target.startswith(("https://", "http://")):
                    resolved = (p.parent / target).resolve()
                    self.assertTrue(resolved.is_relative_to(ROOT))
                    self.assertTrue(resolved.is_file(), (file, link))

    def test_credited_upstreams_and_original_art(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        for source in ("DietrichGebert/ponytail", "pbakaus/impeccable",
                       "Leonxlnx/taste-skill", "AxolDad/axoldad-prune"):
            self.assertIn("https://github.com/" + source, text)
        svg = ET.parse(ROOT / "assets/lumbergh.svg").getroot()
        self.assertEqual(svg.tag.rsplit("}", 1)[-1], "svg")
        self.assertEqual(svg.attrib.get("role"), "img")
        for item in svg.iter():
            self.assertNotIn(item.tag.rsplit("}", 1)[-1], ("script", "image", "foreignObject"))
            self.assertFalse(any("href" in attr or attr.lower().startswith("on") for attr in item.attrib))

if __name__ == "__main__":
    unittest.main()
