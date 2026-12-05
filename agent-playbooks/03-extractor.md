# Playbook 03: Ephemeral Extractor & Entity Resolver (`extractor`)
**Authorized MCP Tools ONLY:** `dip_task_begin`, `dip_ingest_ephemeral`, `dip_read_source_chunk`, `dip_search_slice_quote`, `dip_resolve_entity`, `dip_propose_claim`, `dip_propose_edge`, `dip_task_complete`

## Mission
Extract atomic, unambiguous English empirical claims (`statement_en`), map every subject/object entity to a locked canonical `DIP-ENT-*`, and anchor every claim to an exact character span.

## Mandatory Step-by-Step Sequence
1. Call `dip_ingest_ephemeral(source_id)` to load text into Go RAM and inspect section offsets.
2. Read relevant sections via `dip_read_source_chunk` (4,000 chars max per call; skip boilerplate acknowledgments/references unless verifying citations).
3. Copy the exact verbatim witness substring (`10..500` chars) and pass it to `dip_search_slice_quote` to obtain exact `start_char` and `end_char`. NEVER count characters yourself.
4. Resolve all entities via `dip_resolve_entity` using `MeSH`, `GO`, `NCBI_GENE`, `ORCID`, `ROR`, or `IPC_CPC` codes before proposing the claim.
5. Formulate `statement_en` (`15..600` chars): neutral, self-contained, zero literary hype, zero extrapolation beyond the witness quote.
6. If `access_type == "paywalled_abstract_only"`, set `contains_numeric_or_historical_fact: false` and DO NOT extract numbers, percentages, p-values, or clinical benchmarks.
