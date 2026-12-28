"""Keep old software documentation routes usable during the beta migration."""
from pathlib import Path
import posixpath

import pytest

DOCS = Path(__file__).resolve().parents[2] / "docs"


@pytest.mark.parametrize(("old", "new"), [
    ("sections/software-integration", "software/index"),
    ("sections/software-overview-versions", "software/overview-versions"),
    ("foundations/concepts/architecture", "software/architecture/index"),
])
def test_legacy_software_pages_forward_to_canonical_content(old, new):
    legacy = (DOCS / f"{old}.md").read_text(encoding="utf-8")
    canonical = (DOCS / f"{new}.md").read_text(encoding="utf-8")
    relative = posixpath.relpath(new, posixpath.dirname(old))
    assert legacy.startswith("---\norphan: true\n---")
    assert f"<{relative}>`" in legacy
    assert f'window.location.replace("{relative}.html" + window.location.search + window.location.hash)' in legacy
    assert canonical.startswith("# ")
    assert not canonical.startswith("---\norphan: true")
    assert "window.location.replace" not in canonical
    assert "```{toctree}" not in legacy


def test_software_root_is_canonical():
    home = (DOCS / "index.md").read_text(encoding="utf-8")
    assert 'href="software/index.html"' in home
    assert "<software/index>" in home
    assert "<sections/software-integration>" not in home
