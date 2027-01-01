"""A neural network from scratch that learns XOR.

XOR means "one or the other, but not both". No single straight line can
separate its answers, so a network with no hidden layer cannot learn it.
One small hidden layer is enough.

Run: python examples/03_tiny_neural_network.py
"""
import math
import random

DATA = [([0, 0], 0), ([0, 1], 1), ([1, 0], 1), ([1, 1], 0)]
HIDDEN = 4
LEARNING_RATE = 0.5


def sigmoid(z):
    return 1 / (1 + math.exp(-z))


def forward(net, x):
    """Forward pass: inputs flow through the layers to a prediction."""
    hidden = [sigmoid(sum(w * v for w, v in zip(ws, x)) + b)
              for ws, b in zip(net["w1"], net["b1"])]
    output = sigmoid(sum(w * h for w, h in zip(net["w2"], hidden)) + net["b2"])
    return hidden, output


def train_step(net, x, target):
    hidden, output = forward(net, x)

    # Backward pass: work out each weight's share of the blame.
    # (output - target) is the gradient for a sigmoid with cross-entropy loss.
    blame_out = output - target
    blame_hidden = [blame_out * w * h * (1 - h) for w, h in zip(net["w2"], hidden)]

    # Update: nudge every weight against its blame.
    for j in range(HIDDEN):
        net["w2"][j] -= LEARNING_RATE * blame_out * hidden[j]
        net["b1"][j] -= LEARNING_RATE * blame_hidden[j]
        for i in range(2):
            net["w1"][j][i] -= LEARNING_RATE * blame_hidden[j] * x[i]
    net["b2"] -= LEARNING_RATE * blame_out


if __name__ == "__main__":
    random.seed(1)
    net = {
        "w1": [[random.uniform(-1, 1) for _ in range(2)] for _ in range(HIDDEN)],
        "b1": [random.uniform(-1, 1) for _ in range(HIDDEN)],
        "w2": [random.uniform(-1, 1) for _ in range(HIDDEN)],
        "b2": random.uniform(-1, 1),
    }
    print("before training:", [round(forward(net, x)[1], 2) for x, _ in DATA])
    for _ in range(5000):
        for x, target in DATA:
            train_step(net, x, target)
    print("after training: ", [round(forward(net, x)[1], 2) for x, _ in DATA])
    print("correct answers:", [t for _, t in DATA])
