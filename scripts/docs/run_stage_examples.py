"""Execute the code cells on the Functional Implementation pages.

Each page runs in one namespace, from top to bottom. A ``text`` block that
directly follows a ``python`` block holds its expected output.

    python scripts/docs/run_stage_examples.py            # check, exit 1 on a difference
    python scripts/docs/run_stage_examples.py --write    # record new outputs

Record new outputs only together with the version statement in
``docs/software/functional-implementation/index.md``.
"""

from __future__ import annotations

import contextlib
import io
import re
import sys
import warnings
from pathlib import Path

DOCS = Path(__file__).resolve().parents[2] / "docs"
PAGES = [
    *sorted((DOCS / "software" / "functional-implementation").glob("*.md")),
    DOCS / "tutorials" / "optional-capabilities.md",
]
CELL = re.compile(r"```python\n(?P<code>.*?)\n```\n(?:```text\n(?P<out>.*?)```\n)?", re.S)


def run_page(page: Path, write: bool) -> list[str]:
    """Run one page and return a description of every difference."""
    namespace: dict = {"__name__": "__main__"}
    problems: list[str] = []

    def execute(match: re.Match) -> str:
        stream = io.StringIO()
        with contextlib.redirect_stdout(stream):
            exec(compile(match["code"], str(page), "exec"), namespace)  # noqa: S102
        if match["out"] is None:
            return match[0]
        actual = stream.getvalue()
        if actual.strip() != match["out"].strip():
            problems.append(f"{page.name}: output differs for\n{match['code']}\n--- now\n{actual}")
        return f"```python\n{match['code']}\n```\n```text\n{actual}```\n"

    text = CELL.sub(execute, page.read_text(encoding="utf-8"))
    if write:
        page.write_text(text, encoding="utf-8")
    return problems


def main() -> int:
    """Run every page; with ``--write`` the recorded outputs are replaced."""
    warnings.filterwarnings("ignore")
    write = "--write" in sys.argv[1:]
    problems = [p for page in PAGES if page.exists() for p in run_page(page, write)]
    if problems and not write:
        print("\n\n".join(problems))
        return 1
    print(f"{len(PAGES)} pages executed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
