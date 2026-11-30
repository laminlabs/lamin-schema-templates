# Build the first release

The local repository already has a catalog, eight use-case designs, and ten user stories. The first release milestone is a customer installing Minimal LIMS, then adding Bulk RNA-seq while preserving the samples already in its instance. The paths and `just` commands below are proposed implementation targets.

1. **Establish the upstream repository.** Start from this local Git repository. Choose a license that permits customer reuse, commit the guides and license, then create `laminlabs/lamin-schema-templates` on GitHub, add it as the remote, and push the initial branch.

2. **Prove the tools install.** Pin compatible releases or publicly accessible revisions of LaminDB, its setup package, and the schema CLI in `pyproject.toml` and `uv.lock`. From a clean clone, validate a plan and apply it to a disposable SQLite instance. Write the working install and CLI commands in the README.

3. **Write the first two plans.** In `plans/`, give Experiments and Samples separate Python plans with stable identifiers. Samples imports the experiment link and exports the sample link. Validate both offline. Applying them to an empty instance should create the sheet definitions. [Minimal LIMS model](use-cases/minimal-lims.md)

4. **Make recipe selection inspectable.** Under `recipes/`, register Minimal LIMS with its guide, example, and implementation status. Have `just compose minimal-lims` emit a standard `lamin_schemas.yml` with a target placeholder. Resolve the plan order from the declared dependencies. Use iFox's instance-to-plan mapping as a reference. [iFox manifest](https://github.com/laminlabs/ifox-managed-lamin-schemas/blob/main/lamin_schemas.yml)

5. **Build the demo and its test together.** Under `examples/minimal-lims/`, add one experiment, two samples, one summary file, a loader, and the lookup. Wire `just demo minimal-lims` to a disposable instance. In `tests/`, load the fixture twice and assert two samples and one file. Reassign an existing sample ID to another experiment and verify that the loader flags the conflict. Use the same schema and loader for the larger load example. [First import](user-stories/steward-imports.md)

6. **Prove composition on existing data.** Add the shared Sequencing libraries and RNA reference plans, then the Bulk RNA-seq plan. Compose both recipes and check each prerequisite appears once. In CI, upgrade a prior Minimal LIMS revision holding one sample and a customer-defined field. Verify its original UID and field value, two contributing libraries, and exactly one count matrix. [Upgrade walkthrough](user-stories/maintainer-extends.md)

7. **Rehearse customer deployment.** Add `just check <recipe>` for offline validation and isolated tests, and `just preview <target>` for a read-only diff. In a customer test repository, apply the reviewed commit to the named instance. Retain per-instance locks beside their plans, including successful plans' locks after a partial failure. Verify an empty preview from a fresh checkout after successful deployment. Keep instance locks out of the upstream catalog. Document both public and private adoption paths. [Adoption walkthrough](user-stories/engineer-adopts.md)

8. **Publish what passes.** Rerun the advertised commands from a clean clone, tag the tested revision, and link a browser demo or illustrated walkthrough for each runnable recipe. Point agents to the same catalog. Test one ambiguous column mapping and one query with a known answer. Next, build Project management and CRM independently and test their optional link. [Design summary](design-summary.md)
