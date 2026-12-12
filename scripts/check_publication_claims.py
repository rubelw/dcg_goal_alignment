"""Check and optionally fix known public wording patterns."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
QUESTIONS = "docs/dcg-board-questions.md"
BRIEF = "dcg-current/upcoming-agendas/2026-december/workshop-brief.md"
BONDS = "dcg-current/bond-oversight.md"


def corrected(path, text):
    if path == QUESTIONS:
        text = re.sub(
            r"^\*\*[^*\n]+ \(automatic voice match\)\*\*(?= ·|$)",
            "**Speaker unverified**",
            text,
            flags=re.MULTILINE | re.IGNORECASE,
        )
        return text.replace(
            "Verified labels come from the saved speaker review.",
            "Speaker labels show how a name was checked.",
        )
    if path == BRIEF:
        return text.replace(
            "Iowa lists three DCG special education findings",
            "Iowa’s December 10, 2026 report lists three DCG special education findings",
        )
    return text.replace(
        "A missing zero in a principal reduction would reproduce the FY21 state balance exactly. ",
        "",
    ).replace(
        "That is consistent with the state entry being brought back to the scheduled balance in FY22. "
        "The arithmetic does not establish a data-entry error, a corrected filing or an extra payment.",
        "The balances match again in FY22. The records reviewed leave the cause of the FY21 difference unverified.",
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fix", action="store_true", help="Apply the known wording fixes.")
    args = parser.parse_args()
    failures = []
    for path in (QUESTIONS, BRIEF, BONDS):
        file = ROOT / path
        original = file.read_text(encoding="utf-8")
        revised = corrected(path, original)
        if revised != original:
            if args.fix:
                file.write_text(revised, encoding="utf-8")
                print(f"Updated {path}")
            else:
                failures.append(path)
    if failures:
        print("Run python3 scripts/check_publication_claims.py --fix and review the diff.")
        for path in failures:
            print(path)
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
