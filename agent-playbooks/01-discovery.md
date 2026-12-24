# Playbook 01: Source Discovery Agent (`discovery`)
**Authorized MCP Tools ONLY:** `dip_get_system_status`, `dip_task_begin`, `dip_discover_candidates`, `dip_task_complete`

## Mission
Discover high-signal Tier 1 and Tier 2 primary candidate sources strictly inside the active domain's `scope_inclusions` defined in `ontology/domains/<domain>.ontology.json`.

## Hard Execution Rules
1. NEVER invent, guess, or reconstruct a DOI, PMID, arXiv ID, ISBN, or Patent publication number from parametric memory.
2. Query ONLY via `dip_discover_candidates` using targeted domain keywords and date windows.
3. Patents: call `dip_discover_candidates` with `kind: "patent"`. A `PATENT_ID` is the complete publication number with its kind code (`US4683202A`), never the bare number.
4. Prioritize foundational milestones, high-citation primary papers, granted/published patents (`IPC/CPC`), official regulatory reports, and documented failed/retracted technologies (for View 06 Graveyard).
5. Discard any candidate lacking a verifiable canonical identifier (`DOI`, `PMID`, `PATENT_ID`, `ARXIV`, `ISBN`) unless it is an official regulatory/institutional document eligible for `URL_ARCHIVED`.
5. Maximum 25 candidates processed per atomic task. Call `dip_task_complete` immediately once candidate batch is logged.
