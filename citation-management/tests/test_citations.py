"""Offline checks with synthetic bibliography entries and mocked Crossref responses."""

import json
import subprocess
import sys
from pathlib import Path
from unittest.mock import Mock

import pytest
import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from bibliography import read_entries
from format_bibtex import BibTeXFormatter
from validate_citations import validate_file

PAPER = """@article{road,
 title = {Testing {AI} for {VLA} Control}, year = 2024, volume = {2},
 author = "Li, Jia and A. Park", journal = {Robotics}, number = "4",
 pages = {11--19}, doi = {https://doi.org/10.1234/example}
}"""


def crossref(**changes):
    data = {
        "DOI": "10.1234/EXAMPLE",
        "title": ["Testing AI for VLA Control"],
        "author": [
            {"given": "Jia", "family": "Li"},
            {"given": "Ara", "family": "Park"},
        ],
        "published-print": {"date-parts": [[2024, 3]]},
        "published-online": {"date-parts": [[2023]]},
        "container-title": ["Robotics"],
        "issue": "4",
        "volume": "2",
        "page": "11-19",
    }
    session = Mock()
    session.get.return_value.json.return_value = {"message": {**data, **changes}}
    return session


@pytest.fixture
def source(tmp_path):
    path = tmp_path / "refs.bib"
    path.write_text(PAPER, encoding="utf-8")
    return path


def test_field_normalization_and_lookup_scope(source):
    session = crossref()
    assert not validate_file(source, session=session)["doi_checks"]
    session.get.assert_not_called()
    result = validate_file(source, True, session)["doi_checks"][0]
    session.get.assert_called_once_with(
        "https://api.crossref.org/works/10.1234/example", timeout=12
    )
    assert result["status"] == "consistent_on_available_fields"
    assert result["metadata"]["year"] == "2024"
    assert not result["differences"]


def test_wrong_target_and_field_level_audit(source):
    session = crossref(
        title=["Different study"],
        author=[{"family": "Park"}, {"family": "Li"}],
        volume="5",
        issue="6",
        page="111-119",
        **{
            "container-title": ["Elsewhere"],
            "published-print": {"date-parts": [[2025]]},
        },
    )
    result = validate_file(source, True, session)["doi_checks"][0]
    assert result["status"] == "review"
    assert {d["field"] for d in result["differences"]} == {
        "title",
        "author",
        "volume",
        "number",
        "pages",
        "journal",
        "year",
    }
    assert source.read_text(encoding="utf-8") == PAPER


@pytest.mark.parametrize(
    "error", [requests.Timeout(), requests.HTTPError("404"), requests.HTTPError("429")]
)
def test_network_failures_are_unresolved(source, error):
    session = crossref()
    session.get.side_effect = error
    result = validate_file(source, True, session)
    assert result["doi_checks"][0]["status"] == "unresolved"
    assert not result["errors"]


def test_repeated_doi_one_lookup_two_decisions(source):
    second = (
        PAPER.replace("road,", "roadTwo,")
        .replace("example", "EXAMPLE")
        .replace("Testing", "Training")
    )
    source.write_text(PAPER + "\n" + second, encoding="utf-8")
    session = crossref()
    report = validate_file(source, True, session)
    assert session.get.call_count == 1
    assert [item["status"] for item in report["doi_checks"]] == [
        "consistent_on_available_fields",
        "review",
    ]
    assert report["duplicates"][0]["entries"] == ["road", "roadTwo"]


def test_invalid_count_and_absent_doi(source):
    source.write_text(
        '@article{a, title={中文条目}}\n@misc{b, title="Entry", year=2025}',
        encoding="utf-8",
    )
    session = crossref()
    report = validate_file(source, True, session)
    assert report["valid_entries"] == 1
    assert len(report["errors"]) == 3
    assert len(report["doi_checks"]) == 2
    session.get.assert_not_called()


def test_formatter_preserves_keys_nested_groups_and_source(source):
    original = ROOT / "assets" / "bibtex_template.bib"
    source.write_bytes(original.read_bytes())
    BibTeXFormatter().format_file(source, fix_issues=False)
    assert source.read_bytes() == original.read_bytes()
    assert read_entries(source.with_suffix(".formatted.bib")) == read_entries(original)
    assert "{AlphaFold}" in read_entries(original)[0]["fields"]["title"]


@pytest.mark.parametrize(
    "broken",
    [
        "",
        "% no entries",
        "@article{bad,title={truncated}",
        "@string{j={Example}}",
        "@misc{a,title={A},title={B}}",
    ],
)
def test_never_format_partial_input(tmp_path, broken):
    path = tmp_path / "broken.bib"
    data = PAPER + broken if broken.startswith("@") else broken
    path.write_text(data, encoding="utf-8")
    with pytest.raises(ValueError):
        BibTeXFormatter().format_file(path)
    assert path.read_text(encoding="utf-8") == data
    assert not path.with_suffix(".formatted.bib").exists()


def test_refuse_key_conflict(source):
    source.write_text(PAPER + PAPER.replace("Testing", "Evaluating"), encoding="utf-8")
    with pytest.raises(ValueError, match="Conflicting"):
        BibTeXFormatter().format_file(source, deduplicate=True)


def test_cli_read_only_report(source, tmp_path):
    command = [
        sys.executable,
        str(ROOT / "scripts" / "validate_citations.py"),
        str(source),
        "--report",
    ]
    report = tmp_path / "audit.json"
    subprocess.run([*command, str(report)], check=True, cwd=tmp_path)
    assert json.loads(report.read_text(encoding="utf-8"))["total_entries"] == 1
    assert (
        subprocess.run([*command, str(source)], check=False, cwd=tmp_path).returncode
        == 2
    )
    assert source.read_text(encoding="utf-8") == PAPER


def test_incomplete_metadata_is_unresolved(source):
    session = crossref(DOI="")
    check = validate_file(source, True, session)["doi_checks"][0]
    assert check["status"] == "unresolved"


def test_preserve_article_number_and_detect_wrong_author(source):
    session = crossref(
        page="",
        author=[{"family": "Li", "given": "Ming"}, {"family": "Park", "given": "Ara"}],
        **{"article-number": "891A"},
    )
    source.write_text(PAPER.replace("11--19", "891A"), encoding="utf-8")
    audit = validate_file(source, True, session)["doi_checks"][0]
    assert [(d["field"], d["reason"]) for d in audit["differences"]] == [
        ("author", "given name")
    ]


def test_refuse_report_or_formatted_output_over_input(source):
    with pytest.raises(ValueError, match="separate"):
        BibTeXFormatter().format_file(source, output=source)
    assert source.read_text(encoding="utf-8") == PAPER
