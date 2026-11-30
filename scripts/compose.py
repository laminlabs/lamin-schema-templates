"""Combine recipe configurations into a configuration relative to the repo root."""

import argparse
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def compose(recipes: list[str], instance: str = "your-org/development") -> dict:
    targets = []
    available = {path.stem: path for path in (ROOT / "recipes").glob("*.yml")}
    for recipe in recipes:
        if recipe not in available:
            raise ValueError(
                f"Unknown recipe {recipe!r}. Available: {', '.join(sorted(available))}"
            )
        config = available[recipe]
        document = yaml.safe_load(config.read_text())
        for target in document["instances"][0]["plans"]:
            path, separator, name = target.partition(":")
            plan = (config.parent / path).resolve()
            if not plan.is_file():
                raise ValueError(f"Missing plan in {recipe}: {path}")
            target = plan.relative_to(ROOT).as_posix() + separator + name
            if target not in targets:
                targets.append(target)
    return {"project_root": ".", "instances": [{"slug": instance, "plans": targets}]}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("recipes", nargs="+")
    parser.add_argument("--instance", default="your-org/development")
    args = parser.parse_args()
    try:
        config = compose(args.recipes, args.instance)
    except ValueError as error:
        parser.error(str(error))
    print(yaml.safe_dump(config, sort_keys=False), end="")


if __name__ == "__main__":
    main()
