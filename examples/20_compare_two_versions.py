"""Is version B really better than version A, or was it luck?

Both versions answered the same 200 test cases. We compare them case by case,
which says far more than comparing two averages. Then we check an LLM judge.

Run: python examples/20_compare_two_versions.py
"""
import math
import random

random.seed(7)

# How many of the 200 cases fell into each group
BOTH_PASS, ONLY_A, ONLY_B, BOTH_FAIL = 142, 8, 22, 28
CASES = [(1, 1)] * BOTH_PASS + [(1, 0)] * ONLY_A + [(0, 1)] * ONLY_B + [(0, 0)] * BOTH_FAIL


def interval(passed, n, z=1.96):
    """Wilson 95% interval for a pass rate."""
    p = passed / n
    middle = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return middle - half, middle + half


def sign_test(wins, losses):
    """If A and B were equally good, how often would we see a split this uneven?"""
    n = wins + losses
    tail = sum(math.comb(n, k) for k in range(max(wins, losses), n + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def bootstrap(cases, rounds=5000):
    """Redraw the cases many times, and see how the gap between B and A moves."""
    gaps = []
    for _ in range(rounds):
        sample = random.choices(cases, k=len(cases))
        gaps.append(sum(b - a for a, b in sample) / len(sample))
    gaps.sort()
    return gaps[int(0.025 * rounds)], gaps[int(0.975 * rounds)]


def kappa(both_pass, only_person, only_judge, both_fail):
    """Agreement between a person and a judge, after removing agreement by luck."""
    n = both_pass + only_person + only_judge + both_fail
    agree = (both_pass + both_fail) / n
    person, judge = (both_pass + only_person) / n, (both_pass + only_judge) / n
    luck = person * judge + (1 - person) * (1 - judge)
    return agree, (agree - luck) / (1 - luck)


if __name__ == "__main__":
    n = len(CASES)
    for name, passed in (("A", sum(a for a, _ in CASES)), ("B", sum(b for _, b in CASES))):
        low, high = interval(passed, n)
        print(f"{name}: {passed}/{n} = {passed / n:.0%}   plausible range {low:.0%} to {high:.0%}")

    print(f"\nB fixed {ONLY_B} cases and broke {ONLY_A}")
    print(f"chance of a split this uneven by luck: {sign_test(ONLY_B, ONLY_A):.3f}")
    low, high = bootstrap(CASES)
    print(f"gain: {(ONLY_B - ONLY_A) / n:+.1%}   plausible range {low:+.1%} to {high:+.1%}")

    agree, k = kappa(both_pass=82, only_person=3, only_judge=9, both_fail=6)
    print(f"\njudge agrees with a person on {agree:.0%} of 100 answers, kappa {k:.2f}")
    print(f"but it noticed only 6 of the {9 + 6} bad answers")
