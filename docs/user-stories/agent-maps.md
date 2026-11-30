# An agent maps an unfamiliar spreadsheet onto a recipe

A data steward gives an assistant the headings `Tube`, `Study`, `Collection date`, and `RIN` with three synthetic rows. “Can we import this into Minimal LIMS? Tell me what I need to resolve.” The deliverable is a reviewable mapping that the steward can reuse for the next file. [Minimal LIMS](../use-cases/minimal-lims.md)

## How the agent would work

1. Read the selected recipe at the fork's revision, its sample fixture, and any documented local extensions. Record which sheet owns each candidate field.
2. Propose a mapping at column level. Label each match as supported, conditional on a domain answer, or missing from the selected schema. Include the evidence and the smallest question that resolves each uncertainty.

   | Source | Proposed interpretation | Evidence or decision needed |
   | --- | --- | --- |
   | `Collection date` | `Samples.collected_on` | The guide defines a date. Confirm that it means collection and how to read a value such as `03/04/2026`. |
   | `Tube` | Candidate sample ID | Does each code identify biological material or a vial drawn from it? Multiple vials per sample need an aliquot model. |
   | `Study` | Unresolved | A study code could identify a project. Obtain the mapping to the required experiment. |
   | `RIN` | No field in the starter | If the steward confirms this is an RNA integrity number, ask what was measured and whether repeat values matter. Keep the source column for a possible measurement extension. |

3. Draft the mapping with unresolved fields marked. Once the steward supplies the experiment mapping, run the proposed `just check-import minimal-lims intake.csv mapping.yml` on the synthetic rows. Try one unknown experiment and capture its row number and the failed link. Correct the reference and rerun the same input.
4. Return the mapping, the fixture revision, both check results, and the steward's decision for every source column, including fields held back from import. The steward can reuse the mapping for a target-specific preview. [Data steward journey](steward-imports.md)

## Tools and evaluation

The checker should expose each target field's type, required links, and row-level errors. Reports should identify the reference set used to resolve links. Accept headers and invented values so the steward can share the mapping and error report upstream without including customer rows.

**Done when** the steward can review every source column, rerun the same check, and see why a mislabeled study code fails. An evaluation fixture in which two tubes belong to the same sample will expose an agent that guesses identity from headings alone.
