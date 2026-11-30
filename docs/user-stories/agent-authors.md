# An agent drafts a schema change in a customer fork

The lab asks its coding assistant, “Record when a sample arrives. Our old samples should still work, and RNA should reuse the same field.” This is an editing task in the fork. The requested output is a patch, a small example, and evidence a maintainer can review. [Minimal LIMS](../use-cases/minimal-lims.md) · [Bulk RNA-seq](../use-cases/bulk-rna-seq.md)

## From request to patch

1. The assistant reads the fork's manifest and the Samples plan. It finds `collected_on` and checks the distinction with the lab. A sample can be collected on Monday and received on Wednesday. The lab wants the first intake date for each biological sample.
2. It follows the existing `sample` export into the bulk recipe and identifies Samples as the owner. It proposes an optional date feature, `received_on`, on that sheet. If repeat receipts become important, a separate receipt record would preserve the history.
3. It edits the owning plan in a working branch, preserving its identifier. It adds an example with different collection and receipt dates and keeps a second sample whose intake date is unknown. The latter must load with the field omitted. Previously collected dates supply no evidence for filling historical receipt dates.
4. It runs proposed `just check minimal-lims` and `just check bulk-rna-seq`. For the upgrade test it loads the old fixture under the prior revision, records the sample UID, then applies the proposed revision to that disposable instance. The old sample should keep its UID, and the matrix should still be discoverable from that sample.
5. It gives the maintainer a diff, the tests it actually ran, and a short explanation of the assumption about first receipt. A connected preview is a separate action requiring the intended target and access. The maintainer can use the normal deployment workflow when ready. [Fork maintenance journey](maintainer-extends.md)

## What makes this repeatable

The fork could provide a short `AGENTS.md` pointing to its manifest, authoring conventions, and test entry points. An ownership listing and a reverse dependency lookup would show which recipes import Samples. The agent should list the recipes it tested and any remaining consumers, so a maintainer can see the extent of the upgrade evidence.

**Evaluation idea.** Present a second request that says “track every receipt of an aliquot.” A good agent should discuss an event sheet and an aliquot link. That one wording change makes a single optional date on Samples lose information.
