"""Grow a decision, then boost it: each small tree fixes what the last ones got wrong.

Six apartments, one question per tree. Real libraries use the same idea with
hundreds of deeper trees and many columns.

Run: python examples/21_boosted_trees.py
"""
# size in square meters, minutes to the center, rent
HOMES = [(30, 5, 900), (35, 30, 650), (50, 10, 1200), (55, 40, 800), (80, 15, 1700), (90, 45, 1150)]
COLUMNS = ("size", "minutes")
STEP = 0.5  # trust each tree only halfway


def mean(values):
    return sum(values) / len(values)


def best_split(rows, targets):
    """Try every column and cut point. Keep the one that leaves the smallest error."""
    best = None
    for column in range(len(COLUMNS)):
        values = sorted({row[column] for row in rows})
        for low, high in zip(values, values[1:]):
            cut = (low + high) / 2
            left = [t for row, t in zip(rows, targets) if row[column] <= cut]
            right = [t for row, t in zip(rows, targets) if row[column] > cut]
            error = sum((t - mean(side)) ** 2 for side in (left, right) for t in side)
            if best is None or error < best[0]:
                best = (error, column, cut, mean(left), mean(right))
    return best[1:]


def answer(tree, row):
    column, cut, left, right = tree
    return left if row[column] <= cut else right


if __name__ == "__main__":
    rents = [home[2] for home in HOMES]
    guesses = [mean(rents)] * len(HOMES)
    print(f"start: always guess {guesses[0]:.0f}, average miss "
          f"{mean([abs(r - g) for r, g in zip(rents, guesses)]):.0f}")
    for number in range(1, 31):
        leftovers = [rent - guess for rent, guess in zip(rents, guesses)]
        tree = best_split(HOMES, leftovers)
        guesses = [g + STEP * answer(tree, home) for g, home in zip(guesses, HOMES)]
        miss = mean([abs(r - g) for r, g in zip(rents, guesses)])
        if number <= 4 or number in (10, 30):
            column, cut, left, right = tree
            print(f"tree {number:>2}: {COLUMNS[column]} <= {cut:g}? yes {left:+.0f}, no {right:+.0f}"
                  f"   average miss now {miss:.0f}")
