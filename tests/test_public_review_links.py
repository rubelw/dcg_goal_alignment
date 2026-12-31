"""Check how the public-review builder handles local archive references."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from build_public_review import (  # noqa: E402
    PUBLIC_PROFILE_FILES,
    public_profile_assets,
    check_public_text,
    is_local_working_file,
    load_archive_sources,
    public_archive_url,
    redact_archive_code_refs,
)


class PublicReviewLinksTest(unittest.TestCase):
    def test_profile_assets_exclude_unreviewed_downloads(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            extras = {
                "dcg-profile-summaries-2024-2026.json", "technical-guide-2026.pdf",
                "iowa-isasp-district-2026.xlsx", "iowa-chronic-absence-district-2026.xlsx",
                "local-export.csv",
            }
            for name in extras.union(PUBLIC_PROFILE_FILES):
                (folder / name).touch()
            selected = {path.name for path in public_profile_assets(folder)}
            self.assertFalse(selected & extras)
            self.assertEqual(selected, set(PUBLIC_PROFILE_FILES))
            self.assertIn("dcg-profile-performance-detail-2024-2026.csv", selected)
            self.assertIn("technical-guide.pdf", selected)

    def test_missing_or_linked_profile_asset_stops_build(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            for name in PUBLIC_PROFILE_FILES:
                (folder / name).touch()
            guide = folder / "technical-guide.pdf"
            guide.unlink()
            with self.assertRaisesRegex(ValueError, "technical-guide"):
                public_profile_assets(folder)
            local = folder / "private.pdf"
            local.touch()
            guide.symlink_to(local)
            with self.assertRaisesRegex(ValueError, "technical-guide"):
                public_profile_assets(folder)

    def test_local_book_drafts_and_planning_files_stay_out_of_public_review(self):
        for path in (
            "analysis/guides/dcg-case-study-book.md",
            "analysis/guides/dcg-case-study-book/2026-12-17-ai-scope-replay.md",
            "analysis/guides/dcg-case-study-book/notes/future.md",
            "dcg-current/agenda-history/2026-december/2026-12-14-minutes-reconciliation-checklist.md",
            "dcg-current/upcoming-agendas/2027-january/2027-01-25-superintendent-review-brief.md",
        ):
            self.assertTrue(is_local_working_file(path), path)
        for path in (
            "analysis/guides/dcg-case-study-book-review.md",
            "dcg-current/upcoming-agendas/2027-january/2027-01-25-superintendent-review-handout.md",
            "docs/dcg-case-study/assessment/index.html",
        ):
            self.assertFalse(is_local_working_file(path), path)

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
