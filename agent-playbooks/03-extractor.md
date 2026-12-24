# Playbook 03: Ephemeral Extractor & Entity Resolver (`extractor`)
**Authorized MCP Tools ONLY:** `dip_task_begin`, `dip_ingest_ephemeral`, `dip_read_source_chunk`, `dip_search_slice_quote`, `dip_resolve_entity`, `dip_propose_claim`, `dip_propose_edge`, `dip_propose_field`, `dip_task_complete`

## Mission
Extract atomic, unambiguous English empirical claims (`statement_en`), map every subject/object entity to a locked canonical `DIP-ENT-*`, and anchor every claim to an exact character span.

## Mandatory Step-by-Step Sequence
1. Call `dip_ingest_ephemeral(source_id)` to load text into Go RAM and inspect section offsets.
2. Read relevant sections via `dip_read_source_chunk` (4,000 chars max per call; skip boilerplate acknowledgments/references unless verifying citations).
3. Copy the exact verbatim witness substring (`10..500` chars) and pass it to `dip_search_slice_quote` to obtain exact `start_char` and `end_char`. NEVER count characters yourself.
4. Resolve all entities via `dip_resolve_entity` using `MeSH`, `GO`, `NCBI_GENE`, `ORCID`, `ROR`, or `IPC_CPC` codes before proposing the claim.
5. Formulate `statement_en` (`15..600` chars): neutral, self-contained, zero literary hype, zero extrapolation beyond the witness quote.
6. If `access_type == "paywalled_abstract_only"`, set `contains_numeric_or_historical_fact: false` and DO NOT extract numbers, percentages, p-values, or clinical benchmarks.
7. From a patent, write what the document claims or describes ("A 1987 US patent describes ..."), never that the invention works. No performance figure without an independent non-patent source. Write "patent application" when `document_kind` is `patent_application`. Do not quote the background section as if it described this invention. Every such claim waits at the Patent Gate. Link the technology to its inventor or original assignee with `PATENTED_BY`, citing the patent in `source_refs`.
8. To place a field of science in the tree (SPEC-05), call `dip_propose_field` with a lowercase slug and the canonical English label. It enters the Gate 2 queue; a human decides, and only then may you cite the field id in a `dip_propose_edge`. Never invent a parent: a taxonomy edge needs at least one supporting claim, and a field with no sourced parent stays a root.
