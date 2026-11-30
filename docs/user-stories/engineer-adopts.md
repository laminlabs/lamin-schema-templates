# An engineer sets up the first customer instance

Mira hands Dev a Minimal LIMS revision and a pilot limited to newly received samples. Each belongs to one experiment. Dev needs a working development instance and a repository the customer can use for the next change. [Scientist's evaluation](scientist-evaluates.md)

## From referral to first deployment

1. Dev reads the recipe, installs the release's pinned tools, and reproduces the lookup with its fictional records. He confirms the customer has a development instance and that he has access to preview it. [Minimal LIMS](../use-cases/minimal-lims.md)
2. He chooses a home for the customer's plans. A public GitHub fork works for public development. For private customer work, he creates a separate private repository seeded with the template's Git history. In either case he records the upstream revision and keeps an `upstream` remote to fetch later changes. GitHub.com forks of a public repository are public. [GitHub fork visibility](https://docs.github.com/en/pull-requests/reference/forks#visibility-of-forks)
3. He composes the recipe, reviews the Experiments and Samples entries, and saves them under the development target in `lamin_schemas.yml`. He commits and pushes the manifest and plans. The demo loader runs only in its disposable environment.
4. He previews that revision against the named target. If Samples already exists, he compares its identity, fields, and current owner with the plan before deciding how to adopt it. He submits the diff for review and applies the reviewed commit through the customer's proposed release workflow.
5. Dev preserves the generated lock files in the customer's deployment repository at the paths the schema tool reads. He verifies that a fresh checkout can preview the target with those locks and reports no pending changes. The public catalog carries the reusable plan definitions.

## Proposed commands in the customer repository

| Command | What Dev should see |
| --- | --- |
| `just demo minimal-lims` | An isolated, populated instance and the expected experiment lookup. |
| `just compose minimal-lims` | A manifest on standard output listing the selected plans and their prerequisites. |
| `just check minimal-lims` | Offline plan validation followed by an isolated test of the recipe. |
| `just preview lab/development` | A read-only diff against this explicit target. A second preview after apply should be empty. |

**Handoff.** Dev gives the steward the development target, deployed revision, and first import example. She can register the pilot's first real experiment using the selected recipe. [First import](steward-imports.md)
