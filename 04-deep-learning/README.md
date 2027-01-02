# 4. Deep learning

What is inside a neural network, how it learns, and which shape of network suits which job. By the end you'll be ready for the transformer, the design behind every modern LLM.

**You need:** [how a model learns](../02-machine-learning/01-how-a-model-learns.md), especially loss and gradient descent.

## Lessons

1. [Neurons and layers](01-neurons-and-layers.md)
2. [How a network learns](02-how-networks-learn.md)
3. [Types of network](03-types-of-network.md)
4. [CPU, GPU and TPU: the chips behind AI](04-why-gpus.md)
5. [Training in practice](05-training-in-practice.md): reading the curves, and which knob to turn
6. [Training on many GPUs](06-training-on-many-gpus.md): splitting the work, and surviving failures

## Check yourself

<details><summary>What would happen without activation functions?</summary>

Any number of layers would collapse into the equivalent of one. The network could only learn straight-line relationships, however deep it was.
</details>

<details><summary>In plain words, what does backpropagation do?</summary>

It works backwards from the error and calculates how much each weight contributed to it, so each can be adjusted by the right amount.
</details>

<details><summary>Why did transformers replace recurrent networks for language?</summary>

Recurrent networks read one word at a time, so they're slow to train and lose track of distant words. Transformers look at all the words at once, which suits GPUs and keeps distant words within reach.
</details>

<details><summary>What is the difference between a GPU and a TPU?</summary>

Both do huge numbers of multiplications at once. A GPU is flexible and sold by several companies. A TPU is Google's chip, built only for neural networks and used mainly through Google Cloud.
</details>

<details><summary>What limits how large a model fits on a GPU?</summary>

Memory. At 16 bits per parameter, a model needs about 2 GB per billion parameters just to hold its weights.
</details>

## What goes wrong?

The [gotchas of this section](gotchas.md): mistakes that are easy to make and hard to see, how you notice them, and what to do.

## How is it built?

[Two viewpoints](two-viewpoints.md) shows how these ideas look to a software developer and to a platform engineer.

## Going to an interview?

Try the [interview questions for this section](interview-questions.md). They go further than the ones above.
