# The Dipistan Platform Constitution

## Comprehensive Architecture Document: Product Strategy, Serverless Data Governance, Deterministic Verification Workflows, and AI Agent Harness

**Version 2.1 (Enterprise Git-Native & MCP-Driven Constitution)** | **December 5, 2026** | **Official Domain:** `dipistan.com` | **Status:** Final Approved Specification for Autonomous Agent Execution (Gate 4)

---

# Section 1: Product Definition, Dual-Layer Strategy, Language Policy, and Value Model

**1.1 Official Name and Domain:** **Dipistan (`Dipistan`)** — Official Domain: `dipistan.com` (derived from the Old Persian roots *Dipi* + *Stāna*, meaning "Repository of Inscriptions," aligned with the philosophy of immutable ledger recording in Git, cryptographic signing, and unbroken data provenance).

**1.2 Nature of the Product:** An **Enterprise Technology Intelligence Platform** built on a **Bi-Temporal Knowledge Graph** covering frontier technologies and the boundaries of human knowledge. The platform is engineered with a **Graph-First** and **Zero-Server / Git-Backed** architecture; meaning the live website, enterprise explorer view, data shards, and future anthologies are all statically compiled and cryptographically signed artifacts derived from a single unified event ledger in Git.

**1.3 Dual-Layer Architecture (Separating Truth from Narrative) and Language Policy:** To simultaneously serve international technical executives, investors, BigTech sponsors, and general readers, the platform is strictly separated into two distinct layers with native bidirectional multilingual support (`LTR` / `RTL`):

* **The Intelligence Core Layer — `Dipistan Core` (`/core-explorer` and Static JSON Shards):** Strictly structured, exclusively in **English (`en`)**, grounded in the knowledge graph, devoid of any narrative or literary tone, queryable in-browser, and equipped with deterministic provenance (`Provenance`) and digital signatures (`Ed25519`). Ideal Customer Profile (ICP): Chief Technology Officers (CTOs), R&D teams, Venture Capital (VC) funds, and international researchers.

* **The Narrative and Publishing Layer — `Dipistan Editorial` (`dipistan.com/[locale]/...`):** Generated exclusively atop the verified truths of `Dipistan Core`. **The primary launch language in the initial phase is English (`en`)** to establish global credibility and secure international sponsorships; however, the underlying data structure (`Narrative AST`) and user interface (CSS Logical Properties for `LTR`/`RTL`) are architected and locked from Day 1 to seamlessly accommodate Persian (`fa`) and other global languages.

* **Long-Term Derivative Layer — Print Anthology (`Dipistan Anthology`):** A derivative annual publication to be evaluated by Gate 4 strictly after platform maturity and the activation of at least 10 knowledge domains (out of scope for Phase 1).

**1.4 Analytical Worldview (Exclusive to the Narrative Layer Across All Languages):** Within the narrative publishing layer, three intellectual frameworks govern continuously:

* **Isaacsonian Narrative:** Technology is told through real human beings, motivations, decisions, and genuine struggles of researchers and engineers.

* **Nassim Taleb’s Black Swan Framework:** Uncertainty, failures, fragilities, and low-probability, high-impact events are treated as the central subject of analysis, never as footnotes.

* **Nudge & Concrete Analogies:** Complex scientific and technical mechanisms are unpacked through tangible analogies, strictly provided they introduce zero new numbers or unverified scientific claims.

**1.5 Foundational Mandate:** This work is a "structured, narrated synthesis of existing documented evidence," NOT the creation of novel primary scientific claims. Every scientific, statistical, or historical assertion must trace deterministically to a primary source document, and the boundary between documented empirical fact and analytical narrative must be mathematically and strictly segregated at the data structure level (`AST`).

---

# Section 2: Serverless Data Architecture, Git Ledger, Ontology, and Knowledge Graph

**2.1 Serverless Single Source of Truth (`Git-Backed Append-Only Event Ledger`):**
Operating any online, cloud-hosted, or paid database server in production is prohibited; simultaneously, storing core data in unstructured text files (such as manually edited Markdown) is strictly forbidden due to the risk of `Schema Drift`.

* **The Sole Source of Truth (`Single Source of Truth`):** The Git repository (`dipistan-ledger`), built upon the **Immutable Append-Only Event Log pattern (`Append-Only JSONL` inside `/ledger/*.jsonl`)**.

* **Ephemeral Local Working Projection:** During execution on the local workstation, the Go engine replays the `JSONL` files in milliseconds into a disposable local `SQLite` projection (excluded from Git history and blocked via `.gitignore`) to execute complex graph traversals and contradiction queries at zero cost.

* **Ban on Heavy Binary Bloat in Git:** Committing `.sqlite`, `.parquet`, `.pdf`, `.onnx`, or full-text copyrighted articles into Git history is strictly prohibited. Web-consumable outputs consist solely of **lightweight static JSON shards (`/compiled-shards/`)** paired with a cryptographically signed manifest (`manifest.sig`). Manual editing of compiled outputs is forbidden.

**2.2 Ontology and Entity Resolution (`Ontology & Entity Resolution`):**
To prevent graph fragmentation and duplicate nodes (e.g., simultaneously registering `CRISPR-Cas9` and `Cas9 Endonuclease` as separate entities), the backbone of standard identifiers (`Canonical IDs`) is locked prior to any domain entering execution:

* **Mandatory International Identifiers:** Enforced usage of **DOI / PMID** (papers), **ORCID** (researchers), **ROR** (organizations, labs, and universities), **IPC / CPC** (patent classifications), and for specialized domains such as Genomics, **MeSH**, **Gene Ontology (GO)**, and **NCBI Gene / HGNC**.

* **Content-Addressed Deterministic Identifiers (`Content-Addressed IDs`):** All internal system records use the standard **`DIP-`** prefix (`DIP-DOM-` for domains, `DIP-TSK-` for tasks, `DIP-SRC-` for sources, `DIP-ENT-` for entities, `DIP-CLM-` for claims, `DIP-EDG-` for edges, and `DIP-SWN-` for Black Swans) generated deterministically via `SHA-256` hashing so that re-running an AI agent over the exact same text span never produces duplicate records (`Idempotency`). Every entity maintains multilingual `labels` and `aliases` dictionaries.

**2.3 Conceptual Graph Model (Nodes and Edges):**

* **Approved Node Types (10 Locked Types):** `Concept`, `Technology`, `Person`, `Organization`, `Paper`, `Patent`, `Book`, `WebSource` (archived web source), `Event`, `Product`.

* **Approved Edge Types (12 Locked Types):** `FOUNDED`, `BASED_ON`, `REPLACED_BY`, `INSPIRED_BY`, `COLLABORATED_WITH`, `CRITIQUED`, `CONTRADICTS`, `PATENTED_BY`, `BUILT_BY`, `REVIVED`, `MADE_EXTINCT`, and `ANALYTICAL_LINK`.

**2.4 Bi-Temporal Structure and Complete Immutability (`Bi-Temporal Immutability`):**

* **Mandatory Edge Fields:** `supporting_claim_ids`, `source_refs`, `valid_from` (real-world validity start date), `valid_to` (real-world validity end date or `null`), `recorded_at` (exact timestamp recorded in the Git ledger — the second dimension of time), `confidence` (continuous float `0.0` to `1.0`), and `status` (`active`, `contested`, `retired`).

* **Analytical Edge Segregation:** Edges of type `ANALYTICAL_LINK` carry the mandatory flag `is_analytical_only: true` and are strictly segregated in empirical graph queries and visual rendering.

* **Zero Physical Deletion:** No line in `/ledger/*.jsonl` is ever deleted or mutated in place. When scientific consensus shifts or a paper is retracted, a new event is appended to the ledger populating `valid_to` or transitioning status to `retired` / `stale`, preserving complete in-browser `Time-Travel Query` capability.

---

# Section 3: Domain Structure, Compiled Views, and Vector Visual Assets

## 3.1 Domains (`Domains`) and Phase 1 Focus Strategy

**3.1.1** The macro organizational unit across the platform is the "Domain" (`DIP-DOM-*`).
**3.1.2** The ten approved macro domains of the platform are:
1. Artificial Intelligence & Large Language Models (`AI_LLM`)
2. Genomics & Gene Editing (`GENOMICS` — **Phase 1 Pilot Domain**)
3. Quantum Computing (`QUANTUM`)
4. Energy & Storage (`ENERGY`)
5. Robotics & Embodied AI (`ROBOTICS`)
6. Synthetic Biology (`SYNTH_BIO`)
7. Space Technologies (`SPACE`)
8. Advanced Materials & Nanotechnology (`MATERIALS`)
9. Semiconductors & Compute Architecture (`SEMICON`)
10. Brain-Computer Interfaces (`BCI`)

**3.1.3 Phase 1 Focus Law (Resume & Sponsorship MVP):** In the initial release, 100% of execution capacity is dedicated exclusively to completing **Domain 2: Genomics & Gene Editing (`DIP-DOM-GENOMICS`)** in English at world-class depth. The remaining 9 domains appear in the UI with the transparent status badge `Ontology Pending — Gate 4`. Activating any subsequent domain requires Gate 4 approval, a locked domain Ontology, a dedicated Golden Evaluation dataset, and a hard FinOps budget cap.
**3.1.4 Cross-Domain Topics (`Cross-Domain Topics`):** Any entity or claim spanning multiple domains is registered under a single canonical ID and linked via its `domains` array; duplicating content across domains is strictly forbidden.
**3.1.5 Platform-Wide Timeline:** Events adhere to a standardized temporal schema so they can render seamlessly both inside domain-specific timelines and cross-technology intersection views.

## 3.2 Eight Standard Domain Views and Vector Visual Policy

In the web layer, each domain’s knowledge compiles into eight standard views rendered as **100% data-driven vector graphics (`SVG` / `Canvas` / `WebGL`)** with zero decorative AI stock imagery:

| # | Standard View (English Route Slug) | Primary Ledger Source | Temporal Nature (TTL) |
|---|---|---|---|
| 1 | History & Timeline (`01-history-timeline`) | Verified Event nodes & historical claims | Retrospectively Static (`null`) |
| 2 | Key Figures (`02-key-figures`) | Person nodes (`ORCID`) & influence edges | Static (`null`) |
| 3 | Discoveries & Inventions (`03-discoveries-inventions`) | Scientific mechanism claims, papers & patents | Static (`null`) |
| 4 | Present State (`04-present-state`) | Active patents, benchmarks & industrial maturity | Temporal (`90` days) |
| 5 | Future Trajectories (`05-future-trajectories`) | Emerging patents, roadmaps & institutional reports | Temporal (`30` days) |
| 6 | Graveyard & Contradictions (`06-graveyard-contradictions`) | Declined technologies & `CONTRADICTS` edges | Static with reactive additions (`null`) |
| 7 | Black Swans (`07-black-swans`) | Documented low-probability, high-impact Tier-1 scenarios | Temporal (`30` days) |
| 8 | Interactive Knowledge Graph (`graph`) | Subgraph shard (Pre-built `SVG` + Lazy `WebGL`) | Synced to latest signed build |

## 3.3 Rules for Graveyard & Contradictions

**3.3.1** Five mandatory classification states: `extinct`, `dormant_revived`, `niche_branch`, `retracted` (scientifically retracted or invalidated), and `contested` (conflicting empirical findings across authoritative sources).
**3.3.2** Mandatory fields: `peak_year`, `decline_year` (`>= peak_year`), `primary_cause` (one of 5 values: `technical`, `economic`, `regulatory`, `competitive`, `ethical`), `lesson_claim_id`, and for `retracted` entries, at least one source carrying a confirmed retraction record from Crossref / Retraction Watch.
**3.3.3** Analytical lessons must never be ungrounded generalizations; each must link via an `ANALYTICAL_LINK` edge to a documented pattern in another technology.

## 3.4 Rules for Black Swans

**3.3.1** Simultaneous satisfaction of all three criteria is mandatory: `low_probability`, `high_impact`, and `retrospective_explainability`. Failure on any criterion disqualifies the candidate.
**3.4.2** Mandatory Documentary Anchor: At least one Tier 1 source (granted/published patent, official regulatory/institutional statement, or foundational research paper). Speculative sci-fi predictions lacking a Tier 1 anchor are rejected.
**3.4.3** Mandatory fields: At least two observable early warning indicators (`trigger_signs`), quantitative impact range with explicit units (`impact_estimate`), `narrative_survival_score` (`0.0` to `1.0`), and next scheduled review date (maximum `+30` days).

---

# Section 4: Evidence Hierarchy, Ephemeral Ingestion, Link-Rot Defense, and Sentence AST

## 4.1 Evidence Hierarchy (`Evidence Tiers`)

* **Tier 1 (Primary Source):** Peer-reviewed scientific paper (`DOI`/`PMID`), patent document, official regulatory or statistical agency report, official technical product documentation.
* **Tier 2 (Authoritative Synthesis):** Scholarly/technical book (`ISBN`) or analytical report from top-tier research institutions.
* **Tier 3 (Tier-1 Journalism):** Investigative reporting from premier international scientific and technical publications.
* **Tier 4 (Market Signal & Commentary):** Official lab blogs, keynote transcripts, and commentary by recognized scientific figures (permitted solely as contextual signals; prohibited as primary proof for standalone claims).
* **Evidence Synthesis Rules:**
  * Every claim containing numeric, statistical, or key historical facts requires **at least two independent Tier 1 or Tier 2 sources**, UNLESS a single unambiguous primary Tier 1 record (such as an original patent filing or official regulatory dataset) serves as the direct primary origin of that figure.
  * Every future-oriented claim must be anchored by at least one Tier 1 source; Tier 3 and Tier 4 sources attach solely with `role: "market_signal"`.

## 4.2 Source Evaluation, Link-Rot Shield, and Legal Ephemeral Ingestion (`Ephemeral Ingestion`)

**4.2.1 100-Point Source Credibility Rubric:** Exact sum of 5 integer dimensions: Document/Scientific Indexing (`0..30`), Publisher Reputation & Neutrality (`0..20`), Methodology Transparency (`0..20`), Accessibility & Reproducibility (`0..15`), and Recency (`0..15`). The Go engine deterministically verifies addition accuracy. Minimum admission thresholds: `70` for Tiers 1 & 2; `80` plus explicit Human Gate 1 approval for Tier 3.
**4.2.2 Link-Rot Defense (`Link-Rot Defense`):** For every web source lacking a persistent scholarly identifier (`DOI` / `PatentID` / `ISBN`), the local Go engine automatically triggers a frozen snapshot via the **Wayback Machine (Internet Archive)** upon source registration and records `archive_url` alongside `document_hash`, ensuring future webpage edits or deletions never invalidate provenance verification.
**4.2.3 Resolving the Paywall Crisis Without Copyright Infringement:**
* Relying solely on paywalled abstracts (`Abstract`) to extract numeric benchmarks, statistics, or methodological claims is **strictly forbidden** and blocked by code guardrails (`ERR_PAYWALL_NUMERIC_FORBIDDEN`).
* Priority 1 is automated retrieval of legal `Open Access` full text via `EuropePMC / PubMed Central`, `arXiv`, and `OpenAlex`. Priority 2 is manual placement of legally obtained copies into the local inbox directory (`.tmp/inbox/`) by the human supervisor.
* The Go engine normalizes and chunks full text strictly inside **volatile RAM (`RAM Buffer`)** and permanently wipes both the RAM buffer and inbox file immediately upon task completion, ensuring zero copyrighted full-text storage on disk or in Git.

## 4.3 Deterministic Provenance Span and Three-Layer Sentence AST (`Narrative AST`)

**4.3.1 Zero-Math Provenance Location (`Deterministic Provenance Span`):**
AI agents are forbidden from manually counting character offsets. The agent passes the verbatim witness substring (`exact_quote`, capped at `<= 500` characters) to the MCP helper tool, and the Go engine deterministically resolves `start_char` and `end_char` while verifying 100% character-for-character identity against the `sha256`-hashed RAM buffer.
**4.3.2 Three-Layer Sentence Segregation in `Narrative AST`:**
No chapter prose is ever stored as raw unstructured Markdown; every section is persisted as a strict JSON Abstract Syntax Tree (`narrative-ast.schema.json`) in which every sentence carries exactly one of three structural labels:
1. **`factual`:** Contains empirical, scientific, historical, or quantitative assertions; MUST carry a non-empty `claim_ids` array pointing to verified claims (an empty array triggers an immediate `make ci` hard build failure).
2. **`illustrative` (Analytical, Isaacsonian Vignettes & Nudge Analogies):** Carries `claim_ids: []`. A deterministic Regular Expression scanner (`Regex Guardrail`) inside the Go engine guarantees that zero digits, percentages, years, or hidden statistics appear inside `illustrative` sentences.
3. **`connective`:** Structural transitions linking paragraphs, governed by the exact same hard ban on numbers and ungrounded assertions.

---

# Section 5: Content Lifecycle, Local Freshness Auditing, and Zero-Cost Deployment Policy

**5.1 Section TTL Policy:** Views 1, 2, 3, and 6 are static (`ttl_days: null` — reactive to retraction events or newly discovered contradictions); View 4 carries `ttl_days: 90`; Views 5 and 7 carry `ttl_days: 30`.
**5.2 Local Freshness & Retraction Auditing (`make audit-freshness`):** Because no paid 24/7 backend server exists, running `make audit-freshness` locally pulls the public **Retraction Watch / Crossref** dataset and community-submitted challenges (GitHub Issues) and cross-checks every source in `dipistan-ledger`. Upon detecting a retracted source, automated `Cascade Retraction` transitions dependent claims to `stale`.
**5.3 Client-Side Fail-Safe TTL Banner (`Client-Side Fail-Safe TTL`):** The static web client is engineered so that even if the local workstation publishes zero new builds for months, the reader's browser compares the current date against the signed review timestamp and automatically renders an institutional freshness notice banner whenever `current_date > last_reviewed_at + (2 * TTL)`.
**5.4 Zero-Cost Global Static Deployment:** Full validation, shard compilation, `Ed25519` cryptographic signing, and static Next.js 16 export (`output: 'export'`) execute locally via `Makefile`, deploying static artifacts directly onto **Cloudflare Pages**’ free, unmetered global Edge CDN.

---

# Section 6: Stateless Agent Governance, Local Go Harness, and MCP Server

## 6.1 The Iron Law of Stateless Continuity (`Stateless Git-Only Continuity`)

Because over 95% of software engineering, source extraction, verification orchestration, and narrative drafting is executed by AI agents, every agent is strictly bound by root **`AGENTS.md` (and `CLAUDE.md`)**:
1. **Zero Session Memory Trust:** Agents must never trust prior chat context and must operate under the assumption that **12 months may have elapsed** between two commits. Reality consists solely of committed Git files, `.agent-state/PROGRESS_LOCK.json`, and `/ledger/*.jsonl`.
2. **Error Loop Circuit Breaker (`MAX_RETRIES = 2`):** If an agent encounters the same root test or MCP validation failure twice consecutively, the Go harness transitions the task to `BLOCKED_ESCALATED`, commits state to Git, and halts execution—eliminating runaway loops and token burn.
3. **Task-Level Atomic Git Persistence (`Atomic Task Persistence`):** The instant any task (`DIP-TSK-*` or build task) completes, the Go engine validates, `git commit`s, and `git push`es the change so zero completed work is ever vulnerable to local disk failure.

## 6.2 Unified Local Harness (`dipistan-engine`) and 14-Tool MCP Server

Instead of paying recurring commercial LLM API bills, a single local **Go** binary exposes a standard **Model Context Protocol (MCP)** server consumed directly by **Claude Code**, **Gemini CLI**, or compatible coding agents. Operational agents have zero direct filesystem write access to `/ledger/` and enact the 9 specialized roles strictly through typed MCP tools:

| # | Playbook Agent Role | Authorized MCP Tools / CLI Commands | Deterministic Output & Guardrail |
|---|---|---|---|
| 1 | Source Discovery (`Discovery`) | `dip_discover_candidates` | Deduplicated candidates from OpenAlex/Crossref/PMC pre-filtered against Retraction Watch |
| 2 | Source Evaluator (`Evaluator`) | `dip_register_source` | Enforces 100-point rubric math, Wayback archiving & Gate 1 exception routing |
| 3 | Extractor & Resolver (`Extractor`) | `dip_ingest_ephemeral`, `dip_read_source_chunk`, `dip_search_slice_quote`, `dip_resolve_entity` | Bounded 4,000-char slices, `MeSH`/`GO`/`ORCID` entity locking & exact char-offset resolution |
| 4 | Multi-Layer Verifier (`Verifier`) | `dip_propose_claim` | RAM verbatim char match + local `ONNX NLI` inference + deterministic Risk Score |
| 5 | Anomaly & Graveyard Hunter (`Anomaly Hunter`) | `dip_scan_anomalies`, `dip_propose_edge` | Local SQLite graph queries surfacing polarity conflicts & bi-temporal `CONTRADICTS` edges |
| 6 | Layered Composer (`Composer`) | `dip_list_verified_claims`, `dip_submit_narrative_ast` | Builds 3-layer `Narrative AST`, enforces locked glossary & regex-blocks numbers in analogies |
| 7 | Freshness Monitor (`Freshness Monitor`) | `sync-retractions`, `sync-challenges`, `check-ttl` | Audits retractions, imports GitHub Issue peer challenges & cascades `stale` flags |
| 8 | Compiler & Signer (`Publisher`) | `compile-shards`, `sign-manifest` | Emits lightweight static JSON shards, pre-computed `SVG` graph layouts & `Ed25519` signatures |
| 9 | Quality & FinOps Auditor (`Auditor`) | `dip_get_system_status`, `eval-golden` | Executes 200-case Golden Benchmark, tracks token/cost metrics & trips budget circuit breakers |

## 6.3 Three-Step Deterministic Verification with Local `ONNX NLI`

Every proposed claim is verified deterministically inside the Go binary without relying on correlated LLM-as-a-judge voting:
1. **Step 1 (Non-AI Deterministic Character Check):** Verifies 100% verbatim substring match of `exact_quote` at `start_char..end_char` inside the RAM buffer while enforcing the Two-Source Rule and Paywall Numeric Ban.
2. **Step 2 (Local `ONNX` Natural Language Inference):** Runs quantized `DeBERTa-v3-large-mnli` offline on the local workstation (with optional JSONL batch offload to free Google Colab GPUs for massive initial backfills) to compute exact `Entailment` and `Contradiction` probabilities.
3. **Step 3 (Graph Consistency & Risk Scoring):** Cross-checks existing local graph edges and computes the deterministic Risk Score to route the claim to the Green or Red lane.

---

# Section 7: Risk-Weighted Human Governance and Local HITL Studio (`Local HITL Studio`)

## 7.1 Deterministic Risk Triage Formula (`Risk Score 0..100`)

The Go engine computes each claim's Risk Score deterministically:

$$
RiskScore = \min\left(100,\; \text{round}\left(0.45 \cdot Impact + 0.35 \cdot Uncertainty + 0.20 \cdot SourcePenalty\right) + OverrideFlags\right)
$$

* **Green Lane (`GREEN_AUTO` — `RiskScore < 35` with zero `OverrideFlags`):** Low-risk claims backed by Open-Access Tier 1 sources with exact character match and NLI entailment `>= 0.88` transition automatically to `verified_auto` (with a deterministic `12%` hash-modulo sample routed to Gate 2 for continuous quality auditing).
* **Red Lane (`RED_HUMAN_GATE2` — `RiskScore >= 35` or any `OverrideFlag`):** Graph contradictions, borderline NLI scores, high-impact numeric benchmarks, retracted sources, or cross-lingual translation drift halt immediately in the Gate 2 queue. Under the **Fail-Safe Principle**, Red Lane items never auto-publish.

## 7.2 Local Gate Workbench (`dipistan studio` at `http://127.0.0.1:4400`)

The human supervisor executes all Gate 1–4 decisions inside an ultra-fast, keyboard-driven local web studio (`A` Approve, `C` Mark Contested, `R` Retire), where every single decision immediately commits atomically to Git:
* **Gate 1:** Whitelist exceptions and Tier 3 source approvals (Target: `30` mins/week).
* **Gate 2:** Red Lane claim adjudication, GitHub Issue peer challenges, and 12% audit samples (Target: `1.5` hours/week).
* **Gate 3:** Final review of Isaacsonian narrative tone, visual 3-layer sentence inspection, and chapter snapshot sign-off (Target: `1.0` hour/week).
* **Gate 4:** New domain Ontology locks, FinOps hard budget caps, Golden Benchmark execution, and release signing (Target: `1.0` hour/week).

---

# Section 8: Mandatory Retracted-Paper Defense Shield and Open Peer Review

**8.1** Relying on internal LLM parametric memory to judge paper validity or retraction status is strictly forbidden.
**8.2** Every Tier 1 and Tier 2 source is deterministically queried against official **Crossref and Retraction Watch** records prior to initial registration and during every local `make audit-freshness` run.
**8.3 Zero-Backend Open Peer Review (`Zero-Backend Peer Review`):** Next to every claim in the live Provenance Drawer sits a **`Challenge Claim / Submit Evidence`** action that directs domain experts to a structured, pre-populated GitHub Issue template on `dipistan-ledger`. Local sync commands pull these challenges straight into the Gate 2 triage queue.

---

# Section 9: Algorithmic Transparency, Cryptographic Provenance, and IP Compliance (`Compliance`)

**9.1 Full Compliance with EU AI Act Article 50 and "Truth X-Ray Mode":**
Every chapter page features an interactive **`Truth X-Ray Mode`** toggle. When activated, illustrative analogies dim while empirical `factual` sentences highlight crisply; clicking any factual sentence opens the Provenance Drawer exposing exact verification origin (`verified_human` vs `verified_auto`), `DIP-CLM-*` ID, verbatim witness quote, NLI score, and last human review date.
**9.2 Cryptographic Provenance (`Cryptographic Provenance`):** Upon passing `make ci` locally, `manifest.json` is signed with an offline `Ed25519` private key (`manifest.sig`), and the corresponding public key is embedded in `dipistan-web` so any external auditor can mathematically verify build integrity.
**9.3 Dual-Licensing Intellectual Property Strategy (`Tiered IP Strategy`):**
* **Core Knowledge Graph & Narratives (`dipistan-ledger`):** Published under **`CC BY-NC-ND 4.0`** (publicly auditable and citable for academic/non-commercial use; strictly blocking commercial scraping, resale, or derivative redistribution—preserving exclusive future B2B commercial rights for Dipistan).
* **Golden Evaluation Benchmark & Schemas (`/benchmarks/` and `/schemas/`):** Published under permissive **`MIT / CC-BY 4.0`** licenses to drive adoption as an open citation-hallucination benchmark across the AI research community and catalyze BigTech sponsorships.

---

# Section 10: Native Multilingual Architecture (`i18n`, `LTR/RTL`) and Translation Drift Control

**10.1 Separating the Language of Truth from the Language of Narrative:** Core knowledge graph records (`Entities`, `Claims`, `Sources`, `Edges`) are permanently stored in canonical English (`en`). Narrative AST files reside under `/narratives/{locale}/{domain}/`, launching in English (`en`) in Phase 1.
**10.2 Day-1 Bidirectional UI Engineering:** All frontend styling (`dipistan-web` and Local HITL Studio) strictly enforces CSS Logical Properties (`ms-*`, `me-*`, `ps-*`, `pe-*`, `text-start`) and bidirectional font tokens, banning physical `left`/`right` directional utilities in the linter so Persian (`fa`), Arabic (`ar`), or other locales activate with zero UI refactoring.
**10.3 Controlled Glossary & Cross-Lingual Entailment Gate:** When compiling chapters into non-English locales in future phases, adherence to `ontology/glossary.json` is mandatory, and every translated `factual` sentence must score `>= 0.85` on automated **Cross-Lingual NLI** against its parent English `statement_en` or halt for Gate 2/3 human revision.

---

# Section 11: Unit Economics (`FinOps`), Quality SLOs, and the 4 Pillars of BigTech Sponsorship

**11.1 Token & Compute Governance (`Agent FinOps`):** Every MCP task logs input/output tokens, execution latency, and created artifact IDs inside `ledger/tasks.jsonl`. Breaching domain budget caps or retry limits trips an automated `Circuit Breaker`.
**11.2 Service Level Objectives (`SLOs`):**
* **Core Hallucination Rate** (measured against `genomics-golden-v1`): **Strictly `< 0.5%`** (and `< 2.0%` in narrative layers).
* **Mobile Memory Safety & Performance:** Instantaneous `<80 KB` pre-computed static `SVG` graph load prior to on-demand `WebGL` hydration, maintaining a `98+` Lighthouse performance score.
**11.3 Four Built-In Pillars for BigTech Sponsorships (Architected from Day 1):**
1. Public release of the MIT-licensed `Dipistan Genomics Provenance Benchmark` for frontier model evaluation.
2. Live engineering telemetry and EU AI Act transparency dashboard (`/[locale]/telemetry`).
3. Public, cryptographically signed immutable Git ledger with clean dual licensing.
4. Prestigious institutional recognition slot (`Verification Compute & Infrastructure Partners`) engineered to onboard cloud credits, token grants, and research sponsorships from providers such as Google Cloud, Anthropic, Cloudflare, and Microsoft.

---

# Section 12: Comprehensive Risk Matrix and Deterministic Controls (v2.1)

| Identified Risk | Deterministic Architectural Control in v2.1 |
|---|---|
| **Session Amnesia, 1-Year Project Pauses, or Agent Guesswork** | Mandatory `AGENTS.md` cold-boot ritual, `.agent-state/PROGRESS_LOCK.json` & per-task atomic Git commits |
| **Infinite Retry Loops & Runaway Token Burn** | Hard `MAX_RETRIES = 2` MCP middleware cap, 4,000-char chunking & automated `BLOCKED_ESCALATED` lock |
| **LLM Character-Counting Errors & Ghost Citations** | Deterministic Go `dip_search_slice_quote` locator, RAM char check & independent local `DeBERTa ONNX NLI` |
| **Git Repository Bloat from Binary SQLite Files** | Total ban on SQLite in Git; pure `JSONL` event logs compiled into lightweight static JSON shards |
| **Cloud Server Bills, Database Maintenance & Bandwidth Caps** | 100% serverless design, local `Makefile` CI & free unmetered global static hosting on Cloudflare Pages |
| **Web Link-Rot & Silent Content Mutation (`Link-Rot`)** | Automated Wayback Machine snapshot registration (`archive_url` + `sha256`) at source ingest |
| **Hallucinated Statistics Leaking into Narrative Prose** | Structured `Narrative AST` + deterministic Regex scanner rejecting any digits in `illustrative` sentences |
| **Citing Retracted Scientific Literature** | Deterministic Crossref / Retraction Watch verification + automated `stale` cascade |
| **Paywall Abstract Bias & Copyright Liability** | Hard ban on numeric extraction from paywalled abstracts + ephemeral RAM-only full-text processing |
| **Mobile Browser Crashes on Dense Knowledge Graphs** | Build-time static vector `SVG` rendering + lazy on-demand `WebGL` hydration upon user interaction |
| **External Skepticism Toward Local-Only CI Builds** | Offline `Ed25519` cryptographic signing (`manifest.sig`) verified publicly against embedded public key |
| **Commercial Scraping of Public Git Ledger Data** | Dual licensing: `CC BY-NC-ND 4.0` protecting core graph/prose + `MIT` on Golden Benchmark for sponsors |

---

# Section 13: Phase 1 Pilot Execution Roadmap (`Genomics MVP`)

Project execution follows the locked technical specifications (`AGENTS.md` and `SPEC-01` through `SPEC-04`) across 5 sequential, deterministically verifiable milestones:

1. **Milestone 1 — Ledger, Schemas & Crypto Bootstrap (`M1`):** Initialize `dipistan-ledger`, deploy `AGENTS.md`, lock all 9 strict JSON Schemas, lock the Genomics Pilot Ontology (`DIP-DOM-GENOMICS`), and generate `Ed25519` signing keys.
2. **Milestone 2 — Local Go Engine & MCP Server (`M2`):** Build the `dipistan` single binary housing all 14 MCP tools, disposable local SQLite projection, RAM ephemeral ingester, local `ONNX NLI` verifier, and Risk Triage engine.
3. **Milestone 3 — Local HITL Studio (`M3`):** Launch `http://127.0.0.1:4400` enabling rapid keyboard-driven human review across Gates 1–4.
4. **Milestone 4 — Golden Benchmark & Genomics Pilot Production (`M4`):** Assemble the 200-case `genomics-golden-v1.jsonl` benchmark, connect Claude Code to `dipistan mcp` to process foundational Genomics Tier 1/2 literature, adjudicate Red Lane claims, and compile all 8 standard Genomics views in English.
5. **Milestone 5 — Static Web Platform & Global Zero-Cost Launch (`M5`):** Build the Next.js 16 static application in `dipistan-web` featuring Editorial Precision design, `Truth X-Ray Mode`, SVG/WebGL knowledge graph, verified `LTR/RTL` logical styling, and zero-cost deployment via `make deploy` to `dipistan.com`.

---

## Appendix: Supporting Research & Architectural References

1. **EU AI Act Article 50 (AI Transparency Obligations):** Official European Commission guidelines governing provenance disclosure and machine-generated content labeling.
2. **Retracted Literature Surveillance:** Public **Crossref & Retraction Watch** open metadata infrastructure for automated detection of invalidated scientific publications.
3. **Empirical Studies on Citation Hallucinations in Frontier LLMs:** Peer-reviewed PMC and arXiv investigations into retracted-article handling failures and ghost citations across AI research tools.
4. **Data-Driven Living Publication Precedent:** Architectural evolution of **Our World in Data** combining rigorous empirical datasets with accessible analytical prose.
5. **Copyright & Ephemeral Text and Data Mining (TDM):** U.S. Copyright Office AI reports and ephemeral in-memory TDM processing standards.