"""Two ways to learn from people without learning about a person.

Part 1, differential privacy: two harmless totals reveal one salary, unless
they're blurred a little. Part 2, federated averaging: three hospitals train
one model, and the patients' data never leaves the building.

Run: python examples/35_privacy.py
"""
import random
from statistics import mean

SALARIES = [48, 52, 61, 45, 70, 58, 250]       # in thousands. Who earns 250?
LIMIT = 100                                    # nobody counts for more than this


def noise(scale, rng):
    """Laplace noise: the difference of two exponential draws."""
    return rng.expovariate(1 / scale) - rng.expovariate(1 / scale)


def private_total(values, epsilon, rng):
    return sum(min(v, LIMIT) for v in values) + noise(LIMIT / epsilon, rng)


def make_hospital(rng, count, shift):
    """Invented: recovery days = 2 x dose + 5, with noise. Patients differ per hospital."""
    doses = [rng.uniform(0, 4) + shift for _ in range(count)]
    return [(x, 2 * x + 5 + rng.gauss(0, 1)) for x in doses]


def train(data, a, b, rounds, rate=0.02):
    for _ in range(rounds):
        a_slope = mean(2 * (a * x + b - y) * x for x, y in data)
        b_slope = mean(2 * (a * x + b - y) for x, y in data)
        a, b = a - rate * a_slope, b - rate * b_slope
    return a, b


def federated(hospitals, rounds=300):
    a = b = 0.0
    total = sum(len(h) for h in hospitals)
    for _ in range(rounds):
        local = [(train(h, a, b, rounds=5), len(h)) for h in hospitals]     # in each building
        a = sum(w[0] * n for w, n in local) / total                         # only weights travel
        b = sum(w[1] * n for w, n in local) / total
    return a, b


def main():
    rng = random.Random(4)
    print("Total with the boss minus total without the boss:")
    print(f"  exact: {sum(SALARIES) - sum(SALARIES[:-1])}")
    for epsilon in (10, 1):
        draws = [round(private_total(SALARIES, epsilon, rng) - private_total(SALARIES[:-1], epsilon, rng))
                 for _ in range(5)]
        print(f"  epsilon {epsilon}: {draws}")

    crowd = [rng.uniform(30, 90) for _ in range(100_000)]
    print("\nThe average of 100,000 people, epsilon 1:")
    print(f"  exact {mean(crowd):.3f}, blurred {private_total(crowd, 1, rng) / len(crowd):.3f}")

    hospitals = [make_hospital(rng, 40, 0), make_hospital(rng, 400, 2), make_hospital(rng, 100, 4)]
    print("\nRecovery days = a x dose + b. The truth is a = 2, b = 5")
    for name, (a, b) in [("first hospital alone", train(hospitals[0], 0, 0, 1500)),
                         ("all data in one place", train(sum(hospitals, []), 0, 0, 1500)),
                         ("federated", federated(hospitals))]:
        print(f"  {name:<23}a = {a:.2f}, b = {b:.2f}")


if __name__ == "__main__":
    main()
