"""Navigation ownership for the beta's independent pillar and audience routes."""
from pathlib import Path
import posixpath
import re

import pytest

DOCS = Path(__file__).resolve().parents[2] / "docs"


def parents() -> dict[str, set[str]]:
    """Collect internal MyST toctree parent paths; ordinary links are not parents."""
    result: dict[str, set[str]] = {}
    for page in DOCS.rglob("*.md"):
        rel = page.relative_to(DOCS).as_posix()
        for block in re.findall(r"```\{toctree\}\n(.*?)\n```", page.read_text(encoding="utf-8"), re.DOTALL):
            for line in block.splitlines():
                line = line.strip()
                if not line or line.startswith(":"):
                    continue
                target = line.rsplit("<", 1)[-1].removesuffix(">").strip()
                if "://" in target:
                    continue
                target = posixpath.normpath(posixpath.join(posixpath.dirname(rel), target))
                result.setdefault(target.removesuffix(".md"), set()).add(rel.removesuffix(".md"))
    return result


@pytest.mark.parametrize(("child", "parent"), [
    ("get-started/try-in-browser", "get-started/index"),
    ("get-started/installation", "get-started/index"),
    ("get-started/first-explanation-python", "get-started/installation"),
    ("get-started/ml-foundations", "sections/how-ce-works"),
    ("foundations/concepts/calibration_methods", "sections/how-ce-works"),
    ("foundations/concepts/index", "sections/how-ce-works"),
    ("foundations/concepts/architecture", "sections/software-integration"),
    ("foundations/concepts/explanation_structures", "sections/software-integration"),
    ("sections/software-overview-versions", "sections/software-integration"),
    ("contributor/plugin-contract", "sections/software-integration"),
    ("foundations/how-to/configure_runtime", "sections/software-integration"),
    ("foundations/how-to/integrate_with_pipelines", "sections/software-integration"),
    ("tutorials/index", "sections/in-practice"),
    ("get-started/quickstart_classification", "tutorials/index"),
    ("get-started/quickstart_regression", "tutorials/index"),
    ("get-started/quickstart_guarded", "tutorials/index"),
    ("get-started/apply-to-your-data", "sections/in-practice"),
    ("foundations/how-to/interpret_explanations", "sections/in-practice"),
    ("practitioner/evaluate_ce", "sections/in-practice"),
    ("foundations/how-to/index", "sections/in-practice"),
    ("foundations/how-to/conditional_calibration", "foundations/how-to/index"),
    ("appendices/changelog_links", "sections/project-evolution"),
    ("foundations/governance/index", "sections/project-evolution"),
])
def test_topic_has_one_sidebar_parent(child: str, parent: str) -> None:
    assert parents().get(child) == {parent}


def test_pillars_and_audience_routes_are_independent() -> None:
    mapping = parents()
    for entry in (
        "get-started/index", "practitioner/index", "researcher/index",
        "contributor/index", "sections/understand-ce", "sections/how-ce-works",
        "sections/software-integration", "sections/in-practice", "sections/project-evolution",
    ):
        assert mapping.get(entry) == {"index"}, entry
