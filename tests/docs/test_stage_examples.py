"""The code cells on the Functional Implementation pages run without errors.

Numbers are recorded for the CE release named on the pages, so this test checks
execution only. ``scripts/docs/run_stage_examples.py`` compares the outputs.
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "run_stage_examples", ROOT / "scripts" / "docs" / "run_stage_examples.py"
)
runner = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(runner)


@pytest.mark.parametrize("page", runner.PAGES, ids=lambda page: page.stem)
def test_cells_execute(page) -> None:
    runner.run_page(page, write=False)
