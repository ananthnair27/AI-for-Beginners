"""LoRA by hand: teach a frozen layer something new with a small add-on.

The "model" is one layer, a grid of 8 x 8 = 64 weights. We never change it.
Beside it we train two short lists of numbers, a and b. Together they make a
correction to the whole grid: the correction to weight [i][j] is b[i] * a[j].
That is LoRA with rank 1.

The new task here was built so that a rank 1 correction can solve it exactly.
Real tasks are messier, which is why real LoRA uses higher ranks.

Run: python examples/13_lora_by_hand.py
"""
import random

SIZE = 8
random.seed(3)


def layer(weights, x, a=None, b=None):
    out = [sum(w * v for w, v in zip(row, x)) for row in weights]
    if a is not None:
        signal = sum(p * v for p, v in zip(a, x))
        out = [o + q * signal for o, q in zip(out, b)]
    return out


def average_error(weights, data, a=None, b=None):
    total = 0.0
    for x, target in data:
        out = layer(weights, x, a, b)
        total += sum((o - t) ** 2 for o, t in zip(out, target)) / SIZE
    return total / len(data)


def numbers(count, spread=1.0):
    return [random.uniform(-spread, spread) for _ in range(count)]


def main():
    frozen = [numbers(SIZE) for _ in range(SIZE)]
    original = [row[:] for row in frozen]

    # The new behavior we want: the old layer plus a pattern it doesn't know.
    pattern_a, pattern_b = numbers(SIZE), numbers(SIZE)

    def example():
        x = numbers(SIZE)
        return x, layer(frozen, x, pattern_a, pattern_b)

    train = [example() for _ in range(60)]
    test = [example() for _ in range(20)]

    # b starts at zero, so at first the add-on changes nothing.
    a, b = numbers(SIZE, 0.5), [0.0] * SIZE
    rate = 0.05
    print(f"before training: test error {average_error(frozen, test, a, b):.4f}")
    for epoch in range(1, 6):
        for x, target in train:
            out = layer(frozen, x, a, b)
            error = [o - t for o, t in zip(out, target)]
            signal = sum(p * v for p, v in zip(a, x))
            blame = sum(q * e for q, e in zip(b, error))
            b = [q - rate * e * signal for q, e in zip(b, error)]
            a = [p - rate * blame * v for p, v in zip(a, x)]
        if epoch in (1, 2, 5):
            print(f"after {epoch} epoch(s): test error "
                  f"{average_error(frozen, test, a, b):.4f}")

    print(f"frozen weights changed: {frozen != original}")
    print(f"trained {len(a) + len(b)} numbers instead of {SIZE * SIZE}")

    print("\nThe saving grows with the size of the layer (rank 16):")
    for size in (64, 1024, 4096):
        full, small = size * size, 2 * size * 16
        print(f"  {size:>4} x {size:<4} {full:>12,} weights, "
              f"LoRA trains {small:>8,} ({small / full:.1%})")


if __name__ == "__main__":
    main()
