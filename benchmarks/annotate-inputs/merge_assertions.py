"""Resolve the annotated parts into `assertion` objects on the benchmark.

    python dipistan-ledger/benchmarks/annotate-inputs/merge_assertions.py        # dry run
    python dipistan-ledger/benchmarks/annotate-inputs/merge_assertions.py --write

Annotators supply surfaces and occurrence indices. This script is the single
place where a character offset is produced and the only place that chooses a
binding span, which it does mechanically: the binding is the smallest span
covering everything the annotator anchored.

Both of those are deliberate. An offset typed by hand cannot be trusted against
the text, and a binding span chosen by hand is the one field an annotator could
use to change a verdict - widen it and a hedge falls inside, narrow it and the
hedge falls out. Taking the choice away is what makes the measurement mean
something.

entity_id is derived from the surface, because the benchmark has no entity
registry and the binding checks only compare entity ids through an alias
resolver, which the harness runs as nil. A stable placeholder keeps the record
shape honest without pretending to an identity the benchmark does not have.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BENCH = os.path.dirname(HERE)
DATASET = os.path.join(BENCH, "genomics-golden-v1.jsonl")
NPARTS = 4


def nth_span(snippet, surface, nth):
    """Return (start, end) in RUNE offsets of the nth occurrence, or None.

    Python string indices are already rune indices, which is what the Go side
    means by start_char (internal/ephemeral uses rune offsets throughout).
    """
    at = 0
    for _ in range(nth + 1):
        i = snippet.find(surface, at)
        if i < 0:
            return None
        at = i + 1
    return (i, i + len(surface))


def entity_id(surface):
    digest = hashlib.sha256(surface.strip().lower().encode("utf-8")).hexdigest()
    return "DIP-ENT-" + digest[:12]


def build(rec, snippet):
    """Return (assertion, error)."""
    spans = []

    def span(surface, nth, label):
        s = nth_span(snippet, surface, nth)
        if s is None:
            raise ValueError(f"{label} surface {surface!r} is not in the snippet "
                             f"at occurrence {nth}")
        spans.append(s)
        return {"start_char": s[0], "end_char": s[1], "surface": surface}

    try:
        pred = span(rec["predicate_surface"], rec.get("predicate_nth", 0), "predicate")
        arguments = []
        for a in rec["arguments"]:
            sp = span(a["surface"], a.get("nth", 0), f"argument {a['role']}")
            arguments.append({"role": a["role"], "entity_id": entity_id(a["surface"]), **sp})
        numerics = []
        for num in rec.get("numerics") or []:
            sp = span(num["surface"], num.get("nth", 0), "numeric")
            numerics.append({"value": float(num["value"]), "unit": num.get("unit") or "none",
                             "comparator": num.get("comparator") or "exact",
                             "applies_to_role": num["applies_to_role"], **sp})
        marker = None
        if rec.get("modality_marker"):
            m = rec["modality_marker"]
            marker = span(m["surface"], m.get("nth", 0), "modality_marker")
    except (ValueError, KeyError) as exc:
        return None, str(exc)

    binding = {"anchor_index": 0,
               "start_char": min(s[0] for s in spans),
               "end_char": max(s[1] for s in spans)}

    return {"predicate": rec["predicate"], "predicate_span": pred,
            "polarity": rec["polarity"], "modality": rec["modality"],
            "binding": binding, "modality_marker": marker,
            "arguments": arguments, "numerics": numerics}, None


def main():
    write = "--write" in sys.argv[1:]
    cases = [json.loads(l) for l in open(DATASET, encoding="utf-8") if l.strip()]
    by_id = {c["case_id"]: c for c in cases}

    annotated, problems, blocked = {}, [], []
    for n in range(1, NPARTS + 1):
        path = os.path.join(BENCH, "assertions", f"part-{n}.jsonl")
        if not os.path.exists(path):
            problems.append(f"part-{n}.jsonl is missing")
            continue
        count = 0
        for ln, line in enumerate(open(path, encoding="utf-8"), 1):
            if not line.strip():
                continue
            rec = json.loads(line)
            cid = rec.get("case_id")
            if cid not in by_id:
                problems.append(f"part-{n}:{ln}: unknown case_id {cid!r}")
                continue
            if cid in annotated:
                problems.append(f"part-{n}:{ln}: {cid} annotated twice")
                continue
            if "blocked" in rec:
                blocked.append((cid, rec["blocked"]))
                continue
            assertion, err = build(rec, by_id[cid]["source_snippet"])
            if err:
                problems.append(f"part-{n}:{ln} ({cid}): {err}")
                continue
            annotated[cid] = assertion
            count += 1
        print(f"part-{n}: {count} assertions")

    print(f"\n{len(annotated)} of {len(cases)} cases annotated, {len(blocked)} blocked")
    for cid, why in blocked:
        print(f"  blocked {cid}: {why}")
    if problems:
        print(f"\n{len(problems)} problem(s):")
        for p in problems[:40]:
            print("  " + p)
        if len(problems) > 40:
            print(f"  ... and {len(problems) - 40} more")
        return 1

    if not write:
        print("\ndry run; pass --write to apply")
        return 0

    with open(DATASET, "w", encoding="utf-8", newline="\n") as f:
        for c in cases:
            if c["case_id"] in annotated:
                c["assertion"] = annotated[c["case_id"]]
            f.write(json.dumps(c, ensure_ascii=False, sort_keys=True) + "\n")
    print(f"\nwritten: {DATASET}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
