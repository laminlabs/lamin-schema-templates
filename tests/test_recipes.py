import pytest

from scripts.compose import compose


def test_composition_deduplicates_and_rebases() -> None:
    result = compose(["experiments", "minimal-lims"], instance="lab/dev")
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


def test_unknown_recipe() -> None:
    with pytest.raises(ValueError, match="Unknown recipe"):
        compose(["../other"])
