import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
PACKET = ROOT / "sources/dcg/board_meetings/public_packets/2026-11-23/regular meeting"
URL = "https://simbli.eboardsolutions.com/SB_Meetings/ViewMeeting.aspx?S=36031143&MID=33620"


class SimbliReviewTests(unittest.TestCase):
    def test_pending_meeting_without_official_id_stops_before_inventory(self):
        with TemporaryDirectory() as directory:
            manifest = Path(directory) / "pending.json"
            manifest.write_text(json.dumps({
                "meeting": {"date": "2026-12-14", "type": "workshop"},
                "records": {},
            }))
            result = subprocess.run(
                [sys.executable, str(ROOT / "scripts/review_simbli_sync.py"), str(manifest)],
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, "")
            self.assertIn("Wait for the official Simbli meeting ID", result.stderr)

    @unittest.skipUnless(shutil.which("pdftotext"), "saved PDF replay requires Poppler")
    def test_same_day_workshop_and_regular_meeting_stay_separate(self):
        day = "2026-10-26"
        agenda = next((PACKET.parents[1] / day).rglob("*Agenda.pdf"))
        with TemporaryDirectory() as directory:
            scratch = Path(directory)
            portal = scratch / "docs/board-portal"
            portal.mkdir(parents=True)
            for name in (f"{day}.html", f"{day}-workshop.html"):
                shutil.copyfile(ROOT / "docs/board-portal" / name, portal / name)
            input_path = scratch / "input.json"
            command = [sys.executable, str(ROOT / "scripts/review_simbli_sync.py"),
                       str(input_path), "--root", str(scratch)]

            def write_input(mid, meeting_type, agenda_file):
                url = URL.replace("33620", mid)
                input_path.write_text(json.dumps({
                    "meeting": {"id": mid, "date": day, "type": meeting_type},
                    "records": {
                        "agenda": {"url": url, "file": str(agenda_file)},
                        "minutes": {"url": url + "&T=1", "state": "missing"},
                    },
                }))

            write_input("33184", "regular", agenda)
            regular = json.loads(subprocess.check_output(command, text=True))
            self.assertEqual(regular["records"]["agenda"]["status"], "new")
            self.assertEqual(regular["review_targets"][0]["target"], f"docs/board-portal/{day}.html")

            write_input("33630", "workshop", agenda)
            workshop = json.loads(subprocess.check_output(command, text=True))
            self.assertEqual(workshop["records"]["agenda"]["status"], "needs review")
            self.assertEqual(workshop["review_targets"], [])
            baseline = scratch / "regular.json"
            baseline.write_text(json.dumps(regular))
            result = subprocess.run([*command, "--baseline", str(baseline)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn("Baseline report belongs to a different meeting", result.stderr)

            wrong_id = Path(shutil.copyfile(agenda, scratch / "Simbli-33630-agenda.pdf"))
            write_input("33184", "regular", wrong_id)
            conflict = json.loads(subprocess.check_output(command, text=True))
            self.assertIn("conflicting Simbli meeting ID", conflict["records"]["agenda"]["reason"])
            self.assertEqual(conflict["snapshot"], {})

    @unittest.skipUnless(shutil.which("pdftotext"), "saved PDF replay requires Poppler")
    def test_packet_minutes_repeat_revision_and_access_failure(self):
        with TemporaryDirectory() as directory:
            scratch = Path(directory)
            local = scratch / "sources/dcg/board_meetings/public_packets/2026-11-23/regular meeting"
            local.mkdir(parents=True)
            portal = Path("docs/board-portal/2026-11-23.html")
            dated_review = Path("dcg-current/agenda-history/2026-november/2026-11-23-record-check.md")
            for page in (portal, dated_review):
                (scratch / page).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / page, scratch / page)
            agenda = next(PACKET.glob("*Agenda.pdf"))
            minutes = next(PACKET.rglob("*Simbli-minutes.pdf"))
            attachment = next(PACKET.glob("*Goal Areas*.pdf"))
            shutil.copyfile(agenda, local / agenda.name)
            for source, name in [(agenda, "agenda.pdf"), (attachment, "attachment.pdf"), (minutes, "minutes.pdf")]:
                shutil.copyfile(source, scratch / name)
            (scratch / "challenge.html").write_text("<html>Request unsuccessful. Incapsula incident ID</html>")
            manifest = {
                "meeting": {"id": "33620", "date": "2026-11-23", "type": "regular"},
                "checked_on": "2026-12-09",
                "records": {
                    "agenda": {"url": URL, "file": "agenda.pdf"},
                    "attachment:goals": {"url": URL + "&AID=632711", "file": "attachment.pdf"},
                    "minutes": {"url": URL + "&T=1", "state": "missing"},
                },
            }
            command = [sys.executable, str(ROOT / "scripts/review_simbli_sync.py"),
                       str(scratch / "input.json"), "--root", str(scratch)]

            def run(baseline=None):
                (scratch / "input.json").write_text(json.dumps(manifest))
                args = command.copy()
                if baseline:
                    (scratch / "previous.json").write_text(json.dumps(baseline))
                    args.extend(["--baseline", str(scratch / "previous.json")])
                return json.loads(subprocess.check_output(args, text=True))

            first = run()
            self.assertEqual(first["records"]["agenda"]["status"], "new")
            self.assertTrue(first["records"]["agenda"]["saved_matches"])
            self.assertEqual(first["records"]["attachment:goals"]["status"], "new")
            self.assertEqual(first["records"]["minutes"]["status"], "missing")
            self.assertIn(portal.as_posix(), [target["target"] for target in first["review_targets"]])
            self.assertIn("Retain any recorded Board decisions.", first["review_targets"][0]["when"])

            manifest["records"]["minutes"] = {"url": URL + "&T=1", "file": "minutes.pdf"}
            second = run(first)
            self.assertEqual(second["records"]["minutes"]["status"], "new")
            self.assertEqual(second["records"]["agenda"]["status"], "unchanged")
            self.assertIn(f"{dated_review.as_posix()} and monthly log",
                          [target["target"] for target in second["review_targets"]])
            self.assertIn("exact motion, vote, and minutes page", second["review_targets"][0]["when"])
            self.assertIn("Published policy manual, workflow register, duties, and scenario tests",
                          [target["target"] for target in second["review_targets"]])
            full_records = manifest["records"]
            manifest["records"] = {"attachment:example-gap": {
                "url": URL + "&AID=999999", "state": "blocked",
            }}
            with_gap = run(first)
            manifest["records"] = {"minutes": full_records["minutes"]}
            manifest["checked_on"] = "2026-12-10"
            partial = run(with_gap)
            self.assertEqual(partial["records"]["minutes"]["status"], "new")
            self.assertEqual(partial["records"]["minutes"]["checked_on"], "2026-12-10")
            for key in ("agenda", "attachment:goals"):
                self.assertEqual(partial["records"][key]["status"], "not checked")
                self.assertEqual(partial["records"][key]["retained_sha256"], first["snapshot"][key]["sha256"])
            self.assertEqual(partial["snapshot"], second["snapshot"])
            self.assertEqual(partial["records"]["attachment:example-gap"]["status"], "not checked")
            self.assertEqual(partial["records"]["attachment:example-gap"]["last_status"], "blocked")
            self.assertEqual(partial["records"]["attachment:example-gap"]["checked_on"], "2026-12-09")
            partial_repeat = run(partial)
            self.assertEqual(partial_repeat["records"]["attachment:example-gap"],
                             partial["records"]["attachment:example-gap"])
            self.assertEqual(partial_repeat["review_targets"], [])
            manifest["checked_on"] = "2026-12-08"
            (scratch / "input.json").write_text(json.dumps(manifest))
            stale = subprocess.run([*command, "--baseline", str(scratch / "previous.json")],
                                   capture_output=True, text=True)
            self.assertEqual(stale.returncode, 2)
            self.assertIn("before the baseline report date", stale.stderr)
            manifest["checked_on"] = "2026-12-09"
            manifest["records"] = full_records
            repeat = run(second)
            self.assertEqual(repeat["snapshot"], second["snapshot"])
            self.assertTrue(all(r["status"] == "unchanged" for r in repeat["records"].values()))
            self.assertEqual(repeat["review_targets"], [])
            self.assertEqual(run(repeat), repeat)
            manifest["records"]["attachment:goals"]["url"] = URL.split("?")[0] + "?AID=632711&MID=33620&S=36031143"
            self.assertEqual(run(second), repeat)
            manifest["records"]["attachment:duplicate"] = manifest["records"]["attachment:goals"]
            (scratch / "input.json").write_text(json.dumps(manifest))
            duplicate = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(duplicate.returncode, 2)
            self.assertIn("Attachment 632711 appears as both", duplicate.stderr)
            del manifest["records"]["attachment:duplicate"]
            manifest["records"]["attachment:goals"]["url"] = URL + "&AID=632711"
            goals_observation = manifest["records"]["attachment:goals"]
            operations = next(PACKET.glob("Operations Board Report*.pdf"))
            goals_observation["file"] = str(operations)
            mismatch = run(second)
            self.assertEqual(mismatch["records"]["attachment:goals"]["status"], "needs review")
            self.assertIn("632263", mismatch["records"]["attachment:goals"]["reason"])
            self.assertIn("632711", mismatch["records"]["attachment:goals"]["reason"])
            self.assertEqual(mismatch["snapshot"], second["snapshot"])
            self.assertEqual(mismatch["review_targets"], [])
            goals_observation["file"] = str(attachment)
            self.assertEqual(run(second)["records"]["attachment:goals"]["status"], "unchanged")
            goals_observation["file"] = "attachment.pdf"

            manifest["records"]["minutes"]["file"] = "challenge.html"
            blocked = run(second)
            self.assertEqual(blocked["records"]["minutes"]["status"], "blocked")
            self.assertEqual(blocked["snapshot"], second["snapshot"])
            self.assertEqual(blocked["review_targets"], [])
            rendered = subprocess.check_output(
                [*command, "--baseline", str(scratch / "previous.json"), "--format", "markdown"],
                text=True,
            )
            self.assertIn("**minutes · blocked**", rendered)
            self.assertIn("Keep the previously reviewed copy.", rendered)
            self.assertIn("No page updates proposed", rendered)

            manifest["records"]["minutes"]["file"] = "agenda.pdf"
            wrong = run(second)
            self.assertEqual(wrong["records"]["minutes"]["status"], "needs review")
            self.assertEqual(wrong["snapshot"], second["snapshot"])
            manifest["records"]["minutes"]["file"] = "not-in-the-drop-folder.pdf"
            absent_input = run(second)
            self.assertEqual(absent_input["records"]["minutes"]["status"], "needs review")
            self.assertEqual(absent_input["records"]["agenda"]["status"], "unchanged")
            self.assertEqual(absent_input["snapshot"], second["snapshot"])

            manifest["records"]["minutes"]["file"] = "minutes.pdf"
            manifest["records"]["attachment:goals"]["url"] = URL + "&AID=632712"
            relinked = run(second)
            self.assertEqual(relinked["records"]["attachment:goals"]["status"], "unchanged")
            self.assertEqual(relinked["records"]["attachment:goals"]["previous_url"], URL + "&AID=632711")
            self.assertTrue(relinked["review_targets"])
            self.assertIn("current and previous source links", relinked["review_targets"][0]["when"])
            self.assertFalse(any("public-goal-register" in target["target"]
                                 for target in relinked["review_targets"]))
            manifest["records"]["attachment:goals"]["url"] = URL + "&AID=632711"
            with (scratch / "agenda.pdf").open("ab") as file:
                file.write(b"\n% Fictional revision for fingerprint test\n")
            revised = run(second)
            self.assertEqual(revised["records"]["agenda"]["status"], "revised")
            self.assertEqual(revised["records"]["minutes"]["status"], "unchanged")
            self.assertTrue(revised["review_targets"])
