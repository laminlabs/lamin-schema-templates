# A review agent explains a proposed release

A customer PR changes Samples to require `received_on`. Its author says the new intake form always supplies a date. The reviewer wants to know what happens to older rows and whether an RNA recipe also uses the sheet.

## Evidence the agent would gather

1. Read the PR diff, the owning plan, its exported types, and the plan lists for the affected targets. Record the exact commit under review. The change applies to the shared Samples sheet, so it can affect both Minimal LIMS and Bulk RNA-seq. [Minimal LIMS](../use-cases/minimal-lims.md) · [Bulk RNA-seq](../use-cases/bulk-rna-seq.md)
2. In disposable CI, try a new sample with a receipt date and an old-format sample that omits it. Rehearse the upgrade on a copy of the old fixture. Capture whether the change can be applied and whether each input validates. A new validation rule can affect imports even when existing rows remain readable.
3. Read the target-specific preview and check its commit against the current PR head. The proposed `just preview lab/development` would produce one for development. If the target has supplied a permitted count of rows missing the field, include its scope and timestamp. Otherwise mark the live impact as unknown.
4. Attach a finding to the field. If the old input fails, link that failure and recommend keeping the field optional while the lab assesses how to handle missing historical dates. State which consumers and targets the reviewer actually checked.

## Tools and follow-on jobs

The review workflow should publish the commit, target, affected plans, fixture results, and preview as a report the reviewer can cite. The agent can work with that report and disposable tests. A customer release workflow with deployment access handles apply. [Maintainer journey](maintainer-extends.md)

- **Drift triage.** If a new field appears directly in a live instance, compare the live observation with the declared plan and the last applied state. Identify the likely owner and draft the reconciliation choices for a maintainer.
- **Upstream update scouting.** On a new template release, intersect the upstream changes with the fork's selected plans and local edits. Report which upstream changes are relevant and suggest one upgrade fixture for each overlap.

**Done when** the maintainer can reproduce the finding and see which target was checked. An evaluation with a stale preview should prompt the agent to request a fresh one for the current commit.
