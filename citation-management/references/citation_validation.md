# Field-level verification

## Start with identity

1. Retain the input number, key, identifier and original text. For a batch, maintain one decision per input. Resolve reliable identifiers first. Search by title, author and venue when an identifier is missing or in conflict.
2. Use Crossref, the applicable DOI registration agency or an authoritative catalog for metadata. Open the publisher record, conference proceedings or the article itself. Two sites repeating the same metadata feed provide limited corroboration. For restricted sources, report which fields could be checked.
3. Check that the DOI identifies the cited work. A plausible DOI can lead to an unrelated paper, including another paper from the same issue. Compare identities before importing any field. Find the intended paper independently when the DOI is suspect.
4. Compare author order and completeness, title, venue, status, print and online publication dates, volume, issue and page range or article number. Preserve particles, compound names, diacritics, institutional authors and original scripts. Distinguish a shortened rendered author list from a truncated database record. For online-first papers mark unavailable issue fields as pending. Use the date for the cited version.
5. For a claim-level check, locate the passage and verify the conditions, definitions and numbers. A genuine paper may provide no support for the cited sentence.

## Decide and report

| Decision | Basis | Action |
| --- | --- | --- |
| Verified / 已核实 | Authoritative records agree on the applicable fields and version, with independent corroboration where available | Identify the evidence and any field that could not be checked |
| Needs correction / 必须修正 | Evidence establishes a wrong work, identifier, author order, title, venue, year, pages or other material error | Show the original and corrected values with evidence |
| Check suggested / 建议核对 | Conflicting records, ambiguous transliteration, possible duplicates or an unresolved online-first transition | State the discrepancy and the source needed to resolve it |
| Unresolved / 无法核实 | No adequate record, access restriction, lookup failure or missing identity | Preserve the supplied value and describe the gap |

Record minor style differences separately. Do not adjust bibliographic facts to match a style guide. Distinguish a title's source capitalization from brace protection for acronyms. For a batch, reconcile totals with the original count. Report the item or citation key, field, current value, proposed value, evidence link and decision. A short answer is sufficient for a single record.

## Tool interpretation

- `python scripts/validate_citations.py references.bib --verbose` runs local checks. `valid_entries` counts records free of high-severity local field errors. Duplicates, unresolved sources and metadata conflicts are separate.
- Add `--check-dois --report audit.json` for one Crossref lookup per distinct normalized DOI. No manuscript text is uploaded. Inspect `doi_checks` for source URL, returned metadata and per-field differences. `consistent_on_available_fields` only covers the returned fields. `review` indicates a comparison candidate. `unresolved` includes missing identifiers, missing records and connection errors.
- Comparisons normalize presentation differences including nested braces, case and page separators. Initials, math markup, abbreviations and name order conventions require human or source-level review. Inspect the original record before accepting a change.
- Exit code 0 means no blocking local finding or outstanding online flag, 1 indicates field errors or duplicate identifiers or keys, 2 means input or parsing error, 3 means review or lookup follow-up. Local warnings and similar titles can still merit attention. No exit code certifies that a reference supports the scientific claim.
- `python scripts/format_bibtex.py references.bib --no-fix` produces a separate `references.formatted.bib`. Use explicit output paths for repeated runs. The formatter reorders fields and omits comments. It supports literal fields and numeric years. Check the diff before adopting output. Preserve macros, strings, comments and other unsupported directives in the original source. For fixes, verify that all cited keys remain present.
- For Zotero, distinguish suggested edits from authorized writes. Do not create duplicates to bypass a read-only connection. Check version, collection and item ID before any requested update.
