# Neurons and layers

> **In one line:** A neuron weighs up its inputs and passes on a signal, and a network is many of them arranged in layers.

## One neuron

A neuron does three things:

1. **Multiply** each input by a weight, which says how much that input matters.
2. **Add** the results together, plus a bias.
3. **Pass** the total through an activation function, which decides how strong the output is.

### An analogy: deciding whether to go for a run

You weigh up a few things. Is it sunny (matters a lot)? Am I tired (counts against)? Is a friend coming (matters most)?

```text
sunny        1 × 0.5  =  0.5
tired        1 × -0.4 = -0.4
friend going 1 × 0.9  =  0.9
bias (you're a bit lazy) = -0.3
total                    =  0.7   →  positive, so off you go
```

The weights are your priorities. The bias is how inclined you are before hearing anything. Learning means adjusting the priorities after seeing how things turned out.

**Where the analogy breaks:** your reasons have names. Inside a network, most inputs to a neuron are outputs of other neurons, and nobody can say exactly what they stand for.

## Activation functions

The last step looks minor, but it is essential. Multiplying and adding can only make straight lines, and stacking straight lines gives you another straight line. The activation function adds a bend. With enough bends you can approximate very complicated shapes.

| Function | What it does | Used |
| --- | --- | --- |
| **ReLU** | Negative becomes 0, positive passes unchanged | Hidden layers, a common default |
| **GELU** | A smoother version of ReLU | Transformers |
| **Sigmoid** | Squashes any number to between 0 and 1 | Yes or no outputs |
| **Softmax** | Turns a list of scores into probabilities that add up to 1 | Choosing one of many, including the next word |

## Layers

```mermaid
graph LR
    subgraph I["Input layer"]
        I1["pixel 1"]
        I2["pixel 2"]
    end
    subgraph H["Hidden layer"]
        H1(("n1"))
        H2(("n2"))
        H3(("n3"))
    end
    subgraph O["Output layer"]
        O1(("cat?"))
    end
    I1 --> H1
    I1 --> H2
    I1 --> H3
    I2 --> H1
    I2 --> H2
    I2 --> H3
    H1 --> O1
    H2 --> O1
    H3 --> O1
```

- The **input layer** holds the raw numbers.
- **Hidden layers** do the work. More of them makes the network *deeper*.
- The **output layer** gives the answer.

Every arrow has its own weight, so the count grows quickly. Joining 1,000 neurons to 1,000 others takes a million weights.

## The puzzle that needs a hidden layer

XOR means "one or the other, but not both". Plot its four cases and no single straight line separates the yes answers from the no answers, so a single neuron can't solve it. In 1969 this limitation was spelled out in a famous book, *Perceptrons*, and it dampened interest in neural networks for years.

One small hidden layer solves it. [`03_tiny_neural_network.py`](../examples/03_tiny_neural_network.py) learns it in plain Python:

```text
before training: [0.37, 0.43, 0.34, 0.39]
after training:  [0.0, 1.0, 1.0, 0.0]
correct answers: [0, 1, 1, 0]
```

## Key points

- A neuron multiplies, adds, then applies a bend.
- Without the bend, depth adds nothing.
- Hidden layers let a network represent things a straight line can't.

---

**Next:** [How a network learns](02-how-networks-learn.md) · [Section overview](README.md) · [Home](../README.md)
