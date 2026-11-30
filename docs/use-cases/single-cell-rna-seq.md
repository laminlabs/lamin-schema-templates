# Single-cell RNA-seq

**Which datasets contain cells from a particular sample, and how were those cells annotated?** Select Experiments, Samples, Sequencing libraries, and RNA reference, then add the single-cell schema. Bulk RNA-seq is a sibling recipe and can be added independently. [Minimal LIMS](minimal-lims.md) · [Shared RNA definitions](bulk-rna-seq.md)

## Entities and relationships

| Entity | What the plan would define or reuse | Meaning in a loaded dataset |
| --- | --- | --- |
| **Sample and library** | Import the typed `sample` and `library` links. The starter uses one biological sample per library. | A sample can have several libraries. Each cell observation resolves to one source library, which also identifies its sample. |
| **Cell observations** | An `obs` schema with a unique observation key, `cell_barcode`, a required `library` link, and an optional `cell_type`. | One row per cell in AnnData. A barcode can recur in another library. Build the observation key from library ID and barcode for the starter. |
| **Genes** | Reuse the stable gene ID axis and dataset-level organism, identifier system, and annotation release. Gene symbols can be display columns. | One `var` row per measured gene. Compare the declared reference releases before joining two datasets by gene ID. |
| **Single-cell expression dataset** | A composite **Schema** for an AnnData **Artifact** that brings the observation and gene schemas together. Reuse native **Run** for processing history. | Store counts and cell annotations in the artifact. A native **Collection** can group multiple curated artifacts for joint discovery. |

The loader resolves the distinct libraries in `obs` and writes them to the shared `contributing_libraries` artifact annotation. Teams can find candidate files by sample, then filter the cells in each file. In a pooled library, the cell-level assignments determine which cells belong to the sample.

## Modeling options

- **Pooled libraries.** When several samples share one library, introduce a **Library members** sheet with one row per library–sample pair. In a fork already using the starter, backfill memberships from existing libraries before relaxing the required single-sample link. Record the demultiplexed sample assignment per cell and give unresolved or ambiguous assignments an explicit status.
- **Raw or annotated data.** Keep cell type optional for a raw count matrix. An annotated profile can require a cell-type term from a declared ontology source and version. Record the annotation run so later reannotation is traceable. [Lamin single-cell example](https://docs.lamin.ai/scrna)
- **Internal atlas or external submission.** For an internal collection, start with the fields above. For CELLxGENE submission, select a specific CELLxGENE schema version and validate its additional fields and controlled values. [Lamin CELLxGENE curation guide](https://docs.lamin.ai/cellxgene-curate)

## Example load

Load one synthetic AnnData file with libraries `SC-LIB-01` and `SC-LIB-02`, from `S-001` and `S-002` respectively. Both contain barcode `BC01`. The file should be discoverable from either sample, and the two cells should have distinct observation keys. Repeat the barcode within one library to test detection of a duplicate key.
