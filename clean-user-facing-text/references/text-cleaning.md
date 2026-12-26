# Local text workflow

Use the bundled scripts directly. No service, credentials or network are needed. Resolve `SCRIPTS` to this skill's `scripts` directory and use a verified Python 3 interpreter. Commands below use PowerShell variables for the script directory and file paths. Use distinct paths for each output. Use `-` for stdin.

## Inspect and choose scope

For an existing text file, inspect before editing. Use just the audit command for a read-only request.

```powershell
python -B -X utf8 "$SCRIPTS/inspect_text.py" --audit "$SourceFile"
```

For normal editing record the Unicode findings and `stylometry` report.

```powershell
python -B -X utf8 "$SCRIPTS/inspect_text.py" --stylometry --json "$SourceFile"
```

- Inspection exit 0 or 1 with a valid report is a completed check. Exit 1 means at least one Unicode finding or a score at or above the threshold (default 0.65). Read the report. A finding alone never requires a rewrite.
- An exception, missing interpreter or script, invalid report, inspection exit 2 or higher, or failed cleaning command stops this local operation. Leave the original alone and report the failure. Never pass a binary file to the text scripts or use `--force-text` to bypass their guard.
- The scripts operate on text and have no syntax parser. Check all relevant positions before cleaning a mixed file. Hit offsets may be samples. Process just the affected prose spans when markup, code, YAML, attributes, citations, LaTeX commands, quoted passages or other protected content might change. For a fragment, use a file for input and `-o` for output. Standard output may append a newline, and shell pipelines can add line breaks. Reinsert the exact resulting bytes and compare protected spans, line endings and boundaries against the original.
- For chat-only editing, apply the writing rules directly. For a requested technical check use the scripts on the supplied text. Do not imply a post-send filter ran.

## Clean requested characters

For cleanup or finalization, review the findings for meaningful characters before running the deterministic pass on eligible text.

```powershell
python -B -X utf8 "$SCRIPTS/clean_text.py" "$SourceFile" -o "$CleanCopy" --stats --no-normalize-spaces
```

Keep layout spaces, including NBSP and ideographic spaces, unless normalization is requested. Preserve intentional direction controls, joins and emoji. Reserve `--nfkc`, `--strip-bidi`, `--aggressive-homoglyphs` and `--strip-emoji-glue` for explicit requests accepting the corresponding text or layout changes. Check counts on stderr and compare the actual changes. A preserved space can still appear in the next inspection.

## Edit only as requested

For an automatic style pass during finalization, use `stylometry.density_tier`. Only `high` calls for a style edit. Verify and leave wording alone at `low`, `medium` or `uncalibrated`. An explicit editorial instruction such as “润色这段申请书” defines its own scope even when the heuristic has no usable score. Audit-only and Unicode-only requests never trigger prose edits.

The estimator counts regex tokens and uses English-oriented phrase and sentence patterns. Under 30 tokens it returns `insufficient_length`. Chinese prose can be undercounted even when lengthy. Use native phrasing and the user's actual editing brief. Never treat this score as a Chinese writing grade. For score details use `score_stylometry.py --explain` and [detectors.md](detectors.md).

Make one careful editing pass. Remove empty transitions and repetitions, vary rhythm when it improves reading, and keep real details and the writer's point of view. Do not add anecdotes, sentiment, certainty or claims. Preserve purposeful repetition and technical terms. No translation, back-translation or repeated paraphrase unless requested.

| Genre | Editing priorities |
| --- | --- |
| General, essay, blog | Keep the author's stance, register and regional language. |
| Academic or professional | Preserve evidence, hedging, citations and discipline-specific terminology. See [academic-writing.md](academic-writing.md). |
| Technical, procedures, UI | Use consistent terms and one clear action per step. Keep commands and output literals intact. |
| Business or product | State specific benefits supported by the source. Retain qualifiers and disclosures. |
| Fiction | Preserve narrator, dialect and intentional irregularities. Add material only within a creative brief. |

## Verify

After rewriting a file, run the same conservative cleanup on the edited prose and inspect the final result. For a Unicode-only operation, inspect the cleaned copy directly.

```powershell
python -B -X utf8 "$SCRIPTS/clean_text.py" "$EditedCopy" -o "$FinalCopy" --stats --no-normalize-spaces
python -B -X utf8 "$SCRIPTS/inspect_text.py" --stylometry --json "$FinalCopy"
```

Check numbers, names, meaning, citations, requirements, protected content and file structure against the source. For an audit give requested counts, locations, score and confidence when available, or the reported status. Distinguish deliberately retained characters from defects.
