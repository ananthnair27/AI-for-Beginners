# Gotchas: Deep learning

> **In one line:** A neural network with a bug still trains. It only ends up a bit worse, and never tells you why.

A *gotcha* is a mistake that is easy to make and hard to see. Each one here has the sign you'd notice, and a way out.

## The one that costs the most: bugs without errors

Ordinary code crashes when it's wrong. A network adapts, and partly learns around your mistake. Here is a famous one: the gradient of the last step isn't cleared before the next. The task is to learn the weight 2:

```text
   cleared  :  1.34  1.79  1.93  1.98  1.99  2.00
   forgotten:  3.62  1.95  0.44  4.02  1.01  1.24
```

Nothing crashes. In a big network, you'd see a wobbly curve, and blame the learning rate. (From [`50_gotchas.py`](../examples/50_gotchas.py).)

**The best test there is:** take 10 examples, and train until the loss is nearly 0. A healthy network can learn ten examples by heart. If yours can't, there's a bug, and no amount of data will help.

## Code

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Training mode left on while testing** | The same input gives changing results | Switch to evaluation mode, which turns dropout off and fixes the averages of batch norm. [Training in practice](05-training-in-practice.md) |
| **Evaluation mode left on while training** | It learns worse after the first test | Switch back after each test. [Training in practice](05-training-in-practice.md) |
| **Softmax twice** | It learns slowly, and is never sure | Many loss functions expect raw scores. Read which one yours wants. [How a network learns](02-how-networks-learn.md) |
| **Shapes that fit by accident** | The loss falls a little, and then stops | Print the shapes. A column of 32 minus a row of 32 gives a 32 by 32 grid, without an error. [Neurons and layers](01-neurons-and-layers.md) |
| **Inputs on different scales** | One column drowns the others | Bring them to a similar range, with numbers from training only. [Training in practice](05-training-in-practice.md) |
| **Other preparation in production** | Colors swapped, another picture size, and poor results | Ship preparation and model together. [Training in practice](05-training-in-practice.md) |
| **Images turned that mustn't be** | A 6 becomes a 9 | Only make changes that keep the label true. [Training in practice](05-training-in-practice.md) |

## Training

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Learning rate too high** | The loss jumps, or becomes NaN | Divide by 10. This is the first thing to try. [Training in practice](05-training-in-practice.md) |
| **Larger batch, same learning rate** | Quicker steps, worse result | Adjust the rate with the batch, and warm up. [Training in practice](05-training-in-practice.md) |
| **Looking at training loss only** | It falls nicely while the model learns by heart | Draw both curves, and stop at the best validation. [Training in practice](05-training-in-practice.md) |
| **One run each** | "B is better", by luck of the starting point | Three runs with different seeds. [Training in practice](05-training-in-practice.md) |
| **Training from zero** | Weeks of work for a worse model | Start from a pretrained model. [Types of network](03-types-of-network.md) |

## Hardware

| Gotcha | What you notice | What to do |
| --- | --- | --- |
| **Out of memory only after an hour** | The longest example came late | Test with the longest batch first. [CPU, GPU and TPU: the chips behind AI](04-why-gpus.md) |
| **A GPU that's 30% busy** | The data arrives too slowly | Measure loading. Prepare the data beforehand, with more workers. [CPU, GPU and TPU: the chips behind AI](04-why-gpus.md) |
| **"100% used" as proof** | The number only says that *something* ran | Measure examples per second. [CPU, GPU and TPU: the chips behind AI](04-why-gpus.md) |
| **No complete checkpoint** | After a crash, the curve has a jump | Save optimizer, step and random state, too. [Training on many GPUs](06-training-on-many-gpus.md) |
| **Every worker reads the same data** | 8 GPUs, no gain in learning | Give each one its own part, and check it. [Training on many GPUs](06-training-on-many-gpus.md) |

## Before you move on, check

- [ ] It can learn ten examples by heart.
- [ ] Training and evaluation mode are switched in the right places.
- [ ] Both curves are on the screen.
- [ ] The preparation in production is the same code.
- [ ] A crash costs minutes, and I've tried it.

Found another one? [Add it](../CONTRIBUTING.md).

---

[All gotchas](../GOTCHAS.md) · [Two viewpoints](two-viewpoints.md) · [Interview questions](interview-questions.md) · [Section overview](README.md) · [Home](../README.md)
