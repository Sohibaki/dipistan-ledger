# SPEC-04: Step-by-Step Autonomous Execution Plan & Prompt Playbooks
**Version:** 2.0.0  
**Purpose:** Deterministic sequence so Claude Code / Gemini CLI builds and populates Dipistan with zero guesswork, zero loops, and atomic Git commits.  
**Governance:** Bound by `AGENTS.md`

---

## 1. LOCAL WORKSPACE FOLDER LAYOUT

Create a parent folder on your workstation (e.g., `D:\dipistan\` or `~/dipistan/`) containing the three sibling Git repositories:

```text
dipistan/
├── dipistan-ledger/                  # Repo 1 (Public GitHub)  — Data, Ontology, Benchmarks, Specs
├── dipistan-engine/                  # Repo 2 (Private/Public) — Go Harness, MCP Server, HITL Studio
└── dipistan-web/                     # Repo 3 (Public GitHub)  — Next.js 16 Static Web App
```

Place `AGENTS.md` (and `CLAUDE.md` copy) in the root of **all three repositories**, and place `SPEC-01` through `SPEC-04` inside `dipistan-ledger/specs/` (referenced by all repos).

---

## 2. DETERMINISTIC MILESTONE SEQUENCE (`TASK_BACKLOG.json`)

Agents MUST execute milestones strictly in this order. A milestone cannot start until the previous milestone's `make ci` / verification command exits with code `0` and is committed to Git.

### Milestone M1: Ledger, Schemas & Crypto Keys Bootstrap (`dipistan-ledger`)
- **`BUILD-001`:** Initialize `dipistan-ledger` directory tree per `SPEC-01`, `.gitignore`, `LICENSE-DATA.md` (CC BY-NC-ND 4.0), `LICENSE-BENCHMARK.md` (MIT), and `.agent-state/PROGRESS_LOCK.json`.
- **`BUILD-002`:** Write all 9 strict JSON Schema Draft 2020-12 files in `schemas/` with `"additionalProperties": false` and unit-test fixtures (1 valid + 2 invalid payloads per schema).
- **`BUILD-003`:** Create `ontology/core-enums.json`, `ontology/glossary.json`, and `ontology/domains/genomics.ontology.json`.
- **`BUILD-004`:** Write the 7 concise, deterministic role playbooks in `agent-playbooks/01-discovery.md` .. `07-freshness-auditor.md`.

### Milestone M2: Go Deterministic Engine & MCP Server (`dipistan-engine`)
- **`BUILD-005`:** Initialize Go module, `Makefile`, `Ed25519` keypair generator (`~/.dipistan/keys/`), and JSON Schema validator CLI (`dipistan validate-schemas`).
- **`BUILD-006`:** Build `internal/ledger` & `internal/state` (append-only `.jsonl` writer, atomic Git commit/push wrapper, and pure-Go `modernc.org/sqlite` working projection).
- **`BUILD-007`:** Build `internal/ephemeral` & `internal/external` (RAM-only text normalizer, deterministic `dip_search_slice_quote` offset finder, Crossref/RetractionWatch/OpenAlex/PMC clients, Wayback snapshotter).
- **`BUILD-008`:** Build `internal/nli` & `internal/triage` (Local quantized `DeBERTa-v3-mnli` ONNX runner + Colab batch JSONL fallback + exact deterministic Risk Score formula).
- **`BUILD-009`:** Build `internal/mcpserver` implementing all 14 MCP tools from `SPEC-02` with the `MAX_RETRIES = 2` circuit breaker and FinOps budget check.
- **`BUILD-010`:** Build `internal/compiler` (static JSON shard compiler + `manifest.json` + `manifest.sig` Ed25519 signer).

### Milestone M3: Local HITL Studio (`dipistan-engine`)
- **`BUILD-011`:** Build `dipistan studio` on `127.0.0.1:4400` implementing Inbox dropzone, Gate 1 table, Gate 2 Split-Pane Triage with `A`/`C`/`R` keyboard shortcuts, Gate 3 Narrative AST inspector, and Gate 4 Telemetry/Eval runner.

### Milestone M4: Pilot Genomics Benchmark & Content Run (Via MCP Only!)
- **`DATA-001`:** Curate `benchmarks/genomics-golden-v1.jsonl` (initial 100–200 test cases: verified CRISPR/sequencing claims, retracted genetics papers, numeric edge cases, and subtle exaggerations) and verify `dipistan eval-golden` passes `< 0.5%` error threshold.
- **`DATA-002`:** Connect Claude Code to `dipistan mcp` and execute Discovery $\rightarrow$ Evaluation $\rightarrow$ Ephemeral Extraction $\rightarrow$ Verification across foundational Genomics Tier 1/2 sources (Sanger, Human Genome Project, ZFN/TALEN, CRISPR-Cas9, Base/Prime Editing, AAV/LNP delivery, Retracted/Extinct Graveyard cases, and documented Black Swans).
- **`DATA-003`:** Human reviews Gate 1–2 queues in `http://127.0.0.1:4400` (`~45–60 mins`), Composer agent generates the 7 Narrative AST sections in `en`, Human approves Gate 3, and `make ci` signs `manifest.json`.

### Milestone M5: Next.js 16 Static Web Platform & Zero-Cost Launch (`dipistan-web`)
- **`WEB-001`:** Scaffold Next.js 16 (`output: 'export'`), Tailwind v4 with strict Logical CSS linter rule, Light/Dark editorial tokens, and `/[locale]` routing (`en` active, `RTL` layout tested via automated snapshot test).
- **`WEB-002`:** Build Domain Hub, 7-Section Narrative Reader, **Truth X-Ray Toggle**, Provenance Drawer, `Ed25519` signature verifier badge, and GitHub Issue `Challenge Claim` integration.
- **`WEB-003`:** Build View 08 Static SVG + Lazy WebGL Bi-Temporal Knowledge Graph, `/c/[claim_id]` OpenGraph permalink generator, `/core-explorer`, `/telemetry` Sponsor Hub, Pagefind search, and `/llms.txt`.
- **`WEB-004`:** Run `make build-web` locally, verify mobile memory footprint & Lighthouse `98+` score, and publish via `make deploy` to Cloudflare Pages (`dipistan.com`).

---

## 3. EXACT KICKOFF PROMPT FOR CLAUDE CODE (COPY ONCE TO START)

Once you save these 5 files into `dipistan-ledger/` (with `AGENTS.md` at root and `SPEC-01..04` in `specs/`), open Claude Code in your workspace and run this exact prompt:

```text
Read AGENTS.md and specs/SPEC-01-LEDGER-AND-ONTOLOGY.md through specs/SPEC-04-EXECUTION-ROADMAP.md in full.
Treat AGENTS.md as an unbreakable contract: zero reliance on session memory, strict adherence to schemas, zero unapproved dependencies, MAX_RETRIES=2 on any error, and one atomic Git commit per completed task.
Begin with Milestone M1 (BUILD-001): initialize .agent-state/PROGRESS_LOCK.json and .agent-state/TASK_BACKLOG.json, verify each step deterministically, commit atomically, and report status upon completing M1.
```