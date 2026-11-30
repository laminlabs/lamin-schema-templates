# Project management

**Which milestones are due for a project, who owns them, and where are the deliverables?** Use Lamin's native **Project** as the project identity. It already links to members, records, runs, and artifacts, and the same artifact can belong to several projects. This recipe can run on its own or connect to any scientific recipe. [Lamin project organization](https://docs.lamin.ai/organize#annotating-with-projects)

## Entities and relationships

| Entity | What the plan would define or reuse | What a team would enter |
| --- | --- | --- |
| **Project** | Reuse the native registry, project membership, and project-to-artifact links. | One project per initiative, with its name and members. An owner on an individual work item can point to an existing Lamin user. |
| **Milestones** | A sheet indexed by `milestone_id`. Require a title, one `project` link, and a status. Allow a due date and owner. Seed the milestone statuses `planned`, `in progress`, and `complete`. | One checkpoint per row. Several milestones can belong to the same project. Use the typed project feature as the authoritative link for milestone reporting. |
| **Deliverables** | A sheet indexed by `deliverable_id`, with a title, one required milestone, and an optional output **Artifact**. | One expected output. Create it as soon as it is agreed, then link the delivered artifact version when it is ready. Its milestone determines its project. |

The Milestones plan uses native Project. The Deliverables plan imports the milestone link. When the loader attaches an output, it also links that artifact version to the milestone's project, making the file discoverable through the native project listing. The deliverable row identifies which commitment the file satisfies.

## Modeling options

- **Portfolio or work tracking.** Native Projects and artifact links are sufficient for a portfolio of completed work. Select the Milestones sheet for schedules. Add Deliverables when prospective commitments and missing outputs are important.
- **Several projects share one deliverable.** The starter assigns one accountable milestone and lets several native projects link to the output file. Add a **Deliverable assignments** sheet when each project has its own deadline or acceptance decision for the same deliverable.
- **External issue tracker.** Store an external key and URL if another system owns tasks and deadlines. Introduce a local **Tasks** sheet only when the team intends to maintain that detail in Lamin. Agree which system owns status before adding synchronization.

## Example load

Create project `Atlas pilot` and an `in progress` milestone with an owner and a due date of 30 June 2026. Give it two deliverables and attach a report to one. The query for incomplete milestones due by that date should return the owner and the one outstanding deliverable. The native project listing should contain the delivered report. CRM can reuse the same project. [Collaborations and CRM](collaborations-and-crm.md)
