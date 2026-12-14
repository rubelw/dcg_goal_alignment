"""Check how the public-review builder handles local archive references."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from build_public_review import (  # noqa: E402
    check_public_text,
    load_archive_sources,
    public_archive_url,
    redact_archive_code_refs,
)


class PublicReviewLinksTest(unittest.TestCase):
    def test_optional_register_accepts_only_public_https_entries(self):
        with tempfile.TemporaryDirectory() as directory:
            register = Path(directory) / "register.json"
            self.assertEqual(load_archive_sources(register), {})
            register.write_text(json.dumps({"sources": {
                "https://example.org/calendar.pdf?version=2#page=7": {
                    "path": "sources/external/calendar.pdf",
                },
                "http://example.org/old.pdf": {"path": "sources/external/http.pdf"},
                "file:///audit-private.pdf": {"path": "sources/external/file.pdf"},
                "https:///no-host": {"path": "sources/external/no-host.pdf"},
                "https://user:secret@example.org/document": {
                    "path": "sources/external/login.pdf",
                },
                "https://example.org/no-path": {},
                "https://example.org/archive": {"path": "sources/dcg/board_meetings/archive/file.pdf"},
            }}))
            sources = load_archive_sources(register)
        self.assertEqual(set(sources), {"sources/external/calendar.pdf"})
        calendar = sources["sources/external/calendar.pdf"]
        self.assertEqual(public_archive_url(calendar, None),
                         "https://example.org/calendar.pdf?version=2#page=7")
        self.assertEqual(public_archive_url(calendar, "page=1"),
                         "https://example.org/calendar.pdf?version=2#page=1")

    def test_archive_paths_cannot_leak_in_public_prose(self):
        doc = Path("fixture.md")
        text = "See `sources/dcg/board_meetings/archive/saved packet.pdf` and `item 5`."
        public = redact_archive_code_refs(text)
        self.assertEqual(public, "See the local source archive and `item 5`.")
        check_public_text(public, doc)
        for path in (
            "sources/dcg/board_meetings/archive/saved.pdf",
            "sources%2Fexternal%2Fsaved.pdf",
            ".local-voice-analysis/audio.wav",
            "file:///audit-private.pdf",
        ):
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, "fixture.md"):
                check_public_text(f"See {path}.", doc)
