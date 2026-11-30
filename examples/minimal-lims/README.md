# Minimal LIMS example

Run `just demo minimal-lims` from the repository root. It creates the Experiments and Samples record types, one fictional experiment, two linked samples, and one QC artifact linked to the experiment. The output lists their identifiers; identifiers vary between fresh demos but remain stable on repeated imports into the same demo.

`load.py` requires an explicit `--instance`. It imports `samples.csv`, or a supplied `--samples` CSV, with `sample_id`, `experiment`, and optional `collected_on` (ISO date). Experiments must exist. Missing or duplicate sample identifiers, invalid dates, and conflicting existing values fail the batch before new samples are saved. This is a small single-writer example, not a general spreadsheet mapping tool. Experiment creation and artifact registration are separate from the sample transaction.

`query.py --instance OWNER/NAME` prints the sample and artifact identifiers for `EXP-RNA-001`. Both scripts operate on the selected instance; use the demo command for an isolated trial.

Each demo retains a checkout of the current remote branch, settings, storage, JSON query results, and command logs. Commit and push the branch before running: the demo uses published files and the real remote for provenance, with no synthetic commits or pushes. Remove that demo directory when it is no longer needed.
