# Lamin schema templates

Reusable schema plans for LaminDB. Fork this repository, select or combine recipes, and manage your own plans here.

## Quickstart: apply a plan

Install [uv](https://docs.astral.sh/uv/) and [just](https://just.systems/), then clone your fork and enter its directory.

```sh
just install
source .venv/bin/activate
lamin login
lamin evolve apply -i my/instance plans/plan_experiments.py:experiments
```

Replace `my/instance` with an existing instance you can access. The pinned schema engine requires plans to be committed and pushed before applying. This environment uses Python 3.14 and pinned public Lamin development revisions.

## Compose recipes for a CI job

Compose one or more recipes and select the target instance:

```sh
just compose experiments minimal-lims --instance my/instance > my-recipe.yml
```

Save generated configurations at the repository root: their plan paths are relative to that directory. Composition preserves recipe order and removes duplicate plan targets. Without `--instance`, it uses the placeholder `your-org/development`.

An authenticated CI job can install the environment and apply the generated configuration:

```sh
just install
just compose experiments minimal-lims --instance my/instance > my-recipe.yml
uv run lamin evolve ci apply -c my-recipe.yml
```

With the environment activated, the last command is simply:

```sh
lamin evolve ci apply -c my-recipe.yml
```

`ci apply` applies changes without prompting. Configure access to the target instance in your CI environment. No GitHub Actions workflow is included in this repository.

## Plans and recipes

- `plans/plan_experiments.py:experiments`: experiment identifiers, optional titles, and a typed experiment link.
- `plans/plan_samples.py:samples`: sample identifiers, an experiment link, and an optional collection date; depends on the experiment plan.
- `recipes/experiments.yml`: the experiment plan alone.
- `recipes/minimal-lims.yml`: experiments and samples together.

To add a recipe, add a YAML configuration under `recipes/` following these examples. List prerequisites before dependent plans. Recipes are combined by listing their names in `just compose`; recipe files do not recursively include other recipes.

`just` lists the available commands: `install` and `compose`. Schema operations use the native `lamin evolve` CLI. Applying plans creates instance-specific lock files; keep those in your customer fork. This template repository ships no instance locks; `uv.lock` pins the Python environment.
