# How a network learns

> **In one line:** The network guesses, the error flows backwards to show which weights were responsible, and each weight is nudged in the right direction.

It is the [same loop as before](../02-machine-learning/01-how-a-model-learns.md): predict, measure, adjust. The new question is how to adjust a weight buried twenty layers deep.

## Forward, then backward

```mermaid
graph LR
    X["Input"] -->|forward| L1["Layer 1"] -->|forward| L2["Layer 2"] -->|forward| Y["Prediction"]
    Y --> E["Loss"]
    E -.->|backward| L2
    L2 -.->|backward| L1
```

1. **Forward pass:** the input travels through the layers and a prediction comes out.
2. **Loss:** compare the prediction with the truth.
3. **Backward pass:** starting from the loss, work out how much each weight contributed. This is **backpropagation**.
4. **Update:** nudge every weight a little, using gradient descent.

### An analogy: tracing a late parcel

A parcel arrives three days late. The courier company works backwards. The van was one day late because the depot released the parcel late. The depot was late partly because the sorting center mislabeled it. Each stage gets its fair share of the responsibility, and each makes a correction matching its share.

Backpropagation does this for every weight, using the chain rule from calculus. It does so in a single backward sweep, which is what makes training large networks feasible.

**Where the analogy breaks:** "blame" sounds as if something did wrong. The gradient only says "if this number went up slightly, the loss would change by this much".

## When the signal fades

Working backwards means multiplying many numbers together. If most of them are smaller than 1, the product shrinks toward zero: `0.25` multiplied by itself ten times is about `0.000001`. The early layers receive almost no signal and stop learning. This is the **vanishing gradient** problem. If the numbers are larger than 1 you get the opposite, **exploding gradients**.

Several fixes made truly deep networks possible:

| Fix | What it does |
| --- | --- |
| **ReLU activation** | Its slope is 1 for positive values, so it doesn't shrink the signal the way sigmoid does |
| **Residual connections** | Add a shortcut that carries a layer's input around the layer, so the signal has a clear road back |
| **Normalization** | Rescales values inside the network to a steady range, like converting exam marks from different schools to one scale |
| **Careful starting weights** | Begin at a sensible size, so signals neither die nor blow up |
| **Gradient clipping** | Cap any gradient that grows too large |

Residual connections and *layer normalization* appear in every transformer, so you'll see them again.

## Keeping it from memorizing

A large network can memorize its training data. Common countermeasures:

- **More data, or data augmentation:** flip, crop or recolor images to create fresh examples.
- **Dropout:** switch off random neurons at each step, so the network can't depend on any single one. It's like training a football team with a different player missing each time.
- **Early stopping:** stop when the validation score stops improving.
- **Weight decay:** gently pull weights toward zero.

## Transfer learning

You rarely need to start from nothing. A network trained on millions of photos already knows edges, textures and shapes. Keep that knowledge and retrain the last part for your job, and a few hundred images may be enough.

Someone who plays the piano picks up the organ faster than a beginner. This is also exactly how people adapt LLMs, which we return to in [fine-tuning](../06-using-llms/04-fine-tuning.md).

## Key points

- Forward to predict, backward to assign responsibility, then update.
- Deep networks work because we learned to keep the gradient alive.
- Reusing a trained network is usually better than starting over.

---

**Next:** [Types of network](03-types-of-network.md) · [Section overview](README.md) · [Home](../README.md)
