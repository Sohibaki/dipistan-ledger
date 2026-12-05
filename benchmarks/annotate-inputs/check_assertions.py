"""Mechanical check of one annotated part (DATA-005).

    python dipistan-ledger/benchmarks/annotate-inputs/check_assertions.py N

Verifies that every surface really occurs in its snippet at the occurrence the
annotator named, that the roles are legal and unique, that numerics point at a
role that was filled, and that every case of the batch was annotated.

It says NOTHING about whether an annotation is correct, and it reads nothing
that carries an expected outcome. A clean run means the part is well formed, not
that it is right. That distinction is the whole point of the exercise.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BENCH = os.path.dirname(HERE)

ROLES = {"agent", "patient", "population", "location", "method", "condition"}
MODALITIES = {"asserted", "suggested", "hypothesised"}
COMPARATORS = {"exact", "up_to", "at_least", "about", "range"}
ALLOWED = {"case_id", "predicate", "predicate_surface", "predicate_nth", "polarity",
           "modality", "modality_marker", "arguments", "numerics", "note", "blocked"}


def nth_index(haystack, needle, nth):
    """Return the rune start of the nth (0-based) occurrence, or -1."""
    at = 0
    for _ in range(nth + 1):
        i = haystack.find(needle, at)
        if i < 0:
            return -1
        at = i + 1
    return i


def main():
    if len(sys.argv) != 2 or not sys.argv[1].isdigit():
        print(__doc__)
        return 2
    n = int(sys.argv[1])

    batch = json.load(open(os.path.join(HERE, f"batch-{n}.json"), encoding="utf-8"))
    cases = {c["case_id"]: c for c in batch["cases"]}

    path = os.path.join(BENCH, "assertions", f"part-{n}.jsonl")
    if not os.path.exists(path):
        print(f"missing: {path}")
        return 1

    problems, seen, blocked = [], set(), []
    for ln, line in enumerate(open(path, encoding="utf-8"), 1):
        if not line.strip():
            continue
        where = f"line {ln}"
        try:
            rec = json.loads(line)
        except json.JSONDecodeError as exc:
            problems.append(f"{where}: not JSON ({exc})")
            continue
        cid = rec.get("case_id")
        case = cases.get(cid)
        if case is None:
            problems.append(f"{where}: case_id {cid!r} is not in batch-{n}")
            continue
        where = f"{where} ({cid})"
        if cid in seen:
            problems.append(f"{where}: annotated twice")
            continue
        seen.add(cid)

        if unknown := set(rec) - ALLOWED:
            problems.append(f"{where}: unknown field(s) {sorted(unknown)}")
            continue
        if "blocked" in rec:
            blocked.append((cid, rec["blocked"]))
            continue

        snippet = case["source_snippet"]

        def surface_ok(label, surface, nth):
            if not isinstance(surface, str) or not surface.strip():
                problems.append(f"{where}: {label} has no surface")
                return False
            if not isinstance(nth, int) or nth < 0:
                problems.append(f"{where}: {label} has nth {nth!r}")
                return False
            if nth_index(snippet, surface, nth) < 0:
                problems.append(f"{where}: {label} surface {surface!r} does not "
                                f"occur {nth + 1} time(s) in the snippet")
                return False
            return True

        for field in ("predicate", "predicate_surface", "polarity", "modality"):
            if field not in rec:
                problems.append(f"{where}: {field} is missing")
        if problems and problems[-1].startswith(f"{where}:"):
            continue

        surface_ok("predicate", rec["predicate_surface"], rec.get("predicate_nth", 0))
        if rec["polarity"] not in {"affirmative", "negative"}:
            problems.append(f"{where}: polarity {rec['polarity']!r}")
        if rec["modality"] not in MODALITIES:
            problems.append(f"{where}: modality {rec['modality']!r}")

        marker = rec.get("modality_marker")
        if rec["modality"] == "asserted":
            if marker is not None:
                problems.append(f"{where}: modality is asserted but a marker is recorded")
        elif not isinstance(marker, dict):
            problems.append(f"{where}: modality {rec['modality']} records no marker")
        else:
            surface_ok("modality_marker", marker.get("surface"), marker.get("nth", 0))

        args = rec.get("arguments")
        if not isinstance(args, list) or not args:
            problems.append(f"{where}: an assertion fills at least one role")
            args = []
        filled = set()
        for i, a in enumerate(args):
            if not isinstance(a, dict) or a.get("role") not in ROLES:
                problems.append(f"{where}: argument {i} has role {a.get('role') if isinstance(a, dict) else a!r}")
                continue
            if a["role"] in filled:
                problems.append(f"{where}: role {a['role']!r} is filled twice")
                continue
            filled.add(a["role"])
            surface_ok(f"argument {a['role']}", a.get("surface"), a.get("nth", 0))

        for i, num in enumerate(rec.get("numerics") or []):
            if not isinstance(num, dict):
                problems.append(f"{where}: numeric {i} is not an object")
                continue
            if not isinstance(num.get("value"), (int, float)):
                problems.append(f"{where}: numeric {i} has value {num.get('value')!r}")
            if num.get("comparator") not in COMPARATORS:
                problems.append(f"{where}: numeric {i} has comparator "
                                f"{num.get('comparator')!r}, not one of {sorted(COMPARATORS)}")
            if num.get("applies_to_role") not in filled:
                problems.append(f"{where}: numeric {i} applies to role "
                                f"{num.get('applies_to_role')!r}, which this case does not fill")
            surface_ok(f"numeric {i}", num.get("surface"), num.get("nth", 0))

    for cid in cases:
        if cid not in seen:
            problems.append(f"{cid} was not annotated")

    print(f"part-{n}: {len(seen)} of {len(cases)} cases, {len(blocked)} blocked")
    for cid, why in blocked:
        print(f"  blocked {cid}: {why}")
    if problems:
        print(f"\n{len(problems)} problem(s):")
        for p in problems[:60]:
            print("  " + p)
        if len(problems) > 60:
            print(f"  ... and {len(problems) - 60} more")
        return 1
    print("check_assertions: OK (well formed; this says nothing about correctness)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
