#!/usr/bin/env python3
"""Compare saved Simbli records and print a review-only JSON report."""

import argparse
from datetime import date
import hashlib
from html import unescape
import json
from pathlib import Path
import re
import sys
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".agents/skills/dcg-simbli-sync/scripts"))
from local_records import MEETING_ID, TYPE_PATTERNS, inventory, matches_date, read_header


SIMBLI_ATTACHMENT_FILENAME = re.compile(r"_(\d+)l3[a-z0-9]{12,}\.pdf$", re.I)


def source_query(url, meeting_id):
    source = urlsplit(url)
    query = parse_qs(source.query, keep_blank_values=True)
    if (source.scheme != "https" or source.netloc != "simbli.eboardsolutions.com"
            or query.get("S") != ["36031143"] or query.get("MID") != [meeting_id]):
        raise ValueError("Expected an official DCG Simbli URL for the selected meeting ID")
    return query


def inspect_record(key, observation, folder, meeting, candidates, attachment_id):
    state = observation.get("state", "available")
    if state in {"missing", "blocked"}:
        if "file" in observation:
            raise ValueError(f"{key} has both a file and a {state} status")
        return {"status": state}
    if state != "available":
        raise ValueError(f"Unknown observation state: {state}")

    path = folder / observation["file"]
    try:
        with path.open("rb") as file:
            prefix = file.read(4096)
            file.seek(0)
            digest = hashlib.file_digest(file, "sha256").hexdigest()
    except OSError:
        return {"status": "needs review", "reason": "Could not open the declared local input file"}
    if re.search(rb"incapsula|imperva|access denied|verify you are human", prefix, re.I) and not prefix.startswith(b"%PDF-"):
        return {"status": "blocked", "reason": "Saved response contains an access challenge"}
    if path.suffix.lower() != ".pdf" or not prefix.startswith(b"%PDF-"):
        return {"status": "needs review", "reason": "Expected a readable public PDF"}
    filename_id = SIMBLI_ATTACHMENT_FILENAME.search(path.name)
    if attachment_id and filename_id and filename_id[1] != attachment_id:
        return {"status": "needs review", "reason":
                f"The saved filename contains attachment ID {filename_id[1]}; the official link gives {attachment_id}"}
    header = read_header(path)
    if not header.strip():
        return {"status": "needs review", "reason": "Could not read first-page text"}
    if key in {"agenda", "minutes"}:
        # An attachment may cite a different meeting, but an agenda or minutes
        # with competing IDs needs a person to identify the actual session.
        embedded_ids = set(MEETING_ID.findall(unescape(path.name + "\n" + header)))
        if embedded_ids and embedded_ids != {meeting["id"]}:
            return {"status": "needs review", "reason": "The file contains a different or conflicting Simbli meeting ID"}
        day = date.fromisoformat(meeting["date"])
        heading = "\n".join(line.strip() for line in header.splitlines() if line.strip())
        role = r"^MEETING MINUTES$" if key == "minutes" else r"^AGENDA$"
        if (not matches_date(heading, day)
                or not re.search(TYPE_PATTERNS[meeting["type"]], heading, re.I)
                or not re.search(role, heading, re.I | re.M)):
            return {"status": "needs review", "reason": "First page does not match the declared date, type, and record role"}
    return {"sha256": digest, "saved_matches": candidates.get(digest, [])}


def review_pages(root, meeting, material_changes):
    day = meeting["date"]
    portal = root / "docs/board-portal"
    pages = [
        path.relative_to(root).as_posix() for path in sorted(portal.glob(f"{day}*.html"))
        if re.search(rf"[?&](?:amp;)?MID={meeting['id']}\b", path.read_text())
    ]
    portal_check = "Match the meeting ID and check the current and previous source links."
    dated_check = "Check citations and retain the existing findings."
    if material_changes:
        portal_check = "Check agenda proposals and staff report links. Retain any recorded Board decisions."
        dated_check = "Separate proposals from staff reports. Leave new Board action unverified without a decision record."
    if "minutes" in material_changes:
        portal_check = "Check the exact motion, vote, and minutes page before updating the decision index."
        dated_check = "Cite the motion and vote. Record later approval of the minutes separately."
    targets = [
        {"target": ", ".join(pages) or "Matching Board portal page", "when": portal_check},
        {"target": "docs/board-portal/simbli-agendas.html", "when": "Check the existing row for the meeting ID."},
        {"target": "dcg-current/public-evidence.md", "when": "Review source links and earlier versions."},
        {"target": "Matching dated record review and monthly log", "when": dated_check},
    ]
    for path in sorted((root / "dcg-current/agenda-history").glob(f"*/{day}-record-check.md")):
        if re.search(rf"[?&]MID={meeting['id']}\b", path.read_text()):
            targets[3]["target"] = f"{path.relative_to(root).as_posix()} and monthly log"
            break
    if "minutes" in material_changes:
        targets.append({
            "target": "Published policy manual, workflow register, duties, and scenario tests",
            "when": "Match final policy votes to posted adopted text. Reconcile affected workflows and replay their checks. Keep unpublished versions and rollout gaps visible.",
        })
    if material_changes:
        targets.append({"target": "dcg-current/README.md#public-goal-register and docs/dcg-case-study.md",
                        "when": "Review only if the evidence changes a goal route or public finding."})
    return targets


def review(root, manifest_path, baseline_path):
    manifest = json.loads(manifest_path.read_text())
    meeting = manifest["meeting"]
    meeting_id = meeting.get("id")
    if not isinstance(meeting_id, str) or not re.fullmatch(r"[1-9][0-9]*", meeting_id):
        raise ValueError("Wait for the official Simbli meeting ID before running this comparison")
    if meeting.get("type") not in TYPE_PATTERNS:
        raise ValueError("Use a specific meeting type")
    day = date.fromisoformat(meeting["date"])
    checked_on = date.fromisoformat(manifest["checked_on"]).isoformat() if "checked_on" in manifest else None
    if baseline_path:
        baseline = json.loads(baseline_path.read_text())
        if baseline["meeting"] != meeting:
            raise ValueError("Baseline report belongs to a different meeting")
        if checked_on and baseline.get("checked_on") and checked_on < baseline["checked_on"]:
            raise ValueError("This check date is before the baseline report date")
        previous = baseline["snapshot"]
        earlier_records = baseline["records"]
    else:
        previous = {}
        earlier_records = {}
    snapshot = dict(previous)
    local = []
    by_hash = {}
    for kind, digest, path in inventory(root, day, meeting["type"], meeting["id"]):
        local.append({"candidate": kind, "sha256": digest, "path": path.as_posix()})
        by_hash.setdefault(digest, []).append(path.as_posix())

    records = {}
    observations = manifest["records"]
    keys = observations.keys() | earlier_records.keys() | previous.keys()
    if not {"agenda", "minutes"} <= keys:
        raise ValueError("Provide a current or earlier observation for both agenda and minutes")
    attachment_ids = {}
    for key in sorted(keys):
        if key not in {"agenda", "minutes"} and not re.fullmatch(r"attachment:[a-z0-9-]+", key):
            raise ValueError(f"Unsupported record key: {key}")
        prior = previous.get(key)
        earlier = earlier_records.get(key) or prior
        observation = observations.get(key, earlier)
        url = observation["url"]
        query = source_query(url, meeting["id"])
        attachment_id = None
        if key.startswith("attachment:"):
            ids = query.get("AID", [])
            if len(ids) != 1 or not re.fullmatch(r"[1-9][0-9]*", ids[0]):
                raise ValueError(f"{key} requires one official attachment ID")
            attachment_id = ids[0]
            if attachment_id in attachment_ids:
                raise ValueError(f"Attachment {attachment_id} appears as both {attachment_ids[attachment_id]} and {key}")
            attachment_ids[attachment_id] = key
        if key not in observations:
            carried = {"url": earlier["url"], "status": "not checked"}
            if "checked_on" in earlier:
                carried["checked_on"] = earlier["checked_on"]
            last_status = earlier.get("last_status", earlier.get("status"))
            if last_status in {"missing", "blocked", "needs review"}:
                carried["last_status"] = last_status
                if "reason" in earlier:
                    carried["reason"] = earlier["reason"]
            if prior:
                carried["retained_sha256"] = prior["sha256"]
            records[key] = carried
            continue
        details = inspect_record(key, observation, manifest_path.parent, meeting, by_hash, attachment_id)
        if "sha256" in details:
            digest = details["sha256"]
            status = "new" if prior is None else "unchanged" if digest == prior["sha256"] else "revised"
            details["status"] = status
            if prior:
                previous_url = prior["url"]
                if (urlsplit(url)._replace(query="") == urlsplit(previous_url)._replace(query="")
                        and query == source_query(previous_url, meeting["id"])):
                    url = previous_url
                else:
                    details["previous_url"] = previous_url
            snapshot[key] = {"sha256": digest, "url": url}
        elif prior:
            details["retained_sha256"] = prior["sha256"]
        records[key] = {"url": url, **details}
        if checked_on:
            records[key]["checked_on"] = checked_on
        if "file" in observation:
            records[key]["input_file"] = observation["file"]
    material_changes = {key for key, record in records.items() if record["status"] in {"new", "revised"}}
    changed = material_changes or any("previous_url" in record for record in records.values())
    return {"meeting": meeting, "checked_on": checked_on, "local_candidates": local, "records": records, "snapshot": snapshot,
            "review_targets": review_pages(root, meeting, material_changes) if changed else []}


def markdown_report(report):
    meeting = report["meeting"]
    lines = [
        f"# Simbli record review · {meeting['date']}",
        "",
        f"Meeting {meeting['id']} · {meeting['type']}",
        "",
        "Review only. Confirm Board action in the minutes before updating a decision.",
        "",
        "## Records",
        "",
    ]
    for key, record in report["records"].items():
        lines.append(f"- **{key} · {record['status']}** [Official record]({record['url']})")
        if "checked_on" in record:
            lines.append(f"  - Last checked {record['checked_on']}.")
        if "last_status" in record:
            lines.append(f"  - Last observation: {record['last_status']}. Keep this item open.")
        if "reason" in record:
            lines.append(f"  - {record['reason']}")
        if "previous_url" in record:
            lines.append(f"  - Source link changed. [Previous link]({record['previous_url']})")
        if "retained_sha256" in record:
            lines.append("  - Keep the previously reviewed copy.")
        if record.get("saved_matches"):
            lines.append(f"  - Matching saved copies: {len(record['saved_matches'])}. See the JSON report for paths.")
        if record["status"] in {"blocked", "missing"}:
            lines.append("  - Check again when the public record is available.")
    lines.extend(["", "## Pages to review", ""])
    if report["review_targets"]:
        lines.extend(f"- **{item['target']}** {item['when']}" for item in report["review_targets"])
    else:
        lines.append("No page updates proposed from this run.")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--baseline", type=Path, help="JSON report representing the previous review")
    parser.add_argument("--root", type=Path, default=ROOT, help="Checkout or scratch directory to inventory")
    parser.add_argument("--format", choices=("json", "markdown"), default="json",
                        help="Use JSON for the next baseline or Markdown for a reviewer")
    args = parser.parse_args()
    try:
        result = review(args.root.resolve(), args.manifest, args.baseline)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"Review input error: {error}\n")
    if args.format == "markdown":
        print(markdown_report(result))
    else:
        print(json.dumps(result, indent=2, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
