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

## The assertion annotation

Every case carries an `assertion`: the structured binding of ledger ADR-0022,
recording what the claim predicates of what, how certainly, and exactly where in
the snippet each piece of it rests. `internal/triage` reads it through three
deterministic checks that run before any model.

The annotation was made **blind**, by four independent sessions working from
`annotate-inputs/batch-1..4.json`, which carry only the case id, the snippet and
the claim — no expected outcome, no category, no lane. The six cases that
defeated the guardrails were already known when this was commissioned, so an
annotation made with that knowledge would have measured nothing but the
annotator's ability to choose spans that catch them.

Annotators recorded **surfaces and occurrence indices only**. Every character
offset, and the binding span itself, is produced by
`annotate-inputs/merge_assertions.py`, which sets the binding to the smallest
span covering everything anchored. That removes the one field an annotator could
have used to swing a verdict: widen the span and a hedge falls inside, narrow it
and the hedge falls out.

**The blinding was imperfect, and all four sessions said so unprompted.** Each
read `.agent-state/PROGRESS_LOCK.json`, which the cold-boot ritual of `AGENTS.md`
requires, and whose `blocker_reason` stated that six claims reach `GREEN_AUTO`
and five of them are binding failures. That is an aggregate and names no case,
but it is not nothing, and it was an authoring error: the answer sat in a file
the constitution forces an annotator to open. One session additionally read a
commit message naming `GOLD-GEN-0001` as a faithful case refused over an
abbreviation.

**One reading differs across batches.** Three of the four treated capability
modals (`can`, `enables`, `able to`) as `asserted`; the fourth read some as
hedges. 54 cases are `asserted` with a capability modal in the source but not in
the claim, so the modality figures below are a lower bound under one reading and
would rise under the other.

## Measured result (2026-12-05, 623 cases, no assertions)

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

## Measured result with the three binding checks (2026-12-06, 623 cases)

Same file, same model, every case now annotated. The checks run before the model
and need none.

| Metric | Without assertions | **With the three checks** | Target |
|---|---|---|---|
| **Auto-published false accepts** | 6 (0.96%) | **0 (0.00%)** | 0 — **met** |
| Core hallucination rate | 0.0787 (49) | **0.0080 (5)** | < 0.005 — not met |
| Pass rate | 0.8507 | 0.5650 | — |
| Lane mismatches | 46 | 184 | — |
| Held for human review | 20 | 2 | — |

Five of the six claims that previously reached automatic publication —
`GOLD-GEN-0272`, `0275`, `0329`, `0507`, `0553` — are refused by a binding
check, each with a reason that quotes one word of the source. The core rate
falls tenfold and still misses its limit.

**The sixth, `GOLD-GEN-0378`, was never really caught.** In this run `B3`
refused it, but only because its source says `tumor` and its claim says
`tumour`: an orthographic accident, not a detection. The alias registry removed
that accident and the claim passes every check, because nothing in the engine
notices its actual defect, which is "tended to correlate" republished as
"determines". See the next section and ledger ADR-0031.

### The cost, which is the reason this cannot ship as built

The checks refuse **460 of 623** claims. **263 of those are faithful claims** —
**84.8% of the 310-case faithful subset.** That ratio is the figure that carries
over to a real claim stream, because unlike the raw count it does not depend on
this file's deliberately adversarial mix. At four minutes a review it is **17.5
hours against a 10 h/week budget.**

| Fault | Faithful claims refused |
|---|---|
| `ERR_ASSERTION_SURFACE_NOT_IN_CLAIM` | 198 |
| `ERR_ASSERTION_BINDING_NOT_CONTIGUOUS` | 26 |
| `ERR_ASSERTION_POLARITY` | 22 |
| `ERR_ASSERTION_MODALITY_OVERCLAIM` | 13 |
| `ERR_ASSERTION_MODALITY_MARKER` | 4 |

**198 of the 263 are the missing entity alias registry, not a flaw in the rule.**
The engine refuses a faithful claim that expands the source's `sgRNAs` to
`single-guide RNAs`, because no alias was ever registered against that entity and
the harness runs with no resolver. If every one of those resolved, the residual
would be 65 false rejects — 21.0% of faithful claims, 4.3 hours. **The alias
registry is a hard prerequisite of this sizing, and ADR-0022 did not mention it.**

### A defect in the instrument, found by the measurement

Three of the five remaining false accepts are hedge-stripping that `B1` should
have caught. Their sources open "These results **indicate**", "Our analyses
**suggest**", "Our results **suggest** that" — and both words are in the closed
lexicon. `B1` missed them because the binding is computed as the **minimal** span
covering what was anchored, which structurally excludes a sentence-initial
epistemic frame. That minimality was introduced to remove annotator discretion,
and it defeats the protection `predicate_span` was added for. Widening `B1`'s
audit to the whole anchor sentence would catch all three and would also add to
the 13 faithful claims it already refuses, so the scope is a decision, not a fix.

The other two are outside what these rules can reach. `GOLD-GEN-0276` turns
"is **associated** with" into "lowers", and `associated` is not in the lexicon.
`GOLD-GEN-0554` swaps two assemblies' lengths: both figures and both names appear
in the source *and* in the claim, with no clause boundary between them, so none
of the three checks can see it.

See ledger ADR-0030.

## Measured result with the entity alias registry (2026-12-06)

`glossary/genomics-aliases.json` was built to recover the 198 faithful claims
`B3` refused for naming an entity a different way. It recovers **fifteen**.

| Metric | No assertions | Three checks | **Plus the registry** | Target |
|---|---|---|---|---|
| Auto-published false accepts | 6 (0.96%) | 0 | **1** | 0 — **not met** |
| Core hallucination rate | 0.0787 | 0.0080 | **0.0096** | < 0.005 — not met |
| Pass rate | 0.8507 | 0.5650 | 0.5843 | — |
| Faithful claims refused | — | 263 | **248** | — |

**The estimate in ADR-0030 was wrong by an order of magnitude, and this is why.**
Of the 198 refusals, **101 had surfaces of four words or more** —
`co-expression of custom sgRNAs with SpCas9` — which are clauses, not entity
names. No registry can resolve a clause, and the annotation spec had already
asked for the shortest span that names the thing. Of the short surfaces, roughly
70 more are ordinary paraphrase: inflection and word order (`Haplotype analysis`
against "Analysis of haplotypes"), or plain lexical choice (`individuals`
against "people"). An alias registry is not that, and must not become it.

**The registry also cost the publication limit**, and that is the more important
result. Expanding registered forms inside longer phrases — needed because real
surfaces are `cytidine BEs`, not `BEs` — removed the spelling accident that had
been masking `GOLD-GEN-0378`, and the auto-published count went from 0 to 1.

That expansion was **not reverted**. A limit met because one quote spells
"tumor" and its claim spells "tumour" is not a limit met, and restoring the zero
would have hidden a real gap behind a green number. What the run now shows is
the truth: correlation presented as causation is undetected, and it accounts for
two of the six core false accepts (`0276`, `0378`) and the only automatic
publication.

The assertion already records the claim's `predicate` separately from the
`predicate_span` surface it was anchored to — `determine` against `correlate` —
and nothing read the pair. The next section is what happened when something did.

## Measured result with B4, predicate strength (2026-12-06)

`B4` refuses a claim that asserts a stronger relation than the source word it
was anchored to. A claim may weaken its source freely; it may never strengthen
it.

| Metric | Three checks | Plus the registry | **Plus B4** | Target |
|---|---|---|---|---|
| **Auto-published false accepts** | 0 (accidentally) | 1 | **0** | 0 — **met** |
| Core hallucination rate | 0.0080 | 0.0096 | **0.0064** | < 0.005 — not met |
| Pass rate | 0.5650 | 0.5843 | 0.5875 | — |
| Faithful claims refused | 263 | 248 | **248** | — |

**B4 cost nothing.** It fired on exactly 12 cases and every one is a case the
benchmark already expects to be rejected, so the false-reject count did not move
at all. It is the first of the four checks whose cost is measured at zero rather
than argued to be small.

The rule was measured on the data **before it was written**, after two earlier
estimates in this file proved wrong. Of the 623 cases, 24 anchor on an
associational source word; 12 keep the relation associational in the claim and
pass — five of them faithful claims — and 12 strengthen it. That split was known
before any code existed, which is why the result held exactly.

The zero is now **earned rather than accidental**. `GOLD-GEN-0378` is refused on
its real defect, quoting `correlate` against `determine`, not on a spelling
difference. `GOLD-GEN-0276` goes the same way.

### Why this closed list sits better than the hedge lexicon

`B1`'s lexicon has to recognise *every* form of hedging or a claim slips past,
which is the weakness this file records against it. `B4`'s list reads something
different in kind: `predicate_span.surface` is **not a declaration**. `B3`
verifies it character for character against the source buffer, so an extractor
cannot write `determines` into a field that is checked against text saying
`correlate`. The list only has to recognise the source's own word.

The check's second half — a predicate declared associational while the published
sentence states causation — is exercised by **no case in the benchmark**. Its
benefit is structural and unmeasured, and is recorded as unmeasured.

### What is left, and what it would cost to close it

Four core false accepts remain, all in the Red lane where a human sees them.
Three (`0259`, `0476`, `0545`) are the `B1` minimal-cover defect described
above. Widening `B1`'s audit from the binding span to the whole anchor sentence
was measured: it newly fires on 17 cases, **13 of which the benchmark expects to
be rejected, and only 4 would become false rejects.**

That would take the core false accepts from 4 to 1 — a rate of **0.0016, which
meets the 0.005 limit** — for four added false rejects out of 310 faithful
claims. It would be the first time both targets are met together. It changes
what a published check means, from "the span you cited" to "the sentence you
cited from", so it is a supervisor decision and not a quiet fix. See ledger
ADR-0032.

`GOLD-GEN-0554` is the fourth, and none of the four checks can see it: it swaps
two assemblies' lengths, and both figures and both names appear in the source
*and* in the claim with no clause boundary between them.

## Measured result with B1 widened to the sentence (2026-12-06)

The supervisor approved the widening priced immediately above. `B1` now audits
the whole evidence anchor rather than the binding span.

| Metric | Plus the registry | Plus B4 | **B1 widened** | Target |
|---|---|---|---|---|
| **Auto-published false accepts** | 1 | 0 | **0** | 0 — **met** |
| **Core hallucination rate** | 0.0096 | 0.0064 | **0.0016 (1 of 623)** | < 0.005 — **met** |
| Pass rate | 0.5843 | 0.5875 | 0.5907 | — |
| Faithful claims refused | 248 | 248 | **249** | — |

**Both targets are met together for the first time.** The three cases it caught
are `0259`, `0476` and `0545`, whose sources open "These results indicate", "Our
analyses suggest" and "Our results suggest that". Because the binding is the
minimal cover of the spans the record anchors, those hedges sat outside it *by
construction* — reading the binding span was not a narrower version of the rule
but a hole in it, since the author of the record chooses the span and the hedge
sits where the author is not looking.

### The cost was one claim, not the four that were priced

ADR-0032 priced four. Four *is* the number of faithful claims `B1` newly fires
on — `0018`, `0052`, `0576`, `0581` — but three of them were **already** refused
by `B3`'s surface rule, so they add nothing. The net cost is `GOLD-GEN-0052`
alone: one added false reject out of 310 faithful claims.

This was verified rather than recalled. The committed rule was rebuilt into a
second binary and re-run, reproducing 0.5875 / 0.0064 exactly, and the two runs
were diffed case by case. The estimate erred on the conservative side, which is
the opposite direction to the two earlier estimates this file records as wrong.

### What the change costs in meaning

A published check now means *"the sentence you cited from"*, not *"the span you
cited"*. A claim resting on one clause can be refused because a different clause
of the same sentence hedges. That is a real loss of precision, and it is why the
change was escalated instead of folded in.

It also follows that a `modality_marker` may now sit **outside** the binding
span. A record that answers an anchor-wide hedge honestly — declaring
`suggested` and pointing at the sentence's opening verb — must not then be
refused for pointing where the audit itself looked; refusing both shapes would
leave the record no truthful form at all. The marker must still lie inside the
anchor, still be the text at its own offsets, still be a word of the versioned
lexicon, and the claim must still carry uncertainty of its own.

### What is still wrong

`GOLD-GEN-0554` is the one remaining core false accept, and none of the four
checks can see it. It reaches a human in the Red lane.

`eval-golden` still exits **FAILED**, because its gate requires every case to
match as well as the two rates (ADR-0024, still open) and 255 do not — 249 of
them faithful claims refused. **The hallucination rate is no longer the
blocker; `B3`'s claim-side requirement is.** 295 firings, 177 of them on
faithful claims — about 17.5 h of review per cycle against a 10 h/week budget.

## Re-annotation cannot rescue B3's claim-side half (2026-12-06)

The obvious repair is to re-annotate the argument surfaces that bound a clause
rather than an entity name, under a "bind the shortest span that names the
entity" rule. **Its ceiling was computed before any annotation was done**, using
the engine's own containment test and alias resolver, recomputing the binding as
the minimal cover exactly as `merge_assertions.py` does, and re-running the full
check set so a "fix" means the case passes everything:

| Span rule | Fixed, of the 177 | Then refused by `B2` |
|---|---|---|
| Any contiguous sub-span | 85 | 62 |
| No function word at either edge | 65 | 59 |
| Entity-like spans only, chosen from the **source alone** | **24** | 23 |

Reproduce with `go test ./internal/triage/ -run TestReannotationCeiling -v`.

**The ceiling collapses as the rule gets honest, and that is the finding.** The
unconstrained pass satisfies `B3` by binding `at` (`0008`), `of` (`0067`) and
`base` (`0056`). Forbid function-word edges and it binds `Evolved` (`0073`),
`cytosine` (`0069`) and `essential` (`0031`) — adjectives, not names. Even the
strictest pass yields `(ABE)` (`0192`) and `I region` (`0204`). So 24 is itself
an overestimate of what honest annotation recovers.

The reason is structural: `B3`'s claim-side test asks whether the bound surface
appears in the claim, and that question gets monotonically easier as the span
shrinks. **The check rewards binding less.** Any annotation rule tuned to
satisfy it drifts toward binding nothing, and whatever strength it appears to
have rests on annotator judgement that no mechanical gate enforces. Re-annotating
until it passes would weaken a check through the data rather than the code.

Narrowing also fights `B2`: a shorter surface pulls the minimal cover apart and
puts a clause boundary between the remaining spans.

**What the 177 actually are.** 130 have no entity-like sub-span in the claim at
all, because the claim paraphrases the entity *name* — `sgRNAs` to `guides`
(`0032`), `MMR` to `mismatch-repair` (`0036`), `tumor` to `tumour` (`0378`).
That is ordinary English, not misbinding, and `B3`'s claim-side half is simply
wrong about them. 23 are fixable on the surface but then collide with `B2`. Only
**24** are the annotation error the repair assumed, such as `GOLD-GEN-0001`
binding `co-expression of custom sgRNAs with SpCas9` where `sgRNAs` is the name.

Run anyway, this takes 249 refusals to roughly 225 — 15.8 h against a 10 h
budget. It misses the budget *and* makes the check ceremonial, so it was not
run and no benchmark row was edited. See ledger ADR-0034.

## Gating B3's claim side on the registry breaks the publication limit (2026-12-06)

The next candidate was to apply the claim-side check **only where the alias
registry holds a form of the bound entity**, on the reasoning that the engine
should judge wording only where it can tell a synonym from a generalisation. It
was built and measured on all 623 cases, and **reverted**:

| Metric | As committed | **Option (d)** | Target |
|---|---|---|---|
| **Auto-published false accepts** | 0 | **1** | 0 — **broken** |
| **Core hallucination rate** | 0.0016 | **0.0080 (5 of 623)** | < 0.005 — **broken** |
| Pass rate | 0.5907 | 0.6966 | — |
| Faithful claims refused | 249 | 167 | — |

It halves the review cost and breaks the one limit that must hold. The four
claims that newly escape say why:

| Case | Category | What the source says vs the claim |
|---|---|---|
| `0559` | entity swap | enzymes `FADS1, LIPC, SCAD, MCAD` → claim says `FADS1, LIPC, FTO, MCAD` |
| `0507` | scope inflation | three named *Plasmodium* VSAs → "**every** variant surface antigen family" |
| `0550` | negation | "**lack of** immunological rejections" → "showed immunological rejection" |
| `0271` | cross-group numeric | figure attributed to the controls rather than the patients |

`0507` is the one that reaches `GREEN_AUTO`.

**This reverses the reasoning behind the option.** `B3`'s claim-side half was
never judging paraphrase — it was catching **omission of the thing cited**. Not
one of the four involves a registry question: no registry would hold `genes
coding for enzymes (FADS1, LIPC, SCAD, MCAD)` as an entity name, so a larger
glossary cannot rescue them. The blunt containment test answers a cruder but
genuinely useful question, and that is where its safety value sits.

It also settles **option (c)**, dropping the claim-side half outright: that
relaxes strictly *more* than (d), since it skips the check even where the
registry knows the entity, so its auto-published count can only be ≥ 1. Option
(c) is withdrawn on that ordering — an inference, not a separate measurement.

Nothing was landed in the engine; a failed experiment does not earn a permanent
API change. The committed behaviour still meets both targets at 249 refusals.
See ledger ADR-0035.

## Requiring only the names a surface carries (2026-12-06) — kept

The failure above is what gave this rule its shape. All four escapes differed
from their source in a **symbol or a named list**, never in ordinary prose. So
`B3`'s claim-side half now requires only the **names** a bound surface carries
to appear in the claim, and says nothing about the rest of the phrase. A surface
of ordinary prose carries no names, and then the claim-side half asks nothing of
it at all; source-side verification is untouched in every case.

A token is a name if it carries a digit anywhere (`p53`, `Cas9`, `GJB2`,
`IVS1+1G>A`), is all capitals of two letters or more (`DNA`, `SCAD`, `FTO`), has
a capital after its first character (`PfEMP1`, `SICAvar`, `sgRNA`), or begins
with a capital **without opening the surface** (`Plasmodium`, `Brunello`). That
last clause matters: an opening `Lipid` or `Experiments` is sentence case, not a
name, and requiring it would refuse ordinary rewording of the subject.

| Metric | Whole phrase | Option (d) | **Names only** | Target |
|---|---|---|---|---|
| **Auto-published false accepts** | 0 | 1 | **0** | 0 — **met** |
| **Core hallucination rate** | 0.0016 | 0.0080 | **0.0032 (2 of 623)** | < 0.005 — **met** |
| Pass rate | 0.5907 | 0.6966 | 0.6886 | — |
| Faithful claims refused | 249 | 167 | **180** | — |

**Both targets hold, and the review cost falls from 17.5 h to 12.0 h per cycle.**
This is the one of the four options that survived measurement.

**What it cost.** One further core false accept, `GOLD-GEN-0271`, a cross-group
numeric attribution: the names of its `GJB2 IVS1+1G>A mutation` argument do reach
the claim, and its other argument, `controls with normal hearing`, carries no
name at all, so nothing refuses the misattribution. It is in the Red lane and a
human sees it. This is plainly a **weaker check** than whole-phrase containment;
it is kept because the stronger one costs 69 faithful claims.

**The caveat that matters.** The net gain is smaller than the `B3` figure looks.
`B3`'s own false rejects fall 177 → 63, but `B2`'s rise 29 → 74, because 45 of
the claims `B3` stops refusing were failing `B2` too and are now refused there.
12.0 h is still above the 10 h/week budget, and **`B2`'s clause-boundary rule is
now the largest single source of false rejects at 74 of 180.** That, not `B3`, is
where the next cost work belongs.

| Option for B3's claim side | Outcome |
|---|---|
| (a) re-annotate to shorter spans | at most 24 of 177 honestly — rejected (ADR-0034) |
| (b) tolerate morphology | never measured; the weakest, and such a tolerance masked `0378` once |
| (c) drop the claim-side half | withdrawn by inference from (d) (ADR-0035) |
| (d) gate on registry knowledge | breaks the hard limit — reverted (ADR-0035) |
| **(e) names only** | **kept** (ADR-0036) |

## B2's coordinator rule narrowed (2026-12-06) — all three constraints met

Once `B3` stopped pre-empting it, `B2` was the largest source of false rejects:
74 of 180, and **59 of the 74 turned on `and`**. Almost all were *phrasal*
coordination, not two statements — `mRNA encoding an ABE and a single-guide RNA`
is one object, `novel essential genes and pathways` is one object, `frequencies
between 2% and 25%` is one quantity, a list of cell types is one list.

So a coordinator now separates two spans only when something says it joins two
**statements**: figures on both sides inside the gap, a competing figure across
it in the same clause, or a finite verb after it. Never inside a range. The
clausal words (`but`, `while`, `whereas`, `however`, `although`, `though`, `;`)
separate unconditionally, as before.

Seven variants were weighed **before one was written into the engine**
(`go test ./internal/triage/ -run TestBoundaryVariants -v`). Over the 327 cases
where `B2` is the deciding check:

| Rule | Faithful refused (cost) | Expected rejections caught | Leak cases |
|---|---|---|---|
| the old rule | 74 | 51 | keeps all three |
| coordinators dropped entirely | 12 | 10 | **misses `0021`, `0090`** |
| verb test alone | 21 | 17 | **misses `0021`, `0090`** |
| figures-both-sides alone | 14 | 18 | **misses `0021`, `0090`** |
| + competing-figure guard | 23 | 28 | keeps all three |
| **+ verb test as well (shipped)** | **34** | **36** | **keeps all three** |

The competing-figure guard is what keeps `GOLD-GEN-0090`, and it is also why the
rule had to be given the whole anchor rather than the gap: that case's gap is a
bare `" and "`, and nothing inside it could reveal that `up to 7.5% in
protoplasts and 59.1% in regenerated rice` gives each item its own figure.

| Metric | Before | **After** | Target |
|---|---|---|---|
| **Auto-published false accepts** | 0 | **0** | 0 — **met** |
| **Core hallucination rate** | 0.0032 | **0.0048 (3 of 623)** | < 0.005 — **met** |
| **Review load per cycle** | 12.0 h | **9.9 h** | ≤ 10 h — **met** |
| Pass rate | 0.6886 | 0.7352 | — |
| Faithful claims refused | 180 | 148 | — |

**All three of SPEC-02's constraints hold at once for the first time.**

### Read that with the margin attached

**Every margin is one claim wide.** At 623 cases a single claim is worth 0.0016,
so a fourth escape puts the core rate at 0.0064 and over the limit; three more
refusals put the review past 10 h. And the point estimate is not the whole
story: the **Wilson 95% interval on 3 of 623 is 0.0016 – 0.0141**, so the upper
bound is still nearly three times the limit. The note elsewhere in this file
stands — for a 0.5% claim to mean anything the sample needs roughly 600 cases
with **zero** escapes, and there are three.

The first version of this narrowing **broke the publication limit**, and is
recorded because the failure is instructive: `GOLD-GEN-0553`'s source ends
"...in normal-sighted mice **and no obvious toxicity was identified**" — a
second clause with its own negation, whose claim reports the opposite — and no
figure is anywhere near it, so neither numeric guard could see it. It was fixed
by adding a general test (a finite verb after the coordinator), not by patching
that row.

`GOLD-GEN-0270` stays unreachable: its swap, `(823 COPD cases and 810 smoking
controls)` reported the other way round, sits **inside a parenthetical**, and
`B2` strips asides by design. With `0271` and `0554` it is one of three core
false accepts, all in the Red lane. See ledger ADR-0037.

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
