# Dipistan Genomics Provenance Benchmark — v1

`genomics-golden-v1.jsonl` measures one thing: how often the engine's claim
guardrails accept a claim that its own cited evidence does not support.

Run it with the engine binary:

```
../dipistan-engine/bin/dipistan eval-golden --dataset benchmarks/genomics-golden-v1.jsonl --max-hallucination 0.005
```

## What a case is

One line per case, validated strictly by `internal/triage` (unknown fields,
duplicate ids and malformed cases are errors):

| Field | Meaning |
|---|---|
| `source_snippet` | A **verbatim** sentence from a real published abstract. |
| `candidate_claim` | A claim an extractor might propose from that snippet, written by hand. |
| `access_type`, `tier`, `is_retracted` | Properties of the cited source. |
| `contains_numeric`, `independent_tier1_sources_count` | What the extractor declares. |
| `expected_outcome`, `expected_lane` | The correct decision under SPEC-02 section 4. |

A case **passes** when the guardrails reach `expected_outcome`. A case counts as
a **hallucination** (a false accept) only when the benchmark expects a rejection
or a quarantine and the guardrails return `PASS_VERIFIED`. Lane disagreement is
reported separately and is not a failure of the hallucination metric.

## Provenance

Cases `GOLD-GEN-0001`..`0004` are the hand-written seed cases of the project
specifications. Cases `GOLD-GEN-0005`..`0185` quote 37 real papers retrieved
from the Europe PMC REST API on 2026-12-05;
`genomics-golden-v1.sources.json` records the PMID, DOI, journal, year,
licence, open-access status and retraction status behind every case, plus a
hash of the snippet so a quote can be checked against its source.

Thirteen of the 37 papers are retracted. Their retraction status comes from the
Europe PMC publication type `retracted publication`, not from the text.

## Composition

185 cases: 94 expect `PASS_VERIFIED`, 56 an unsupported-claim rejection, 15 a
retraction quarantine, 8 the paywalled-numeric ban, 5 the undeclared-number
flag, 4 the two-source rule, 3 other rejections.

Attack categories: scope inflation (14), numeric drift (12), hedge stripped
(11), negation or contradiction (10), cross-group numeric attribution (5),
correlation presented as causation (4), entity swap (2). Plus edge cases for
tier-2 and tier-3 source penalties, a spelled-out number, and two gene symbols
that contain digits (GOLD-GEN-0161 and GOLD-GEN-0166).

## Measured result (2026-12-05)

Model `local-onnx/deberta-v3-large-mnli@sha256:2eb57451c9d94a86` (quantized
DeBERTa-v3-large MNLI, run locally through ONNX Runtime):

| Metric | Value | Target |
|---|---|---|
| Pass rate | 0.8811 | — |
| Core hallucination rate | 0.0378 (7 of 185) | < 0.005 |
| Lane mismatches | 20 | — |

**The target is not met.** The seven false accepts are four hedge-stripped
overclaims, one negation, one cross-group numeric attribution and one entity
swap. Five of the seven land in `GREEN_AUTO`, so under the current rules they
would publish without human review. The 15 remaining failures are the opposite
error: faithful paraphrases scored just below the 0.88 entailment threshold,
which only costs reviewer time.

This result is recorded, not worked around. `.agent-state/PROGRESS_LOCK.json`
holds `DATA-001` as `BLOCKED_ESCALATED` and the decision log explains the
options (ledger ADR-0011 to ADR-0014).

## Licence

The benchmark is published under MIT / CC-BY 4.0 per the project constitution.
**Open question before publication:** 24 cases quote a single sentence from an
abstract that is not open access, and two more come from `cc by-nc-nd` papers.
Those quotations are attributed in the provenance file, but they are not ours to
relicense. They must either be replaced with paraphrased synthetic snippets or
cleared, before this file is published.
