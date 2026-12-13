#!/usr/bin/env python3
"""Run read-only checks on saved DCG documents and optional draft replacements."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
SUITE = ROOT / "analysis/guides/dcg-document-checks.json"
REQUIREMENTS = ROOT / "analysis/guides/dcg-manual-requirements.json"
MANUAL_INVENTORY = Path("policies/verified/official-manual-inventory.md")


def load_suite(include_requirements=False):
    suite = json.loads(SUITE.read_text(encoding="utf-8"))
    if include_requirements:
        extra = json.loads(REQUIREMENTS.read_text(encoding="utf-8"))
        if suite["documents"].keys() & extra["documents"].keys():
            raise ValueError("Document IDs must be unique across the suites.")
        suite["documents"].update(extra["documents"])
        suite["checks"].extend(extra["checks"])
    return suite


def run_catalog(suite, root=ROOT):
    """Check every inventory entry and distinguish coverage from source checks."""
    inventory = (root / MANUAL_INVENTORY).read_text(encoding="utf-8")
    entries = []
    for line in inventory.splitlines():
        if not line.startswith("| ["):
            continue
        label = line.split("](", 1)[0][3:].split(" · ", 1)[0]
        link = re.search(r"\[([^\]]+)\]\(([^):]+\.md)\)", line)
        path = MANUAL_INVENTORY.parent / link[2] if link else None
        entries.append((label, path, bool(link and link[1] == "PDF saved")))
    if not entries or len({label for label, _, _ in entries}) != len(entries):
        raise ValueError("Expected unique policy identifiers in the official manual inventory.")
    substantive = {row["document"] for row in suite["checks"] if not row.get("blocked")}
    covered = {Path(suite["documents"][key]["authority"].split("#", 1)[0]) for key in substantive}
    results = []
    for label, path, needs_pdf in entries:
        if not path or not (root / path).is_file():
            results.append(("manual", label, "BLOCKED", "Saved official revision needed."))
            continue
        raw = (root / path).read_text(encoding="utf-8")
        if not re.search(r"(?m)^\*\*Status:(?:\*\* ADOPTED| ADOPTED\*\*)[ \t]*$", raw):
            results.append(("manual", label, "BLOCKED", "Adopted status needs verification."))
        elif not raw.splitlines()[0].startswith("# ") or "simbli.eboardsolutions.com/Policy/" not in raw:
            results.append(("manual", label, "FAIL", "Title or official revision link is missing."))
        elif needs_pdf and not (root / path.parent / "pdf" / path.with_suffix(".pdf").name).is_file():
            results.append(("manual", label, "BLOCKED", "Referenced inline PDF is missing."))
        else:
            results.append(("manual", label, "PASS", "Saved adopted revision and required attachments located."))
        if path not in covered:
            results.append(("coverage", label, "BLOCKED", "A source-backed rule or procedure test is still needed."))
    for key, source in suite["documents"].items():
        if not key.endswith("-handbook"):
            continue
        if not (root / source["path"]).is_file():
            results.append(("handbook", key, "BLOCKED", "Saved handbook copy needed."))
        else:
            results.append(("handbook", key, "PASS", "Saved handbook copy located. Edition and duties have separate checks."))
        if key not in substantive:
            results.append(("coverage", key, "BLOCKED", "Verify the edition and add a rule or procedure test."))
    for check_id, status, reason in run_suite(suite, {}, root=root):
        results.append(("procedure", check_id, status, reason))
    return results


def git(*args, git_root=None):
    return subprocess.check_output(["git", "-C", str(git_root or ROOT), *args], stderr=subprocess.PIPE)


def review_changes(suite, changed, before, after, candidate_label, git_root=None):
    documents = {key: row["path"] for key, row in suite["documents"].items()}
    affected = {key for key, path in documents.items() if path in changed}
    uncovered = sorted(path for path in changed - set(documents.values()) if
                       path.startswith("policies/") or
                       ("handbook" in Path(path).name.lower() and Path(path).suffix.lower() in {".pdf", ".md", ".txt"}))
    scoped = {**suite, "checks": [row for row in suite["checks"] if row["document"] in affected]}
    blocked = bool(uncovered)
    for path in uncovered:
        print(f"BLOCKED unmapped source — {path}")
    if not scoped["checks"]:
        print("No suite checks matched changed documents.")
        return int(blocked)
    by_ref = []
    with TemporaryDirectory(prefix="dcg-document-suite-") as directory:
        for label, prefix in (("base", before), (candidate_label, after)):
            checkout = Path(directory) / label
            for key in affected:
                path = documents[key]
                target = checkout / path
                try:
                    contents = git("show", f"{prefix}:{path}", git_root=git_root)
                except subprocess.CalledProcessError:
                    continue
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(contents)
            by_ref.append(run_suite(scoped, {}, root=checkout))
    for (_, previous, _), (check_id, status, reason) in zip(*by_ref):
        print(f"{check_id}: {previous} → {status} — {reason}")
        blocked |= status != "PASS"
    return int(blocked)


def changed_paths(*revisions, git_root=None):
    output = git("diff", "--name-only", "--no-renames", "-z", *revisions, "--", git_root=git_root)
    return set(output.decode().split("\0")) - {""}


def review_commits(suite, base, candidate):
    base, candidate = (git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").decode().strip()
                       for ref in (base, candidate))
    return review_changes(suite, changed_paths(base, candidate), base, candidate, "candidate")


def source_text(path, pages=None, layout=False):
    if path.suffix.lower() == ".pdf":
        command = ["pdftotext"]
        if layout:
            command.append("-layout")
        if pages:
            command.extend(["-f", str(pages[0]), "-l", str(pages[-1])])
        command.extend([str(path), "-"])
        result = subprocess.run(command, check=True, capture_output=True, text=True)
        text = result.stdout
    else:
        text = path.read_text(encoding="utf-8")
        if "## Text displayed by Simbli" in text:
            text = text.split("## Text displayed by Simbli", 1)[1]
            text = re.split(r"(?m)^\| (?:I\.|C\.F\.R|U\.S\.C)|^### Cross References", text, maxsplit=1)[0]
    text = unicodedata.normalize("NFKC", text).replace("’", "'")
    return " ".join(text.replace("\\$", "$").replace("\u200b", "").replace("\u00ad", "").split())


def run_suite(suite, replacements, root=ROOT):
    documents = suite["documents"]
    unknown = replacements.keys() - documents.keys()
    if unknown:
        raise ValueError(f"Unknown document IDs: {', '.join(sorted(unknown))}")
    if not suite["checks"] or len({row["id"] for row in suite["checks"]}) != len(suite["checks"]):
        raise ValueError("Check IDs must be nonempty and unique.")
    results = []
    for row in suite["checks"]:
        document_id = row["document"]
        source = documents[document_id]
        path = replacements.get(document_id, root / source["path"])
        if row.get("blocked"):
            results.append((row["id"], "BLOCKED", row["blocked"]))
            continue
        # Draft pages may move. Search the full replacement and keep the baseline page citation.
        pages = None if document_id in replacements else row.get("pages")
        try:
            text = source_text(path, pages, layout=bool(row.get("clauses")))
        except (OSError, UnicodeError, subprocess.CalledProcessError):
            results.append((row["id"], "BLOCKED", f'Readable evidence needed for {document_id}.'))
            continue
        if not text:
            results.append((row["id"], "BLOCKED", f'Text extraction needed for {document_id}.'))
            continue
        missing = [pattern for pattern in row.get("required", []) if not re.search(pattern, text, re.I)]
        present = [pattern for pattern in row.get("forbidden", []) if re.search(pattern, text, re.I)]
        clauses = row.get("clauses", [])
        missing.extend(clause for clause in clauses if clause.casefold() not in text.casefold())
        if missing or present:
            detail = f' Changed or missing: {" | ".join(missing)}.' if missing else ""
            if present:
                detail += f' Conflicting patterns: {", ".join(present)}.'
            results.append((row["id"], "FAIL", row["expectation"] + detail))
        else:
            detail = f" {len(clauses)} saved clauses matched." if clauses else ""
            results.append((row["id"], "PASS", row["expectation"] + detail))
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replace", action="append", default=[], metavar="DOCUMENT_ID=PATH",
                        help="Use clean proposed text or a clean PDF as the candidate for a document.")
    parser.add_argument("--against", metavar="BASE_COMMIT", help="Review committed changes against this baseline.")
    parser.add_argument("--staged", action="store_true", help="Review the Git index against HEAD before committing.")
    parser.add_argument("--full", action="store_true", help="Check the official manual inventory, handbook catalog and procedure suite.")
    parser.add_argument("--candidate", default="HEAD", metavar="COMMIT", help="Commit to review in Git comparison mode.")
    parser.add_argument("--git-root", type=Path, default=ROOT, help="Git checkout supplying the index for --staged.")
    args = parser.parse_args()
    if args.git_root != ROOT and not args.staged:
        parser.error("--git-root requires --staged")
    try:
        suite = load_suite(include_requirements=bool(args.full or args.against or args.staged or args.replace))
        if sum(bool(value) for value in (args.against, args.staged, args.replace, args.full)) > 1:
            raise ValueError("Choose one of --against, --staged, --replace or --full.")
        if args.full:
            results = run_catalog(suite)
            totals = {}
            for group, label, status, reason in results:
                print(f"{status} {group}/{label} — {reason}")
                totals.setdefault(group, Counter())[status] += 1
            for group, counts in totals.items():
                summary = " · ".join(f"{counts[status]} {status.lower()}" for status in ("PASS", "FAIL", "BLOCKED"))
                print(f"{group}: {summary}")
            return int(any(status != "PASS" for _, _, status, _ in results))
        if args.staged:
            changed = changed_paths("--cached", git_root=args.git_root)
            return review_changes(suite, changed, "HEAD", "", "staged", git_root=args.git_root)
        if args.against:
            return review_commits(suite, args.against, args.candidate)
        replacements = {}
        for replacement in args.replace:
            document, separator, filename = replacement.partition("=")
            if not separator or not filename or document in replacements:
                raise ValueError("Each replacement must have a unique DOCUMENT_ID=PATH.")
            path = Path(filename).resolve()
            if not path.is_file() or path.suffix.lower() not in {".pdf", ".md", ".txt"}:
                raise ValueError(f"Replacement for {document} must be a readable PDF, Markdown or text file.")
            replacements[document] = path
        results = run_suite(suite, replacements)
    except (KeyError, OSError, TypeError, ValueError, re.error, subprocess.CalledProcessError) as error:
        parser.exit(2, f"Invalid suite input: {error}\n")
    print("Candidate replacements: " + ", ".join(sorted(replacements)) if replacements else "Saved current records")
    for row, (check_id, status, reason) in zip(suite["checks"], results):
        document = row["document"]
        source = suite["documents"][document]
        pages = row.get("pages", [])
        location = f' pp. {pages[0]}–{pages[-1]}' if len(pages) > 1 else f' p. {pages[0]}' if pages else ""
        evidence = f"{source['path']}{location}"
        if document in replacements:
            evidence = f"candidate for {document}; current source {evidence}"
        print(f"{status} {check_id} — {reason}\n  {evidence}")
    counts = Counter(status for _, status, _ in results)
    print(" · ".join(f"{counts[status]} {status.lower()}" for status in ("PASS", "FAIL", "BLOCKED")))
    return int(any(status != "PASS" for _, status, _ in results))


if __name__ == "__main__":
    raise SystemExit(main())
