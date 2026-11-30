# The best ideas for Lamin schema templates

**Build Minimal LIMS first, then add Bulk RNA-seq to the same instance.** The first recipe should answer “Which samples and files belong to this experiment?” The second should find a count matrix from a sample the lab already registered. Together they demonstrate why a customer would keep the repository after setup. [Minimal LIMS](use-cases/minimal-lims.md) · [Bulk RNA-seq](use-cases/bulk-rna-seq.md)

| Part of the design | Idea worth keeping |
| --- | --- |
| **Modeling** | Give each shared entity one owning plan. Samples owns sample identity. Both RNA recipes import the same library register. Project management and CRM can stand alone and meet at Lamin's native Project. [Single-cell RNA](use-cases/single-cell-rna-seq.md) · [Projects](use-cases/project-management.md) · [CRM](use-cases/collaborations-and-crm.md) |
| **Discovery and loading** | Use the same fictional experiment in the browser, local demo, and tests. A scientist can find two samples and one summary. A steward can reload the file and get the same result. The load benchmark can exercise the same schema with more rows. [Scientist](user-stories/scientist-evaluates.md) · [Data steward](user-stories/steward-imports.md) |
| **Customer ownership** | Ship reusable plans upstream. The customer selects plans in its instance manifest and retains the generated per-instance locks in its deployment repository. Test upgrades with an existing sample so a change that loses its UID or a customer-defined value fails before deployment. [First deployment](user-stories/engineer-adopts.md) · [Schema upgrade](user-stories/maintainer-extends.md) |
| **AI assistance** | Give agents the catalog, declared dependencies, and example queries that people use. A mapping agent should ask whether “Tube” means a sample or an aliquot. A query agent should report one matrix when two matching libraries lead to the same artifact version. Both behaviors can be tested. [Mapping story](user-stories/agent-maps.md) · [Query story](user-stories/agent-queries.md) |

The same approach makes the other scientific recipes useful. A biologic measurement needs its lot and unit. A joint variant callset needs a mapping from file labels to registered samples. An image mask needs its coordinate frame because two arrays of the same size can still be misaligned. [Biologics](use-cases/biologics.md) · [Genetics](use-cases/genetics-and-variants.md) · [Spatial imaging](use-cases/spatial-imaging.md)

For the next release, demonstrate Project management with an optional CRM link. That gives customers a second starting point independent of lab samples. Keep other recipes listed as designs until their example lookup and at least one realistic failure case run in CI. [Build guide](build-guide.md)
