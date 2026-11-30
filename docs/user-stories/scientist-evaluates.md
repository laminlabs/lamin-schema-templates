# A scientist evaluates a recipe before a lab meeting

A colleague sends Mira the repository link and asks, “Could this replace the spreadsheet we use to find the files for an experiment?” Mira knows the spreadsheet well. She has ten minutes before the meeting and no development environment.

## What Mira reads and does

1. On the repository homepage, she follows “Find the samples and files from an experiment.” She reads the opening question and entity table, then skips to the example load. [Repository homepage](../../README.md) · [Minimal LIMS](../use-cases/minimal-lims.md)
2. She opens the proposed **Explore example** walkthrough at `EXP-RNA-001`. She follows the experiment to samples `S-001` and `S-002`, then opens `qc-summary.csv` from the experiment. A release can start with a captioned walkthrough of this fixture and add a read-only hosted example when available.
3. Mira spots the recipe's main assumption. The next intake batch contains new samples that each belong to one experiment, but the lab also reuses archived material. She and the lab lead agree to pilot the intake batch. Bringing archived specimens into scope will require a decision on the **Experiment samples** membership option.
4. She sends the engineer the recipe revision, the example lookup, and that scope decision. The engineer can now reproduce the demonstration and tell which samples the pilot should accept. [Engineer adoption story](engineer-adopts.md)

## Tools this journey needs

Give each recipe a stable browser link, a small fictional dataset, and a “Try this lookup” instruction with the expected result. Put a copyable local equivalent beside it for a technical colleague. For this recipe the proposed command is `just demo minimal-lims`. It would create an isolated demo, load the same three records and artifact, and print the result of the lookup.

**Done when** Mira can demonstrate the lookup in a browser and explain why the pilot covers the next intake batch and how archived specimens would change the model.
