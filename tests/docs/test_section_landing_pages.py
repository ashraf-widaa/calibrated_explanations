"""Guards for the section landing pages behind the homepage cards.

Public landing pages must describe their destinations to readers: no internal
audit wording, and the CE in Practice resources point to verified destinations.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SECTIONS = ROOT / "docs" / "sections"
AUDIT_WORDING = ("unverified", "Interim", "need reconciliation", "not necessarily benchmarks")


@pytest.mark.parametrize("page", sorted(p.name for p in SECTIONS.glob("*.md")))
def test_landing_pages_have_no_audit_wording(page: str) -> None:
    text = (SECTIONS / page).read_text(encoding="utf-8")
    for phrase in AUDIT_WORDING:
        assert phrase not in text, f"{page}: {phrase!r}"


def test_in_practice_routes_point_to_existing_destinations() -> None:
    text = (SECTIONS / "in-practice.md").read_text(encoding="utf-8")
    for route in (
        "../get-started/try-in-browser",
        "../practitioner/index",
        "../tutorials/index",
        "../foundations/how-to/interpret_explanations",
        "../get-started/apply-to-your-data",
        "../practitioner/evaluate_ce",
        "../foundations/how-to/index",
    ):
        assert f"<{route}>`" in text or f":link: {route}\n:link-type: doc" in text
        assert (SECTIONS / f"{route}.md").is_file()
    assert "not the causal effect" in text
    assert "proof of regulatory compliance" in text


def test_api_overview_links_rendered_signatures_instead_of_broken_autodoc() -> None:
    """Run stage 09: the six inline autodoc blocks never rendered (single-backtick fence).

    Each class section now links its generated ``_autosummary`` page instead.
    """
    api = (ROOT / "docs" / "api" / "calibrated_explainer.md").read_text(encoding="utf-8")
    assert "`{eval-rst}\n.. autoclass" not in api
    assert ".. autoclass::" not in api
    targets = re.findall(r"API reference <\.\./_autosummary/([^>]+)>", api)
    assert len(targets) == 6
    for target in targets:
        assert (ROOT / "docs" / "_autosummary" / f"{target}.rst").is_file(), target


def test_software_versions_page_states_release_and_python() -> None:
    text = (ROOT / "docs" / "software" / "overview-versions.md").read_text(encoding="utf-8")
    assert "**Documentation baseline:** CE 1.1.2" in text
    assert "**Published releases:**" in text
    assert "https://github.com/Moffran/calibrated_explanations/releases" in text
    assert "**Latest release:** 1.1.2" not in text
    assert "**Python:** 3.10 or later" in text
    pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert 'requires-python = ">=3.10"' in pyproject


def test_v1_stability_statement_is_restored_as_version_specific() -> None:
    """Batch 2: the official 1.0.0 stable-API notice returns, scoped to its release line."""
    text = " ".join((ROOT / "docs" / "software" / "overview-versions.md").read_text(encoding="utf-8").split())
    assert "stable as of `1.0.0`" in text
    assert "historical, version-specific statement about the 1.0.x release line" in text
    assert "does not by itself establish the compatibility guarantees" in text
    assert "../upgrade/v1.0.0-upgrade-checklist" in text
    assert "../schema_v1" in text


def test_compare_page_has_one_descriptive_label() -> None:
    index = (ROOT / "docs" / "index.md").read_text(encoding="utf-8")
    practice = (SECTIONS / "in-practice.md").read_text(encoding="utf-8")
    what = (SECTIONS / "understand-ce.md").read_text(encoding="utf-8")
    assert "Comparison with Other Methods <../compare>" in what
    assert "The Explainability Gap" not in index + what
    assert "{doc}`Comparison with other methods <../compare>`" in practice


def test_project_landing_routes_to_readme_and_feedback() -> None:
    text = (SECTIONS / "project-evolution.md").read_text(encoding="utf-8")
    assert "No dedicated page yet" not in text
    assert "(https://github.com/Moffran/calibrated_explanations#readme)" in text
    assert "(https://github.com/Moffran/calibrated_explanations/issues)" in text
    # Project resources group citation and licensing without mixing commercial services.
    headings = re.findall(r"^## (.+)$", text, flags=re.MULTILINE)
    assert headings == [
        "CE development journey", "Limitations and future directions",
        "Participate in the CE project", "Governance and support",
        "Project Resources", "Commercial services",
    ]
    resources = text.split("## Project Resources", 1)[1].split("## Commercial services", 1)[0]
    assert "### How to cite Calibrated Explanations" in resources
    assert "### License" in resources
    assert "https://grejna.ai/#kontakt" in text
    assert "https://github.com/ashraf-widaa/calibrated-explanations-docs-dev/issues" in text


LANDING = ["sections/understand-ce", "sections/how-ce-works", "sections/in-practice", "software/index", "sections/project-evolution"]


@pytest.mark.parametrize("name", LANDING)
def test_landing_pages_are_sidebar_overviews_not_orphans(name: str) -> None:
    """Each homepage card's landing page is a root sidebar entry that parents its own pages."""
    index = (ROOT / "docs" / "index.md").read_text(encoding="utf-8")
    root = "\n".join(re.findall(r"```\{toctree\}\n(.*?)```", index, re.DOTALL))
    assert re.search(rf"^(?:[^\n<]+ <{name}>|{name})$", root, re.MULTILINE), name
    assert "```{toctree}" in (ROOT / "docs" / f"{name}.md").read_text(encoding="utf-8"), name
    page = (ROOT / "docs" / f"{name}.md").read_text(encoding="utf-8")
    assert not page.startswith("---\norphan: true")


def test_prediction_contract_has_one_canonical_reference() -> None:
    api = (ROOT / "docs" / "api" / "calibrated_explainer.md").read_text(encoding="utf-8")
    quick = (ROOT / "docs" / "get-started" / "quick_api.md").read_text(encoding="utf-8")
    integration = (ROOT / "docs" / "software" / "index.md").read_text(encoding="utf-8")
    assert "(ce-api-output-contracts)=" in api
    assert "(ce-api-output-contracts)=" not in quick
    assert "Shape of each endpoint" in api
    assert "Shape of each endpoint" not in quick
    for page in (quick, integration):
        assert "<ce-api-output-contracts>`" in page
    assert "not a statistical guarantee" in api


