# Bulk RNA-seq

**Which libraries contributed to this gene-count matrix, and which biological sample did each come from?** Build on the Experiments and Samples sheets from Minimal LIMS. Add a shared library register and a bulk expression schema. [Minimal LIMS](minimal-lims.md)

## Entities and relationships

| Entity | What the plan would define | How the lab would use it |
| --- | --- | --- |
| **Sequencing libraries** | A shared sheet indexed by `library_id` (text), with a required typed `sample` link. Export a `library` link for each observation and a multi-valued `contributing_libraries` annotation for a matrix. | Register one row per prepared library. Two independently prepared libraries from one sample get distinct IDs. |
| **Bulk expression matrix** | An AnnData artifact schema. Each observation (`obs`) identifies one library in the register. The variable axis (`var`) is indexed by a stable gene identifier. Require dataset metadata for organism, gene identifier system, annotation release, and expression scale. | Save the matrix as one **Artifact**. For a raw-count matrix the scale is “counts”. Record a normalized output as a separate artifact or a documented layer with its own scale. |
| **Reads and processing history** | Reuse the `library` link and native **Artifact**, **Transform**, and **Run** registries. | Associate read files with their library. A tracked quantification run takes those artifacts as inputs and produces the matrix. |

Bulk and single-cell select the same Sequencing libraries and RNA reference plans. The reference plan owns the gene-axis definition, organism, ID system, and annotation release. The bulk loader checks that each axis has unique IDs and every observation resolves to a library, then derives the artifact's `contributing_libraries` from those rows. This enables a sample-to-file lookup without opening every matrix.

## Modeling options

- **File catalog or curated matrix.** A team initially receiving TSVs can register the original artifact with a library manifest. Choose the AnnData schema when users need validated axes or want to compare results across studies. Keep the original TSV as an input to the conversion. [Lamin bulk RNA example](https://docs.lamin.ai/bulkrna)
- **Sample-level or library-level results.** The starter preserves technical replicates as separate rows. For a matrix already aggregated to samples, use a sample-indexed schema and retain the library-to-sample mapping with the aggregation run.
- **Sequencing lanes and reruns.** Several read files can share a library link. Add a **Sequencing runs** or **Lanes** sheet only when instrument run, lane allocation, or repeated sequencing must be queried independently.

## Example load

Register `LIB-01` and `LIB-02` against the existing `S-001`, then save a two-row count matrix. A lookup by sample should find one matrix and two libraries. Change a row to name an unknown library and verify that the loader reports it before registering the new file. [Single-cell RNA-seq](single-cell-rna-seq.md)
