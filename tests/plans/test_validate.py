"""Validate every schema plan offline through the Lamin CLI."""

import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
PLAN_FILES = sorted(
    path.relative_to(ROOT) for path in (ROOT / "plans").rglob("plan_*.py")
)


@pytest.mark.parametrize("plan_file", PLAN_FILES, ids=lambda path: path.as_posix())
def test_validate_plan(plan_file: Path) -> None:
    result = subprocess.run(
        ["lamin", "evolve", "validate", "--all-plans", str(plan_file)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert result.returncode == 0, result.stdout + result.stderr
