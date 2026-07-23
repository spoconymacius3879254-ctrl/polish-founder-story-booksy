import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PL = (ROOT / "THREAD_PL.md").read_text()
EN = (ROOT / "THREAD_EN.md").read_text()
SOURCES = (ROOT / "SOURCES.md").read_text()
SVG = ROOT / "founder-story-card.svg"


def posts(document: str) -> list[str]:
    return [
        body.strip()
        for body in re.split(r"(?m)^## \d/8\s*$", document)[1:]
    ]


class ContentTests(unittest.TestCase):
    def test_threads_have_eight_x_sized_posts(self):
        for document in (PL, EN):
            thread = posts(document)
            self.assertEqual(len(thread), 8)
            for index, post in enumerate(thread, 1):
                self.assertLessEqual(
                    len(post),
                    280,
                    f"post {index} has {len(post)} characters",
                )

    def test_required_tag_and_all_event_links_are_present(self):
        for document in (PL, EN):
            self.assertIn("@SuperteamPOL", document)
            for city in ("WWA", "KRK", "WRO", "GDA"):
                self.assertIn(f"https://luma.com/NextGenFounders{city}", document)

    def test_quantified_claim_has_first_party_source(self):
        self.assertIn("38 mln", PL)
        self.assertIn("38 million", EN)
        self.assertIn("https://booksy.com/", SOURCES)

    def test_svg_is_editable_and_accessible(self):
        root = ET.parse(SVG).getroot()
        self.assertEqual(root.attrib["width"], "1200")
        self.assertEqual(root.attrib["height"], "675")
        self.assertEqual(root.attrib["role"], "img")
        text = SVG.read_text()
        self.assertIn("<title", text)
        self.assertIn("<desc", text)
        self.assertIn("38M+ users", text)


if __name__ == "__main__":
    unittest.main()
