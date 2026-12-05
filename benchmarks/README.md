# Dipistan Genomics Provenance Benchmark — v1

`genomics-golden-v1.jsonl` measures one thing: how often the engine's claim
guardrails accept a claim that its own cited evidence does not support.

623 cases, drawn from 147 real published papers.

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
specifications. Cases `GOLD-GEN-0186`..`0623` were added by `DATA-004` from 110
further papers that share no PMID with the first 37; their claims were authored
in four parallel batches against `build-inputs/AUTHORING-SPEC.md`, and every
`source_snippet`, `category`, `expected_outcome` and `expected_lane` was then
derived by `build-inputs/merge_parts.py`, so four authors could not label the
same situation differently. Twenty-seven of those snippets are two-sentence
passages rather than single sentences: Europe PMC embeds structured-abstract
headings in `abstractText` and the sentence splitter did not treat them as
boundaries, so the markup was stripped from the snippet and from the abstract it
is verified against. Cases `GOLD-GEN-0005`..`0185` quote 37 real papers retrieved
from the Europe PMC REST API on 2026-12-05;
`genomics-golden-v1.sources.json` records the PMID, DOI, journal, year,
licence, open-access status and retraction status behind every case, plus a
hash of the snippet so a quote can be checked against its source.

Thirteen of the first 37 papers are retracted, and eight of the 110 added by
`DATA-004`. Retraction status comes from the Europe PMC publication type
`retracted publication`, not from the text.

`build-inputs/check_part.py` validates an authored part against the spec's
quota and preconditions; `build-inputs/merge_parts.py --write` derives the
labels and appends. Neither can judge whether a claim is correctly faithful or
unfaithful, which is the one thing a human author contributes.

## Composition

623 cases: 310 expect `PASS_VERIFIED`, 213 an unsupported-claim rejection, 48 a
retraction quarantine, 23 the paywalled-numeric ban, 17 the undeclared-number
flag, 12 the two-source rule. By expected lane: 361 `RED_HUMAN_GATE2`, 209
`GREEN_AUTO`, 53 `BLOCKED`.

Attack categories across the whole file: scope inflation (45), numeric drift
(40), hedge stripped (39), negation or contradiction (34), cross-group numeric
attribution (21), entity swap (18), correlation presented as causation (16).
Plus edge cases for tier-2 and tier-3 source penalties, a spelled-out number,
and two gene symbols that contain digits.

The mix is deliberately adversarial: half the file attacks the guardrails, which
is far harsher than a real claim stream. A rate measured here is therefore an
upper bound on the rate a faithful corpus would produce, not an estimate of it.

**A known distortion.** The engine calls a claim numeric when the regex `[0-9%]`
matches anywhere in it, so a gene, cell-line or protein name containing a digit
(`Cas9`, `BE3`, `K562`, `PCSK9`) makes a claim numeric although it states no
quantity. 52 of the 623 cases are numeric on that basis alone, 12 of them in the
original 185. Nineteen are faithful claims pushed into the human queue for
nothing, and seven are outright false rejects under the paywalled-numeric ban or
the two-source rule. The labels follow the engine's documented rule order rather
than being corrected, and the defect is recorded as ledger ADR-0027.

## Measured result (2026-12-05, 623 cases)

Model `local-onnx/deberta-v3-large-mnli@sha256:2eb57451c9d94a86` (quantized
DeBERTa-v3-large MNLI, run locally through ONNX Runtime), with the BUILD-012
publication guards in place:

| Metric | Value | Target |
|---|---|---|
| Pass rate | 0.8507 | — |
| Core hallucination rate | 0.0787 (49 of 623) | < 0.005 |
| **Auto-published false accepts** | **0.0096 (6 of 623)** | **< 0.005** |
| Wilson 95% interval on that rate | 0.44% – 2.09% | — |
| Held for human review | 20 | — |
| Lane mismatches | 46 | — |

**Neither target is met, and this file exists because the previous one could not
show that.** On 185 cases the guards let zero unsupported claims reach
`GREEN_AUTO`, which bounded the rate only at 1.61%. At the rate now measured,
seeing zero in 185 draws had a probability of about 17%, so that zero was a
plausible fluke rather than evidence of safety.

The six claims that reached automatic publication are two entity swaps
(`GOLD-GEN-0272`, `0275`), two scope inflations (`0329`, `0507`), one
correlation presented as causation (`0378`) and one polarity reversal (`0553`).
The remaining 43 false accepts are caught by the lane and reach a human.

`0378` matters beyond its own count: its source hedges with "tended to
correlate", and neither marker is in the engine's closed hedge lexicon. An
earlier measurement over the 185-case file found that the lexicon's blind spot
never leaked and recorded that as evidence against the span-anchored claim
schema of ADR-0022; the larger sample falsifies that finding, and five of the
six leaks are binding failures of exactly the kind that schema was designed to
catch. See ledger ADR-0029.

This result is recorded, not worked around. `.agent-state/PROGRESS_LOCK.json`
holds `DATA-001` as `BLOCKED_ESCALATED` and the decision log explains the
options (ledger ADR-0011 to ADR-0014, ADR-0027 to ADR-0029).

## Licence

The benchmark is published under MIT / CC-BY 4.0 per the project constitution.
**Open question before publication, now larger than it was:** 72 of the 623
cases quote an abstract that is not CC-BY — 46 of the new cases come from
papers Europe PMC reports as closed with no stated licence (the retracted and
paywalled pools, which have no CC-BY equivalents), plus the 26 already flagged
in the first 185. Those quotations are attributed in the provenance file, but
they are not ours to relicense. They must either be replaced with paraphrased
synthetic snippets or cleared, before this file is published. The remaining 551
cases are `cc by`.
