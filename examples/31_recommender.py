"""Recommending films: the popular ones, or the ones for you?

People and films have hidden tastes. The program sees only who watched what,
and learns a few numbers for each person and film (matrix factorization).
Then it hides one film of each person, and checks whether it's in the top 10.

Run: python examples/31_recommender.py
"""
import math
import random

PEOPLE, FILMS, SIZE = 300, 200, 8


def make_views(rng):
    """Invented data. Four kinds of taste, and some films that are popular with everybody."""
    views = []
    for person in range(PEOPLE):
        taste = person % 4
        weights = [(6 if film % 4 == taste else 1) * (5 if film < 20 else 1) for film in range(FILMS)]
        seen = set()
        while len(seen) < 15:
            seen.add(rng.choices(range(FILMS), weights)[0])
        seen = sorted(seen)
        rng.shuffle(seen)
        views.append(seen)
    return views


def train(views, rng, rounds=40, rate=0.05, shrink=0.01):
    """Push watched pairs toward 1, and random other pairs toward 0."""
    small = lambda: [rng.gauss(0, 0.1) for _ in range(SIZE)]
    people, films = [small() for _ in range(PEOPLE)], [small() for _ in range(FILMS)]
    general = [0.0] * FILMS                                 # how much everybody likes this film
    for _ in range(rounds):
        for person, seen in enumerate(views):
            for film in seen:
                pairs = [(film, 1.0)] + [(rng.randrange(FILMS), 0.0) for _ in range(3)]
                for other, target in pairs:
                    if target == 0.0 and other in seen:
                        continue
                    p, f = people[person], films[other]
                    guess = 1 / (1 + math.exp(-general[other] - sum(a * b for a, b in zip(p, f))))
                    step = rate * (target - guess)
                    general[other] += step
                    for k in range(SIZE):
                        p[k], f[k] = (p[k] + step * f[k] - rate * shrink * p[k],
                                      f[k] + step * p[k] - rate * shrink * f[k])
    return people, films, general


def evaluate(score, known, hidden, k=10):
    """Recall at 10, and how many different films are ever recommended."""
    hits, shown = 0, set()
    for person in range(PEOPLE):
        rest = [film for film in range(FILMS) if film not in known[person]]
        top = sorted(rest, key=lambda film: score(person, film), reverse=True)[:k]
        hits += hidden[person] in top
        shown.update(top)
    return hits / PEOPLE, len(shown) / FILMS


def main():
    rng = random.Random(1)
    views = make_views(rng)
    hidden, known = [v[-1] for v in views], [set(v[:-1]) for v in views]
    count = [sum(film in seen for seen in known) for film in range(FILMS)]
    people, films, general = train([sorted(k) for k in known], rng)
    learned = lambda p, f: general[f] + sum(a * b for a, b in zip(people[p], films[f]))

    print(f"{'method':<14}{'hidden film in top 10':>23}{'films ever shown':>19}")
    for name, score in [("random", lambda p, f: rng.random()),
                        ("most popular", lambda p, f: count[f]), ("learned taste", learned)]:
        recall, coverage = evaluate(score, known, hidden)
        print(f"{name:<14}{recall:>22.0%}{coverage:>19.0%}")


if __name__ == "__main__":
    main()
