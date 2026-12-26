"""Single-source lookup and comparison for reference screening."""

import html
import re
import unicodedata
from urllib.parse import quote

import requests


def source_url(doi):
    return "https://api.crossref.org/works/" + quote(doi, safe="/")


def lookup(doi, session):
    """A missing record or transport error leaves a citation unresolved."""
    url = source_url(doi)
    try:
        response = session.get(url, timeout=12)
        response.raise_for_status()
        payload = response.json()
        record = payload.get("message") if isinstance(payload, dict) else None
    except (requests.RequestException, ValueError) as exc:
        return {"status": "unresolved", "source": url, "reason": str(exc)}
    if not isinstance(record, dict) or not record.get("title") or not record.get("DOI"):
        return {
            "status": "unresolved",
            "source": url,
            "reason": "Incomplete Crossref record",
        }
    fields = {"title": record["title"][0], "doi": record.get("DOI", "")}
    for key, name in (
        ("volume", "volume"),
        ("issue", "number"),
        ("page", "pages"),
        ("article-number", "eid"),
    ):
        if record.get(key):
            fields[name] = str(record[key])
    if record.get("container-title"):
        fields["venue"] = record["container-title"][0]
    for key in ("published-print", "published-online", "published", "issued"):
        dates = record.get(key, {}).get("date-parts") or []
        if dates and dates[0] and dates[0][0]:
            fields["year"] = str(dates[0][0])
            break
    authors = []
    for author in record.get("author", []):
        family = author.get("family") or author.get("name")
        if family:
            authors.append(
                family + (", " + author["given"] if author.get("given") else "")
            )
    if authors:
        fields["author"] = " and ".join(authors)
    return {"status": "retrieved", "source": url, "metadata": fields}


def plain(text):
    text = html.unescape(re.sub(r"<[^>]+>", "", text))
    text = unicodedata.normalize("NFKD", text.casefold())
    return "".join(c for c in text if c.isalnum())


def author_names(text):
    """Keep order. Compare surnames and compatible initials, flag uncertain name parsing."""
    for author in re.split(r"\s+and\s+", text, flags=re.IGNORECASE):
        if "," in author:
            family, given = author.split(",", 1)
        elif author.startswith("{") and author.endswith("}"):
            family, given = author, ""
        else:
            given, _, family = author.rpartition(" ")
        yield plain(family), [plain(word) for word in re.findall(r"[^\W\d_]+", given)]


def author_difference(current, reported):
    left, right = list(author_names(current)), list(author_names(reported))
    if [n[0] for n in left] != [n[0] for n in right]:
        return "author list or order"
    for (_, a), (_, b) in zip(left, right):
        if len(a) != len(b):
            return "incomplete name"
        for first, second in zip(a, b):
            if first != second and (
                min(len(first), len(second)) > 1 or first[:1] != second[:1]
            ):
                return "given name"
    return ""


def page_range(value):
    return re.sub(r"\s*[-–—]+\s*", "-", value).casefold()


def compare_fields(fields, remote):
    """Collect discrepancies for review without rewriting the user's bibliography."""
    changes = []
    for key, expected in remote.items():
        if key == "venue":
            key = "journal" if "journal" in fields else "booktitle"
        if key == "number" and "issue" in fields and key not in fields:
            key = "issue"
        if (
            key == "eid"
            and "pages" in fields
            and "pages" not in remote
            and key not in fields
        ):
            key = "pages"
        current = fields.get(key, "").strip()
        if not expected:
            continue
        if not current:
            reason = "missing field"
        elif key == "author":
            reason = author_difference(current, expected)
        elif key == "doi":
            reason = "identifier" if current.casefold() != expected.casefold() else ""
        elif key == "pages":
            reason = (
                "page range or article number"
                if page_range(current) != page_range(expected)
                else ""
            )
        else:
            reason = "metadata" if plain(current) != plain(expected) else ""
        if reason:
            priority = (
                "high" if current and key in {"title", "doi", "author"} else "medium"
            )
            changes.append(
                {
                    "field": key,
                    "current": current,
                    "source_value": expected,
                    "reason": reason,
                    "priority": priority,
                }
            )
    return changes
