"""Check repository links on the Pages site, which publishes only docs/."""
from pathlib import Path
import re
import unittest
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
REPOSITORY_URL = "https://github.com/rubelw/dcg_goal_alignment/blob/main/"


class PagesNavigationTests(unittest.TestCase):
    def test_pages_links_use_published_destinations(self):
        pages = {path: path.read_text() for path in DOCS.glob("*.md")}
        routes = {
            match.group(1)
            for text in pages.values()
            if (match := re.search(r"^permalink: (\S+)", text, re.MULTILINE))
        }

        for path, text in pages.items():
            with self.subTest(page=path.name):
                self.assertNotRegex(text, r'(?:\]\(\s*|href=")\.\./')
                for target in re.findall(
                    re.escape(REPOSITORY_URL) + r"""([^"'#)\s<>]+)""", text
                ):
                    self.assertTrue((ROOT / unquote(target)).is_file(), target)
                for target in re.findall(r"\{\{\s*'(/[^']*)'\s*\|\s*relative_url", text):
                    published = DOCS / target.lstrip("/")
                    self.assertTrue(
                        target in routes or published.is_file()
                        or (target.endswith("/") and (published / "index.html").is_file()),
                        target,
                    )
