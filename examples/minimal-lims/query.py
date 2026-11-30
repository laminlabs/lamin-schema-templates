"""Find samples and artifacts belonging to the fictional experiment."""

import argparse
import json
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--instance", required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    import lamindb_setup

    lamindb_setup.connect(args.instance)
    import lamindb as ln

    experiment_type = ln.Record.get(name="Experiments", is_type=True)
    sample_type = ln.Record.get(name="Samples", is_type=True)
    experiment = ln.Record.get(name="EXP-RNA-001", type=experiment_type)
    samples = ln.Record.filter(
        ln.Feature.get(name="experiment") == experiment, type=sample_type
    )
    artifacts = ln.Artifact.filter(records=experiment)
    result = {
        "instance": args.instance,
        "experiment": experiment.name,
        "samples": dict(samples.order_by("name").values_list("name", "uid")),
        "artifacts": dict(artifacts.order_by("key").values_list("key", "uid")),
    }
    rendered = json.dumps(result, indent=2)
    print(rendered)
    if args.output:
        args.output.write_text(rendered + "\n")


if __name__ == "__main__":
    main()
