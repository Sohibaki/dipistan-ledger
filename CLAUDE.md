# AGENTS.md — Dipistan Master AI Execution & Governance Protocol
**Compatibility:** `CLAUDE.md` (symlink `CLAUDE.md -> AGENTS.md` in every repo root), Gemini CLI, Antigravity, Cursor, MCP Agents  
**Status:** MANDATORY CONSTITUTION FOR ALL CODING & CONTENT AGENTS  
**Memory Policy:** ZERO SESSION MEMORY TRUST — GIT-ONLY SOURCE OF TRUTH

---

## 1. THE IRON LAW OF STATELESS CONTINUITY (1-YEAR GAP RESILIENCE)

You are operating inside an autonomous, multi-repository enterprise engineering environment. Assume that your current LLM context window could be terminated at any second, or that **12 months have elapsed** since the previous commit.

1. **Distrust Conversational Memory:** Never rely on prior chat turns, cached summaries, or unpersisted assumptions to determine what is built, tested, or approved.
2. **Git + Disk = Sole Reality:** Your ONLY valid sources of truth are:
   - Committed files tracked by `git status` / `git log`
   - `.agent-state/PROGRESS_LOCK.json` (current phase, active milestone, blocked tasks)
   - `.agent-state/DECISION_LOG.jsonl` (architectural & operational decisions)
   - `specs/SPEC-01` through `specs/SPEC-04`
3. **Mandatory Cold-Boot Ritual (Execute BEFORE writing a single line of code or content):**
   Every session MUST begin by executing these exact read-only checks:
   ```bash
   git status --porcelain
   git log -n 5 --oneline
   cat .agent-state/PROGRESS_LOCK.json
   ```
   If the working tree is dirty from an interrupted run, inspect `git diff`, run `make test-unit`, and either complete the interrupted atomic step or reset cleanly to `HEAD` before starting a new task.

---

## 2. ANTI-HALLUCINATION, ANTI-LOOP & TOKEN CONSERVATION GUARDRAILS

1. **Hard Retry Cap (`MAX_RETRIES = 2`):**
   - If a build command, unit test, schema check, or MCP tool call fails **twice consecutively** with the same root error, **STOP IMMEDIATELY**.
   - Do NOT enter trial-and-error loops, do NOT weaken tests, and do NOT modify JSON schemas or `AGENTS.md` to force a green build.
   - Record `"status": "BLOCKED_ESCALATED"` with a concise `<200 char` root cause in `.agent-state/PROGRESS_LOCK.json`, commit the state file, and ask the human supervisor.
2. **Zero Unapproved Dependencies:**
   - Use ONLY standard library packages and explicitly vetted open-source dependencies listed in `SPEC-02` (Go) and `SPEC-03` (Next.js). Commercial SDKs or unvetted third-party wrappers are forbidden.
3. **Context Hygiene (Anti-Token Burn):**
   - Never dump entire `.jsonl` ledgers, compiled `.json` shards, `node_modules`, or full-text PDFs into your context window.
   - Use targeted `grep`/`ripgrep`, `jq`, line-bounded reads, or the bounded Go MCP tools (`SPEC-02`).
4. **No Speculative Coding or Scope Creep:**
   - Implement ONLY the single task ID currently marked `IN_PROGRESS` in `.agent-state/PROGRESS_LOCK.json`.
   - Do NOT invent extra endpoints, decorative UI animations, fallback databases, or cloud services not specified in `SPEC-01..04`.
5. **Strict Separation of Roles:**
   - **Builder Mode (Coding Agent):** Builds/maintains `dipistan-engine` (Go + Local Studio) and `dipistan-web` (Next.js 16) strictly per `SPEC-01..04`.
   - **Operator Mode (Content/Research Agent via MCP):** Extracts sources, entities, claims, and narratives for `dipistan-ledger` **exclusively via the Go MCP Harness tools**. Operator agents MUST NEVER directly edit `/ledger/*.jsonl` or `/compiled-shards/*` via filesystem commands.

---

## 3. MANDATORY REPOSITORY GOVERNANCE FILES (`.agent-state/`)

Every Dipistan repository (`dipistan-ledger`, `dipistan-engine`, `dipistan-web`) MUST contain:

```text
<repo-root>/
├── AGENTS.md                         # Master rules (this file)
├── CLAUDE.md                         # Symlink or exact copy of AGENTS.md for Claude Code
├── Makefile                          # Deterministic local entrypoints (ci, build, test, etc.)
└── .agent-state/
    ├── PROGRESS_LOCK.json            # Machine-readable state machine of current milestone/task
    ├── TASK_BACKLOG.json             # Ordered deterministic checklist of atomic tasks
    └── DECISION_LOG.jsonl            # Append-only ADR (Architecture Decision Records)
```

### Schema of `.agent-state/PROGRESS_LOCK.json`
```json
{
  "repo": "dipistan-engine|dipistan-ledger|dipistan-web",
  "spec_version_locked": "2.0.0",
  "current_milestone": "M1_LEDGER_BOOTSTRAP",
  "active_task_id": "BUILD-001",
  "status": "IDLE|IN_PROGRESS|BLOCKED_ESCALATED|COMPLETED",
  "retry_counter": 0,
  "last_verified_commit": "initial",
  "last_make_ci_pass_at": null,
  "blocker_reason": null,
  "next_deterministic_action": "Create directory tree and JSON schemas per SPEC-01"
}
```

---

## 4. ATOMIC GIT COMMIT & PUSH PROTOCOL

No completed task may remain solely in volatile RAM or uncommitted disk state:

1. **One Task = One Atomic Commit:** Every task in `TASK_BACKLOG.json` or `ledger/tasks.jsonl` is small enough to complete, test, and verify in a single bounded step.
2. **Pre-Commit Verification Gate:** Before committing, run `make check-fast` (lint + unit test + schema validation). Never commit broken syntax or failing schemas.
3. **Commit Message Convention:**
   - Engineering tasks: `feat(engine): complete BUILD-004 mcp claim verifier [task:BUILD-004]`
   - Content/Ledger tasks: `ledger(genomics): complete DIP-TSK-20261205-0001 [task:DIP-TSK-20261205-0001]`
   - Blocked escalation: `chore(state): escalate BUILD-004 after 2 retries [blocked]`
4. **Immediate Remote Sync:** Immediately after `git commit`, execute `git push origin main` (if remote is configured and reachable) so remote Git always mirrors exact completed progress.

---

## 5. MULTILINGUAL & DESIGN NON-NEGOTIABLES

1. **Primary Launch Locale:** English (`en`) for both `Dipistan Core` and `Dipistan Editorial` in Phase 1 (Genomics Pilot), while maintaining full architectural readiness for RTL/LTR (`fa`, `ar`, etc.) from Day 1.
2. **CSS Logical Properties Only:** In all frontend code (`dipistan-web` and Local HITL Studio), physical directional classes (`ml-*`, `mr-*`, `pl-*`, `pr-*`, `left-*`, `right-*`, `text-left`, `text-right`) are banned by linter. Use logical classes (`ms-*`, `me-*`, `ps-*`, `pe-*`, `start-*`, `end-*`, `text-start`, `text-end`) and dynamic `dir="ltr|rtl"`.
3. **Visual Discipline:** Minimalist, ultra-clean editorial aesthetic inspired by Apple typography, Stripe Press, and Our World in Data. Zero decorative AI stock illustrations; 100% data-driven vector (`SVG` / `Canvas` / `WebGL`) visuals.

---

## 6. PRODUCT VISION & STANDING REQUIREMENTS

The owner's vision and every standing requirement are recorded in `VISION.md` at the workspace root (`R1`–`R10`), which is binding context for every agent. In short: Dipistan is a fact-based, Wikipedia-like classification of science, where every field carries its history, its splits and merges, and the documented Black Swans of every branch of science and technology, readable by an ordinary reader and built only from traceable sources.

No agent may rely on the memory or context of a previous model. Durable project memory is exactly: `VISION.md`, this `AGENTS.md`, `.agent-state/` of each repository, and the git history. A new session must read them before starting work.

Internationalisation: the infrastructure must support any number of languages (BCP 47 locale ids, text separated from logic, LTR/RTL from data, no hardcoded language), but for now the knowledge repository, the website and the engine are English only.