# SPEC-02: Local Go Harness, MCP Server, Local NLI & HITL Studio
**Version:** 2.0.0  
**Target Repository:** `dipistan-engine`  
**Runtime Target:** Local Workstation (Windows 11 + WSL2 / Linux / macOS), Single Binary (`dipistan`)  
**Zero Cloud Dependency:** Local `Makefile` CI, Local SQLite Working Cache, Local ONNX NLI (with optional Colab Batch Export)  
**Governance:** Bound by `AGENTS.md`

---

## 1. ARCHITECTURAL OVERVIEW

`dipistan-engine` compiles into a single Go executable (`dipistan`) with zero commercial dependencies. It acts simultaneously as:
1. **Deterministic Guardrail & State Engine:** Replays `dipistan-ledger/ledger/*.jsonl` into a fast, disposable local working SQLite database (`.tmp/working_state.sqlite` — never committed to Git) for millisecond graph/contradiction queries.
2. **MCP Server (`dipistan mcp`):** Exposes strictly typed Model Context Protocol (`stdio` and local `SSE`) tools so **Claude Code**, **Gemini CLI**, or **Antigravity** can act as the 9 specialized agents without raw paid LLM API keys and without direct filesystem write access to `/ledger/`.
3. **Ephemeral Ingestion & Link-Rot Shield:** Reads open-access papers (`arXiv`, `EuropePMC/PubMed Central`, `Crossref`, `OpenAlex`) or legal local PDFs/XMLs placed in `.tmp/inbox/`, normalizes text into RAM, computes `sha256`, snapshots web URLs via Wayback Machine API, serves character-indexed chunks to MCP, and **wipes full text from RAM/disk upon task completion**.
4. **Dual-Mode NLI Verifier:** Runs quantized `DeBERTa-v3-large-mnli` (`ONNX INT8`) locally via ONNX Runtime for instant offline entailment/contradiction scoring, plus a `dipistan batch-export` / `batch-import` command if you choose to run massive initial batches on a free Google Colab T4 GPU.
5. **Local HITL Studio (`dipistan studio` on `http://127.0.0.1:4400`):** Minimalist local web UI for Human Gates 1–4 with keyboard-first triage (`A` Approve, `R` Reject, `C` Contradict).

---

## 2. REPOSITORY STRUCTURE (`dipistan-engine`)

```text
dipistan-engine/
├── AGENTS.md
├── CLAUDE.md
├── Makefile                          # Master build, test, lint, ci, audit & deploy orchestrator
├── go.mod                            # Go 1.23+ with standard vetted OSS packages only
├── .agent-state/
│   ├── PROGRESS_LOCK.json
│   ├── TASK_BACKLOG.json
│   └── DECISION_LOG.jsonl
├── cmd/
│   └── dipistan/
│       └── main.go                   # CLI router: mcp | studio | ci | compile | sign | audit-freshness
├── internal/
│   ├── config/                       # Paths to ../dipistan-ledger, ../dipistan-web, budget caps
│   ├── ledger/                       # JSONL reader/writer, JSON Schema validator, atomic Git committer
│   ├── state/                        # Ephemeral SQLite projection (modernc.org/sqlite - pure Go, CGO-free)
│   ├── ephemeral/                    # RAM-only document store, PDF/XML text normalizer, char-span slicer
│   ├── external/                     # Deterministic HTTP clients: Crossref, RetractionWatch Git, OpenAlex, PMC, Wayback
│   ├── nli/                          # Local ONNX NLI runner + Colab JSONL batch exporter/importer
│   ├── triage/                       # Deterministic Risk Score (0-100) & FinOps Circuit Breaker
│   ├── mcpserver/                    # JSON-RPC 2.0 MCP stdio/SSE server + anti-loop retry tracker
│   ├── compiler/                     # Compiles ledger into /compiled-shards/* + Ed25519 manifest signing
│   └── studio/                       # Local HTTP API + embedded minimalist HITL Studio UI
└── scripts/
    └── Dipistan_Colab_NLI_Worker.ipynb # Optional zero-cost Google Colab batch NLI notebook
```

### Vetted Open-Source Go Libraries Only:
- SQLite (in-memory/local cache): `modernc.org/sqlite` (Pure Go, zero CGO headaches across Windows/WSL)
- JSON Schema Draft 2020-12: `github.com/santhosh-tekuri/jsonschema/v6`
- Crypto Signing: Go standard library `crypto/ed25519` and `crypto/sha256`
- Git Execution: Deterministic `os/exec` wrapper around local `git` CLI with strict mutex locking.

---

## 3. MCP SERVER TOOL CONTRACTS (`internal/mcpserver`)

### Global MCP Anti-Loop & FinOps Middleware
Every MCP tool call requires `task_id` (or starts one via `dip_task_begin`). The Go middleware enforces:
1. **Per-Task Retry Breaker:** Tracks validation failures per `(task_id, tool_name)`. On failure `#1` or `#2`, returns a structured `<200 char` actionable error code. On failure `#3`, transitions the task to `BLOCKED_ESCALATED`, writes to `ledger/tasks.jsonl`, commits to Git, and refuses further calls on that task until reset by human Gate 4.
2. **Hard Domain Budget Cap:** Checks cumulative estimated cost/tokens in `ledger/tasks.jsonl` against the domain budget configured in Gate 4. Trips `ERR_FINOPS_CIRCUIT_BREAKER` if exceeded.

### Exact MCP Tools Exposed to Claude Code / AI Agents:

| # | MCP Tool Name | Agent Role | Deterministic Action Performed by Go Engine |
|---|---|---|---|
| 1 | `dip_get_system_status` | All | Reads `.agent-state/PROGRESS_LOCK.json`, active domain ontology summary, pending queue counts, and remaining FinOps budget. |
| 2 | `dip_task_begin` | All | Allocates monotonic `DIP-TSK-YYYYMMDD-XXXX`, locks scope, returns role playbook instructions from `agent-playbooks/`. |
| 3 | `dip_discover_candidates` | Discovery (1) | Queries OpenAlex, Crossref, PubMed, or Patent APIs deterministically; filters out already-registered `canonical_id`s; auto-checks Retraction Watch local index; returns compact metadata list (max 25 items/call). |
| 4 | `dip_register_source` | Evaluator (2) | Validates 100-point rubric math, verifies DOI/PMID existence via Crossref/PMC, triggers Wayback snapshot if `URL_ARCHIVED`, routes Tier 3 or borderline scores to `gate1_sources_queue.json`, or appends to `ledger/sources.jsonl`. |
| 4b | `dip_register_patent` | Evaluator (2) | Takes a complete publication number only, reads every fact from the document, and puts the patent record in `patent_gate_queue.json` (ADR-0069). |
| 5 | `dip_ingest_ephemeral` | Extractor (3) | Downloads OA full-text or reads `.tmp/inbox/<file>`, computes `sha256`, stores normalized plain text in **RAM buffer** (`TTL: 30 mins`), and returns a **Table of Contents with section IDs and character ranges** (NEVER dumps full 50KB text at once). |
| 6 | `dip_read_source_chunk` | Extractor (3) | Returns exact normalized text slice (`max 4,000 chars` per call) with exact global `[start_char, end_char]` offsets so the agent can quote without counting characters manually. |
| 7 | `dip_search_slice_quote` | Extractor (3) | **Zero-Math Helper:** Agent passes an exact verbatim substring from the chunk; Go locates its exact deterministic `start_char` and `end_char` in the RAM buffer and verifies uniqueness. Eliminates LLM character-counting hallucinations! |
| 8 | `dip_resolve_entity` | Extractor (3) | Fuzzy-matches + alias-checks against existing `entities.jsonl` and locked Ontology (`MeSH`, `GO`, `ORCID`, `ROR`). Returns existing `DIP-ENT-*` or registers a new canonical entity. |
| 9 | `dip_propose_claim` | Extractor (3) & Verifier (4) | **Core Guardrail:** (a) Verifies exact char-by-char match of `exact_quote` at `start_char..end_char` in RAM buffer; (b) Enforces Paywall Numeric Ban & Two-Source Rule; (c) Runs local ONNX NLI (`statement_en` vs `exact_quote`); (d) Checks graph contradictions; (e) Computes `risk_score` (`0..100`) and routes to `GREEN_AUTO` (`verified_auto`) or `RED_HUMAN_GATE2` (`gate2_red_lane_claims.json`). |
| 10 | `dip_propose_edge` | Extractor (3) & Anomaly (5) | Validates bi-temporal dates (`valid_from`, `valid_to`), checks `ANALYTICAL_LINK` rules, and appends to `ledger/edges.jsonl`. The four taxonomy relations of `SPEC-05` are stricter: both endpoints must be `Field`, at least one claim must support the relation, the graph must stay acyclic, and a merge is dated and terminal. |
| 11 | `dip_propose_field` | Extractor (3) | Validates the lowercase slug (2..63 characters, not a reserved route), refuses an existing or already queued field, and puts a `Field` entity in `gate2_red_lane_claims.json` with `kind: "entity"`. No model may add a branch of science on its own authority: a human decision in the Studio writes the entity. |
| 12 | `dip_propose_special` | Anomaly (5) | Records a Graveyard (View 06) or Black Swan (View 07) entry after checking its cross-record references. |
| 13 | `dip_scan_anomalies` | Anomaly Hunter (5) | Runs SQLite graph queries to surface claims with overlapping entity pairs and opposing polarity, unlinked graveyard lessons, or newly retracted upstream sources. |
| 14 | `dip_list_verified_claims` | Composer (6) | Returns paginated, importance-ranked `verified_auto` / `verified_human` / `contested` claims for a specific `(domain_id, section_slug)` so Composer writes strictly from verified truth. |
| 15 | `dip_submit_narrative_ast` | Composer (6) | Validates `narrative-ast.schema.json`, verifies every `factual` sentence has valid `claim_ids`, scans `illustrative`/`connective` sentences to block hidden numbers, checks `glossary.json` compliance, runs Cross-Lingual NLI if `locale != "en"`, and saves draft to `workspace/gate3_narrative_drafts/`. |
| 16 | `dip_task_complete` | All | Wipes ephemeral full-text buffers from RAM, records token/duration metrics in `ledger/tasks.jsonl`, updates `.agent-state/PROGRESS_LOCK.json`, executes **`git commit` + `git push`**, and returns commit SHA. |

---

## 4. DETERMINISTIC RISK TRIAGE FORMULA (`internal/triage`)

No LLM guesses whether a claim needs human review. Go computes `risk_score` (`0..100`) deterministically:

$$RiskScore = \min\left(100,\; \text{round}\left(0.45 \cdot Impact + 0.35 \cdot Uncertainty + 0.20 \cdot SourcePenalty\right) + OverrideFlags\right)$$

- **`Impact` (`0..100`):** `numeric_benchmark` or `historical_milestone` = `80`; `black_swan_signal` or `future_roadmap` = `75`; standard `scientific_mechanism` = `35`.
- **`Uncertainty` (`0..100`):** Derived from local NLI: $\text{round}((1.0 - EntailmentScore) \times 100)$.
- **`SourcePenalty` (`0..100`):** Tier 1 OA/TDM = `0`; Tier 2 = `25`; Tier 3 = `60`.
- **`OverrideFlags` (`+100` instant Red Lane):** Triggered if `nli_contradiction_score > 0.25`, `nli_entailment_score < 0.88`, `contradiction_flag == true` against existing graph edges, source is `retracted`, or `locale != "en"` translation entailment `< 0.85`.
- **Routing Threshold (Pilot Default, configurable in Gate 4):**
  - `RiskScore < 35` AND zero `OverrideFlags` $\rightarrow$ **`GREEN_AUTO`** (`status: "verified_auto"`), with a deterministic `12%` cryptographic hash modulo sample routed to Gate 2 for continuous quality audit.
  - `RiskScore >= 35` OR any `OverrideFlag` $\rightarrow$ **`RED_HUMAN_GATE2`** (held in `workspace/gate2_red_lane_claims.json` — Fail-Safe: never auto-publishes).
  - A claim resting on patents alone $\rightarrow$ **`RED_PATENT_GATE`** at any score (held in `workspace/patent_gate_queue.json`, ADR-0069).

---

## 5. LOCAL HITL STUDIO (`http://127.0.0.1:4400`)

Built with lightweight clean HTML/TypeScript served directly by the Go binary (reusing the Apple-inspired minimalist design tokens of `dipistan-web`, full LTR/RTL support):

1. **Tab 1 — Inbox & Gate 1 (Sources):** Drag-and-drop legal PDFs/XMLs into `.tmp/inbox/`; review Tier-3/borderline sources with 1-click Approve/Reject.
2. **Tab 2 — Gate 2 Triage (Red Lane & 12% Audit Sample):** Split-pane view:
   - **Start Pane:** Source metadata, NLI Entailment meter, Risk Score breakdown, and the cached short quote context (`<= 500` chars).
   - **End Pane:** Extracted `statement_en`, linked canonical `DIP-ENT-*` badges, and Contradiction diff if conflicting with another claim.
   - **Hotkeys:** `A` (`verified_human`), `C` (`contested` + auto-creates `CONTRADICTS` edge), `R` (`retired`), `E` (inline edit + re-verify). Every decision triggers an atomic Git commit.
3. **Tab 3 — Gate 3 Editorial Studio (Narrative AST):** Side-by-side reader showing three-layer sentence highlighting (`Factual` in crisp ink, `Illustrative` in warm slate, `Connective` subtle) with `Approve Snapshot for Release` button.
4. **Tab 4 — Gate 4 Governance, Golden Eval & FinOps:** Set hard USD/token budget caps per domain, run the 200-case `genomics-golden-v1.jsonl` benchmark, inspect `Cost per Verified Claim`, and trigger `Sign & Compile Shards`.

---

## 6. MASTER LOCAL `Makefile` WORKFLOW (ZERO GITHUB ACTIONS NEEDED)

All CI/CD, freshness checks, compilation, signing, and Cloudflare static deployment run locally via `Makefile`:

```makefile
.PHONY: check-fast ci audit-freshness compile sign build-web deploy

# 1. Fast pre-commit gate run before every atomic task commit (<5s)
check-fast:
	go vet ./...
	go test ./internal/ledger/... ./internal/triage/...
	./bin/dipistan validate-schemas --ledger ../dipistan-ledger

# 2. Daily/On-demand Retraction Watch, TTL & GitHub Issue Challenge sync
audit-freshness:
	./bin/dipistan sync-retractions --ledger ../dipistan-ledger
	./bin/dipistan sync-challenges --repo dipistan-ledger
	./bin/dipistan check-ttl --ledger ../dipistan-ledger

# 3. Full Enterprise CI on local machine (Schemas + Graph Integrity + Golden Eval + Signing)
ci: check-fast
	go test -race ./...
	./bin/dipistan eval-golden --dataset ../dipistan-ledger/benchmarks/genomics-golden-v1.jsonl --max-hallucination 0.005
	./bin/dipistan compile-shards --ledger ../dipistan-ledger
	./bin/dipistan sign-manifest --ledger ../dipistan-ledger --key ~/.dipistan/keys/release_ed25519.key

# 4. Copy verified shards to Next.js & build 100% static export
build-web: ci
	./bin/dipistan sync-web-data --from ../dipistan-ledger/compiled-shards --to ../dipistan-web/public/data
	cd ../dipistan-web && npm run lint && npm run build

# 5. Zero-cost direct static upload to Cloudflare Pages CDN (no binary bloat in Git)
deploy: build-web
	cd ../dipistan-web && npx wrangler pages deploy ./out --project-name=dipistan
```