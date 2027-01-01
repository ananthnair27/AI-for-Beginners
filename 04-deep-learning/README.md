# 4. Deep learning

What is inside a neural network, how it learns, and which shape of network suits which job. By the end you'll be ready for the transformer, the design behind every modern LLM.

**You need:** [how a model learns](../02-machine-learning/01-how-a-model-learns.md), especially loss and gradient descent.

## Lessons

1. [Neurons and layers](01-neurons-and-layers.md)
2. [How a network learns](02-how-networks-learn.md)
3. [Types of network](03-types-of-network.md)
4. [Why AI runs on GPUs](04-why-gpus.md)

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

<details><summary>What limits how large a model fits on a GPU?</summary>

Memory. At 16 bits per parameter, a model needs about 2 GB per billion parameters just to hold its weights.
</details>
