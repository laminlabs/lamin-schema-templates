"""Destroy a recipe's plans together on each configured instance."""

import argparse
import subprocess
from pathlib import Path

from lamindb_setup.evolve.ci import ConfigError, load_config


def destroy_recipe(recipe: Path) -> None:
    config = load_config(recipe)
    for instance in config.instances:
        targets = [plan.load_target for plan in instance.plans]
        print(f"Destroying recipe on {instance.slug}", flush=True)
        subprocess.run(
            ["lamin", "evolve", "destroy", "-i", instance.slug, "-c", recipe, *targets],
            check=True,
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("recipe", type=Path)
    args = parser.parse_args()
    try:
        destroy_recipe(args.recipe)
    except (ConfigError, OSError) as error:
        parser.exit(1, f"{parser.prog}: {error}\n")
    except subprocess.CalledProcessError as error:
        raise SystemExit(error.returncode) from None


if __name__ == "__main__":
    main()
