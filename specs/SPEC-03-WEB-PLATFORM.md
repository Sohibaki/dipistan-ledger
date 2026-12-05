# SPEC-03: Dipistan Web Platform, Editorial UI & Zero-Backend Architecture
**Version:** 2.0.0  
**Target Repository:** `dipistan-web`  
**Framework:** Next.js 16 (`App Router`, `output: 'export'` Static Site Generation), TypeScript, Tailwind CSS v4  
**Hosting:** Cloudflare Pages Free Tier (Unmetered Static CDN, Commercial/Sponsor Friendly)  
**Primary Launch Locale:** English (`en`), Native Bidirectional (`LTR` / `RTL`) Architecture  
**Governance:** Bound by `AGENTS.md`

---

## 1. DESIGN PHILOSOPHY: "EDITORIAL SCIENTIFIC PRECISION"

Dipistan MUST look like an authoritative institution—combining **Apple’s typographic restraint**, **Stripe Press’s bookish elegance**, and **Our World in Data’s analytical clarity**.
- **Strictly Forbidden:** Neon purple/cyan "AI gradients", glowing orbs, stock photos, robot icons, cluttered sidebars, chat popups, or ungrounded decorative graphics.
- **Color Palette (Semantic CSS Variables, Light Mode Default + Crisp Dark Mode):**
  - Paper Surface: `#FBFBF9` (warm archival paper) / Dark: `#0B0C0E`
  - Elevated Card: `#FFFFFF` / Dark: `#121417`
  - Primary Ink: `#111315` / Dark: `#F3F4F6`
  - Muted Secondary Ink: `#525866` / Dark: `#9CA3AF`
  - Hairline Border: `rgba(17, 19, 21, 0.09)`
  - Semantic Verification Accents (restrained, high-contrast):
    - `Verified Human`: Deep Emerald `#065F46`
    - `Verified Auto`: Slate Blue `#1E40AF`
    - `Contested / Contradicts`: Crimson Ochre `#B91C1C`
    - `Stale / TTL Warning`: Amber `#B45309`
- **Typography:**
  - Editorial Headings & Prose (`LTR`): High-legibility serif/sans pairing (`Newsreader` or `Source Serif 4` for long-form prose + `Inter` for UI controls).
  - Identifiers, Hashes, Numbers & Telemetry: `JetBrains Mono` with `font-variant-numeric: tabular-nums`.
  - `RTL` Ready Token: `--font-editorial-rtl` (`Vazirmatn` variable font) pre-wired in CSS root so switching route locale to `/fa/...` flips layout and typography seamlessly via CSS Logical Properties (`ms-*`, `me-*`, `ps-*`, `pe-*`).

---

## 2. ROUTE ARCHITECTURE (`dipistan-web`)

All pages pre-render to pure static HTML + JSON payloads at build time:

```text
/[locale]                                      # Executive Landing: Mission, Pilot Genomics Entry, Core vs Editorial, Live SLO Strip
/[locale]/[domain]                             # Domain Hub (e.g., /en/genomics): 8-View Navigation, Domain Health, Citation Export
/[locale]/[domain]/[section]                   # Views 01..07 Reader with "Truth X-Ray Toggle" & Sticky Provenance Drawer
/[locale]/[domain]/graph                       # View 08: Interactive Knowledge Subgraph + Bi-Temporal Time-Travel Slider
/[locale]/c/[claim_id]                         # Deep-Linkable Claim Permalink Card (with pre-built SVG OpenGraph card for LinkedIn/X)
/[locale]/e/[entity_id]                        # Canonical Entity Dossier (MeSH/GO/ORCID links, timeline, incoming/outgoing edges)
/[locale]/core-explorer                        # Dipistan Core B2B Showcase: Static REST JSON endpoints + In-Browser Graph/Table Explorer
/[locale]/telemetry                            # Public Engineering, AI Act Art. 50 Compliance, Golden Eval & Sponsor Recognition Hub
/llms.txt                                      # Machine-readable guide & CC BY-NC-ND 4.0 attribution rules for AI crawlers
```
*(In Phase 1 MVP, `/en/genomics` is 100% live; the remaining 9 domains appear in the Domain Directory as refined locked cards labeled `Ontology Pending — Gate 4` to communicate enterprise roadmap scale without broken links.)*

---

## 3. SIGNATURE INTERACTIVE FEATURES (RESUME & SPONSOR DIFFERENTIATORS)

### 3.1 The "Truth X-Ray" Mode (Provenance Inspection Toggle)
Located in a clean sticky header bar on every chapter view:
- **Reading Mode (Default):** Seamless Isaacson-style narrative prose with subtle superscript claim markers `[1]`.
- **Truth X-Ray Mode (`ON`):**
  - Sentences with `layer: "illustrative"` or `"connective"` dim to `45%` opacity and show a subtle margin tag (`Analogy / Narrative Context — Zero New Facts`).
  - Sentences with `layer: "factual"` highlight crisp and interactive.
  - Clicking any factual sentence opens the **Provenance Slide-Over Drawer** (reading from `/public/data/genomics/claims-index.json` in `<10ms` with zero server calls), displaying:
    1. Canonical `DIP-CLM-*` ID + Cryptographic Manifest verification badge (`Ed25519 Verified`)
    2. Verification Status (`verified_human` vs `verified_auto` — full EU AI Act Article 50 transparency)
    3. Exact verbatim `exact_quote` (`<= 500` chars) with `document_hash` and `start_char..end_char` coordinates
    4. Local NLI Entailment score bar + Evidence Tier badge (`Tier 1 DOI` / `Patent` / `Wayback Snapshot`)
    5. Direct link to exact Git ledger history on GitHub + **`Challenge Claim / Submit Counter-Evidence`** button (opens pre-filled GitHub Issue template on `dipistan-ledger` with `DIP-CLM-*` pre-populated).

### 3.2 Mobile-Safe Vector & WebGL Knowledge Graph (View 08)
To prevent iOS Safari / LinkedIn in-app browser memory crashes while maintaining desktop flagship power:
- **Build-Time Static SVG First:** `dipistan compile-shards` pre-computes node coordinates (`x, y`) and renders an instant, zero-JS interactive `SVG` overview (`<80 KB`) that loads immediately on mobile and desktop.
- **On-Demand Canvas/WebGL Upgrade:** Clicking `Launch Full Interactive Graph` lazy-loads the WebGL renderer (`Sigma.js` / `Graphology` — MIT licensed) with:
  - **Bi-Temporal Time-Travel Slider:** Filter nodes and edges by `valid_from` / `valid_to` and `recorded_at` to watch scientific consensus evolve and see `retracted` papers turn crimson and cascade `stale` flags.
  - **Visual Edge Distinction:** Solid lines for documented empirical edges; dashed crimson lines for `CONTRADICTS`; dotted slate lines for `ANALYTICAL_LINK` (connecting Graveyard lessons to modern tech).

### 3.3 Client-Side Fail-Safe TTL Banner
Even if no new `make deploy` has run for months, a tiny deterministic client component compares `manifest.generated_at` / `last_human_gate3_at` against `ttl_days` (`30` for Future/Black Swans, `90` for Present State). If `current_date > last_reviewed_at + (2 * ttl_days)`, it automatically renders the non-intrusive institutional banner:
> *"Scheduled Freshness Notice: This temporal section has exceeded two TTL cycles since its last verified review on [YYYY-MM-DD]. Empirical audit queued."*

### 3.4 Bilingual/Global Static Search & Academic Citation
- **Zero-Server Search:** Uses **Pagefind** (MIT licensed, runs post-build on `./out`) indexing English prose, `DIP-*` IDs, `MeSH`/`GO` codes, and entity aliases in `<50ms` via chunked static WASM indexes.
- **One-Click Academic Citation & SEO:** Every page embeds `Schema.org` `ClaimReview` and `Dataset` JSON-LD, plus a `Cite` button exporting `BibTeX` and `APA` containing the exact frozen Git commit hash.

### 3.5 Public Telemetry & BigTech Sponsorship Hub (`/[locale]/telemetry`)
Displays live metrics bound directly to signed `manifest.json`:
- Core Hallucination Rate on `genomics-golden-v1` (Target `< 0.5%`)
- Average Compute & Verification Cost per Claim (`Unit Economics`)
- Quarantined Retracted Papers Counter (Crossref / Retraction Watch shield)
- Download button for the MIT-licensed `Dipistan Genomics Provenance Benchmark`
- Dedicated institutional section: **Verification Compute & Infrastructure Partners** (clean architectural slot ready for Google Cloud, Anthropic, Cloudflare, or academic grant attribution).