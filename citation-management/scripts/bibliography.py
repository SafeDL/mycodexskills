"""Read literal BibTeX fields without flattening case-protection braces."""

import re
from pathlib import Path

import pyparsing as pp


def normalize_doi(value):
    """Remove citation prefixes without changing the registered suffix."""
    return re.sub(
        r"^(?:doi:\s*|https?://(?:dx\.)?doi\.org/)",
        "",
        value.strip(),
        flags=re.IGNORECASE,
    )


def read_entries(path):
    """Parse literal records. Reject unsupported syntax before formatting any file."""
    content = Path(path).read_text(encoding="utf-8-sig")
    # Parse nested groups as written, including LaTeX commands and escaped braces.
    group = pp.original_text_for(pp.nested_expr("{", "}", ignore_expr=pp.Regex(r"\\.")))
    quoted = pp.Regex(r'"(?:\\.|[^"\\])*"', flags=re.DOTALL)
    literal = (group | quoted).add_parse_action(lambda t: t[0][1:-1])
    field = pp.Group(
        pp.Regex(r"[\w-]+") + pp.Suppress("=") + (literal | pp.Word(pp.nums))
    )
    fields = pp.DelimitedList(field, allow_trailing_delim=True)
    record = pp.Group(
        pp.Suppress("@")
        + pp.Word(pp.alphanums + "_-")
        + pp.Suppress("{")
        + pp.Regex(r"[^,\s{}]+")
        + pp.Suppress(",")
        + fields
        + pp.Suppress("}")
    )
    comment = pp.Suppress(pp.Regex(r"%[^\r\n]*"))
    grammar = pp.OneOrMore(comment | record).parse_with_tabs()
    try:
        records = grammar.parse_string(content, parse_all=True)
    except pp.ParseBaseException as exc:
        raise ValueError(
            f"{path}:{exc.lineno}:{exc.col}: malformed or unsupported BibTeX. "
            "Use literal fields in brace-delimited entries. Check macros and directives."
        ) from exc
    entries = []
    for kind, key, *pairs in records:
        values = {name.lower(): value for name, value in pairs}
        if len(values) != len(pairs):
            raise ValueError(f"{key}: repeated field name")
        entries.append({"type": kind.lower(), "key": key, "fields": values})
    if not entries:
        raise ValueError(f"{path}: no bibliography entries")
    return entries
