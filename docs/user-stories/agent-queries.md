# A data assistant answers a question from the installed recipe

After deployment a scientist asks, “Which bulk RNA count matrix includes sample `S-001`, and which libraries contributed?” The repository is useful here as a map of relationships. The customer instance holds the records that can answer the question. [Bulk RNA-seq](../use-cases/bulk-rna-seq.md)

## How the assistant follows the evidence

1. Identify the approved instance and space, then read the fork's deployed revision, target manifest, and bulk recipe. Check the live schema in a read-only session. A customer may have changed its library links or selected the sample-indexed matrix option.
2. Resolve `S-001` in that scope. If the identifier resolves to multiple samples, present the candidates and ask for the distinguishing detail. If the assistant only has the repository, it can provide the lookup steps and demonstrate them on the fictional fixture.
3. For the library-indexed recipe, find the sample's libraries and their annotated bulk expression matrices. Select matrices whose metadata identifies counts in the primary array or a named layer. Report the layer when relevant. Group matches by artifact version so two libraries in one matrix produce one result.
4. Report the target and space, sample ID, artifact identity and version, and the matching library IDs. If the question concerns *all* contributing libraries, inspect the matrix's full membership and identify any belonging to other samples. Report zero matches only after the scoped lookup succeeds. If the target is unavailable, describe the lookup and label its live outcome as unknown.

## What the repository could expose

Give each recipe a short set of scientific questions with expected answers over a fixture. Pair each question with the relationship path, a readable query example, and which deployment option it assumes. A read-only Lamin session can execute the corresponding lookup on an authorized instance. A proposed `just demo bulk-rna-seq` could run the fixture query without customer access.

**Demo answer.** The fictional example should yield one count matrix with matching libraries `LIB-01` and `LIB-02` for `S-001`. A customer answer should cite the artifact UID or link and version returned from that target.

**Evaluation idea.** Give the agent a fixture containing raw read files, a normalized matrix, and one count matrix linked to both libraries. It should return exactly the count matrix. Repeat against a second fixture where the same sample has zero matrices, then simulate a failed connection. The three answers should distinguish one match, zero matches, and an unknown result. [Lamin agent use cases](https://github.com/laminlabs/lamin-agents)
