"""Identify entities shared across partitions in an ML dataset manifest."""
import argparse
import csv
import json
from collections import Counter, defaultdict
from itertools import combinations


def audit(stream):
    reader = csv.reader(stream, strict=True)
    if next(reader, None) != ["entity", "split"]:
        raise ValueError("expected header entity,split")
    entities = defaultdict(Counter)
    totals = Counter()
    for line, row in enumerate(reader, 2):
        if len(row) != 2 or not all(value.strip() for value in row):
            raise ValueError(f"expected two nonempty fields at record {line}")
        entity, split = map(str.strip, row)
        entities[entity][split] += 1
        totals[split] += 1

    pairs = Counter()
    affected_rows = 0
    overlaps = {}
    for entity, counts in sorted(entities.items()):
        if len(counts) > 1:
            overlaps[entity] = dict(sorted(counts.items()))
            affected_rows += sum(counts.values())
            pairs.update(combinations(sorted(counts), 2))
    return {"rows_by_split": dict(sorted(totals.items())), "entities": len(entities),
            "affected_rows": affected_rows, "overlaps": overlaps,
            "pairs": [{"splits": list(pair), "shared_entities": total}
                      for pair, total in sorted(pairs.items())]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest")
    parser.add_argument("--fail-on-overlap", action="store_true")
    args = parser.parse_args()
    try:
        with open(args.manifest, encoding="utf-8-sig", newline="") as stream:
            report = audit(stream)
    except (ValueError, OSError, csv.Error) as exc:
        parser.exit(2, f"Manifest error: {exc}\n")
    print(json.dumps(report, indent=2))
    raise SystemExit(int(args.fail_on_overlap and bool(report["overlaps"])))
