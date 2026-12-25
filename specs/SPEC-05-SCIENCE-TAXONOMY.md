# SPEC-05: Science Taxonomy — Fields, Splits, Merges and Black Swans

**Status:** BINDING as of 2026-12-15 (`spec_version_locked` `2.2.0`). The supervisor answered D1–D5 in section 11; this is now the implementation contract for `BUILD-031`…`BUILD-033`, `WEB-012`, `DATA-006` and `DATA-007`.
**Owner requirements:** `VISION.md` R1 (classification of the sciences), R6 (splits and merges), R7 (Black Swans of every branch), R4 (an ordinary reader must understand it).
**Depends on:** SPEC-01 (ledger, IDs, schemas), SPEC-02 (MCP harness, gates), SPEC-03 (web).

---

## 1. The gap this spec closes

Dipistan today models **domains**: ten hand-picked technology areas (`DIP-DOM-*`, `ontology/core-enums.json`), each with its own ontology file and a Gate-4 approval. A domain is a *content container*: it decides which sources are in scope and which vocabulary is canonical.

A domain is **not** a classification of science:

- There is no record that genomics is a subfield of biology, that molecular biology split from biochemistry, or that bioinformatics emerged where biology met computing.
- The twelve locked edge types (`FOUNDED`, `BASED_ON`, `REPLACED_BY`, `INSPIRED_BY`, `COLLABORATED_WITH`, `CRITIQUED`, `CONTRADICTS`, `PATENTED_BY`, `BUILT_BY`, `REVIVED`, `MADE_EXTINCT`, `ANALYTICAL_LINK`) contain no relation that means *is a subfield of*, *split from*, or *merged into*.
- The reader cannot see the shape of science: only a flat list of ten cards, nine of them locked.

R1 and R6 therefore cannot be satisfied by content alone; they need one new node type, four new edge types and one derived shard.

---

## 2. Design in one paragraph

A **Field** is an entity (not a new ledger file) whose `canonical_ref.scheme` is `DIP_FIELD` and whose `code` is a lowercase ASCII slug. The classification is expressed **entirely as bi-temporal edges** between Field entities, using four new relation types. Every taxonomy edge carries at least one supporting claim, so the shape of science is sourced exactly like every other fact in the ledger: no claim, no edge. A build step derives `fields-index.json` and `taxonomy.json` from those edges, and the web renders a tree, a split/merge timeline and the Black Swans attached to each field.

Why an entity and not a new JSONL file: the ledger already has one append path, one ID scheme, one edge store, one graph compiler and one Gate-2 queue. Adding `ledger/fields.jsonl` would duplicate all five and let the two stores disagree. The cost of the entity route is that a Field has no free-form description column; that is deliberate — a field's definition is a **claim**, not an editorial blurb.

---

## 3. New node type: `Field`

`ontology/core-enums.json` gains `Field` to `node_types` (11 total) and the entity schema gains the corresponding scheme.

| Property | Value |
|---|---|
| `node_type` | `Field` |
| `canonical_ref.scheme` | `DIP_FIELD` |
| `canonical_ref.code` | lowercase ASCII slug, `^[a-z0-9][a-z0-9-]{1,62}$` (e.g. `genomics`, `molecular-biology`, `bioinformatics`) |
| `entity_id` | `DIP-ENT-` + first 12 hex of `SHA256("Field:DIP_FIELD:" + code)` — unchanged rule (SPEC-01 §2) |
| `labels` | `{ "en": "Genomics" }`; other locales are allowed by the existing multilingual `labels` map and stay empty until that locale is published |
| `aliases` | registered short forms and historical names (e.g. `"gene technology"`); they feed the existing alias registry (BUILD-015) |
| `status` | `active` \| `contested` \| `retired` — `retired` is used when a field ceased to exist as an independent branch |

A Field never carries prose. Its definition, its founding and its death are claims.

---

## 4. New edge types

Four relation types are added to `edge_types` and to `schemas/edge.schema.json`:

| Relation | Direction | Meaning | `valid_to` |
|---|---|---|---|
| `SUBFIELD_OF` | child → parent | the child is a recognised subfield of the parent; both persist | `null` while the relation holds |
| `SPLIT_FROM` | new field → source field | the new field was constituted by separating from the source; the source persists, reduced | `null` |
| `EMERGED_FROM` | new field → origin | the field arose out of an origin that was not itself a field of the same kind (a practice, a tool, an industry) | `null` |
| `MERGED_INTO` | field → successor | the field ceased to exist as an independent branch and became part of the successor; the **source** entity's `status` becomes `retired` and this edge gets `valid_to` = merge year | set to the merge year |

`SPLIT_FROM` and `EMERGED_FROM` differ in what the origin was: a field that divides (physics → condensed-matter physics) versus a field constituted by a new capability (computing practice → computer science). The distinction matters to the reader, who asks "was it always a science?".

Two more types are **deliberately excluded** from this draft and would each need their own spec change: `RENAMED_TO` (a rename is an alias plus a dated claim, not a new relation) and `INTERDISCIPLINARY_WITH` (a symmetric relation the reader does not need before the tree itself exists).

---

## 5. Invariants (all enforced in Go, before any model call)

1. **Field endpoints.** `SUBFIELD_OF`, `SPLIT_FROM`, `EMERGED_FROM`, `MERGED_INTO` require both endpoints to be `node_type == "Field"`. A claim about a gene is not a taxonomy edge.
2. **Sourced classification.** A taxonomy edge requires `supporting_claim_ids.length >= 1` (the general edge schema allows zero; the taxonomy types must not). The supporting claim's subject or object must be one of the two fields (the existing edge check from BUILD-020 applies unchanged).
3. **Acyclic hierarchy.** The directed graph of `SUBFIELD_OF` ∪ `SPLIT_FROM` ∪ `EMERGED_FROM` ∪ `MERGED_INTO` must stay acyclic; the writer refuses an edge that would close a cycle.
4. **Temporal coherence.** `edge.valid_from >= from_field.valid_from` and `valid_to >= valid_from`; a child cannot be older than its parent, and a merged field cannot merge before it existed.
5. **Multi-parent allowed (DAG).** A Field may have any number of `SUBFIELD_OF` parents; D3 chose the DAG because it is truthful for interdisciplinary fields. The writer refuses only a self-edge and a cycle. The reader renders one **primary parent** first (the oldest `SUBFIELD_OF` edge) and labels the rest "also classified under".
6. **Merge is terminal.** A Field with an active `MERGED_INTO` edge cannot also gain a new `SUBFIELD_OF` child without a Gate 2 decision; the writer refuses and queues it.
7. **Retirement is additive.** No row is deleted: a merge appends an event that sets `valid_to` and `status: "retired"` (SPEC-01 §4.3, zero physical deletion).
8. **Publication needs a definition, not a narrative (D5).** A field page is published when the field has at least one `supporting_claim_ids`-backed taxonomy edge (so it is placed in the tree) **or** at least one claim that defines it. The page then says in words that its Gate-3 narrative has not been approved yet. A field with no claim at all is still not rendered, not even as a placeholder: an unsourced branch stays invisible.
   *Consequence of D5:* invariant 8 of the draft required a Gate-3 narrative before any page. The supervisor chose to publish the sourced definition early so the tree can be walked; the page must never imply a narrative exists when it does not.

---

## 6. Black Swans per field (R7)

The existing Black Swan record already has `domain_id` and `supporting_claim_ids` (`schemas/black-swan.schema.json`). Two additive changes:

- `field_ids`: array of `DIP-ENT-*` referencing Field entities; at least one of `domain_id` or `field_ids` is required.
- A field page lists its Black Swans under "What could end this field", each one bound to its Tier-1 sources as today.

`dip_propose_special` (BUILD-022) gains the `field_ids` check: every referenced Field must exist and be `active` or `retired`, and the record's `domain_id` must still be in scope.

The same applies to Graveyard records: a retired *technology* stays as it is; a retired *field* uses the Field entity's `retired` status, not a Graveyard record. The two must not be confused in the UI.

---

## 7. Derived shards and web surfaces

Two new shards per build (compiled by `dipistan compile-shards`, signed by the same manifest). They are domain-neutral, so they live in `compiled-shards/taxonomy/`, not under a domain slug. The manifest needs no format change: it already hashes every file under `compiled-shards/`.

```json
// compiled-shards/taxonomy/fields-index.json  (one entry per Field, < 200 KB for 5,000 fields)
{
  "shard_format": 1,
  "fields": [{
    "field_id": "DIP-ENT-...", "slug": "genomics",
    "labels": { "en": "Genomics" }, "aliases": { "en": ["gene technology"] },
    "parent_ids": ["DIP-ENT-..."], "child_ids": ["..."],
    "relations": [{ "type": "SPLIT_FROM", "target": "DIP-ENT-...", "valid_from": "1977", "valid_to": null, "role": "origin", "claim_ids": ["DIP-CLM-..."] }],
    "status": "active", "claim_count": 12, "source_count": 9,
    "definition_claim_ids": ["DIP-CLM-..."], "definition_claim_id": "DIP-CLM-...", "black_swan_ids": ["DIP-SWN-..."], "valid_from": "1977", "valid_to": null
  }]
}
```

`definition_claim_ids` is the list of published claims that name the field as subject or object (BUILD-033). `definition_claim_id` is the one claim a human reviewer approved as saying what the field is, or `null`; the field page opens with it, and with no definition when it is `null` (ADR-0070). `parent_ids`/`child_ids` keep every `SUBFIELD_OF` parent (DAG, D3); `relations` holds the split, emerge and merge events with their role from this field's side. `valid_from` is the earliest `SPLIT_FROM`/`EMERGED_FROM` year, `valid_to` the merge year. `black_swan_ids` lists every Black Swan whose `field_ids` names the field (sorted and deduplicated; `[]` when none exist, `BUILD-035`).

```json
// compiled-shards/taxonomy/taxonomy.json  (the whole tree, nodes + edges, for the SVG/WebGL view)
{ "shard_format": 1, "layout": "concentric-rings-v1", "bounds": { "min_x": -80, "min_y": -80, "max_x": 80, "max_y": 80 },
  "nodes": [{ "field_id": "...", "slug": "...", "labels": {...}, "status": "active", "parent_ids": [...], "claim_count": 12, "x": 0, "y": 0, "degree": 3 }],
  "edges": [{ "edge_id": "...", "from_entity_id": "...", "to_entity_id": "...", "relation_type": "SUBFIELD_OF", "valid_from": "2001", "valid_to": null, "claim_ids": [...] }] }
```

`cross_domain_edges` in `taxonomy.json` lists the active relations of any type whose two entities share no domain; a domain `subgraph.json` cannot hold them, and the global graph draws them.

The layout is the same deterministic ring layout as a domain subgraph: the fields are ordered by degree and then by id, so two compilations from one commit produce byte-identical shards. `degree` counts the taxonomy edges touching the field.

Web routes (SPEC-03 extension):

| Route | Content |
|---|---|
| `/[locale]/fields/` | The tree of science: collapsible outline plus a treemap sized by claim count. Locked fields are shown with their real status, never invented content. |
| `/[locale]/fields/[slug]/` | One field: plain-language definition (the first factual sentence, claim-bound), parent chain, split/merge timeline on the same bi-temporal axis as the existing graph, its Black Swans, its graveyard, its claims and sources. |
| `/[locale]/fields/[slug]/graph/` | Reuses View 08 over the taxonomy neighbourhood. |

Reader (R4): every field page opens with one sentence an ordinary reader can follow, marked `factual` and bound to a claim, followed by "Where this came from" (parent and split year) and "What it became" (children and merges). No field page may open with a list of names or dates.

**Static export with no published field.** Next.js 16 refuses to export a dynamic route whose `generateStaticParams()` returns an empty array. Before the first field is published, the two `[slug]` routes therefore export one build-time sentinel address, `/[locale]/fields/__no-field-published__/` (plus its `/graph/`), which renders the site's not-found surface: no `<h1>` of a field, no link, no sitemap entry (`WEB-012`, ADR-W006). The sentinel is a build artefact of the empty state, not a ledger slug: `dip_propose_field` refuses the name at its slug validator (a field slug must start with a lowercase letter or digit, so a leading underscore can never be a field), long before the reserved-route list applies. As soon as one field is published the sentinel disappears from the export.

---

## 8. MCP harness changes

| Tool | Change |
|---|---|
| `dip_resolve_entity` | returns an existing `Field` by its `DIP_FIELD` reference; an unregistered slug is refused with `ERR_FIELD_NOT_PROPOSED`, so resolution cannot bypass the Gate 2 decision |
| `dip_propose_edge` | accepts the four taxonomy relation types; applies invariants 1–7 |
| `dip_propose_field` (new, 16th tool) | takes a lowercase slug, `labels.en` and optional aliases; validates the slug (2..63 characters, not a reserved web route), refuses a registered or already queued field, and enqueues a Gate 2 item of kind `entity`; it writes nothing to the ledger. No `valid_from`: a field is dated by its `SPLIT_FROM`/`EMERGED_FROM` edges. A field may share a slug with a content domain (section 10) |
| `dip_propose_special` | accepts `field_ids` (section 6, `BUILD-035`): a Black Swan needs `domain_id`, `field_ids` or both; every `field_ids` entry must exist as a `Field` with status `active` or `retired`; field-only swans are keyed by `DIP-SWN-` + hash of sorted `field_ids` and normalized `title_en` |

The extractor playbook gains a taxonomy section: a claim may support a taxonomy edge only if it states the relationship in words (e.g. "molecular biology emerged from biochemistry"), never if the relationship was inferred from the shape of a curriculum.

---

## 9. Gates

| Action | Gate |
|---|---|
| Create a Field | Gate 2 (it is a classification claim) |
| Add a taxonomy edge | Gate 2, because the edge carries claims |
| Approve a field page narrative | Gate 3, like every narrative |
| Activate a field for content work (sources, claims) | Gate 4, exactly like a domain today |

A taxonomy change that would **retire** a field is Gate 2 plus a note in the decision log; it is never automatic.

---

## 10. Migration of the ten existing domains

The ten `approved_domains` become root or near-root Fields, one to one, keeping their slugs so no URL breaks:

| Domain | Field | First taxonomy edge (to be sourced, not assumed) |
|---|---|---|
| `DIP-DOM-GENOMICS` | `genomics` | `SUBFIELD_OF` molecular biology |
| `DIP-DOM-SYNTH_BIO` | `synthetic-biology` | `EMERGED_FROM` genetic engineering |
| `DIP-DOM-AI_LLM` | `ai-language-models` | `SUBFIELD_OF` artificial intelligence |
| `DIP-DOM-QUANTUM` | `quantum-computing` | `EMERGED_FROM` quantum physics |
| `DIP-DOM-ENERGY` | `energy-storage` | `SUBFIELD_OF` energy engineering |
| `DIP-DOM-ROBOTICS` | `robotics-embodied-ai` | `SUBFIELD_OF` robotics |
| `DIP-DOM-SPACE` | `space-systems` | `SUBFIELD_OF` aerospace engineering |
| `DIP-DOM-MATERIALS` | `advanced-materials` | `SUBFIELD_OF` materials science |
| `DIP-DOM-SEMICON` | `semiconductors-compute` | `SUBFIELD_OF` electronics |
| `DIP-DOM-BCI` | `brain-computer-interfaces` | `EMERGED_FROM` neuroengineering |

**The parent names above are placeholders, not facts.** Every one of them must arrive as a claim with a Tier 1/2 source; a field whose parent cannot be sourced stays a root with an explicit "classification not yet sourced" state, which is honest and visible.

Domains are not removed. A domain remains the content-scope container; a Field is the classification node. One Field may back several domains later, and a domain may cover part of a field.

---

## 11. Decisions (locked 2026-12-15)

| # | Decision | Consequence in this spec |
|---|---|---|
| **D1** | **Hybrid:** OECD Fields of Science (Frascati 2007) is the initial skeleton, but no edge is ever imported — every taxonomy edge still needs its own claim and Tier 1/2 source. OECD only tells us which fields are worth looking for, never that a relation is true. | `DATA-006` seeds field names from OECD where they exist, and each parentage must be sourced separately; a field whose parent cannot be sourced stays a root marked "classification not yet sourced". |
| **D2** | **Unlimited depth, only where sources exist.** | No depth constant in the schema or the compiler; the renderer collapses to two levels by default and expands on demand. A field is never invented to fill a level. |
| **D3** | **DAG: multiple parents allowed.** | Invariant 5 rewritten; the writer checks acyclicity across `SUBFIELD_OF`/`SPLIT_FROM`/`EMERGED_FROM`/`MERGED_INTO`; the reader shows a primary parent plus "also classified under". |
| **D4** | **Scope now: science + technology + medicine.** The infrastructure must still be able to hold every science, including social sciences and humanities, without a schema change. | The `Field` node type and the relation types are domain-neutral; no enum lists "allowed sciences". OECD's six major fields (natural sciences, engineering and technology, medical and health sciences, agricultural sciences, social sciences, humanities) are all representable; only the first three are seeded now. |
| **D5** | **Publish a field as soon as it has a sourced definition**, with an explicit "narrative not yet approved" state. | Invariant 8 rewritten. A field with no claim at all is still invisible. |

`spec_version_locked` moves to `2.2.0` in all three repositories with ADR-0054.

---

## 12. Backlog this spec creates

| Task | Repo | Status | Scope |
|---|---|---|---|
| `BUILD-031` | engine | COMPLETED | Add `Field` + four relation types to the enums and schemas; implement the invariants in the edge writer; tests for cycle, temporal and merge-terminal refusals |
| `BUILD-032` | engine | COMPLETED | `dip_propose_field` as the 16th MCP tool with the Gate 2 queue entry (ADR-0056) |
| `BUILD-033` | engine | COMPLETED | Compile `fields-index.json` and `taxonomy.json`; extend the manifest and the graph layout (ADR-0057) |
| `BUILD-035` | engine | COMPLETED | Let a Black Swan carry `field_ids` (section 6): schema, `dip_propose_special` active/retired Field check, field-scoped ID, and `black_swan_ids` in `fields-index.json` (ADR-0058) |
| `WEB-012` | web | COMPLETED | Field tree, field page and field graph in both surfaces, English-only like the rest (ADR-W006) |
| `DATA-006` | ledger | PENDING | Seed the ten fields with sourced definitions and parentage (no unsourced parent) |
| `DATA-007` | ledger | PENDING | One Black Swan per active field, sourced at Tier 1 (R7) |

---

## 13. Non-goals

- No automatic classification by an LLM. A model may propose a taxonomy edge with a quote; a gate decides it.
- No import of an external classification database as truth. An external scheme may name a field; a claim must still justify the edge.
- No renames, no deletions, no "current science map" that silently changes between builds.
- No field page for a field with zero claims (invariant 8), even if the field is famous.
