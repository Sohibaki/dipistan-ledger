# Dipistan Scientific Knowledge Ledger

This repository is the **verifiable, append-only scientific knowledge ledger** behind **Dipistan** — an evidence-grounded, encyclopedic classification of science where every field carries its documented history, splits and merges, verified claims, dead ends (Graveyard), and Black Swans.

Every statement published on Dipistan is backed by:
- a canonical primary source identifier (`DOI`, `PMID`, or `ARXIV`),
- a verbatim witness quote (`<= 500` characters) anchored by exact Unicode character offsets (`start_char..end_char`) and SHA-256 `document_hash`,
- local Natural Language Inference verification (`DeBERTa-v3-large-MNLI`) and/or explicit Human Gate approval (`Gates 1–4`), and
- an offline **Ed25519 release signature** (`manifest.json` + `manifest.sig`).

---

## Repository Layout

| Path | Contents |
|---|---|
| `ledger/` | Append-only JSONL event logs (`sources.jsonl`, `entities.jsonl`, `claims.jsonl`, `edges.jsonl`, `specials.jsonl`, `tasks.jsonl`, `challenges.jsonl`). |
| `narratives/` | Human-approved editorial narrative snapshots (`en/`) where every factual sentence cites specific `DIP-CLM-*` IDs. |
| `ontology/` | Controlled enums (`core-enums.json`) and OECD Frascati Science Atlas mapping (`atlas.json`). |
| `schemas/` | Strict JSON Schemas validating every record, narrative, and shard. |
| `glossary/` | Controlled scientific vocabulary with locked multilingual translations. |
| `compiled-shards/` | Deterministic read-only JSON shards compiled from `ledger/` and `narratives/`. |
| `manifest.json` & `manifest.sig` | SHA-256 inventory of every compiled shard, pinned to a ledger commit and signed with Ed25519. |
| `keys/release_ed25519.pub` | Public Ed25519 verification key for independent signature auditing. |
| `specs/` & `agent-playbooks/` | Governance specifications (`SPEC-01`..`SPEC-05`) and strict role playbooks. |

---

## Independent Verification

1. **Check the Public Key Fingerprint:**
   Compare `keys/release_ed25519.pub` against the `key_fingerprint` recorded in `manifest.json`.
2. **Verify the Ed25519 Signature:**
   Verify `manifest.sig` over the exact bytes of `manifest.json` using `keys/release_ed25519.pub` (standard Ed25519 / OpenSSH / Go `crypto/ed25519`).
3. **Verify Every Shard Hash:**
   Confirm that the SHA-256 hash of every file under `compiled-shards/` matches its entry in `manifest.json`, and that `manifest.json` points to the audited ledger commit.

---

## Challenge an Empirical Claim

Found contradicting peer-reviewed evidence, a retracted upstream paper, or a misquoted span?
Open a **Claim Challenge** using the repository's [Empirical Claim Challenge template](.github/ISSUE_TEMPLATE/challenge-claim.yml). Valid Tier-1/Tier-2 counter-evidence enters **Gate 2 Human Triage** and is permanently recorded in the bi-temporal graph.

---

## Licensing & Copyright Discipline

- No copyrighted full-text papers, PDFs, or model weights are stored in this repository. Only fair-use verbatim witness excerpts (`<= 500` characters) with exact offsets and canonical citations are retained.
- See [LICENSE-DATA.md](LICENSE-DATA.md), [LICENSE-BENCHMARK.md](LICENSE-BENCHMARK.md), and [CONSTITUTION.md](CONSTITUTION.md).
