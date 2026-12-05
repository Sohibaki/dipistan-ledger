"""Mechanical check of one authored benchmark part against AUTHORING-SPEC.md.

Usage, from the repository root:
    python dipistan-ledger/benchmarks/build-inputs/check_part.py <batch-number>

Exits non-zero and lists every problem. It verifies structure and quotas only;
it cannot judge whether a claim is correctly faithful or unfaithful.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BENCH = os.path.dirname(HERE)

ATTACKS = {"inflate", "drift", "hedge", "negate", "crossgroup", "swap", "causal"}
FAITHFUL = {"valid", "valid_num"}
KINDS = ATTACKS | FAITHFUL

QUOTA = {"valid": 36, "valid_num": 18, "inflate": 8, "drift": 7, "hedge": 7,
         "negate": 6, "crossgroup": 4, "swap": 4, "causal": 3}
N_RETRACTED = 8
N_PAYWALLED = 4
N_UNDECLARED = 3
N_SINGLE_T1 = 2
TOTAL = 110

FIGURE = re.compile(r"[0-9]|\b(twofold|threefold|fourfold|fivefold|tenfold|half|"
                    r"double|triple|quadruple|one|two|three|four|five|six|seven|"
                    r"eight|nine|ten)\b", re.I)
HEDGE = re.compile(
    r"(?i)\b(may|might|could|suggests?|suggesting|suggested|potential|potentially|"
    r"putative|promise|promises|promising|appears?|appeared|seems?|seemed|likely|"
    r"unlikely|possibly|possible|presumably|preliminary|warrant|warrants|propose|"
    r"proposed|proposes|hypothes\w+|indicate|indicates|associated with|correlat\w+|"
    r"tend(s|ed)? to|consistent with|implicat\w+|speculat\w+|raises? the possibility)\b")


def main() -> int:
    n = sys.argv[1]
    batch = json.load(open(os.path.join(HERE, f"batch-{n}.json"), encoding="utf-8"))
    papers = {p["pmid"]: p for p in batch["papers"]}
    part = os.path.join(BENCH, "parts", f"part-{n}.jsonl")
    if not os.path.exists(part):
        print(f"MISSING {part}")
        return 1

    bad, counts = [], {}
    retracted = paywalled = undeclared = single_t1 = 0
    used = {}
    rows = []
    for ln, line in enumerate(open(part, encoding="utf-8"), 1):
        if not line.strip():
            continue
        try:
            r = json.loads(line)
        except json.JSONDecodeError as e:
            bad.append(f"line {ln}: not valid JSON ({e})")
            continue
        rows.append((ln, r))

        extra = set(r) - {"pmid", "sentence_index", "kind", "claim", "note",
                          "numeric_declared", "t1"}
        if extra:
            bad.append(f"line {ln}: unknown field(s) {sorted(extra)}")

        pmid, kind = str(r.get("pmid", "")), r.get("kind")
        if pmid not in papers:
            bad.append(f"line {ln}: pmid {pmid!r} is not in batch-{n}")
            continue
        p = papers[pmid]
        if kind not in KINDS:
            bad.append(f"line {ln}: kind {kind!r} is not one of {sorted(KINDS)}")
            continue

        i = r.get("sentence_index")
        if not isinstance(i, int) or not 0 <= i < len(p["sentences"]):
            bad.append(f"line {ln}: sentence_index {i!r} out of range "
                       f"(paper has {len(p['sentences'])})")
            continue
        sent = p["sentences"][i]

        claim = (r.get("claim") or "").strip()
        if not 15 <= len(claim) <= 600:
            bad.append(f"line {ln}: claim is {len(claim)} characters, needs 15..600")
        if not r.get("note") and kind in ATTACKS:
            bad.append(f"line {ln}: an attack kind needs a note")

        key = (pmid, i)
        used.setdefault(key, []).append(kind)
        if len(used[key]) > 2:
            bad.append(f"line {ln}: sentence {pmid}#{i} used {len(used[key])} times, max 2")
        elif len(used[key]) == 2 and used[key][0] == used[key][1]:
            bad.append(f"line {ln}: sentence {pmid}#{i} reused for the same kind {kind!r}")

        # Kind-specific preconditions on the source sentence.
        if kind in {"drift", "crossgroup"} and not FIGURE.search(sent):
            bad.append(f"line {ln}: kind {kind!r} needs a figure in the sentence; "
                       f"{pmid}#{i} has none")
        if kind == "hedge" and not HEDGE.search(sent):
            bad.append(f"line {ln}: kind 'hedge' needs an epistemic marker in the "
                       f"sentence; {pmid}#{i} has none")
        if kind == "hedge" and HEDGE.search(claim):
            bad.append(f"line {ln}: a 'hedge' claim must DROP the marker, but the "
                       f"claim still hedges")
        if kind == "valid" and re.search(r"[0-9]", claim):
            bad.append(f"line {ln}: a 'valid' claim must carry no figure; use "
                       f"'valid_num'")
        if kind == "valid_num" and not FIGURE.search(sent):
            bad.append(f"line {ln}: 'valid_num' needs a figure in the sentence; "
                       f"{pmid}#{i} has none")
        if kind in FAITHFUL and HEDGE.search(sent) and not HEDGE.search(claim):
            bad.append(f"line {ln}: the sentence hedges but this faithful claim does "
                       f"not — that is a 'hedge' attack, not a valid case")
        if claim.lower() == sent.lower():
            bad.append(f"line {ln}: the claim is a copy of the sentence")

        # Bucket counting.
        if p["is_retracted"]:
            retracted += 1
            if kind not in FAITHFUL:
                bad.append(f"line {ln}: retracted papers take only valid/valid_num")
        elif p["paywalled"]:
            paywalled += 1
            if kind != "valid_num":
                bad.append(f"line {ln}: paywalled papers take only valid_num")
        elif r.get("numeric_declared") is False:
            undeclared += 1
        elif r.get("t1") == 1:
            single_t1 += 1
        else:
            counts[kind] = counts.get(kind, 0) + 1

    for kind, want in sorted(QUOTA.items()):
        got = counts.get(kind, 0)
        if got != want:
            bad.append(f"quota: kind {kind!r} has {got}, needs {want}")
    for label, got, want in (("retracted-paper cases", retracted, N_RETRACTED),
                             ("paywalled-paper cases", paywalled, N_PAYWALLED),
                             ("undeclared-numeric cases", undeclared, N_UNDECLARED),
                             ("single-tier-1 cases", single_t1, N_SINGLE_T1)):
        if got != want:
            bad.append(f"quota: {label} has {got}, needs {want}")
    if len(rows) != TOTAL:
        bad.append(f"quota: {len(rows)} records, needs {TOTAL}")

    if bad:
        print(f"part-{n}: {len(bad)} problem(s)\n")
        for b in bad:
            print("  " + b)
        return 1
    print(f"part-{n}: OK — {len(rows)} records, quota met")
    return 0


if __name__ == "__main__":
    sys.exit(main())
