"""Acceptance checks for the approved reader-facing architecture (IA sections M to BO).

These tests fix the approved labels, card counts and ownership rules. They
replace earlier Beta tests that describe superseded navigation; the list is in
``development/finished-work/official-integration-validation.md``.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

import pytest

DOCS = Path(__file__).resolve().parents[2] / "docs"
CARD = re.compile(r"^:::\{grid-item-card\} (.+)$", re.M)
TOCTREE = re.compile(r"```\{toctree\}\n(.*?)```", re.S)


def read(page: str) -> str:
    return (DOCS / page).read_text(encoding="utf-8")


def sections(page: str) -> dict[str, str]:
    parts = re.split(r"^## (.+)$", read(page), flags=re.M)
    return dict(zip(parts[1::2], parts[2::2]))


def toctree_targets(page: Path) -> list[Path]:
    targets = []
    for block in TOCTREE.findall(page.read_text(encoding="utf-8")):
        for line in block.splitlines():
            line = line.strip()
            match = re.search(r"<(.+)>$", line)
            target = match[1] if match else line
            if target and not target.startswith((":", "http")):
                targets.append((page.parent / target).resolve())
    return targets


def test_homepage_has_the_four_approved_cards_and_one_action() -> None:
    home = read("index.md")
    titles = re.findall(r'class="ce-section-title">([^<]+)<', home)
    assert titles == [
        "Understanding CE",
        "CE Library Lifecycle",
        "CE in Practice",
        "Project &amp; Contribute",
    ]
    assert home.count("{button-ref}") == 1
    assert "{button-ref} get-started/index" in home
    resources = home[home.index("## Project Resources") : home.index("## Commercial Services")]
    assert re.findall(r'class="ce-foot-title">([^<]+)<', resources) == [
        "API Reference",
        "Glossary",
        "GitHub Repository",
        "Citing CE",
    ]


def test_sidebar_mirrors_the_homepage() -> None:
    first, second = TOCTREE.findall(read("index.md"))
    labels = re.findall(r"^(.+?) <", first, flags=re.M)
    assert labels == [
        "Get started",
        "Understanding CE",
        "CE Library Lifecycle",
        "CE in Practice",
        "Project & Contribute",
    ]
    assert ":caption: Project Resources" in second


@pytest.mark.parametrize(
    ("page", "section", "cards"),
    [
        (
            "get-started/index.md",
            "Explore and Use CE",
            [
                "Try CE without installation",
                "Learn to install and use CE",
                "Adopt and integrate CE",
            ],
        ),
        (
            "foundations/what-and-why.md",
            "Motivation and research gaps",
            ["Prediction reliability", "Predictive uncertainty", "Explainability"],
        ),
        (
            "software/index.md",
            "Explore the library in depth",
            [
                "Functional Implementation",
                "Software Architecture",
                "Configuration & Extensibility",
                "API Reference",
            ],
        ),
        (
            "api/index.md",
            "Reference sections",
            [
                "Configuration & Parameters",
                "Explanation & Result Objects",
                "Data & Serialization Contracts",
                "Visualization Interfaces",
                "Plugin Interfaces",
                "Exceptions & CLI",
            ],
        ),
        (
            "practitioner/index.md",
            "Explore CE Without Coding",
            ["CE by Example", "Expert Hub", "Decision Lab"],
        ),
        (
            "practitioner/index.md",
            "Learn to Install and Use CE in Python",
            [
                "Install and Set Up CE",
                "Tutorials by Prediction Task and Mode",
                "Explore Optional Capabilities",
            ],
        ),
        (
            "practitioner/index.md",
            "Integrate CE into Your Workflow",
            [
                "Coming from Other Methods",
                "Integrate CE with Your Models, Data and Applications",
                "Operate and Maintain CE",
            ],
        ),
        (
            "practitioner/index.md",
            "Guides to Using CE in Practical Cases",
            ["Use Case Adoption Guides", "Use Case Examples"],
        ),
        (
            "researcher/index.md",
            "CE Project Evolution",
            ["Scientific Evolution", "Software Evolution"],
        ),
        (
            "researcher/index.md",
            "Research & Reproducibility",
            ["Theory & Literature", "Replication Workflow", "Citing Calibrated Explanations"],
        ),
        (
            "researcher/index.md",
            "Current State & Future Directions",
            ["Current State", "Research Directions", "Roadmap"],
        ),
        (
            "researcher/index.md",
            "Contribute to CE",
            [
                "Contributing Guidelines",
                "Extending CE",
                "Governance & Support",
                "Community & Research Contributions",
            ],
        ),
    ],
)
def test_sections_hold_exactly_the_approved_cards(page, section, cards) -> None:
    assert CARD.findall(sections(page)[section]) == cards


def test_get_started_opens_with_the_workflow_and_how_ce_works_has_six() -> None:
    assert list(sections("get-started/index.md")) == [
        "What CE adds to a machine-learning workflow",
        "Explore and Use CE",
    ]
    assert len(sections("foundations/how-ce-works.md")) == 6
    assert "```python" not in read("get-started/index.md")


def test_every_page_has_at_most_one_sidebar_parent() -> None:
    counts = Counter(t for page in DOCS.rglob("*.md") for t in toctree_targets(page))
    assert [str(t) for t, n in counts.items() if n > 1] == []


def test_workflow_figures_have_one_home() -> None:
    homes = {
        "ce-adds-to-workflow.svg": ["get-started/index.md"],
        "ce-output-types.svg": ["foundations/concepts/calibrated_interval_semantics.md"],
    }
    pages = {p.relative_to(DOCS).as_posix(): p.read_text("utf-8") for p in DOCS.rglob("*.md")}
    for figure, expected in homes.items():
        assert [
            name for name, text in pages.items() if 'src="' in text and figure in text
        ] == expected


def test_library_pages_use_static_figures_only() -> None:
    for page in DOCS.rglob("*.md"):
        assert "ce-explorer" not in page.read_text(encoding="utf-8")
    assert "{ce-flow}" in read("software/index.md")
    assert not (DOCS / "_static/ce-explorer.js").exists()


def test_lookup_content_stays_in_its_approved_home() -> None:
    """Get started has no calls; each prediction call is listed once in the library overview."""
    assert "predict_proba(" not in read("get-started/index.md")
    for call in ("predict_proba(X, uq", "predict(X, uq", "threshold=t"):
        assert call in read("software/index.md")
    for label in ("API Reference", "Glossary", "GitHub Repository", "Citing CE", "Grejna AB"):
        assert label in read("_templates/ce-bar.html")


def test_right_column_lists_sections_and_subsections() -> None:
    import sys

    sys.path.insert(0, str(DOCS / "_ext"))
    from ce_layout import _on_this_page

    toc = (
        '<ul><li><a href="#">Page</a><ul><li><a href="#a">A</a><ul><li><a href="#b">B</a>'
        '<ul><li><a href="#c">C</a></li></ul></li></ul></li></ul></li></ul>'
    )
    _, column = _on_this_page(toc, "Page")
    assert 'href="#a"' in column and 'href="#b"' in column
    assert 'href="#c"' not in column


def test_page_frame_shows_where_the_reader_is() -> None:
    page = read("_templates/page.html")
    assert 'include "ce-bar.html"' in page
    assert "{{ ce_toc" in page  # right column: page title and sections
    assert "ce-page-title" in read("_ext/ce_layout.py")
    assert 'aria-label="Main sections"' in read("_templates/ce-bar.html")


def test_archived_pages_are_never_built() -> None:
    assert '"_backup/**"' in read("conf.py")
