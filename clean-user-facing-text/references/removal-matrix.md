# Format matrix

Consult [file handling](metadata-cleaning.md) for scope and [service access](service-api.md) for availability. Support depends on the deployed service and format. Use an inspection result to decide whether a change is warranted.

| Target | Route | Verification and side effects |
| --- | --- | --- |
| Invisible Unicode, spaces, direction controls | Local `inspect_text.py` and `clean_text.py` | Compare counts and preserved joins, spaces and protected spans. |
| Style and formulaic phrasing | Local `inspect_text.py --stylometry` or `--audit` | Check measured features and sample limits. Audit leaves the file untouched. |
| Statistical text signal | Optional matching service detector | A change in phrasing or score cannot prove a watermark was removed. |
| PNG, JPEG, WebP, AVIF, HEIC | Service, C2PA chunks, EXIF and XMP | Compare retained EXIF, orientation, image dimensions and pixels. |
| GIF, TIFF and BMP | Service, comments, XMP, TIFF tags or appended data | Check all frames, loop settings, image offsets, GPS and other retained tags. |
| SVG | Service, metadata, XMP, embedded data URIs | Verify XML, text, links and rendered output. |
| PDF | Service, document properties, XMP, optional embedded images and attachments | Check exiftool, qpdf and Ghostscript as applicable. Watch for old revisions, changed streams, omitted attachments and invalidated signatures. |
| DOCX, XLSX, PPTX | Service, OOXML properties, custom XML, web extensions and embedded media | Changing add-in parts can affect behavior. Check retained relationships, fields, formulas, text and media. |
| ODT and EPUB | Service, XML properties, OPF, XHTML and embedded media as supported | Check archive structure, reader compatibility and any skipped encrypted parts. |
| HTML and Markdown | Local for prose. Service for metadata tags, JSON-LD, front matter, comments and embedded media. | Keep code, general prose and unrelated values. Compare the source diff. |
| TeX and LTX | Local for prose. Service for source properties and tool comments. | Preserve needed author fields, editor hints, math and macros. Inspect the compiled PDF separately when requested. |
| WAV, MP3, FLAC, MP4 and MOV | Service, supported container tags and credentials | Inspect streams, codecs, duration and tags. Metadata-only work should preserve the signal. |
| Optional image, video or audio signal processing | Service only with the requested backend enabled | Regeneration or encoding can change content. Verify actual format and quality. |
| Soft binding, unsupported vendor checks and model-side triggers | Outside verified coverage | An empty metadata report cannot rule these out. |
