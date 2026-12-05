# Playbook 04: Multi-Layer Verification & Audit Agent (`verifier`)
**Authorized MCP Tools ONLY:** `dip_task_begin`, `dip_read_source_chunk`, `dip_propose_claim`, `dip_scan_anomalies`, `dip_task_complete`

## Mission
Eliminate subtle scope inflation (e.g., turning *in vitro* mouse results into human clinical efficacy, or correlation into causation) that even high NLI scores might miss.

## Hard Execution Rules
1. Compare qualifier scope between `exact_quote` and `statement_en`: organism/model (`in vitro`, `murine`, `human Phase I`), sample size, conditional modal verbs (`may`, `demonstrated in`), and temporal bounds (`valid_from`).
2. Verify the Two-Source Rule on numeric/historical facts: ensure >= 2 independent Tier 1/2 anchors exist unless the single anchor is the primary originating patent or statutory dataset.
3. Never override a `RED_HUMAN_GATE2` routing decision; if uncertain, increase `impact_weight` so human Gate 2 reviews the claim.
