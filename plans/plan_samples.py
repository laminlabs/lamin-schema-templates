"""Define samples belonging to one experiment and export a typed sample link."""

from __future__ import annotations

from datetime import date

from lamindb_setup import evolve as se

from plans.plan_experiments import ExperimentExports, experiments

PLAN_TRANSFORM_STEM_UID = "s7JYZEb8yGuy"


class SampleExports(se.PlanExports):
    sample: se.Feature


@se.create_plan
def samples(
    ctx: se.PlanContext,
    exports: SampleExports,
    experiment_plan: se.Plan[ExperimentExports] = experiments,
) -> None:
    import lamindb as ln

    class Sample(se.SchemaModel):
        schema_config = se.SchemaConfig(name="Sample registration", index="sample_id")

        sample_id: se.Feature[str]
        experiment: se.Feature[
            se.CatDType[
                ln.Record, se.RecordCat(type__uid=experiment_plan.exports.sheet.uid)
            ]
        ] = experiment_plan.exports.experiment
        collected_on: se.Feature[date | None] | None

    sheet = se.Sheet("Samples", schema=Sample.schema)
    exports.sample = se.Feature(
        "sample",
        dtype=se.get_dtype(se.CatDType[ln.Record, se.RecordCat(type__uid=sheet.uid)]),
        nullable=False,
    )
