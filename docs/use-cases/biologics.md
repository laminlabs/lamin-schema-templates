# Biologics inventory and characterization

**Which lot was measured, what value was reported, and where is the source report?** Start with a material catalog, a lot register, and a small measurement sheet. This recipe can stand alone. A team that also uses Minimal LIMS can attach a characterization measurement to its experiment. [Minimal LIMS](minimal-lims.md)

## Entities and relationships

| Entity | What the plan would create | What one loaded row means |
| --- | --- | --- |
| **Biologics** | A sheet indexed by `biologic_id`, with a required display name and material class, such as antibody or reference protein. | One cataloged material. Its identity persists across shipments and lot changes. |
| **Biologic lots** | A sheet indexed by an internal `lot_id`, with a required typed `biologic` link. Allow supplier, printed lot code, and receipt date. | One physical lot of one material. Use the internal ID for links because suppliers can reuse a printed lot code. |
| **Measurement types** | A sheet indexed by measurement code, with a display name and expected reporting unit. The proposed characterization plan includes a mass concentration term with reporting unit mg/mL. | One defined quantity. A fork can add term definitions for the measurements it wants to compare. |
| **Characterization measurements** | A sheet with a measurement ID, one lot, one measurement type, a numeric reported value, a reported unit, and a method or method version. Include a link to the source **Artifact**. | One observation on one lot. Replicates receive separate measurement IDs and can refer to the same report. |

The inventory plan owns materials and lots. The characterization plan imports the lot link and owns measurement types and observations. The loader retains the reported value and unit from the source artifact. A comparison across lots should convert compatible units to the reporting unit and flag incompatible ones. [Lamin typed records and schemas](https://docs.lamin.ai/manage-records)

## Modeling options

- **Inventory only.** Select Biologics and Biologic lots if the customer's immediate question is “what do we have?”. Add the measurement sheets when users start comparing material or lot attributes.
- **Vendor catalog and containers.** A supplier name and catalog number on a lot can cover a small inventory. Add **Supplier products** if one material is purchased under several catalog numbers. Add **Containers** if staff need vial-level quantities and locations. Several containers can share one lot.
- **Certificates or detailed assay data.** For a certificate archive, link report artifacts directly to lots. For a few routinely queried values, use the measurement sheet. For dense instrument outputs, keep the full data in an artifact and record selected summary values with their method and units.

## Example load

Load fictional material `BIO-01` and two lots. One certificate reports 1 mg/mL and the other 1,000 µg/mL. Looking up the material should find two lots and both certificates. A concentration comparison should show equal values in mg/mL while preserving each certificate's original value and unit.
