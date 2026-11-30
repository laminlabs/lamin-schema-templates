# Collaborations and CRM

**Who have we worked with at a partner organization, and what follow-up did we agree on?** The starter covers organizations, contacts, and interactions. It can be deployed independently of the lab and project management recipes.

## Entities and relationships

| Entity | What the plan would create | What one loaded row means |
| --- | --- | --- |
| **Organizations** | A sheet indexed by `organization_id` with a required display name and optional external CRM ID. Export an `organization` link. | One partner company, institute, or other organization. Its name may change while its ID stays stable. |
| **Contacts** | A sheet indexed by `contact_id` with a display name, a link to the current organization, and an optional work email. | One external person. Use a stable local or CRM ID so a changed address or a shared inbox does not merge identities. |
| **Interactions** | A sheet indexed by `interaction_id`. Require the date, organization at the time, and a short summary. Allow multiple contact links, an internal owner linked to a native **User**, a next action, and a follow-up date. | One exchange with one partner. The organization recorded on the interaction preserves its history when a contact changes jobs. |

The loader resolves partners and contacts by ID. When importing from several CRMs, qualify an external ID with its source system. Keep contact rows in a customer-selected space and use fictional contacts in the example. [Lamin records guide](https://docs.lamin.ai/manage-records) · [Lamin access permissions](https://docs.lamin.ai/permissions)

## Modeling options

- **Multiple affiliations.** One current organization per contact covers the starter. Add an **Affiliations** sheet with contact, organization, role, start date, and end date for consultants, dual appointments, or historical reporting. Dated interaction rows still identify the partner represented at the meeting.
- **Research collaborations.** Use an optional native **Project** link on an interaction for a simple handoff. Add a **Collaborations** sheet when the partnership itself has an owner, dates, or status. It can link several organizations to a project. Customers using the project management recipe can then follow milestones for the same project. [Project management](project-management.md)
- **Existing CRM or sales pipeline.** If another CRM owns contacts, keep its stable IDs and store only the fields needed to find research work in Lamin. If Lamin will track a sales pipeline, add **Opportunities** with stage, owner, and organization. A follow-up date on a meeting covers a lighter workflow.

## Example load

Load fictional organization `Northfield Research`, contacts `C-01` and `C-02`, and one interaction attended by both. Record “share the project brief” with an owner and follow-up date. Move `C-02` to a second organization. Northfield's history should still show one meeting, its two original participants, and the agreed action.
