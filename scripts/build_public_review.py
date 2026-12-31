"""Build a curated review bundle without copying the working source archive."""
from pathlib import Path
import argparse
import json
import posixpath
import re
from urllib.parse import unquote, urlsplit

from update_follow_up_views import OWNER_VIEW, TRACKER, render_owner_view

ROOT = Path(__file__).resolve().parents[1]
LOCAL_WORKING_FILES = {
    "analysis/guides/dcg-case-study-book.md",
    "analysis/research/2026-12-12-weekly-workload-evidence-audit.md",
    "analysis/research/dcg-process-catalog-coverage-audit.md",
    "dcg-current/agenda-history/2026-december/2026-12-14-minutes-reconciliation-checklist.md",
    "dcg-current/upcoming-agendas/2027-january/2027-01-25-superintendent-review-brief.md",
}
OMIT = {
    "analysis/guides/codex-goal-alignment-guide.md",
    "analysis/guides/document-change-tests-proposal.md",
}

PRIVATE_PATH = re.compile(
    r"/Users/|/private/tmp/|/var/folders/|\bfile:/|"
    r"sources/(?:external|dcg/board_meetings/archive)/|\.local-voice-analysis/",
    re.IGNORECASE,
)


# Add new Iowa downloads only after reviewing them for public distribution.
PUBLIC_PROFILE_FILES = (
    "dcg-2024.json",
    "dcg-2025.json",
    "iowa-2025.json",
    "dcg-profile-performance-detail-2024-2026.csv",
    "download-specifications.pdf",
    "naep-iowa-2024.pdf",
    "technical-guide.pdf",
    "iowa-chronic-absence-district-2023.xlsx",
    "iowa-chronic-absence-district-2024.xlsx",
    "iowa-chronic-absence-district-2025.xlsx",
    "iowa-isasp-district-2023.xlsx",
    "iowa-isasp-district-2024.xlsx",
    "iowa-isasp-district-2025.xlsx",
)


def public_profile_assets(directory):
    """Select reviewed files without scanning for local research downloads."""
    paths = [directory / name for name in PUBLIC_PROFILE_FILES]
    for path in paths:
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Expected regular Iowa profile file: {path.name}")
    return paths


def is_local_working_file(relative):
    """Exclude working papers even when building outside a Git checkout."""
    return (relative in LOCAL_WORKING_FILES
            or relative.startswith("analysis/guides/dcg-case-study-book/"))


def load_archive_sources(register):
    if not register.is_file():
        return {}
    sources = {}
    for url, item in json.loads(register.read_text())["sources"].items():
        path = item.get("path")
        if not isinstance(path, str) or not path.startswith("sources/external/"):
            continue
        try:
            parsed = urlsplit(url)
        except ValueError:
            continue
        if (parsed.scheme == "https" and parsed.hostname and parsed.username is None
                and parsed.password is None and not re.search(r"[\s<>()\\]|[\x00-\x1f\x7f]", url)):
            sources[path] = parsed
    return sources


def check_public_text(text, doc):
    if PRIVATE_PATH.search(unquote(text)) or re.search(r"[\w.+-]+@dcgschools\.com", text, re.I):
        raise ValueError(f"Private path or direct staff email in {doc.name}")


def public_archive_url(source, anchor):
    if anchor is not None:
        source = source._replace(fragment=anchor)
    return source.geturl()


def redact_archive_code_refs(text):
    return re.sub(
        r"`([^`\n]+)`",
        lambda match: "the local source archive" if PRIVATE_PATH.search(unquote(match[1])) else match[0],
        text,
    )


def slug(heading):
    return re.sub(r"[^\w\s-]", "", heading.lower()).replace(" ", "-")

def build(out):
    out.mkdir(parents=True)
    policy_dir = ROOT / "policies"
    snapshot = policy_dir / "snapshot"
    verified_manual = policy_dir / "verified" / "manual-2026-12-04"
    policy_copies = sorted(p for p in snapshot.glob("*.md") if p.name != "README.md")
    verified_copies = sorted(verified_manual.glob("*.md"))
    docs = [ROOT / "README.md", ROOT / "CONTRIBUTING.md", ROOT / "ACCESSIBILITY.md", ROOT / "sources/README.md", ROOT / "sources/iowa-law/README.md",
            *(ROOT / ".codex" / name for name in ("README.md", "PROJECT.md", "OBJECTIVES.md", "INDEX.md", "HANDOFF.md", "GOAL-CHECKLIST.md")),
            *sorted((ROOT / "analysis").rglob("*.md")),
            *sorted(p for folder in ("roles", "annual-cycle", "forms", "examples", "reference", "dcg-current")
                    for p in (ROOT / folder).rglob("*.md")),
            *sorted(p for p in policy_dir.rglob("*.md") if p not in policy_copies)]
    docs = [p for p in docs if (relative := p.relative_to(ROOT).as_posix()) not in OMIT
            and not is_local_working_file(relative)]
    simbli_skill = ROOT / ".agents/skills/dcg-simbli-sync"
    docs.extend([simbli_skill / "SKILL.md", simbli_skill / "references/november-replay.md"])
    analyze_skill = ROOT / ".agents/skills/dcg-analyze"
    docs.extend([analyze_skill / "SKILL.md", analyze_skill / "references/november-replay.md"])
    docs.append(ROOT / ".agents/skills/dcg-board-questions/SKILL.md")
    diagram_files = sorted((ROOT / "analysis/guides/diagrams").glob("*.svg"))
    assistant = ROOT / "scripts/goal_assistant.py"
    media = ROOT / "analysis/examples/media"
    simulation_files = [media / name for name in (
        "goal-helper-loop.webp", "goal-helper-simulation.mp4")]
    curriculum_dir = ROOT / "analysis/examples/curriculum-goal-mapping"
    curriculum_maps = [curriculum_dir / name for name in (
        "standards-and-requirements.csv", "high-school-science-map.csv",
        "high-school-math-map.csv", "high-school-literacy-map.csv",
        "high-school-social-studies-map.csv", "high-school-cte-welding-map.csv",
        "high-school-health-pe-map.csv", "high-school-fine-arts-map.csv",
        "high-school-world-languages-map.csv", "high-school-computer-science-map.csv",
        "high-school-english-language-map.csv", "high-school-alternate-language-map.csv",
        "high-school-essential-elements-map.csv", "high-school-cte-agriculture-map.csv",
        "high-school-cte-business-map.csv", "high-school-cte-culinary-map.csv",
        "high-school-cte-health-science-map.csv",
        "high-school-cte-information-solutions-map.csv",
        "high-school-cte-construction-woods-map.csv", "k8-essential-elements-audit.csv",
        "k8-math-source-audit.csv", "k8-science-source-audit.csv",
        "k8-literacy-source-audit.csv", "k8-social-studies-source-audit.csv",
        "21st-century-skills-source-audit.csv", "early-learning-source-audit.csv",
        "districtwide-audit-status.csv", "program-rules-source-audit.csv",
        "k8-computer-science-source-audit.csv",
        "k8-health-pe-source-audit.csv", "k8-fine-arts-source-audit.csv",
        "grades-5-8-career-cte-source-audit.csv", "k8-language-proficiency-source-audit.csv")]
    tracker_dir = ROOT / "analysis/examples/goal-tracker"
    tracker = [tracker_dir / "index.html", tracker_dir / "tracker.js"]
    assets = [ROOT / "reference/iowa-standards-for-school-leaders.pdf", ROOT / "sources/dcg/board_meetings/public_packets/2026-05-18/regular meeting/Regular Meeting agenda 20260518.pdf", *diagram_files, assistant, ROOT / "scripts/update_follow_up_views.py", *simulation_files, *curriculum_maps, *tracker]
    assets.append(ROOT / "scripts/cache_dcg_packet_ocr.py")
    assets.extend(sorted((ROOT / "sources/iowa-law").glob("*.pdf")))
    assets.extend([simbli_skill / "scripts/local_records.py", simbli_skill / "scripts/transcribe_local.py",
                   ROOT / "scripts/review_simbli_sync.py"])
    assets.extend(ROOT / "analysis/guides" / name for name in (
        "dcg-document-checks.json",
        "dcg-manual-requirements.json",
        "dcg-policy-scenarios.json",
    ))
    governance_guide = ROOT / "analysis/guides/dcg-test-driven-governance.md"
    if governance_guide in docs:
        assets.extend(governance_guide.with_name(name) for name in (
            "dcg-governance-pilot.json",
            "dcg-process-trace.json",
        ))
        assets.extend(ROOT / "scripts" / name for name in (
            "check_dcg_governance_evidence.py",
            "check_dcg_process_trace.py",
        ))
    november_packet = ROOT / "sources/dcg/board_meetings/public_packets/2026-11-23/regular meeting"
    example_records = {
        november_packet / "Regular Meeting - 11-23-2026 - Agenda.pdf",
        november_packet / "2026-2027 Superintendent Goal Areas - Dr. Scott Blum (2) (1)_632711l3gopba1re3sblvzndz4z2gl.pdf",
        november_packet / "minutes_and_transcripts/DCG-2026-11-23-Simbli-minutes.pdf",
    }
    for phase in ("packet", "minutes"):
        example = ROOT / f"scripts/simbli-review-example-{phase}.json"
        assets.append(example)
        for record in json.loads(example.read_text())["records"].values():
            if "file" in record and (example.parent / record["file"]).resolve() not in example_records:
                raise ValueError(f"Unlisted public replay input in {example.name}")
    assets.extend(sorted(example_records))
    assets.extend(sorted((ROOT / "sources/dcg/financial-audits").glob("fy*.pdf")))
    bond_sources = ROOT / "sources/dcg/bonds/2025-referendum"
    assets.extend(bond_sources / name for name in (
        "iowa-fy2020-district-debt-record.html",
        "iowa-fy2021-district-debt-record.html",
        "iowa-fy2022-district-debt-record.html",
        "iowa-fy2023-district-debt-record.html",
        "iowa-fy2024-district-debt-record.html",
        "iowa-fy2025-district-debt-record.html",
        "iowa-fy2026-district-debt-record.html",
        "series-2020-board-authorization-2020-03-05.pdf",
        "series-2020-official-statement.pdf",
        "series-2026-preliminary-official-statement.pdf",
        "series-2026-preliminary-addendum-2026-05-01.pdf",
    ))

    policy_sources = ROOT / "sources/education-policy"
    docs.extend(sorted(policy_sources.glob("*.md")))
    assets.append(policy_sources / "iasb-2027-public-policy-agenda.pdf")
    profile_dir = ROOT / "sources/iowa-school-performance"
    docs.append(profile_dir / "README.md")
    assets.extend(public_profile_assets(profile_dir))
    assets.extend([
        ROOT / "sources/iowa-draft-standards/2026-11-computer-science-ai-data-science-draft.pdf",
        ROOT / "analysis/research/iowa-draft-standards/inventory.csv",
        ROOT / "analysis/research/iowa-draft-standards/dcg-planning-crosswalk.csv",
    ])
    assets.append(ROOT / "dcg-current/upcoming-agendas/2026-december/goals-from-source.svg")
    assets.extend(sorted((ROOT / "docs/board-portal").glob("*.html")))
    assets.append(ROOT / "docs/board-portal/fictional-sandbox-archive.zip")
    assets.append(ROOT / "docs/board-portal/fictional-winter-reading.pdf")
    assets.extend(ROOT / "docs/dcg-map" / name for name in ("preview.svg", "workflow.svg"))
    included = set(docs + assets + policy_copies)
    archive_sources = load_archive_sources(ROOT / "sources/external/register.json")

    def adapt(doc, match):
        label, target = match.groups()
        file, sep, anchor = target.removeprefix("<").removesuffix(">").partition("#")
        if re.match(r"\w+:", target) or not file:
            return match[0]
        resolved = (doc.parent / unquote(file)).resolve()
        if resolved in included or any(resolved in p.parents for p in included):
            return match[0]
        relative = resolved.relative_to(ROOT).as_posix()
        if is_local_working_file(relative):
            return label
        if resolved.parent == verified_manual / "pdf" and resolved.suffix == ".pdf":
            transcription = verified_manual / (resolved.stem + ".md")
            if transcription in included:
                guide_link = posixpath.relpath(transcription, doc.parent)
                return f"[{label} (verified exhibit)]({guide_link})"
        if relative in {".agents/skills/dcg-meeting-brief/SKILL.md", "scripts/review_dcg_speakers.py"}:
            return label
        if relative in archive_sources:
            url = public_archive_url(archive_sources[relative], anchor if sep else None)
            return f"[{label}]({url})"
        if relative.startswith("sources/") or relative in OMIT or relative in {"AGENTS.md", "PUBLIC-REVIEW.md"}:
            if "/dcg_school_board_policies/" in relative:
                return f"[{label} (district policy index)](https://dcgschools.com/school-board/)"
            if relative in OMIT or relative in {"AGENTS.md", "PUBLIC-REVIEW.md"}:
                return ""
            return f"[{label} (district records index)](https://dcgschools.com/school-board/)"
        raise ValueError(f"Unresolved file reference in {doc.name}: {target}")

    for doc in docs:
        text = (render_owner_view((ROOT / TRACKER).read_text())
                if doc == ROOT / OWNER_VIEW else doc.read_text())
        if doc in verified_copies:
            if re.search(r"[\w.+-]+@dcgschools\.com", text, re.I):
                text = (text.split("## Text displayed by Simbli", 1)[0].split("[Official inline PDF", 1)[0].rstrip()
                        + "\n\nUse the official revision linked above for the transcript and any exhibits.\n")
            text = re.sub(r"(?m)^\[Official inline PDF saved locally\]\(pdf/[^)]+\)$",
                          "Open the official revision above to view the inline PDF.", text)
        if doc.name == "README.md" and doc.parent == ROOT:
            text = text.replace("# DCG school goals\n", "# DCG school goals\n\n**Community review draft.** The DCG goal-alignment project maintains this guide. It is separate from official district publications. The meetings, votes and future results are practice examples.\n", 1)
        text = re.sub(r"\[([^\[\]\n]+)\]\((<[^>\n]+>|[^)]+)\)", lambda m: adapt(doc, m), text)
        text = redact_archive_code_refs(text)
        check_public_text(text, doc)
        dest = out / doc.relative_to(ROOT)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text)
    for asset in assets:
        dest = out / asset.relative_to(ROOT)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(asset.read_bytes())

    for copy in policy_copies:
        body = copy.read_text()
        dest = out / copy.relative_to(ROOT)
        if re.search(r"[\w.+-]+@dcgschools\.com|^\*\*OCR transcript", body, re.I | re.M):
            metadata = body.split("## PDF page 1", 1)[0]
            body = (metadata + "This transcript needs review for named contact information or scanned pages. "
                    "Use the official manual linked above for the source.\n")
        dest.write_text(body)

    (out / ".gitignore").write_text((ROOT / ".gitignore").read_text())
    count = 0
    for doc in out.rglob("*.md"):
        # Extracted policy blocks contain source text, including Markdown-like characters.
        content = re.sub(r"(?ms)^~~~text\n.*?^~~~$", "", doc.read_text())
        for target in re.findall(r"\]\((<[^>\n]+>|[^)]+)\)", content):
            if re.match(r"\w+:", target):
                continue
            file, _, anchor = target.removeprefix("<").removesuffix(">").partition("#")
            resolved = (doc.parent / unquote(file)).resolve() if file else doc
            if not resolved.is_relative_to(out) or not resolved.exists():
                raise ValueError(f"Broken public link in {doc.relative_to(out)}: {target}")
            if anchor and resolved.is_file() and resolved.suffix == ".md":
                headings = re.findall(r"^#+ (.+)$", resolved.read_text(), re.M)
                if unquote(anchor) not in {slug(h) for h in headings}:
                    raise ValueError(f"Broken public section in {doc.relative_to(out)}: {target}")
            count += 1
    print(f"Public copy: {len(included)} files, {count} local links checked")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("destination", type=Path, help="New directory for the public copy")
    build(parser.parse_args().destination.resolve())
