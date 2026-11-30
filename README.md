# Lamin schema templates

This repository is being designed for teams that want to choose a starting schema and then manage it in their own Git repository. A **plan** declares objects such as the Samples sheet and its features. A **recipe** combines plans to answer a question, such as which samples and files belong to an experiment.

Minimal LIMS is runnable: two plans, a fictional sample import, queries, and isolated integration checks. Other recipes, hosted demos, and `check-import` remain designs. [Minimal LIMS recipe](recipes/minimal-lims.yml) · [Design summary](docs/design-summary.md) · [Build guide](docs/build-guide.md)

## Try Minimal LIMS

Install Git, [uv](https://docs.astral.sh/uv/), and [just](https://just.systems/). From this repository:

```sh
just install
just demo minimal-lims
just check minimal-lims
```

The environment uses Python 3.14 and pinned public development revisions of Lamin's native `evolve` API. `uv` can download the required Python version. Installation requires network access; the demo may also make anonymous Lamin Hub metadata requests. No customer instance or credentials are needed.

Commit and push changes before running the demo; it uses the published branch, including in customer forks.

The demo creates its own SQLite instance, settings, storage, and a checkout of the current remote branch under `.local/demos/`. It applies the plans, imports fictional samples and a QC file, and prints their identifiers. It repeats the import to check identity stability and verifies that the resulting schema preview is empty. Logs are retained alongside the demo. See the [example](examples/minimal-lims/README.md).

## Adopt the plans

```sh
just compose minimal-lims > lamin_schemas.yml
```

Edit the generated instance slug, review the plans, and commit them in your fork. Recipe manifests explicitly list prerequisites in dependency order; composition preserves that order and removes duplicate plan targets. It does not infer dependencies or resolve conflicting definitions.

For an existing instance, `just preview your-org/development` invokes the native `lamin evolve ci plan` command using `lamin_schemas.yml`. Authentication and instance access must already be configured. Applying changes remains an explicit native Lamin operation after review.

There is no separately distributed Python library or custom schema CLI. `just` provides a few entry points over repository scripts and Lamin's native commands. Run `just` to list them. CI is manual-only (`workflow_dispatch`); pushes and pull requests do not trigger it. The workflow runs formatting, linting, and the isolated Minimal LIMS integration test, including rejection of a conflicting import without partial sample creation.

Instance schema locks belong in customer forks; none are shipped with these templates. Demo locks stay under ignored `.local/`. `uv.lock` is committed to reproduce the tooling environment.

## Find a use case

| I want to… | Start here |
| --- | --- |
| Find the samples and files from an experiment | [Minimal LIMS](docs/use-cases/minimal-lims.md) |
| Trace a count matrix to its libraries and biological samples | [Bulk RNA-seq](docs/use-cases/bulk-rna-seq.md) |
| Find a cell-by-gene dataset and trace its cells to their libraries | [Single-cell RNA-seq](docs/use-cases/single-cell-rna-seq.md) |
| Find variant callsets for a sample and identify their reference assembly | [Genetics and variants](docs/use-cases/genetics-and-variants.md) |
| Trace an image or segmentation mask to its tissue section | [Spatial imaging](docs/use-cases/spatial-imaging.md) |
| Find which material lot produced a reported measurement | [Biologics](docs/use-cases/biologics.md) |
| Find what a project promised and which files have been delivered | [Project management](docs/use-cases/project-management.md) |
| Follow a partner relationship across contacts and meetings | [Collaborations and CRM](docs/use-cases/collaborations-and-crm.md) |

## How people would use the repository

| If you are… | Follow this story |
| --- | --- |
| A scientist seeing a link for the first time | [Evaluate a recipe in the browser](docs/user-stories/scientist-evaluates.md) |
| An engineer setting up a customer instance | [Choose a repository and deploy the first recipe](docs/user-stories/engineer-adopts.md) |
| A data steward bringing the first sample sheet | [Try an import and resolve mismatched fields](docs/user-stories/steward-imports.md) |
| A maintainer of an active customer fork | [Add Bulk RNA-seq to a live Minimal LIMS deployment](docs/user-stories/maintainer-extends.md) |
| A contributor with a reusable idea from a fork | [Contribute a model and example upstream](docs/user-stories/contributor-shares.md) |

## How an AI agent could help

| Give the agent a job | What you should get back |
| --- | --- |
| [Choose a recipe](docs/user-stories/agent-advises.md) | A selection with its dependencies, assumptions, and one question that could change the choice. |
| [Map a spreadsheet](docs/user-stories/agent-maps.md) | A column mapping with uncertain matches called out and evidence from a synthetic trial import. |
| [Author a schema change](docs/user-stories/agent-authors.md) | A reviewable change to the owning plan, an example, and results from testing both old and new records. |
| [Review a release](docs/user-stories/agent-reviews.md) | A target-specific explanation of the diff and its consequences for existing data. |
| [Answer a question using an installed recipe](docs/user-stories/agent-queries.md) | A result grounded in the customer's deployed schema, with record and artifact references. |

