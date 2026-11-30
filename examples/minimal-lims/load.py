"""Load the fictional Minimal LIMS fixture into an explicitly selected instance."""

import argparse
import csv
from datetime import date
from pathlib import Path


def load_samples(ln, path: Path) -> None:
    """Check the whole batch before writing new samples; reject conflicting retries."""
    from django.db import transaction

    sample_type = ln.Record.get(name="Samples", is_type=True)
    experiment_type = ln.Record.get(name="Experiments", is_type=True)
    pending = []
    seen = set()
    with path.open(newline="") as stream:
        for line, row in enumerate(csv.DictReader(stream), start=2):
            identifier = row["sample_id"]
            if not identifier or identifier in seen:
                raise ValueError(
                    f"Row {line}: missing or duplicate sample ID {identifier!r}"
                )
            seen.add(identifier)
            experiment = ln.Record.get(name=row["experiment"], type=experiment_type)
            raw_date = row.get("collected_on", "")
            collected = date.fromisoformat(raw_date) if raw_date else None
            existing = ln.Record.filter(name=identifier, type=sample_type).one_or_none()
            if existing is not None:
                values = existing.features.get_values()
                if (
                    values.get("experiment") != experiment.name
                    or values.get("collected_on") != collected
                ):
                    raise ValueError(f"Row {line}: conflicting values for {identifier}")
            else:
                pending.append(
                    ln.Record(
                        type=sample_type,
                        features={
                            "sample_id": identifier,
                            "experiment": experiment,
                            "collected_on": collected,
                        },
                    )
                )
    with transaction.atomic():
        for record in pending:
            record.save()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--instance", required=True)
    parser.add_argument(
        "--samples", type=Path, default=Path(__file__).with_name("samples.csv")
    )
    args = parser.parse_args()
    import lamindb_setup

    lamindb_setup.connect(args.instance)
    import lamindb as ln

    ln.track("ld6txM5qLGh9", key="examples/minimal-lims/load.py", path=__file__)
    experiment_type = ln.Record.get(name="Experiments", is_type=True)
    experiment = ln.Record.filter(
        name="EXP-RNA-001", type=experiment_type
    ).one_or_none()
    if experiment is None:
        experiment = ln.Record(
            type=experiment_type, features={"experiment_id": "EXP-RNA-001"}
        ).save()
    load_samples(ln, args.samples)
    artifact = ln.Artifact(
        Path(__file__).with_name("qc-summary.csv"),
        key="minimal-lims/qc-summary.csv",
        description="Fictional QC summary for the Minimal LIMS example",
    ).save()
    artifact.features.add_values({"experiment": experiment})

    ln.finish()


if __name__ == "__main__":
    main()
