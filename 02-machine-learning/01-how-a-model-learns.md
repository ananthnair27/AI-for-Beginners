# How a model learns

> **In one line:** A model makes a guess, measures how wrong it was, adjusts its numbers to be slightly less wrong, and repeats.

That loop trains a five-point straight line and a language model with billions of parameters. Only the scale changes.

## The smallest useful model

Suppose you want to predict the price of an apartment from its size. The simplest model is a straight line:

```text
price = w × size + b
```

- `w` (the **weight**) says how much the price rises for each unit of size.
- `b` (the **bias**) is the starting price.

These two numbers are the **parameters**. Learning means finding good values for them. This model is called **linear regression**.

## Step 1: measure how wrong you are

For each example, compare the prediction with the truth. Square each error, so that positive and negative errors don't cancel out and big misses count more. Then take the average.

That single number is the **loss**. This version is called *mean squared error*. Zero is perfect.

## Step 2: work out which way is better

### An analogy: coming down a hill in fog

You're on a hillside in thick fog and want to reach the valley. You can't see it, but you can feel the slope under your feet. So you step in the steepest downhill direction, feel again, and step again.

| On the hill | In training |
| --- | --- |
| Your position | The current parameters |
| Your height | The loss |
| The slope under your feet | The **gradient** |
| The length of your step | The **learning rate** |
| Walking down | **Gradient descent** |

**Where the analogy breaks:** a hill has two directions to move in. A large model has billions, one per parameter. The math works the same way, but don't trust your picture of the landscape too far.

## Step 3: step, and repeat

```mermaid
graph LR
    P["Predict"] --> L["Measure the loss"]
    L --> G["Find the gradient"]
    G --> U["Nudge the parameters"]
    U --> P
```

Here is [`02_gradient_descent.py`](../examples/02_gradient_descent.py) learning from five apartments whose prices secretly follow `3 × size + 2`:

```text
step    0  loss 139.0000  w 0.000  b 0.000
step    1  loss   4.8600  w 3.900  b 1.100
step   10  loss   0.1526  w 3.254  b 1.084
step  100  loss   0.0071  w 3.055  b 1.803
step 1000  loss   0.0000  w 3.000  b 2.000
prediction for size 10: 32.00  (true answer: 32)
```

The code never mentions the 3 or the 2. It found both from the examples. Most of the improvement comes in the first few steps, and the rest is fine-tuning. Large models show the same shape.

## Choosing the step size

- **Too small:** you get there eventually, after wasting a lot of time.
- **Too big:** you leap over the valley and land higher up the other side.
- **Common practice:** start with larger steps and shrink them as you get closer.

Try it: change `learning_rate` in the script to `0.2` and watch the loss explode.

## Words you'll meet

| Term | Meaning |
| --- | --- |
| **Parameter** | A number the model learns |
| **Hyperparameter** | A setting you choose before training, such as the learning rate |
| **Batch** | The group of examples used for one update |
| **Epoch** | One full pass through the training data |
| **Stochastic gradient descent** | Gradient descent using a small random batch each step, because using all the data every time is too slow |
| **Convergence** | The point where the loss stops improving much |

## Key points

- Training is a loop: predict, measure, adjust, repeat.
- The loss says how wrong the model is. The gradient says which way to move.
- You choose hyperparameters, and training finds parameters.

---

**Next:** [Types of learning](02-types-of-learning.md) · [Section overview](README.md) · [Home](../README.md)
