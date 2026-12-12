"""Check repository links on the Pages site, which publishes only docs/."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
REPOSITORY_URL = "https://github.com/rubelw/dcg_goal_alignment/blob/main/"
REPOSITORY_TREE_URL = "https://github.com/rubelw/dcg_goal_alignment/tree/main/"
PORTAL = DOCS / "board-portal"


def markdown_routes():
    return {
        match.group(1): path
        for path in DOCS.glob("*.md")
        if (match := re.search(r"^permalink: (\S+)", path.read_text(), re.MULTILINE))
    }


class PortalMarkup(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.ids = set()
        self.feed(path.read_text())

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == "a" and "href" in attrs:
            self.links.append(attrs["href"])
        if "id" in attrs:
            self.ids.add(attrs["id"])


class PagesNavigationTests(unittest.TestCase):
    def test_portal_indexes_every_meeting_and_links_to_public_sources(self):
        pages = {path: PortalMarkup(path) for path in PORTAL.glob("*.html")}
        routes = markdown_routes()
        home = PORTAL / "index.html"
        meetings = set(PORTAL.glob("2[0-9][0-9][0-9]-*.html"))
        self.assertTrue(meetings, "Expected dated meeting pages")
        listed = [
            (PORTAL / unquote(urlsplit(link).path)).resolve()
            for link in pages[home].links
            if not urlsplit(link).netloc and link.endswith(".html")
            and re.match(r"^\d{4}-\d{2}-\d{2}", link)
        ]
        self.assertCountEqual(listed, meetings)

        for path in meetings | {home}:
            with self.subTest(page=path.name):
                self.assertIn("Independent case study", path.read_text())
                if path != home:
                    self.assertIn("index.html", pages[path].links)
        self.assertIn(
            REPOSITORY_URL + "dcg-current/README.md#public-goal-register",
            pages[PORTAL / "2026-11-23.html"].links,
        )

        for path, markup in pages.items():
            for href in markup.links:
                with self.subTest(page=path.name, link=href):
                    url = urlsplit(href)
                    location = href.split("#", 1)[0]
                    if location.startswith(REPOSITORY_URL):
                        self.assertTrue((ROOT / unquote(location.removeprefix(REPOSITORY_URL))).is_file())
                    elif location.startswith(REPOSITORY_TREE_URL):
                        self.assertTrue((ROOT / unquote(location.removeprefix(REPOSITORY_TREE_URL))).is_dir())
                    elif not url.netloc and not url.scheme:
                        target = (path.parent / unquote(url.path)).resolve() if url.path else path
                        if target == DOCS and url.path.endswith("/"):
                            target = DOCS / "index.md"
                        elif url.path.endswith("/") and target.is_relative_to(DOCS):
                            route = f"/{target.relative_to(DOCS).as_posix()}/"
                            target = routes.get(route, target / "index.html")
                        elif target.is_dir():
                            target = target / "index.html"
                        self.assertTrue(target.is_file(), target)
                        if url.fragment and target in pages:
                            self.assertIn(unquote(url.fragment), pages[target].ids)

    def test_pages_links_use_published_destinations(self):
        pages = {path: path.read_text() for path in DOCS.glob("*.md")}
        routes = markdown_routes()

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
