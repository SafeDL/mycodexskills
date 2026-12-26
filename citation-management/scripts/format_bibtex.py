"""
BibTeX Formatter and Cleaner
Format, clean, sort, and deduplicate BibTeX files.
"""

import argparse
import re
import sys
from collections import OrderedDict
from pathlib import Path

from bibliography import normalize_doi, read_entries


class BibTeXFormatter:
    """Format and clean BibTeX entries."""

    def __init__(self):
        # Standard field order for readability
        self.field_order = [
            "author",
            "editor",
            "title",
            "booktitle",
            "journal",
            "year",
            "month",
            "volume",
            "number",
            "pages",
            "publisher",
            "address",
            "edition",
            "series",
            "school",
            "institution",
            "organization",
            "howpublished",
            "doi",
            "url",
            "isbn",
            "issn",
            "note",
            "abstract",
            "keywords",
        ]

    def format_entry(self, entry: dict) -> str:
        """
        Format a single BibTeX entry.

        Args:
            entry: Entry dictionary

        Returns:
            Formatted BibTeX string
        """
        lines = [f"@{entry['type']}{{{entry['key']},"]

        # Order fields according to standard order
        ordered_fields = OrderedDict()

        # Add fields in standard order
        for field_name in self.field_order:
            if field_name in entry["fields"]:
                ordered_fields[field_name] = entry["fields"][field_name]

        # Add any remaining fields
        for field_name, field_value in entry["fields"].items():
            if field_name not in ordered_fields:
                ordered_fields[field_name] = field_value

        # Format each field
        max_field_len = max(len(f) for f in ordered_fields) if ordered_fields else 0

        for field_name, field_value in ordered_fields.items():
            # Pad field name for alignment
            padded_field = field_name.ljust(max_field_len)
            lines.append(f"  {padded_field} = {{{field_value}}},")

        # Remove trailing comma from last field
        lines[-1] = lines[-1].removesuffix(",")

        lines.append("}")

        return "\n".join(lines)

    def fix_common_issues(self, entry: dict) -> dict:
        """
        Fix common formatting issues in entry.

        Args:
            entry: Entry dictionary

        Returns:
            Fixed entry dictionary
        """
        fixed = entry.copy()
        fields = fixed["fields"].copy()

        # Fix page ranges (single hyphen to double hyphen)
        if "pages" in fields:
            pages = fields["pages"]
            # Replace single hyphen with double hyphen if it's a range
            if re.search(r"\d-\d", pages) and "--" not in pages:
                pages = re.sub(r"(\d)-(\d)", r"\1--\2", pages)
                fields["pages"] = pages

        # Remove "pp." from pages
        if "pages" in fields:
            pages = fields["pages"]
            pages = re.sub(r"^pp\.\s*", "", pages, flags=re.IGNORECASE)
            fields["pages"] = pages

        if "doi" in fields:
            fields["doi"] = normalize_doi(fields["doi"])

        fixed["fields"] = fields
        return fixed

    def deduplicate_entries(self, entries: list[dict]) -> list[dict]:
        """
        Remove duplicate entries based on DOI or citation key.

        Args:
            entries: List of entry dictionaries

        Returns:
            List of unique entries
        """
        seen_dois = set()
        seen_keys = {}
        unique_entries = []

        for entry in entries:
            doi = normalize_doi(entry["fields"].get("doi", "")).casefold()
            key = entry["key"]

            if key in seen_keys and seen_keys[key] != entry:
                raise ValueError(
                    f"Conflicting records share key {key!r}. Resolve them before deduplication."
                )
            if key in seen_keys or (doi and doi in seen_dois):
                print(
                    f"Skipping duplicate key {key} or DOI {doi}. Check manuscript citations.",
                    file=sys.stderr,
                )
                continue
            if doi:
                seen_dois.add(doi)
            seen_keys[key] = entry
            unique_entries.append(entry)

        return unique_entries

    def sort_entries(
        self, entries: list[dict], sort_by: str = "key", descending: bool = False
    ) -> list[dict]:
        """
        Sort entries by specified field.

        Args:
            entries: List of entry dictionaries
            sort_by: Field to sort by ('key', 'year', 'author', 'title')
            descending: Sort in descending order

        Returns:
            Sorted list of entries
        """

        def get_sort_key(entry: dict) -> str:
            if sort_by == "key":
                return entry["key"].lower()
            elif sort_by == "year":
                year = entry["fields"].get("year", "9999")
                return year
            elif sort_by == "author":
                author = entry["fields"].get("author", "ZZZ")
                # Get last name of first author
                if "," in author:
                    return author.split(",")[0].lower()
                else:
                    return author.split()[0].lower() if author else "zzz"
            elif sort_by == "title":
                return entry["fields"].get("title", "").lower()
            else:
                return entry["key"].lower()

        return sorted(entries, key=get_sort_key, reverse=descending)

    def format_file(
        self,
        filepath: str,
        output: str | None = None,
        deduplicate: bool = False,
        sort_by: str | None = None,
        descending: bool = False,
        fix_issues: bool = True,
    ) -> None:
        """
        Format entire BibTeX file.

        Args:
            filepath: Input BibTeX file
            output: Output file (default: separate .formatted.bib)
            deduplicate: Remove duplicates
            sort_by: Field to sort by
            descending: Sort in descending order
            fix_issues: Fix common formatting issues
        """
        print(f"Parsing {filepath}...", file=sys.stderr)
        entries = read_entries(filepath)

        print(f"Found {len(entries)} entries", file=sys.stderr)

        # Fix common issues
        if fix_issues:
            print("Fixing common issues...", file=sys.stderr)
            entries = [self.fix_common_issues(e) for e in entries]

        # Deduplicate
        if deduplicate:
            print("Removing duplicates...", file=sys.stderr)
            original_count = len(entries)
            entries = self.deduplicate_entries(entries)
            removed = original_count - len(entries)
            if removed > 0:
                print(f"Removed {removed} duplicate(s)", file=sys.stderr)

        # Sort
        if sort_by:
            print(f"Sorting by {sort_by}...", file=sys.stderr)
            entries = self.sort_entries(entries, sort_by, descending)

        # Format entries
        print("Formatting entries...", file=sys.stderr)
        formatted_entries = [self.format_entry(e) for e in entries]

        # Write output
        output_content = "\n\n".join(formatted_entries) + "\n"

        source = Path(filepath)
        output_file = Path(output) if output else source.with_suffix(".formatted.bib")
        if output_file.resolve() == source.resolve():
            raise ValueError(
                "Use a separate output file to preserve source records and comments"
            )
        output_file.write_text(output_content, encoding="utf-8")
        print(f"Wrote {len(entries)} entries to {output_file}", file=sys.stderr)


def main():
    """Command-line interface."""
    parser = argparse.ArgumentParser(
        description="Format, clean, sort, and deduplicate BibTeX files",
        epilog="Example: python format_bibtex.py references.bib --deduplicate --sort year",
    )

    parser.add_argument("file", help="BibTeX file to format")

    parser.add_argument(
        "-o", "--output", help="Output file (default: separate .formatted.bib)"
    )

    parser.add_argument(
        "--deduplicate", action="store_true", help="Remove duplicate entries"
    )

    parser.add_argument(
        "--sort",
        choices=["key", "year", "author", "title"],
        help="Sort entries by field",
    )

    parser.add_argument(
        "--descending", action="store_true", help="Sort in descending order"
    )

    parser.add_argument(
        "--no-fix", action="store_true", help="Do not fix common issues"
    )

    args = parser.parse_args()

    # Format file
    formatter = BibTeXFormatter()
    try:
        formatter.format_file(
            args.file,
            output=args.output,
            deduplicate=args.deduplicate,
            sort_by=args.sort,
            descending=args.descending,
            fix_issues=not args.no_fix,
        )
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
