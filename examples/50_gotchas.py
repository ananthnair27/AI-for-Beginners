"""Ten traps, measured. In each one, the numbers look fine and are wrong.

Everything is simulated with fixed random numbers, so you can change a value
and watch what happens. Takes a few seconds.

Run: python examples/50_gotchas.py
"""
import math
import random
from collections import Counter

rng = random.Random(7)


def choose_columns_first(peek, rows=40, columns=1000, keep=10):
    """Labels are coin flips, so nobody can beat 50%. Choosing columns with the test rows in view 'can'."""
    X = [[rng.gauss(0, 1) for _ in range(columns)] for _ in range(rows)]
    y = [i % 2 for i in range(rows)]
    right = 0
    for fold in range(5):
        train = [i for i in range(rows) if i // 2 % 5 != fold]

        def gap(column, among):
            one = [X[i][column] for i in among if y[i]]
            zero = [X[i][column] for i in among if not y[i]]
            return sum(one) / len(one) - sum(zero) / len(zero)
        best = sorted(range(columns), key=lambda c: -abs(gap(c, range(rows) if peek else train)))[:keep]
        sign = {c: 1 if gap(c, train) > 0 else -1 for c in best}
        right += sum((sum(sign[c] * X[i][c] for c in best) > 0) == y[i] for i in range(rows) if i not in train)
    return right / rows


def stop_when_it_looks_good(looks, trials=2000, users_per_look=100):
    """Two identical versions. How often does somebody announce a winner?"""
    wins = 0
    for _ in range(trials):
        a = b = 0
        for look in range(1, looks + 1):
            # the number of successes among 100 users at 50%, drawn from the bell curve
            a += rng.gauss(50, 5)
            b += rng.gauss(50, 5)
            n = look * users_per_look
            z = abs(a - b) / math.sqrt(n * 0.5)
            if z > 1.96:
                wins += 1
                break
    return wins / trials


def best_of_many_prompts(prompts, questions=50, quality=0.8, trials=500):
    """All prompts are equally good. What does the 'winner' score on the test set?"""
    return sum(max(sum(rng.random() < quality for _ in range(questions)) for _ in range(prompts))
               for _ in range(trials)) / trials / questions


def p95(values):
    return sorted(values)[int(0.95 * len(values))]


def fit(forget_to_reset, steps=30, rate=0.1):
    """Learn y = 2x. Forgetting to clear the old gradient is a classic bug in training loops."""
    weight, gradient, history = 0.0, 0.0, []
    for _ in range(steps):
        if not forget_to_reset:
            gradient = 0.0
        gradient += 2 * (weight - 2) * 1
        weight -= rate * gradient
        history.append(weight)
    return history


def unique_people(people=200_000, postcodes=20):
    """Names removed. Only postcode, date of birth and sex are left."""
    seen = Counter((rng.randrange(postcodes), rng.randrange(80 * 365), rng.randrange(2)) for _ in range(people))
    return sum(count == 1 for count in seen.values()) / people


if __name__ == "__main__":
    print("1. Rare events. 1 payment in 200 is fraud, and a 'model' always says 'no fraud'")
    print(f"   accuracy {199 / 200:.1%}, fraud found 0%\n")

    print("2. Columns chosen before the split. The labels are coin flips")
    for peek, label in ((True, "chosen with all rows     "), (False, "chosen in training only  ")):
        print(f"   {label} accuracy {sum(choose_columns_first(peek) for _ in range(10)) / 10:.0%}")

    print("\n3. An A/B test of two identical versions")
    for looks in (1, 5, 20):
        print(f"   looked {looks:>2} times, stopped at the first 'significant': "
              f"{stop_when_it_looks_good(looks):.0%} false winners")

    print("\n4. Equal prompts, all right 80% of the time, 50 test questions")
    for prompts in (1, 5, 20):
        print(f"   best of {prompts:>2}: scores {best_of_many_prompts(prompts):.0%}")

    print("\n5. The average of two servers' 95th percentiles")
    busy, idle = [rng.expovariate(1 / 2.0) for _ in range(9000)], [rng.expovariate(1 / 0.2) for _ in range(1000)]
    print(f"   averaged {(p95(busy) + p95(idle)) / 2:.1f} s, for all requests together {p95(busy + idle):.1f} s")

    print("\n6. Each layer tries 3 times: app, gateway, library")
    print(f"   calls to a model that is already down, for one click: {3 ** 3}")

    print("\n7. An agent whose every step works 95% of the time")
    print("   " + ", ".join(f"{steps} steps: {0.95 ** steps:.0%}" for steps in (1, 5, 10, 20)))

    print("\n8. Guardrails that are right 99% of the time")
    attacks, normal = 10, 9990
    alarms = attacks * 0.99 + normal * 0.01
    print(f"   1 attack in 1,000 messages: {attacks * 0.99 / alarms:.0%} of alarms are real attacks")
    print(f"   8 such checks in a row stop {1 - 0.99 ** 8:.0%} of the harmless messages")

    print("\n9. A training loop that doesn't clear old gradients. The right weight is 2")
    for bug in (False, True):
        print(f"   {'forgotten' if bug else 'cleared  '}: " + " ".join(f"{w:5.2f}" for w in fit(bug)[4::5]))

    print("\n10. 'Anonymous': 200,000 people in 20 postcodes, without names")
    print(f"   only one person has this postcode, date of birth and sex: {unique_people():.0%} of people")
