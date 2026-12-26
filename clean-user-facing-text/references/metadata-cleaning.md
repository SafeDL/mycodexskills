# File metadata and media

Use the [service API](service-api.md) for requested file-level checks or changes. First inspect a sample or file and check the relevant service capabilities. For a read-only task stop after inspection or requested detection. Never pass PDFs, images, archives or Office packages to the local text scripts.

## Choose the narrowest change

1. Identify the requested fields and what must remain, including required attribution and disclosures. Check the input report for evidence and confidence. A flag can describe normal typography or an ordinary tool name.
2. Choose supported options from [the format matrix](removal-matrix.md) and the deployed schema. Preserve unrelated metadata by default. For an explicitly requested full metadata strip set `strip_all_metadata=true` and `keep_non_ai_metadata=false`. Avoid a broad strip for a targeted field request. Some formats can lose more than the selected fields.
3. Clean a new copy, inspect it again, and compare the report and content against the original. Check `actions`, `post_findings`, `still_has_c2pa`, `still_has_ai_metadata` and warnings when available. Validate file structure and retained text, media or formatting. If the output changes protected material, leave the source intact and do not present the copy as a successful result.
4. Report confirmed changes, remaining findings and any degraded checks. Metadata removal alone does not establish anything about authorship, soft bindings or marks carried by text, pixels or audio. Preserve required disclosures. See [ethics.md](ethics.md).

## Documents and source files

- **PDF**. Check `tools.exiftool` and `tools.qpdf`. If either is absent, report the operation as limited. Previous revisions can retain metadata. Embedded image processing also requires `tools.ghostscript` and can recompress images. `deep_images` accepts `never`, `lossless`, `auto` and `always`. `lossless` can leave markers. Choose `never` when preserving image streams matters.
- **PDF attachments**. `clean_attachments` accepts `never`, `auto` and `always`. The service may default to cleaning every attachment. The client defaults to `never`. Only include attachments within scope. Recursive cleaning needs qpdf, can skip large or deeply nested files and can invalidate signatures. Keep signed originals intact and disclose signature effects.
- **Office and OpenDocument**. Check the actual format against the service. For OOXML, also open the ZIP read-only and compare relevant XML properties before and after processing, especially `docProps/core.xml`, `docProps/app.xml` and `docProps/custom.xml` when present. The service can report `has_ai_metadata=false` yet remove a creator value during cleaning. Treat that flag as incomplete. Respect editor locks. Check document properties, relationships, embedded media, fields, comments and add-ins as applicable. Reopen the result and compare visible content.
- **Markdown, HTML and TeX**. For metadata-only operations disable extra body cleanup with `also_layer_a_text=false` and `normalize_spaces=false`. Verify the diff, including code fences, literals, attributes, links, math, comments and whitespace. TeX cleanup can remove generic PDF properties and editor directives. A compiled PDF needs its own check.
- **Plain text**. The service can rewrite wording on `/clean`. Use [local text editing](text-cleaning.md) for routine writing or character-only cleanup. Do not add a second rewrite after metadata processing.

### PDF checks with ExifTool and qpdf

For a local PDF, use `exiftool -G1 -a -s` on the source and output to compare document properties, and `qpdf --check` on the output for structural errors. Supply an absolute file path to each command. If the current Windows shell predates installation, resolve the tools from the current user PATH. Use the service report for remote tools. Do not treat `has_ai_metadata=false` as a field inventory.

The tested PDF service runs `exiftool -all=` even with `keep_non_ai_metadata=true`. It can clear ordinary titles and authors. For a targeted change, avoid this full-strip route. On an authorized unsigned copy use only the requested ExifTool tag assignments, then use qpdf to rewrite to a fresh output when old incremental revisions must be removed. Recheck retained fields and content. Preserve the original and do not replace it if verification fails.

For a full strip check both tool return codes and `report.meta.structural_rewrite`. A structural check alone cannot verify metadata removal, page content, embedded images or attachments.

## Media

Treat transformations of pixels, waveforms or video as separate from metadata work. Use only requested operations with a supported backend. Explain quality, duration or format changes before destructive transformations and keep the original.

- Image metadata work can change EXIF, XMP, IPTC, generator fields or Content Credentials. Check for loss of orientation or color information. Verify image dimensions and pixel content when preservation matters.
- Optional image or video regeneration uses `remove_pixel` set to `ctrlregen` or `diffusion` only when the corresponding `pixel_backends` entry is enabled. Video also needs `tools.ffmpeg` and re-encoding. Results can drift and remain detectable.
- Optional audio processing uses `remove_audio_watermark=true` only on a supported deployment with ffmpeg. It can change pitch, tempo, quality and duration and return M4A/AAC regardless of input. Match the output extension to the actual bytes.
- Keep model-side triggers, C2PA soft binding and unsupported detector families outside claims of removal. Do not infer official verification from research scores.
