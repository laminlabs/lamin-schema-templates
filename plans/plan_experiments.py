"""Define the experiment register and the link other plans can reuse."""

from __future__ import annotations

from lamindb_setup import evolve as se

PLAN_TRANSFORM_STEM_UID = "5NK2FJnZm25k"


class ExperimentExports(se.PlanExports):
    sheet: se.Sheet
    experiment: se.Feature


@se.create_plan
def experiments(ctx: se.PlanContext, exports: ExperimentExports) -> None:
    import lamindb as ln

    class Experiment(se.SchemaModel):
        schema_config = se.SchemaConfig(
            name="Experiment registration", index="experiment_id"
        )

        experiment_id: se.Feature[str]
        experiment_title: se.Feature[str | None] | None

    sheet = se.Sheet("Experiments", schema=Experiment.schema)
    exports.sheet = sheet
    exports.experiment = se.Feature(
        "experiment",
        dtype=se.get_dtype(se.CatDType[ln.Record, se.RecordCat(type__uid=sheet.uid)]),
        nullable=False,
    )
