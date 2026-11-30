# A fork maintainer adds Bulk RNA-seq to an active instance

The lab already tracks samples. Its first count matrix arrives with two libraries prepared from `S-001`. The maintainer, Rae, needs to make that matrix discoverable from the existing sample while preserving the lab's extra intake fields. [Bulk RNA-seq](../use-cases/bulk-rna-seq.md)

## What Rae reads and changes

1. Rae reads the customer's manifest and last deployed revision. She fetches the upstream release containing Bulk RNA-seq and compares its shared dependencies with the Experiments and Samples plans the customer already owns. [Minimal LIMS](../use-cases/minimal-lims.md)
2. On a branch, she imports the new plans and fixture. She adds the missing dependencies to the existing manifest, retains its customer-specific plans, and preserves the identifiers of deployed plans.
3. She rehearses the upgrade in a disposable instance. She applies the old customer revision, loads a sample with the customer's extra intake field, and saves its Lamin UID. Then she applies the proposed revision and loads a matrix against that sample. The acceptance check asserts the original UID, intake value, two linked libraries, and one distinct matrix.
4. She opens a PR with the rehearsal result and a read-only preview for development. The reviewer checks which plans acquire new objects and inspects any changes to previously managed records. Rae applies the reviewed commit to that target. Production gets a separate preview against its own last applied state.
5. She preserves the target's updated locks and checks that a second preview is empty. On customer data she reruns a known sample lookup and verifies its original links. Once the lab imports the first matrix, the same lookup should find it through the two contributing libraries.

## Tools this journey needs

- Proposed `just compose minimal-lims bulk-rna-seq` prints a combined manifest with shared prerequisites listed once. Rae can diff it against her fork.
- Proposed `just check bulk-rna-seq` exercises the fixture. The PR workflow also needs an upgrade test that accepts the prior deployed revision and a representative customer fixture.
- Proposed `just preview lab/development` lists changes to that target. If an apply fails partway, the workflow should identify the completed plans and preserve their updated locks. Rae fixes the failed prerequisite and previews again from the recorded state. If an applied change needs reversing, she reviews a compensating plan against the live instance.

**Done when** an existing sample leads to the new matrix, older records remain readable, and the recorded deployment state matches the target. [AI-assisted release review](agent-reviews.md)
