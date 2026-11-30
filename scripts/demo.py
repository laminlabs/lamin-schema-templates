"""Run a recipe in an isolated local SQLite instance and retain its files."""

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

from scripts.compose import ROOT, compose


def demo_environment(destination: Path) -> dict[str, str]:
    env = {
        key: value
        for key, value in os.environ.items()
        if not key.startswith(("LAMIN_", "GIT_")) and key != "PYTHONPATH"
    }
    env.update(
        {
            "LAMIN_SETTINGS_DIR": str(destination / "settings"),
            "LAMIN_CACHE_DIR": str(destination / "cache"),
            "PYTHONPATH": str(destination / "project"),
            "GIT_TERMINAL_PROMPT": "0",
        }
    )
    return env


def run_demo(recipe: str, destination: Path | None = None) -> Path:
    config = compose([recipe], instance="anonymous/templates-demo")
    example = ROOT / "examples" / recipe
    if not (example / "load.py").is_file():
        raise ValueError(f"Recipe {recipe!r} has no runnable example yet")
    if destination is None:
        demos = ROOT / ".local" / "demos"
        demos.mkdir(parents=True, exist_ok=True)
        destination = Path(tempfile.mkdtemp(prefix=f"{recipe}-", dir=demos))
    destination = destination.resolve()
    destination.mkdir(parents=True, exist_ok=True)
    project = destination / "project"
    # Use the real published source and its provenance, including in customer forks.
    remote = subprocess.check_output(
        ["git", "remote", "get-url", "origin"], cwd=ROOT, text=True
    ).strip()
    branch = subprocess.check_output(
        ["git", "branch", "--show-current"], cwd=ROOT, text=True
    ).strip()
    if not branch:
        raise ValueError("Run the demo from a named, pushed branch")
    subprocess.run(
        ["git", "clone", "--single-branch", "--branch", branch, remote, str(project)],
        check=True,
        timeout=180,
        env=demo_environment(destination),
    )
    local_head = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True
    ).strip()
    remote_head = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=project, text=True
    ).strip()
    if local_head != remote_head:
        raise ValueError("Push the current branch before running the demo")
    (project / "lamin_schemas.yml").write_text(yaml.safe_dump(config, sort_keys=False))
    env = demo_environment(destination)
    logs = destination / "logs"
    logs.mkdir()

    def run(label: str, command: list[str]) -> None:
        print(f"{label}…", flush=True)
        result = subprocess.run(
            command, cwd=project, env=env, capture_output=True, text=True, timeout=180
        )
        (logs / f"{label}.log").write_text(result.stdout + result.stderr)
        if result.returncode:
            raise RuntimeError(
                f"{label} failed. See {logs / (label + '.log')}\n"
                f"{result.stdout[-2000:]}{result.stderr[-3000:]}"
            )

    cli = [sys.executable, "-m", "lamin_cli"]
    for number, target in enumerate(config["instances"][0]["plans"]):
        run(f"validate-{number}", [*cli, "evolve", "validate", target])
    run(
        "init",
        [
            *cli,
            "init",
            "--name",
            "templates-demo",
            "--storage",
            str(destination / "storage"),
        ],
    )
    run(
        "apply",
        [*cli, "evolve", "ci", "apply", "--instance", "anonymous/templates-demo"],
    )
    load = [
        sys.executable,
        f"examples/{recipe}/load.py",
        "--instance",
        "anonymous/templates-demo",
    ]
    query = [
        sys.executable,
        f"examples/{recipe}/query.py",
        "--instance",
        "anonymous/templates-demo",
    ]
    run("load", load)
    first = destination / "first.json"
    run("query", [*query, "--output", str(first)])
    run("reload", load)
    repeated = destination / "repeated.json"
    run("query-repeated", [*query, "--output", str(repeated)])
    if json.loads(first.read_text()) != json.loads(repeated.read_text()):
        raise RuntimeError("Repeated import changed the fixture's identities")
    targets = config["instances"][0]["plans"]
    run(
        "preview",
        [
            *cli,
            "evolve",
            "plan",
            *targets,
            "--instance",
            "anonymous/templates-demo",
            "--fail-on-diff",
        ],
    )
    print(repeated.read_text())
    print(f"Demo files and logs: {destination}")
    return destination


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("recipe", choices=["minimal-lims"])
    args = parser.parse_args()
    try:
        run_demo(args.recipe)
    except (
        ValueError,
        RuntimeError,
        subprocess.TimeoutExpired,
        subprocess.CalledProcessError,
    ) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
