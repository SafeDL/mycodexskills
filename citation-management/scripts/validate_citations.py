"""Validate a BibTeX bibliography locally and optionally screen Crossref metadata."""

import argparse
import json
import re
from collections import defaultdict
from datetime import date
from pathlib import Path

import requests
from bibliography import normalize_doi, read_entries
from doi_metadata import compare_fields, lookup, plain

REQUIRED = {
    "article": ("author", "title", "journal", "year"),
    "book": ("title", "publisher", "year"),
    "inproceedings": ("author", "title", "booktitle", "year"),
    "incollection": ("author", "title", "booktitle", "publisher", "year"),
    "phdthesis": ("author", "title", "school", "year"),
    "mastersthesis": ("author", "title", "school", "year"),
    "techreport": ("author", "title", "institution", "year"),
    "misc": ("title", "year"),
}
RECOMMENDED = {
    "article": ("volume", "pages", "doi"),
    "book": ("isbn",),
    "inproceedings": ("pages",),
}


def local_checks(kind, fields):
    for field in REQUIRED.get(kind, ()):
        if not fields.get(field):
            yield "high", "missing_required_field", field, "missing required field"
    if kind == "book" and not (fields.get("author") or fields.get("editor")):
        yield "high", "missing_required_field", "author", "missing author or editor"
    for field in RECOMMENDED.get(kind, ()):
        if field == "pages" and fields.get("eid"):
            continue
        if not fields.get(field):
            yield "medium", "missing_recommended_field", field, "check availability"
    year = fields.get("year")
    if year:
        if not re.fullmatch(r"[0-9]{4}", year):
            yield "high", "invalid_year", "year", "expected four digits"
        elif int(year) < 1600 or int(year) > date.today().year + 1:
            yield "medium", "suspicious_year", "year", "check publication date"
    if fields.get("doi") and not re.fullmatch(r"10\.[0-9]{4,}/\S+", fields["doi"]):
        yield "medium", "invalid_doi_format", "doi", "check DOI syntax"
    if re.search(r"\d-\d", fields.get("pages", "")):
        yield "low", "page_range_format", "pages", "use -- for page ranges"
    if re.search(r"(?<!\\)[;&]", fields.get("author", "")):
        yield "medium", "author_separator", "author", "check author separators"


def duplicates(entries):
    for field, code in (
        ("key", "duplicate_key"),
        ("doi", "duplicate_doi"),
        ("title", "similar_title"),
    ):
        groups = defaultdict(list)
        for entry in entries:
            value = entry["key"] if field == "key" else entry["fields"].get(field, "")
            if field == "title":
                value = plain(value)
            elif field == "doi":
                value = normalize_doi(value).casefold()
            if value:
                groups[value].append(entry["key"])
        for value, keys in groups.items():
            if len(keys) > 1:
                yield {
                    "type": code,
                    "entries": keys,
                    "value": value,
                    "severity": "medium" if field == "title" else "high",
                    "message": f"Repeated {field} in {', '.join(keys)}",
                }


def validate_file(path, check_dois=False, session=None):
    entries = read_entries(path)
    errors, warnings, checks = [], [], []
    cache = {}
    invalid = 0
    for entry in entries:
        key, fields = entry["key"], entry["fields"].copy()
        doi = normalize_doi(fields.get("doi", ""))
        if doi:
            fields["doi"] = doi
        issues = list(local_checks(entry["type"], fields))
        invalid += any(level == "high" for level, *_ in issues)
        for severity, code, field, description in issues:
            target = errors if severity == "high" else warnings
            target.append(
                {
                    "entry": key,
                    "type": code,
                    "field": field,
                    "value": fields.get(field),
                    "severity": severity,
                    "message": f"{key} ({field}): {description}",
                }
            )
        if not check_dois:
            continue
        if not doi or any(code == "invalid_doi_format" for _, code, *_ in issues):
            checks.append(
                {
                    "entry": key,
                    "doi": doi,
                    "status": "unresolved",
                    "reason": "Missing DOI" if not doi else "Invalid DOI syntax",
                }
            )
            continue
        normalized = doi.casefold()
        if normalized not in cache:
            cache[normalized] = lookup(doi, session or requests)
        result = {"entry": key, "doi": doi, **cache[normalized]}
        if result["status"] == "retrieved":
            changes = compare_fields(fields, result["metadata"])
            result["differences"] = changes
            result["status"] = "review" if changes else "consistent_on_available_fields"
        checks.append(result)
    return {
        "filepath": str(path),
        "total_entries": len(entries),
        "valid_entries": len(entries) - invalid,
        "errors": errors,
        "warnings": warnings,
        "duplicates": list(duplicates(entries)),
        "doi_checks": checks,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument(
        "--check-dois",
        action="store_true",
        help="Compare published DOI metadata via Crossref",
    )
    parser.add_argument(
        "--report", type=Path, help="Write a JSON report to a separate file"
    )
    parser.add_argument("--verbose", action="store_true", help="Show local warnings")
    args = parser.parse_args()
    if args.report and args.file.resolve() == args.report.resolve():
        parser.error("Choose a report path different from the bibliography")
    try:
        with requests.Session() as session:
            report = validate_file(args.file, args.check_dois, session)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(
        f"{report['total_entries']} entries, {len(report['errors'])} field errors, "
        f"{len(report['warnings'])} warnings, {len(report['duplicates'])} duplicate groups"
    )
    for issue in report["errors"] + report["duplicates"]:
        print(issue["message"])
    if args.verbose:
        for issue in report["warnings"]:
            print(issue["message"])
    for check in report["doi_checks"]:
        print(
            check["entry"],
            check["status"],
            check.get("reason", ""),
            check.get("source", ""),
        )
        for diff in check.get("differences", []):
            print(
                f"  {diff['field']}: {diff['current']!r} / Crossref {diff['source_value']!r}"
            )
    if args.report:
        args.report.write_text(
            json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
    if report["errors"] or any(d["severity"] == "high" for d in report["duplicates"]):
        return 1
    if any(d["status"] in {"review", "unresolved"} for d in report["doi_checks"]):
        return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
