# A data steward brings the first sample sheet

Dev gives Jo the development target and the deployed Minimal LIMS revision. Her intake spreadsheet has headings `Tube`, `Study`, and `Collection date`. Jo wants to find three new samples through their experiment and reuse the mapping for the next intake batch. [Minimal LIMS](../use-cases/minimal-lims.md)

## What Jo reads and tries

1. Jo opens the recipe's entity table and proposed example CSV side by side. The guide says one Samples row represents biological material. She checks with the lab whether `Tube` identifies that material or one of several physical aliquots.
2. In a fictional three-row trial, each tube identifies one sample. Jo maps `Tube` to `sample_id` as text, retaining leading zeroes, and maps the date to `collected_on`. She records that `Study` holds a project code. She supplies the required experiment link from the intake register.
3. She checks the trial against the local demo references. If a label fails, the report identifies the source row, value, expected type, and reference set. She can fix the mapping or fixture and rerun it without changing customer records.
4. She previews the actual intake file against development. If the intake register names a new experiment, she registers it there and previews again. She resolves any sample ID that already exists with different data before writing the batch.
5. She imports the three approved rows, then looks them up through the experiment. A repeat preview should show three existing identical samples and zero additions. She saves the mapping with the recipe revision. If a later batch contains several tubes from one sample, she sends that example to the maintainer for an aliquot design decision.

## Proposed tools and outcomes

| Tool | Expected behavior |
| --- | --- |
| Example CSV and mapping form | Show a complete row alongside its destination fields, required columns, and expected date format. Let Jo save the mapping. |
| `just check-import minimal-lims intake.csv mapping.yml` | Check file shape and values locally. Resolve links against the supplied demo reference set and state which reference set was used. |
| Target-aware import preview | Repeat identity checks against the selected development instance. Show records to create, skip, or flag for conflicting values before writing. |

**Done when** Jo can retrieve the expected samples, repeat the import without creating duplicates, and reproduce any model gap using a small fictional example. An agent could help draft the mapping while Jo retains the decisions about row identity. [Agent mapping story](agent-maps.md)
