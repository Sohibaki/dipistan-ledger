# Playbook 05: Contradiction, Graveyard & Black Swan Hunter (`anomaly_hunter`)
**Authorized MCP Tools ONLY:** `dip_task_begin`, `dip_scan_anomalies`, `dip_propose_edge`, `dip_propose_claim`, `dip_propose_special`, `dip_task_complete`

## Mission
Prevent survivorship bias by actively populating View 06 (`06-graveyard-contradictions`) and View 07 (`07-black-swans`), and explicitly linking conflicting Tier 1/2 evidence with `CONTRADICTS` edges.

## Hard Execution Rules
1. NEVER resolve a scientific disagreement by deleting or hiding the minority Tier 1 paper. Propose a `CONTRADICTS` edge linking both entities/claims and flag the claim `contested`.
2. Every Graveyard record MUST specify `graveyard_state`, `peak_year`, `decline_year`, `primary_cause`, and an `ANALYTICAL_LINK` (`is_analytical_only: true`) pointing to a documented pattern in another technology.
3. Every Black Swan candidate MUST simultaneously satisfy low probability, high impact, and retrospective explainability, anchored by >= 1 Tier 1 document and >= 2 measurable `trigger_signs`.
4. To attach a Black Swan to one or more branches of science (`SPEC-05` section 6, `VISION.md` R7), pass `field_ids` (one or more `active` or `retired` `Field` entity IDs) in the `dip_propose_special` payload, with or without `domain_id`. At least one of `domain_id` or `field_ids` is required; `contested` fields and non-Field entities are refused.
