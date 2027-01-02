"""Learning from rewards: first three headlines, then a small maze.

Part 1 (a bandit): which headline gets the most clicks, without wasting readers?
Part 2 (Q-learning): a robot finds its way, though nobody tells it the way.

Run: python examples/34_reinforcement_learning.py
"""
import random

CLICKS = [0.04, 0.05, 0.08]                    # the truth, unknown to the program


def bandit(choose, rng, readers=10_000):
    shown, clicked = [0, 0, 0], [0, 0, 0]
    for _ in range(readers):
        arm = choose(shown, clicked, rng)
        shown[arm] += 1
        clicked[arm] += rng.random() < CLICKS[arm]
    return sum(clicked), shown


def equal(shown, clicked, rng):
    return rng.randrange(3)


def greedy(shown, clicked, rng, explore=0.0):
    if rng.random() < explore or 0 in shown:
        return shown.index(0) if 0 in shown else rng.randrange(3)
    return max(range(3), key=lambda a: clicked[a] / shown[a])


def mostly_greedy(shown, clicked, rng):
    return greedy(shown, clicked, rng, explore=0.1)


def thompson(shown, clicked, rng):
    """Draw a plausible click rate for each headline, and show the best draw."""
    return max(range(3), key=lambda a: rng.betavariate(1 + clicked[a], 1 + shown[a] - clicked[a]))


MAZE = ["S..#",
        ".#..",
        "...G",
        "#X.."]                                # S start, G goal, # wall, X hole
MOVES = {"up": (-1, 0), "down": (1, 0), "left": (0, -1), "right": (0, 1)}


def step(place, move):
    row, col = place[0] + MOVES[move][0], place[1] + MOVES[move][1]
    if not (0 <= row < 4 and 0 <= col < 4) or MAZE[row][col] == "#":
        return place, -1, False                # bumped into something
    return (row, col), {"G": 20, "X": -20}.get(MAZE[row][col], -1), MAZE[row][col] in "GX"


def q_learning(rng, games=500, rate=0.5, later=0.95, explore=0.2):
    q = {}                                     # (place, move) -> how good it is in the long run
    value = lambda place, move: q.get((place, move), 0.0)
    for _ in range(games):
        place, done, steps = (0, 0), False, 0
        while not done and steps < 100:
            best = max(MOVES, key=lambda m: value(place, m))
            move = rng.choice(list(MOVES)) if rng.random() < explore else best
            after, reward, done = step(place, move)
            future = 0 if done else max(value(after, m) for m in MOVES)
            q[place, move] = value(place, move) + rate * (reward + later * future - value(place, move))
            place, steps = after, steps + 1
    return q


def best_path(q):
    place, path, done = (0, 0), [], False
    while not done and len(path) < 20:
        move = max(MOVES, key=lambda m: q.get((place, m), 0.0))
        place, _, done = step(place, move)
        path.append(move)
    return path


def main():
    print("10,000 readers, three headlines. Average of 50 runs")
    for policy in (equal, greedy, mostly_greedy, thompson):
        runs = [bandit(policy, random.Random(seed)) for seed in range(50)]
        clicks = sum(total for total, _ in runs) / 50
        best = sum(shown[2] for _, shown in runs) / 50 / 10_000
        print(f"  {policy.__name__:<14}{clicks:>5.0f} clicks, best headline shown {best:>4.0%} of the time")
    print("\nThe maze, after 500 games:")
    print("  " + ", ".join(best_path(q_learning(random.Random(1)))))


if __name__ == "__main__":
    main()
