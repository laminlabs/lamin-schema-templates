from pathlib import Path
from unittest.mock import call, patch

import pytest

from scripts.destroy_recipe import destroy_recipe


@pytest.fixture
def recipe(tmp_path: Path) -> Path:
    (tmp_path / "experiments.py").touch()
    (tmp_path / "samples.py").touch()
    folder = tmp_path / "my recipes"
    folder.mkdir()
    recipe = folder / "test.yml"
    recipe.write_text(
        """\
project_root: ..
instances:
  - slug: lab/first
    plans: [../samples.py:samples, ../experiments.py]
  - slug: lab/second
    plans: [../experiments.py]
"""
    )
    return recipe


def test_destroy_groups_targets_by_instance(recipe: Path, tmp_path: Path) -> None:
    experiments = str(tmp_path / "experiments.py")
    samples = f"{tmp_path / 'samples.py'}:samples"
    destroy = ["lamin", "evolve", "destroy", "-i"]
    with patch("scripts.destroy_recipe.subprocess.run") as run:
        destroy_recipe(recipe)

    assert run.call_args_list == [
        call([*destroy, "lab/first", "-c", recipe, samples, experiments], check=True),
        call([*destroy, "lab/second", "-c", recipe, experiments], check=True),
    ]
