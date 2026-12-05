# Entity alias registry

`genomics-aliases.json` is the list of names that mean the same entity, so that
the engine's surface-containment check (`B3`, ledger ADR-0022) does not refuse a
faithful claim for writing `base editors` where its source wrote `BEs`.

An alias list is a list of things the engine will now accept, and the leak `B3`
exists to catch looks exactly like an alias from outside: a source writes `p53`
and a claim writes "the damage response pathway". If that pair could be added
here, `B3` would be switched off for that entity. So every entry is gated by
code, and a failing entry is a **load error**, not a warning.

## The two kinds of entry, and the gate on each

```json
{"canonical": "base editor", "abbreviations": ["BE", "BEs"]}
{"canonical": "tumour", "spellings": ["tumor"]}
```

**`abbreviations`** must pass `triage.IsAbbreviation`: every character of the
short form appears in the canonical form in the same order, both start with the
same character, and the short form is shorter. A plural short form is retried
without its `s`.

| Pair | Gate |
|---|---|
| `sgRNA` of `single-guide RNA` | accepted |
| `BEs` of `base editor` | accepted |
| `CRISPRi` of `CRISPR interference` | accepted |
| `p53` of `damage response pathway` | **refused** — no `5`, no `3` |
| `AAV` of `lentiviral vectors` | **refused** — only one `a` |
| `SOX` of `PAX family` | **refused** — no `s` |

**`spellings`** must pass `triage.IsSpellingVariant`: within two edits of the
canonical form or one of its abbreviations, after Greek letters and symbols are
written out. That is enough for `tumor`/`tumour`, `hematopoietic`/
`haematopoietic` and `IFN-β`/`IFN-beta`, and nothing more. The field exists for
one word written two ways, never for another name for the thing.

A surface may belong to only one group: one name cannot denote two entities.

## What this registry deliberately cannot express

Three real abbreviation patterns are **not supported**, and the terms are left
out rather than forced in:

- **Numeronyms.** `T2T` for `Telomere-to-Telomere`: the `2` stands for a whole
  word, and allowing that means letting a digit match anything.
- **Out-of-order abbreviations.** `Treg` for `regulatory T cell`: the `T` comes
  from the end of the expansion. Dropping the first-letter rule to admit it
  would weaken the gate against genuinely different names.
- **Blends and paraphrases.** `indel` for `insertion or deletion` is a real
  equivalence, but it is not an abbreviation and not a spelling, so there is no
  honest field for it here.

Adding any of these needs a new, separately gated category and a measurement of
what it lets through — not a new row.

## Also not solved by this file

Measured over the 623-case benchmark, about half of `B3`'s refusals of faithful
claims were **four-word-or-longer surfaces** such as
`co-expression of custom sgRNAs with SpCas9`. No entity registry can help there:
the record bound a clause rather than a name, against the annotation spec's own
instruction to choose the shortest span that names the thing. That is an
annotation problem and it is counted separately in `benchmarks/README.md`.

## Using it

```
dipistan eval-golden --dataset ... --aliases dipistan-ledger/glossary/genomics-aliases.json
```

Omitting `--aliases` is the strict reading: a claim must name an entity with the
same surface the record anchored. Every run prints which of the two it used, so
a number is never ambiguous about it.
