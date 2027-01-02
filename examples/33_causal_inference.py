"""Did the coupon work? Three answers from the same kind of data, and one is wrong.

The data is invented, so here we know the truth: a coupon adds $5.
In real life you never see the truth, which is the whole difficulty.

Run: python examples/33_causal_inference.py
"""
import random
from statistics import mean

TRUTH = 5


def customers(rng, count=20_000, by_chance=False):
    """Loyal customers spend more anyway. The shop also sends them more coupons."""
    rows = []
    for _ in range(count):
        loyal = rng.random() < 0.3
        chance = 0.5 if by_chance else (0.8 if loyal else 0.1)
        coupon = rng.random() < chance
        spent = 20 + 40 * loyal + TRUTH * coupon + rng.gauss(0, 10)
        rows.append((loyal, coupon, spent))
    return rows


def difference(rows):
    return mean(s for _, c, s in rows if c) - mean(s for _, c, s in rows if not c)


def adjusted(rows):
    """Compare loyal with loyal and new with new, and then average the groups by size."""
    total = 0
    for group in (True, False):
        part = [row for row in rows if row[0] == group]
        total += difference(part) * len(part) / len(rows)
    return total


def diff_in_diff(rng, shops=200):
    """City A starts coupons in May. City B doesn't. Both grow by $3 anyway."""
    sales = lambda base, extra: mean(base + extra + rng.gauss(0, 4) for _ in range(shops))
    a_before, a_after = sales(50, 0), sales(50, 3 + TRUTH)
    b_before, b_after = sales(42, 0), sales(42, 3)
    return a_after - a_before, (a_after - a_before) - (b_after - b_before)


def main():
    rng = random.Random(5)
    rows = customers(rng)
    only_before_after, did = diff_in_diff(rng)
    print(f"The truth: a coupon adds ${TRUTH}\n")
    for name, value in [
        ("With coupon against without", difference(rows)),
        ("The same, loyal and new customers apart", adjusted(rows)),
        ("An experiment: coupons by chance", difference(customers(rng, by_chance=True))),
        ("City A, before and after", only_before_after),
        ("City A's change, minus city B's", did)]:
        print(f"{name:<42}{value:>7.1f}$".replace("$", " dollars"))


if __name__ == "__main__":
    main()
