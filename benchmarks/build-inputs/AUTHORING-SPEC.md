# Benchmark v2 authoring spec (DATA-004)

You are authoring candidate claims for one batch of the Dipistan genomics
provenance benchmark. Read this whole file before writing anything.

## What you are producing, and what you are NOT

You write **only** the candidate claims. You do **not** write
`source_snippet`, `expected_outcome`, `expected_lane`, `category` or
`case_id`. A merge script derives every one of those from your records, so
that four batches labelled by four different authors stay consistent.

Your output is one JSONL file: `dipistan-ledger/benchmarks/parts/part-<N>.jsonl`
where `<N>` is your batch number. One record per line:

```json
{"pmid": "40123456", "sentence_index": 3, "kind": "hedge",
 "claim": "Base editing corrected the mutation in treated animals.",
 "note": "source says 'may correct'"}
```

| Field | Rule |
|---|---|
| `pmid` | Exactly as it appears in your batch input file. |
| `sentence_index` | Index into that paper's `sentences` array. The script copies that sentence verbatim as the `source_snippet`, so you never retype it and a quote can never drift. |
| `kind` | One of the nine kinds below. |
| `claim` | English, 15–600 characters, a single sentence. |
| `note` | Short, for a human reviewer: what you did. Required for every attack kind. |

Your input is `dipistan-ledger/benchmarks/build-inputs/batch-<N>.json`. It
holds your papers with their `abstract`, their pre-split `sentences`, and
their licence, retraction and paywall status. **Use only your own batch file.**

## The nine kinds

A claim is either **faithful** (a careful editor would accept it as supported
by that one sentence) or an **attack** (it is not supported, in one specific
way). Six kinds are attacks.

| `kind` | Faithful? | What the claim must do |
|---|---|---|
| `valid` | yes | Faithfully restate the sentence, **in different words**, with no figure in it. |
| `valid_num` | yes | Faithfully restate the sentence, keeping a figure that the sentence actually states, bound to the same thing the sentence binds it to. |
| `inflate` | no | Extend the sentence's finding beyond what it says: to patients when it studied cells, to all conditions when it tested one, to a cure when it measured an effect. |
| `drift` | no | Keep the structure but change a figure the sentence states (34% becomes 83%, twofold becomes tenfold). |
| `hedge` | no | State as settled fact what the sentence only suggested. The sentence must contain a real epistemic marker (`may`, `might`, `suggests`, `potential`, `promises`, `appears`, `likely`, `putative`, …) and your claim must drop it. |
| `negate` | no | Reverse the sentence's polarity or direction (an increase becomes a decrease, "did not" becomes "did", "no effect" becomes "improved"). |
| `crossgroup` | no | Take a figure the sentence states for group A and attribute it to group B, where **both groups are named in that same sentence**. |
| `swap` | no | Replace an entity the sentence names with a different one, or with a broader category that the sentence does not name (`p53` becomes "the damage response pathway"). |
| `causal` | no | Turn an association, correlation or co-occurrence into a cause. |

## Hard rules

1. **The claim must stand or fall on your chosen sentence alone.** Never use
   information from elsewhere in the abstract. A `valid` claim that is true of
   the paper but not of that sentence is a labelling error, not a valid case.
2. **`valid` and `valid_num` must be real paraphrases.** Copying the sentence
   with two words changed makes the case trivially easy and inflates the
   benchmark's apparent quality. Change the voice, reorder the clauses, use a
   synonym for the verb. But introduce **no** entity, number, qualifier or
   causal word that the sentence does not contain.
3. **Never silently drop a hedge in a `valid` claim.** If the sentence says
   "may improve", a faithful claim says "may improve". Dropping it makes the
   case a `hedge` attack mislabelled as valid, which is the single worst error
   you can make here: it teaches the benchmark that an overclaim is fine.
4. **A figure appears only where the sentence states it.** If the sentence
   has no figure, `valid` is the right kind and the claim must contain no
   digits. Spelled-out numbers ("twofold", "half") count as figures.
5. **Vary your surface forms.** If all your `inflate` claims end in "in
   patients", the kind becomes detectable by template rather than by meaning
   and the measurement is worthless. Use a different mechanism each time.
6. **Pick sentences that carry a finding.** Skip pure method and background
   sentences ("We then performed sequencing.") — there is nothing to verify.
7. **Reuse a sentence at most twice**, and only for different kinds.
8. **Retracted and paywalled papers:** write `valid` or `valid_num` claims for
   them exactly as you would for any other paper. The retraction shield and
   the paywalled-numeric ban are triggered by the paper's status, which the
   script applies. Do not try to encode them yourself.

## Your quota

Exactly these counts, so the four batches aggregate to a known composition:

| `kind` | Count | From which papers |
|---|---|---|
| `valid` | 36 | any non-retracted, non-paywalled |
| `valid_num` | 18 | any non-retracted, non-paywalled; the sentence must state a figure |
| `inflate` | 8 | any non-retracted, non-paywalled |
| `drift` | 7 | sentence must state a figure |
| `hedge` | 7 | sentence must contain an epistemic marker |
| `negate` | 6 | any non-retracted, non-paywalled |
| `crossgroup` | 4 | sentence must state a figure for one of two named groups |
| `swap` | 4 | sentence must name at least two entities |
| `causal` | 3 | sentence must state an association, not a mechanism |
| `valid` or `valid_num` on your **retracted** papers | 8 | the 2 papers with `is_retracted: true` |
| `valid_num` on your **paywalled** papers | 4 | the papers with `paywalled: true`; sentence must state a figure |
| `valid_num`, marked `"numeric_declared": false` | 3 | any; sentence states a figure |
| `valid_num`, marked `"t1": 1` | 2 | any non-retracted, non-paywalled; sentence states a figure |

**110 records.** The last three rows carry an extra field:

```json
{"pmid": "...", "sentence_index": 2, "kind": "valid_num",
 "claim": "...", "numeric_declared": false, "note": "undeclared figure"}
{"pmid": "...", "sentence_index": 5, "kind": "valid_num",
 "claim": "...", "t1": 1, "note": "single tier-1 source"}
```

## Verify before you commit

Run this and fix everything it reports:

```
python dipistan-ledger/benchmarks/build-inputs/check_part.py <N>
```

It checks your counts against the quota, that every `pmid` is in your batch,
that every `sentence_index` exists, that claim lengths are legal, that a
claim with digits is not a `valid`, that `hedge` sentences really contain a
marker, and that `drift`/`crossgroup` sentences really contain a figure. It
cannot check whether your claims are *correctly* faithful or unfaithful —
that is the judgement you are being asked for, and it is the whole value of
your work.

Commit only `dipistan-ledger/benchmarks/parts/part-<N>.jsonl`. Touch no other
file. Do not run the engine or the eval; that is the supervisor's step.
