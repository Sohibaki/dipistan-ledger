# Playbook 08: High-Volume Stratified Ingestion & Anti-Noise Protocol (`batch-ingestion`)
**Status:** STANDARD PRODUCTION METHODOLOGY (battle-tested across 1,800+ Tier-1 Open Access papers in Genomics, Genetics, and Synthetic Biology)  
**Scope:** Public, auditable scientific methodology for scaling a published `Field` (`DIP-ENT-*`) by 100–600+ primary papers per wave **without bypassing any MCP guardrail, NLI check, B1–B4 binding rule, or Human Gate (1–4)**.  
**Authorized MCP Roles & Tools:** Uses the exact role-isolated MCP tools defined in Playbooks 01–05 (`evaluator`, `extractor`, `anomaly_hunter`). NEVER edits `ledger/*.jsonl` or `compiled-shards/*` directly.

---

## Why This Playbook Exists
Playbooks `01-discovery.md` through `03-extractor.md` specify the atomic single-task contract (up to 25 candidates per discovery task). When expanding an entire scientific branch by **300–600+ primary papers**, naïve single-query loops suffer from:
1. **Topical skew** (over-sampling one fashionable subtopic while ignoring foundational mechanisms, methods, and clinical/industrial milestones).
2. **Cross-disciplinary homonym pollution** (e.g., solid-state physics `"strain engineering"` colliding with microbial `"strain engineering"` in Synthetic Biology).
3. **Token burn** (dumping entire 50 KB JATS XML papers into an LLM context window instead of bounded pre-screening + exact MCP character-span verification).
4. **Silent contract errors** (numeric gene symbols triggering `RED_HUMAN_GATE2`, missed hedge markers triggering `B1` refusals, or malformed `Black Swan` review windows).

This playbook encodes the deterministic 5-stage workflow and field-tested lessons learned so any AI agent can execute high-volume waves cleanly on the first try.

---

## Stage 1 — Stratified 20-Pillar Discovery & Deduplication
1. **Partition the Field into 15–20 Balanced Scientific Pillars:** Before issuing any API query, map the target `Field` into ~20 distinct thematic pillars covering:
   - Foundations, history, and seminal methodologies
   - Core experimental and computational platforms
   - Translational, clinical, industrial, or ecological applications
   - Biosafety, ethics, failure modes, and containment (critical for View 06 Graveyard & View 07 Black Swans)
2. **Query Open-Access Primary Literature APIs (Tier 1 Priority):**
   - Query **Europe PMC** (`OPEN_ACCESS:Y`, `HAS_FT:Y`, `SRC:MED` / `SRC:PMC`) and/or **OpenAlex** (`is_oa:true`, `type:article`, `has_doi:true`) per pillar with an over-fetch factor of `~1.3x` (e.g., ~800–850 candidates to yield 650+ clean XML downloads).
   - **Prefer JATS/NLM Full-Text XML:** The engine's ephemeral ingestion natively parses JATS/NLM XML and plain text (PDF/EPUB are rejected per `ADR-E015`). Confirm PMCID / OA XML availability during discovery.
   - **Pre-Filter Retractions Early:** Exclude papers marked `Retracted Publication` unless explicitly targeting View 06 (`06-graveyard-contradictions`).
3. **Strict Ledger Deduplication BEFORE Fetching:**
   - Load existing `canonical_id` values (`DOI`, `PMID`, `ARXIV`) from `ledger/sources.jsonl` (case-insensitive normalized) and remove all already-registered identifiers before downloading anything.
   - Also deduplicate across pillars so every candidate appears at most once.

---

## Stage 2 — Parallel Primary-Text Fetch & SHA-256 Verification
1. **Fetch via the Engine CLI (Never Hand-Download Scraped HTML):**
   - Always fetch candidate papers through the engine's official `fetch-source` command so the ephemeral inbox file is produced by the exact normalization pipeline that `dip_register_source` and `dip_ingest_ephemeral` hash against.
   - Run bounded parallel workers (4–8 workers) with polite retry/backoff; expect ~95–99% hit rate on verified Europe PMC OA candidates.
2. **Record Exact Fetch Manifest:** Keep a scratch manifest mapping each `doi`/`pmcid` to its fetched `inbox_file`, `total_chars`, title, journal, publication year, and pillar tag. Never commit scratch manifests or full-text XMLs to `dipistan-ledger`.

---

## Stage 3 — Batched Registration via MCP `evaluator`
1. **Use Official `evaluator` Role in Atomic Batches (50–100 sources per task):**
   - Open an MCP session (`dip_task_begin` with `role: "evaluator"`), register each verified OA source via `dip_register_source`, and close with `dip_task_complete` so each batch creates a clean atomic commit in `dipistan-ledger`.
2. **Respect the 100-Point Rubric Deterministically:**
   - `credibility_score` MUST equal the exact integer sum of `doc_index_score` + `publisher_neutrality` + `methodology_quality` + `reproducibility` + `recency`.
   - Set `access_type: "open_access"` (or `"local_legal_ephemeral"` when verified in inbox) ONLY when full text was genuinely fetched and verified. Never fabricate scores or claim full-text access for abstract-only items.
3. **Respect Human Gate 1:** Any source routed to `workspace/gate1_sources_queue.json` (Tier 3, borderline score, or unverifiable scheme) MUST remain queued for human review in Studio. Never force or bypass Gate 1.

---

## Stage 4 — Anti-Noise Quote Pre-Screening, Claim/Entity/Edge Extraction & Black Swans
Do **NOT** dump hundreds of raw XML files into an LLM prompt. Use a two-step filter:

### 4A. Mechanical Pre-Screening (Zero-Token Scan)
- Scan the fetched XMLs locally to select 3–4 candidate verbatim sentences per pillar (60–80 shortlist candidates total) that meet ALL of these criteria:
  - Length `60–380` characters, complete grammatical sentence from Abstract/Introduction/Results/Discussion (skip Acknowledgments, Funding, Author Contributions, References, Figure legends).
  - Contains no raw citation markers (`[1]`, `(Smith et al., 2020)`), broken XML tags, or truncated ellipses.
  - **Modality Hygiene (B1):** If drafting an `asserted` (`GREEN_AUTO`) claim, prefer declarative factual sentences free of epistemic hedge markers (`may`, `might`, `could`, `suggests`, `indicates`, `potential`, `preliminary`, `putative`, `promises`, `appears`, `tends`). If the source sentence IS hedged, you MUST declare `modality: "suggested"` (or `"hypothesised"`), supply `modality_marker` offsets, and preserve the hedge in `statement_en`.
  - **Numeric / Symbol Hygiene (ADR-0027):** Remember the engine detects numeric claims with regex `[0-9%]` over `statement_en`. Even gene/tool names containing digits (`Cas9`, `Sc2.0`, `p53`, `CRISPR-Cas12a`) trigger `contains_numeric_or_historical_fact: true` and the Two-Source / Red-Lane numeric rules! When authoring single-source qualitative mechanism claims intended for `GREEN_AUTO`, keep `statement_en` free of stray digits/percents (or supply two independent Tier-1 sources when recording quantitative/numeric facts).

### 4B. Mandatory Cross-Disciplinary Anti-Noise Visual Audit (CRITICAL LESSON LEARNED)
- **NEVER blindly feed pre-screened quotes to MCP `extractor`!**
- A human or agent MUST visually inspect every shortlisted `(pillar, title, journal, verbatim_quote)` before extraction and reject **homonym false positives**.
  - *Real Incident Caught in Wave-600 Synthetic Biology:* Searching `"strain engineering"` returned two condensed-matter physics papers on *crystal lattice strain engineering* (`PMC6379394`, `PMC7680797`) that passed every mechanical regex check. Visual audit caught and excluded both before a single claim was proposed.
- Verify that each kept paper genuinely belongs to the target `Field` and that its quote is unambiguous without surrounding paragraphs.

### 4C. Exact MCP Extraction (`extractor`)
1. **Resolve Entities First (`dip_resolve_entity`):** Register/resolve key technologies, methods, and concepts using allowed namespaces for the node type (`MeSH`, `GO`, `HGNC`, `ENSEMBL`, `NCBI_GENE`, `IPC_CPC`, `ORCID`, `ROR`).
2. **Anchor Every Quote via Engine RAM (`dip_ingest_ephemeral` → `dip_search_slice_quote`):** NEVER count character offsets manually. Always obtain exact `(start_char, end_char, document_hash)` from `dip_search_slice_quote`.
3. **Bind Claims to the Target Field Entity (`object_entity_ids`):**
   - **Domain = owner of the Field (CRITICAL, ADR-0061):** Run every MCP task under the `domain_id` that owns the target Field (`field_slugs` in `ontology/domains/<slug>.ontology.json`). The engine refuses a claim citing a Field of another domain (`ERR_DOMAIN_FIELD_MISMATCH`) or of no active domain (`ERR_FIELD_DOMAIN_UNMAPPED`). If the owning domain is still `GATE4_LOCKED`, STOP and ask the human to approve its draft at Gate 4; never file the work under another domain such as `DIP-DOM-GENOMICS`.
   - **Single-study figures (ADR-0062):** a number from one paper is registered with `evidence_scope: "single_study"` and a statement that names it as one study's result ("In a 2024 study, ..."). Never present a single paper's figure as settled fact.
4. **Construct Clean Span-Anchored Assertions (`B1–B4`):**
   - `predicate_span.surface` must match the exact source verb at its offsets; never strengthen an associational verb (`associated`, `correlates`) into causation (`B4`).
   - Every named argument surface (`arguments[].surface`) must appear verbatim at its source span AND its proper names/symbols must appear in `statement_en` (`B3`).
   - Never span across a clausal boundary (`but`, `while`, `whereas`, `however`, `;`, or competing-figure `and`) inside one assertion (`B2`).
   - Write neutral, self-contained `statement_en` strictly entailed by the quote so both forward (`>= 0.88`) and reverse (`>= 0.10`) DeBERTa-v3-large NLI pass cleanly (`GREEN_AUTO`).
5. **Link Knowledge Graph Edges (`dip_propose_edge`):** Add verified empirical edges (e.g., `BASED_ON`, `INHIBITS`, `EXTENDS`) citing at least one verified claim that names at least one of the two endpoint entities (`ADR-E053`).

### 4D. Field-Scoped Black Swans & Graveyard (`anomaly_hunter`)
- For every major wave in a field, check whether the ingested Tier-1 literature documents a genuine **Black Swan** (`high_impact`, `low_probability`, `retrospective_explainability`) backed by `>= 1` Tier-1 source and `>= 2` measurable `trigger_signs`.
- Submit via `dip_propose_special` with:
  - `record.record_type: "black_swan"` (the discriminator lives *inside* `record`, NOT as a top-level `kind` field)
  - `field_ids: ["<active-or-retired-Field-DIP-ENT-id>"]` (and optional `domain_id`)
  - `last_reviewed_at`: RFC3339 UTC timestamp (e.g. `"2026-12-18T02:09:00Z"`)
  - `next_review_at`: RFC3339 UTC timestamp **strictly within 30 days** of `last_reviewed_at` (`ERR_REVIEW_WINDOW` otherwise).

### 4E. Ephemeral Inbox Copyright Cleanup (MANDATORY)
- Immediately after extraction completes, delete all temporary full-text `.xml` files fetched for the wave from the engine's ephemeral `.tmp/inbox/`.
- **Preserve Human Gate-1 Files:** NEVER blindly wipe `.tmp/inbox/` — preserve any human-staged `.html` or `.pdf` files awaiting Gate 1 review.

---

## Stage 5 — Deterministic Cross-Repo Release Handshake
Follow the strict 3-repository isolation order (`AGENTS.md` Section 0):
1. **Compile, Sign & Sync** from `dipistan-engine`: run `dipistan pipeline` with the offline Ed25519 private key and `--web ..\dipistan-web\public\data`, then verify `validate-schemas` and `verify-manifest`.
2. **Commit & Push `dipistan-ledger` FIRST:** Update `.agent-state/PROGRESS_LOCK.json`, verify `git status` shows ZERO private/secret/XML files, commit `compiled-shards/`, `manifest.json`, `manifest.sig`, and push `origin main`.
3. **Verify, Build, Commit & Push `dipistan-web` SECOND:** Run all 5 mandatory CI gates (`lint`, `test:unit`, `build` with canonical `NEXT_PUBLIC_SITE_URL`, `test:smoke`, `test:a11y`), update `PROGRESS_LOCK.json`, commit, and push `origin main`.
4. **Deploy & Verify Live:** Publish the built static export, run `dipistan doctor` (confirm `10/10 OK` and `working trees clean (3 isolated repos)`), and verify HTTP `200 OK` on the updated field page, knowledge graph, and live `meta.json`.
