"""Why LLM servers use continuous batching.

Eight requests need answers of different lengths, and the GPU can work on four
at a time. Static batching waits for the whole group. Continuous batching gives
a free place to the next request at once.

Run: python examples/24_batching.py
"""
LENGTHS = [20, 200, 30, 40, 180, 25, 35, 30]  # tokens that each answer needs
PLACES = 4                                    # requests that fit in memory


def static(lengths):
    """Start a group, and wait for its longest answer."""
    clock, finished = 0, []
    for start in range(0, len(lengths), PLACES):
        group = lengths[start:start + PLACES]
        finished += [clock + n for n in group]
        clock += max(group)
    return finished, clock


def continuous(lengths):
    """After every step, a finished answer leaves and a waiting one enters."""
    waiting = list(enumerate(lengths))
    running, finished, clock = {}, {}, 0
    while waiting or running:
        while waiting and len(running) < PLACES:
            number, length = waiting.pop(0)
            running[number] = length
        clock += 1
        for number in list(running):
            running[number] -= 1
            if running[number] == 0:
                del running[number]
                finished[number] = clock
    return [finished[i] for i in range(len(lengths))], clock


def main():
    print(f"{'':<12}{'all done':>9}{'average wait':>14}{'places in use':>15}")
    for name, method in (("static", static), ("continuous", continuous)):
        finished, clock = method(LENGTHS)
        used = sum(LENGTHS) / (clock * PLACES)
        print(f"{name:<12}{clock:>9}{sum(finished) / len(finished):>14.0f}{used:>15.0%}")
    print("\nWhen each answer is ready (in steps)")
    print("length    ", "".join(f"{n:>6}" for n in LENGTHS))
    print("static    ", "".join(f"{n:>6}" for n in static(LENGTHS)[0]))
    print("continuous", "".join(f"{n:>6}" for n in continuous(LENGTHS)[0]))


if __name__ == "__main__":
    main()
