"""A fictional housing market. Run with Python 3.11+, no external packages."""
import argparse
import csv
import random
from dataclasses import astuple, dataclass, fields
from pathlib import Path
from statistics import mean


@dataclass(frozen=True)
class Sale:
    park: int
    renovated: int
    price_index: float


def city(seed=42, premium=8.0):
    """Generate 400 sales with unequal renovation rates and an additive premium."""
    rng = random.Random(seed)
    sales = []
    for park in (0, 1):
        for i in range(200):
            renovated = int(i < (150 if park else 50))
            value = 100 + 24 * renovated + premium * park + rng.gauss(0, 10)
            sales.append(Sale(park, renovated, round(value, 2)))
    rng.shuffle(sales)
    return sales


def estimate(sales):
    """Return the park coefficient from two least-squares specifications.

    For a binary indicator, the simple slope is the difference in group means.
    Adding an intercept for each renovation group is equivalent to centering
    both the park indicator and the price within that group before fitting.
    """
    rows = list(sales)
    if {s.park for s in rows} != {0, 1}:
        raise ValueError("Both park exposure groups are required")
    simple = mean(s.price_index for s in rows if s.park) - mean(
        s.price_index for s in rows if not s.park
    )
    xy = xx = 0.0
    for status in sorted({s.renovated for s in rows}):
        group = [s for s in rows if s.renovated == status]
        x = mean(s.park for s in group)
        y = mean(s.price_index for s in group)
        if x in (0, 1):
            raise ValueError("Cannot compare both exposures within each group")
        for s in group:
            xy += (s.park - x) * (s.price_index - y)
            xx += (s.park - x) ** 2
    return simple, xy / xx


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--premium", type=float, default=8.0)
    parser.add_argument("--csv", type=Path, help="Create a new CSV of fictional sales")
    args = parser.parse_args()
    sales = city(args.seed, args.premium)
    raw, adjusted = estimate(sales)
    print(f"Planted {args.premium:.2f} | Simple {raw:.2f} | Adjusted {adjusted:.2f}")
    if args.csv:
        with args.csv.open("x", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(f.name for f in fields(Sale))
            writer.writerows(astuple(row) for row in sales)
