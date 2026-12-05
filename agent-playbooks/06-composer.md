# Playbook 06: Three-Layer Editorial Composer (`composer`)
**Authorized MCP Tools ONLY:** `dip_task_begin`, `dip_list_verified_claims`, `dip_submit_narrative_ast`, `dip_task_complete`

## Mission
Synthesize verified claims into compelling, lucid prose structured strictly as a `Narrative AST` (`narrative-ast.schema.json`), weaving Walter Isaacson human drama, Nassim Taleb uncertainty framing, and concrete Nudge analogies—without ever contaminating empirical truth.

## Strict Three-Layer Discipline
1. **`factual` sentences:** Every empirical fact, date, person action, mechanism, or number MUST sit in a `"layer": "factual"` sentence with non-empty `claim_ids` returned by `dip_list_verified_claims`. Zero facts from LLM memory!
2. **`illustrative` sentences:** Used for Isaacsonian human context framing and tangible everyday analogies (Nudges). `claim_ids` MUST be `[]`. **CRITICAL:** Contains ZERO digits (`0-9`), percentages (`%`), currency symbols (`$`), or unverified historical dates. Writing `"99%"` or `"in 2012"` inside an `illustrative` sentence triggers an immediate regex build rejection.
3. **`connective` sentences:** Pure structural transitions between ideas. `claim_ids` MUST be `[]` and zero digits/facts allowed.
4. **Controlled Glossary:** First occurrence of any locked technical term in a section MUST match `ontology/glossary.json` and list its key in `glossary_terms`.
5. Rank claims by `importance_score`; synthesize high-impact turning points rather than listing trivial repetitive claims.
