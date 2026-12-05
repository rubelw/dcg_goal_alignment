"""Check that the downloadable starter is current and works on its own."""
from pathlib import Path
import re
import unittest
from urllib.parse import unquote
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
STARTER = ROOT / "examples/new-district-starter"


class StarterZipTests(unittest.TestCase):
    def test_download_matches_editable_kit_and_keeps_local_links_inside(self):
        files = {
            path.relative_to(STARTER.parent).as_posix(): path
            for path in STARTER.rglob("*.md")
        }
        with ZipFile(ROOT / "docs/new-district-starter.zip") as archive:
            self.assertCountEqual(archive.namelist(), files)
            for member, path in files.items():
                with self.subTest(member=member):
                    self.assertEqual(archive.read(member), path.read_bytes())
                    for link in re.findall(r"\]\(([^)]+)\)", path.read_text()):
                        if link.startswith(("#", "https://", "http://")):
                            continue
                        target = (path.parent / unquote(link.split("#", 1)[0])).resolve()
                        self.assertIn(target, files.values(), link)
