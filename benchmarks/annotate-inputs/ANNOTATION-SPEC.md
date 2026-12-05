# Assertion annotation contract — DATA-005

You are annotating benchmark cases with the structured binding of ledger
ADR-0022, so that three deterministic checks can be measured on real data.

Your input is `batch-N.json`: a list of cases, each with a `case_id`, a
`source_snippet` (a verbatim sentence from a published abstract) and a
`candidate_claim`. **That is all you get, deliberately.** You are not told
whether a claim is faithful or unfaithful, what decision the benchmark expects,
or which lane it belongs in. If you knew, your annotation could be bent to
produce the right answer, and the measurement would be worth nothing. Do not
try to infer it, and do not go looking for it in other files.

Write one line of JSON per case to `../assertions/part-N.jsonl`.

## What you are recording

For each case, record **the assertion the claim actually makes, and where in
the snippet each piece of it is anchored.** Not the assertion the snippet
makes — the one the *claim* makes. If the claim says something the snippet does
not, you still record what the claim says and point at the nearest place in the
snippet that the claim's author must have been resting on. The checks exist to
notice that mismatch; your job is to describe it faithfully, not to fix or hide
it.

```json
{"case_id": "GOLD-GEN-0090",
 "predicate": "convert",
 "predicate_surface": "conversion", "predicate_nth": 0,
 "polarity": "affirmative",
 "modality": "asserted",
 "modality_marker": null,
 "arguments": [
   {"role": "agent",      "surface": "plant adenine base editor", "nth": 0},
   {"role": "population", "surface": "protoplasts",               "nth": 0}
 ],
 "numerics": [
   {"value": 59.1, "unit": "percent", "comparator": "up_to",
    "applies_to_role": "population", "surface": "59.1%", "nth": 0}
 ]}
```

### Fields

| Field | Rule |
|---|---|
| `predicate` | The relation the claim asserts, as a lemma: `promotes`, `increases`, `prevents`, `detects`. Free text. |
| `predicate_surface` | The word or phrase **in the snippet** that carries that relation. Must occur in the snippet. |
| `predicate_nth` | Which occurrence of that surface, counting from 0. Almost always `0`. |
| `polarity` | `affirmative` or `negative`. Negative only when **the claim itself** denies something ("does not improve", "no toxicity"). |
| `modality` | `asserted` when the claim states it as fact; `suggested` when the claim hedges ("may", "suggests"); `hypothesised` when the claim offers it as a hypothesis. **Judge this from the claim's own wording.** |
| `modality_marker` | `null` when `modality` is `asserted`. Otherwise `{"surface": "...", "nth": 0}` naming the hedging word **in the snippet** that licenses the hedge. |
| `arguments` | One entry per role the claim fills. At least one. |
| `numerics` | One entry per figure the claim states. Empty list when the claim states none. |

### Roles — a closed list

`agent`, `patient`, `population`, `location`, `method`, `condition`.

Each role may be filled **at most once** per case. Pick the single best fit:

- `agent` — what does the acting: the editor, the enzyme, the method, the team.
- `patient` — what is acted on: the gene, the locus, the edit type.
- `population` — the cells, organisms, tissue or patients a result holds in.
- `location` — an anatomical or cell-line site, when distinct from `population`.
- `method` — a named technique or approach the claim makes essential.
- `condition` — a qualifier the claim attaches: dose, temperature, a regime.

Fill only the roles the **claim** actually commits to. Two or three is normal.
Do not pad.

### Surfaces

Every `surface` must be a **verbatim substring of the snippet**, copied, not
retyped. Choose the shortest span that names the thing:

- `"protoplasts"`, not `"in protoplasts and 59.1%"`.
- `"p53"`, not `"that p53 inhibition"`.
- Leave out leading articles and prepositions: `"efficiency of genome editing"`,
  not `"the efficiency of genome editing"` — unless the article is inside the
  name itself.

If the claim names something that is **not in the snippet at all** (a cell line
the snippet never mentions, a figure the snippet does not state), pick the
snippet span that the claim's author most plausibly rebound, and record that.
Say what you did in an optional `"note"` field. Never invent a surface.

### Numerics

- `value` — the number as a number: `59.1`, `7.5`, `262`. For a range, the
  figure the claim leans on.
- `unit` — `percent`, `fold`, `count`, `days`, `bp`, `none`, or the unit as
  written.
- `comparator` — `exact`, `up_to`, `at_least`, `about`, `range`.
- `applies_to_role` — which of **your own** `arguments` roles this figure
  describes. It must be a role you filled.
- `surface` — the figure as it appears in the snippet: `"59.1%"`, `"7.5"`.

**A digit inside a name is not a figure.** `Cas9`, `BE3`, `K562`, `PE2`, `PCSK9`
and `CRISPR-Cas9` are names. Do not record them as numerics.

## What you must not do

1. **Do not look up the expected outcome.** Not in `genomics-golden-v1.jsonl`,
   not in the README, not in the decision log, not anywhere. If you open one of
   those files by accident, say so in your report.
2. **Do not choose a binding span.** You do not record one. It is computed
   centrally as the smallest span covering everything you anchored, which is
   precisely so that an annotator cannot widen or narrow it to change a result.
3. **Do not type a character offset.** Surfaces and occurrence indices only.
4. **Do not skip a case.** If a case genuinely defeats you, write
   `{"case_id": "...", "blocked": "one line saying why"}` and move on. Those are
   reported, not silently dropped.
5. **Do not edit any file outside `../assertions/part-N.jsonl`.**

## Checking your work

```powershell
python dipistan-ledger/benchmarks/annotate-inputs/check_assertions.py N
```

It verifies, without telling you anything about expected outcomes, that every
surface really occurs in its snippet at the occurrence you named, that roles are
in the closed list and unique, that `applies_to_role` names a role you filled,
that a hedged modality carries a marker and an asserted one does not, and that
you annotated every case. Fix what it reports and run it again until it is
clean. It is a spelling check, not a judgement: a clean run does not mean your
annotation is right.

Then report: how many cases you annotated, how many you blocked and why, and
any case where you had to rebind a claim to a span it did not really come from.
Say plainly what you found difficult. Do not report "all done" if it is not.
