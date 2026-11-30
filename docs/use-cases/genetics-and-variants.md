# Genetics and variants

**Which variant callsets include a given sample, and which reference assembly was used?** A first version can answer this from file metadata and a sample manifest. Variant calls and genotypes can stay in the VCF or BCF artifact. Lamin's genomic variants example points to the 1000 Genomes instance as a larger reference. [Lamin genomic variants example](https://docs.lamin.ai/genomic-variants)

## Entities and relationships

| Entity | What the plan would define | What the loader would register |
| --- | --- | --- |
| **Samples** | Reuse the sample identities from Minimal LIMS. | One record per biological sample. Its ID can differ from the sample label in a VCF header. [Minimal LIMS](minimal-lims.md) |
| **Reference assemblies** | A sheet indexed by versioned assembly accession, with an organism and a display name. Export a typed `reference_assembly` link. | One row per assembly used by the team. Register the reference file as an artifact when the exact FASTA and its checksum matter. |
| **Callsets** | A sheet indexed by `callset_id` with one required `reference_assembly` and one required link to the VCF or BCF **Artifact**. Allow a companion index artifact. | One row per released callset file in the starter. A new callset release gets its own identity so its inputs and sample membership remain recoverable. |
| **Callset samples** | A membership sheet with required links to callset and sample, plus the exact `file_sample_label`. | One row per sample column. The loader identifies a membership by callset and file label. Different callsets can reuse a label for different samples. |

The schema requires assembly and typed sample links. The loader compares the file's sample header to the manifest and resolves each label in the target instance. For a file with no sample columns, register the assembly and callset with zero members. A generating workflow can record the file's provenance with native **Transform** and **Run**.

## Modeling options

- **One file per sample.** A direct sample feature on the callset is sufficient when this is a lasting input contract. The membership sheet accommodates joint calls and preserves local aliases when files from several providers arrive.
- **Sharded callsets.** If a release spans chromosomes or partitions, point one logical callset at a native **Collection** of shard artifacts. Store the reference and sample manifest once and check that the shard headers agree.
- **Queryable variants.** When users need queries such as “which callsets contain this allele?”, add a normalized variant table keyed by assembly, contig, position, reference allele, and alternate allele. Document coordinate and normalization conventions. Keep per-sample genotypes in a separate table or array if those queries are also required.

## Example load

Register one joint callset whose header labels `A01` and `B01` map to samples `S-001` and `S-002`. Looking up either sample should return the same artifact version and assembly accession. Add an unmapped `C01` column and verify that import reports it before saving any memberships.
