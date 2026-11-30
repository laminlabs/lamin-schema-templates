# Lamin schema templates
This repository provides reusable schema plans for setting up and managing LaminDB instances. Fork the repository, choose the plans that fit your use case, and combine them to get started. Continue building on your fork to adapt and maintain your schema as your data model evolves.

## Usage

Install [uv](https://docs.astral.sh/uv/) and [just](https://just.systems/), then clone your fork and enter its directory.

```sh
just install
source .venv/bin/activate
lamin login
```

Replace `my/instance` below with an existing instance you can access.

### Apply a plan

Apply an individual plan directly to your instance:

```sh
lamin evolve apply -i my/instance plans/plan_experiments.py:experiments
```

### Compose recipes

Combine one or more recipes into a configuration for your instance:

```sh
just compose experiments minimal-lims --instance my/instance > my-recipe.yml
```

Save generated configurations at the repository root: their plan paths are relative to that directory. Composition preserves recipe order and removes duplicate plan targets. Without `--instance`, it uses the placeholder `your-org/development`. Composing writes a configuration; it does not change the instance.

### Apply a recipe

Apply the plans in your generated configuration:

```sh
lamin evolve ci apply -c my-recipe.yml
```

## Plans and recipes

- `plans/plan_experiments.py:experiments`: experiment identifiers, optional titles, and a typed experiment link.
- `plans/plan_samples.py:samples`: sample identifiers, an experiment link, and an optional collection date; depends on the experiment plan.
- `recipes/experiments.yml`: the experiment plan alone.
- `recipes/minimal-lims.yml`: experiments and samples together.

To add a recipe, add a YAML configuration under `recipes/` following these examples. List prerequisites before dependent plans. Recipes are combined by listing their names in `just compose`; recipe files do not recursively include other recipes.

`just` lists the available commands: `install` and `compose`. Schema operations use the native `lamin evolve` CLI. Applying plans creates instance-specific lock files; keep those in your customer fork. This template repository ships no instance locks; `uv.lock` pins the Python environment.

## Test plans

```sh
uv run pytest tests/plans
```

The test runs `lamin evolve validate --all-plans` on each `plans/**/plan_*.py` file and checks that it succeeds. Validation runs offline: no instance, credentials, pushed commits, or generated lock files are needed.

Run `uv run pytest` for both plan validation and recipe composition tests.
