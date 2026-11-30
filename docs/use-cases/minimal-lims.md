# Minimal LIMS

**Which samples and result files belong to an experiment?** Start with an Experiments sheet and a Samples sheet. The Experiments plan can stand alone. The Samples plan imports its experiment link, and assay plans can then reuse the same samples. [Lamin records guide](https://docs.lamin.ai/manage-records)

## Plans to apply

The [Minimal LIMS recipe](../../recipes/minimal-lims.yml) is a native `lamin evolve ci` configuration. It selects the [Experiments plan](../../plans/plan_experiments.py) and the [Samples plan](../../plans/plan_samples.py). Samples imports the experiment link from Experiments.

From the repository root, validate both plans offline:

```sh
lamin evolve --project-root . validate plans/plan_experiments.py plans/plan_samples.py
```

To preview the changes against your development instance, replace `your-org/development` in the recipe and run:

```sh
lamin evolve ci plan --config recipes/minimal-lims.yml
```

Plan paths in the recipe are relative to `recipes/`. If you move the configuration to the repository root as `lamin_schemas.yml`, set `project_root: .` and change each `../plans/` prefix to `plans/`.

## Entities and relationships

| Part of the recipe | What applying the plan would create or reuse | What the lab would enter |
| --- | --- | --- |
| Experiments | An **Experiments** sheet with a schema indexed by `experiment_id` (text), an optional `experiment_title` (text), and a reusable `experiment` feature that points to an Experiments record. | One row per experiment. Keep its ID stable when the title changes. Several samples and files can refer to the same row. |
| Samples | A **Samples** sheet indexed by `sample_id` (text), with one required `experiment` link and an optional `collected_on` date. Export a typed `sample` feature for other plans. | One row per biological sample. The starter assumes each sample first enters the register under one experiment. |
| Result files | The two plans already provide the annotation features. Use Lamin's existing **Artifact** registry for files. | Register each file and link it to its experiment. Add the sample link when the file describes one sample. An experiment summary can cover several samples. |

A sheet is a record type with a schema. Applying these plans would create the definitions. The demo loader supplies the rows and file. It should resolve IDs in the intended sheet and space, reuse an exact match on a repeat import, and flag a conflict if the same sample ID is assigned a different experiment. This lets a steward correct the mapping before an existing sample changes.

## Modeling options

- **Reusable specimens.** The direct experiment link is enough for one-off samples. If archived material participates in several experiments, add an **Experiment samples** sheet with one row per participation. Put experiment-specific roles and time points there. When adopting this model, backfill existing links before changing their meaning.
- **Aliquots and storage.** Add an **Aliquots** sheet when staff need to distinguish two tubes from the same sample. Each aliquot gets a barcode and a parent sample. A location field covers current inventory. A **Movements** sheet also preserves location history.
- **Experiment conditions.** Add a condition field or an assay-specific treatment sheet when a study needs one. Observational experiments can use the same core. A native Lamin **Project** can group several experiments when the lab wants project-level reporting.

## Example load

Load `EXP-RNA-001`, samples `S-001` and `S-002`, and an experiment-level artifact named `qc-summary.csv`. Load the same fixture twice. The lookup should still return two samples and one summary. The benchmark can generate larger batches against these same sheets. Four recipes build on the sample identities. [Bulk RNA-seq](bulk-rna-seq.md) · [Single-cell RNA-seq](single-cell-rna-seq.md) · [Genetics and variants](genetics-and-variants.md) · [Spatial imaging](spatial-imaging.md)
