# Show the available commands.
default:
    @just --list

# Install the pinned environment.
install:
    uv sync --locked

# Print a configuration for the selected recipes, ready to save at the repo root.
compose +recipes:
    uv run --locked python -m scripts.compose {{recipes}}

# Create an isolated local instance, load the example, and show the query result.
demo recipe="minimal-lims":
    uv run --locked python -m scripts.demo {{recipe}}

# Validate plans and run the repeat-import and conflict checks in a fresh instance.
check recipe="minimal-lims":
    uv run --locked ruff check .
    uv run --locked ruff format --check .
    uv run --locked pytest -q --recipe {{recipe}}

# Preview the root configuration against an explicit customer instance.
preview instance:
    uv run --locked lamin evolve ci plan --config lamin_schemas.yml --instance {{instance}}
