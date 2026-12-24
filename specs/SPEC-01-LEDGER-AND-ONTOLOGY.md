# SPEC-01: Dipistan Immutable Git Ledger, Schemas & Pilot Ontology
**Version:** 2.0.0 (Updated with `.agent-state` & Stateless Governance)  
**Target Repository:** `dipistan-ledger`  
**Database Policy:** ZERO EXTERNAL DATABASE — Git-Backed Append-Only JSONL + Sharded Static JSON  
**Governance:** Bound by `AGENTS.md`

---

## 1. COMPLETE REPOSITORY TOPOLOGY (`dipistan-ledger`)

Every folder below—including agent governance, prompt templates, and deterministic schemas—MUST exist in `dipistan-ledger`:

```text
dipistan-ledger/
├── AGENTS.md                         # Master stateless agent constitution
├── CLAUDE.md                         # Exact copy/symlink to AGENTS.md
├── Makefile                          # Runs local validation, shard compilation & signing
├── .gitignore                        # Blocks *.sqlite, *.parquet, *.pdf, *.onnx, /tmp/*
├── LICENSE-DATA.md                   # CC BY-NC-ND 4.0 (Core Graph & Narratives)
├── LICENSE-BENCHMARK.md              # MIT / CC-BY 4.0 (Golden Eval Dataset & Schemas)
├── manifest.json                     # Cryptographically signed build summary & telemetry
├── manifest.sig                      # Ed25519 detached signature of manifest.json
├── .agent-state/                     # Stateless session continuity & anti-loop lockfiles
│   ├── PROGRESS_LOCK.json
│   ├── TASK_BACKLOG.json
│   └── DECISION_LOG.jsonl
├── agent-playbooks/                  # Versioned, deterministic instructions per agent role
│   ├── 01-discovery.md
│   ├── 02-evaluator.md
│   ├── 03-extractor.md
│   ├── 04-verifier.md
│   ├── 05-anomaly-hunter.md
│   ├── 06-composer.md
│   └── 07-freshness-auditor.md
├── schemas/                          # Strict JSON Schema Draft 2020-12 (additionalProperties: false)
│   ├── event-envelope.schema.json
│   ├── task-event.schema.json
│   ├── source.schema.json
│   ├── patent.schema.json
│   ├── entity.schema.json
│   ├── claim.schema.json
│   ├── edge.schema.json
│   ├── graveyard.schema.json
│   ├── black-swan.schema.json
│   └── narrative-ast.schema.json
├── ontology/
│   ├── core-enums.json               # Locked 10 node types, 12 edge types, 4 evidence tiers
│   ├── glossary.json                 # Controlled multilingual terminology lock (en + future locales)
│   └── domains/
│       └── genomics.ontology.json    # Locked Phase-1 Pilot Domain Ontology (Gate 4 Approved)
├── ledger/                           # IMMUTABLE APPEND-ONLY EVENT LOGS (Single Source of Truth)
│   ├── tasks.jsonl                   # Every atomic task, token count, cost & git commit ref
│   ├── sources.jsonl                 # Source evaluations, hashes, Wayback URLs, retractions
│   ├── patents.jsonl                 # Patent documents: parties, dates, document kind (own shape, ADR-0069)
│   ├── entities.jsonl                # Canonical entities (MeSH, GO, ORCID, ROR, IPC)
│   ├── claims.jsonl                  # Verified claims, char spans, NLI scores, risk triage
│   ├── edges.jsonl                   # Bi-temporal graph edges (valid_from, valid_to, recorded_at)
│   ├── specials.jsonl                # Graveyard & Black Swan structured records
│   └── challenges.jsonl              # Imported GitHub Issue peer-review challenges
├── workspace/                        # Git-persisted staging queues for Human Gates 1-3
│   ├── gate1_sources_queue.json
│   ├── gate2_red_lane_claims.json
│   ├── patent_gate_queue.json
│   └── gate3_narrative_drafts/
│       └── en/
│           └── genomics/
├── narratives/                       # Gate-3 Approved Multilingual Narrative ASTs
│   └── en/
│       └── genomics/
│           ├── 01-history-timeline.json
│           ├── 02-key-figures.json
│           ├── 03-discoveries-inventions.json
│           ├── 04-present-state.json
│           ├── 05-future-trajectories.json
│           ├── 06-graveyard-contradictions.json
│           └── 07-black-swans.json
├── compiled-shards/                  # Lightweight static JSON shards (<5MB each) for Web UI
│   └── genomics/
│       ├── meta.json
│       ├── subgraph.json             # Pre-computed node/edge layout for SVG & WebGL
│       ├── timeline.json             # Cross-domain & domain chronological events
│       ├── claims-index.json         # Keyed by DIP-CLM-* for zero-latency X-Ray lookup
│       └── sources-index.json        # Keyed by DIP-SRC-*
└── benchmarks/                       # Public Open-Source Golden Evaluation Suite (Sponsor Pillar)
    └── genomics-golden-v1.jsonl      # 100-200 calibrated test cases (valid, retracted, contradicted)
```

---

## 2. CONTENT-ADDRESSED DETERMINISTIC IDENTIFIERS

To guarantee **Idempotency** across agent restarts, IDs are derived deterministically via `SHA-256` (lowercase hex):

- **Domain ID:** `^DIP-DOM-[A-Z0-9_]{3,16}$` (Pilot: `DIP-DOM-GENOMICS`)
- **Task ID:** `^DIP-TSK-[0-9]{8}-[0-9]{4}$` (e.g., `DIP-TSK-20261205-0001`)
- **Source ID:** `DIP-SRC-` + first 12 hex chars of `SHA256(canonical_scheme + ":" + normalized_canonical_id)`
- **Entity ID:** `DIP-ENT-` + first 12 hex chars of `SHA256(node_type + ":" + canonical_ref.scheme + ":" + canonical_ref.code)`
- **Claim ID:** `DIP-CLM-` + first 12 hex chars of `SHA256(primary_source_id + ":" + start_char + ":" + end_char + ":" + normalized_statement_en)`
- **Edge ID:** `DIP-EDG-` + first 12 hex chars of `SHA256(from_entity_id + ":" + relation_type + ":" + to_entity_id + ":" + valid_from)`
- **Black Swan ID:** `DIP-SWN-` + first 12 hex chars of `SHA256(domain_id + ":" + normalized_title_en)`

---

## 3. LOCKED ENUMERATIONS (`ontology/core-enums.json`)

- **10 Approved Node Types:** `Concept`, `Technology`, `Person`, `Organization`, `Paper`, `Patent`, `Book`, `WebSource`, `Event`, `Product`.
- **12 Approved Edge Types:** `FOUNDED`, `BASED_ON`, `REPLACED_BY`, `INSPIRED_BY`, `COLLABORATED_WITH`, `CRITIQUED`, `CONTRADICTS`, `PATENTED_BY`, `BUILT_BY`, `REVIVED`, `MADE_EXTINCT`, `ANALYTICAL_LINK`.
- **4 Evidence Tiers:**
  - `1`: Primary (`peer_reviewed_paper`, `patent`, `regulatory_report`, `official_tech_doc`) — Min Credibility Score: `70`.
  - `2`: Authoritative Analysis (`book`, `industry_analysis`) — Min Credibility Score: `70`.
  - `3`: Tier-1 Journalism (`tier1_news`) — Min Credibility Score: `80` + Mandatory Gate 1 Approval.
  - `4`: Signal/Commentary (`expert_commentary`) — Context/Market Signal ONLY; forbidden as primary claim anchor.
- **Claim Lifecycle States:** `draft`, `verified_auto`, `verified_human`, `contested`, `stale`, `retired`.
- **Graveyard States:** `extinct`, `dormant_revived`, `niche_branch`, `retracted`, `contested`.
- **Graveyard Causes:** `technical`, `economic`, `regulatory`, `competitive`, `ethical`.
- **Graveyard Years (ADR-0066, owner-approved 2026-12-23):** If the sources give only a decade or a period for `peak_year` or `decline_year`, the record names that year in `approximate_years` and every page shows it with "c.".

---

## 4. STRICT DATA CONTRACTS & HARD INVARIANTS

Every line appended to `/ledger/*.jsonl` MUST be wrapped in `event-envelope.schema.json`:
```json
{
  "event_id": "evt_20261205T033000Z_9f8e7d",
  "recorded_at": "2026-12-05T03:30:00Z",
  "task_id": "DIP-TSK-20261205-0001",
  "actor": "mcp:claude-code|human:gate1|human:gate2|human:gate3|human:gate4|system:freshness",
  "operation": "REGISTER|UPDATE_STATUS|RETRACT_CASCADE|RECLASSIFY_DOMAINS|CORRECT_SUBJECT",
  "payload": {}
}
```

### 4.1 Source Record Invariants (`source.schema.json`)
- Required fields: `source_id`, `tier` (1..4), `source_type`, `canonical_scheme` (`DOI`, `ISBN`, `ARXIV`, `PMID`, `URL_ARCHIVED`), `canonical_id`, `title`, `publisher`, `pub_year`, `language`, `country`, `credibility_rubric` (`doc_index_score` 0..30, `publisher_neutrality` 0..20, `methodology_quality` 0..20, `reproducibility` 0..15, `recency` 0..15), `credibility_score` (exact sum), `access_type` (`open_access`, `tdm_licensed`, `local_legal_ephemeral`, `paywalled_abstract_only`), `document_hash` (`sha256:...`), `archive_url` (mandatory if `URL_ARCHIVED`), `retraction_check` (`checked_at`, `authority`, `is_retracted`, `retraction_doi`), `status`.
- **Copyright Invariant:** Full text is NEVER stored in `dipistan-ledger`. Only metadata, `document_hash`, and short quotes (`<= 500` chars) are persisted.

### 4.1b Patent Record Invariants (`patent.schema.json`, ADR-0069)
- A patent is not a paper and does not share its record. It lives in `ledger/patents.jsonl` with `document_kind` (`granted_patent`, `patent_application`, `other_publication`), `office`, `inventors`, `original_assignees`, `priority_date`, `filing_date`, `publication_date` and `cpc`. It has no `credibility_rubric`, `credibility_score`, `publisher` or `retraction_check`; `source.schema.json` refuses patents.
- It keeps the `DIP-SRC-*` id, so claims and edges cite it like any other source.
- **Patent Gate:** every patent document, and every claim that rests on patents alone, waits in `workspace/patent_gate_queue.json` for a human, whatever its risk score. Decisions are recorded by `human:patent-gate`. Such a claim carries `evidence_scope: "patent_disclosure"` and lane `RED_PATENT_GATE`; the schema refuses it as `verified_auto`. A claim that also cites a paper goes through the ordinary rules and Gate 2.
- A claim resting on an application MUST call it an application.

### 4.2 Claim & Provenance Invariants (`claim.schema.json`)
- Required fields: `claim_id`, `domains` (array of `DIP-DOM-*`), `claim_category`, `statement_en` (`15..600` chars), `contains_numeric_or_historical_fact` (boolean), `is_future_claim` (boolean), `evidence_anchors` (non-empty array), `subject_entity_id`, `object_entity_ids`, `verification` (`nli_model_id`, `nli_entailment_score`, `nli_contradiction_score`, `verified_at`), `triage` (`impact_weight`, `uncertainty_weight`, `contradiction_flag`, `risk_score`, `lane`), `importance_score` (`1..100`), `ttl_days` (`null`, `30`, or `90`), `last_reviewed_at`, `status`.
- **Anchor Exactness:** Each item in `evidence_anchors` requires `source_id`, `document_hash`, `section_locator`, `start_char`, `end_char`, `exact_quote` (`10..500` chars), and `char_match_verified: true`.
- **Paywall Numeric Ban:** If `access_type == "paywalled_abstract_only"`, extracting numeric, statistical, or methodological claims is a hard validation error.
- **Two-Source Rule:** If `contains_numeric_or_historical_fact == true`, requires `>= 2` independent Tier 1/2 anchors UNLESS backed by an unambiguous primary Tier 1 official regulatory/statistical record.
  - **Patent Rule (ADR-0068, owner-approved 2026-12-24):** A patent proves who claimed what and when, not that the invention works. A claim that rests on patents alone MUST say in `statement_en` that it is a patent, and MAY carry no figure except the cited patent's number, its publication year, or a year stated in the cited quote. Any other figure needs an independent Tier 1/2 source that is not a patent. A `PATENTED_BY` edge MUST cite a patent.
  - **Single-Study Result (ADR-0062, owner-approved 2026-12-20):** A numeric or historical claim MAY rest on one source only if it declares `evidence_scope: "single_study"`, cites exactly one anchor from a Tier 1 `peer_reviewed_paper`, and its `statement_en` says it is one study's result (e.g. "In a 2024 study, ..."). It is published with a visible "reported by one study, not yet confirmed by a second source" label. Every other numeric or historical claim still obeys the Two-Source Rule.
- **Subject Correction (ADR-0064, owner-approved 2026-12-23):** A claim linked to the wrong subject entity is corrected only by a human Gate 4 approval, as an appended `CORRECT_SUBJECT` event. It may change `subject_entity_id` and the assertion arguments that named the old subject, and nothing else: `claim_id`, statement, evidence anchors, verification and status stay as they were, and the earlier subject stays in the history. Retired claims are not corrected.
- **Type Correction (ADR-0065, owner-approved 2026-12-23):** An entity registered under the wrong node type is corrected only by a human Gate 4 approval, as an appended `CORRECT_TYPE` event. It may exchange `Concept`, `Technology` and `Product`, and nothing else: `entity_id`, `canonical_ref`, labels, aliases, domains and status stay as registered, so claims and edges stay attached. The `entity_id` therefore records the type at registration and is not recomputed. Proposals wait in `workspace/gate4_type_corrections.json`.
- **Relation Correction (ADR-0067, owner-approved 2026-12-23):** A relation whose evidence does not support it is corrected only by a human Gate 4 approval, as an appended `CORRECT_EDGE` event. The event either sets `status` to `retired`, or replaces `supporting_claim_ids` and `source_refs` with an accepted claim and its source; nothing else changes. Retired relations are never published. An `ANALYTICAL_LINK` is not corrected this way. Proposals wait in `workspace/gate4_relation_corrections.json`.
- **Future Claim Rule:** If `is_future_claim == true`, at least one anchor MUST be Tier 1; Tier 3/4 anchors are tagged `role: "market_signal"`.

### 4.3 Bi-Temporal Edge Invariants (`edge.schema.json`)
- Required fields: `edge_id`, `from_entity_id`, `to_entity_id`, `relation_type`, `is_analytical_only` (`true` iff `relation_type == "ANALYTICAL_LINK"`), `supporting_claim_ids`, `source_refs`, `valid_from`, `valid_to` (`null` if currently valid), `recorded_at`, `confidence` (`0.0..1.0`), `status` (`active`, `contested`, `retired`).
- **Zero Physical Deletion:** Nodes and edges are never deleted; superseded facts append an event setting `valid_to` or `status: "retired"`.

### 4.4 Multilingual Three-Layer Narrative AST (`narrative-ast.schema.json`)
- Every chapter has 7 narrative JSON files (`01` to `07`) plus auto-compiled View `08` (`subgraph.json`).
- Default TTLs enforced in schema: Views `01, 02, 03, 06` $\rightarrow$ `ttl_days: null` (event-driven); View `04` (Present) $\rightarrow$ `ttl_days: 90`; Views `05, 07` (Future & Black Swans) $\rightarrow$ `ttl_days: 30`.
- Every sentence object inside `blocks[].sentences[]` has:
  - `sentence_id`: Deterministic ID within section
  - `layer`: `"factual"` | `"illustrative"` | `"connective"`
  - `text`: Sentence string
  - `claim_ids`: Non-empty array of `DIP-CLM-*` if `layer == "factual"`; strictly empty `[]` otherwise.
  - `glossary_terms`: Controlled terms used in the sentence.
  - `cross_lingual_entailment`: `null` for `en`; mandatory `>= 0.85` float when compiled into non-English locales (`fa`, `ar`, etc.).
- **Hard Prose Guardrail:** Any digit `[0-9]` or statistical symbol (`%`, `$`) inside an `"illustrative"` or `"connective"` sentence fails `make ci` immediately. Isaacson human vignettes and Nudge analogies may illuminate concepts, never smuggle unverified numbers.

---

## 5. GENOMICS PILOT ONTOLOGY (`ontology/domains/genomics.ontology.json`)

- **Domain ID:** `DIP-DOM-GENOMICS`
- **Canonical Namespaces Required:** `MESH` (Medical Subject Headings), `GO` (Gene Ontology), `NCBI_GENE` / `HGNC`, `ORCID` (Researchers), `ROR` (Institutions/Companies), `DOI` / `PMID` (Papers), `IPC_CPC` (`C12N15/*` for Gene Editing Patents).
- **Alias Resolution:** Terms like `"CRISPR-Cas9"`, `"Cas9 RNA-guided endonuclease"`, and `"SpCas9 system"` map to canonical `DIP-ENT-*` with explicit `aliases.en` arrays so duplicate nodes cannot form.

---

## 6. CRYPTOGRAPHIC BUILD MANIFEST (`manifest.json` & `manifest.sig`)

`make ci` generates `manifest.json` containing:
- Exact Git SHA of `dipistan-ledger` and `dipistan-engine` version
- Counts of active/contested/retracted sources and `verified_human` vs `verified_auto` claims
- FinOps metrics computed from `ledger/tasks.jsonl` (`avg_cost_per_verified_claim_usd`, total tokens)
- Golden Evaluation Harness result (`golden_eval_pass_rate`, `core_hallucination_rate`)
- `SHA-256` hashes of every file in `/compiled-shards/`
- Detached `Ed25519` signature in `manifest.sig` verified by `dipistan-web` at build and render time.