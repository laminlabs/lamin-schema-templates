# An agent helps a scientist choose a recipe

A scientist shares the repository link with a chat assistant. “We already have a partner CRM. We want to find the datasets for each research milestone. Which plans should we take?” The assistant can answer from the public catalog.

## How the interaction should work

1. The agent reads the catalog at the selected repository revision. It follows the Project management and CRM guides to compare their record ownership and example queries. Native Projects already connect to artifacts. The Project management recipe adds milestones and expected deliverables. [Project management](../use-cases/project-management.md) · [Collaborations and CRM](../use-cases/collaborations-and-crm.md)
2. It asks, “Do you need to see a promised dataset before the file is delivered?” The scientist says yes. Each expected dataset therefore needs a Deliverable that exists while its output artifact is still empty. A team interested only in completed files grouped by project could start with native project-to-artifact links.
3. It proposes keeping contacts in the existing CRM. If users need to navigate from a project to the partner system, it suggests an external reference as a possible fork customization and identifies that customization separately from the published recipe.
4. It hands the engineer a selection, the revision it read, and an example acceptance query. The scientist can correct the assumptions before anyone creates an instance. [Engineer adoption story](engineer-adopts.md)

## What the repository could expose

A catalog entry should identify the recipe, source guide, implementation status, and plans that own its entities. Once plans exist, the proposed `just compose project-management` should resolve their dependencies from the declarations used by the fork. Until then, the assistant can return the design and mark deployment as pending implementation.

**Example handoff.** Use Project management with Milestones and Deliverables. The existing CRM continues to own contacts. Create two expected deliverables for one milestone and attach a file to one. The outstanding-deliverables query should return exactly the other one.

**Evaluation idea.** Give an agent two prompts that differ only in whether the team tracks future deliveries. Score the selected entities, the reason for selecting them, and whether the answer cites the catalog revision. That tests judgment even when both answers are short.
