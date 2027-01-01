"""Gradient descent: learn a straight line from five points.

The data follows price = 3 * size + 2. The program is never told that. It
starts with a bad guess and repeatedly nudges it in the direction that
reduces the error.

Run: python examples/02_gradient_descent.py
"""
sizes = [1, 2, 3, 4, 5]
prices = [5, 8, 11, 14, 17]

w, b = 0.0, 0.0          # the two parameters, starting from a bad guess
learning_rate = 0.05     # how big a step to take each time
n = len(sizes)

if __name__ == "__main__":
    for step in range(1001):
        errors = [(w * x + b) - y for x, y in zip(sizes, prices)]
        loss = sum(e * e for e in errors) / n

        if step in (0, 1, 10, 100, 1000):
            print(f"step {step:>4}  loss {loss:8.4f}  w {w:.3f}  b {b:.3f}")

        # The gradient: how the loss changes if w or b goes up a little.
        grad_w = sum(2 * e * x for e, x in zip(errors, sizes)) / n
        grad_b = sum(2 * e for e in errors) / n

        # Step the opposite way, which is downhill.
        w -= learning_rate * grad_w
        b -= learning_rate * grad_b

    print(f"prediction for size 10: {w * 10 + b:.2f}  (true answer: 32)")
