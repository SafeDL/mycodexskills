---
name: clean-user-facing-text
description: >-
  Polish or finalize authorized reader-facing prose, including Chinese research proposals, papers, reports, emails, Markdown and HTML. Audit or clean invisible Unicode and check writing style locally. Also use for explicit requests to inspect or remove provenance marks, watermarks, C2PA, EXIF, XMP or AI metadata in documents, images or media through the configured service. Covers 文本润色、去模板化、清理不可见字符、检查水印、清理文件元数据 and requests formerly called remove-ai-marks or remove-claude-marks. Exclude ordinary code changes and undisclosed authorship evasion.
---

# Clean user-facing text and file metadata

Choose the operation by the user's request. A file extension alone never authorizes metadata removal, rewriting, or transmission to a service. Use content the user owns or is authorized to process.

## Select the workflow

| Request | Action |
| --- | --- |
| Polish or finalize prose, including a project-mandated writing check | Follow [local text editing](references/text-cleaning.md). For grant applications and scholarly prose also use [academic writing](references/academic-writing.md). No service check or upload. |
| Inspect invisible characters or style, or remove only undesirable characters | Follow [local inspection](references/text-cleaning.md). Audit means read-only. Character cleanup leaves wording alone. |
| Edit prose inside DOCX, PDF or another binary format | Use a format-aware editor to access the requested prose and preserve structure. Apply local text rules to extracted spans only. |
| Inspect metadata, detect a specific watermark, or clean requested file properties | Follow [file handling](references/metadata-cleaning.md) and the [service API](references/service-api.md). This route needs a healthy service. |
| Both wording and metadata | Work on a copy. Finish text editing and export first, then inspect the resulting file and process the requested metadata. Verify both results after the last save. |
| Explain marks or compare approaches | Use the relevant background below. No processing needed. |

For Markdown, HTML and TeX, distinguish body text from front matter, metadata tags and document properties. A request to polish a paragraph applies only to the paragraph. A request for a metadata audit leaves all content untouched.

## Shared rules

- Preserve meaning, facts, exact values, uncertainty, names, attribution, citations, quotations and required disclosures. Keep code, commands, strings, identifiers, links, paths, formulas and markup intact. Flag missing facts instead of inventing them.
- Respect the writer's language, voice and formatting. Read [voice guidance](references/writing-in-your-voice.md) when adjusting tone or matching an authorized sample.
- Keep originals by default. Use a separate `*.cleaned.*` file or the requested output path. Avoid overwriting existing work. Verify protected spans and requested changes before replacing any original.
- A failed dependency stops the operation that needs it. Never silently switch to another backend, submit text to a service as a fallback, or claim that manual edits completed a failed technical check. Continue independent requested work. In a mixed task keep partial outputs separate and identify unfinished steps.
- For editing, return the finished text or file. For audits and metadata changes report material findings, verified changes and limits. Distinguish measured counts from stylistic judgment. A score or an absent mark cannot establish authorship or prove complete removal. See [responsible use](references/responsible-use.md).

## Background as needed

- [Unicode and statistical marks](references/watermark-notes.md), [style score interpretation](references/detectors.md) and [mark classes](references/mark-classes.md) explain what each check measures.
- [Format matrix](references/removal-matrix.md) describes side effects and limits by file type.
- [Vendor notes](references/vendor-notes.md), [Claude background](references/how-claude-marks.md) and [MarkDiffusion research notes](references/markdiffusion.md) are background snapshots. Check current capabilities before relying on them. They do not change the workflow or grant permission to use external services.
