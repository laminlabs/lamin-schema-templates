import json
import subprocess
import sys

import pytest

from scripts.compose import compose
from scripts.demo import demo_environment, run_demo


def test_composition_deduplicates_and_rebases():
    result = compose(["minimal-lims", "minimal-lims"], instance="lab/dev")
    assert result == {
        "project_root": ".",
        "instances": [
            {
                "slug": "lab/dev",
                "plans": [
                    "plans/plan_experiments.py:experiments",
                    "plans/plan_samples.py:samples",
                ],
            }
        ],
    }


def test_unknown_recipe():
    with pytest.raises(ValueError, match="Unknown recipe"):
        compose(["../other"])


def test_minimal_lims(tmp_path, recipe):
    destination = run_demo(recipe, tmp_path)
    result = json.loads((destination / "repeated.json").read_text())
    assert set(result["samples"]) == {"S-001", "S-002"}
    assert list(result["artifacts"]) == ["minimal-lims/qc-summary.csv"]

    # A valid new row before a conflicting existing row must not partially import.
    conflicting = destination / "conflicting.csv"
    conflicting.write_text(
        "sample_id,experiment,collected_on\n"
        "S-NEW,EXP-RNA-001,2026-06-03\n"
        "S-001,EXP-RNA-001,2026-07-01\n"
    )
    rejected = subprocess.run(
        [
            sys.executable,
            f"examples/{recipe}/load.py",
            "--instance",
            "anonymous/templates-demo",
            "--samples",
            str(conflicting),
        ],
        cwd=destination / "project",
        env=demo_environment(destination),
        capture_output=True,
        text=True,
        timeout=180,
    )
    assert rejected.returncode != 0
    assert "conflicting values for S-001" in rejected.stdout + rejected.stderr
    after = destination / "after-conflict.json"
    subprocess.run(
        [
            sys.executable,
            f"examples/{recipe}/query.py",
            "--instance",
            "anonymous/templates-demo",
            "--output",
            str(after),
        ],
        cwd=destination / "project",
        env=demo_environment(destination),
        capture_output=True,
        text=True,
        timeout=180,
        check=True,
    )
    assert json.loads(after.read_text()) == result
