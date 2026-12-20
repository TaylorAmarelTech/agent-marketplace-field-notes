"""Recalculate the Care Prep comparisons using Python 3.10+ and the standard library."""
from collections import defaultdict
from decimal import Decimal
import json
from pathlib import Path


def compare(rows):
    """Group displayed aggregates and require at least one strict pass on each side."""
    groups = defaultdict(list)
    for row in rows:
        completed = row["execution_percent"]
        grounded = row["grounding_percent_of_completions"]
        if row["attempts"] <= 0 or not 0 <= completed <= 100:
            raise ValueError("Invalid run count or execution percentage")
        if (completed == 0) != (grounded is None):
            raise ValueError("Only a row with no completions has undefined grounding")
        if grounded is not None and not 0 <= grounded <= 100:
            raise ValueError("Invalid grounding percentage")
        if not Decimal(row["credits"]) > 0:
            raise ValueError("A credit ratio requires positive credits")
        groups[row["model"]].append(row)

    for model, pair in groups.items():
        if len(pair) != 2 or len({r["harness"] for r in pair}) != 2:
            raise ValueError(f"Expected two distinct harnesses for {model}")
        high, low = sorted(pair, key=lambda r: Decimal(r["credits"]), reverse=True)
        ratio = Decimal(high["credits"]) / Decimal(low["credits"])
        rates = [r["grounding_percent_of_completions"] for r in pair]
        yield model, high["harness"], low["harness"], ratio, all(r is not None and r > 0 for r in rates)


def main():
    data = json.loads(Path(__file__).with_name("care-prep.json").read_bytes())
    pairs = list(compare(data["measurements"]))
    if len(pairs) != 4:
        raise ValueError("The published study has four model pairs")
    for model, high, low, ratio, qualified in pairs:
        result = "both passed" if qualified else "insufficient qualifying results"
        print(f"{model:20}  {high} / {low}  {ratio:.2f}x  {result}")
    print(f"Pairs with a strict pass on each side: {sum(p[-1] for p in pairs)}/{len(pairs)}")


if __name__ == "__main__":
    main()
