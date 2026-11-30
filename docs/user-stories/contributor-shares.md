# A contributor brings a reusable idea upstream

A customer tracks vials of biologic lots in its fork. Another lab asks for the same capability. Sam, who maintains the local plan, wants to contribute the reusable part while keeping the customer's inventory and deployment history in its own repository. [Biologics inventory and characterization](../use-cases/biologics.md)

## From customer request to reusable contribution

1. Sam follows the catalog to Biologics and reads its **Containers** option. He checks whether an existing plan owns lot identity. His proposed example should answer “Can I list the vials from one lot and find each vial's current location?”
2. He starts a branch from the public upstream revision and copies the reusable declarations into it. The proposed plan imports the existing lot identity and adds a Containers sheet with a barcode, lot link, and current location. He writes the fixture using fictional barcodes and locations.
3. He adds an example with one lot and two vials. He documents when a location field suffices and when a team needs a dated movement history. Reviewers can now assess both the model and the boundary of the contribution.
4. His PR links the question to the plan, documentation, and fixture. He lists the dependency on Biologic lots, gives the option its own catalog entry, and shows the example query. Customer manifests, inventories, and per-instance locks belong in the customer's deployment repository.
5. After release, Sam previews adoption against a disposable copy of the existing setup. He checks whether the published plan would create a second owner for the same Containers sheet. If it would, he keeps the deployed plan and prepares an explicit ownership migration. For a new lab, selecting Containers should bring in its lot dependency automatically.

## Tools this journey needs

Provide a contribution guide with one accepted example, a scaffold for a genuinely new plan, and a PR template that asks who owns each shared entity. A proposed `just check biologics` should exercise the original inventory example. A second test should select Containers, load two vials, and return both barcodes from the same lot lookup.

**Done when** a second lab can reproduce the vial lookup from public materials and adopt Containers without selecting unrelated plans. Executable examples follow the pattern already used in Lamin's use-case repository. [Lamin use cases](https://github.com/laminlabs/lamin-usecases)
