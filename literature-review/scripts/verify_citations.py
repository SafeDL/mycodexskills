"""Look up DOI candidates found in a review draft without uploading the draft."""

import argparse
import json
import re
import sys
from pathlib import Path

import requests

CITATION_SCRIPTS = (
    Path(__file__).resolve().parents[2] / "citation-management" / "scripts"
)
sys.path.insert(0, str(CITATION_SCRIPTS))
from doi_metadata import lookup


def extract_dois(content):
    """Strip prose punctuation and unbalanced parentheses, keeping DOI suffixes intact."""
    seen = set()
    for match in re.finditer(
        r'(?<!\w)10\.[0-9]{4,}/[^\s\]<>"\x60}。；，、！？：（）【】]+', content
    ):
        doi = match.group().rstrip(".,;:。；，")
        while doi.endswith(")") and doi.count(")") > doi.count("("):
            doi = doi[:-1]
        if doi.casefold() not in seen:
            seen.add(doi.casefold())
            yield doi


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="Markdown or plain text with DOIs")
    parser.add_argument("--report", type=Path, help="Optional JSON output")
    args = parser.parse_args()
    if args.report and args.file.resolve() == args.report.resolve():
        parser.error("Choose a report path different from the manuscript")
    dois = list(extract_dois(args.file.read_text(encoding="utf-8-sig")))
    records = {}
    with requests.Session() as session:
        for doi in dois:
            result = lookup(doi, session)
            records[doi] = result
            print(
                doi,
                result["status"],
                result.get("metadata", {}).get("title", result.get("reason")),
            )
    print(
        f"{len(dois)} unique DOI candidates. Check each against the cited work and claim."
    )
    if args.report:
        args.report.write_text(
            json.dumps(records, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
    return (
        3
        if not records or any(r["status"] == "unresolved" for r in records.values())
        else 0
    )


if __name__ == "__main__":
    raise SystemExit(main())
