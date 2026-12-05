# Show the available commands.
default:
    @just --list

# Install the pinned environment.
install:
    uv sync --locked

# Combine recipes; optionally pass --instance OWNER/NAME.
[positional-arguments]
compose +args:
    uv run --locked python -m scripts.compose "$@"

# Destroy the recipe's plans on each configured instance.
destroy-recipe recipe:
    uv run --locked python -m scripts.destroy_recipe {{quote(join(invocation_directory(), recipe))}}
