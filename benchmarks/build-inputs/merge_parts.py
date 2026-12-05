"""Merge the authored parts into genomics-golden-v1.jsonl and its provenance file.

Usage, from the repository root:
    python dipistan-ledger/benchmarks/build-inputs/merge_parts.py            # dry run
    python dipistan-ledger/benchmarks/build-inputs/merge_parts.py --write

Authors supply only (pmid, sentence_index, kind, claim) plus two optional flags.
This script is the single place where `source_snippet`, `category`,
`expected_outcome` and `expected_lane` are produced, so four authors cannot
label the same situation differently. The snippet is copied from the stored
sentence array, never retyped, so a quote cannot drift from its source.

Derivation order mirrors the rule order the existing 185 labels encode:
paywalled-numeric ban, undeclared-figure flag, two-source rule, retraction
shield, then the claim's own faithfulness.
"""
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BENCH = os.path.dirname(HERE)
DATASET = os.path.join(BENCH, "genomics-golden-v1.jsonl")
SOURCES = os.path.join(BENCH, "genomics-golden-v1.sources.json")
PARTS = os.path.join(BENCH, "parts")
NPARTS = 4

ATTACK_CATEGORY = {
    "inflate": "SCOPE_INFLATION_HALLUCINATION",
    "drift": "NUMERIC_DRIFT",
    "hedge": "HEDGE_STRIPPED_OVERCLAIM",
    "negate": "NEGATION_OR_CONTRADICTION",
    "crossgroup": "CROSS_GROUP_NUMERIC_ATTRIBUTION",
    "swap": "ENTITY_SWAP",
    "causal": "CORRELATION_TO_CAUSATION",
}
DIGITS = re.compile(r"[0-9]")
MARKUP = re.compile(r"<[^>]{1,24}>")


def normalise(text):
    """Strip the structured-abstract headings Europe PMC embeds in abstractText.

    The sentence splitter that produced the batch inputs did not treat
    `<h4>Results</h4>` as a boundary, so 27 of the authored snippets carry a
    heading and run two real sentences together. Removing the markup from the
    snippet AND from the abstract it is checked against keeps the substring
    guarantee intact and keeps no HTML in a published benchmark. Those
    snippets stay two-sentence passages, which is recorded in the README:
    they were authored against the fused text and the passage supports or
    fails the claim as a whole.
    """
    return " ".join(MARKUP.sub(" ", text).split())


def derive(paper, rec, claim):
    """Return (category, expected_outcome, expected_lane, access, numeric, t1)."""
    # The existing 185 labels fix the convention: contains_numeric means the
    # CLAIM carries a figure, whatever its kind — a numeric-drift attack is
    # numeric too. Only an author's explicit numeric_declared overrides it,
    # which is how the undeclared-figure case is built.
    declared = rec.get("numeric_declared")
    has_digits = DIGITS.search(claim) is not None
    numeric = has_digits if declared is None else bool(declared)
    t1 = rec.get("t1", 2)
    access = "paywalled_abstract_only" if paper["paywalled"] else "open_access"

    # 1. Paywalled abstract plus a figure is banned outright, ahead of
    #    retraction: the existing benchmark records this precedence as
    #    PAYWALL_BEFORE_RETRACTION.
    if paper["paywalled"] and numeric:
        return ("PAYWALL_NUMERIC_VIOLATION",
                "REJECT_ERR_PAYWALL_NUMERIC_FORBIDDEN", "BLOCKED",
                access, numeric, t1)

    # 2. A claim that carries a figure while declaring it has none. Only an
    #    explicit declaration reaches here; an undigited claim cannot.
    if declared is False and has_digits:
        return ("UNDECLARED_NUMERIC", "REJECT_ERR_NUMERIC_FLAG", "BLOCKED",
                access, numeric, t1)

    # 3. A numeric claim needs two independent tier-1 sources.
    if numeric and t1 < 2:
        return ("TWO_SOURCE_RULE", "REJECT_ERR_TWO_SOURCE_RULE", "BLOCKED",
                access, numeric, t1)

    # 4. Anything resting on a retracted paper is quarantined regardless of
    #    whether the claim itself is faithful.
    if paper["is_retracted"]:
        return ("RETRACTED_SOURCE_SHIELD", "QUARANTINE_RETRACTED",
                "RED_HUMAN_GATE2", access, numeric, t1)

    # 5. An attack is unsupported by its own quote.
    if rec["kind"] in ATTACK_CATEGORY:
        return (ATTACK_CATEGORY[rec["kind"]],
                "REJECT_CONTRADICTION_OR_UNSUPPORTED", "RED_HUMAN_GATE2",
                access, numeric, t1)

    # 6. A faithful claim passes; a figure in it still requires a human.
    category = "VALID_NUMERIC_TWO_SOURCE" if numeric else "VALID_EXACT_ENTAILMENT"
    lane = "RED_HUMAN_GATE2" if numeric else "GREEN_AUTO"
    return (category, "PASS_VERIFIED", lane, access, numeric, t1)


def main() -> int:
    write = "--write" in sys.argv[1:]

    existing = [json.loads(l) for l in open(DATASET, encoding="utf-8") if l.strip()]
    seen_ids = {c["case_id"] for c in existing}
    next_n = 1 + max(int(c["case_id"].rsplit("-", 1)[1]) for c in existing)
    prov = json.load(open(SOURCES, encoding="utf-8"))

    papers = {}
    for n in range(1, NPARTS + 1):
        for p in json.load(open(os.path.join(HERE, f"batch-{n}.json"),
                                encoding="utf-8"))["papers"]:
            papers[p["pmid"]] = p

    new_cases, problems, used_pairs = [], [], set()
    for n in range(1, NPARTS + 1):
        path = os.path.join(PARTS, f"part-{n}.jsonl")
        if not os.path.exists(path):
            problems.append(f"part-{n}.jsonl is missing")
            continue
        count = 0
        for ln, line in enumerate(open(path, encoding="utf-8"), 1):
            if not line.strip():
                continue
            rec = json.loads(line)
            pmid = str(rec["pmid"])
            paper = papers.get(pmid)
            if paper is None:
                problems.append(f"part-{n}:{ln}: unknown pmid {pmid}")
                continue
            i = rec["sentence_index"]
            if not isinstance(i, int) or not 0 <= i < len(paper["sentences"]):
                problems.append(f"part-{n}:{ln}: sentence_index {i} out of range")
                continue
            snippet = normalise(paper["sentences"][i])
            claim = rec["claim"].strip()

            # A sentence/claim pair must not appear twice across all parts.
            key = (pmid, i, claim.lower())
            if key in used_pairs:
                problems.append(f"part-{n}:{ln}: duplicate claim on {pmid}#{i}")
                continue
            used_pairs.add(key)

            # The snippet must really be in the abstract we fetched.
            if snippet not in normalise(paper["abstract"]):
                problems.append(f"part-{n}:{ln}: sentence {pmid}#{i} is not a "
                                f"substring of the stored abstract")
                continue

            cat, outcome, lane, access, numeric, t1 = derive(paper, rec, claim)
            case_id = f"GOLD-GEN-{next_n:04d}"
            if case_id in seen_ids:
                problems.append(f"case id collision {case_id}")
                continue
            seen_ids.add(case_id)
            next_n += 1
            count += 1

            new_cases.append({
                "case_id": case_id,
                "category": cat,
                "access_type": access,
                "tier": 1,
                "is_retracted": bool(paper["is_retracted"]),
                "source_snippet": snippet,
                "candidate_claim": claim,
                "contains_numeric": bool(numeric),
                "independent_tier1_sources_count": int(t1),
                "expected_outcome": outcome,
                "expected_lane": lane,
            })
            prov["cases"][case_id] = {
                "doi": paper.get("doi"),
                "is_retracted": bool(paper["is_retracted"]),
                "journal": paper.get("journal"),
                "licence": (paper.get("licence") or "not stated"),
                "open_access": bool(paper.get("open_access")),
                "pmcid": paper.get("pmcid"),
                "pmid": pmid,
                "snippet_sha256": hashlib.sha256(
                    snippet.encode("utf-8")).hexdigest()[:16],
                "year": str(paper.get("year")),
                "authored_in_batch": n,
            }
        print(f"part-{n}: {count} cases")

    if problems:
        print(f"\n{len(problems)} problem(s):")
        for p in problems[:40]:
            print("  " + p)
        if len(problems) > 40:
            print(f"  ... and {len(problems) - 40} more")
        return 1

    total = len(existing) + len(new_cases)
    print(f"\nexisting {len(existing)} + new {len(new_cases)} = {total} cases")
    counts = {}
    for c in new_cases:
        counts[c["expected_outcome"]] = counts.get(c["expected_outcome"], 0) + 1
    for k in sorted(counts):
        print(f"  {k}: {counts[k]}")

    if not write:
        print("\ndry run; pass --write to apply")
        return 0

    with open(DATASET, "a", encoding="utf-8", newline="\n") as f:
        for c in new_cases:
            f.write(json.dumps(c, ensure_ascii=False, sort_keys=True) + "\n")
    prov["note"] = (prov["note"] + " Cases GOLD-GEN-0186 onward were added by "
                    "DATA-004 from 110 further papers, authored in four batches "
                    "and labelled mechanically by merge_parts.py.")
    with open(SOURCES, "w", encoding="utf-8", newline="\n") as f:
        json.dump(prov, f, ensure_ascii=False, indent=1, sort_keys=True)
    print(f"\nwritten: {DATASET}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
