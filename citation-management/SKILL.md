---
name: citation-management
description: >-
  Find sources for specific claims, verify references across sources, and manage BibTeX for Chinese and English papers. Use for 文献检索、DOI 核验、逐字段校对、引用去重、Zotero 修正建议 and IEEE or GB/T 7714 formatting, especially autonomous driving, robotics, embodied intelligence and AI.
---

# Citation management

Choose the smallest workflow that produces the requested evidence or bibliography. Keep source discovery, metadata accuracy and support for a scientific claim separate. Follow explicit source and privacy constraints. Paths below are relative to this skill. Python scripts require Python 3.10+ and [these dependencies](requirements.txt).

## Find evidence for a claim

1. Identify the proposition, comparison, setting, date range and target audience. For systematic screening and synthesis use `literature-review`. For focused discovery use [research searches](references/research-search.md).
2. Start with original methods, datasets, simulators, benchmarks, standards and proceedings. For a preprint, look for a corresponding accepted version. Check what changed between versions before substituting citations. Treat conference extensions as potentially distinct works.
3. Inspect the source passage, theorem, figure or protocol that supports the claim. Identify whether the source supports the exact statement, a narrower one, or only the background. A matching title or abstract cannot establish a specific implementation or numerical result. Flag missing evidence.

## Verify a single reference or batch

Accept pasted citations, numbered lists, manuscript bibliographies, BibTeX or authorized Zotero records. Preserve reference numbers, original keys and order. Distinguish absent fields from conflicting values. When records are numerous, group by identifier and re-use lookups while preserving each input record.

- **Local audit.** Check required fields, duplicate keys and identifiers, syntax, titles, capitalization and publication type. For a local-only task skip network lookups. For a new source or verification request, check external evidence within the authorized scope.
- **Field comparison.** Read [verification procedure](references/citation_validation.md). Compare DOI, exact title, complete ordered authors, publication venue, year, volume, issue, pages or article number and publication status. Reconcile disagreements against a publisher or proceedings record and a second appropriate source when available. Check Chinese records against original Chinese sources. Use [common cases](references/common-patterns.md) for ambiguous names, years and version conflicts.
- **Decision.** Mark each record verified, needs correction, check suggested or unresolved. Explain any material discrepancy with the original and confirmed values and a source link. A Crossref match alone is a preliminary screen. A missing record, timeout or blocked source leaves the result unresolved. Never invent replacements or infer a publication year from a DOI string.
- **Corrections.** Produce a minimal patch, corrected copy or field-level report as requested. Preserve keys already cited in the manuscript. A verification request does not authorize changes to a Zotero library. For authorized updates use a supported integration, identify the exact item and confirm the saved values. Never directly edit the library database.

## Work with BibTeX

Run only the needed commands using the skill directory for scripts and the actual project paths for inputs and outputs.

```bash
python scripts/validate_citations.py references.bib --verbose
python scripts/validate_citations.py references.bib --check-dois --report audit.json
python scripts/doi_to_bibtex.py DOI --output candidate.bib
python scripts/extract_metadata.py --arxiv ARXIV_ID --output preprint.bib
python scripts/format_bibtex.py references.bib --sort year --descending --output formatted.bib
```

The validator reads literal brace-delimited BibTeX entries and checks local fields by default. The online option sends only DOI identifiers for [Crossref comparison](scripts/doi_metadata.py). For unsupported syntax such as string macros use a suitable BibTeX-aware tool. Preserve original files and comments. Resolve conflicting keys and versions before using `--deduplicate` on a copy.

For LaTeX, inspect the actual style, bibliography backend and template. Keep official names such as highD, nuScenes, CARLA and Open X-Embodiment correctly capitalized. For new keys follow the project convention or use an unambiguous author-year-topic form. Check missing or orphaned keys and compile where possible after edits. Match the target IEEE, ACM, GB/T 7714, Nature or other style without silently translating source titles.

Use [BibTeX examples](references/bibtex_formatting.md) for format questions and [metadata extraction](references/metadata_extraction.md) for supported identifier types. Check a script's `--help` for available flags. Treat examples and the [template](assets/bibtex_template.bib) as illustrative, never as evidence.
